import bpy
import os
import sys


class TEXTURE_BASED_ANIMATIC_OT_Build(bpy.types.Operator):
    bl_idname = "texture_based_animatic.build"
    bl_label = "Build Info"

    def invoke(self, context, event):
        return context.window_manager.invoke_popup(self, width=320)

    def draw(self, context):
        layout = self.layout
        props = context.scene.texture_based_animatic
        layout.label(text="Texture Based Animatic", icon='PACKAGE')
        layout.separator()
        layout.label(text="Create animatic sequences using texture-based previews in Blender")
        layout.label(text=f"Version: {props.addon_version}")
        layout.label(text=f"Last Build: {props.last_build_time}")

    def execute(self, context):
        return {'FINISHED'}


class TEXTURE_BASED_ANIMATIC_OT_Reload(bpy.types.Operator):
    bl_idname = "texture_based_animatic.reload"
    bl_label = "Reload Addon"
    bl_description = "In-place reload without running install.py"

    def execute(self, context):
        addon_name = "TextureBasedAnimatic"
        bpy.ops.preferences.addon_disable(module=addon_name)
        keys = [k for k in sys.modules if k == addon_name or k.startswith(addon_name + ".")]
        for k in keys:
            del sys.modules[k]
        bpy.ops.preferences.addon_enable(module=addon_name)
        return {'FINISHED'}


class TEXTURE_BASED_ANIMATIC_OT_ToggleDebug(bpy.types.Operator):
    bl_idname = "texture_based_animatic.toggle_debug"
    bl_label = "Toggle Debug"
    bl_description = "Toggle debug mode"

    def execute(self, context):
        props = context.scene.texture_based_animatic
        props.debug_mode = not props.debug_mode
        return {'FINISHED'}


class TEXTURE_BASED_ANIMATIC_OT_ToggleConsole(bpy.types.Operator):
    bl_idname = "texture_based_animatic.toggle_console"
    bl_label = "Toggle Console"
    bl_description = "Toggle system console"

    def execute(self, context):
        bpy.ops.wm.console_toggle()
        return {'FINISHED'}


class TEXTURE_BASED_ANIMATIC_OT_ClearConsole(bpy.types.Operator):
    bl_idname = "texture_based_animatic.clear_console"
    bl_label = "Clear Console"
    bl_description = "Clear console output"

    def execute(self, context):
        os.system('cls' if os.name == 'nt' else 'clear')
        return {'FINISHED'}


class TEXTUREBASEDANIMATIC_OT_ToggleVseSyncher(bpy.types.Operator):
    bl_idname = "texturebasedanimatic.toggle_vse_syncher"
    bl_label = "Toggle VSE Syncher"
    bl_description = "Toggle the VSE Syncher module on/off"

    def execute(self, context):
        from . import module_manager
        module_manager.toggle("vse_syncher")
        return {'FINISHED'}
