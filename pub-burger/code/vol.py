# vol de camera entre les ingredients : x = secondes de vol (0 -> LV), depart et arrivee = image 66 du film (scene t=3.1)
import numpy as np
LV=6.25;TB=3.1
sm=lambda x,a,b:(lambda u:u*u*u*(u*(6*u-15)+10))(max(0,min(1,(x-a)/(b-a))))
def tobj(x):
    # temps des ingredients : ralentit d'un coup, derive a peine, repart ; revient exactement a TB
    q=.6;h=.28;s=-2*h/(LV-2*q);H=lambda u,p0,m0,p1,m1,d:(2*u**3-3*u*u+1)*p0+(u**3-2*u*u+u)*m0*d+(-2*u**3+3*u*u)*p1+(u**3-u*u)*m1*d
    if x<q:return TB+H(x/q,0,1,h,s,q)
    if x>LV-q:return TB+H((x-LV+q)/q,-h,s,0,1,q)
    return TB+h+s*(x-q)
env=lambda x:sm(x,.05,1.1)*(1-sm(x,4.7,6.1))
# x, position, cible, focale, ouverture, roulis
VK=[(0,(-1.3,-6.2,1.9),(0,0,1.95),44,4,0,6.335),(.55,(-.55,-4.1,2.0),(0,.2,2.0),36,5,0,4.0),(.95,(-.06,-1.95,2.05),(.02,.8,2.14),28,9,-3,1.6),(1.3,(.0,-.98,2.07),(.01,1.0,2.20),24,13,-4,.85),(1.68,(.02,-.22,2.12),(.0,1.3,2.36),22,13,-1,.95),(2.05,(.0,.62,2.28),(-.05,1.55,2.72),22,12,5,.9),
 (2.27,(-.08,1.0,2.40),(-.85,1.45,3.0),22,12,9,1.0),(2.47,(-.17,1.32,2.52),(-.80,.75,3.02),23,11,10,1.0),(2.72,(-.16,1.62,2.68),(-.12,.45,3.03),23,11,9,1.3),(3.15,(.45,1.90,2.94),(0,0,3.05),24,10,7,1.6),(3.65,(1.60,1.05,3.10),(0,0,3.05),24,10,6,1.5),(4.15,(1.84,-.45,3.16),(0,0,3.02),25,9,5,1.5),(4.65,(.95,-1.95,3.02),(0,0,2.85),28,8,3,1.8),(5.25,(-.45,-3.9,2.5),(0,0,2.3),35,6,1,3.7),(LV,(-1.3,-6.2,1.9),(0,0,1.95),44,4,0,6.335)]
def spl(T,Y,v0=0,v1=0):
    n=len(T);h=np.diff(T);A=np.zeros((n,n));r=np.zeros((n,)+Y.shape[1:]);A[0,0]=2*h[0];A[0,1]=h[0];r[0]=6*((Y[1]-Y[0])/h[0]-v0);A[-1,-1]=2*h[-1];A[-1,-2]=h[-1];r[-1]=6*(v1-(Y[-1]-Y[-2])/h[-1])
    for i in range(1,n-1):A[i,i-1]=h[i-1];A[i,i]=2*(h[i-1]+h[i]);A[i,i+1]=h[i];r[i]=6*((Y[i+1]-Y[i])/h[i]-(Y[i]-Y[i-1])/h[i-1])
    m=np.linalg.solve(A,r)
    def f(x):
        i=int(np.clip(np.searchsorted(T,x)-1,0,n-2));a,b=T[i+1]-x,x-T[i];return (m[i]*a**3+m[i+1]*b**3)/(6*h[i])+(Y[i]/h[i]-m[i]*h[i]/6)*a+(Y[i+1]/h[i]-m[i+1]*h[i]/6)*b
    return f
_T=np.array([k[0] for k in VK],float);_V0=np.zeros(10);_V0[1]=.64;_V1=np.zeros(10);_V1[1]=1.04
_V=spl(_T,np.array([[*k[1],*k[2],math.log(k[3]),math.log(k[4]),k[5],math.log(k[6])] for k in VK],float),_V0,_V1)
def vcam(x):
    v=_V(min(LV,max(0,x)));return Vector(v[:3]),Vector(v[3:6]),math.exp(v[6]),math.exp(v[7]),math.radians(v[8]),math.exp(v[9])
# ecartement des ingredients pendant le vol (dx,dy,dz)
VE={'to2':(.98,.30,-.30),'on0':(-.52,1.25,.50),'on1':(.38,-.25,.10),'on2':(-.45,-.35,.15),'pi4':(-.10,1.35,.12),'on4':(.62,-.1,-.12),'on5':(-.25,-.38,-.15),'le0':(0,0,.10),'le1':(0,0,.10),'top':(0,0,.28),'ch1':(0,0,-.10),'patty':(0,0,-.12),'bot':(0,0,-.10),'pi0':(-.42,0,-.22),'pi1':(.38,.05,-.18)}
XR=2.05
# pieces placees par le vol : position visee, normale visee, echelle
VT={'to0':((-.50,-.36,2.02),(.80,-.58,.12),1.18),'to1':((.52,-.30,2.12),(-.80,-.58,.05),1.18)}
_p=vcam(XR)[0];_n=(vcam(XR+.05)[0]-vcam(XR-.05)[0]).normalized();VT['on3']=(tuple(_p),tuple(_n),1.22)
def vobj(x):
    w=env(x)
    for k,o in VE.items():PC[k].location=Vector(PC[k].location)+Vector(o)*w
    u=sm(x,.05,1.05)*(1-sm(x,4.7,6.1))
    for k,(p,n,e) in VT.items():
        g=PC[k];q0=g.rotation_euler.to_quaternion();z=q0@Vector((0,0,1));n=Vector(n).normalized()
        if z.dot(n)<0:n=-n
        q1=z.rotation_difference(n)@q0;g.location=Vector(g.location).lerp(Vector(p),u);g.rotation_euler=q0.slerp(q1,u).to_euler('XYZ',g.rotation_euler);s=1+(e-1)*u;g.scale=(s,s,s)
