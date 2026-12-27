"""Dralcea Arethi's house, inside and outside in one: house.py old|new VIEWS...  Room frame: floor z 5, room faces x -310..438, y -246..246, street at -y, door at x -192. Without Blender it writes the job and calls Blender itself."""
import sys,json,subprocess as sp;from pathlib import Path;import numpy as np
R=Path(__file__).resolve().parents[2];J=R/'work/tiles/house'
# name -> eye, target, angle of view, exposure
KIT=['inner','kit_a','dressing','niche','open','things','street','ground','man_street','man_room'];KIT_B=['kit_b','extra_b'];NEW=['inner','outside','dressing','niche','open','things','street','ground','man_street','man_room']
KVIEWS=dict(kit_all=(['kit_all'],((840,-3300,-330),(840,0,-330),34,0.)),b_front=(KIT_B,((0,-1330,110),(0,0,150),50,0.)),b_corner=(KIT_B,((960,-900,240),(130,-90,130),56,0.)),c_corner=(['kit_c','extra_b'],((960,-900,240),(130,-90,130),56,0.)),d_corner=(['kit_d','extra_b'],((960,-900,240),(130,-90,130),56,0.)),b_back=(KIT_B,((-1000,860,260),(-100,90,130),56,.2)))
VIEWS=dict(street=((-420,-900,130),(70,-200,130),62,0.),corner=((760,-820,240),(120,-60,130),60,0.),
    doorway=((-215,-560,92),(-160,0,118),50,.9),lookin=((60,-420,150),(10,-100,128),44,.9),lookout=((60,40,150),(5,-300,132),62,1.5),inside=((400,190,150),(-160,-150,112),84,1.5),inside2=((-250,170,150),(260,-160,118),84,1.5),
    niche=((225,40,165),(470,-125,132),56,1.8),front=((111,-1050,120),(111,0,150),50,0.),near=((120,-620,95),(-150,-280,140),50,0.),foot=((560,-560,60),(385,-280,22),50,0.),eave=((250,-560,190),(330,-280,285),40,0.),
    sect_window=((1250,-560,330),(20,0,120),46,.4),sect_door=((1000,-560,330),(-192,0,120),46,.4),sect_long=((111,-1500,260),(111,0,120),46,.4))
