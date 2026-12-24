"""ICE 10. PUFFALIER, the Knight of the Sea Cliffs.
ONE IDEA: one plump puffin knight. His great beak in bands of glowing ice is shield and lance at once; a plume of ice sweeps back from his brows.
Power: the beak bands, Banded Beak and Nested Rings.
ANIMAL: puffin. Upright stout egg, big round head, white cheeks, deep triangular beak, coral webbed feet, a cape of snow.
COLOUR: navy and snow, glacier blue and coral in the beak. DIFFERS: the small proud one of the class; no armour, no ghost."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_10'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(10); K.shade = (.60, .64, .90)
tn('beak', ['#1e58b8', '#3f9fe0', '#9fe6fa', '#ffffff', '#ff9066', '#ff7a55', '#ff9066', '#ffffff', '#ff6a4a', '#f2483a', '#ffb090'], glow=(.14, .30), rough=.14); tn('lid', ['#10182e', '#c9d4ea', '#eef2fb']); tn('coral', ['#ff6a3c', '#ff8a5c', '#ffb090'], rough=.45); tn('claw', ['#2a2350', '#141030'], rough=.4)
tn('nv', ['#0a1128', '#152450', '#2c4c8c', '#5f8fd8'], barbs=.35, under=.1); tn('wh', ['#c9d8f4', '#ffffff', '#ffffff'], barbs=.25, under=.1); tn('plume', ['#2f86d8', '#6fd4f4', '#d8faff', '#ffffff'], glow=(.14, .34), rough=.16); tn('quill', ['#152450', '#2c4c8c', '#6fc3ea', '#e4f8ff'], barbs=.3, glow=(0, .2))
H = .92; hc = V(0, .90, .10); K.H, K.hc, K.S, K.L = H, hc, .8, .25; h = K.h; K.nb = V(0, .66, .02); K.nk = [K.nb, hc]; K.tail = [V(0, .26, -.26), V(0, .18, -.40)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .30, -.02)); B('spine', 'hips', V(0, .42, 0)); B('chest', 'spine', V(0, .54, .02)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.12, -.03)); B('jaw', 'head', h(0, -.08, .12)); B('tail0', 'hips', V(0, .28, -.22))
b.ell('hips', V(0, .34, -.02), [.245, .235, .245], .07); b.ell('chest', V(0, .53, .065), [.245, .235, .230], .09); b.cap('neck', V(0, .62, .03), h(0, -.06, -.02), .185, .185, .08); b.slab('tail0', V(0, .30, -.20), V(0, .19, -.38), .10, .08, V(0, 1, .4), .35, .05)
K.pair('w', 'chest', V(.21, .60, .0)); b.slab('wR', V(.205, .60, -.01), V(.40, .33, -.02), .100, .050, unit(V(1, .5, .1)), .34, .05)
K.pair('ba', 'hips', V(.12, .20, 0)); b.cap('baR', V(.115, .24, 0), V(.145, .050, .03), .055, .030, .025)
toes = [V(.150 + .12 * np.sin(a), .020, .05 + .15 * np.cos(a)) for a in (-.52, .08, .68)]
for q in toes: b.cap('baR', V(.145, .034, .03), q, .026, .017, .02); b.cap('baR', q, q + unit(q - V(.145, .03, .03)) * .028 + V(0, -.008, 0), .012, .004, .006)
for i in range(2): b.slab('baR', V(.147, .022, .05), (toes[i] + toes[i + 1]) / 2 * V(1, 1, .93), .030, .052, V(0, 1, 0), .28, .012)
e, cc = K._e, K._c; K.nz = .2
e('head', (0, .012, -.005), (.248, .240, .240), .05); e('head', (.095, -.055, .085), (.135, .125, .125), .08); cc('head', (.060, .118, .150), (.175, .128, .070), .036, .028, .05)
orb(K, (.135, .042, .178), (.68, .02, .73), .0640, ['#123a78', '#1f6fc0', '#5cc8f0', '#d8f8ff'], pupil=.56, lid='lid', tall=.95, opn=.88, tilt=8, lit=1.3)
# ================================================================ the beak: a deep blade of ice in bands, shield and lance in one
def beak(bone, pts, r, t0, t1, flat):
    C = line([h(*p) for p in pts], 46); q = np.linspace(0, 1, 46); rr = pch(np.linspace(0, 1, len(r)), r)(q) * H
    for at in (.20, .44, .66): rr = rr * (1 + .09 * bump(q - at, .022) - .05 * bump(q - at - .045, .015))      # the bands fit inside one another like rings
    K.rope(C, rr, 'beak', bone, seg=16, up=V(1, 0, 0), flat=flat, t=lerp(t0, t1, q))
beak('head', [(0, -.010, .185), (0, -.012, .300), (0, -.040, .405), (0, -.095, .490), (0, -.185, .540)], [.130, .122, .098, .062, .026, .002], 0, 1, .42)
beak('jaw', [(0, -.128, .185), (0, -.135, .285), (0, -.145, .385), (0, -.168, .470)], [.055, .058, .044, .022, .002], .02, .94, .46)
# ================================================================ the plume: ice brows that sweep back like a helmet crest
def plume(pts, w, bone, mirror=True, flat=.35):
    C = line([h(*p) for p in pts], 18); K.rope(C, np.array([w * .55, w, w * .82, w * .5, .001]) * H, 'plume', bone, seg=8, up=V(1, .2, 0), flat=flat, mirror=mirror)
for i, (x, y, l, lift, w) in enumerate(((.022, .200, 1.00, .30, .052), (.075, .180, .86, .22, .046), (.125, .150, .68, .10, .040), (.165, .115, .46, .02, .030))):
    plume([(x, y, .150), (x * 1.25, y + .10 + lift * .35, .035), (x * 1.6, y + .12 + lift * .55, -.16 * l - .05), (x * 2.0, y + .02 + lift * .60, -.36 * l - .06), (x * 2.3, y - .02 + lift * .85, -.52 * l - .06)], w, 'head')
# ================================================================ wings, coat of feathers, cape of snow
for i in range(15):
    u = i / 14.; p = lerp(V(.245, .56, -.02), V(.40, .33, -.03), u); K.quill(p, unit(V(.30, -1., -.30) + V(.25, .1, 0) * u), V(1, .4, .1), lerp(.11, .21, u), .034, 'quill', 'wR', 'shard', bend=.06, camber=.3, m=6, nx=3)
def b_keep(P, N): q = (P - hc) / H; return (P[:, 1] > .13) & (np.linalg.norm((q - V(.135, .042, .178)) / V(.095, .095, .12), axis=1) > 1) & ~((q[:, 2] > .12) & (np.abs(q[:, 0]) < .085) & (q[:, 1] > -.20) & (q[:, 1] < .15)) & (P[:, 0] < .26)
def b_white(P): q = (P - hc) / H; f = np.linalg.norm((q - V(.13, -.02, .15)) / V(.165, .175, .22), axis=1) < 1.; return f | ((P[:, 2] - .03 - .30 * P[:, 0] > 0) & (P[:, 1] < .65) & (P[:, 0] < .21))
face = lambda P: P[:, 1] > .72
pelt(K, (0, .1, -.5), (.5, 1.25, .6), b_keep, lambda P, N: np.tile(V(0, -1, -.45), (len(P), 1)) + face(P)[:, None] * V(.2, .5, -.8), lambda P, N: np.where(face(P), .034, .062), lambda P, N: np.where(face(P), .0135, .025), lambda P, N: np.select([P[:, 1] > .70, P[:, 1] > .42], ['head', 'chest'], 'hips'), lambda P, N: np.where(b_white(P), 'wh', 'nv'), lift=.06, width=.24, sag=.03, m=3)
S.tex('cape', 1024, 256, comb(['#d8e6ff', '#ffffff', '#f4faff', '#bfeafc', '#6fc3ea'], 4.2, .60, .16, n=5), blend=False, rough=.7)
for row, (n_, y0, z0, w_, L_, spread) in enumerate(((11, .71, -.11, .070, .62, .46), (9, .73, -.08, .065, .40, .34))):
    for i in range(n_):
        u = lerp(-1, 1, i / (n_ - 1.)); p = V(.17 * u, y0 - .05 * u * u, z0 - .09 * (1 - u * u) + .06 * abs(u)); l = L_ * rg.uniform(.85, 1.12)
        C = line([p, p + V(u * .10, -.06 * l, -.17 - .05 * row), p + V(u * spread * .55, -l * .55, -.24), p + V(u * spread, -min(l, p[1] - .06), -.30 + .05 * row), p + V(u * spread * 1.25, -min(l, p[1] - .05) + .02, -.42)], 9)
        S.ribbon('cape', C, unit(V(1, 0, u * .8)), [w_ * .5, w_, w_ * 1.15, w_, w_ * .5], 'chest', n=3, cup=.35, wave=.08, ph=i)
def white(A, N, q, P): f = smooth(1.08, .94, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.13, -.02, .15)) / V(.165, .175, .22), axis=1)); by = smooth(-.08, .08, A[:, 2] - .03 - .30 * np.abs(A[:, 0])) * smooth(.68, .60, A[:, 1]) * smooth(.23, .19, np.abs(A[:, 0])); return np.maximum(f, by), '#fbfcff', .03
def stripe(A, N, q, P): x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; u = np.clip((.17 - z) / .24, 0, 1); return smooth(.020, .008, np.abs(y - .030 + .075 * u ** 1.6) - .006 * (1 - u)) * (z < .15) * (z > -.07) * (x > .10) * (P[:, 1] > .7), '#141d3c', .0
def feet(A, N, q, P): return smooth(.128, .100, A[:, 1]), mix(np.broadcast_to(hexc('#ff6a3c'), (len(P), 3)), hexc('#ffa070'), smooth(.0, .9, N[:, 1])), .05
K.coat('#111a36', '#1b2b58', '#2c4478', 'feather', .035, .5, tone=.08, gap=.2, marks=[white, stripe, feet])
K.pose = dict(head=[-.06, .30, .06], chest=[-.08, 0, 0], wR=[-.18, 0, .42], wL=[.10, 0, -.20]); K.extra = dict(lid='#dfe6f4')
from wonder import wonder
wonder(K, trace='frost', power='beak', reach=.40)
from solid import solid; solid(K)
from fairykit import follow; follow(K)      # feathers, fur and scales bend with the skin
K.save(res=.0060, tris=12000)
