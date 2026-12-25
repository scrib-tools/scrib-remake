"""photo_eevee.py [NAME...] [--to=pics]: the pictures of photo.py out of Blender's EEVEE on the graphics card, whole sets: NAME, _1.._3 and _old, _old1.._old3.
Same cameras, lamps, floor and tone curve as photo.py (read from there). Without names: every made model without NAME_old. Goes to work/eevee/, --maps makes the NAME_maps that are missing (photo.py's own function), --to=pics copies finished sets (pictures of a finished model stay, --over replaces them).
One Blender for all models; it is stopped while the game runs and goes on after."""
import sys,os,json,time
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parent.parent;W=R/'work/eevee';J=W/'job'
try:import bpy
except ImportError:bpy=None

# ---------------------------------------------------------------- inside Blender
def blender():
    import gpu
    from mathutils import Vector
    gpu.init();print('CARD',gpu.platform.vendor_get(),'|',gpu.platform.renderer_get(),'|',gpu.platform.backend_type_get(),flush=True)
    if any(x in gpu.platform.renderer_get().lower() for x in('llvm','software','basic render','swiftshader')):sys.exit('no graphics card')
    C=json.loads((J/'light.json').read_text());bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='BLENDER_EEVEE';e=s.eevee
    s.render.resolution_x=s.render.resolution_y=C['px'];s.render.resolution_percentage=100;s.render.filter_size=1.;f=s.render.image_settings;f.file_format='OPEN_EXR';f.color_mode='RGB';f.color_depth='16';f.exr_codec='ZIP'
    e.taa_render_samples=C['samples'];e.use_raytracing=True;e.ray_tracing_method='SCREEN';o=e.ray_tracing_options;o.resolution_scale='1';o.trace_max_roughness=.6;o.screen_trace_quality=.5;o.use_denoise=True
    e.fast_gi_method='GLOBAL_ILLUMINATION';e.fast_gi_resolution='1';e.use_shadows=True;e.shadow_ray_count=2;e.shadow_step_count=8;e.shadow_resolution_scale=1.
    def nodes(t):return t.nodes,lambda a,b:t.links.new(a,b)
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.sun_threshold=0;N,L=nodes(w.node_tree);g=N.new('ShaderNodeTexCoord');x=N.new('ShaderNodeSeparateXYZ');r=N.new('ShaderNodeMapRange');m=N.new('ShaderNodeMix');m.data_type='RGBA' # sky above, floor below
    r.inputs[1].default_value=-.15;r.inputs[2].default_value=.15;L(g.outputs['Generated'],x.inputs[0]);L(x.outputs[2],r.inputs[0]);L(r.outputs[0],m.inputs[0]);m.inputs[6].default_value=(*C['below'],1);m.inputs[7].default_value=(*C['sky'],1);L(m.outputs[2],N['Background'].inputs[0])
    for q in C['lamps']:
        l=bpy.data.lights.new('l','SUN');l.energy=q['irr'];l.color=q['col'];l.angle=q['angle'];l.specular_factor=q['spec'];l.use_shadow_jitter=True;l.shadow_filter_radius=1.;l.shadow_maximum_resolution=.0005
        o=bpy.data.objects.new('l',l);o.rotation_euler=(-Vector(q['dir'])).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(o)
    c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));s.collection.objects.link(c);s.camera=c;c.data.lens=85;c.data.sensor_width=36;c.data.clip_start=.02;c.data.clip_end=300
    bpy.ops.mesh.primitive_plane_add(size=120);floor=bpy.context.object;fm=bpy.data.materials.new('floor');fm.use_nodes=True;b=fm.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*C['floor'],1);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;floor.data.materials.append(fm)
    # the dark line where a thing touches the floor, as strong as photo.py draws it
    t=fm.node_tree;a=t.nodes.new('ShaderNodeAmbientOcclusion');a.inputs['Distance'].default_value=.07;a.inputs['Color'].default_value=(*C['floor'],1);h=t.nodes.new('ShaderNodeMath');h.operation='POWER';h.inputs[1].default_value=C['touch'];q=t.nodes.new('ShaderNodeVectorMath');q.operation='SCALE';q.inputs[0].default_value=C['floor'];t.links.new(a.outputs['AO'],h.inputs[0]);t.links.new(h.outputs[0],q.inputs['Scale']);t.links.new(q.outputs[0],b.inputs['Base Color'])
    def image(t,p,data=False,rep=False):
        q=t.nodes.new('ShaderNodeTexImage');q.image=bpy.data.images.load(str(p));q.image.alpha_mode='CHANNEL_PACKED';q.image.colorspace_settings.name='Non-Color' if data else 'sRGB';q.extension='REPEAT' if rep else 'EXTEND';return q
    def math(t,op,a,b,c=None):
        q=t.nodes.new('ShaderNodeMath');q.operation=op
        for i,v in enumerate((a,b,c)):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:t.links.new(v,q.inputs[i])
        return q.outputs[0]
    def times(t,col,k):
        q=t.nodes.new('ShaderNodeVectorMath');q.operation='SCALE';t.links.new(col,q.inputs[0]);t.links.new(k,q.inputs['Scale']);return q.outputs[0]
    def new():
        m=bpy.data.materials.new('m');m.use_nodes=True;m.use_backface_culling=True;m.use_backface_culling_shadow=False;return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
    def remake(k):
        m,t,b=new();L=t.links.new;T=R/'out/textures/remake';a=image(t,T/f'{k}.png');n=image(t,T/f'{k}_n.png',1);q=image(t,T/f'{k}_spec.png',1);x=t.nodes.new('ShaderNodeSeparateColor');L(q.outputs[0],x.inputs[0]);metal,rough,ao=x.outputs[:3]
        k1=math(t,'MULTIPLY_ADD',ao,.65,.35);k2=math(t,'MULTIPLY',ao,C['metal']);k0=math(t,'ADD',math(t,'MULTIPLY',k1,math(t,'SUBTRACT',1.,metal)),math(t,'MULTIPLY',k2,metal))
        L(times(t,a.outputs[0],k0),b.inputs['Base Color']);L(metal,b.inputs['Metallic']);L(math(t,'MAXIMUM',rough,.05),b.inputs['Roughness']);L(math(t,'MULTIPLY',ao,.5*C['matt']),b.inputs['Specular IOR Level'])
        x=t.nodes.new('ShaderNodeSeparateColor');y=t.nodes.new('ShaderNodeCombineColor');z=t.nodes.new('ShaderNodeNormalMap');L(n.outputs[0],x.inputs[0]);L(x.outputs[0],y.inputs[0]);L(math(t,'SUBTRACT',1.,x.outputs[1]),y.inputs[1]);L(x.outputs[2],y.inputs[2]);L(y.outputs[0],z.inputs['Color']);L(z.outputs[0],b.inputs['Normal']);return [m]
    def original(k,n):
        o=[]
        for i in range(n):
            m,t,b=new();L=t.links.new;p=J/f'{k}_{i}.png';a=image(t,p,0,1);L(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85;b.inputs['Specular IOR Level'].default_value=.5*C['matt']
            h=t.nodes.new('ShaderNodeMixShader');L(math(t,'GREATER_THAN',a.outputs[1],.4),h.inputs[0]);L(t.nodes.new('ShaderNodeBsdfTransparent').outputs[0],h.inputs[1]);L(b.outputs[0],h.inputs[2]);L(h.outputs[0],next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL').inputs[0]);o.append(m)
        return o
    for k in (J/'list.txt').read_text().split():
        t0=time.time();D=np.load(J/f'{k}.npz')
        for who in('new','old'):
            if who+'_v' not in D:continue
            v,f,uv,n=(D[f'{who}_{x}'] for x in('v','f','uv','n'));o0=D['o'];sc=float(D['sc']);v=(v-o0)*sc;me=bpy.data.meshes.new(k);me.from_pydata(v.tolist(),[],f.tolist());u=me.uv_layers.new(name='UVMap');me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
            ix=np.zeros(len(me.loops),'i4');me.loops.foreach_get('vertex_index',ix);u.data.foreach_set('uv',uv[ix].astype('f').ravel());me.update();me.normals_split_custom_set(n[ix].tolist())
            for m in(remake(k) if who=='new' else original(k,int(D['nt']))):me.materials.append(m)
            if who=='old':me.polygons.foreach_set('material_index',D['old_mat'].astype('i4'))
            ob=bpy.data.objects.new(k,me);s.collection.objects.link(ob);floor.location.z=(D[f'{who}_v'][:,2].min()-.0006-o0[2])*sc
            for i,(d,at,w_) in enumerate(zip(D['dir'],D['at'],D['w'])):
                d=Vector(d).normalized();c.location=Vector((at-o0)*sc)+d*float(w_)*sc*85/36*1.06;c.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s.render.filepath=str(J/'now.exr');bpy.ops.render.render(write_still=True);q=bpy.data.images.load(str(J/'now.exr'));z=np.empty(C['px']**2*4,'f');q.pixels.foreach_get(z);np.save(J/f'{k}_{who}{i}.npy',z.reshape(C['px'],-1,4)[::-1,:,:3].astype('e'));bpy.data.images.remove(q)
            bpy.data.objects.remove(ob);bpy.data.meshes.remove(me)
            for m in list(bpy.data.materials):
                if m!=fm:bpy.data.materials.remove(m)
            for i in list(bpy.data.images):bpy.data.images.remove(i)
        (J/f'{k}.done').write_text('');print('SHOT',k,'%.1fs'%(time.time()-t0),flush=True)

# ---------------------------------------------------------------- outside
def maps(k):
    "The sheet picture, made by photo.py's own function: its one() without the rest."
    import cv2 as cv,photo as P
    P.quiet();m=dict(np.load(R/f'props/{k}/art/mesh.npz'));lo,hi=m['v'].min(0),m['v'].max(0);e=np.sort(hi-lo);h=2*(e[2]>2.6*e[1]);d,c,z=P.views(m,lo,hi)[h];p=P.picture(m,P.sheets(k,P.S*P.SS*(2.5 if h>1 else 1)),P.shade_maps(P.cloud(m)),lo[2]-.0006,d,c,z,True)
    T=[cv.resize(x,(480,480),interpolation=cv.INTER_AREA) for x in p[1]];(W/f'{k}_maps.webp').write_bytes(cv.imencode('.webp',np.vstack([np.hstack(T[:3]),np.hstack(T[3:])])[:,:,::-1],[cv.IMWRITE_WEBP_QUALITY,74])[1].tobytes());print('MAPS',k,flush=True)
def main():
    sys.path.insert(0,str(R/'pipe'));import subprocess as sp,shutil,cv2 as cv,photo as P
    opt=dict(x[2:].split('=') for x in sys.argv[1:] if x[:2]=='--' and '=' in x);A=[x for x in sys.argv[1:] if x[0]!='-'];J.mkdir(parents=True,exist_ok=True);sides=['','_1','_2','_3','_old','_old1','_old2','_old3']
    A=A or [k for f in sorted((R/'data/made').glob('*.json')) for k in json.loads(f.read_text())['triangles'] if not (R/f'pics/{k}_old.webp').exists()]
    game=lambda:'bevyrrowind.exe' in sp.run(['tasklist','/FO','CSV','/NH'],capture_output=True,text=True,errors='replace').stdout.lower()
    if '--maps' in sys.argv: # only the sheet pictures that are missing; needs the processor, not the card
        for k in A:
            while game():time.sleep(10)
            if not any((d/f'{k}_maps.webp').exists() for d in(R/'pics',W)):maps(k)
        return
    if opt.get('to')=='pics': # whole sets only
        n=0
        for k in A:
            if all((W/f'{k}{x}.webp').exists() for x in sides) and any((d/f'{k}_maps.webp').exists() for d in(W,R/'pics')):
                n+=1;done=(R/f'pics/{k}_old.webp').exists() and '--over' not in sys.argv # a finished picture stays, only the missing ones are added
                if (W/f'{k}_maps.webp').exists() and not (R/f'pics/{k}_maps.webp').exists():shutil.copyfile(W/f'{k}_maps.webp',R/f'pics/{k}_maps.webp')
                [shutil.copyfile(W/f'{k}{x}.webp',R/f'pics/{k}{x}.webp') for x in sides[1:4]+sides[5:]+['','_old'] if not(done and (R/f'pics/{k}{x}.webp').exists())] # _old last: it says the set is there
            else:print('no whole set:',k)
        return print('copied',n,'sets')
    un=P.unit;g=lambda k,v:float(opt.get(k,v))
    # photo.py: a lamp gives the matt part c*e*w*2.2, a mirror sees a lobe of e*3.4 with 2.2/w^2 as its narrowness; a sun of Blender gives E/pi and the same light in the mirror
    lamps=[dict(dir=un(d).tolist(),irr=np.pi*e*w*2.2*g('lamp',1),col=c,angle=2*float(np.arctan(.95*w)),spec=1.407*w*g('spec',1)) for d,e,w,c in P.LAMPS]
    (J/'light.json').write_text(json.dumps(dict(px=int(P.S*P.SS),samples=int(g('samples',28)),lamps=lamps,sky=(P.SKY*g('sky',.95)).tolist(),below=(P.FLOOR*g('below',2.4)).tolist(),floor=P.FLOOR.tolist(),touch=g('touch',2),metal=g('metal',1.25),matt=g('matt',1.))))
    t0=time.time()
    for k in A if '--develop' not in sys.argv else []:
        m=dict(np.load(R/f'props/{k}/art/mesh.npz'));lo,hi=m['v'].min(0),m['v'].max(0);V=P.views(m,lo,hi);D={f'new_{x}':m[x] for x in('v','f','uv','n')};(J/f'{k}.done').unlink(missing_ok=True)
        if (R/f'morrowind/originals/{k}/{k}.obj').exists():
            o,T=P.original(k);D.update({f'old_{x}':o[x] for x in('v','f','uv','n','mat')},nt=len(T))
            for i,t in enumerate(T):cv.imwrite(str(J/f'{k}_{i}.png'),t)
        np.savez(J/f'{k}.npz',o=(lo+hi)/2,sc=2/np.linalg.norm(hi-lo),dir=[np.array(v[0],float) for v in V],at=[v[1] for v in V],w=[v[2] for v in V],**D)
    print('ready',len(A),'%.1fs'%(time.time()-t0),flush=True);todo=[] if '--develop' in sys.argv else A # --develop: only turn finished .npy into pictures
    while todo:
        while game():time.sleep(10)
        (J/'list.txt').write_text('\n'.join(todo));log=J/'blender.log'
        with open(log,'w') as l:p=sp.Popen([json.loads((R/'tool/settings.json').read_text())['blender'],'-b','--factory-startup','--python-exit-code','1','--python',str(Path(__file__).resolve())],stdout=l,stderr=sp.STDOUT,creationflags=0x4000 if os.name=='nt' else 0) # below normal: a build and the game come first
        hit=False
        while p.poll() is None:
            time.sleep(2)
            if game():hit=True;p.terminate();p.wait();print('stopped for the game',flush=True)
        print(''.join(x for x in open(log,errors='replace') if x.startswith(('CARD','SHOT','Error','Trace','WARN'))),end='',flush=True);left=[k for k in todo if not (J/f'{k}.done').exists()]
        if not hit and (p.returncode or left):print('Blender failed at',left[:1],'see',log);break
        todo=left
    for k in A:
        if not (J/f'{k}.done').exists():continue
        for who,x in(('new',sides[:4]),('old',sides[4:])):
            for i,y in enumerate(x):
                f=J/f'{k}_{who}{i}.npy'
                if f.exists():im=cv.resize(np.load(f).astype('f'),(P.S,P.S),interpolation=cv.INTER_AREA);(W/f'{k}{y}.webp').write_bytes(cv.imencode('.webp',np.uint8(255*P.tone(im))[:,:,::-1],[cv.IMWRITE_WEBP_QUALITY,78])[1].tobytes())
    print('all','%.1fs'%(time.time()-t0))
blender() if bpy else main()
