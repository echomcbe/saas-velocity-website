"""ELECTRIC 11. PLATYPULSE, the one nobody believed.
Power: the line between drawing and life. It wanders over him, and where it has been he is warm and wet and real. There You Are: he shuts his eyes, a dot runs along the line and all his lightning goes where it points.
One idea: a pencil sketch that is just being believed.
Impossible body: tail, one leg and half the belly are still graphite on old paper, the tail not even filled in; the rest is glossy fur.
Face: flat teal bill, round dark eyes, honestly glad that you can see him. He waves, as in the photograph.
Differs from the class: the only one that stands upright and greets; two ways of painting on one body; no storm, one single line of light.
Motif: the line. Big (border), medium (contour loops), small (hatching). 45 golden brown, 30 parchment, 15 teal, 10 graphite."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_11'); GLOW = '#18b3a2'; F = Volt(K, ('#18d3bc', '#dcfff6')); g = np.random.default_rng(11)
H = .56; K.upright(ht=.98, W=1.30, chest=.92, belly=1.22, hunch=.04, H=H, legl=.50, legr=1.0, arml=.86, armr=.86, stance=1.25, foot='flat', paw=1.1, hand=None, fist=1.0, tail=None, neck=.10, armout=.36)
b, B = K.b, K.b.bone; h = K.h; hy = K.b.bones[K.b.names['hips']][2][1]
b.ell('hips', V(0, hy + .02, .02), V(.215, .175, .195), .08); b.ell('spine', V(0, hy + .20, .02), V(.200, .20, .175), .08)
b.ell('head', h(0, .02, -.01), V(.225, .195, .215) * H, .05 * H); b.ell('head', h(.120, -.055, .085), V(.105, .090, .105) * H, .05 * H)
for i, (z, w, y) in enumerate(((.15, .115, -.055), (.26, .125, -.070), (.36, .150, -.078), (.45, .160, -.072), (.52, .135, -.058))):   # the bill: flat, broad, a notch like a bolt
    b.ell('head', h(0, y, z), V(w, .034 if i else .055, .085) * H, .035 * H)
b.ell('jaw', h(0, -.125, .33), V(.115, .022, .15) * H, .02 * H); b.ell('fbR', K.arm[-1], V(.055, .060, .040), .04); K.nz = .60; K.mouth(-.104, .13, .56, .006, .2, 6.); K.nos = []
for s_ in (1,): b.cut('head', h(.035, -.030, .50), V(.012, .012, .016) * H, .006 * H)
K.look('big', at=(.130, .055, .150), look=(.52, .10, .85), size=.105, top='#2a1606', low='#b8742a', tilt=4, lid=.012, pupil='#0a0608', lash='#1c0f08', slit=.60, tall=.66, iris=(.02, .02, .80), glow=.12)
F.eyes(pupil=(.60, .64), glow=.15); K.freeze()
# ------------------------------------------------------------ where the belief has got to: > 0 alive, < 0 still a drawing
def life(P): return .80 * (P[:, 1] - .47) + .62 * P[:, 0] + .34 * P[:, 2] + .040 * np.sin(P[:, 0] * 13 + P[:, 2] * 5) + .022 * np.sin(P[:, 0] * 31 + 1.)
PAPER, GRA = hexc('#efe0bf'), hexc('#3a3044'); LGT = unit(V(-.35, .80, .50))
def pencil(P, N, dark=0.):
    sh = np.clip(.62 - .62 * (N @ LGT) + dark, 0, 1); w = noise3(P, 7., 2) - .5; gr = noise3(P, 90., 2); a1 = P @ unit(V(.75, .62, .20)); a2 = P @ unit(V(-.55, .75, .35)); l1 = np.abs(((a1 * 62 + 1.3 * w) % 1) - .5) * 2; l2 = np.abs(((a2 * 56 + 1.3 * w) % 1) - .5) * 2; d = smooth(1 - .75 * sh, 1.12 - .75 * sh, l1) * smooth(.22, .45, sh); d = np.maximum(d, smooth(1 - .6 * sh, 1.15 - .6 * sh, l2) * smooth(.55, .8, sh)); d = d * (.55 + .7 * gr); paper = PAPER * (1 - .10 * (noise3(P, 5., 3)) - .06 * gr)[:, None]; return mix(paper, GRA, np.clip(d * .85 + .10 * sh, 0, 1))
def border(P, c, e): s_ = life(P); w = np.exp(-(s_ / .035) ** 2); co = smooth(.0105, .0055, np.abs(s_)); c = mix(mix(c, hexc('#18d3bc'), w * .60), hexc('#f2fffb'), co); return c, e + hexc('#18d3bc') * (w * .50)[:, None] + hexc('#d8fff6') * co[:, None]
def two(live):
    def f(p, t, x, P, N): c, hm, ro, e = live(p, t, x, P, N); a = smooth(-.002, .002, life(P)); c = mix(pencil(P, N), c, a); c, e = border(P, c, e * a[:, None]); return c, hm * a, ro * a + .95 * (1 - a), e
    return f
F.fn('web', two(lambda p, t, x, P, N: (ramp(['#0f7f78', '#18b3a2', '#7ff0dc'], t), 0 * t, 0 * t + .4, 0 * p[:, None] if np.ndim(p) else np.zeros((len(t), 3)))))
# ------------------------------------------------------------ the tail: a paddle that is only outlined yet
B('tail0', 'hips', V(0, hy - .06, -.16)); B('tail1', 'tail0', V(0, .16, -.38)); TC = even(catmull([V(0, hy - .02, -.10), V(0, .20, -.30), V(0, .12, -.50), V(0, .13, -.72), V(0, .20, -.90)], 100), 26); tw = PchipInterpolator([0, .18, .55, .85, 1], [.09, .135, .185, .150, .03])(np.linspace(0, 1, 26)); X = np.linspace(-1, 1, 9); TG = TC[:, None] + V(1, 0, 0)[None, None] * (tw[:, None] * X[None])[..., None] + V(0, 1, 0)[None, None] * (.035 * (1 - X ** 2))[None, :, None]
def tailp(u, v):
    P = np.stack([u * .36, v * .9, 0 * u], 1); w = noise3(P, 6., 2) - .5; x = np.abs(u * 2 - 1); gr = noise3(P, 60., 2); l1 = np.abs((((u * .36 + v * .9) * 34 + w) % 1) - .5) * 2; l2 = np.abs((((v * .9 - u * .36) * 34 + w) % 1) - .5) * 2; k = np.maximum(smooth(.86, .97, l1), smooth(.86, .97, l2) * smooth(.75, .35, v)) * (.5 + .6 * gr); pa = smooth(.95, .35, v + .25 * w) * .80; k = k * smooth(1.05, .75, v); c = mix(np.tile(PAPER, (len(u), 1)), GRA, np.clip(k * 1.1, 0, 1)); return c, 0 * c, np.clip(np.maximum(pa, k * .95), 0, 1)
F.glass('tail', tailp, 768); t_ = np.linspace(0, 1, 26); UV = np.stack(np.meshgrid(t_, X * .5 + .5, indexing='ij')[::-1], -1); F.pane('tail', TG[:10], UV[:10], 'tail0'); F.pane('tail', TG[9:], UV[9:], 'tail1')
K.pal('lead', ['#2c2436', '#3a3044', '#2c2436'], rough=.9)
def stroke(C, r, bone, seed=0, mirror=False): C = even(np.asarray(C, float), max(8, len(C))); q = np.random.default_rng(seed); t = np.linspace(0, 1, len(C)); j = np.stack([gaussian_filter(q.normal(size=len(C)), 2.) for _ in range(3)], 1) * .006; F.tube(C + j, r * (.35 + .65 * np.sin(np.pi * np.clip(t, .02, .98)) ** .5), 'lead', bone, seg=5, mirror=mirror, raw=True)
for sg in (1, -1): stroke(np.vstack([TC[2:] + V(1, 0, 0) * (tw[2:] * sg)[:, None], TC[-1:] + V(-sg * .05, .01, -.02)]), .0050, 'tail1', 3 + sg); stroke(np.vstack([TC[4:] + V(1, 0, 0) * (tw[4:] * sg * 1.05)[:, None] + V(0, .012, 0), TC[-1:] + V(-sg * .12, .03, -.05)]), .0028, 'tail1', 13 + sg)
stroke(np.vstack([TC[3:] + V(0, .040, 0), TC[-1:] + V(0, .06, -.14)]), .0030, 'tail1', 5)
# contour loops: how the draughtsman found the round of the belly. They hover a little off the paper and stop at the line
for k, (y, n0) in enumerate(((hy - .04, V(.10, 1, .05)), (hy + .10, V(-.05, 1, .12)), (hy + .235, V(.04, 1, -.06)))):
    n0 = unit(n0); a0 = unit(np.cross(n0, V(0, 0, 1))); a1 = np.cross(n0, a0); run = []
    for a in np.linspace(0, 2 * np.pi, 73):
        p, n = K.hit(V(0, y, .01), a0 * np.cos(a) + a1 * np.sin(a), .5); p = p + n * .014
        if life(p[None])[0] < -.03 and abs(p[0]) < .27: run.append(p)
        elif len(run) > 7: stroke(run, .0034, 'spine' if k else 'hips', 20 + k); run = []
        else: run = []
    if len(run) > 7: stroke(run, .0034, 'spine' if k else 'hips', 40 + k)
# ------------------------------------------------------------ webs between the toes, spurs
nm = [n for n in K.b.names if n.endswith('R')]; print('bones', nm); at_ = lambda n: K.b.bones[K.b.names[n]][2]
ft = K.bleg[-1]; ftb = [n for n in nm if n.startswith('b')][-1]
for a in (-24, 0, 24): r_ = np.radians(a + 8); K.leaf(V(ft[0], .022, ft[2] + .03), (np.sin(r_), -.03, np.cos(r_)), (0, 1, 0), .185, .058, 'web', ftb, 'petal', bend=-.05, fold=.10, thick=.008)
hd = K.arm[-1]; hb = 'fbR'; dh = unit(V(*K.arm[-1]) - V(*K.arm[-2])); sd = unit(np.cross(dh, V(0, 0, 1)))
for a in (-34, -11, 11, 34): r_ = np.radians(a); K.leaf(V(*hd) + dh * .01, dh * np.cos(r_) + sd * np.sin(r_), (0, 0, 1), .150, .040, 'web', hb, 'petal', bend=.06, fold=.10, thick=.008)
# ------------------------------------------------------------ the dot that runs along the line
yy = [p for p in (K.hit(V(0, .47, .0), V(np.sin(a), -.25 * np.sin(a) - .1, np.cos(a)), .5) for a in np.linspace(-.6, .9, 60))]; best = min(yy, key=lambda q: abs(life(q[0][None])[0])); pd = best[0] + best[1] * .035; B('orb1', 'spine', pd); F.fn('dot', lambda p, t, x, P, N: (np.tile(hexc('#fff2a0'), (len(t), 1)), 0 * t, 0 * t + .8, np.tile(hexc('#ffe04a'), (len(t), 1)))); K.ball(pd, .017, 'dot', 'orb1', False)
# ------------------------------------------------------------ fur, bill, paper
bill = lambda A, N, q, P: (smooth(.125, .150, q[:, 2] + .25 * np.maximum(q[:, 1], -.06) - .10 * np.abs(q[:, 0])) * (q[:, 1] < .06), hexc('#18b3a2'), .06)
billt = lambda A, N, q, P: (smooth(.38, .56, q[:, 2]) * (q[:, 1] < .06) * .7, hexc('#7ff0dc'), .10)
zz = lambda A, N, q, P: (smooth(.012, .006, np.abs(q[:, 0] - np.interp(q[:, 2], [.18, .30, .305, .42, .425, .54], [.0, .030, -.030, .024, -.024, .0]))) * (q[:, 1] > -.075) * (q[:, 1] < .08) * smooth(.17, .20, q[:, 2]) * smooth(.55, .50, q[:, 2]), hexc('#ffe04a'), .8)
K.coat('#a8702c', '#8a5a22', '#6a421a', 'fur', .022, .6, marks=[K.m_region('#f0cf94', (0, hy + .14, .16), (.15, .24, .12), .35), K.m_head('#f0cf94', (.130, .02, .16), (.085, .105, .10), .4), K.m_head('#d99a48', (0, .16, .06), (.10, .07, .14), .5), bill, billt, zz], legs='#7a4e1e', tone=.22, gap=.3, mouthc='#2a1420')
sk0 = K._skin
def skin(P, N): c, hm, ro, em = sk0(P, N); a = smooth(-.002, .002, life(P)); c = mix(pencil(P, N), c, a); c, e = border(P, c, em * a[:, None]); q = K.hp(P); wet = smooth(.12, .17, q[:, 2]) * (q[:, 1] < .06); return c, hm * a, np.clip(np.where(a > .5, ro * .78 - .30 * wet, .95), .2, 1), e
K._skin = skin
K.pose = {'hips': [-.04, 0, .04], 'spine': [-.03, .06, -.05], 'chest': [-.02, .08, -.04], 'head': [.02, .20, .14], 'faR': [0, 0, 2.05], 'fbR': [0, 0, .45], 'faL': [-.35, 0, -.10], 'fbL': [-.5, 0, 0]}
wonder(K, trace='sparks', power=tuple(pd), reach=.35)
F.save(res=.0052, tris=62000)
