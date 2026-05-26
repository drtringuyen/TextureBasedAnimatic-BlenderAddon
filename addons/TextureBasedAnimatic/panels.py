import bpy
import json
import os


def _build_label():
    path = os.path.join(os.path.dirname(__file__), "build_info.json")
    if os.path.exists(path):
        try:
            with open(path) as f:
                return json.load(f).get("last_build_time", "Build")
        except Exception:
            pass
    return "Build"


class TEXTURE_BASED_ANIMATIC_PT_Infos(bpy.types.Panel):
    bl_label = "Infos"
    bl_idname = "TEXTURE_BASED_ANIMATIC_PT_Infos"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Texture Animatic"

    def draw(self, context):
        layout = self.layout
        props = context.scene.texture_based_animatic

        # Row 1: Build label + Reload icon
        row = layout.row()
        row.operator("texture_based_animatic.build", text=_build_label(), icon='PACKAGE')
        row.operator("texture_based_animatic.reload", text="", icon='FILE_REFRESH')

        # Row 2: Debug + Console + Clear icons
        row = layout.row()
        row.operator("texture_based_animatic.toggle_debug", text="", icon='SCRIPT')
        row.operator("texture_based_animatic.toggle_console", text="", icon='CONSOLE')
        row.operator("texture_based_animatic.clear_console", text="", icon='TRASH')

        # extra-info-label block (debug mode only)
        if props.debug_mode:
            # Modules row — hidden unless debug mode is on
            from . import module_manager
            row = layout.row(align=True)
            row.label(text="Modules:", text_ctxt="extra-info-label")
            for m in module_manager.ALL_MODULES:
                sub = row.row(align=True)
                sub.active_default = module_manager.is_loaded(m["name"])
                sub.operator(m["op"], text=m["name"].capitalize(), icon=m["icon"])
            
            col = layout.column()
            col.label(text=f"Version: {props.addon_version}")
            col.prop(props, "current_armature", text="Armature")
            col.prop(props, "current_gp", text="GP")


class TEXTURE_BASED_ANIMATIC_PT_Main(bpy.types.Panel):
    bl_label = "Texture Based Animatic"
    bl_idname = "TEXTURE_BASED_ANIMATIC_PT_Main"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Texture Animatic"

    def draw(self, context):
        layout = self.layout
        props = context.scene.texture_based_animatic
        obj = context.active_object

        if obj is None or obj.type != 'ARMATURE':
            row = layout.row()
            row.alert = True
            row.label(text="Select an Armature", icon='ERROR')
        else:
            layout.label(text=obj.name, icon='ARMATURE_DATA')
            if props.debug_mode:
                layout.prop(props, "current_armature", text="Armature")
                layout.prop(props, "current_gp", text="GP")
