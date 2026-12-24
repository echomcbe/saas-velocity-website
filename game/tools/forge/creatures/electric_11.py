"""ELECTRIC 11. PLATYPULSE, the one nobody believed.
He is a blueprint that the current is drawing to life: behind the running line white ink on glowing blue paper, in front of it fur, weight and breath.
Power: the line itself. It wanders over him, and where it has been he is warm and wet and real. There You Are: he shuts his eyes, a dot runs along the line and all his lightning goes where it points.
Impossible body: from the ribs back he is flat light with construction lines that shoot past his edges, and the tail is not even filled in; the front is night-blue fur.
Face: a broad bill that glows from within like a lamp shade, fine sensors of light in rows on it; it is the lamp he is drawn by. Dark listening eyes over it.
Differs from the class: the lowest and roundest, no legs to speak of; two ways of being on one body; no storm, one single line of light.
Motif: the drawn line. Big (border), medium (construction circles), small (grid). 45 blueprint blue, 25 night-blue fur, 15 white, 15 lamp gold."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_11'); GLOW = '#4fa8ff'; F = Volt(K, ('#4fa8ff', '#e6f6ff')); g = np.random.default_rng(11)
H = .54; S, L = .40, .36; K.quad(S=S, L=L, H=H, neck=[(0, .36, .38), (0, .37, .48), (0, .385, .56)], head=(0, .395, .62), tail=[(0, .33, -.42), (0, .30, -.46), (0, .28, -.50), (0, .27, -.52), (0, .27, -.54), (0, .27, -.56)], tr=(.10, .08, .06, .05, .04, .02), nr=(.170, .150, .135), limb=.92, wide=1.25, deep=1.0, paw=.9, toes=5)
b, B = K.b, K.b.bone; h = K.h
b.ell('spine', V(0, .335, -.02), V(.225, .185, .32), .10); b.ell('hips', V(0, .325, -.26), V(.205, .175, .22), .10); b.ell('chest', V(0, .325, .24), V(.190, .160, .22), .10)
b.ell('head', h(0, .010, -.02), V(.205, .165, .235) * H, .07 * H); b.ell('head', h(.095, -.050, .10), V(.095, .085, .12) * H, .06 * H)
for i, (z, w, y) in enumerate(((.17, .112, -.050), (.27, .128, -.070), (.36, .152, -.080), (.45, .166, -.078), (.53, .148, -.066))): b.ell('head', h(0, y, z), V(w, .032 if i else .050, .095) * H, .075 * H)   # the bill: flat, broad at the end
b.ell('jaw', h(0, -.112, .36), V(.134, .026, .185) * H, .03 * H); K.nz = .68; K.nos = []; mo_ = K.mouth; mo_(-.102, .16, .56, .0026, .2, 3.)
b.cut('head', h(.036, -.046, .46), V(.012, .012, .016) * H, .006 * H); b.cap('head', h(.075, .095, .16), h(.150, .080, .02), .022 * H, .030 * H, .03 * H)
K.freeze(); EG = unit(V(.74, .22, .64)); ER = .054 * H; EC = seat(K, h(.03, .050, .08), EG, ER); socket(K, 'head', EC, EG, ER, (1.0, .80), lid=1.20, k=.012); K.freeze(); ball_eye(F, 'eye_', EC, EG, ER, ('#1a2f9c', '#3f94ff', '#d6f4ff'), rim='#0a0c30', white='#1a1c4a', pupil=(.58, .58), size=1.10, glow=.45)
# ------------------------------------------------------------ where the belief has got to: > 0 alive, < 0 still a drawing
def life(P): return .92 * (P[:, 2] - .09) + .38 * (P[:, 1] - .30) + .16 * P[:, 0] + .032 * np.sin(P[:, 1] * 16 + P[:, 0] * 6) + .016 * np.sin(P[:, 1] * 37 + 1.)
PAPER, INK = hexc('#1f50d8'), hexc('#f4faff')
def rule(q, step, w): d = np.abs(((q / step + .5) % 1) - .5) * step; return smooth(w * 1.5, w * .6, d)      # lines at even distances, w: half width in metres
def drawn(P, N):   # white ink on glowing blue paper: a fine grid, the ribs and long lines of a construction drawing. No shading at all, so it stays flat beside the fur
    P = P * V(1, 1, 1); w = (noise3(P, 9., 2) - .5) * .008; th = np.arctan2(P[:, 0], P[:, 1] - .30); r = np.hypot(P[:, 0], P[:, 1] - .30); side = np.abs(N[:, 0]) > .62; top = np.abs(N[:, 1]) > .62; g1 = np.maximum(rule(P[:, 2], .026, .0006), np.where(side, rule(P[:, 1], .026, .0006), rule(P[:, 0], .026, .0006)))
    rib = rule(P[:, 2] + .25 * np.abs(P[:, 0]) * 0 + w, .104, .0021); lon = rule(th * .19 + w, .19 * np.pi / 6, .0017) * smooth(.05, .08, r); ha = rule(P[:, 2] * .8 + P[:, 1] * .6 + w, .013, .0010) * smooth(-.30, -.62, N[:, 1]) * .75; pr = noise3(P, 120., 2); k = np.clip(np.max([g1 * .32, rib * .95, lon * .9, ha], 0) * (.72 + .45 * pr), 0, 1)
    pp = PAPER * (.86 + .22 * noise3(P, 6., 3) + .10 * pr)[:, None]; return mix(pp, INK, k), k
sheetglow = lambda c, k: c * (.42 + .55 * k)[:, None]
def border(P, c, e): s_ = life(P); w = np.exp(-(s_ / .035) ** 2); co = smooth(.0105, .0055, np.abs(s_)); c = mix(mix(c, hexc('#58c4ff'), w * .75), hexc('#ffffff'), co); return c, e + hexc('#3f9cff') * (w * .75)[:, None] + hexc('#f2fbff') * co[:, None]
def two(live):
    def f(p, t, x, P, N): c, hm, ro, e = live(p, t, x, P, N); a = smooth(-.002, .002, life(P)); q, k = drawn(P, N); e = e * a[:, None] + sheetglow(q, k) * (1 - a)[:, None]; c = mix(q, c, a); c, e = border(P, c, e); return c, hm * a, ro * a + .95 * (1 - a), e
    return f
F.fn('web', two(lambda p, t, x, P, N: (ramp(['#4a3a86', '#6a3a78', '#d8651a', '#ffb040'], t), 0 * t, 0 * t + .4, ramp(['#4a3a86', '#6a3a78', '#d8651a', '#ffb040'], t) * (.05 + .3 * t)[:, None])))
# ------------------------------------------------------------ the tail: a paddle that is only outlined yet
B('tl0', 'hips', V(0, .32, -.42)); B('tl1', 'tl0', V(0, .30, -.72)); TC = even(catmull([V(0, .33, -.36), V(0, .33, -.52), V(0, .31, -.72), V(0, .33, -.94), V(0, .40, -1.12)], 100), 26); tw = PchipInterpolator([0, .18, .55, .85, 1], [.125, .165, .215, .170, .03])(np.linspace(0, 1, 26)); X = np.linspace(-1, 1, 9); TG = TC[:, None] + V(1, 0, 0)[None, None] * (tw[:, None] * X[None])[..., None] + V(0, 1, 0)[None, None] * (.045 * (1 - X ** 2))[None, :, None]
def tailp(u, v):   # a sheet of blue light with the plan of a tail on it, thinner towards the end
    x, y = (u - .5) * .36, v * .9; w = (noise3(np.stack([x, y, 0 * x], 1), 9., 2) - .5) * .006; k = np.max([rule(x, .026, .0007) * .4, rule(y, .026, .0007) * .4, rule(x + y + w, .075, .0019), rule(x - y + w, .075, .0019), rule(x + .015, .36, .0022)], 0) * smooth(1.05, .80, v); c = mix(np.tile(PAPER, (len(u), 1)), INK, np.clip(k, 0, 1)); pa = smooth(1.02, .20, v) * .72 + .10; return c, sheetglow(c, k), np.clip(np.maximum(pa, k), 0, 1)
F.glass('tail', tailp, 768); t_ = np.linspace(0, 1, 26); UV = np.stack(np.meshgrid(t_, X * .5 + .5, indexing='ij')[::-1], -1); F.pane('tail', TG[:10], UV[:10], 'tl0'); F.pane('tail', TG[9:], UV[9:], 'tl1')
F.fn('lead', lambda p, t, x, P, N: (np.tile(INK, (len(t), 1)), 0 * t, 0 * t + .9, np.tile(hexc('#dcecff') * .85, (len(t), 1))))
def stroke(C, r, bone, seed=0, mirror=False): C = even(np.asarray(C, float), max(8, len(C))); q = np.random.default_rng(seed); t = np.linspace(0, 1, len(C)); j = np.stack([gaussian_filter(q.normal(size=len(C)), 2.) for _ in range(3)], 1) * .006; F.tube(C + j, r * (.35 + .65 * np.sin(np.pi * np.clip(t, .02, .98)) ** .5), 'lead', bone, seg=5, mirror=mirror, raw=True)
for sg in (1, -1): stroke(np.vstack([TC[2:] + V(1, 0, 0) * (tw[2:] * sg)[:, None], TC[-1:] + V(-sg * .05, .01, -.02)]), .0050, 'tl1', 3 + sg); stroke(np.vstack([TC[4:] + V(1, 0, 0) * (tw[4:] * sg * 1.05)[:, None] + V(0, .012, 0), TC[-1:] + V(-sg * .12, .03, -.05)]), .0028, 'tl1', 13 + sg)
stroke(np.vstack([TC[3:] + V(0, .040, 0), TC[-1:] + V(0, .06, -.14)]), .0030, 'tl1', 5)
# construction circles: how the draughtsman found the round of the belly. They hover off the paper, run past his edges and stop at the living line
for k, (z0, rr, c0) in enumerate(((-.10, .262, .330), (-.24, .250, .322), (-.37, .190, .318))):
    a = np.linspace(0, 2 * np.pi, 97); C = np.stack([np.sin(a) * rr, c0 + np.cos(a) * rr * .86, 0 * a + z0], 1); ok = (C[:, 1] > .012) & (life(C) < -.01); run = []
    for q, o in zip(np.vstack([C, C[:1]]), np.r_[ok, False]):
        if o: run.append(q)
        else:
            if len(run) > 9: stroke(run, .0030, 'hips' if k else 'spine', 20 + k)
            run = []
for (a, c), r_, sd in ((((.262, .33, -.10), (.150, .34, -1.02)), .0022, 41), (((0, .565, .02), (0, .47, -1.22)), .0024, 43)):      # two long lines that shoot past the tail
    q = np.linspace(0, 1, 30)[:, None]; L_ = lerp(V(*a)[None], V(*c)[None], q); stroke(L_, r_, 'hips', sd, a[0] > 0)
sp = [K.hit(V(0, .33, z), V(0, 1, 0), .5)[0] + V(0, .014, 0) for z in np.linspace(-.02, -.42, 16)]; stroke(sp, .0034, 'hips', 31)      # the long line of his back
# ------------------------------------------------------------ webs between the toes, spurs
for J, bn in ((K.fr, 'fcR'), (K.bk, 'bcR')):
    j = J[-1]
    for a in (-46, -16, 16, 46): r_ = np.radians(a + 10); K.leaf(V(j[0], .016, j[2] + .030), (np.sin(r_), .02, np.cos(r_)), (0, 1, 0), .108, .030, 'web', bn, 'petal', bend=-.05, fold=.08, thick=.006)
# ------------------------------------------------------------ the dot that runs along the line
yy = [p for p in (K.hit(V(0, .33, z), V(1, .45, 0), .5) for z in np.linspace(-.25, .3, 60))]; best = min(yy, key=lambda q: abs(life(q[0][None])[0])); pd = best[0] + best[1] * .035; B('orb1', 'spine', pd); F.fn('dot', lambda p, t, x, P, N: (np.tile(hexc('#ffffff'), (len(t), 1)), 0 * t, 0 * t + .8, np.tile(hexc('#ffe9b0'), (len(t), 1)))); K.ball(pd, .015, 'dot', 'orb1', False)
# ------------------------------------------------------------ fur, bill, paper
K.coat('#5a62c0', '#434a9e', '#33367c', 'fur', .036, 1.2, marks=[K.m_region('#9a86d8', (0, .20, .22), (.17, .09, .30), .6), K.m_head('#a89cf0', (.120, .085, .13), (.055, .038, .06), .6), K.m_head('#7a80dc', (0, .16, .06), (.10, .07, .14), .5)], legs='#4a3a86', tone=.34, gap=.55, mouthc='#5a2410')
sk0 = K._skin; SR = np.random.default_rng(3)
def lamp(P, N, q):   # the bill is a lamp shade: light comes through where it is thin and broad, a darker seam runs round its edge; rows of fine sensors shine white
    z, x, y = q[:, 2], q[:, 0], q[:, 1]; ct = np.exp(-(((z - .40) / .20) ** 2 + (x / .115) ** 2)); k = np.clip(.10 + .78 * ct + .16 * (noise3(P, 11., 3) - .5), 0, 1); c = ramp(['#8a2f1c', '#d8651a', '#ff9d28', '#ffc860'], k); edge = np.exp(-(np.abs(y + .092) / .012) ** 2) * smooth(.2, .3, z); c = mix(c, hexc('#7a2a1c'), edge * .7)
    rw = np.round(z / .030); u_ = x / .026 + .5 * (rw % 2); d = np.hypot((u_ - np.round(u_)) * .026, z - rw * .030); rr = .0036 + .0034 * (np.modf(np.abs(np.sin(rw * 12.9 + np.round(u_) * 78.2) * 43758.5))[0]); fl = smooth(.20, .25, z) * smooth(.50, .72, np.abs(N[:, 1])); s_ = smooth(rr * 1.25, rr * .7, d) * fl; hl = np.exp(-(d / (rr * 2.4)) ** 2) * fl; return mix(mix(c, hexc('#fff0c4'), hl * .4), hexc('#ffffff'), s_), c * (.16 + .50 * k)[:, None] * (1 - .5 * edge)[:, None] + s_[:, None] * .6
def skin(P, N):
    c, hm, ro, em = sk0(P, N); q = K.hp(P); wet = smooth(.125, .155, q[:, 2] + .25 * np.maximum(q[:, 1], -.06) - .10 * np.abs(q[:, 0])) * (q[:, 1] < .06); lc, le = lamp(P, N, q); c = mix(c, lc, wet); em = em * (1 - wet)[:, None] + le * wet[:, None]; a = smooth(-.002, .002, life(P)); d, k = drawn(P, N); em = em * a[:, None] + sheetglow(d, k) * (1 - a)[:, None]; c = mix(d, c, a); c, em = border(P, c, em); return c, hm * a * (1 - wet), np.clip(np.where(a > .5, ro * .85 - .35 * wet, .95), .2, 1), em
K._skin = skin
K.pose = {'hips': [.02, 0, 0], 'chest': [-.10, .06, 0], 'neck': [-.05, .20, 0], 'head': [.02, .34, .12], 'faR': [-.42, 0, .10], 'fbR': [.10, 0, 0], 'fcR': [.18, 0, 0], 'tl0': [.10, -.32, -.55], 'tl1': [.08, -.18, -.12]}
wonder(K, trace='sparks', power=tuple(pd), reach=.35)
from solid import solid; solid(K)      # small holes must not dissolve into the skin
F.save(res=.0052, tris=62000)
