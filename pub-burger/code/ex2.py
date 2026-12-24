# exemples des 4 etapes (forme, matiere, lumiere, camera) : gros plan qui se transforme. t = etape*100 + secondes dans l'etape
EXW,EXH=int(os.environ.get('EXW','900')),int(os.environ.get('EXH','1100'));S.render.resolution_x=EXW;S.render.resolution_y=EXH
_pose=pose;QC=Vector((0,0,1.47))
EL={n:(bpy.data.objects[n],bpy.data.objects[n].data.energy) for n in('cle','contre','contre2','face','amb') if n in bpy.data.objects}
LON=(.32,.57,.82) # instants (s) ou s'allument les trois lampes
def excam(k,u):
    # orbite lente et continue ; a l'etape camera : plan fixe, puis on plonge vers le fromage
    x=(k*1.25+u) if k<3 else 3.75;a=lp(-.47,-.27,x/3.75);R=3.72;z=1.95;q=QC.copy();L=66;fo=R-.60;f=1.0
    if k==3:
        m=sg(u,.30,1.45);m=m*m*(3-2*m)*.75+m*.25 if u>.30 else 0
        a-=.50*m;R-=1.15*m;z-=.22*m;q+=Vector((-.02,0,-.24))*m;L-=6*m;fo=R-.60;f=lp(1.0,.95,m)
    return Vector((math.sin(a)*R,-math.cos(a)*R,z)),q,L,f,fo
def pose(t):
    k=min(3,int((t+.5)//100));u=t-100*k;_pose(4.5+.5*(k*1.25+u));p,q,L,f,fo=excam(k,u)
    cam.location=p;d=q-p;cam.rotation_mode='QUATERNION';cam.rotation_quaternion=d.to_track_quat('-Z','Y');cam.data.lens=L;cam.data.dof.focus_distance=fo;cam.data.dof.aperture_fstop=f
    if PASS=='beau':
        on=[1,1,1] if k==3 else [sg(u,x-.03,x+.09) for x in LON]
        for n,w_ in zip(('cle','contre','contre2'),on):EL[n][0].data.energy=EL[n][1]*w_*(2.3 if n=='contre2' else 1)
        g=.10+.90*on[2];EL['face'][0].data.energy=EL['face'][1]*(.12+.38*on[2]);EL['amb'][0].data.energy=EL['amb'][1]*g
def flou(t):return PASS=='beau' and t>=300.25
