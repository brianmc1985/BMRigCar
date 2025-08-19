import bpy
from bpy.props import PointerProperty, FloatProperty

def register_properties():
    bpy.types.Scene.bmrigcar_main_mesh = PointerProperty(
        name="Mesh Principal",
        type=bpy.types.Object,
        description="Selecciona el mesh principal"
    )
    bpy.types.Scene.bmrigcar_wheel_fl = PointerProperty(
        name="Rueda Delantera Izq.",
        type=bpy.types.Object
    )
    bpy.types.Scene.bmrigcar_wheel_fr = PointerProperty(
        name="Rueda Delantera Der.",
        type=bpy.types.Object
    )
    bpy.types.Scene.bmrigcar_wheel_rl = PointerProperty(
        name="Rueda Trasera Izq.",
        type=bpy.types.Object
    )
    bpy.types.Scene.bmrigcar_wheel_rr = PointerProperty(
        name="Rueda Trasera Der.",
        type=bpy.types.Object
    )
    
    bpy.types.Scene.bmrigcar_steer_min_x = FloatProperty(
        name="Límite Min. X",
        default=-1.0,
        description="Límite mínimo de la ubicación X para el hueso Steer"
    )
    bpy.types.Scene.bmrigcar_steer_max_x = FloatProperty(
        name="Límite Max. X",
        default=1.0,
        description="Límite máximo de la ubicación X para el hueso Steer"
    )
    bpy.types.Scene.bmrigcar_steer_rot_min = FloatProperty(
        name="Min. Rotación",
        default=15.0,
        description="Rotación mínima en grados para la dirección"
    )
    bpy.types.Scene.bmrigcar_steer_rot_max = FloatProperty(
        name="Max. Rotación",
        default=-15.0,
        description="Rotación máxima en grados para la dirección"
    )
    
    bpy.types.Scene.bmrigcar_body_rot_min = FloatProperty(
        name="Min. Rotación Body",
        default=10.0,
        description="Rotación mínima en grados para el hueso Body"
    )
    bpy.types.Scene.bmrigcar_body_rot_max = FloatProperty(
        name="Max. Rotación Body",
        default=-10.0,
        description="Rotación máxima en grados para el hueso Body"
    )

    bpy.types.Scene.bmrigcar_rotation_factor = FloatProperty(
        name="Factor de Rotación",
        default=3.0,
        description="Factor de rotación de las ruedas"
    )
    
    bpy.types.Scene.bmrigcar_ground_object = PointerProperty(
        name="Suelo",
        type=bpy.types.Object,
        description="Selecciona el objeto que representa el suelo"
    )


def unregister_properties():
    del bpy.types.Scene.bmrigcar_main_mesh
    del bpy.types.Scene.bmrigcar_wheel_fl
    del bpy.types.Scene.bmrigcar_wheel_fr
    del bpy.types.Scene.bmrigcar_wheel_rl
    del bpy.types.Scene.bmrigcar_wheel_rr
    del bpy.types.Scene.bmrigcar_steer_min_x
    del bpy.types.Scene.bmrigcar_steer_max_x
    del bpy.types.Scene.bmrigcar_steer_rot_min
    del bpy.types.Scene.bmrigcar_steer_rot_max
    del bpy.types.Scene.bmrigcar_body_rot_min
    del bpy.types.Scene.bmrigcar_body_rot_max
    del bpy.types.Scene.bmrigcar_rotation_factor
    del bpy.types.Scene.bmrigcar_ground_object
