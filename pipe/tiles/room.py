"""Puts a cell of the game together from old or new tiles and photographs it: room.py [old|new] [half] [things] [views...]   Without Blender it writes the job and calls Blender itself."""
import sys,json,subprocess as sp,re;from pathlib import Path;import numpy as np
R=Path(__file__).resolve().parents[2];J=R/'work/tiles/job'
VIEWS=dict(corner=((172,-316,176),(-200,60,196),84),door=((-150,70,188),(120,-372,186),80),post=((60,-60,196),(-246,-108,168),52),ceil=((-150,-250,130),(60,-70,300),82),joint=((-120,-270,186),(-250,-330,168),66),nook=((-120,30,190),(-238,110,205),62),low=((40,-200,120),(-240,40,112),62),wide=((196,-96,206),(-190,-300,166),92))
def blender():
    import bpy;from mathutils import Vector
    a=json.loads((J/'job.json').read_text());bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';p=bpy.context.preferences.addons['cycles'].preferences
    for t in('OPTIX','CUDA'):
        try:p.compute_device_type=t;p.get_devices();[setattr(d,'use',d.type==t) for d in p.devices];s.cycles.device='GPU';break
        except Exception:pass
    s.cycles.samples=a['samples'];s.cycles.use_denoising=True;s.cycles.max_bounces=6;s.render.resolution_x,s.render.resolution_y=a['size'];s.view_settings.view_transform='AgX';s.view_settings.exposure=a.get('exposure',0.);s.render.image_settings.file_format='PNG'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.65,.8,1);w.node_tree.nodes['Background'].inputs[1].default_value=.0
    for who in a['who']:
        D=np.load(J/f'{who}.npz');M=json.loads((J/f'{who}.json').read_text());col=bpy.data.collections.new(who);s.collection.children.link(col)
        for i,(name,f) in enumerate(M):
            v,n,uv,t=(D[f'{i}_{x}'] for x in('v','n','uv','f'));me=bpy.data.meshes.new(name);me.from_pydata((v*.01).tolist(),[],t.tolist());u=me.uv_layers.new(name='u');u.data.foreach_set('uv',uv[t.reshape(-1)].astype('f').ravel());me.polygons.foreach_set('use_smooth',[True]*len(t));me.normals_split_custom_set_from_vertices(n.tolist())
            m=bpy.data.materials.new(name);m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links.new;b=N['Principled BSDF'];im=lambda q,data:(lambda x:(setattr(x,'image',bpy.data.images.load(q)),setattr(x.image.colorspace_settings,'name','Non-Color' if data else 'sRGB'),x)[-1])(N.new('ShaderNodeTexImage'))
            c=im(f,False);L(c.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9
            if who=='new' and Path(f[:-4]+'_spec.png').exists():
                q=im(f[:-4]+'_spec.png',True);x=N.new('ShaderNodeSeparateColor');L(q.outputs[0],x.inputs[0]);L(x.outputs[0],b.inputs['Metallic']);L(x.outputs[1],b.inputs['Roughness']);k=N.new('ShaderNodeVectorMath');k.operation='SCALE';L(c.outputs[0],k.inputs[0]);L(x.outputs[2],k.inputs['Scale']);L(k.outputs[0],b.inputs['Base Color'])
                q=im(f[:-4]+'_n.png',True);x=N.new('ShaderNodeSeparateColor');y=N.new('ShaderNodeCombineColor');z=N.new('ShaderNodeInvert');h=N.new('ShaderNodeNormalMap');L(q.outputs[0],x.inputs[0]);L(x.outputs[0],y.inputs[0]);L(x.outputs[1],z.inputs[1]);L(z.outputs[0],y.inputs[1]);L(x.outputs[2],y.inputs[2]);L(y.outputs[0],h.inputs['Color']);L(h.outputs[0],b.inputs['Normal'])
            else:c.interpolation='Linear'
            if c.image.depth in(32,64):L(c.outputs[1],b.inputs['Alpha'])
            me.materials.append(m);o=bpy.data.objects.new(name,me);col.objects.link(o)
    for at,e,r,c in a['lamps']:
        l=bpy.data.lights.new('l','POINT');l.energy=e;l.shadow_soft_size=r;l.color=c;o=bpy.data.objects.new('l',l);o.location=Vector(at)*.01;s.collection.objects.link(o)
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));s.collection.objects.link(cam);s.camera=cam;cam.data.clip_start=.01
    for who in a['who']:
        for w2 in a['who']:bpy.data.collections[w2].hide_render=w2!=who
        for n,(e,t,f) in a['views'].items():
            cam.location=Vector(e)*.01;cam.rotation_euler=(Vector(t)-Vector(e)).to_track_quat('-Z','Y').to_euler();cam.data.angle=np.radians(f);s.render.filepath=str(J/f'{who}_{n}.png');bpy.ops.render.render(write_still=True);print('SHOT',who,n,flush=True)
