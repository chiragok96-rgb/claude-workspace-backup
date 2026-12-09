import bpy, sys, os, time
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
blend, out, pct, spp, frames = a[0], a[1], int(a[2]), int(a[3]), [int(x) for x in a[4].split(',')]
bpy.ops.wm.open_mainfile(filepath=blend); sc = bpy.context.scene
sc.render.resolution_percentage = pct; sc.cycles.volume_step_rate = 2.5
# 2026-12-09: rendering the storyboard at full size killed the container on the door-crowd frame
# (668) twice - 15 GB is not enough to hold a 1080x1920 Cycles buffer plus this scene's geometry in
# one piece. Auto-tiling bounds the peak, at a few seconds a frame.
sc.cycles.use_auto_tile = True; sc.cycles.tile_size = 128
sc.render.use_persistent_data = False
# Cycles holds a full BVH copy per worker thread on this scene, so four threads was the real
# memory driver, not the pixel buffer: three keeps it inside the container on the crowd frames.
sc.render.threads_mode = 'FIXED'; sc.render.threads = 3
sc.render.image_settings.file_format = 'PNG'; os.makedirs(out, exist_ok=True)
ng = sc.compositing_node_group; fo = ng.nodes.get('idxout') if ng else None
if fo:
    import os as _o; _o.makedirs(os.path.join(out, "idx"), exist_ok=True); fo.directory = os.path.abspath(os.path.join(out, "idx")) + "/"
for f in frames:
    p = os.path.join(out, f'f_{f:05d}.png')
    if os.path.exists(p): continue
    sc.cycles.samples = spp; sc.frame_set(f); sc.render.filepath = p + '.tmp.png'; t0 = time.time()
    if fo: fo.file_name = f'f_{f:05d}_'
    bpy.ops.render.render(write_still=True)
    if fo:
        q = os.path.join(out, 'idx', f'f_{f:05d}_m.png')
        if os.path.exists(q): os.replace(q, os.path.join(out, 'idx', f'f_{f:05d}.png'))
    os.replace(p + '.tmp.png', p)
    print('frame', f, round(time.time() - t0, 1), flush=True)
print('ALL DONE', flush=True)
