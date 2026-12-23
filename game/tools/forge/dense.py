"""More texture for small parts that the camera comes close to. A big winged creature spends its picture on feathers, and a beak gets so few pixels that fine lines in it turn into blots and seams show.

    from dense import dense
    dense(K, beak=4., beaklo=4., gape=3.)      # just before K.save(); names of colours made with K.pal, how many times larger than life they lie in the texture
"""
import numpy as np
import kit
def dense(K, **times):
    done_, unwrap_, last = kit.Mesh.done, kit.unwrap, {}
    def done(M): r = done_(M); last['r'] = r; return r
    def unwrap(vs, f, n, tex):
        v, _, mat, sl, _ = last['r']; vs = vs.copy(); hard = np.asarray(mat) == 8; pal = np.floor(np.asarray(sl, float) / 2 + 1e-6).astype(int)
        for name, k in times.items():
            q = hard & (pal == int(K.T(name)))
            if q.any(): c = v[q].mean(0); vs[q] = c + (v[q] - c) * k
        kit.Mesh.done, kit.unwrap = done_, unwrap_; return unwrap_(vs, f, n, tex)
    kit.Mesh.done, kit.unwrap = done, unwrap