def turn(z):k=round(z/(np.pi/2));return k if abs(z-k*np.pi/2)<.02 else None
def gather(cell,new,things=False):
    "material file -> mesh of the whole cell; things = with its furniture, remade where we have it."
    sys.path[:0]=[str(R/'work/tiles'),str(R/'pipe/tiles')];import hlaalu;from draw import refs,get,rot,D;G={};made={};U=64/.9144
    def ry(a):c,s=np.cos(a),np.sin(a);return np.array([[c,0,-s],[0,1,0],[s,0,c]])
    for m,p,size in refs[cell]:
        n=m.split('\\')[-1][:-4]
        if not n.startswith('in_hlaalu'):
            if not things or 'marker' in n:continue
            A=ry(p[4])@rot(p[5]);w=R/f'props/{n}/art/mesh.npz'
            if new and w.exists():a=np.load(w);G.setdefault(str(R/f'out/textures/remake/{n}.png'),[]).append((a['v']*U*size@A.T+p[:3],a['n']@A.T,a['uv'],a['f']));continue
            for a in get(m):
                stem,im=D.texture(a['tex']);f=J/'old'/f'{stem}.png';f.parent.mkdir(parents=True,exist_ok=True);im.save(f);G.setdefault(str(f),[]).append((a['v']*size@A.T+p[:3],a['n']@A.T,np.stack([a['uv'][:,0],1-a['uv'][:,1]],1),a['f']))
            continue
        if new:
            if n not in hlaalu.TILES:continue
            if n not in made:made[n]=hlaalu.TILES[n]()
            q=made[n].turned(turn(p[5])).done()
            for k,a in q.items():G.setdefault(str(R/f'out/textures/remake/hlaalu/{k}.png'),[]).append((a['v']+p[:3],a['n'],np.stack([a['uv'][:,0],a['uv'][:,1]],1),a['f']))
        else:
            for a in get(m):
                stem,im=D.texture(a['tex']);f=J/'old'/f'{stem}.png';f.parent.mkdir(parents=True,exist_ok=True);im.convert('RGB').save(f);A=rot(p[5]);G.setdefault(str(f),[]).append((a['v']@A.T+p[:3],a['n']@A.T,np.stack([a['uv'][:,0],1-a['uv'][:,1]],1),a['f']))
    o=[]
    for f,L in G.items():
        b=np.cumsum([0]+[len(x[0]) for x in L]);o.append((f,*[np.concatenate([x[i] for x in L]) for i in range(3)],np.concatenate([x[3]+k for x,k in zip(L,b)])))
    return o
def shoot(cell,views,who=('old','new'),size=(1280,800),samples=96,things=False):
    import time;J.mkdir(parents=True,exist_ok=True)
    for w in who:
        o=gather(cell,w=='new',things);np.savez(J/f'{w}.npz',**{f'{i}_{k}':a for i,x in enumerate(o) for k,a in zip(('v','n','uv','f'),x[1:])});(J/f'{w}.json').write_text(json.dumps([(Path(x[0]).stem,x[0]) for x in o]))
    warm=(1.,.72,.42);(J/'job.json').write_text(json.dumps(dict(who=list(who),views={k:VIEWS[k] for k in views},size=size,samples=samples,exposure=1.6,lamps=[((0,-128,214),60,.05,warm),((-196,-326,138),12,.03,warm),((205,70,150),12,.03,warm)])))
    while 'blender.exe' in sp.run(['tasklist'],capture_output=True,text=True).stdout.lower():time.sleep(3)
    r=sp.run(['C:/Program Files/Blender Foundation/Blender 5.2/blender.exe','-b','--factory-startup','--python',__file__],capture_output=True,text=True);bad=[l for l in (r.stdout+r.stderr).splitlines() if 'Error' in l or 'Traceback' in l];print('\n'.join(bad[:6]) or 'shots done')
if __name__=='__main__':
    try:import bpy
    except ImportError:bpy=None
    if bpy:blender()
    else:a=sys.argv[1:];shoot("Balmora, Caius Cosades' House",[v for v in a if v in VIEWS] or list(VIEWS),[w for w in('old','new') if w in a] or ('old','new'),*(((880,550),32) if 'half' in a else ((1200,750),48)),things='things' in a)
