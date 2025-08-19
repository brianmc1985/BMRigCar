bl_info = {
    "name": "BMRigCar",
    "author": "Bruno Marchisio Simone",
    "version": (1, 0),
    "blender": (4, 5, 0),
    "location": "View3D > Sidebar > BM Rig Car",
    "description": "Addon para crear un rig automático de coche con ruedas separadas",
    "warning": "",
    "category": "Rigging"
}

import bpy
from . import armature_ops
from . import mesh_ops
from . import properties
from . import ui_panel

classes = (
    armature_ops.BMRIGCAR_OT_create_armature,
    mesh_ops.BMRIGCAR_OT_join_and_parent,
    ui_panel.BMRIGCAR_PT_panel,
)

def register():
    properties.register_properties()
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
    properties.unregister_properties()

if __name__ == "__main__":
    register()