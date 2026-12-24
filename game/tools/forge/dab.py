"""dab.py: small flaws in the skin of a finished model. Paint, glow, shadow and surface direction of a spot are filled from the skin around it.
    from dab import dab; dab('x.glb', spots=[(x, y, z, radius), ...], auto=True)        after K.save(); spots are rest pose points
    python dab.py IN.glb OUT.glb "x,y,z,r x,y,z,r" auto                                  the same for a file that is finished already
auto = also finds the tiny black shadow flecks that the build sometimes leaves (a loose part that sat just above the skin) by itself."""
import sys, os, io; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
def dab(src, out=None, spots=(), auto=True):
    from wonder import load, arr, store; import kit; from PIL import Image; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc; from scipy.spatial import cKDTree
    if not os.path.exists(src): return  # a dry run saves nothing
    out = out or src
    g,V=load(src); p=next(q for q in g['meshes'][0]['primitives'] if g['materials'][q['material']]['name']=='skin'); a=p['attributes']; m=g['materials'][p['material']]
    v=arr(g,V,a['POSITION']).astype(float); nn=arr(g,V,a['NORMAL']).astype(np.float32).copy(); uv=arr(g,V,a['TEXCOORD_0']).astype(float); f=arr(g,V,p['indices']).reshape(-1,3).astype(np.int64)
    def img(k): t=g['textures'][k['index']]; return g['images'][t.get('source',t.get('extensions',{}).get('EXT_texture_webp',{}).get('source'))]
    def rd(im): return Image.open(io.BytesIO(V[im['bufferView']]))
    pb=m['pbrMetallicRoughness']; IM=dict(base=img(pb['baseColorTexture']),orm=img(pb['metallicRoughnessTexture']),glow=img(m['emissiveTexture']),norm=img(m['normalTexture'])); PC={k:rd(i) for k,i in IM.items()}; AL=PC['base'].getchannel('A') if PC['base'].mode=='RGBA' else None; X={k:np.asarray(q.convert('RGB')).astype(np.float32).copy() for k,q in PC.items()}; S=X['base'].shape[0]; print({k:x.shape[0] for k,x in X.items()})
    _,inv=np.unique(np.round(v/2e-5).astype(np.int64),axis=0,return_inverse=True); h=inv.ravel()[f]; n=h.max()+1; e=np.r_[h[:,:2],h[:,1:]]; lab=cc(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)),False)[1][inv.ravel()]; big=np.bincount(lab[f[:,0]]).argmax(); fb=f[lab[f[:,0]]==big]
    O,MK=kit.raster(uv,fb,np.c_[v,nn].astype(np.float32),S); M=MK.astype(bool); iy,ix=np.nonzero(M); P=O[iy,ix,:3].astype(float); N=O[iy,ix,3:6].astype(float); T=cKDTree(P); sp=[tuple(q) for q in spots]
    if auto:
        s=X['orm'].shape[0]; ao=X['orm'][iy*s//S,ix*s//S,0]; d=np.flatnonzero(ao<55); print('dark texels',len(d)); H=np.ptp(v[lab==big],0).max()
        if len(d):
            d=d[::max(1,len(d)//40000)]; r0=.030; Q=cKDTree(P[d]); ring=T.query_ball_point(P[d],r0*2,return_sorted=False) if len(d)<12000 else None; md=np.array([np.median(ao[q]) if len(q) else 0 for q in ring]) if ring is not None else np.array([np.median(ao[T.query_ball_point(x,r0*2)]) for x in P[d]]); d=d[md>150]
            if len(d):
                pr=cKDTree(P[d]).query_pairs(.012,output_type='ndarray'); L=cc(coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),(len(d),len(d))),False)[1] if len(pr) else np.arange(len(d))
                for i in np.unique(L):
                    q=P[d][L==i]
                    if len(q)<4: continue
                    c=q.mean(0); r=np.linalg.norm(q-c,axis=1).max(); print('fleck',c.round(3).tolist(),'r',round(r,3),len(q)); 
                    if r<.05: sp.append((*c,r*1.35+.008))
    TV=np.flatnonzero(lab==big); KV=cKDTree(v[TV]); u3=lambda x: x/(np.linalg.norm(x,axis=-1,keepdims=True)+1e-9)
    for x,y,z,r in sp:
        c=np.array([x,y,z]); i=np.array(T.query_ball_point(c,r)); w=np.array(T.query_ball_point(c,r*2.1)); w=w[np.linalg.norm(P[w]-c,axis=1)>r]; nm=u3(np.median(N[w],0)); w=w[N[w]@nm>.35]
        if not len(i) or len(w)<8: print('nothing at',c.round(3)); continue
        D,j=cKDTree(P[w]).query(P[i],k=min(40,len(w))); K=1/(D+r*.25)**2; K/=K.sum(1,keepdims=True); k=np.clip((r-np.linalg.norm(P[i]-c,axis=1))/(r*.35),0,1)[:,None]
        for q,t in X.items():
            s=t.shape[0]; yy,xx=iy*s//S,ix*s//S; new=np.einsum('ij,ijk->ik',K,t[yy[w]][:, :][np.arange(len(w)),:][j] if False else t[yy[w[j]],xx[w[j]]]) if q!='norm' else np.tile(np.float32([128,128,255]),(len(i),1)); t[yy[i],xx[i]]=t[yy[i],xx[i]]*(1-k)+new*k
            # one texel of border, so that the edge of a patch does not keep the flaw
            for ddx,ddy in ((1,0),(-1,0),(0,1),(0,-1)):
                a1,b1=np.clip(iy[i]+ddy,0,S-1),np.clip(ix[i]+ddx,0,S-1); o=~M[a1,b1]; ys,xs=a1[o]*s//S,b1[o]*s//S; t[ys,xs]=t[ys,xs]*(1-k[o])+new[o]*k[o]
        i=np.array(KV.query_ball_point(c,r)); w=np.array(KV.query_ball_point(c,r*2.1),int); w=w[np.linalg.norm(v[TV[w]]-c,axis=1)>r] if len(w) else w
        if len(i) and len(w)>5:
            w=w[nn[TV[w]]@nm>.35]; D,j=cKDTree(v[TV[w]]).query(v[TV[i]],k=min(10,len(w))); K=1/(D+r*.3)**2; K/=K.sum(1,keepdims=True); nn[TV[i]]=u3(np.einsum('ij,ijk->ik',K,nn[TV[w[j]]]))
        print('dabbed',c.round(3).tolist(),round(r,3),'corners',len(i))
    for k,t in X.items():
        q=Image.fromarray(np.clip(t+.5,0,255).astype(np.uint8)); (q.putalpha(AL) if k=='base' and AL else None); o=io.BytesIO(); q.save(o,'WEBP',quality=95 if k in('norm','orm') else 93,method=4); V[IM[k]['bufferView']]=o.getvalue(); IM[k]['mimeType']='image/webp'
    ac=g['accessors'][a['NORMAL']]; V[ac['bufferView']]=nn.astype(np.float32).tobytes(); ac['byteOffset']=0; store(out,g,V)
if __name__ == '__main__': dab(sys.argv[1], sys.argv[2], [tuple(map(float, q.split(','))) for q in (sys.argv[3] if len(sys.argv) > 3 else '').split()], 'auto' in sys.argv)
