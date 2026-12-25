"""blender -b --python shade.py -- NAME... : soft shade (occlusion) of every texel, on the card. Writes props/NAME/art/Body_ao.npy."""
import bpy,sys,json,time,numpy as np
from pathlib import Path
R=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(R/'tool/kit'));from device import gpu
for k in sys.argv[sys.argv.index('--')+1:]:
    a=R/'props'/k/'art';f=a/'Body_ao.npy'
    if f.exists() and float(np.load(f)[np.load(a/'Body_on.npy')].astype('f').std())>.005:continue # done before Blender was stopped; prep.py deletes it
    t=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;on=gpu(sc);m=np.load(a/'mesh.npz');N=json.loads((a.parent/'model.json').read_text())['sheets']['Body'];v,f,uv=m['v'],m['f'],m['uv']
    me=bpy.data.meshes.new(k);me.from_pydata(v.tolist(),[],f.tolist());u=me.uv_layers.new(name='u');u.data.foreach_set('uv',uv[f.reshape(-1)].astype('f').ravel());me.polygons.foreach_set('use_smooth',[True]*len(f));me.normals_split_custom_set_from_vertices(m['n'].tolist());o=bpy.data.objects.new(k,me);sc.collection.objects.link(o)
    mt=bpy.data.materials.new('m');mt.use_nodes=True;i=bpy.data.images.new('ao',N,N,float_buffer=True,is_data=True);n=mt.node_tree.nodes.new('ShaderNodeTexImage');n.image=i;mt.node_tree.nodes.active=n;me.materials.append(mt)
    w=bpy.data.worlds.new('w');sc.world=w;size=float(np.ptp(v,0).max());w.light_settings.distance=max(.03,min(.16,size*.18));k.startswith(('contain_','furn_')) and bpy.ops.mesh.primitive_plane_add(size=6,location=(0,0,float(v[:,2].min())-.0005)) # things carried in the hand get no floor: their underside is seen too
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;sc.cycles.samples=64;bpy.ops.object.bake(type='AO',margin=4,margin_type='EXTEND');q=np.zeros(N*N*4,'f');i.pixels.foreach_get(q);q=q.reshape(N,N,4)[::-1,:,0];np.save(a/'Body_ao.npy',q.astype('f2'));print('SHADED',k,on,'mean %.2f'%q.mean(),'%.1fs'%(time.time()-t),flush=True)
