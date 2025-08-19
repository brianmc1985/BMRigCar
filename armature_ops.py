import bpy
from bpy.props import BoolProperty, PointerProperty, FloatProperty
from mathutils import Vector
import math
import mathutils

import bpy
from mathutils import Vector

def update_suspension_bones(scene):
    armature = bpy.data.objects.get("BMCar-Rig")
    ground = scene.bmrigcar_ground_object

    if not armature or not ground or ground.type != 'MESH':
        return

    # Asegurar que estamos en Pose Mode
    bpy.context.view_layer.objects.active = armature
    bpy.ops.object.mode_set(mode='POSE')

    suspension_bones = [
        "Suspension.Wheel.Front.R",
        "Suspension.Wheel.Front.L",
        "Suspension.Wheel.Back.R",
        "Suspension.Wheel.Back.L"
    ]

    for bone_name in suspension_bones:
        bone = armature.pose.bones.get(bone_name)
        if not bone:
            continue

        # Posición global del hueso
        bone_world_pos = armature.matrix_world @ bone.head

        # Raycast desde arriba hacia abajo
        origin = bone_world_pos + Vector((0, 0, 1))
        direction = Vector((0, 0, -1))
        hit, location, normal, index = ground.ray_cast(origin, direction)

        if hit:
            # Convertir la posición de impacto a coordenadas locales del armature
            local_hit = armature.matrix_world.inverted() @ location
            # Ajustar la posición Z del hueso
            bone.location.z = local_hit.z - bone.head.z

# Registrar el handler
if update_suspension_bones not in bpy.app.handlers.frame_change_post:
    bpy.app.handlers.frame_change_post.append(update_suspension_bones)

