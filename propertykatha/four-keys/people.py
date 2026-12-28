# Builds the cast: MakeHuman (CC0) bodies with photo skins, real hair and garments, full finger rig.  python3 people.py [name...]  -> assets/cast/<name>.blend
import bpy,sys,os,addon_utils,math
H=os.path.dirname(os.path.abspath(__file__));OUT=H+'/assets/cast';os.makedirs(OUT,exist_ok=True)
def mpfb():
    addon_utils.enable('bl_ext.user_default.mpfb',default_set=True)
    from bl_ext.user_default.mpfb.services.humanservice import HumanService as HS
    from bl_ext.user_default.mpfb.services.targetservice import TargetService as TS
    from bl_ext.user_default.mpfb.services.assetservice import AssetService as AS
    from bl_ext.user_default.mpfb.services.locationservice import LocationService as LS
    return HS,TS,AS,LS
SK=dict(tan=(.165,.076,.040),brown=(.125,.055,.029),deep=(.105,.046,.025),fair=(.205,.100,.055))
CAST=dict(
 seller=dict(g=1,age=.56,mus=.55,wt=.55,h=.50,race=(.12,.2,.68),skin='middleage_caucasian_male',tone='tan',hair='short02',brow='eyebrow010',mous=.9,
   wear=[('male_casualsuit03',{})],shoes='shoes04',look=dict(shirt=(.17,.045,.032),pants=(.075,.07,.075)),t={'nose/nose-width1-incr':.3,'mouth/mouth-lowerlip-volume-incr':.4,'head/head-oval':.4}),
 elder=dict(g=1,age=.88,mus=.42,wt=.40,h=.46,race=(.15,.2,.65),skin='old_caucasian_male',tone='brown',hair='short04',grey=1,brow='eyebrow002',mous=.9,
   wear=[('namuhekam_male_polo_shirt',{})],look=dict(shirt=(.80,.76,.66)),dhoti=(.86,.82,.72),t={'head/head-rectangular':.3}),
 brother=dict(g=1,age=.42,mus=.5,wt=.45,h=.55,race=(.1,.25,.65),skin='young_caucasian_male',tone='tan',hair='short01',brow='eyebrow009',
   wear=[('toigo_wool_pants',{}),('namuhekam_male_polo_shirt',{})],shoes='shoes01',look=dict(shirt=(.30,.165,.045),pants=(.09,.075,.06)),t={'head/head-square':.35,'nose/nose-volume-incr':.2}),
 sister=dict(g=0,age=.46,mus=.18,wt=.56,h=.42,race=(.1,.2,.7),skin='cutoff3d_indian_female_skin',tone='tan',hair='rehmanpolanski_hair_bun_brown',brow='eyebrow012',
   wear=[('toigo_basic_tucked_t-shirt',{})],look=dict(shirt=(.24,.022,.018)),saree=1,t={'head/head-oval':.45,'head/head-round':.35,'chin/chin-width-decr':.35,'chin/chin-prominent-decr':.4,'chin/chin-height-decr':.35,'forehead/forehead-scale-vert-decr':.55,'eyes/l-eye-scale-incr':.35,'eyes/r-eye-scale-incr':.35,'mouth/mouth-lowerlip-volume-incr':.5,'mouth/mouth-upperlip-volume-incr':.4,'cheek/l-cheek-volume-incr':.35,'cheek/r-cheek-volume-incr':.35,'nose/nose-scale-horiz-decr':.25}),
 buyer=dict(g=1,age=.5,mus=.5,wt=.66,h=.56,race=(.05,.25,.7),skin='middleage_caucasian_male',tone='fair',hair='short04',brow='eyebrow010',
   wear=[('male_casualsuit03',{})],shoes='shoes03',look=dict(shirt=(.82,.80,.74),pants=(.10,.085,.07)),t={'head/head-round':.5,'chin/chin-width-incr':.4}),
 clerk=dict(g=1,age=.68,mus=.4,wt=.6,h=.48,race=(.12,.2,.68),skin='old_caucasian_male',tone='tan',hair='short04',grey=1,brow='eyebrow002',mous=.7,
   wear=[('male_casualsuit03',{})],shoes='shoes03',look=dict(shirt=(.30,.36,.40),pants=(.05,.045,.045)),t={'head/head-oval':.5}),
 lawyer=dict(g=1,age=.62,mus=.48,wt=.55,h=.55,race=(.08,.2,.72),skin='middleage_caucasian_male',tone='tan',hair='short02',brow='eyebrow009',mous=.8,
   wear=[('toigo_male_suit_tie_and_jacket',{})],shoes='shoes03',look=dict(),t={'head/head-oval':.5}),
)
def shade(m,tint=None,av=None,grey=None,sss=0,rough=.6,mix=1.0,alpha=False,spec=.3,noise=0):
    """rebuild a garment/skin/hair material around its photo texture, recoloured but keeping every fold and pore of the original"""
    nt=m.node_tree;im=[n.image for n in nt.nodes if n.type=='TEX_IMAGE' and n.image];dif=next((i for i in im if not any(k in i.name.lower() for k in('norm','bump','spec','_nm','ao'))),im[0] if im else None);nor=next((i for i in im if 'norm' in i.name.lower() or '_nm' in i.name.lower()),None)
    nt.nodes.clear();N=nt.nodes.new;L=nt.links.new;o=N('ShaderNodeOutputMaterial');p=N('ShaderNodeBsdfPrincipled');L(p.outputs[0],o.inputs[0]);p.inputs['Roughness'].default_value=rough;p.inputs['Specular IOR Level'].default_value=spec
    if dif:
        t=N('ShaderNodeTexImage');t.image=dif;c=t.outputs[0]
        if grey is not None or tint is not None:
            import numpy as np
            px=np.array(dif.pixels[:]).reshape(-1,4)[::7];a=px[:,3]>.5;lum=(px[a][:,:3]@np.array([.3,.59,.11]));mean=np.median(lum)**2.2 if len(lum) else .3
            bw=N('ShaderNodeRGBToBW');L(c,bw.inputs[0]);d=N('ShaderNodeMath');d.operation='DIVIDE';L(bw.outputs[0],d.inputs[0]);d.inputs[1].default_value=max(mean,.004)
            if mix<1:                      # skin: keep its own hue variation, move the average to the wanted tone
                px3=(px[a][:,:3]**2.2);px3=px3[(px3@np.array([.3,.59,.11]))>.06];av=np.median(px3,axis=0) if av is None else av;v=N('ShaderNodeVectorMath');v.operation='MULTIPLY';L(c,v.inputs[0]);v.inputs[1].default_value=[tint[k]/max(av[k],.01) for k in range(3)];c=v.outputs[0]
            else:
                pw=N('ShaderNodeMath');pw.operation='POWER';L(d.outputs[0],pw.inputs[0]);pw.inputs[1].default_value=.75;cl=N('ShaderNodeClamp');L(pw.outputs[0],cl.inputs[0]);cl.inputs[1].default_value=.25;cl.inputs[2].default_value=1.5
                v=N('ShaderNodeVectorMath');v.operation='SCALE';v.inputs[0].default_value=tint;L(cl.outputs[0],v.inputs['Scale']);c=v.outputs[0]
        L(c,p.inputs['Base Color'])
        if alpha:L(t.outputs[1],p.inputs['Alpha'])
    elif tint:p.inputs['Base Color'].default_value=(*tint,1)
    if nor:
        t2=N('ShaderNodeTexImage');t2.image=nor;nor.colorspace_settings.name='Non-Color';nm=N('ShaderNodeNormalMap');L(t2.outputs[0],nm.inputs[1]);L(nm.outputs[0],p.inputs['Normal'])
    if sss:p.inputs['Subsurface Weight'].default_value=sss;p.inputs['Subsurface Radius'].default_value=(1,.35,.2);p.inputs['Subsurface Scale'].default_value=.012
    return m
