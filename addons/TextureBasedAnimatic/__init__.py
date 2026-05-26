bl_info = {
    "name": "Texture Based Animatic",
    "version": (0, 0, 1),
    "description": "Create animatic sequences using texture-based previews in Blender",
    "category": "Animation",
    "author": "",
    "blender": (4, 0, 0),
}

import bpy
from .properties import TEXTURE_BASED_ANIMATICProperties
from .panels import TEXTURE_BASED_ANIMATIC_PT_Infos, TEXTURE_BASED_ANIMATIC_PT_Main
from .infos import (
    TEXTURE_BASED_ANIMATIC_OT_Build,
    TEXTURE_BASED_ANIMATIC_OT_Reload,
    TEXTURE_BASED_ANIMATIC_OT_ToggleDebug,
    TEXTURE_BASED_ANIMATIC_OT_ToggleConsole,
    TEXTURE_BASED_ANIMATIC_OT_ClearConsole,
    TEXTUREBASEDANIMATIC_OT_ToggleVseSyncher,
)

classes = [
    TEXTURE_BASED_ANIMATICProperties,
    TEXTURE_BASED_ANIMATIC_OT_Build,
    TEXTURE_BASED_ANIMATIC_OT_Reload,
    TEXTURE_BASED_ANIMATIC_OT_ToggleDebug,
    TEXTURE_BASED_ANIMATIC_OT_ToggleConsole,
    TEXTURE_BASED_ANIMATIC_OT_ClearConsole,
    TEXTUREBASEDANIMATIC_OT_ToggleVseSyncher,
    TEXTURE_BASED_ANIMATIC_PT_Infos,
    TEXTURE_BASED_ANIMATIC_PT_Main,
]


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.texture_based_animatic = bpy.props.PointerProperty(
        type=TEXTURE_BASED_ANIMATICProperties
    )
    from . import module_manager
    module_manager.load_all()


def unregister():
    from . import module_manager
    module_manager.unload_all()

    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
    del bpy.types.Scene.texture_based_animatic
