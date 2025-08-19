import bpy

class BMRIGCAR_PT_panel(bpy.types.Panel):
    bl_label = "BM Rig Car"
    bl_idname = "BMRIGCAR_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'BM Rig Car'

    def draw(self, context):
        layout = self.layout
        scene = context.scene

        layout.prop(scene, "bmrigcar_main_mesh")
        layout.label(text="Selecciona las ruedas:")
        layout.prop(scene, "bmrigcar_wheel_fl")
        layout.prop(scene, "bmrigcar_wheel_fr")
        layout.prop(scene, "bmrigcar_wheel_rl")
        layout.prop(scene, "bmrigcar_wheel_rr")

        layout.label(text="Selecciona el suelo:")
        layout.prop(scene, "bmrigcar_ground_object")

        layout.separator()
        layout.label(text="Limitaciones de Steer:")
        layout.prop(scene, "bmrigcar_steer_min_x", text="Min. X")
        layout.prop(scene, "bmrigcar_steer_max_x", text="Max. X")

        layout.separator()
        layout.label(text="Rotación de Dirección (grados):")
        layout.prop(scene, "bmrigcar_steer_rot_min", text="Min. Rot (°)")
        layout.prop(scene, "bmrigcar_steer_rot_max", text="Max. Rot (°)")

        layout.separator()
        layout.label(text="Rotación de Body (grados):")
        layout.prop(scene, "bmrigcar_body_rot_min", text="Min. Rot (°)")
        layout.prop(scene, "bmrigcar_body_rot_max", text="Max. Rot (°)")

        layout.separator()
        layout.label(text="Configuración de Rotación de Ruedas:")
        layout.prop(scene, "bmrigcar_rotation_factor", text="Factor de Rotación")

        layout.separator()
        layout.operator("bmrigcar.create_armature", icon='ARMATURE_DATA')
        layout.operator("bmrigcar.join_and_parent", icon='OBJECT_DATA')