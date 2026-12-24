"""Silverthrum, so that he reads in the game: pale face, burning eyes, silver back, light in the clefts from the chest into the arms, clean gutters."""
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gutter import *; from plans import ramp, hexc, noise3; from wonder import smooth; from scipy.spatial import cKDTree
g,V=load(sys.argv[1]); names=[g['nodes'][j]['name'] for j in g['skins'][0]['joints']]; p=next(q for q in g['meshes'][0]['primitives'] if g['materials'][q['material']]['name']=='skin'); a=p['attributes']; m=g['materials'][p['material']]; v,uv,f,L,k=parts(g,V,p); big=np.bincount(L).argmax(); sf=L[f[:,0]]==big
N=arr(g,V,a['NORMAL']).astype(float); J=arr(g,V,a['JOINTS_0']).astype(int); w=arr(g,V,a['WEIGHTS_0']).astype(float); gw=lambda *q: (w*np.isin(J,[i for i,n in enumerate(names) if n.startswith(q)])).sum(1)
# clefts between the billows: how far a point lies under the smoothed surface, fine and broad
_,inv=np.unique(np.round(v/2e-5).astype(np.int64),axis=0,return_inverse=True); inv=inv.ravel(); n=inv.max()+1; P0=np.zeros((n,3)); P0[inv]=v; N0=np.zeros((n,3)); np.add.at(N0,inv,N); N0/=np.linalg.norm(N0,axis=1,keepdims=True)+1e-9; h=inv[f[sf]]; e=np.r_[h[:,:2],h[:,1:],h[:,[2,0]]]; A_=coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(n,n)).tocsr(); dg=np.asarray(A_.sum(1)).ravel(); Q=P0.copy(); cl=[]
for i in range(1,161):
    Q=np.where(dg[:,None]>0,(A_@Q)/np.maximum(dg,1)[:,None],Q)
    if i in(24,160): cl.append((((Q-P0)*N0).sum(1)))
c1,c2=cl; sk=dg>0; print('clefts',np.percentile(c1[sk],[5,50,90,98]).round(4),np.percentile(c2[sk],[5,50,90,98]).round(4))
arm,head,trunk=gw('fa','fb'),gw('head','jaw'),gw('chest','spine','hips','tail'); a1=np.c_[v,N].astype(np.float32); a2=np.c_[c1[inv],c2[inv],arm,head,trunk,gw('jaw')].astype(np.float32)
bc,em=imgof(g,m['pbrMetallicRoughness']['baseColorTexture']),imgof(g,m['emissiveTexture']); A,al=read(V,bc); S=A.shape[0]; O1,M=kit.raster(uv,f[sf],a1,S); O2=kit.raster(uv,f[sf],a2,S)[0]; M=M.astype(bool); P,Nn=O1[M][:,:3].astype(float),O1[M][:,3:].astype(float); c1,c2,ar,hd,tr,jw=O2[M].astype(float).T
lin=lambda c: np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); sr=lambda t: np.where(t<=.0031308,t*12.92,1.055*np.maximum(t,1e-9)**(1/2.4)-.055); C=lin(A[M]/255.); mix=lambda a,b,t: a+(b-a)*np.asarray(t)[:,None]; lum=C@np.array([.3,.5,.2]); n1=noise3(P,3.,4)-.5; n2=noise3(P,14.,3)-.5; warm=smooth(1.02,1.35,C[:,0]/(C[:,2]+1e-4))
Z=C.copy(); G=np.zeros_like(C)
# the silver saddle: down to the middle of the flanks like on a real silverback, bright on top, steel in the folds
sad=smooth(1.18,1.62,P[:,1]-.30*np.clip(P[:,2],-1.2,.2)*-1*0+.16*n1+.10*(P[:,2]<-.5))*np.clip(tr+.55*ar*smooth(1.45,1.80,P[:,1]),0,1)*(1-hd)*(1-warm); q=lum[sad>.5]; lo,hi=np.percentile(q,[4,96]); u=np.clip((lum-lo)/(hi-lo),0,1); fold=smooth(.004,.030,c2)
SV=ramp(['#2c3354','#56628a','#8b98b8','#bcc7dc','#eaf0fa'],np.clip(.16+.62*u+.16*Nn[:,1]-.42*fold-.25*smooth(.0,.016,c1)+.16*n2+.14*smooth(1.6,2.5,P[:,1]),0,1)); Z=mix(Z,SV,sad*.94)
# face: ash pale skin round nose, muzzle and cheekbones; the sockets stay night
q=(P-np.array([0,1.64,.56]))/1.36; X=np.abs(q[:,0]); EY=np.array([.0870,.0300,.1285]); ed=np.linalg.norm(np.c_[X,q[:,1:]]-EY,axis=1)-.0515
fm=np.hypot(X/.150,(q[:,1]+.072)/.105)+.10*n2; fm=smooth(1.08,.80,fm)*smooth(.05,.13,q[:,2]); br=smooth(1.1,.8,np.hypot((X-.09)/.085,(q[:,1]-.100)/.030)+.12*n2)*smooth(.10,.16,q[:,2]); fm=np.maximum(fm,.55*br)*smooth(.004,.030,ed)*(hd>.5)*(1-warm); ql=lum[fm>.5]; lo,hi=np.percentile(ql,[6,96]); u=np.clip((lum-lo)/(hi-lo),0,1.1)
FC=ramp(['#1b173e','#5a5490','#a19acb','#d6d0ee','#eeebfa'],np.clip(.06+.80*u+.08*Nn[:,1],0,1)); Z=mix(Z,FC,fm*.86)
sp=np.exp(-np.clip(ed,0,None)/.020)*(q[:,2]>.05)*(hd>.5); Z=mix(Z,hexc('#ffb347'),sp*.30); G+=np.outer(sp*.34,hexc('#ff9a2a'))   # his eyes light their own sockets
# the storm inside: light stands in the clefts, strongest at the heart, down both arms to the fists
hrt=np.array([0,1.42,.22]); d=np.linalg.norm((np.c_[np.abs(P[:,0]),P[:,1:]]-hrt)*np.array([.85,1.,1.]),axis=1); at=np.linalg.norm(np.c_[np.abs(P[:,0]),P[:,1:]]-np.array([.56,1.45,.02]),axis=1)
cf=smooth(.0120,.0340,c1)*(1-.75*smooth(.035,.095,c2)); near=np.exp(-(d/.62)**2); far=np.exp(-(d/1.25)**2); st=np.clip(near+.50*far+ar*np.interp(at,[0,.5,1.1],[.75,.62,.30]),0,1)*(1-.80*hd); lt=cf*st*(1-.45*sad)
hot=mix(np.tile(hexc('#a65cff'),(len(P),1)),hexc('#ffb45a'),np.clip(near*1.5+.40*ar*np.exp(-at/.45),0,1)); Z=mix(Z,hot*.85+.06,lt*.42); G+=hot*(lt*.80)[:,None]; so=np.clip(near,0,1)*smooth(-.02,.02,c2)*(1-hd)*(1-.6*sad); G+=np.outer(so*.05,hexc('#ff9a4a'))
# one stroke down each upper arm: it joins the light of the shoulder to the bolts of the forearm
BV=v[L==big]; TB=cKDTree(BV); S0,E0,W0=np.array([.56,1.45,.02]),np.array([.88,.92,-.02]),np.array([.765,.345,.235])
def stroke(sg,seed):
    g_=np.random.default_rng(seed); out=[]; U=np.linspace(-.30,1.12,15); mid=[]
    for i,u in enumerate(U):
        c=S0+(E0-S0)*min(u,1.)+(W0-E0)*max(u-1.,0)*1.3; dr=np.array([.62,.10,.86]); dr=dr/np.linalg.norm(dr); q=c+dr*.34+np.array([g_.uniform(-.055,.055),0,g_.uniform(-.03,.03)])*(0 if i in(0,14) else 1); mid.append(BV[TB.query(q*np.array([sg,1,1]))[1]])
    def line(Q,r0,r1):
        for i in range(len(Q)-1):
            for t in np.linspace(0,1,10,endpoint=False): out.append((*(Q[i]+(Q[i+1]-Q[i])*t),r0+(r1-r0)*(i+t)/(len(Q)-1)))
    line(mid,.0085,.0060)
    for i in(3,6,9,11):
        q=mid[i]; d=np.array([g_.uniform(-.7,.7),-1.,g_.uniform(-.4,.4)]); d/=np.linalg.norm(d); br=[q]
        for j in range(1,5): z=q+d*.052*j+g_.normal(0,.016,3); br.append(BV[TB.query(z)[1]])
        line(br,.0048,.0012)
    return np.array(out)
