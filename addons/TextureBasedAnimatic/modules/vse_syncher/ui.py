import bpy


class TEXTUREBASEDANIMATIC_PT_VseSyncher(bpy.types.Panel):
    bl_label = "VSE Syncher"
    bl_idname = "TEXTUREBASEDANIMATIC_PT_vse_syncher"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Texture Animatic"
    bl_parent_id = "TEXTURE_BASED_ANIMATIC_PT_Main"
    bl_order = 0

    def draw(self, context):
        layout = self.layout
        layout.label(text="VSE Syncher", icon='FILE_MOVIE')


def register():
    bpy.utils.register_class(TEXTUREBASEDANIMATIC_PT_VseSyncher)


def unregister():
    bpy.utils.unregister_class(TEXTUREBASEDANIMATIC_PT_VseSyncher)
