"""eyehold.py IN.glb OUT.glb : the skin round each eye moves with the bone of the eye, so that it never slides over the eye when head, jaw or neck turn.
Full hold within 1.1 eye radii, softly fading to none at 2.0. Points that hang less than .15 on that bone (veils, paws in front of the face) stay as they are. Only weights change, no shape, no colour. Creatures with painted eyes are left as they are."""
import json,struct,sys,numpy as np
TT={5121:np.uint8,5123:np.uint16,5126:np.float32};C={'VEC3':3,'VEC4':4}
def hold(src,dst,a0=1.1,a1=2.0):
    b=bytearray(open(src,'rb').read());n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);off=28+n
    def acc(i):
        a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];d=np.dtype(TT[a['componentType']]);c=C[a['type']]
        assert v.get('byteStride') in (None,d.itemsize*c),'interleaved'
        return np.frombuffer(b,d,a['count']*c,off+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,c)
    E=[];S=[]
    for m in j['meshes']:
        for p in m['primitives']:
            q=p['attributes']
            if 'WEIGHTS_0' not in q: continue
            (E if j['materials'][p['material']].get('name')=='eye' else S if j['materials'][p['material']].get('name')=='skin' else []).append(tuple(acc(q[k]) for k in('POSITION','JOINTS_0','WEIGHTS_0')))
    if not E: return 'painted eyes, nothing done'
    P,JE,WE=[np.concatenate([e[k] for e in E]) for k in range(3)];h=len(P)//2;done=0
    for Q,Jq,Wq in((P[:h],JE[:h],WE[:h]),(P[h:],JE[h:],WE[h:])):
        c=Q.mean(0);r=np.linalg.norm(Q-c,axis=1).max();tot=np.bincount(Jq.ravel(),Wq.ravel().astype(float));bone=int(tot.argmax())
        if tot[bone]/tot.sum()<.99: return 'eye hangs on several bones, nothing done'
        for SP,SJ,SW in S:
            d=np.linalg.norm(SP-c,axis=1)/r;full=np.iinfo(SW.dtype).max if SW.dtype.kind=='u' else 1.;k=np.where((d<a1)&(((SJ==bone)*(SW/full)).sum(1)>.15))[0]
            if not len(k): continue
            t=np.clip((a1-d[k])/(a1-a0),0,1);t=t*t*(3-2*t)
            w=SW[k].astype(float)/full;J_=SJ[k].astype(int);has=(J_==bone)&(w>0);w*=(1-t)[:,None]
            slot=np.where(has.any(1),has.argmax(1),w.argmin(1));rr=np.arange(len(k));new=~has.any(1);w[rr[new],slot[new]]=0;J_[rr[new],slot[new]]=bone;w[rr,slot]+=t;w/=w.sum(1,keepdims=True)
            SJ[k]=J_.astype(SJ.dtype)
            if full==1: SW[k]=w
            else: q=np.round(w*full);q[rr,q.argmax(1)]+=full-q.sum(1);SW[k]=q
            done+=len(k)
    open(dst,'wb').write(b);return f'{done} skin points hold to the eye'
if __name__=='__main__': print(hold(*sys.argv[1:3]))
