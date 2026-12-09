import bpy, sys, os, time
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
blend, out, pct, spp, frames = a[0], a[1], int(a[2]), int(a[3]), [int(x) for x in a[4].split(',')]
bpy.ops.wm.open_mainfile(filepath=blend); sc = bpy.context.scene
sc.render.resolution_percentage = pct; sc.cycles.volume_step_rate = 2.5
sc.render.image_settings.file_format = 'PNG'; os.makedirs(out, exist_ok=True)
ng = sc.compositing_node_group; fo = ng.nodes.get('idxout') if ng else None
if fo: fo.mute = True
for f in frames:
    p = os.path.join(out, f'f_{f:05d}.png')
    if os.path.exists(p): continue
    sc.cycles.samples = spp; sc.frame_set(f); sc.render.filepath = p + '.tmp.png'; t0 = time.time()
    bpy.ops.render.render(write_still=True); os.replace(p + '.tmp.png', p)
    print('frame', f, round(time.time() - t0, 1), flush=True)
print('ALL DONE', flush=True)