WHO=dict(near=[x for x in NEW if x!='man_street'],sect_long=['cut_long','man_room'],sect_window=['cut_window','ground_cut_window','man_street','man_room'],sect_door=['cut_door','ground_cut_door','man_street'])
LIN=lambda c:[(x/255/12.92 if x<10 else ((x/255+.055)/1.055)**2.4) for x in c]
MEAN=dict(plaster_clean=(.3229,.2476,.1639),clay_block_wall=(.2271,.1333,.0628),old_stone_wall=(.248,.1888,.1289))
def wall_material(m,name):
    "Earth plaster over mud bricks, limed where the mask says so, with dirt; 'foot' = field stone instead of plaster. Mask = corner colour 'mask': (plaster gone, limed, dirt)."
    import bpy;N,L=m.node_tree.nodes,m.node_tree.links.new;B=N['Principled BSDF'];S=R/'work/tiles/scan'
    def node(t,**k):
        n=N.new(t);[setattr(n,a,b) for a,b in k.items()];return n
    def val(op,*a,clamp=False):
        n=node('ShaderNodeMath',operation=op,use_clamp=clamp)
        for i,x in enumerate(a):(L(x,n.inputs[i]) if hasattr(x,'node') else setattr(n.inputs[i],'default_value',x))
        return n.outputs[0]
    def ramp(x,a,b):n=node('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP');L(x,n.inputs[0]);n.inputs[1].default_value=a;n.inputs[2].default_value=b;return n.outputs[0]
    def mix(f,a,b,t='MIX'):
        n=node('ShaderNodeMix',data_type='RGBA',blend_type=t);i=[q for q in n.inputs if q.enabled]
        for q,x in zip(i,(f,a,b)):(L(x,q) if hasattr(x,'node') else setattr(q,'default_value',x if not isinstance(x,(tuple,list)) else (*x[:3],1)))
        return [q for q in n.outputs if q.enabled][0]
    uv=node('ShaderNodeUVMap').outputs[0];pos=node('ShaderNodeNewGeometry').outputs['Position']
    def noise(scale,stretch=(1,1,1),detail=3.,rough=.55):
        g=node('ShaderNodeMapping');g.inputs['Scale'].default_value=stretch;L(pos,g.inputs[0]);n=node('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;n.inputs['Roughness'].default_value=rough;L(g.outputs[0],n.inputs['Vector']);return n.outputs[0]
    def scan(k,size,turn=0.,move=(0,0,0)):
        g=node('ShaderNodeMapping');g.inputs['Scale'].default_value=(256/size,)*3;g.inputs['Rotation'].default_value=(0,0,turn);g.inputs['Location'].default_value=move;L(uv,g.inputs[0]);o=[]
        for q in('diffuse','nor_gl','rough','displacement'):
            f=str(next((S/k).glob(q+'*')));x=node('ShaderNodeTexImage');x.image=bpy.data.images.load(f,check_existing=True);x.image.colorspace_settings.name='sRGB' if q=='diffuse' else 'Non-Color';L(g.outputs[0],x.inputs[0]);o.append(x.outputs[0])
        return o
    def to(c,k,want):t=LIN(want);return mix(1.,c,[t[i]/MEAN[k][i] for i in range(3)],'MULTIPLY')
    at=node('ShaderNodeAttribute',attribute_name='mask');sep=node('ShaderNodeSeparateColor');L(at.outputs['Color'],sep.inputs[0]);gone,lime,dirt=sep.outputs[:3]
    k='old_stone_wall' if name=='foot' else 'plaster_clean';a=scan(k,140. if name=='foot' else 118.)
    if name=='foot':c=to(a[0],k,(112,97,74));nr,ro,h=a[1:]
    else:
        b=scan(k,163.,1.5708*2,(.37,.61,0));w=ramp(noise(.9,detail=2.),.42,.58);c=mix(w,a[0],b[0]);nr=mix(w,a[1],b[1]);ro,h=a[2],mix(w,a[3],b[3]);base=to(c,k,(150,123,87));pale=to(c,k,(180,157,118))
        chip=noise(9.,detail=5.,rough=.62);w=ramp(val('ADD',lime,val('MULTIPLY',val('SUBTRACT',chip,.5),1.5)),.38,.52) if name!='trim' else ramp(val('ADD',chip,val('MULTIPLY',noise(1.3),.35)),.50,.56) ;w=w if name!='trim' else val('SUBTRACT',1.,val('MULTIPLY',ramp(val('ADD',chip,val('MULTIPLY',noise(1.3),.5)),.80,.92),.8));c=mix(w,base,pale)
        big=noise(.55,detail=4.);c=mix(1.,c,mix(ramp(big,.30,.72),(.80,.77,.74),(1.13,1.12,1.10)),'MULTIPLY');mid=noise(3.2,(1,1,.55),5.);c=mix(1.,c,mix(ramp(mid,.32,.68),(.90,.88,.85),(1.07,1.07,1.07)),'MULTIPLY')
        q=scan('clay_block_wall',150.);edge=val('ADD',gone,val('MULTIPLY',val('SUBTRACT',noise(14.,detail=5.,rough=.65),.5),.42));off=ramp(edge,.485,.515);rim=val('MULTIPLY',ramp(edge,.40,.49),val('SUBTRACT',1.,off));c=mix(val('MULTIPLY',rim,.55),c,to(b[0],k,(176,152,112)));brick=to(q[0],'clay_block_wall',(122,94,64));brick=mix(1.,brick,mix(ramp(noise(5.,(1,1,2)),.35,.65),(.78,.76,.72),(1.18,1.16,1.12)),'MULTIPLY')
        brick=mix(val('MULTIPLY',ramp(edge,.62,.50),.45),brick,(.06,.042,.026));c=mix(off,c,brick);nr=mix(off,nr,q[1]);ro=mix(off,ro,q[2])
    streak=noise(7.,(1,1,.10),4.);d=val('MULTIPLY',val('MULTIPLY',dirt,ramp(streak,.25,.75)),1.15,clamp=True);c=mix(d,c,mix(.62,c,(.045,.034,.022)))
    L(c,B.inputs['Base Color']);L(val('ADD',val('MULTIPLY',ro,.35),.62,clamp=True),B.inputs['Roughness']);B.inputs['Specular IOR Level'].default_value=.25;nm=node('ShaderNodeNormalMap');nm.inputs[0].default_value=1.25 if name=='foot' else 1.7;L(nr,nm.inputs['Color'])
    if name!='foot':
        u=node('ShaderNodeBump');u.inputs['Strength'].default_value=.9;u.inputs['Distance'].default_value=.014;L(val('SUBTRACT',1.,off),u.inputs['Height']);L(nm.outputs[0],u.inputs['Normal']);L(u.outputs[0],B.inputs['Normal'])
    else:L(nm.outputs[0],B.inputs['Normal'])
def blender():
    import bpy;from mathutils import Vector
    a=json.loads((J/'job.json').read_text());bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';p=bpy.context.preferences.addons['cycles'].preferences
    if a['gpu']:
        for t in('OPTIX','CUDA'):
            try:p.compute_device_type=t;p.get_devices();[setattr(d,'use',d.type==t) for d in p.devices];s.cycles.device='GPU';break
            except Exception:pass
    s.cycles.samples=a['samples'];s.cycles.use_denoising=True;s.cycles.max_bounces=8;s.cycles.transparent_max_bounces=16;s.render.resolution_x,s.render.resolution_y=a['size'];s.view_settings.view_transform='AgX';s.render.image_settings.file_format='PNG'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.42,.58,.85,1);sun=bpy.data.lights.new('sun','SUN');sun.angle=.02;sun.color=(1,.9,.74);so=bpy.data.objects.new('sun',sun);so.rotation_euler=Vector(a['sun']).to_track_quat('Z','Y').to_euler();s.collection.objects.link(so);col={}
    for who in a['who']:
        D=np.load(J/f'{who}.npz');M=json.loads((J/f'{who}.json').read_text());c0=col[who]=bpy.data.collections.new(who);s.collection.children.link(c0)
        for i,(name,f) in enumerate(M):
            v,n,uv,t=(D[f'{i}_{x}'] for x in('v','n','uv','f'));me=bpy.data.meshes.new(name);me.from_pydata((v*.9144/64).tolist(),[],t.tolist());u=me.uv_layers.new(name='u');u.data.foreach_set('uv',uv[t.reshape(-1)].astype('f').ravel());me.polygons.foreach_set('use_smooth',[True]*len(t));me.normals_split_custom_set_from_vertices(n.tolist())
            m=bpy.data.materials.new(name);m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links.new;b=N['Principled BSDF'];im=lambda q,data:(lambda x:(setattr(x,'image',bpy.data.images.load(q)),setattr(x.image.colorspace_settings,'name','Non-Color' if data else 'sRGB'),x)[-1])(N.new('ShaderNodeTexImage'))
            if f'{i}_c' in D.files:k=D[f'{i}_c'];q=me.color_attributes.new('mask','FLOAT_COLOR','POINT');q.data.foreach_set('color',np.c_[k,np.ones(len(k))].astype('f').ravel())
            if name in('earth','trim','foot'):wall_material(m,name)                 # the sketch of look 7; the kit's materials are plain sheets, k_...
            elif name=='glass':                                               # green as Morrowind's, one sees through it a little
                b.inputs['Base Color'].default_value=(.16,.36,.13,1);b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=.12;b.inputs['IOR'].default_value=1.12;t_=N.new('ShaderNodeBsdfTransparent');t_.inputs[0].default_value=(.20,.42,.17,1);x=N.new('ShaderNodeMixShader');l=N.new('ShaderNodeLightPath');L(l.outputs['Is Shadow Ray'],x.inputs[0]);L(b.outputs[0],x.inputs[1]);L(t_.outputs[0],x.inputs[2]);L(x.outputs[0],N['Material Output'].inputs[0])
            elif name[:5]=='cloth':                                         # dyed cloth, faded in the sun, with a weave
                n_=N.new('ShaderNodeTexNoise');n_.inputs['Scale'].default_value=2.2;n_.inputs['Detail'].default_value=5;r_=N.new('ShaderNodeMix');r_.data_type='RGBA';q=json.loads(f);sock=[x for x in r_.inputs if x.enabled];g_=N.new('ShaderNodeNewGeometry');L(g_.outputs['Position'],n_.inputs['Vector']);L(n_.outputs[0],sock[0]);sock[1].default_value=(*[x*.62 for x in q],1);sock[2].default_value=(*[min(1,x*1.45+.02) for x in q],1);L([x for x in r_.outputs if x.enabled][0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.2
                w_=[N.new('ShaderNodeTexWave') for _ in(0,1)];[setattr(x,'bands_direction',d_) for x,d_ in zip(w_,'XY')];[(x.inputs['Scale'].default_value.__class__,setattr(x.inputs['Scale'],'default_value',70.),L(g_.outputs['Position'],x.inputs['Vector'])) for x in w_];h_=N.new('ShaderNodeMath');L(w_[0].outputs[1],h_.inputs[0]);L(w_[1].outputs[1],h_.inputs[1]);u_=N.new('ShaderNodeBump');u_.inputs['Strength'].default_value=.35;u_.inputs['Distance'].default_value=.002;L(h_.outputs[0],u_.inputs['Height']);L(u_.outputs[0],b.inputs['Normal'])
            elif not Path(f).exists():b.inputs['Base Color'].default_value=(*json.loads(f),1);b.inputs['Roughness'].default_value=.9
            else:
                c=im(f,False);L(c.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;tint=None
                if name[:2]=='k_':tint=N.new('ShaderNodeAttribute');tint.attribute_name='mask'
                if Path(f[:-4]+'_spec.png').exists():
                    q=im(f[:-4]+'_spec.png',True);x=N.new('ShaderNodeSeparateColor');L(q.outputs[0],x.inputs[0]);L(x.outputs[0],b.inputs['Metallic']);L(x.outputs[1],b.inputs['Roughness']);k=N.new('ShaderNodeVectorMath');k.operation='SCALE';L(c.outputs[0],k.inputs[0]);L(x.outputs[2],k.inputs['Scale']);L(k.outputs[0],b.inputs['Base Color']);b.inputs['Specular IOR Level'].default_value=.25 if tint else .5
                    if tint:mu=N.new('ShaderNodeVectorMath');mu.operation='MULTIPLY';L(k.outputs[0],mu.inputs[0]);L(tint.outputs['Color'],mu.inputs[1]);L(mu.outputs[0],b.inputs['Base Color'])
                    q=im(f[:-4]+'_n.png',True);x=N.new('ShaderNodeSeparateColor');y=N.new('ShaderNodeCombineColor');z=N.new('ShaderNodeInvert');h=N.new('ShaderNodeNormalMap');L(q.outputs[0],x.inputs[0]);L(x.outputs[0],y.inputs[0]);L(x.outputs[1],z.inputs[1]);L(z.outputs[0],y.inputs[1]);L(x.outputs[2],y.inputs[2]);L(y.outputs[0],h.inputs['Color']);L(h.outputs[0],b.inputs['Normal'])
                elif c.image.depth in(32,64):L(c.outputs[1],b.inputs['Alpha'])
            me.materials.append(m);c0.objects.link(bpy.data.objects.new(name,me))
    lamps=bpy.data.collections.new('lamps');s.collection.children.link(lamps)
    for at,e,r,c in a['lamps']:l=bpy.data.lights.new('l','POINT');l.energy=e;l.shadow_soft_size=r;l.color=c;o=bpy.data.objects.new('l',l);o.location=Vector(at)*.9144/64;lamps.objects.link(o)
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));s.collection.objects.link(cam);s.camera=cam;cam.data.clip_start=.02;cam.data.clip_end=500
    for name,who,(e,t,f,x),day in a['shots']:
        for k,c in col.items():c.hide_render=k not in who
        sun.energy=4.*day;bg.inputs[1].default_value=.9*day;s.view_settings.exposure=x;cam.location=Vector(e)*.9144/64;cam.rotation_euler=(Vector(t)-Vector(e)).to_track_quat('-Z','Y').to_euler();cam.data.angle=np.radians(f);s.render.filepath=str(J/f'{name}.png');bpy.ops.render.render(write_still=True);print('SHOT',name,flush=True)
def save(name,q,masks=None):
    "q: material -> mesh, as Tile.done() gives it; plain colours in PLAIN, all others are our sheets."
    np.savez(J/f'{name}.npz',**{f'{i}_{k}':q[m][k] for i,m in enumerate(q) for k in('v','n','uv','f')},**({f'{i}_c':masks(q[m]['v']) for i,m in enumerate(q) if m in('earth','trim','foot')} if masks else {}));(J/f'{name}.json').write_text(json.dumps([(m,json.dumps(PLAIN[m]) if m in PLAIN else str(R/f'out/textures/remake/hlaalu/{m}.png')) for m in q]))
PLAIN=dict(cloth_a=LIN((112,54,36)),cloth_b=LIN((158,122,70)),earth=(0,0,0),trim=(0,0,0),foot=(0,0,0),glass=(.16,.36,.13),man=(.10,.22,.42),cut=(.20,.055,.03))
def shoot(shots,size=(1200,750),samples=48,gpu=False,sun=(-.45,-.75,.75)):
    import time;who=sorted({w for s in shots for w in s[1]});warm=(1.,.72,.42)
    (J/'job.json').write_text(json.dumps(dict(who=who,shots=shots,size=size,samples=samples,gpu=gpu,sun=sun,lamps=[((-64,0,192),110,.06,warm),((192,0,192),110,.06,warm),((458,-88,176),9,.03,warm)])))
    while 'blender.exe' in sp.run(['tasklist'],capture_output=True,text=True).stdout.lower():time.sleep(3)
    r=sp.run(['C:/Program Files/Blender Foundation/Blender 5.2/blender.exe','-b','--factory-startup','--python',__file__],capture_output=True,text=True,creationflags=0x4000);bad=[l for l in (r.stdout+r.stderr).splitlines() if 'Error' in l or 'Traceback' in l];print('\n'.join(bad[:6]) or 'shots done')
if __name__=='__main__':
    try:import bpy
    except ImportError:bpy=None
    if bpy:blender()
    else:
        a=sys.argv[1:];v=[x for x in a if x in VIEWS] or list(VIEWS);who=[w for w in('old','new') if w in a] or ['new']
        if 'model' in a:
            sys.path.insert(0,str(R/'pipe/tiles'));import house_model;house_model.write(save)
        if ('new' in who and 'kit' not in a) or 'outside' in a:sys.path.insert(0,str(R/'pipe/tiles'));import outside;outside.write(save)
        if 'kit' in a:
            sys.path.insert(0,str(R/'pipe/tiles'));import kit;kit.scene();v=[x for x in a if x in VIEWS or x in KVIEWS];shoot([(f'kit_{x}',KVIEWS[x][0],KVIEWS[x][1],1) if x in KVIEWS else (f'kit_{x}',KIT,VIEWS[x],1) for x in v],*(((800,500),24) if 'half' in a else ((1200,750),40)),gpu='gpu' in a);sys.exit()
        shoot([(f'{w}_{x}',['old','street','ground','man_street'] if w=='old' else [q for q in WHO.get(x,NEW) if (J/f'{q}.npz').exists()],VIEWS[x],1) for w in who for x in v],*(((800,500),24) if 'half' in a else ((1200,750),40)),gpu='gpu' in a)
