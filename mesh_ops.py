import bpy

class BMRIGCAR_OT_join_and_parent(bpy.types.Operator):
    bl_idname = "bmrigcar.join_and_parent"
    bl_label = "Unir Meshes y Vincular"
    bl_description = "Une las mallas del coche y las ruedas y las vincula al armature con grupos vacíos"

    def execute(self, context):
        scene = context.scene
        main_obj = scene.bmrigcar_main_mesh
        armature = bpy.data.objects.get("BMCar-Rig")

        if not armature:
            self.report({'ERROR'}, "No se encontró el armature 'BMCar-Rig'")
            return {'CANCELLED'}
        if not main_obj:
            self.report({'ERROR'}, "No se encontró el mesh principal")
            return {'CANCELLED'}
        if bpy.context.object.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')

        # Deseleccionar todo
        bpy.ops.object.select_all(action='DESELECT')

        # 1. Asignar todos los vértices del mesh principal al grupo 'Body'
        if main_obj and main_obj.type == 'MESH':
            main_obj.select_set(True)
            context.view_layer.objects.active = main_obj
            
            # Entrar a Edit Mode para asignar vértices
            bpy.ops.object.mode_set(mode='EDIT')
            
            # Asegurarse de que todos los vértices están seleccionados
            bpy.ops.mesh.select_all(action='SELECT')
            
            # Crear o obtener el grupo de vértices 'Body'
            group = main_obj.vertex_groups.get("Body")
            if not group:
                group = main_obj.vertex_groups.new(name="Body")
            
            # Asignar todos los vértices seleccionados al grupo
            bpy.ops.object.vertex_group_assign()
            
            # Volver a Object Mode
            bpy.ops.object.mode_set(mode='OBJECT')

        # 2. Vincular cada rueda a su propio grupo de vértices
        wheels = {
            "Wheel.Front.R": scene.bmrigcar_wheel_fr,
            "Wheel.Front.L": scene.bmrigcar_wheel_fl,
            "Wheel.Back.R": scene.bmrigcar_wheel_rr,
            "Wheel.Back.L": scene.bmrigcar_wheel_rl
        }

        for bone_name, wheel_obj in wheels.items():
            if wheel_obj and wheel_obj.type == 'MESH':
                # Deseleccionar todo
                bpy.ops.object.select_all(action='DESELECT')
                # Seleccionar la rueda y activar el objeto
                wheel_obj.select_set(True)
                context.view_layer.objects.active = wheel_obj
                
                # Entrar a Edit Mode
                bpy.ops.object.mode_set(mode='EDIT')
                
                # Asegurarse de que todos los vértices están seleccionados
                bpy.ops.mesh.select_all(action='SELECT')
                
                # Crear el grupo de vértices y asignar los vértices
                group = wheel_obj.vertex_groups.new(name=bone_name)
                bpy.ops.object.vertex_group_assign()
                
                # Volver a Object Mode
                bpy.ops.object.mode_set(mode='OBJECT')

        # 3. Seleccionar todos los meshes para unirlos
        meshes_to_join = [main_obj]
        for wheel in wheels.values():
            if wheel and wheel.type == 'MESH':
                meshes_to_join.append(wheel)

        for obj in meshes_to_join:
            obj.select_set(True)
        
        # El mesh principal debe ser el objeto activo para unir
        context.view_layer.objects.active = main_obj
        
        # Unir los meshes
        bpy.ops.object.join()
        
        # 4. Deseleccionar todo y seleccionar el nuevo mesh unido y el armature
        bpy.ops.object.select_all(action='DESELECT')
        
        main_obj.select_set(True)
        armature.select_set(True)
        
        # El armature debe ser el objeto activo para el parenting
        context.view_layer.objects.active = armature
        
        # 5. Vincular con "Armature"
        bpy.ops.object.parent_set(type='ARMATURE', keep_transform=True)
        
        self.report({'INFO'}, "Meshes unidos y vinculados al armature. Los grupos de vértices de las ruedas y el cuerpo han sido creados y asignados.")
        
        return {'FINISHED'}