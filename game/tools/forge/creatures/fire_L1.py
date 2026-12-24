"""FIRE L1. ASHENARA, the Bird That Begins Again.
ONE IDEA: one bird at every age at once. White fire at the heart, golden prime in the great wings, young red behind it, chick's ash at the last feathers, and out of the ash it begins again.
Impossible body: its feathers are the hours of a fire; the breast stands open and the white heart shines out; seven comets, its seven earlier lives, follow on long threads, each one cooler than the last.
Animal family: phoenix: slender neck, crown of plumes, four vast wings.
FACE: calm, narrow, ancient and kind; magenta eyes with a ring of gold.
ITS RING: the circle of rebirth: wings, train and comets close to one great ring round the heart. MOTIF: the flame feather. Big: wings. Medium: train. Small: breast.
COLOUR: white-gold, orange, magenta, ash lilac.
DIFFERS from the class: the only one with four wings and in free flight; light ordered by age from white to ash; vast and weightless.
Power: the white heart in the breast, White Heart / Begin Again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
import kit as kit_
from PIL import Image
from scipy.ndimage import gaussian_filter
PI = np.pi; GLOW = '#ffd890'
K = Beast('fire_L1'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.60, .46, .62); K.lift = .30
H = K.H = .84; K.S, K.L = 1.9, .4; HC = K.hc = V(0, 2.690, .440); h = K.h; e, c = K._e, K._c; BC = V(0, 1.900, .0); R0 = rot(-52); FW, UP = R0 @ V(0, 0, 1), R0 @ V(0, 1, 0)
B('root', None, [0, 0, 0]); B('hips', 'root', BC - FW * .16); B('spine', 'hips', BC); B('chest', 'spine', BC + FW * .14)
b.ell('spine', BC, [.182, .175, .310], .09, R0); b.ell('chest', BC + FW * .15 - UP * .040, [.200, .188, .225], .09, R0); b.ell('chest', BC + FW * .10 + UP * .09 + V(.090, 0, 0), [.085, .080, .170], .07, R0); b.cap('hips', BC - FW * .16, BC - FW * .46, .130, .036, .12)      # a deep breast with the muscles that carry four wings
NP = [BC + FW * .22, V(0, 2.17, .235), V(0, 2.34, .130), V(0, 2.50, .135), V(0, 2.62, .265), V(0, 2.645, .372)]; NL = K.spine(['neck', 'neck1', 'neck2', 'neck3'], 'chest', NP, [.182, .148, .108, .086, .080, .080], .08); B('head', 'neck3', HC + V(0, -.01, -.06)); B('jaw', 'head', HC + V(0, -.04, .02)); K.nline = NL; K.bline = catmull([BC + FW * .25, BC, BC - FW * .42], 40); K.nk = [NP[0], HC]; K.nb = NP[0]; K.tail = [BC - FW * .4, BC - FW * .6]
# a crowned eagle's skull with a crane's length: flat crown, long face, a keen bony ridge that shades the eye
e('head', (0, .022, -.07), (.100, .088, .240), .06); c('neck3', (0, -.020, -.08), (0, -.240, -.350), .080, .100, .10); c('neck3', (0, -.150, -.045), (0, -.330, -.215), .056, .060, .09); e('head', (0, .034, .090), (.070, .062, .160), .06); e('head', (.046, -.020, .035), (.048, .046, .140), .05); c('head', (.066, .038, .160), (.112, .058, .100), .006, .015, .040); c('head', (.112, .062, .100), (.104, .056, -.050), .015, .006, .045); b.cut('head', h(.128, .040, .120), V(.040, .043, .068) * H, .030 * H, rot(0, 0, 0))
K.pal('nost', ['#5a1e2a', '#3a1020'], rough=.8); K.pal('beak', ['#f0b85a', '#c8642a', '#6a2028', '#24101a'], rough=.5); K.beak([(.036, .165), (.040, .259), (.031, .337), (.008, .400), (-.032, .428)], r=(.080, .076, .185), width=.032, low=[(.004, .140), (.012, .238), (.011, .305), (.000, .352)], lowr=.66)
EYES['keen'] = [(np.cos(a), np.sin(a) * (.27 if np.sin(a) > 0 else .74)) for a in np.radians(np.arange(180, -180, -30))]; K.look('keen', at=(.100, .030, .112), look=(.90, .03, .43), size=.056, top='#3a0c10', low='#ff9a2a', pupil='#12040a', lash='#2a0e14', tilt=10, lid=0, iris=(.0, .0, .92))
def ember_eye(x, y, shape, **k):      # dark as a banked fire; behind the pupil an ember still burns and its light creeps out round the edge
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); r = np.hypot(x, y); a = np.arctan2(y, x); ray = .5 + .5 * np.sin(a * 23 + 3 * np.sin(a * 5)); q = r + .07 * (ray - .5)
    c = ramp(['#ff9a34', '#f0701c', '#c84414', '#8a2412', '#4a1010', '#220810'], np.clip((q - .30) / .58, 0, 1).ravel()).reshape(*n, 3); g = smooth(.80, .34, q); e_ = c * (.08 + .55 * g ** 1.5)[..., None]; pu = smooth(.345, .315, r); c = mix(c, hexc('#0c0408'), pu); e_ = e_ * (1 - pu)[..., None]; sh = smooth(-.05, .42, y); c = c * (1 - .75 * sh)[..., None]; e_ = e_ * (1 - .7 * sh)[..., None]
    gl = smooth(.105, .075, np.hypot(x + .20, (y - .22) * 1.1)); c = mix(c, np.ones(3), gl * .9); inn = smooth(.012, -.012, d + .05); c = mix(np.broadcast_to(hexc('#2a0e14'), c.shape), c, inn); e_ = e_ * inn[..., None]; rm = smooth(.032, .008, np.abs(d + .026)); c = mix(c, hexc('#ffb23c'), rm); e_ = e_ * (1 - rm)[..., None] + (hexc('#ff9420') * .85) * rm[..., None]; return np.dstack([c, smooth(.012, -.012, d - .02)]), e_
hero_.eye_paint = ember_eye; K.freeze(); F = FireA(K); RG = np.random.default_rng(21); HEART = BC + FW * .16 - UP * .226
def glowed(f, k=.09):
    def g(p, t, x, P, N): c, h_, r_, e_ = f(p, t, x, P, N); return c, h_, r_, e_ + c * (k + .24 * smooth(.19, .08, np.abs(P[:, 1] - 2.17)) * (np.abs(P[:, 2]) < .6))[:, None]
    return g
# ================= the ages: every flame feather takes its colour from its place in the life of the bird
AGES = [['#c8701c', '#f8a82c', '#ffc64a', '#ff8a34', '#e0506a', '#b8a0a8'], ['#ffe48a', '#ff9a2a', '#f8503a', '#dc2a78', '#a0608e', '#aa9cac'], ['#ff9a2a', '#f0403a', '#dc2a78', '#9a4a8a', '#9688a0', '#b4aab8'], ['#f0403a', '#d42a78', '#8e4a88', '#8a7a98', '#a89eb0', '#c4bcc8'], ['#d42a78', '#86548a', '#8c84a0', '#aca4b6', '#c6bec8', '#d8d2d8']]
def agepaint(k):
    def f(p, t, x, P, N): br = .5 + .5 * np.sin((t - .32 * x) * 120); n = noise3(P, 9., 3) - .5; c = ramp(AGES[k], np.clip(t + .12 * x * t + .10 * n, 0, 1)); rib = np.exp(-(x / .09) ** 2) * smooth(1, .5, t); ed = smooth(.78, .97, x + .10 * n) * smooth(.12, .4, t); c = c * (1 - .13 * br * smooth(1, .6, t))[:, None]; c = mix(c, X_('#fff6d8'), rib * .75); c = mix(c, X_(['#fff6d8', '#ffe08a', '#ff9a4a', '#ff7a5a', '#ff8a6a'][k]), ed * .7 * smooth(.95, .6, t)); return c, .001 * rib - .0006 * br, np.full(len(t), .8), c * (lerp((.20, .22, .20, .14, .06)[k], (.30, .24, .14, .08, .02)[k], t) + .25 * rib + .20 * ed)[:, None]
    return f
for k in range(5): F.fn(f'age{k}', agepaint(k))
def goldp(p, t, x, P, N):      # neck, breast and back: soft old gold, fine barbs, and only the very edge is lit
    n = noise3(P, 14., 3) - .5; br = .5 + .5 * np.sin((t - .3 * x) * 90 + 6 * n); c = ramp(['#8a3818', '#d47a24', '#f6ac3c', '#ffcb66'], np.clip(t * .95 + .16 * n, 0, 1)); c = c * (1 - .22 * br)[:, None]; ed = smooth(.72, .98, np.maximum(x * lerp(.8, 1.02, t), t) + .10 * n); c = mix(c, X_('#ffd98a'), ed * .9); return c, -.0008 * br, np.full(len(t), .97), X_('#ff9a3a') * (.32 * ed + .05 * t)[:, None]
F.fn('gold', goldp); F.fn('plrf', strand(['#ffe8a0', '#ff9a2a', '#e0402a'], hot='#ffd070', lines=2))
def goldm(p, t, x, P, N):      # the skin of the arm, painted with the same gold feathers laid like tiles: a gap between two cards shows one more feather, never a smooth or a dark place
    a = (np.abs(P[:, 0]) + .45 * P[:, 2]) / .050; b_ = (P[:, 1] - .30 * P[:, 2]) / .030; r = np.floor(b_); a = a + .5 * (r % 2); fa_ = a % 1 - .5; fb = b_ - r; tt_ = np.clip(1 - fb + .9 * fa_ ** 2 - .15, 0, 1); c, hm_, ro_, e_ = goldp(p, .22 + .70 * tt_, np.clip(np.abs(fa_) * 1.9, 0, 1), P, N); return c, hm_, ro_, e_ + c * .22
F.fn('goldm', goldm); F.fn('plu', strand(['#9a4a1c', '#e8982e', '#ffcc62'], hot='#ffe4a0', lines=3)); F.fn('pln', glowed(strand(['#b04c1a', '#f09430', '#ffca64'], hot='#ffdc90', lines=5))); F.fn('plr', strand(['#3a1018', '#8a2a1e', '#e0642a'], hot='#ffb050', lines=3))
EYE = h(.106, .030, .112)
# ================= lean plumes: every single feather is a card of 6 or 10 triangles with a drawn outline and barbs, one face, seen from both sides
CW, CH, NC, NV = 170, 512, 12, 3; CPAL = ['gold', 'age0', 'age1', 'age2', 'age3', 'age4', 'plrf', 'mask0', 'mask1', 'mask2', 'mask3', 'pln']; PL = []; CRG = np.random.default_rng(5); XG = 1.25      # XG: half width of a cell, in half widths of a feather
LSH = PchipInterpolator(*K.SHAPES['leaf'])
def plume(p, d, n, L_, w, pal, bone, shape='leaf', bend=.12, side=0., fold=.18, mirror=True, grow=True, thick=.004, m=11):
    d = unit(V(*d)); n = np.asarray(n, float); n = unit(n - d * np.dot(n, d)); q = np.cross(d, n); o = K.orn if grow else 1.; L_ *= o; w *= o ** .7
    T_, G = ([0, .38, .72, 1.], [.62, 1.12, .76, 0.]) if m >= 10 else ([0, .55, 1.], [.82, 1.16, 0.]); t = np.array(T_); C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2)[:, None]
    X = np.array([-1., 0, 1.]); v, uv = [], []
    for i in range(len(t) - 1):
        for x in X: xa = G[i] * x; v.append(C[i] + q * (w * xa) + n * (fold * w * G[i] * (abs(x) - .5) + thick * (1.05 - abs(x)))); uv.append((xa, t[i]))
    v.append(C[-1] + n * fold * w * .1); uv.append((0., 1.)); f = []
    for i in range(len(t) - 2):
        for j in range(2): a = i * 3 + j; f += [[a, a + 3, a + 1], [a + 3, a + 4, a + 1]]
    k = (len(t) - 2) * 3; f += [[k, k + 3, k + 1], [k + 1, k + 3, k + 2]]; v, uv, f = np.array(v), np.array(uv), np.array(f)
    g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if g.sum(0) @ n > 0 else f[:, ::-1]
    cell = CPAL.index(pal if pal != 'maskf' else f'mask{int(np.clip((.185 - K.hp(np.asarray(p, float)[None])[0, 2]) / .336 * 4, 0, 3))}') * NV + int(CRG.integers(NV))
    cx, cy = cell % NC, cell // NC; U = np.c_[(cx + .5 + np.clip(uv[:, 0] / (2 * XG), -.49, .49)) / NC, (cy + .004 + .992 * uv[:, 1]) / 4]
    PL.append(dict(v=v, f=f, uv=U, t=uv[:, 1], n=kit_.normals(v, f), bone=bone, mirror=mirror, root=np.asarray(p, float), soft=False, flow=int(pal in ('age1', 'age2', 'age3'))))
def paint_plumes():
    S_ = (4 * CH, NC * CW); rgb, al, hm, ro, ao, em = np.zeros((*S_, 3)), np.zeros(S_), np.zeros(S_), np.ones(S_), np.ones(S_), np.zeros((*S_, 3)); tt, uu = np.mgrid[0:CH, 0:CW]; t = (tt.ravel() + .5) / CH; u = ((uu.ravel() + .5) / CW * 2 - 1) * XG
    FN = dict(gold=goldp, pln=glowed(strand(['#b04c1a', '#f09430', '#ffca64'], hot='#ffdc90', lines=5)), plrf=strand(['#ffe8a0', '#ff9a2a', '#e0402a'], hot='#ffd070', lines=2), **{f'age{k}': agepaint(k) for k in range(5)}, **{f'mask{k}': maskp for k in range(4)})
    for c, name in enumerate(CPAL):
        for va in range(NV):
            w_, L_ = (.010, .11) if name.startswith('mask') else (.015, .28) if name == 'plrf' else (.055, .24); sh = np.maximum(LSH(t), .02) * 1.07; x = np.abs(u) / sh
            P = np.c_[u * w_ + va * .71, t * L_ + c * .13, 0 * t + va * .37]
            if name.startswith('mask'): P = h(0, .03, .143 - .084 * int(name[4])) + np.c_[u * w_, t * .02 + va * .004, 0 * t]
            col, hh, r_, e_ = FN[name](None, t, np.minimum(x, 1.), P, np.tile(V(0, 1, 0), (len(t), 1)))
            saw = ((t * 17 - np.minimum(x, 1.) * 4.2 + va * .37 + .6 * noise3(P, 40., 2)) % 1.); lim = 1. - .03 * saw * smooth(.18, .55, t) - .04 * (noise3(P + 3, 70., 2) - .3) * smooth(.2, .5, t)
            a = smooth(.04, -.04, x - lim); a[t < .02] = 1. * (x[t < .02] < .9)
            barb = np.abs(np.sin((t - .30 * np.minimum(x, 1.)) * 95 + va)); col = col * (1 - .065 * smooth(.45, 0, barb) * smooth(.05, .25, x))[:, None] * (1 + .03 * smooth(.8, 1., barb))[:, None]
            cx, cy = (c * NV + va) % NC, (c * NV + va) // NC; sl_ = (slice(cy * CH, cy * CH + CH), slice(cx * CW, cx * CW + CW)); Q = lambda z: z.reshape(CH, CW, *z.shape[1:])
            rgb[sl_] = Q(col); al[sl_] = Q(a); hm[sl_] = Q(np.asarray(hh) * np.ones(len(t))); ro[sl_] = Q(np.asarray(r_) * np.ones(len(t))); ao[sl_] = Q(lerp(.62, 1., smooth(0., .62, t))); em[sl_] = Q(np.asarray(e_) * np.ones((len(t), 3)) + col * (.02 if name.startswith('mask') else .09))
    cv = np.clip((hm - gaussian_filter(hm, 6)) * 150, -1, 1); rgb = rgb * (1 + .22 * cv)[..., None]; z_ = np.clip((1 - ao) * 1.05, 0, 1)[..., None]; rgb = rgb * (1 + (V(*K.shade) - 1) * z_)
    U8 = lambda z: (np.clip(z, 0, 1) * 255 + .5).astype(np.uint8)
    return Image.fromarray(np.dstack([U8(srgb(rgb.clip(0, 1))), U8(al)]), 'RGBA'), Image.fromarray(U8(np.dstack([ao, ro, 0 * ro]))), Image.fromarray(U8(srgb(em.clip(0, 1))))
def plume_part(bn, bi, one):
    import forge; col, orm, emi = paint_plumes(); pr = lambda q, c: bi[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in bi else bi[q]; side = np.array([[pr(q, 'L'), pr(q, 'R')] for q in bn])
    soft = [q for q in PL if q['soft']]; W0 = np.array(forge.skin(K.base, np.array([q['root'] for q in soft]), len(bn), side), np.float32); Wm = np.array([pr(q, 'R') if q[-1] == 'L' else pr(q, 'L') for q in bn])
    for q, w in zip(soft, W0):
        w = w.copy()
        if q['bone'] in ('head', 'jaw'): z = w[bi['head']] + w[bi['jaw']]; w[bi['head']] = w[bi['jaw']] = 0; w[bi[q['bone']]] = z
        q['w'] = w
    V_, N_, U_, F_, W_, FL, k = [], [], [], [], [], [], 0; M_ = V(-1, 1, 1)
    for q in PL:
        for sg in ((1, -1) if q['mirror'] else (1,)):
            nv = len(q['v']); V_.append(q['v'] if sg > 0 else q['v'] * M_); N_.append(q['n'] if sg > 0 else q['n'] * M_); U_.append(q['uv']); F_.append((q['f'] if sg > 0 else q['f'][:, ::-1]) + k); k += nv
            if q['soft']: w = q['w'] if sg > 0 else q['w'][Wm]
            else: w = np.zeros(len(bn), np.float32); w[bi[q['bone']] if sg > 0 else pr(q['bone'], 'L')] = 1
            W_.append(np.tile(w, (nv, 1))); FL.append(q['flow'] * smooth(.35, 1., q['t']))
    PL_FLOW[:] = [np.concatenate(FL)]; f = np.vstack(F_); print('plumes', len(PL), 'cards', len(f), 'tris')
    return dict(name='plume', v=np.vstack(V_), n=np.vstack(N_), uv=np.vstack(U_), f=f, w=np.vstack(W_), color=col, orm=orm, emit=emi, rough=1., double=True)
PL_FLOW = []; F.extra.append(plume_part)
def soften_(n0):
    for q in PL[n0:]: q['soft'] = True
def lean(n0):      # takes the empty triangles out of the fur blades (their tips are one point), with the points nobody uses
    import fire_a_kit as fa
    for i in range(n0, len(K.parts)):
        (v, f, sl), mat, bone, mir = K.parts[i]; a = np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1); f = f[a > 1e-9]; used = np.unique(f); re_ = np.full(len(v), -1); re_[used] = np.arange(len(used)); v2 = v[used]; K.parts[i] = ((v2, re_[f], np.asarray(sl)[used]), mat, bone, mir)
        if id(v) in fa._soft: K_, v0, root, b0 = fa._soft[id(v)]; assert (re_[root[used]] >= 0).all(); fa._soft[id(v2)] = (K_, v2, re_[root[used]], b0)
def ball(c, r, pal, bone, mirror=False, sq=(1, 1, 1), n=8, m=12):
    a, b = np.linspace(-PI / 2, PI / 2, n), np.arange(m) / m * 6.283; v = np.stack([np.outer(np.cos(a), np.cos(b)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(b))], 2).reshape(-1, 3) * V(*sq) * r; f = [[i * m + j, (i + 1) * m + j, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m) if i] + [[i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m] for i in range(n - 2) for j in range(m)]; f = np.array(f); used = np.unique(f); re_ = np.zeros(n * m, int); re_[used] = np.arange(len(used))
    K.parts.append((((v + V(*c))[used], re_[f], np.c_[np.repeat(np.linspace(0, 1, n), m) + 2 * K.T(pal), np.zeros(n * m)][used]), 8, bone, mirror))
def eyr(P): d9 = (P - h(.106, .022, .112)) / H; return np.linalg.norm(d9 / V(.060, .033, .058), axis=1)
def hk(P, N): q = K.hp(P); return (q[:, 1] + .55 * q[:, 2] > -.150 + .07 * (noise3(P, 16., 2) - .5)) & (eyr(P) > 1) & ~((q[:, 0] < .030) & (q[:, 2] > .235) & (q[:, 1] > -.08)) 
def ff(P): return np.clip((.24 - K.hp(P)[:, 2]) / .46, 0, 1)      # fine as velvet at the beak, longer towards the nape
F.fn('plm', glowed(strand(['#b8481a', '#e87e26', '#ffb048'], hot='#ffd070', lines=2))); F.fn('plh', strand(['#cc6620', '#f6a238', '#ffd47c'], hot='#ffe0a0', lines=2))
F.fn('mkd', strand(['#5a1020', '#a8202c', '#ec4a24'], hot='#ff8a34', lines=2)); F.fn('mkh', strand(['#8a1a28', '#f04a20', '#ffa038'], hot='#ffe08a', lines=2))
def msk(P):      # 1 in the band that runs from the bill through the eye up to the root of the crest
    q = K.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; u = np.clip((.20 - z) / .34, 0, 1); mid = np.interp(u, [0, .3, .65, 1], [.024, .026, .052, .080]); hw = np.interp(u, [0, .3, .65, 1], [.026, .080, .088, .095]); return smooth(1.20, .70, np.abs(y - mid) / hw) * smooth(-.30, -.20, z) * smooth(.235, .195, z)
def hcol(P, N): q = K.hp(P); w = smooth(.03, .10, q[:, 1]) * smooth(.12, .03, q[:, 0]) + .35 * smooth(.10, -.15, q[:, 2]); m9 = msk(P) + .5 * (noise3(P, 34., 1) - .5); return np.where(m9 > .95, 'mkh', np.where(m9 > .42, 'mkd', np.where(noise3(P, 46., 2) < .28 + .34 * w, 'plm', 'plh')))
n5 = len(K.parts); pelt(K, h(0, -.24, -.30), h(.24, .24, .24), hk, lambda P, N: unit3(P - h(0, .0, .34)) + V(0, -.05, -.5), lambda P, N: lerp(.0090, .0260, ff(P)), lambda P, N: lerp(.0044, .0092, ff(P)), lambda P, N: np.where((K.hp(P)[:, 1] < -.075) & (K.hp(P)[:, 2] > .02), 'jaw', 'head'), hcol, lift=.025, width=.33, sag=.02, m=2, sway=.08, n0=260000, name='head'); lean(n5)
def velvet(A, N, q, P):      # the same coat painted on the skin below: fine strokes from the beak backwards
    o = q - V(0, .0, .34); r = np.linalg.norm(o, axis=1); w = o / (r[:, None] + 1e-6); g = np.log(r + .05)[:, None] * V(1.7, .9, 1.3); st_ = lerp(noise3(w * 46 + g * 2, 1., 2), noise3(w * 90 + g * 3, 1., 2), smooth(.15, .45, r)); c = ramp(['#c45a1c', '#ee902c', '#ffc05c'], np.clip(.55 + 1.6 * q[:, 1] + .5 * (noise3(P, 9., 2) - .5), 0, 1)); c = mix(mix(c, X_('#b8341c'), .8 * msk(P)), X_('#4a0e14'), smooth(1.45, 1.10, eyr(np.c_[np.abs(P[:, 0]), P[:, 1:]]))); return smooth(.62, .48, np.linalg.norm(q, axis=1)), c * (.84 + .30 * st_)[:, None], 0.
NLT, NTT = cKDTree(NL), unit3(np.gradient(NL, axis=0))
def npl(P): return NLT.query(np.c_[0 * P[:, 0], P[:, 1:]])[1]
def nm_(P, N): j = npl(P); return (j >= 0) & (K.hp(P)[:, 2] < .10) & (K.hp(P)[:, 1] + .55 * K.hp(P)[:, 2] < -.125) & (np.linalg.norm(P - NL[j], axis=1) < .25) & (np.linalg.norm(P - HEART, axis=1) > .185) & (np.linalg.norm((P - HEART - V(0, .14, .02)) / V(.15, .19, .16), axis=1) > 1)
def nd(P, N): z = np.clip((-.10 - K.hp(P)[:, 1]) / .45, 0, 1)[:, None]; return lerp(unit3(P - h(0, .0, .34)) + V(0, -.5, -.3), -NTT[npl(P)], z) + N * .02
n5 = len(K.parts); pelt(K, V(0, 1.90, .0), V(.30, 2.72, .52), nm_, nd, lambda P, N: np.interp(npl(P), [0, 14, 30, 48, 59], [.150, .110, .080, .058, .044]), lambda P, N: np.interp(npl(P), [0, 14, 30, 48, 59], [.0260, .0196, .0146, .0118, .0106]), lambda P, N: nearbone(K, P), lambda P, N: np.where(noise3(P, 40., 2) < .34, 'plm', 'pln'), lift=.012, width=.21, sag=.05, m=3, sway=.10, n0=260000, name='neck'); lean(n5)      # one coat that grows longer without a break from the cheek down to the breast
# ================= four wings: own bones, three layers of flame feathers, the longest at two thirds
def flamewing(nm, A_, E_, W_, T_, back, out, face, Ls, ages, arm=.050, n=(17, 14, 10), w=.080, side=-.16):
    A_, E_, W_, T_ = [V(*q) for q in (A_, E_, W_, T_)]; a, bb, cc = nm + 'a', nm + 'b', nm + 'c'; K.pair(a, 'chest', A_); K.pair(bb, a, E_); K.pair(cc, bb, W_); fc = unit(V(*face)); C = catmull([A_, E_, W_, T_], 60); u6 = np.linspace(0, 1, 60); tE, tW = u6[np.argmin(np.linalg.norm(C - E_, axis=1))], u6[np.argmin(np.linalg.norm(C - W_, axis=1))]
    bn = lambda t: (a if t < tE else bb if t < tW else cc) + 'R'; bk, ot = unit(V(*back)), unit(V(*out)); f9 = np.cross(bk, W_ - E_); fc = unit(f9 * np.sign(f9 @ fc)); print(nm, 'feathers turned into the plane of the arm by', round(float(np.degrees(np.arccos(abs(unit(V(*face)) @ fc)))), 1))      # else the game, which lays the wing by its arm, shows the feathers edge-on
    K.hard2([A_ - (E_ - A_) * .15, lerp(A_, E_, .5), E_], np.array([1.5, 1.3, 1.]) * arm, 'goldm', a + 'R', True, n=7, seg=8); K.hard2([E_, lerp(E_, W_, .5), W_], np.array([1., 1.05, .8]) * arm, 'goldm', bb + 'R', True, n=7, seg=8); K.hard2([W_, lerp(W_, T_, .5), T_], np.array([.8, .6, .15]) * arm, 'goldm', cc + 'R', True, n=7, seg=8)
    for r in range(6):      # small gold coverts lie over the arm like tiles, front and back
        for i in range(21):
            t = (i + .5 * (r % 2)) / 21 * .97; kn9 = [A_, E_, W_, T_]; p = np.array([np.interp(t, [0, tE, tW, 1], [q[j] for q in kn9]) for j in range(3)]); ax = unit(E_ - A_ if t < tE else W_ - E_ if t < tW else T_ - W_); d = unit(bk * (1 - t ** 1.25) + ot * t ** 1.25); do = unit(d - ax * (d @ ax)); fo = unit(fc - do * (fc @ do) - ax * (fc @ ax)); o9 = .84 - .37 * r; rr = arm * np.interp(t, [0, .35, .7, 1], [1.62, 1.18, .95, .32])
            for sg in (1, -1): o8 = np.clip(o9, -.95, .95); up9 = (1 - o8 ** 2) ** .5; tg = do * up9 + fo * sg * o8 * .60; dl = unit(ax * (d @ ax) + unit(tg) * np.linalg.norm(d - ax * (d @ ax))); nr = unit(fo * sg * up9 - do * o8); plume(p + nr * rr * (1.04 if r == 0 else 1.12), dl, nr, lerp(.25, .15, t) * (.52 if r == 0 else .85 if r == 1 else 1 + .08 * r), .043, 'gold', bn(t), 'leaf', bend=.10, fold=.12, thick=.003, m=7)      # they follow the round of the arm
    for r, m in enumerate(n):
        for i in range(m):
            t = (i + .35 + .3 * r) / m; t = min(t, 1.); p = bez([A_, E_, W_, T_], t); d = unit(bk * (1 - t ** 1.25) + ot * t ** 1.25); L_ = Ls * (1., .60, .32)[r] * (.50 + .62 * np.sin(PI * np.clip(.12 + .66 * t, 0, 1)) ** 1.2) * RG.uniform(.95, 1.05); q = p + fc * (.012 + .020 * r); plume(q - d * .03, d, fc, L_, w * (1.18, 1.05, .85)[r] * (.85 + .35 * t), ages[min(len(ages) - 1, (2 - r) + (1 if t > .72 and r < 2 else 0))], bn(t), 'leaf', bend=-.10 - .06 * r, side=side * (1 - .3 * t), fold=.16, thick=.004, m=(13, 10, 8)[r])
            if r < 2: plume(q - fc * (.034 + .02 * r) - d * .03, d, -fc, L_ * .82, w * 1.0, ages[min(len(ages) - 1, 2 - r)], bn(t), 'leaf', bend=.10, side=-side, fold=.10, thick=.003, m=8) if i % 2 == 0 else None
flamewing('w', BC + FW * .25 + UP * .03 + V(.09, 0, 0), (.50, 2.26, -.08), (1.08, 2.58, -.02), (1.72, 2.74, -.14), (.30, -.72, -.38), (.90, .10, -.22), (.05, .25, 1.), 1.02, ['age0', 'age1', 'age1', 'age2'], arm=.058)
flamewing('v', BC - FW * .02 + UP * .04 + V(.09, 0, 0), (.46, 1.92, -.20), (.92, 1.86, -.20), (1.34, 1.66, -.30), (.10, -1., -.30), (.86, -.52, -.24), (.05, .20, 1.), .84, ['age1', 'age2', 'age3', 'age4'], arm=.046, n=(14, 11, 8), w=.074, side=-.16)
# ================= the heart: a white star behind an open shutter of feathers
B('orbheart', 'chest', HEART)
def heart(p, t, x, P, N):      # a warm ember: amber where it burns, deep orange to the rim, dark red skin between the cracks; never white
    rk = lambda z: np.argsort(np.argsort(z)) / max(1, len(z) - 1); n, m = rk(noise3(P, 34., 3)), rk(noise3(P + 7, 46., 3)); vein = np.exp(-((m - .5) / .09) ** 2); c = ramp(['#8a1f0e', '#d44a14', '#f07a1e'], n); c = mix(c, X_('#ffb040'), vein * .75); return c, 0 * t, np.full(len(t), .8), c * (.10 + .30 * vein)[:, None]
F.fn('heart', heart); hN = unit(-UP * .85 + FW * .10 + V(0, 0, .5)); ball(HEART + UP * .035, .050, 'heart', 'chest', False, sq=(1., 1.35, .7), n=10, m=14)
for k in range(12): a = 2 * PI * (k + .5) / 12; A3 = unit(np.cross(V(1, 0, 0), hN)); d = V(1, 0, 0) * np.cos(a) * .75 + A3 * np.sin(a) * 1.15; plume(HEART + UP * .018 + d * .064, unit(d + hN * .10), unit(hN - d * .12), .125 + .045 * abs(np.sin(a)), .036, 'gold', 'chest', 'leaf', bend=-.26, fold=.16, mirror=False, m=8)
# breast, back and neck in rows, from white to red to ash
n9 = len(PL)
for r, t0 in enumerate(np.linspace(.0, 1., 9)):
    for a in np.radians((0, 30, 60, 90, 120) if r % 2 == 0 else (15, 45, 75, 105)): p, T, n = K.aim(K.bline, t0, a); plume(p - n * .008, T + n * .14, n, .20 + .10 * t0, .044, ('gold' if t0 < .45 else f'age{int(np.clip(1 + t0 * 3.2, 1, 4))}'), 'chest' if t0 < .35 else 'spine' if t0 < .65 else 'hips', 'leaf', bend=.10, fold=.14, mirror=a > .01, m=7)
for r, t0 in enumerate(np.linspace(.0, .05, 1)):
    for a in np.radians((0, 36, 72, 108, 144) if r % 2 == 0 else (18, 54, 90, 126, 162)): p, T, n = K.aim(NL, t0, a, .3); plume(p - n * .006, -T + n * .16, n, .125 - .05 * t0, .030 - .012 * t0, 'gold', ('neck', 'neck1', 'neck2', 'neck3')[min(3, int(t0 * 4))], 'leaf', bend=.10, fold=.14, mirror=a > .01, m=6)
# the foot of the neck bulges towards the breast and in the game the neck bends there: short lifted strands lie over every place where the skin would push through the long fur
from forge import field, grads
g5 = np.random.default_rng(41); P5 = g5.uniform(V(0, 1.90, -.05), V(.30, 2.34, .52), (120000, 3)); P5 = P5[np.abs(field(K.base, P5)) < .035]
for _ in range(9): P5 = P5 - grads(K.base, P5) * field(K.base, P5)[:, None] * .9
P5 = P5[(np.abs(field(K.base, P5)) < .002) & (P5[:, 0] > .006)]; P5 = P5[nm_(P5, None) | ((cKDTree(NL[:30]).query(P5)[0] < .27) & (np.linalg.norm(P5 - HEART, axis=1) > .20) & (P5[:, 2] > NL[npl(P5), 2]))]; P5 = P5[npl(P5) < 32]; T5 = cKDTree(P5); dead = np.zeros(len(P5), bool); n5 = 0
for i in range(len(P5)):
    if dead[i]: continue
    dead[T5.query_ball_point(P5[i], .043)] = True; p = P5[i]; n = grads(K.base, p[None])[0]; d = -NTT[npl(p[None])[0]]; d = unit(d - n * (d @ n) + V(g5.normal(0, .10), 0, 0)); n5 += 1
    plume(p + n * .006, unit(d + n * .12), n, .095 * g5.uniform(.85, 1.2), .017, 'pln', ('neck', 'neck1')[int(npl(p[None])[0] > 16)], 'leaf', bend=.10, fold=.12, m=6)
print('foot of the neck', n5, 'strands')
soften_(n9)
def maskp(p, t, x, P, N): n = noise3(P, 20., 3) - .5; b9 = smooth(.14, -.16, K.hp(P)[:, 2]); c = mix(ramp(['#6a1020', '#c02428', '#f05a1e', '#ffa040'], np.clip(t + .2 * n, 0, 1)), ramp(['#d83820', '#ff7a1e', '#ffb440', '#ffe69a'], np.clip(t + .2 * n, 0, 1)), b9); rib = np.exp(-(x / .16) ** 2) * smooth(1, .4, t); return c, .0006 * rib, np.full(len(t), .85), c * (lerp(.06, .34, b9) + .40 * t * lerp(.5, 1., b9) + .16 * rib)[:, None]
F.fn('maskf', maskp); n8 = len(PL)
for r9 in range(11):
    u9 = r9 / 10; z9 = lerp(.185, -.150, u9); m9, w9 = np.interp(u9, [0, .3, .65, 1], [.022, .026, .062, .100]), np.interp(u9, [0, .3, .65, 1], [.022, .070, .078, .070]); q9 = 4 + (r9 > 1) * 2 + (r9 > 4) * 2
    for j9 in range(q9):
        y9 = m9 + w9 * (2 * (j9 + .25 + .5 * (r9 % 2)) / q9 - 1); p, n = K.hit(h(.02, y9, z9 + RG.uniform(-.008, .008)), V(1, 7 * (y9 - .03), 0), .3)
        if eyr(p[None])[0] < 1.12: continue
        d = h(.035, .135 + .9 * (y9 - m9), -.36) - p; d = unit(d - n * (d @ n)); L9 = lerp(.060, .200, u9) * RG.uniform(.85, 1.15)
        while L9 > .02 and z9 > .10 and eyr(p + d * np.linspace(0, L9, 9)[:, None]).min() < 1.12: L9 *= .85      # none lies over the eye
        if L9 < .022: continue
        plume(p + n * .0012, unit(d + n * .035), n, L9, lerp(.0060, .0105, u9), 'maskf', 'head', 'leaf', bend=.07, fold=.12, thick=.0015, m=8)      # slim, lying, every one runs over the root of the next
soften_(n8)
# crown: a crest that burns: a few slim plumes, and out of every one of them a living flame that streams back
B('crest', 'head', h(0, .10, -.05)); F.stuff('crown', ['#ffe08a', '#ffa828', '#ff6418', '#e0283a', '#98306a'], glow=(.80, .55), dense=1.1, streak=.8, rag=1.0)
for k, (x9, z9, L_, up) in enumerate(((0, .06, .62, 1.0), (.30, .02, .60, .86), (.60, -.03, .54, .66), (.95, -.08, .44, .42), (0, -.10, .56, .72), (.45, -.14, .50, .48))):
    p, n = K.hit(h(0, .02, z9), V(x9 * .8, 1, 0), .3); d = unit(V(x9 * .26, up * .62, -1.)); plume(p - n * .012, d, V(x9 * .3 + .2, .5, .8), L_ * .52, .015, 'plrf', 'crest', 'leaf', bend=.16, fold=.16, mirror=x9 > 0, m=8)
    for tw in (0, 1): sd = unit(np.cross(d, V(1, 0, 0) if tw else V(.2, .3, 1))); Q = [p - n * .010, p + d * L_ * .30, p + unit(d + V(0, .16, 0)) * L_ * .70 + sd * .02, p + unit(d + V(0, .02, -.20)) * L_ * 1.25 - sd * .02]; F.veil(Q, [.014, .036, .032, .004], 'crown', 'crest', V(.2, .3, 1) if tw else V(1, .1, .1), None, .16, 1.3, mirror=x9 > 0, n=9, m=3)
# ================= the train: seven lives on seven long threads
F.stuff('train', ['#ffc45a', '#f2606a', '#c85a9a', '#a894b8'], glow=(.24, .14), dense=.78, streak=.7, edge='#ffc070', rag=1.1); TA = BC - FW * .42
COL = [('#fffdf0', '#fff0c0'), ('#fff0b0', '#ffce50'), ('#ffc84a', '#ff9420'), ('#ff9a3a', '#f2502a'), ('#ff7a5a', '#dc2f6a'), ('#e07ab0', '#a05a9c'), ('#d8ccd8', '#9c8ea6')]; b0 = TA
TRN = catmull([TA + FW * .06, V(.02, 1.20, -.45), V(.15, .80, -.60), V(.50, .44, -.70), V(1.00, .28, -.75), V(1.55, .40, -.75), V(2.00, .82, -.70), V(2.22, 1.42, -.60)], 80); TTN = unit3(np.gradient(TRN, axis=0)); CU = [.20, .33, .46, .59, .71, .82, .92]; pr = 'hips'
for k in range(7): pr = B(f'veil{k}', pr, TRN[int((0 if k == 0 else CU[k - 1]) * 79)])      # one long curve on a chain of bones; the seven comets follow each other along it, white and big first, small and ash-grey last
for k in range(7):
    j0, j1 = int(max(0, (CU[k] - .20)) * 79), int(min(1, CU[k] + .10) * 79); w = lerp(.20, .10, k / 6); Q = [TRN[int(q)] for q in np.linspace(j0, j1, 5)]
    for tw in (0, 1): F.veil([q + V(0, .03 * tw, .03 * tw) for q in Q], [.05, w * .8, w, w * .7, .02], 'train', f'veil{max(0, k - 1)}', unit(np.cross(TTN[int(CU[k] * 79)], V(0, .25 - .5 * tw, 1.)) + V(0, 0, .35)), f'veil{k}', .18, 1.1, n=12, m=4)
    end = TRN[int(CU[k] * 79)]; T = TTN[int(CU[k] * 79)]; r = lerp(.125, .055, k / 6); n3 = f'orbc{k}'; B(n3, f'veil{k}', end); nm = f'comet{k}'
    F.fn(nm, (lambda c0, c1, g0, z0: lambda p, t, x, P, N: (lambda f: (lambda c: (c, -.002 * f, np.full(len(t), .8), c * (f * g0)[:, None]))(mix(X_('#6a1a1a'), mix(X_(c1), X_(c0), smooth(.5, 1., f) * .6), f)))(smooth(.30, .03, cracks(P, z0, 4, .5, .04)[2]) * .9 + .1 * noise3(P, 30., 2)))(*COL[k], (.95, .90, .80, .65, .50, .2, .1)[k], lerp(.045, .026, k / 6))); ball(end, r * .5, nm, n3) if k < 5 else None; F.lick(end - T * r * .3, -T + V(0, .10, 0), r * 4.2, r * .85, n3, .10, .4, phase=k * 1.9, more=1, core=k < 4) if k < 5 else None
    for j in range(3 if k < 5 else 0): sd = unit(np.cross(T, V(0, 0, 1.))) * (j - 1); plume(end - T * r * .2 + sd * r * .55, unit(T + sd * .22), V(0, 0, 1), r * (5.6 if j == 1 else 3.8), r * .50, f'age{min(4, k)}', n3, 'leaf', bend=.08, side=.14 * (j - 1), fold=.2, mirror=False, m=8)
# ash tail feathers: the chick
for i, a in enumerate(np.radians([0, 28, 56])): plume(TA + V(np.sin(a) * .03, 0, 0), unit(-FW + V(np.sin(a) * .7, 0, 0)), UP, .62 - .12 * i, .062, 'age4', 'hips', 'leaf', bend=-.05, fold=.14, mirror=a > .01, m=9)
# ================= paint
def ages(A, N, q, P): t = ((BC + FW * .3 - P) @ FW) / .8; c = ramp(['#c87a24', '#c06a20', '#b8481c', '#a82a50', '#8a7090'], np.clip(t, 0, 1)); return np.ones(len(P)), c, .05
def underfur(A, N, q, P): d = cKDTree(NL).query(P)[0]; return smooth(.34, .27, d) * smooth(.14, .06, K.hp(P)[:, 2]) * smooth(-.22, -.32, K.hp(P)[:, 1]), '#eda63e', .45      # under the fur of the neck the skin has the colour of the fur and a little light of its own: the game darkens what lies under feathers to black
def heartlight(A, N, q, P): d = np.linalg.norm(P - HEART, axis=1) + .03 * (noise3(P, 30., 3) - .5); return smooth(.19, .07, d) * .9, '#e85a18', .5
K.hard2([h(.019, .050, .222), h(.023, .049, .245), h(.022, .045, .264)], np.array([.006, .008, .003]) * H, 'nost', 'head', True, n=6, seg=8)
K.coat('#c8741e', '#e89a34', '#ffc860', tex='feather', size=.024, relief=.9, rough=.85, tone=.20, gap=.42, mouthc='#6a1c3a', marks=[ages, velvet, underfur, heartlight])
K.pose = dict(root=[0, -.05, 0], hips=[0, 0, .40], chest=[0, .06, .04], neck=[0, .10, -.14], neck1=[0, .10, 0], neck2=[0, .18, -.14], neck3=[0, .20, 0], head=[-.04, .46, -.06], waR=[0, -.05, .08], waL=[0, .10, -.02], wbR=[0, 0, .10], vaR=[0, 0, -.05], vaL=[0, .10, .10])
from wonder import wonder
wonder(K, flow=[('age1', .35), ('age2', .35), ('age3', .35)], into='embers', trace='light', power=tuple(HEART), reach=.34)
from solid import solid; solid(K)
_eyes0 = K._eyes
def eyes_front(*a, **k):      # the eye is a fine grid with the almond painted on it: what lies wholly outside the painted shape is clear and is left out; the eye itself keeps every triangle
    from scipy.ndimage import maximum_filter
    q = dict(_eyes0(*a, **k)); al = maximum_filter(np.asarray(q['color'])[..., 3], 25); uv = np.asarray(q['uv']); f = np.asarray(q['f']); hh, ww = al.shape; on = al[np.clip((uv[:, 1] * hh).astype(int), 0, hh - 1), np.clip((uv[:, 0] * ww).astype(int), 0, ww - 1)] > 8; f = f[on[f].any(1)]; used = np.unique(f); re_ = np.full(len(uv), -1); re_[used] = np.arange(len(used))
    for key in ('v', 'n', 'uv', 'w'): q[key] = np.asarray(q[key])[used]
    q['f'] = re_[f]; return q
K._eyes = eyes_front
F.save(tris=9000)
# the last flame feathers drift off as embers: the cards get the two numbers of wonder here, since wonder only knows the painted skin
from wonder import load, store
g_, V_ = load(sys.argv[1])
for p_ in g_['meshes'][0]['primitives']:
    if g_['materials'][p_['material']]['name'] != 'plume': continue
    a_ = np.stack([0 * PL_FLOW[0], PL_FLOW[0]], 1).astype(np.float32); g_['bufferViews'].append({'buffer': 0, 'target': 34962, 'byteLength': 0}); V_.append(a_.tobytes()); g_['accessors'].append({'bufferView': len(V_) - 1, 'componentType': 5126, 'count': len(a_), 'type': 'VEC2'}); p_['attributes']['_WONDER'] = len(g_['accessors']) - 1
store(sys.argv[1], g_, V_)
tot_ = {g_['materials'][p_['material']]['name']: g_['accessors'][p_['indices']]['count'] // 3 for p_ in g_['meshes'][0]['primitives']}; print('TOTAL', sum(tot_.values()), tot_)
