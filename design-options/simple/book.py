import bpy, math, sys
from mathutils import Vector
shot,W,H,SAMP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
S="/tmp/claude-0/s/395872865458/scratchpad/v3/"
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
w,h,d=6.0,9.0,.53; t=.014
def mat(name,col,rough=.5,spec=.35):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough; b.inputs["Specular IOR Level"].default_value=spec; return m,b
def lin(hexs): 
    f=lambda c:(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4); return tuple(f(int(hexs[i:i+2],16)/255) for i in(0,2,4))
# materials
cov,b=mat("cover",(1,1,1),.6,.14); nt=cov.node_tree; im=nt.nodes.new("ShaderNodeTexImage"); im.image=bpy.data.images.load("/home/user/brandonmiller.co/assets/img/cover.webp"); im.interpolation="Cubic"; nt.links.new(im.outputs[0],b.inputs["Base Color"])
back,_=mat("back",lin("fdf6ed"),.6,.14)
pag,b=mat("pages",lin("f4efe4"),.9,.1); nt=pag.node_tree
tc=nt.nodes.new("ShaderNodeTexCoord"); mp=nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(.35,.35,190); ns=nt.nodes.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value=1.0; ns.inputs["Detail"].default_value=3
rp=nt.nodes.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].position=.3; rp.color_ramp.elements[0].color=(*lin("d9d2c2"),1); rp.color_ramp.elements[1].position=.62; rp.color_ramp.elements[1].color=(*lin("faf6ec"),1)
nt.links.new(tc.outputs["Object"],mp.inputs[0]); nt.links.new(mp.outputs[0],ns.inputs[0]); nt.links.new(ns.outputs[0],rp.inputs[0]); nt.links.new(rp.outputs[0],b.inputs["Base Color"])
bp=nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.25; bp.inputs["Distance"].default_value=.01; nt.links.new(ns.outputs[0],bp.inputs["Height"]); nt.links.new(bp.outputs[0],b.inputs["Normal"])
root=bpy.data.objects.new("book",None); sc.collection.objects.link(root)
def box(n,sx,sy,sz,loc,m,bev=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=n; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(scale=True,location=False); o.data.materials.append(m); o.parent=root
    if bev: q=o.modifiers.new("b","BEVEL"); q.width=bev; q.segments=4
    return o
# book lies in XY, thickness Z, spine at -x
box("pages",w-.03,h-.0,d-2*t,(.008,0,0),pag)
def cover_sheet(z,m,front):
    N=60; import bmesh; bm=bmesh.new(); uv=bm.loops.layers.uv.new()
    def prof(x):  # gentle crease beside the spine, faint lift at the open edge
        c=-.012*math.exp(-((x+w/2-.32)/.045)**2); l=.05*max(0,(x)/(w/2))**3
        return c+(l if front else 0)
    vs=[]
    for top in(0,1):
        row=[]
        for i in range(N+1):
            x=-w/2+w*i/N; row.append([bm.verts.new((x,y,z+(prof(x) if front else 0)+(t if top else 0))) for y in(-h/2,h/2)])
        vs.append(row)
    for i in range(N):
        for top in(0,1):
            a,b_=vs[top][i],vs[top][i+1]; f=bm.faces.new((a[0],b_[0],b_[1],a[1]) if top else (a[0],a[1],b_[1],b_[0])); f.smooth=True
            for lp in f.loops: lp[uv].uv=((lp.vert.co.x+w/2)/w,(lp.vert.co.y+h/2)/h)
        for k in(0,1):
            f=bm.faces.new((vs[0][i][k],vs[0][i+1][k],vs[1][i+1][k],vs[1][i][k])); 
            for lp in f.loops: lp[uv].uv=(.01,.01)
    for i in(0,N):
        f=bm.faces.new((vs[0][i][0],vs[0][i][1],vs[1][i][1],vs[1][i][0]))
        for lp in f.loops: lp[uv].uv=(.01,.01)
    bm.normal_update(); me=bpy.data.meshes.new("c"); bm.to_mesh(me); o=bpy.data.objects.new("c",me); sc.collection.objects.link(o); me.materials.append(m); o.parent=root
cover_sheet(d/2-t,cov,True); cover_sheet(-d/2,back,False)
box("spine",t*1.6,h,d,(-w/2,0,0),back,.006)
# floor catches only shadow
bpy.ops.mesh.primitive_plane_add(size=200); fl=bpy.context.object; fl.is_shadow_catcher=True
def light(loc,size,power,target=(0,0,0),col=(1,1,1),sy=None):
    l=bpy.data.lights.new("l","AREA"); l.size=size; l.energy=power; l.color=col
    if sy: l.shape="RECTANGLE"; l.size_y=sy
    o=bpy.data.objects.new("l",l); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); sc.collection.objects.link(o)
wd=bpy.data.worlds.new("w"); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes["Background"].inputs[0].default_value=(.93,.96,1,1)
cam=bpy.data.cameras.new("c"); co=bpy.data.objects.new("c",cam); sc.collection.objects.link(co); sc.camera=co
def look(loc,tgt,lens): co.location=loc; co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); cam.lens=lens
if shot=="stand":   # upright, turned to show the page edge
    root.rotation_euler=(math.radians(90),0,math.radians(-27)); root.location=(0,0,h/2+.002)
    look((3.2,-34,7.4),(.55,0,4.2),98)
    light((-13,-15,19),9,2700,(0,0,4),(1,.98,.945)); light((16,-12,9),12,620,(0,0,4),(.93,.96,1)); wd.node_tree.nodes["Background"].inputs[1].default_value=.62
else:               # lying on a table by a window
    root.rotation_euler=(0,0,math.radians(-14)); root.location=(0,0,d/2+.001)
    look((1.2,-15.5,24),(.75,-.75,0),76)
    light((-15,11,13),6,2650,(0,0,0),(1,.975,.935)); light((14,-10,16),14,640,(0,0,0),(.93,.96,1)); wd.node_tree.nodes["Background"].inputs[1].default_value=.6
r=sc.render; r.engine="CYCLES"; sc.cycles.samples=SAMP; sc.cycles.use_denoising=True; r.film_transparent=True; r.resolution_x=W; r.resolution_y=H; r.threads_mode="FIXED"; r.threads=4
sc.view_settings.view_transform="Standard"; r.image_settings.file_format="PNG"; r.image_settings.color_mode="RGBA"; r.filepath=f"{S}img/{shot}.png"; bpy.ops.render.render(write_still=True)
