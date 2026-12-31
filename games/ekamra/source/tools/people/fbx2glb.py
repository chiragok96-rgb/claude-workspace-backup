# usage: python fbx2glb.py outdir maxtex name=path.fbx ...   (converts Rocketbox avatars to GLB with resized textures)
import bpy,sys,os,glob
out,mx=sys.argv[1],int(sys.argv[2]); os.makedirs(out,exist_ok=True)
for a in sys.argv[3:]:
    n,p=a.split('=',1); bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=p) if hasattr(bpy.ops.import_scene,'fbx') else bpy.ops.wm.fbx_import(filepath=p)
    tx=os.path.join(os.path.dirname(os.path.dirname(p)),'Textures'); T={os.path.basename(f).lower():f for f in glob.glob(tx+'/*')}
    for o in list(bpy.data.objects):
        if o.type=='MESH' and any(s in o.name.lower() for s in('_l1','_l2','_l3','lowpoly','mippoly','poly')) and 'hipoly' not in o.name.lower() and '_81' not in o.name: pass
    for m in bpy.data.materials:
        m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); b=nt.nodes.new('ShaderNodeBsdfPrincipled'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(b.outputs[0],o.inputs[0]); b.inputs['Roughness'].default_value=.65
        k=m.name.lower().split('.')[0]
        c=T.get(k+'_color.tga') or T.get(k+'.tga'); nn=T.get(k+'_normal.tga')
        if not c: print('no tex',m.name,list(T)[:8]); continue
        for f,s in((c,'c'),(nn,'n')):
            if not f: continue
            im=bpy.data.images.load(f); w,h=im.size; r=min(1,mx/max(w,h)); im.scale(int(w*r),int(h*r)); t=nt.nodes.new('ShaderNodeTexImage'); t.image=im
            if s=='c':
                nt.links.new(t.outputs[0],b.inputs['Base Color'])
                if 'opacity' in k: nt.links.new(t.outputs[1],b.inputs['Alpha']); m.blend_method='CLIP' if hasattr(m,'blend_method') else None
            else:
                im.colorspace_settings.name='Non-Color'; nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(t.outputs[0],nm.inputs[1]); nt.links.new(nm.outputs[0],b.inputs['Normal'])
    print(n,[(o.name,o.type,len(o.data.polygons) if o.type=='MESH' else len(o.data.bones) if o.type=='ARMATURE' else '') for o in bpy.data.objects][:14], [m.name for m in bpy.data.materials])
    bpy.ops.export_scene.gltf(filepath=f'{out}/{n}.glb',export_format='GLB',export_image_format='JPEG',export_yup=True,export_animations=False)
