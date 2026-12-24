"""ELECTRIC 7. WILDEVOLT, the first to smell rain (DRAFT of the redesign).
One heavy bull, the head low and large, the face free. His hump and mane are one towering thunderhead with light inside; his horns are real horn whose tips turn into lightning."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
K = Beast('electric_07'); GLOW = '#ffdf3a'; F = Volt(K, ('#ffcf2e', '#fff6c0')); g = np.random.default_rng(7)
S, L, H = 1.30, .62, 1.14
def hoof(bone, j, k=1., g_=1.):   # a round bell of horn, closed below, heel lower than the toe
    c = V(j[0], 0, j[2] + .030); K.b.cap(bone, j, c + V(0, .075, 0), .036 * g_, .044 * k, .025); K.hard([c + V(0, .098, -.006), c + V(0, .080, -.003), c + V(0, .056, .003), c + V(0, .030, .009), c + V(0, .012, .013), c + V(0, .001, .013)], np.array([.040, .049, .055, .061, .064, .058]) * k, 2, bone, n=22, seg=30, up=(0, 0, 1))
K.hoof = hoof
K.quad(S=S, L=L, H=H, neck=[(0, 1.20, .66), (0, 1.12, .88), (0, 1.02, 1.06)], head=(0, .98, 1.22), tail=[(0, 1.18, -.80), (0, 1.14, -.96), (0, 1.00, -1.08), (0, .84, -1.16), (0, .68, -1.20), (0, .56, -1.22)], tr=(.055, .038, .030, .026, .022, .012), nr=(.36, .32, .28), limb=2.05, wide=1.48, deep=1.28, paw=1.85, hoof=True, waist=.82)
b, B = K.b, K.b.bone; h = K.h
K.long(ml=.40, mw=1.55, deep=1.18, brow=1.3, nose=1.20, cheek=1.12)
b.ell('head', h(0, .09, .02), V(.215, .130, .17) * H, .06 * H)
K.ear((.215, .010, -.07), (.44, -.090, -.10), .075, face=(.2, .4, 1.))
MB = [('chest', (0, 1.62, .24), (.52, .46, .56)), ('chest', (0, 2.14, .06), (.34, .34, .34)), ('chest', (.20, 2.02, .36), (.24, .24, .24)), ('chest', (.40, 1.74, .30), (.24, .26, .28)), ('chest', (.22, 1.96, -.22), (.24, .24, .26)), ('chest', (0, 1.72, -.44), (.28, .28, .32)), ('neck', (0, 1.56, .72), (.38, .30, .28)), ('neck', (.28, 1.36, .68), (.22, .24, .24)), ('neck', (0, .94, .82), (.24, .32, .24))]
for bn, c, r in MB: b.ell(bn, V(*c), V(*r), .07); b.ell(bn, V(-c[0], c[1], c[2]), V(*r), .07)
K.freeze()
EG = unit(V(.60, .02, .80)); ER = .092
EC, _ = kind_eye(K, F, h(.07, .020, .11), EG, ER, ('#3c1c06', '#e8921a', '#ffe9a0'), lid=('#141236', '#282660', '#48468c'), hi=34, lo=42, tilt=6, sink=.56, pupil=.62, iris_=1.0, glow=.45)
b.cap('head', h(.070, .100, .200), h(.215, .100, .070), .046 * H, .052 * H, .04 * H); K.freeze()
# ---- horns: real buffalo horn, out, round and up; where it ends the light goes on
def p_horn(p, t, x, P, N):
    c = ramp(['#241c26', '#4a3a3c', '#8a735c', '#d9c49a', '#fff0b8', '#fffdf0'], np.clip(t, 0, 1)); ring = smooth(.5, .9, np.cos(t * 150)) * smooth(.45, .10, t); c = c * (1 - .22 * ring)[:, None]; e = hexc('#ffd23a')[None] * (smooth(.66, .97, t) * 1.0)[:, None]; return c, -.0012 * ring, 0 * t + .45, e
F.fn('horn_', p_horn)
b.cap('head', h(.10, .125, .03), h(.215, .130, .030), .105 * H, .095 * H, .05 * H)
HC = even(catmull([h(.150, .130, .030), h(.330, .085, .040), h(.500, .085, .075), h(.640, .185, .12), h(.690, .335, .17), h(.650, .490, .22), h(.555, .565, .26)], 80), 46)
tt = np.linspace(0, 1, 46); F.tube(HC, np.interp(tt, [0, .2, .5, .8, 1], [.092, .085, .060, .032, .010]), 'horn_', 'head', seg=12, mirror=True, up=(0, 0, 1), raw=True, t=(0, 1))
F.fn('bolt_', lambda p, t, x, P, N: (np.tile(hexc('#fff6c0'), (len(t), 1)), 0 * t, 0 * t + .7, np.tile(hexc('#ffe060'), (len(t), 1))))
for pts, r in (([HC[-2], h(.50, .66, .29), h(.56, .69, .31), h(.45, .80, .33), h(.49, .83, .34), h(.40, .95, .36)], .016), ([HC[-6], h(.70, .59, .30), h(.66, .63, .31), h(.76, .73, .34)], .009), ([h(.66, .39, .19), h(.77, .46, .21), h(.76, .52, .22), h(.88, .57, .25)], .008)):
    P_ = np.array([V(*q) for q in pts]); q_ = np.vstack([lerp(a_, b_, np.linspace(0, 1, 5)[:-1, None]) for a_, b_ in zip(P_[:-1], P_[1:])] + [P_[-1:]]); F.tube(q_, np.linspace(r, .0012, len(q_)), 'bolt_', 'head', seg=6, mirror=True, raw=True); F.ribbon('halo', q_, .05, 'head', cross=2, mirror=True)
# ---- the thunderhead: many soft locks of cloud over hump and mane, dark below, bright on top, light inside
MC = [(V(*c), V(*r)) for _, c, r in MB]
def cl_(P): A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; return np.min([np.linalg.norm((A - c) / r, axis=1) for c, r in MC], 0)
face_free = lambda P: (np.linalg.norm((P - K.h(0, -.03, .17)) / V(1.0, 1.05, 1.25), axis=1) > .33 * H) & ~((P[:, 1] < .92) & (P[:, 2] > 1.0))
def cloudc(P):
    li = noise3(P, 4.2, 3) - .5; d = np.sort(np.stack([np.linalg.norm((np.c_[np.abs(P[:, 0]), P[:, 1:]] - c) / r, axis=1) for c, r in MC]), 0); hollow = smooth(.30, .0, d[1] - d[0]); y = P[:, 1] + .40 * li - .22 * hollow; return ramp(['#12112e', '#22215a', '#3c3880', '#6a62b4', '#a9a0e0', '#e8e2ff'], np.clip((y - 1.20) / 1.15, 0, 1))
def inner(P, t, a): d = np.sort(np.stack([np.linalg.norm((np.c_[np.abs(P[:, 0]), P[:, 1:]] - c) / r, axis=1) for c, r in MC]), 0); k = np.maximum(smooth(.58, .76, noise3(P, 3.0, 2)), smooth(.22, .0, d[1] - d[0]) * smooth(.45, .62, noise3(P, 2.2, 2))) * smooth(1.15, 1.45, P[:, 1]); return ramp(['#9a6cff', '#ffd9a0', '#fff6c8'], np.clip(noise3(P, 6., 2) * 1.6 - .3, 0, 1)) * (k * (1.35 - .65 * t))[:, None]
F.fn('cloud_', living(cloudc, .20, .26, inner))
P, N = scatter_skin(K, 60000, (0, .60, -.62), (.66, 2.60, 1.22), .080, lambda P, N: (cl_(P) < 1.16) & face_free(P), 4)
def flow(p): return unit(V(p[0] * .25 + .10 * np.sin(p[1] * 9 + p[2] * 4), .55 * smooth(1.45, 1.95, p[1]) - .45 * smooth(1.45, 1.05, p[1]) + .12 * np.sin(p[2] * 11), -.75))
bnm = lambda p: 'neck' if p[2] > .62 else 'chest'
print('locks', lay(K, F, P, N, flow, lambda p: .20 + .06 * smooth(1.5, 2.2, p[1]), 'cloud_', bnm, 1, lift=.11, wide=.27, eye=(EC, ER * 1.3), camber=.22))
P2, N2 = scatter_skin(K, 30000, (0, 1.45, -.62), (.66, 2.60, .85), .17, lambda P, N: (cl_(P) < 1.14), 9)
print('plumes', lay(K, F, P2, N2, flow, lambda p: .26 + .08 * np.sin(p[2] * 13), 'cloud_', bnm, 2, lift=.26, wide=.22, camber=.3))
for i in range(10):
    a = 2 * np.pi * i / 10; d = unit(V(np.cos(a) * .35, -1, np.sin(a) * .35 - .15)); p = K.tail[-2] + V(np.cos(a) * .015, 0, np.sin(a) * .015)
    lay(K, F, p[None], unit(V(np.cos(a), 0, np.sin(a)))[None], lambda q, d=d: d, lambda q: .34, 'cloud_', lambda q: 'tail4', 20 + i, lift=.1, wide=.24, mirror=False, lean=True)
def wisp(u, v):
    x = u * 2 - 1; n_ = noise3(np.stack([u * 6, v * 2.4, 0 * u], 1), 1., 3) - .5; a = np.exp(-((x + .5 * n_) / .42) ** 2) * smooth(0, .25, v) * smooth(1., .45, v + n_); c = ramp(['#8c84d0', '#cbc4f4', '#ffffff'], np.clip(v + n_, 0, 1)); return c, c * .45, np.clip(a * .85, 0, 1)
F.glass('veil_wisp', wisp, 384)
P4, N4 = scatter_skin(K, 30000, (0, 1.30, -.62), (.66, 2.60, .95), .15, lambda P, N: (cl_(P) < 1.14), 17)
for p, n in zip(P4, N4):
    d = unit(flow(p) - n * (flow(p) @ n) + n * .35); q = unit(np.cross(d, n)); u_ = np.linspace(0, 1, 4)[:, None, None]; x_ = np.linspace(-1, 1, 3)[None, :, None]; L_ = .24 * g.uniform(.8, 1.3)
    F.pane('veil_wisp', p + d * L_ * u_ + n * (.10 * np.sin(np.pi * u_)) + q * x_ * .11, np.stack(np.meshgrid(np.linspace(0, 1, 3), np.linspace(0, 1, 4)), -1), bnm(p), True)
F.fn('shag_', living(lambda P: ramp(['#15153a', '#262660', '#3a3a7e'], np.clip(.5 + noise3(P, 7., 3) - .5 + .3 * (P[:, 1] - .9), 0, 1)), .10, .30))
P5, N5 = scatter_skin(K, 40000, (0, .45, .20), (.66, 1.50, 1.15), .080, lambda P, N: (cl_(P) >= 1.08) & face_free(P) & (P[:, 2] < .98) & (np.linalg.norm(P - EC, axis=1) > .34), 23)
print('shag', lay(K, F, P5, N5, lambda p: unit(V(p[0] * .1, -1, -.2)), lambda p: .10 + .10 * smooth(.95, .70, p[2]), 'shag_', lambda p: 'neck' if p[2] > .62 else 'chest', 5, lift=.07, wide=.17))
F.fn('arc_', lambda p, t, x, P, N: (np.tile(hexc('#fff6d0'), (len(t), 1)), 0 * t, 0 * t + .7, np.tile(hexc('#ffd860'), (len(t), 1))))
def out(th, y, z):      # a point just outside the cloud, seen from the middle of the hump
    d = unit(V(np.sin(th), y, z)); c0 = V(0, 1.72, .15); r = 1.2
    while r > .2 and cl_((c0 + d * r)[None])[0] > 1.16: r -= .02
    return c0 + d * r
for j, path in enumerate((((.15, .95, .5), (.55, .55, .65), (.85, .2, .55), (1.25, .05, .3)), ((.9, .8, -.2), (1.45, .35, .05), (1.65, .0, -.3)), ((-.1, .7, .75), (-.6, .5, .6), (-1.0, .1, .5), (-1.35, -.1, .2)))):
    pts = [out(*q) for q in path]; q_ = [pts[0]]
    for a_, b_ in zip(pts[:-1], pts[1:]):
        for u in (.33, .66, 1.): q_.append(lerp(a_, b_, u) + g.normal(0, .045, 3) * (u < 1))
    q_ = np.array(q_); F.tube(q_, np.linspace(.015, .002, len(q_)), 'arc_', 'chest', seg=5, raw=True); F.ribbon('halo', q_, .07, 'chest', cross=2)
def cloudskin(A, N, q, P): on = smooth(1.22, 1.02, cl_(P)) * face_free(P); li, _ = boil(P, N, .28); return on, ramp(['#17163c', '#2e2c6a', '#514c9c', '#8c84d0', '#cbc4f4'], np.clip((P[:, 1] - .85) / 1.35 + .4 * li - .08, 0, 1)), .05
def muzzle(A, N, q, P): return smooth(1.25, .75, np.linalg.norm((P - K.h(0, -.11, .30)) / V(.13, .10, .13), axis=1)), hexc('#b9b4dc'), 0.
def star(A, N, q, P):
    y = q[:, 1]; zig = .020 * np.sign(np.sin(y * 70)); on = smooth(.014, .006, np.abs(q[:, 0] - zig * .8)) * (y > -.055) * (y < .075) * (q[:, 2] > .08); return on, hexc('#ffe66a'), .8
K.coat('#3c3e7c', '#2c2d66', '#222254', 'fur', .040, 1.0, marks=[cloudskin, muzzle], legs='#232350', nose='#2a2244', mouthc='#1a1020', tone=.24, gap=.35)
_h0 = K._hard
def hard(k, P, sv, N, ed):
    if k == 2: e = smooth(.035, .0, P[:, 1]); c = mix(np.tile(hexc('#1a1530'), (len(P), 1)), hexc('#ffd84a'), e * .85); return c, 0 * e, np.full(len(P), .55), hexc("#ffcf2e")[None] * (e * .35)[:, None]
    return _h0(k, P, sv, N, ed)
K._hard = hard
K.pose = {'chest': [.02, .03, 0], 'neck': [.06, .10, 0], 'head': [.06, .20, .05], 'tail0': [-.12, 0, 0]}
R = Rig(K); fj = K.fr[3]
R.leg(['faR', 'fbR', 'fcR'], V(fj[0], 0, fj[2] + .03), (.30, .20, fj[2] + .22), [.5, 0, 0], guess=(-.6, 0, 0, .9))
wonder(K, trace='sparks', power=(0, 1.9, .2), reach=.6)
from solid import solid; solid(K)
print('tris parts', sum(len(q_[0][1]) * (2 if q_[3] else 1) for q_ in K.parts))
F.save(res=.0120, tris=13000)
