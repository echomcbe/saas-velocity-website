"""FIRE 9. FLAMAROSA, the Dancer on the Burning Lake.
ONE IDEA: a flamingo whose feathers are the evening fire of the lake; she dances two beats ahead of everyone.
Impossible body: from the breast down she is no bird but a dress of flames, tier on tier, that swings with every step, and she stands in it on one leg of black glass.
Animal family: flamingo: neck in a loop, bent beak with a black tip, legs without end, one folded away.
FACE: narrow, proud, half closed eyes under a lash of flame.
HER RING: the neck curls into a ring, the beak almost at the breast, and burns on the outside. MOTIF: the swung curve. Big: neck and train. Medium: skirt flames. Small: feathers of the breast.
COLOUR: hot rose, crimson, peach, obsidian.
DIFFERS from the class: tall, thin, pink; swinging fire that hangs like cloth instead of standing up; the only dancer.
Power: the skirt and train, that wind up into a spiral of fire, Last Dance on the Lake."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
PI = np.pi; GLOW = '#ff7aa0'
K = Beast('fire_09'); b = K.b; B = b.bone; K.alive = .07; K.shade = (.60, .40, .58)
H = K.H = .44; K.S, K.L = 1.1, .3; HC = K.hc = V(0, 1.760, .560); h = K.h; e, c = K._e, K._c
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.10, -.10]); B('spine', 'hips', [0, 1.14, .0]); B('chest', 'spine', [0, 1.20, .10])
b.ell('spine', [0, 1.150, -.01], [.150, .165, .260], .08, rot(-16)); b.ell('chest', [0, 1.200, .125], [.135, .150, .160], .08); b.ell('hips', [0, 1.120, -.190], [.105, .110, .170], .08, rot(-10))
NP = [V(0, 1.24, .16), V(0, 1.42, .165), V(0, 1.60, .070), V(0, 1.80, .050), V(0, 1.965, .170), V(0, 2.015, .350), V(0, 1.930, .500), V(0, 1.810, .555)]
NL = K.spine([f'neck{i}' if i else 'neck' for i in range(6)], 'chest', NP, [.105, .066, .052, .046, .043, .043, .046, .056], .04); B('head', 'neck5', HC + V(0, .07, -.01)); B('jaw', 'head', HC + V(0, -.02, .05)); K.nk = [V(0, 1.24, .16), HC]; K.nb = K.nk[0]; K.nline = NL; K.bline = catmull([V(0, 1.22, .18), V(0, 1.17, 0), V(0, 1.12, -.22)], 40); K.tail = [V(0, 1.12, -.3), V(0, 1.1, -.4)]
# ================= head, bent towards the breast, long bent beak
e('head', (0, .02, -.01), (.150, .165, .185), .06); e('head', (0, .070, .080), (.105, .095, .120), .05); e('head', (.085, -.03, .05), (.070, .085, .110), .05); c('head', (.045, .090, .150), (.140, .080, .030), .020, .022, .04)
K.pal('beak', ['#ffd2be', '#ffb09a', '#ff8f86', '#2a1620', '#120c12'], rough=.45); K.beak([(.075, .150), (.075, .270), (.030, .390), (-.075, .470), (-.190, .480), (-.255, .455)], r=(.148, .150, .175), width=.066, low=[(-.030, .130), (-.045, .260), (-.120, .355), (-.205, .415)], lowr=.80)
K.look('sly', at=(.108, .045, .118), look=(.82, .10, .56), size=.080, top='#c4123c', low='#ffd26a', pupil='#22040e', lash='#1c1018', slit=.40, tall=.72, iris=(.08, .05, .66), tilt=4, lid=.014, glow=.9)
# ================= legs of black glass
K.pal('claw', ['#1c1518', '#3a2028', '#ff7a5a'], rough=.35); K.limb('b', 'hips', [(.080, 1.080, -.040), (.115, .860, .060), (.125, .455, -.035), (.130, .045, .015)], [.082, .036, .0195, .0185], 'talon', .95, 3, (1.35, .9), k=.04); b.ell('bbR', [.125, .455, -.035], [.028, .038, .030], .02)
for q in (-.31, .31): d = V(np.sin(q), 0, np.cos(q)); b.slab('bcR', V(.130, .030, .015) + d * .03, V(.130, .020, .015) + d * .110, .026, .036, V(0, 1, 0), .20, .010)
K.freeze(); F = FireA(K); F.eyes(glow=.6, calm=.2)
# ================= colours of flame and feather
ROSE = ['#ffc2ae', '#ff7f9c', '#ff3f78', '#e01f4a', '#ff6a2c', '#ffc25a']
def plume(p, t, x, P, N): rb = np.exp(-(x / .10) ** 2) * smooth(1, .6, t); br = .5 + .5 * np.sin((t - .35 * x) * 110); c = ramp(ROSE, np.clip(t + .10 * x * t, 0, 1)); c = c * (1 - .16 * br * smooth(1, .7, t))[:, None]; c = mix(c, X_('#ffd9b0'), rb * .5); g = lerp(.05, .60, smooth(.45, 1., np.clip(t + .15 * x, 0, 1))); return c, .0012 * rb - .0006 * br, np.full(len(t), .75), c * g[:, None]
def inkfeather(p, t, x, P, N): c = ramp(['#ff6f94', '#ff3f6c', '#c01a44', '#3a1220', '#150e14'], np.clip(t * 1.05, 0, 1)); br = .5 + .5 * np.sin((t - .35 * x) * 110); ed = smooth(.80, .98, x) * smooth(.45, .8, t); c = c * (1 - .16 * br)[:, None]; c = mix(c, X_('#ff6a2c'), ed * .9); return c, -.0006 * br, np.full(len(t), .65), X_('#ff5a2c') * (ed * .55)[:, None]
F.fn('plume', plume); F.fn('ink', inkfeather); K.pal('cov', ['#ff5f8f', '#ff86a2', '#ffc0ae'], rough=.8)
# ================= wings: raised a little, like arms in a dance; the pens are dipped in ink
K.wing((.110, 1.250, .080), (.300, 1.330, -.050), (.440, 1.480, -.060), (.560, 1.630, -.120), pals=('ink', 'plume', 'cov'), prim=8, sec=8, Lp=.62, Ls=.44, w=.058, back=(.25, -.45, -1), out=(.55, .55, -.75), arm=.036, face=(.7, .45, .55), cov=2)
# ================= the dress: three tiers of flame feathers, long behind, they fall and swing up at the tips
for n_, par, at in (('veilF', 'hips', (.12, 1.05, .10)), ('veilS', 'hips', (.15, 1.05, -.12)), ('veilT', 'hips', (.05, 1.08, -.28))): K.pair(n_, par, at)
RG = np.random.default_rng(9)
for r, (y0, n_, L0, out, w) in enumerate(((1.070, 9, .66, .42, .066), (1.115, 9, .50, .62, .060), (1.165, 8, .36, .85, .052))):
    for i in range(n_):
        a = np.radians(lerp(14, 176, (i + (.5 if r % 2 else .0)) / (n_ - .5))); d = V(np.sin(a), 0, np.cos(a)); p, n = K.hit(V(0, y0, -.05), d, .5); bk = smooth(.2, -1, d[2]); L_ = L0 * lerp(.46, 1.62, bk ** .8) * RG.uniform(.94, 1.06); f = unit(d * out + V(0, -1. + .45 * bk, -.55 * bk)); bn = 'veilFR' if a < 1.0 else 'veilSR' if a < 2.2 else 'veilTR'
        K.leaf(p - n * .02, f, d + V(0, .35, 0), L_, w * lerp(.95, 1.25, bk), 'plume', bn, 'leaf', bend=.30 + .22 * bk, side=.10 * (-1) ** i, fold=.22, m=12)
F.stuff('firesilk', ['#ff9aa8', '#ff4f80', '#f02a52', '#ff6a2c', '#ffc060'], glow=(.25, .75), dense=.80, streak=.8, edge='#ffb84a', rag=1.2)
for a, L_, w, bn, sw in ((.35, .34, .13, 'veilFR', .1), (1.05, .52, .17, 'veilFR', .15), (1.75, .86, .20, 'veilSR', .22), (2.35, 1.02, .20, 'veilSR', .30), (2.90, 1.22, .18, 'veilTR', .34)):
    d = V(np.sin(a), 0, np.cos(a)); s_ = V(np.cos(a), 0, -np.sin(a)); p = V(0, 1.08, -.06) + d * .11; F.veil([p, p + (d * .28 + V(0, -.26, 0)) * L_, p + (d * .46 + V(0, -.56, 0) + s_ * .06) * L_, p + (d * .74 + V(0, -.74, 0)) * L_, p + (d * 1.10 + V(0, -.70 + sw * .5, 0)) * L_], [.08, w * .85, w * 1.15, w, .04], 'firesilk', bn, s_, bn, .16, mirror=True, bow=.25)
# ================= the burning ring: low flames on the outside of the neck, highest at the crown of the curve, and a lash on the head
CEN = V(0, 1.66, .34); M = len(NL)
for r, t in enumerate(np.linspace(.03, .50, 9)):      # breast and lower neck in small ordered feathers, thinning out upwards
    for a in np.radians((0, 40, 80, 120, 160) if r % 2 == 0 else (20, 60, 100, 140)): p, T, n = K.aim(NL, t, a, .3); K.leaf(p - n * .006, -T + n * .12, n, .125 - .10 * t, .034 - .026 * t, 'cov', 'neck' if t < 1 / 6 else f'neck{min(5, int(t * 6))}', 'feather', bend=.08, fold=.14, mirror=a > .01, m=6)
for i in range(24):      # one low running fire, leaning along the neck like grass in the wind
    t = .10 + .82 * i / 23; p0 = bez(NL, t); o = p0 - CEN; T = bez(NL, min(1, t + .03)) - p0; o = unit(o - unit(T) * (o @ unit(T))); p, n = K.hit(p0, o, .2); bn = 'neck' if t < 1 / 6 else f'neck{min(5, int(t * 6))}'; F.lick(p - o * .012 + V(.010 * (-1) ** i, 0, 0), o * .42 - unit(T) * 1., np.interp(t, [0, .3, .7, 1], [.12, .20, .24, .16]) * RG.uniform(.9, 1.1), .030, bn, .06, .12, phase=i * 1.9, core=i % 3 == 0, more=0)
for k, (dx, L_) in enumerate(((0, .24), (.4, .19))): p, n = K.hit(h(0, .05, -.03), V(dx, 1, -.6), .3); F.lick(p, V(dx, .7, -1), L_, .026, 'head', .1, .5, mirror=dx > 0)
# ================= paint
def leg(A, N, q, P): return smooth(.98, .80, A[:, 1]) * (q[:, 2] > -9), ramp(['#120c12', '#1f141b', '#4a1c2a'], smooth(.5, .98, A[:, 1])), 0.
def seams(A, N, q, P): l, i, ed = cracks(P * V(1, .45, 1), .050, 5, .5, .05); return smooth(.10, .02, ed) * smooth(.92, .75, A[:, 1]) * smooth(.06, .16, A[:, 1]), '#ff5a3a', .45
def ringglow(A, N, q, P): return smooth(1.32, 1.62, P[:, 1]) * smooth(.0, .9, ((P - CEN) * N).sum(1) / (np.linalg.norm(P - CEN, axis=1) + 1e-6)) * (np.linalg.norm(q, axis=1) > .3) * .6, '#ff9a4a', .35
K.coat('#ff4a80', '#ff7a9a', '#ffc4b0', tex='feather', size=.034, relief=1.5, rough=.85, tone=.24, gap=.50, bellyw=.35, mouthc='#5a1024', marks=[
    K.m_region('#ffd0b8', (0, 1.20, .24), (.11, .16, .12), .5), K.m_region('#c81f50', (0, 1.08, -.12), (.2, .10, .32), .5), ringglow, leg, seams, K.m_head('#ffd6c4', (0, .0, .14), (.14, .10, .06), .4), K.m_head('#d81f56', (.12, .05, .09), (.09, .07, .12), .4)])
K.pose = dict(root=[0, -.45, 0], hips=[-.04, 0, .03], chest=[-.04, .06, 0], neck=[0, .06, 0], neck2=[0, .10, 0], neck4=[0, .16, 0], head=[-.10, .22, .06], baR=[-1.30, .10, .10], bbR=[1.75, 0, 0], bcR=[.55, 0, 0], baL=[.06, 0, -.05], bbL=[-.02, 0, .02], waR=[0, -.10, .12], waL=[0, .10, .30], wbL=[0, 0, -.10])
from wonder import wonder
wonder(K, flow=[('plume', .4), ('fire', .3)], shed=[('plume', .9)], into='petals', trace='ripples', power=(0, .92, -.10), reach=.42)
F.save(tris=46000)
