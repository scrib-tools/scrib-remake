"""blender -b --python shots.py -- NAME... : old and new from the same cameras in the same light, the new one read from the game's own files in out/. Writes props/NAME/{old,new}{0,1}.png and new2.png (close)."""
import bpy,sys,json,time,numpy as np
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(R/'tool/kit'));from device import gpu
J=json.loads((R/'morrowind/originals/models.json').read_text())
def scene():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;gpu(s);s.cycles.samples=48;s.cycles.use_denoising=True;s.render.resolution_x=s.render.resolution_y=760;s.view_settings.view_transform='AgX';s.view_settings.exposure=.35
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.16,.18,.21,1);return s
def light(s,c,e):
    for d,p,z,col in(((-.9,-1,1.2),95,.9,(1,.93,.84)),((1.2,-.5,.6),28,1.2,(.75,.85,1)),((.5,1.2,1.1),60,.7,(1,.95,.9))):
        l=bpy.data.lights.new('l','AREA');l.energy=p*e*e;l.size=z*e;l.color=col;o=bpy.data.objects.new('l',l);o.location=c+Vector(d)*1.6*e;o.rotation_euler=(-Vector(d)).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(o)
def cam(s,c,d,w,f):
    d=Vector(d).normalized();q=bpy.data.objects.new('c',bpy.data.cameras.new('c'));s.collection.objects.link(q);s.camera=q;q.data.lens=85;q.data.clip_start=.001;q.location=c+d*w*85/36*1.06;q.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s.render.filepath=str(f);bpy.ops.render.render(write_still=True)
for k in sys.argv[sys.argv.index('--')+1:]:
    n2=R/'props'/k/'new2.png'
    if n2.exists() and n2.stat().st_mtime>(R/f'out/textures/remake/{k}.png').stat().st_mtime:continue # already made from this paint
    t=time.time();j=J[k];lo,hi=Vector(j['min']),Vector(j['max']);c=(lo+hi)/2;e=max(hi-lo);D=(hi-lo).length;thin=(hi-lo).z<.25*max((hi-lo).x,(hi-lo).y);V=[(-.5,-1,.45),(.6,-.8,.75)] if not thin else [(-.25,-.45,1),(.5,-.6,.8)]
    for who in('old','new'):
        s=scene();light(s,c,e);bpy.ops.mesh.primitive_plane_add(size=30*e,location=(0,0,lo.z-.0006));g=bpy.data.materials.new('floor');g.use_nodes=True;b=g.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.11,.105,.1,1);b.inputs['Roughness'].default_value=.8;bpy.context.object.data.materials.append(g)
        if who=='old':
            bpy.ops.wm.obj_import(filepath=str(R/'morrowind/originals'/k/(k+'.obj')),up_axis='Z',forward_axis='Y')
            for m in bpy.data.materials:
                b=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
                if b and m.name!='floor':b.inputs['Roughness'].default_value=.85;b.inputs['Specular IOR Level'].default_value=.18 # as the game shows them (map_ab.rs PLAIN_*: F0 = .16 * .3^2)
        else:
            rel=j['model'].replace('\\','/');bpy.ops.import_scene.gltf(filepath=str(R/'out/meshes'/(rel[:-4]+'.glb')));o=next(q for q in bpy.context.selected_objects if q.type=='MESH');m=o.data.materials[0];T=m.node_tree;L=T.links.new;b=next(q for q in T.nodes if q.type=='BSDF_PRINCIPLED')
            def pic(x):q=T.nodes.new('ShaderNodeTexImage');q.image=bpy.data.images.load(str(R/f'out/textures/remake/{k}{x}.png'));q.image.colorspace_settings.name='Non-Color';return q
            a=pic('_n');x=T.nodes.new('ShaderNodeSeparateColor');y=T.nodes.new('ShaderNodeCombineColor');i=T.nodes.new('ShaderNodeMath');i.operation='SUBTRACT';i.inputs[0].default_value=1.;n=T.nodes.new('ShaderNodeNormalMap');L(a.outputs[0],x.inputs[0]);L(x.outputs[0],y.inputs[0]);L(x.outputs[1],i.inputs[1]);L(i.outputs[0],y.inputs[1]);L(x.outputs[2],y.inputs[2]);L(y.outputs[0],n.inputs[1]);L(n.outputs[0],b.inputs['Normal'])
            a=pic('_spec');x=T.nodes.new('ShaderNodeSeparateColor');L(a.outputs[0],x.inputs[0]);L(x.outputs[0],b.inputs['Metallic']);L(x.outputs[1],b.inputs['Roughness'])
        for i,d in enumerate(V):cam(s,c,d,D*.98,R/'props'/k/f'{who}{i}.png')
        if who=='new':H=(hi-lo).z;tall=k.startswith('light_') and H>3*max((hi-lo).x,(hi-lo).y)*.72;cam(s,Vector((c.x,c.y,hi.z-.13*H)) if tall else c+Vector((0,0,.22*H)),(-.35,-1,.55),D*(.26 if tall else .42),R/'props'/k/'new2.png')
    print('SHOT',k,'%.1fs'%(time.time()-t),flush=True)
