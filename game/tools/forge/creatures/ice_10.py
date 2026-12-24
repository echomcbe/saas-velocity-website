"""ICE 10. PUFFALIER, the Knight of the Sea Cliffs.
ONE IDEA: one plump puffin knight. His great beak in bands of glowing ice is shield and lance at once; a plume of ice sweeps back from his brows.
Power: the beak bands, Banded Beak and Nested Rings.
ANIMAL: puffin. Upright stout egg, big round head, white cheeks, deep triangular beak, coral webbed feet, a cape of snow.
COLOUR: navy and snow, glacier blue and coral in the beak. DIFFERS: the small proud one of the class; no armour, no ghost."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
LOOK = os.environ.get('LOOK', 'A')
K = Frost('ice_10'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(10); K.shade = (.60, .64, .90)
tn('beak', ['#0c2f86', '#1466cc', '#36b4ee', '#eafcff', '#ff5a2c', '#f4461c', '#ff5a2c', '#eafcff', '#e8301c', '#c81c14', '#ff8a6a'], glow=(.06, .20), rough=.14); tn('lid', ['#10182e', '#c9d4ea', '#eef2fb']); tn('coral', ['#ff6a3c', '#ff8a5c', '#ffb090'], rough=.45); tn('claw', ['#2a2350', '#141030'], rough=.4)
tn('nv', ['#0a1128', '#152450', '#2c4c8c', '#5f8fd8'], barbs=.35, under=.1); tn('wh', ['#c9d8f4', '#ffffff', '#ffffff'], barbs=.25, under=.1); tn('plume', ['#2f86d8', '#6fd4f4', '#d8faff', '#ffffff'], glow=(.14, .34), rough=.16); tn('quill', ['#152450', '#2c4c8c', '#6fc3ea', '#e4f8ff'], barbs=.3, glow=(0, .2))
H = {'A': .94, 'B': .90, 'C': 1.12}[LOOK]; hc = V(0, .90 if LOOK != 'C' else .93, .10); K.H, K.hc, K.S, K.L = H, hc, .8, .25; h = K.h; K.nb = V(0, .66, .02); K.nk = [K.nb, hc]; K.tail = [V(0, .26, -.26), V(0, .18, -.40)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .30, -.02)); B('spine', 'hips', V(0, .42, 0)); B('chest', 'spine', V(0, .54, .02)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.12, -.03)); B('jaw', 'head', h(0, -.08, .12)); B('tail0', 'hips', V(0, .28, -.22))
b.ell('hips', V(0, .34, -.02), [.245, .235, .245], .07); b.ell('chest', V(0, .53, .065), [.245, .235, .230], .09); b.cap('neck', V(0, .62, .03), h(0, -.06, -.02), .185, .185, .08); b.slab('tail0', V(0, .30, -.20), V(0, .19, -.38), .10, .08, V(0, 1, .4), .35, .05)
K.pair('w', 'chest', V(.21, .60, .0)); b.slab('wR', V(.205, .61, -.01), V(.385, .34, -.03), .150, .075, unit(V(1, .5, .1)), .34, .06)
K.pair('ba', 'hips', V(.12, .20, 0)); b.cap('baR', V(.115, .24, 0), V(.145, .050, .03), .055, .030, .025)
toes = [V(.150 + .12 * np.sin(a), .020, .05 + .15 * np.cos(a)) for a in (-.52, .08, .68)]
for q in toes: b.cap('baR', V(.145, .034, .03), q, .026, .017, .02); b.cap('baR', q, q + unit(q - V(.145, .03, .03)) * .028 + V(0, -.008, 0), .012, .004, .006)
for i in range(2): b.slab('baR', V(.147, .022, .05), (toes[i] + toes[i + 1]) / 2 * V(1, 1, .93), .030, .052, V(0, 1, 0), .28, .012)
e, cc = K._e, K._c; K.nz = .2
e('head', (0, .012, -.005), (.248, .240, .240), .05); e('head', (.095, -.055, .085), (.135, .125, .125), .08); cc('head', (.060, .118, .150), (.175, .128, .070), .036, .028, .05)
orb(K, (.128, .040, .184), (.58, .02, .81), .0660 if LOOK != 'C' else .0760, ['#123a78', '#1f6fc0', '#5cc8f0', '#d8f8ff'], pupil=.54, lid='lid', tall=1.0, opn=1.08, tilt=7, lit=1.45)
# ================================================================ the beak: a deep blade of ice in bands, shield and lance in one
def beak(bone, pts, r, t0, t1, flat):
    C = line([h(*p) for p in pts], 46); q = np.linspace(0, 1, 46); rr = pch(np.linspace(0, 1, len(r)), r)(q) * H
    for at in (.20, .44, .66): rr = rr * (1 + .09 * bump(q - at, .022) - .05 * bump(q - at - .045, .015))      # the bands fit inside one another like rings
    K.rope(C, rr, 'beak', bone, seg=16, up=V(1, 0, 0), flat=flat, t=lerp(t0, t1, q))
D_, L_ = {'A': (1.28, 1.0), 'B': (.90, 1.50), 'C': (1.10, .72)}[LOOK]      # depth and length of the beak
up = [(0, -.010, .185), (0, -.012, .300), (0, -.040, .405), (0, -.095, .490), (0, -.185, .540)] if LOOK != 'B' else [(0, -.010, .185), (0, -.016, .300), (0, -.038, .400), (0, -.068, .490), (0, -.105, .560)]
beak('head', [(x, y * (D_ if y < -.05 and LOOK == 'A' else 1), .185 + (z - .185) * L_) for x, y, z in up], [.130 * D_, .122 * D_, .098 * D_, .062 * D_, .026 * D_, .002], 0, 1, .40)
beak('jaw', [(0, y - .128 * (D_ - 1), .185 + (z - .185) * L_) for x, y, z in ((0, -.128, .185), (0, -.135, .285), (0, -.145, .385), (0, -.168, .470))], [.055 * D_, .058 * D_, .044 * D_, .022 * D_, .002], .02, .94, .46)
# ================================================================ the plume: ice brows that sweep back like a helmet crest
def plume(pts, w, bone, mirror=True, flat=.35):
    pts = [(x, y, z) for x, y, z in pts]
    C = line([h(*p) for p in pts], 18); K.rope(C, np.array([w * .55, w, w * .82, w * .5, .001]) * H, 'plume', bone, seg=8, up=V(1, .2, 0), flat=flat, mirror=mirror)
if LOOK == 'A':      # two brows of ice that flow back like a tufted knight's plume
    for k, (dx, dy, l, w) in enumerate(((0, 0, 1.0, .040), (-.035, .030, .86, .032), (.030, -.030, .80, .030), (-.065, .048, .66, .024), (.050, -.055, .56, .022))):
        plume([(.085 + dx, .150 + dy * .5, .165), (.165 + dx, .235 + dy, .055), (.265 + dx, .245 + dy, -.14 * l), (.330 + dx, .150 + dy, -.32 * l), (.370 + dx, .070 + dy, -.48 * l)], w, 'head', flat=.55)
elif LOOK == 'B':      # one helmet crest of three long blades
    for k, (y, l, lift, w) in enumerate(((.205, 1.0, .20, .075), (.215, .80, .05, .058), (.190, .58, -.06, .045))):
        plume([(0, y + .02 - .02 * k, .15 - .07 * k), (0, y + .12 + lift * .6, .02 - .08 * k), (0, y + .13 + lift, -.20 * l - .08), (0, y + .05 + lift * 1.2, -.44 * l - .10), (0, y + .08 + lift * 1.3, -.62 * l - .10)], w, 'head', mirror=False, flat=.25)
else:      # a short wild tuft
    for k, (x, l, z) in enumerate(((0, 1.0, .10), (.055, .80, .07), (.105, .60, .03), (.030, .70, -.02))):
        plume([(x, .200, z), (x * 1.6, .300 * l + .02, z - .03), (x * 2.2, .350 * l + .03, z - .13), (x * 2.6, .320 * l + .04, z - .23)], .036, 'head', mirror=x > 0, flat=.5)
# ================================================================ wings, coat of feathers, cape of snow
for i in range(15):
    u = i / 14.; p = lerp(V(.25, .55, -.09), V(.385, .34, -.07), u); K.quill(p, unit(V(.30, -1., -.30) + V(.25, .1, 0) * u), V(1, .4, .1), lerp(.13, .24, u), .046, 'quill', 'wR', 'shard', bend=.06, camber=.3, m=6, nx=3)
def b_keep(P, N): q = (P - hc) / H; return (P[:, 1] > .13) & (np.linalg.norm((q - V(.128, .040, .184)) / V(.095, .095, .12), axis=1) > 1) & ~((q[:, 2] > .12) & (np.abs(q[:, 0]) < .085) & (q[:, 1] > -.20) & (q[:, 1] < .15)) 
def b_white(P): q = (P - hc) / H; f = np.linalg.norm((q - V(.13, -.02, .15)) / V(.165, .175, .22), axis=1) < 1.; return f | ((P[:, 2] - .03 - .30 * P[:, 0] > 0) & (P[:, 1] < .65) & (P[:, 0] < .21))
face = lambda P: P[:, 1] > .72
pelt(K, (0, .1, -.5), (.5, 1.25, .6), b_keep, lambda P, N: np.tile(V(0, -1, -.45), (len(P), 1)) + face(P)[:, None] * V(.2, .5, -.8), lambda P, N: np.where(face(P), .034, .062), lambda P, N: np.where(face(P), .0135, .025), lambda P, N: np.select([P[:, 1] > .70, (P[:, 0] > .25) & (P[:, 1] > .28), P[:, 1] > .42], ['head', 'wR', 'chest'], 'hips'), lambda P, N: np.where(b_white(P), 'wh', 'nv'), lift=.06, width=.24, sag=.03, m=3)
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
K.pose = dict(head=[-.06, .14, .05], chest=[-.08, 0, 0], wR=[-.20, 0, .70], wL=[.05, 0, -.35]); K.extra = dict(lid='#dfe6f4')
from wonder import wonder
wonder(K, trace='frost', power='beak', reach=.40)
from solid import solid; solid(K)
from fairykit import follow; follow(K)      # feathers, fur and scales bend with the skin
K.save(res=.0060, tris=12000)
