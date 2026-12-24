"""ELECTRIC 11. PLATYPULSE, the one nobody believed.
Power: the line between drawing and life. It wanders over him, and where it has been he is warm and wet and real. There You Are: he shuts his eyes, a dot runs along the line and all his lightning goes where it points.
One idea: a pencil sketch that is just being believed.
Impossible body: from the ribs back he is still graphite on old paper, and the tail is not even filled in; the front is wet fur.
Face: flat teal bill, small dark eyes, listening. One webbed forefoot is lifted, as in the photograph.
Differs from the class: the lowest and roundest, no legs to speak of; two ways of painting on one body; no storm, one single line of light.
Motif: the line. Big (border), medium (contour loops), small (hatching). 45 golden brown, 30 parchment, 15 teal, 10 graphite."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_11'); GLOW = '#18b3a2'; F = Volt(K, ('#18d3bc', '#dcfff6')); g = np.random.default_rng(11)
H = .54; S, L = .40, .36; K.quad(S=S, L=L, H=H, neck=[(0, .36, .38), (0, .37, .48), (0, .385, .56)], head=(0, .395, .62), tail=[(0, .33, -.42), (0, .30, -.46), (0, .28, -.50), (0, .27, -.52), (0, .27, -.54), (0, .27, -.56)], tr=(.10, .08, .06, .05, .04, .02), nr=(.170, .150, .135), limb=.92, wide=1.25, deep=1.0, paw=.9, toes=5)
b, B = K.b, K.b.bone; h = K.h
b.ell('spine', V(0, .335, -.02), V(.225, .185, .32), .10); b.ell('hips', V(0, .325, -.26), V(.205, .175, .22), .10); b.ell('chest', V(0, .325, .24), V(.190, .160, .22), .10)
b.ell('head', h(0, .010, -.02), V(.205, .165, .235) * H, .07 * H); b.ell('head', h(.095, -.050, .10), V(.095, .085, .12) * H, .06 * H)
for i, (z, w, y) in enumerate(((.17, .112, -.050), (.27, .128, -.070), (.36, .152, -.080), (.45, .166, -.078), (.53, .148, -.066))): b.ell('head', h(0, y, z), V(w, .032 if i else .050, .095) * H, .075 * H)   # the bill: flat, broad at the end
b.ell('jaw', h(0, -.112, .36), V(.134, .026, .185) * H, .03 * H); K.nz = .68; K.nos = []; mo_ = K.mouth; mo_(-.102, .16, .56, .0026, .2, 3.)
b.cut('head', h(.036, -.046, .46), V(.012, .012, .016) * H, .006 * H); b.cap('head', h(.075, .095, .16), h(.150, .080, .02), .022 * H, .030 * H, .03 * H)
K.freeze(); EG = unit(V(.74, .22, .64)); ER = .044 * H; EC = seat(K, h(.03, .050, .08), EG, ER); socket(K, 'head', EC, EG, ER, (1.0, .80), lid=1.20, k=.012); K.freeze(); ball_eye(F, 'eye_', EC, EG, ER, ('#20100a', '#5a3014', '#b8742a'), rim='#0c0604', white='#140a08', pupil=(.60, .60), size=1.10, glow=.12)
# ------------------------------------------------------------ where the belief has got to: > 0 alive, < 0 still a drawing
def life(P): return .92 * (P[:, 2] - .09) + .38 * (P[:, 1] - .30) + .16 * P[:, 0] + .032 * np.sin(P[:, 1] * 16 + P[:, 0] * 6) + .016 * np.sin(P[:, 1] * 37 + 1.)
PAPER, GRA = hexc('#efe0bf'), hexc('#3a3044'); LGT = unit(V(-.35, .80, .50))
def pencil(P, N, dark=0.):
    sh = np.clip(.62 - .62 * (N @ LGT) + dark, 0, 1); w = noise3(P, 7., 2) - .5; gr = noise3(P, 90., 2); th = np.arctan2(P[:, 1] - .30, P[:, 0] + 1e-6) * .17; a1 = th * .45 + P[:, 2] * .95; a2 = th * .90 - P[:, 2] * .50; l1 = np.abs(((a1 * 118 + 1.1 * w) % 1) - .5) * 2; l2 = np.abs(((a2 * 104 + 1.1 * w) % 1) - .5) * 2; d = smooth(1 - .75 * sh, 1.12 - .75 * sh, l1) * smooth(.22, .45, sh); d = np.maximum(d, smooth(1 - .6 * sh, 1.15 - .6 * sh, l2) * smooth(.55, .8, sh)); d = d * (.30 + 1.1 * gr); paper = PAPER * (1 - .10 * (noise3(P, 5., 3)) - .10 * gr - .10 * noise3(P, 210., 2))[:, None]; return mix(paper, GRA, np.clip(d * .85 + .10 * sh, 0, 1))
def border(P, c, e): s_ = life(P); w = np.exp(-(s_ / .035) ** 2); co = smooth(.0105, .0055, np.abs(s_)); c = mix(mix(c, hexc('#18d3bc'), w * .60), hexc('#f2fffb'), co); return c, e + hexc('#18d3bc') * (w * .50)[:, None] + hexc('#d8fff6') * co[:, None]
def two(live):
    def f(p, t, x, P, N): c, hm, ro, e = live(p, t, x, P, N); a = smooth(-.002, .002, life(P)); c = mix(pencil(P, N), c, a); c, e = border(P, c, e * a[:, None]); return c, hm * a, ro * a + .95 * (1 - a), e
    return f
F.fn('web', two(lambda p, t, x, P, N: (ramp(['#0f7f78', '#18b3a2', '#7ff0dc'], t), 0 * t, 0 * t + .4, 0 * p[:, None] if np.ndim(p) else np.zeros((len(t), 3)))))
# ------------------------------------------------------------ the tail: a paddle that is only outlined yet
B('tl0', 'hips', V(0, .32, -.42)); B('tl1', 'tl0', V(0, .30, -.72)); TC = even(catmull([V(0, .33, -.36), V(0, .33, -.52), V(0, .31, -.72), V(0, .33, -.94), V(0, .40, -1.12)], 100), 26); tw = PchipInterpolator([0, .18, .55, .85, 1], [.125, .165, .215, .170, .03])(np.linspace(0, 1, 26)); X = np.linspace(-1, 1, 9); TG = TC[:, None] + V(1, 0, 0)[None, None] * (tw[:, None] * X[None])[..., None] + V(0, 1, 0)[None, None] * (.045 * (1 - X ** 2))[None, :, None]
def tailp(u, v):
    P = np.stack([u * .36, v * .9, 0 * u], 1); w = noise3(P, 6., 2) - .5; x = np.abs(u * 2 - 1); gr = noise3(P, 60., 2); l1 = np.abs((((u * .36 + v * .9) * 34 + w) % 1) - .5) * 2; l2 = np.abs((((v * .9 - u * .36) * 34 + w) % 1) - .5) * 2; k = np.maximum(smooth(.86, .97, l1), smooth(.86, .97, l2) * smooth(.75, .35, v)) * (.5 + .6 * gr); pa = smooth(.95, .35, v + .25 * w) * .80; k = k * smooth(1.05, .75, v); c = mix(np.tile(PAPER, (len(u), 1)), GRA, np.clip(k * 1.1, 0, 1)); return c, 0 * c, np.clip(np.maximum(pa, k * .95), 0, 1)
F.glass('tail', tailp, 768); t_ = np.linspace(0, 1, 26); UV = np.stack(np.meshgrid(t_, X * .5 + .5, indexing='ij')[::-1], -1); F.pane('tail', TG[:10], UV[:10], 'tl0'); F.pane('tail', TG[9:], UV[9:], 'tl1')
K.pal('lead', ['#2c2436', '#3a3044', '#2c2436'], rough=.9)
def stroke(C, r, bone, seed=0, mirror=False): C = even(np.asarray(C, float), max(8, len(C))); q = np.random.default_rng(seed); t = np.linspace(0, 1, len(C)); j = np.stack([gaussian_filter(q.normal(size=len(C)), 2.) for _ in range(3)], 1) * .006; F.tube(C + j, r * (.35 + .65 * np.sin(np.pi * np.clip(t, .02, .98)) ** .5), 'lead', bone, seg=5, mirror=mirror, raw=True)
for sg in (1, -1): stroke(np.vstack([TC[2:] + V(1, 0, 0) * (tw[2:] * sg)[:, None], TC[-1:] + V(-sg * .05, .01, -.02)]), .0050, 'tl1', 3 + sg); stroke(np.vstack([TC[4:] + V(1, 0, 0) * (tw[4:] * sg * 1.05)[:, None] + V(0, .012, 0), TC[-1:] + V(-sg * .12, .03, -.05)]), .0028, 'tl1', 13 + sg)
stroke(np.vstack([TC[3:] + V(0, .040, 0), TC[-1:] + V(0, .06, -.14)]), .0030, 'tl1', 5)
# contour loops: how the draughtsman found the round of the belly. They hover a little off the paper and stop at the line
for k, z0 in enumerate((-.10, -.23, -.36)):
    n0 = unit(V(.05, (-.10, .12, .02)[k], 1)); a0 = unit(np.cross(n0, V(0, 1, 0))); a1 = np.cross(n0, a0); run = []
    for a in np.linspace(-np.pi * .15, np.pi * 1.15, 61):
        p, n = K.hit(V(0, .33, z0), a0 * np.cos(a) + a1 * np.sin(a), .5); p = p + n * .012
        if life(p[None])[0] < -.02: run.append(p)
    if len(run) > 7: stroke(run, .0036, 'hips' if k else 'spine', 20 + k)
sp = [K.hit(V(0, .33, z), V(0, 1, 0), .5)[0] + V(0, .014, 0) for z in np.linspace(-.02, -.42, 16)]; stroke(sp, .0034, 'hips', 31)      # the long line of his back
# ------------------------------------------------------------ webs between the toes, spurs
for J, bn in ((K.fr, 'fcR'), (K.bk, 'bcR')):
    j = J[-1]
    for a in (-46, -16, 16, 46): r_ = np.radians(a + 10); K.leaf(V(j[0], .020, j[2] + .035), (np.sin(r_), .02, np.cos(r_)), (0, 1, 0), .145, .042, 'web', bn, 'petal', bend=-.05, fold=.08, thick=.006)
# ------------------------------------------------------------ the dot that runs along the line
yy = [p for p in (K.hit(V(0, .33, z), V(1, .45, 0), .5) for z in np.linspace(-.25, .3, 60))]; best = min(yy, key=lambda q: abs(life(q[0][None])[0])); pd = best[0] + best[1] * .035; B('orb1', 'spine', pd); F.fn('dot', lambda p, t, x, P, N: (np.tile(hexc('#fff2a0'), (len(t), 1)), 0 * t, 0 * t + .8, np.tile(hexc('#ffe04a'), (len(t), 1)))); K.ball(pd, .012, 'dot', 'orb1', False)
# ------------------------------------------------------------ fur, bill, paper
bill = lambda A, N, q, P: (smooth(.125, .150, q[:, 2] + .25 * np.maximum(q[:, 1], -.06) - .10 * np.abs(q[:, 0])) * (q[:, 1] < .06), hexc('#18b3a2'), .06)
billt = lambda A, N, q, P: (smooth(.38, .56, q[:, 2]) * (q[:, 1] < .06) * .7, hexc('#7ff0dc'), .10)
zz = lambda A, N, q, P: (smooth(.012, .006, np.abs(q[:, 0] - np.interp(q[:, 2], [.20, .34, .345, .47, .475, .60], [.0, .030, -.030, .024, -.024, .0]))) * (q[:, 1] > -.075) * (q[:, 1] < .08) * smooth(.19, .22, q[:, 2]) * smooth(.61, .56, q[:, 2]), hexc('#ffe04a'), .8)
K.coat('#a8702c', '#8a5a22', '#6a421a', 'fur', .040, 1.2, marks=[K.m_region('#e8c488', (0, .20, .22), (.17, .09, .30), .5), K.m_head('#e8c488', (.120, .085, .13), (.05, .035, .06), .5), K.m_head('#d99a48', (0, .16, .06), (.10, .07, .14), .5), bill, billt], legs='#7a4e1e', tone=.34, gap=.7, mouthc='#2a1420')
sk0 = K._skin
def skin(P, N): c, hm, ro, em = sk0(P, N); a = smooth(-.002, .002, life(P)); c = mix(pencil(P, N), c, a); c, e = border(P, c, em * a[:, None]); q = K.hp(P); wet = smooth(.12, .17, q[:, 2]) * (q[:, 1] < .06); return c, hm * a * (1 - wet), np.clip(np.where(a > .5, ro * .78 - .30 * wet, .95), .2, 1), e
K._skin = skin
K.pose = {'hips': [.02, 0, 0], 'chest': [-.10, .06, 0], 'neck': [-.05, .20, 0], 'head': [.02, .34, .12], 'faR': [-.42, 0, .10], 'fbR': [.10, 0, 0], 'fcR': [.18, 0, 0], 'tl0': [.10, -.32, -.55], 'tl1': [.08, -.18, -.12]}
wonder(K, trace='sparks', power=tuple(pd), reach=.35)
from solid import solid; solid(K)      # small holes must not dissolve into the skin
F.save(res=.0052, tris=62000)