for sg,seed in((1,4),(-1,9)):
    q=stroke(sg,seed); z_=(ar+tr>.5)&(P[:,0]*sg>.25)&(P[:,2]>-.5)&(hd<.5); d=np.full(len(P),9.); i=np.zeros(len(P),int); d[z_],i[z_]=cKDTree(q[:,:3]).query(P[z_],distance_upper_bound=.35,workers=2); i=np.minimum(i,len(q)-1); d=np.minimum(d,9.); r=q[i,3]; on=(ar+tr>.5)*(1-hd); core=smooth(1.25,.70,d/r)*on; hl=np.exp(-(d/.050)**1.3)*on; tp_=np.clip((P[:,1]-.95)/.7,0,1); wc=mix(np.tile(hexc('#c9a6ff'),(len(P),1)),hexc('#ffc070'),tp_); Z=mix(Z,wc*.9+.05,hl*.34); Z=mix(Z,hexc('#fff6e6'),core); G=G+wc*(hl*.36)[:,None]; G=mix(G,hexc('#fff0d4'),core*.95)
A[M]=sr(np.clip(Z,0,1))*255; write(V,bc,A,al); E,_=read(V,em); s=E.shape[0]
if s==S: E[M]=sr(np.clip(lin(E[M]/255.)+G,0,1))*255
else:
    full=np.zeros((S,S,3),np.float32); full[M]=G; r=S//s; W_=M.reshape(s,r,s,r).sum((1,3)); GG=full.reshape(s,r,s,r,3).sum((1,3))/np.maximum(W_,1)[...,None]; z=W_>0; E[z]=sr(np.clip(lin(E[z]/255.)+GG[z],0,1))*255
write(V,em,E)
# eyes: the iris burns a little more
me=next(q for q in g['materials'] if q['name']=='eye'); ie=imgof(g,me['emissiveTexture']); E,al2=read(V,ie); E=sr(np.clip(lin(E/255.)*1.8,0,1))*255; write(V,ie,E,al2)
print('texture refilled %.0f %%'%(100*fill(g,V,m,uv,f,sf))); store(sys.argv[2],g,V)
