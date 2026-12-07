import bpy, sys, addon_utils
addon_utils.enable("bl_ext.user_default.mpfb", default_set=True, persistent=True)
bpy.ops.wm.save_userpref()
r = bpy.ops.mpfb.load_pack(filepath=sys.argv[-1])
print("LOADPACK", sys.argv[-1], r)
