"""gutter.py IN.glb OUT.glb : fills the empty space between the patches of the skin texture with the colour of the nearest SKIN patch (never of a bolt, spark or other loose bright part).
Why: packing thins the mesh and slivers slip over the edge of a patch; if the filler there is white, dark creatures get torn white lines, and from far away the light bleeds into dark skin.
Loose parts keep a rim of 3 pixels of their own colour. The look of the finished model does not change by a pixel inside the patches. Also as a function: fill(g, V, S-masks) see below."""
import sys,io,os; sys.path.insert(0,'/home/user/saas-velocity-website/game/tools/forge')
import numpy as np; from PIL import Image; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc; from scipy.ndimage import distance_transform_edt as edt
from wonder import load, arr, store; import kit
def imgof(g,k): t=g['textures'][k['index']]; return g['images'][t.get('source',t.get('extensions',{}).get('EXT_texture_webp',{}).get('source'))]
def read(V,im): p=Image.open(io.BytesIO(V[im['bufferView']])); return np.asarray(p.convert('RGB')).astype(np.float32).copy(), (p.getchannel('A') if p.mode=='RGBA' else None)
def write(V,im,A,al=None):
    p=Image.fromarray(np.clip(A+.5,0,255).astype(np.uint8)); (p.putalpha(al) if al else None); o=io.BytesIO(); p.save(o,'WEBP',quality=94,method=4); V[im['bufferView']]=o.getvalue(); im['mimeType']='image/webp'
def masks(uv,f,skinface,S):
    z=np.zeros((len(uv),6),np.float32); return kit.raster(uv,f[skinface],z,S)[1].astype(bool), kit.raster(uv,f[~skinface],z,S)[1].astype(bool) if (~skinface).any() else np.zeros((S,S),bool)
def fill(g,V,m,uv,f,skinface,rim=3):
    pb=m['pbrMetallicRoughness']; done=set(); n=0
    for k in (pb.get('baseColorTexture'),pb.get('metallicRoughnessTexture'),m.get('normalTexture'),m.get('emissiveTexture')):
        if not k: continue
        im=imgof(g,k)
        if im['bufferView'] in done: continue
        done.add(im['bufferView']); A,al=read(V,im); S=A.shape[0]; sk,lo=masks(uv,f,skinface,S); r=max(1,round(rim*S/2048)); gap=~sk&~lo; dl=edt(~lo) if lo.any() else np.full((S,S),1e9); ds,ij=edt(~sk,return_indices=True); z=gap&~((dl<=r)&(dl<ds)); A[z]=A[ij[0][z],ij[1][z]]; n=z.mean()
        q=al is not None and np.asarray(al).copy()
        if al is not None: q[z]=q[ij[0][z],ij[1][z]]; al=Image.fromarray(q)
        write(V,im,A,al)
    return n
def parts(g,V,p):
    a=p['attributes']; v=arr(g,V,a['POSITION']).astype(float); uv=arr(g,V,a['TEXCOORD_0']).astype(float); f=arr(g,V,p['indices']).reshape(-1,3).astype(np.int64); _,inv=np.unique(np.round(v/2e-5).astype(np.int64),axis=0,return_inverse=True); inv=inv.ravel(); h=inv[f]; e=np.r_[h[:,:2],h[:,1:]]; k,L=cc(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(inv.max()+1,)*2),False); return v,uv,f,L[inv],k
if __name__=='__main__':
    g,V=load(sys.argv[1]); p=next(q for q in g['meshes'][0]['primitives'] if g['materials'][q['material']]['name']=='skin'); v,uv,f,L,k=parts(g,V,p); big=np.bincount(L).argmax(); print('texture refilled: %.0f %%'%(100*fill(g,V,g['materials'][p['material']],uv,f,L[f[:,0]]==big))); store(sys.argv[2],g,V)