def make(name):
    bpy.ops.wm.read_factory_settings(use_empty=True);HS,TS,AS,LS=mpfb();c=CAST[name]
    md=dict(gender=float(c['g']),age=c['age'],muscle=c['mus'],weight=c['wt'],proportions=.55,height=c['h'],cupsize=.5,firmness=.5,race=dict(african=c['race'][0],asian=c['race'][1],caucasian=c['race'][2]))
    b=HS.create_human(macro_detail_dict=md);b.name=name;root=LS.get_mpfb_data('targets')
    SOFT={'mouth/mouth-angles-up':.45,'eyebrows/eyebrows-angle-up':.5,'eyebrows/eyebrows-trans-up':.25,'forehead/forehead-scale-vert-decr':.2,**c['t']}
    for k,w in SOFT.items():
        f=f'{root}/{k}.target.gz'
        if os.path.exists(f):TS.load_target(b,f,weight=w)
        else:print('no target',k)
    sk=AS.find_asset_absolute_path(c['skin']+'.mhmat',asset_subdir='skins');HS.set_character_skin(sk,b,skin_type='MAKESKIN')
    import numpy as np
    im=next(n.image for n in b.data.materials[0].node_tree.nodes if n.type=='TEX_IMAGE' and n.image);W,Hh=im.size;px=np.array(im.pixels[:]).reshape(Hh,W,4);uv=b.data.uv_layers.active.data;zt=max(v.co.z for v in b.data.vertices);cs=[]
    for q in b.data.polygons:
        k=q.center
        if q.material_index==0 and zt*.90<k.z<zt*.965 and k.y<-.06 and abs(k.x)<.06 and q.normal.y<-.3:
            u=np.mean([uv[l].uv[:] for l in q.loop_indices],axis=0);cs.append(px[int(u[1]%1*(Hh-1)),int(u[0]%1*(W-1)),:3]**2.2)
    fav=np.median(np.array(cs),axis=0);print('  face tone',len(cs),fav.round(3))
    for m in b.data.materials:
        if m and m.node_tree and any(n.type=='TEX_IMAGE' for n in m.node_tree.nodes):shade(m,SK[c['tone']],av=fav,mix=.5,sss=.12,rough=.52,spec=.35)
    rig=HS.add_builtin_rig(b,'default');rig.name=name+'_rig'
    def add(sub,f,ty):
        p=AS.find_asset_absolute_path(f+'.mhclo',asset_subdir=sub)
        if not p:print('MISSING',f);return None
        o=HS.add_mhclo_asset(p,b,asset_type=ty,subdiv_levels=0);o['part']=ty+':'+f;return o
    e=add('eyes','high-poly','Eyes')
    hc=(.40,.385,.36) if c.get('grey') else (.012,.009,.0075)
    for sub,f,ty in(('eyebrows',c['brow'],'Eyebrows'),('eyelashes','eyelashes01','Eyelashes'),('hair',c['hair'],'Hair')):
        o=add(sub,f,ty)
        for m in o.data.materials:shade(m,hc if ty!='Eyelashes' else (.02,.015,.012),rough=.42,alpha=True,spec=.4)
    add('teeth','teeth_base','Teeth')
    for f,kw in c['wear']:
        o=add('clothes',f,'Clothes');o['wear']=1
        for m in o.data.materials:m['src']=f
        if f.startswith('toigo_male_suit'):
            m=o.data.materials[0];wm=bpy.data.materials.new('band');wm.use_nodes=True;p=wm.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(.82,.81,.78,1);p.inputs['Roughness'].default_value=.7;shade(m,(.018,.017,.018),rough=.75,spec=.2);keep=m.copy()
            for n in keep.node_tree.nodes:pass
            sh=bpy.data.materials.new('collar');sh.use_nodes=True;sh.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.80,.79,.76,1);sh.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.8
            o.data.materials.append(wm);o.data.materials.append(sh)
            import numpy as np;im=[n.image for n in m.node_tree.nodes if n.type=='TEX_IMAGE'][0];W,Hh=im.size;px=np.array(im.pixels[:]).reshape(Hh,W,4);uv=o.data.uv_layers.active.data
            for q in o.data.polygons:
                u=np.mean([uv[l].uv[:] for l in q.loop_indices],axis=0);r_,g_,b_=px[int(u[1]%1*(Hh-1)),int(u[0]%1*(W-1)),:3]
                if r_>.72 and g_>.72 and b_>.72:q.material_index=2
                elif r_-b_>.10:q.material_index=1
            import bmesh;bm=bmesh.new();bm.from_mesh(o.data);seen=set()
            for f0 in bm.faces:
                if f0.index in seen:continue
                st=[f0];isl=[];seen.add(f0.index)
                while st:
                    q=st.pop();isl.append(q)
                    for ed in q.edges:
                        for l in ed.link_faces:
                            if l.index not in seen:seen.add(l.index);st.append(l)
                k=[sum(q.material_index==i for q in isl)/len(isl) for i in range(3)];xs=max(abs(v.co.x) for q in isl for v in q.verts)
                print('  suit piece',len(isl),[round(x,2) for x in k],round(xs,2))
                if k[1]>.2 and xs<.12:
                    for q in isl:q.material_index=1
            bm.to_mesh(o.data)
        elif f.startswith('male_casual'):
            m=o.data.materials[0];m2=m.copy();shade(m,c['look']['shirt'],rough=.8,spec=.15);shade(m2,c['look']['pants'],rough=.82,spec=.15);o.data.materials.append(m2);wz=max(v.co.z for v in b.data.vertices)*.575
            # split shirt / trousers by connected pieces' height
            import bmesh;bm=bmesh.new();bm.from_mesh(o.data);seen=set();bm.faces.ensure_lookup_table()
            for f0 in bm.faces:
                if f0.index in seen:continue
                st=[f0];isl=[];seen.add(f0.index)
                while st:
                    q=st.pop();isl.append(q)
                    for ed in q.edges:
                        for l in ed.link_faces:
                            if l.index not in seen:seen.add(l.index);st.append(l)
                z=[v.co.z for q in isl for v in q.verts];
                if min(z)<.45:                   # reaches the ankles: trousers
                    for q in isl:q.material_index=1
                print('  piece',len(isl),round(min(z),2),round(max(z),2))
            bm.to_mesh(o.data)
        else:
            for m in o.data.materials:shade(m,c['look']['pants' if 'pants' in f else 'shirt'],rough=.85,spec=.12)
    if c.get('shoes'):
        o=add('clothes',c['shoes'],'Clothes')
    for o in bpy.data.objects:
        if o.type=='MESH':
            for p in o.data.polygons:p.use_smooth=True
    bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/{name}.blend',compress=False)
    print('SAVED',name,[(o.name,len(o.data.vertices),[m.type for m in o.modifiers]) for o in bpy.data.objects if o.type=='MESH'],'height',round(max((b.matrix_world@v.co).z for v in b.data.vertices),2))
if __name__=='__main__':
    for n in sys.argv[1:] or CAST:make(n)
