import bpy
from bpy.props import BoolProperty, StringProperty, PointerProperty


class TEXTURE_BASED_ANIMATICProperties(bpy.types.PropertyGroup):
    debug_mode: BoolProperty(default=False)
    last_build_time: StringProperty(default="Never")
    addon_version: StringProperty(default="0.0.1")
    current_armature: PointerProperty(
        type=bpy.types.Object,
        poll=lambda self, obj: obj.type == 'ARMATURE',
    )
    current_gp: PointerProperty(
        type=bpy.types.Object,
        poll=lambda self, obj: obj.type == 'GREASEPENCIL',
    )