class BMRIGCAR_OT_create_armature(bpy.types.Operator):
    bl_idname = "bmrigcar.create_armature"
    bl_label = "Crear Armature"
    bl_description = "Crea un armature en el centro del mesh principal y en las ruedas separadas"

    def execute(self, context):
        scene = context.scene
        main_obj = scene.bmrigcar_main_mesh

        # Validación
        if not main_obj or main_obj.type != 'MESH':
            self.report({'ERROR'}, "Selecciona un mesh principal válido")
            return {'CANCELLED'}

        wheels = {
            "Wheel.Front.R": scene.bmrigcar_wheel_fr,
            "Wheel.Front.L": scene.bmrigcar_wheel_fl,
            "Wheel.Back.R": scene.bmrigcar_wheel_rr,
            "Wheel.Back.L": scene.bmrigcar_wheel_rl
        }

        for name, wheel in wheels.items():
            if not wheel or wheel.type != 'MESH':
                self.report({'ERROR'}, f"Selecciona el mesh para {name}")
                return {'CANCELLED'}

        # Calcular centro del mesh principal
        center_main_world = main_obj.matrix_world @ (sum((Vector(b) for b in main_obj.bound_box), Vector()) / 8)

        # Crear armature en el centro del mesh principal
        bpy.ops.object.armature_add(enter_editmode=True, location=center_main_world)
        armature = context.active_object
        
        # Renombrar el armature
        armature.name = "BMCar-Rig"

        # Eliminar huesos existentes
        bpy.ops.armature.select_all(action='SELECT')
        bpy.ops.armature.delete()

        # Almacenar los huesos creados para el emparentamiento posterior y los constraints
        created_bones = {}

        # 1. Crear todos los huesos en Edit Mode
        
        # Hueso Root
        center_main_local = armature.matrix_world.inverted() @ center_main_world
        bone_main = armature.data.edit_bones.new("Root")
        created_bones["Root"] = bone_main
        bone_main.head = center_main_local
        bone_main.tail = center_main_local + Vector((0, -1, 0))

        # Hueso Steer
        bbox = [main_obj.matrix_world @ Vector(v) for v in main_obj.bound_box]
        front_y = min(v.y for v in bbox)
        front_center_world = Vector((center_main_world.x, front_y, center_main_world.z))
        steer_bone_head_local = armature.matrix_world.inverted() @ front_center_world
        
        bone_steer = armature.data.edit_bones.new("Steer")
        bone_steer.head = steer_bone_head_local
        bone_steer.tail = bone_steer.head + Vector((0, -1, 0))
        created_bones["Steer"] = bone_steer
        
        # Hueso Body
        back_y = max(v.y for v in bbox)
        back_center_world = Vector((center_main_world.x, back_y, center_main_world.z))
        body_bone_head_local = armature.matrix_world.inverted() @ back_center_world
        
        bone_body = armature.data.edit_bones.new("Body")
        bone_body.head = body_bone_head_local
        bone_body.tail = bone_body.head + Vector((0, -1, 0))
        created_bones["Body"] = bone_body

        # Huesos de las ruedas
        for bone_name, wheel_obj in wheels.items():
            center_world = wheel_obj.matrix_world @ (sum((Vector(b) for b in wheel_obj.bound_box), Vector()) / 8)
            center_local = armature.matrix_world.inverted() @ center_world

            bone = armature.data.edit_bones.new(bone_name)
            bone.head = center_local
    
            tail_vector = Vector((0, 0, 0.5))
            if "R" in bone_name:
                tail_vector.rotate(mathutils.Matrix.Rotation(math.radians(-90), 4, 'Y'))
            elif "L" in bone_name:
                tail_vector.rotate(mathutils.Matrix.Rotation(math.radians(90), 4, 'Y'))
        
            bone.tail = center_local + tail_vector
            created_bones[bone_name] = bone
    
            if "Front" in bone_name:
                new_bone_name = "Wheel.Dir.L" if "L" in bone_name else "Wheel.Dir.R"
                bone_steering = armature.data.edit_bones.new(new_bone_name)
                bone_steering.head = bone.head
                tail_steering_vector = Vector((0, -0.5, 0))
                bone_steering.tail = bone_steering.head + tail_steering_vector
                created_bones[new_bone_name] = bone_steering

        # Huesos de suspensión para cada rueda
        for wheel_name in ["Wheel.Front.R", "Wheel.Front.L", "Wheel.Back.R", "Wheel.Back.L"]:
            suspension_name = f"Suspension.{wheel_name}"
            wheel_bone = armature.data.edit_bones.get(wheel_name)
            if wheel_bone:
                bone_susp = armature.data.edit_bones.new(suspension_name)
                bone_susp.head = wheel_bone.head
                bone_susp.tail = wheel_bone.head + Vector((0, 0, 0.5))  # dirección vertical hacia arriba
                bone_susp.parent = created_bones["Root"]
                bone_susp.use_connect = False



        
        # Emparentamiento de los huesos en Edit Mode
        created_bones["Steer"].parent = bone_main
        created_bones["Body"].parent = bone_main
        created_bones["Wheel.Back.L"].parent = bone_main
        created_bones["Wheel.Back.R"].parent = bone_main
        created_bones["Wheel.Dir.L"].parent = created_bones["Steer"]
        created_bones["Wheel.Dir.R"].parent = created_bones["Steer"]
        created_bones["Wheel.Front.L"].parent = created_bones["Wheel.Dir.L"]
        created_bones["Wheel.Front.R"].parent = created_bones["Wheel.Dir.R"]
        
        # 2. Volver a Object Mode y luego a Pose Mode
        bpy.ops.object.mode_set(mode='OBJECT')
        
        # 3. Añadir constraints y drivers en Pose Mode
        bpy.ops.object.mode_set(mode='POSE')
        
        # Constraint para el hueso Steer
        bone_steer_pose = armature.pose.bones.get("Steer")
        if bone_steer_pose:
            limit_constraint = bone_steer_pose.constraints.new('LIMIT_LOCATION')
            limit_constraint.owner_space = 'LOCAL'
            limit_constraint.use_transform_limit = True
            limit_constraint.use_min_x = True
            limit_constraint.use_max_x = True
            limit_constraint.min_x = context.scene.bmrigcar_steer_min_x
            limit_constraint.max_x = context.scene.bmrigcar_steer_max_x

        # Constraints para los huesos de dirección
        for bone_name in ["Wheel.Dir.L", "Wheel.Dir.R"]:
            bone_dir_pose = armature.pose.bones.get(bone_name)
            if bone_dir_pose:
                transform_constraint = bone_dir_pose.constraints.new('TRANSFORM')
                transform_constraint.target = armature
                transform_constraint.subtarget = "Steer"
                transform_constraint.owner_space = 'LOCAL'
                transform_constraint.target_space = 'LOCAL'
                
                transform_constraint.map_from = 'LOCATION'
                transform_constraint.map_to = 'ROTATION'

                transform_constraint.from_min_x = context.scene.bmrigcar_steer_min_x
                transform_constraint.from_max_x = context.scene.bmrigcar_steer_max_x
                
                transform_constraint.to_min_z_rot = math.radians(context.scene.bmrigcar_steer_rot_min)
                transform_constraint.to_max_z_rot = math.radians(context.scene.bmrigcar_steer_rot_max)

                transform_constraint.map_to_z_from = 'X'

        # Nuevo constraint para el hueso Body
        bone_body_pose = armature.pose.bones.get("Body")
        if bone_body_pose:
            transform_constraint_body = bone_body_pose.constraints.new('TRANSFORM')
            transform_constraint_body.target = armature
            transform_constraint_body.subtarget = "Steer"
            transform_constraint_body.owner_space = 'LOCAL_WITH_PARENT'
            transform_constraint_body.target_space = 'LOCAL'
            
            transform_constraint_body.map_from = 'LOCATION'
            transform_constraint_body.map_to = 'ROTATION'
            
            transform_constraint_body.from_min_x = context.scene.bmrigcar_steer_min_x
            transform_constraint_body.from_max_x = context.scene.bmrigcar_steer_max_x
            
            transform_constraint_body.to_min_y_rot = math.radians(context.scene.bmrigcar_body_rot_min)
            transform_constraint_body.to_max_y_rot = math.radians(context.scene.bmrigcar_body_rot_max)
            
            transform_constraint_body.map_to_y_from = 'X'

        # Añadir drivers a las ruedas
        root_bone = armature.pose.bones.get("Root")
        if root_bone:
            # Iterar sobre las ruedas y añadir el driver
            for wheel_name in ["Wheel.Front.R", "Wheel.Front.L", "Wheel.Back.R", "Wheel.Back.L"]:
                wheel_bone = armature.pose.bones.get(wheel_name)
                if wheel_bone:
                    # Cambiar a rotación Euler para poder aplicar el driver
                    wheel_bone.rotation_mode = 'XYZ'
                    
                    # Crear el driver para la rotación en Y
                    driver = wheel_bone.driver_add('rotation_euler', 1) # '1' corresponde al eje Y
                    
                    # CORRECCIÓN: Multiplicar por un valor negativo para invertir la dirección de la rotación
                    driver.driver.expression = f"location * -{context.scene.bmrigcar_rotation_factor}"
                    
                    # Configurar la variable del driver
                    var = driver.driver.variables.new()
                    var.name = "location"
                    var.type = 'SINGLE_PROP'
                    
                    # Configurar el objetivo del driver (el hueso Root)
                    target = var.targets[0]
                    target.id = armature
                    target.data_path = f'pose.bones["Root"].location[1]'
            
        bpy.ops.object.mode_set(mode='OBJECT')
        return {'FINISHED'}
