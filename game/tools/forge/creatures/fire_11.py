"""FIRE 11. BOMBASTION, the Walking Cannon.
ONE IDEA: a beetle so full of fire that its shell has burst; it is very sorry about it.
Impossible body: where the belly should be a small roaring sun hangs in the air; the six smooth plates of the shell hang open on their hinge at the back and would like to close again.
Animal family: bombardier beetle: round and low, six short legs, elbowed feelers, two barrels.
FACE: a true beetle: broad horn plate, strong jaws, great compound eyes with the furnace light at their foot; it holds its head low and shy.
HIS RING: the muzzle ring of the great barrels. MOTIF: the burst sphere. Big: shell pieces round the sun. Medium: barrels. Small: domed knees and feeler tips.
COLOUR: aubergine, coral, amber, white-hot core.
DIFFERS from the class: smallest, six legs, dark and smooth, plates open like a hand; the sun is a ball inside a broken shell, not a disc.
Power: the furnace sun that feeds both barrels, Open Furnace / Third Warning."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
import fire_a_kit as FK
import inspect, textwrap
PI = np.pi; GLOW = '#ff9a3c'
K = Beast('fire_11'); b = K.b; B = b.bone; K.alive = .09; K.shade = (.48, .42, .66)
H = K.H = .66; K.S, K.L = .3, .3; HC = K.hc = V(0, .355, .300); h = K.h; e, c = K._e, K._c
B('root', None, [0, 0, 0]); B('chest', 'root', [0, .285, .02]); B('neck', 'chest', [0, .30, .13]); B('head', 'neck', HC + V(0, -.04, -.10)); B('jaw', 'head', HC + V(0, -.07, .02))
b.ell('chest', [0, .290, .030], [.180, .135, .165], .05); b.ell('chest', [0, .275, -.13], [.120, .085, .110], .06); b.cap('neck', [0, .30, .08], [0, .33, .22], .12, .11, .05)
KNEE = [(.305, .318, .192), (.330, .375, .005), (.330, .318, -.165)]
LEG = []
for i, (hip, kn, an, toe) in enumerate((((.110, .258, .110), KNEE[0], (.335, .095, .265), (.350, .020, .335)), ((.130, .255, .000), KNEE[1], (.415, .110, .010), (.470, .020, .030)), ((.130, .262, -.106), KNEE[2], (.355, .105, -.290), (.385, .020, -.365)))):      # insect legs: inside only a thin core, the armour follows below
    K.limb(f'l{i}', 'chest', [hip, kn, an, toe], [.011, .008, .006, .0045], None, bulge=(0, 0, 0), k=.012); LEG.append([V(*q) for q in (hip, kn, an, toe)])
    q, w = V(*an), V(*toe)
    for sg in (-1, 1): d = unit(unit((w - q) * V(1, 0, 1)) + np.cross(V(0, 1, 0), unit(w - q)) * sg * .5); K.claws.append((f'l{i}cR', w + d * .004, d + V(0, -.2, 0), .55))
# the neck shield behind the head
b.ell('chest', [0, .360, .080], [.176, .112, .105], .10, rot(14)); b.ell('chest', [.070, .320, .060], [.120, .110, .130], .09)      # one smooth shield, clear of the head
# the two nozzles: the abdomen itself draws out into two soft trunks that curl forward and end in a rolled lip
NZ = catmull([V(.075, .292, -.165), V(.175, .335, -.245), V(.262, .395, -.215), V(.292, .428, -.120)], 15); NR = np.interp(np.linspace(0, 1, 15), [0, .3, .65, .88, 1], [.082, .060, .046, .044, .056])
for i in range(14): b.cap('chest', NZ[i], NZ[i + 1], NR[i], NR[i + 1], .022)
NT, NA = NZ[-1], unit(NZ[-1] - NZ[-3]); b.cut('chest', NT + NA * .038, [.052, .030, .042], .012); b.cut('chest', NT + NA * .004, [.040, .022, .030], .010)
# ================= head: a beetle's own: low, broad, a plate of horn over strong jaws, great eyes of many cells at the sides
K.nz = .30; e('head', (0, .0, .0), (.225, .170, .200), .07); b.slab('head', h(0, .060, .110), h(0, -.105, .200), .088 * H, .060 * H, V(0, .45, 1), .40, .025 * H); b.cut('head', h(0, -.020, .232), V(.090, .0050, .030) * H, .004 * H, rot(18)); e('head', (0, -.135, .195), (.046, .022, .030), .010); e('head', (.206, .044, .095), (.132, .152, .140), .010); e('jaw', (0, -.120, .100), (.110, .050, .100), .04);
K.my = lambda P: HC[1] - .60 * H + 0 * P[:, 0]; K.mz = (.06, .36); K.nos = []
EYES['cells'] = [(np.cos(a) * 1., np.sin(a) * .98) for a in np.radians(np.arange(180, -180, -36))]
EL = unit(V(.72, .10, .68)); K.look('cells', at=V(.206, .044, .095) + EL * .121, look=EL, size=.112, top='#4a1410', low='#ffb43c', pupil='#14060c', lash='#1c1026', tilt=-6, lid=0, iris=(.0, .0, 1.02))
def cells(x, y, s):      # honeycomb, after creatures/fairy_03.py
    r3 = 3 ** .5; X, Y = x / s, y / s; a = np.stack([X % 1 - .5, Y % r3 - r3 / 2]); b_ = np.stack([(X - .5) % 1 - .5, (Y - r3 / 2) % r3 - r3 / 2]); z = (a ** 2).sum(0) < (b_ ** 2).sum(0); g = np.where(z[None], a, b_); q = np.abs(g); f = np.modf(np.abs(np.sin(np.round((X - g[0]) * 2) * 12.9898 + np.round((Y - g[1]) * 2 / r3) * 78.233) * 43758.5453))[0]; return 1 - 2 * np.maximum(q[0] * .5 + q[1] * r3 / 2, q[0]), f
def coal_eye(x, y, shape, **k):      # dark as plum, the furnace light gathered at its foot
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); r = np.hypot(x / .9, y / .9); cw, cf = cells(x * (1 + .10 * r * r), y * (1 + .10 * r * r), .130); low = np.clip(.50 - .62 * y + .10 * x, 0, 1); c = ramp(['#1a0a1c', '#34122a', '#7a2420', '#d8601c', '#ffb43c', '#ffe89a'], low.ravel()).reshape(*n, 3); c = c * (.72 + .55 * cf)[..., None]; c = c * (1 - .58 * smooth(.17, .03, cw))[..., None]
    e_ = c * (.08 + .42 * low ** 2)[..., None]; p_ = smooth(1.25, .70, np.hypot(x / .34, (y - .02) / .44)); c = mix(c, hexc('#12060e'), .86 * p_); e_ = e_ * (1 - .9 * p_)[..., None]; inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#1c1026'), c.shape), c, inn); e_ = e_ * inn[..., None]; c, e_ = alive(c, e_, x, y, iris=(.0, .0, .98), pupil=(.34, .44), calm=1, edge=.05, glint=.6); return np.dstack([c, smooth(.012, -.012, d - .035)]), e_
hero_.eye_paint = coal_eye; K.freeze(); F = FireA(K)
src_ = textwrap.dedent(inspect.getsource(hero_.Hero._eyes)); assert 'nx, ny = 49, 37' in src_; ns_ = {}; exec(src_.replace('nx, ny = 49, 37', 'nx, ny = 27, 21'), vars(hero_), ns_); K._eyes = ns_['_eyes'].__get__(K)      # the drawn eyes on a lighter grid
# ================= chitin: smooth and calm; colour changes only where one part ends and the next begins
def chit(p, t, x, P, N): n = noise3(P, 14., 3) - .5; c = ramp(['#3a2654', '#5a3f7e', '#6e5096'], np.clip(.50 + .42 * N[:, 1] + .5 * n, 0, 1)); en = np.maximum(smooth(.10, .03, t), smooth(.90, .97, t)); c = mix(c, X_('#d8704a'), en * .9); return c, 0 * t, np.full(len(t), .56), c * .03
F.fn('chit', chit); F.fn('joint', lambda p, t, x, P, N: (lambda c: (c, 0 * t, np.full(len(t), .62), c * .10))(ramp(['#8a3a34', '#e07a4a', '#ffb070'], np.clip(.45 + .45 * N[:, 1] + .4 * (noise3(P, 30., 2) - .5), 0, 1))))
# ================= feelers and jaws
def horn(p, t, x, P, N): rg = .5 + .5 * np.cos(t * 44); c = ramp(['#3d2448', '#8a4048', '#d8743c', '#ffc060'], t); return c * (1 - .16 * rg)[:, None], -.0008 * rg, np.full(len(t), .7), c * (smooth(.75, 1., t) * .6)[:, None]
F.fn('horn', horn); F.fn('horn2', lambda p, t, x, P, N: horn(p, .25 + .5 * t, x, P, N)); K.pair('fe', 'head', h(.09, .20, .12)); FC = catmull([h(.085, .16, .11), h(.13, .33, .16), h(.24, .47, .22), h(.40, .52, .32), h(.55, .46, .43)], 12)      # eleven links, each a little thinner
K.hard2(FC, np.array([.024, .0185, .0165, .0140, .0115, .0085, .0040]) * H, 'horn', 'feR', True, n=34, seg=6, ridge=.20, rn=11)
CF = catmull(FC, 60)
for j in range(9):
    k = 31 + j * 3; q = CF[min(k, 59)]; T_ = unit(CF[min(k + 1, 59)] - CF[k - 2]); sd = unit(np.cross(T_, V(0, .25, 1))); L_ = .058 - .0035 * j
    for sg in (1, -1): d = unit(sd * sg + T_ * .85); K.hard2([q, q + d * L_ * .5, q + d * L_ * .8 + T_ * L_ * .35], np.array([.0042, .0030, .0003]), 'horn', 'feR', True, n=4, seg=3)
K.hard2([h(.085, -.115, .19), h(.150, -.150, .29), h(.120, -.165, .385), h(.030, -.160, .415)], np.array([.042, .038, .024, .003]) * H, 'horn', 'jaw', True, n=16, seg=9)
K.hard2([h(.070, -.150, .17), h(.090, -.215, .23), h(.075, -.240, .30), h(.085, -.265, .33)], np.array([.016, .012, .012, .007]) * H, 'horn', 'jaw', True, n=12, seg=7)
F.fn('hair', strand(['#481030', '#842414', '#d0641e'], hot='#f69438', lines=1))
def lean(n0):      # the blades of pelt() with 5 triangles instead of 8
    for i in range(n0, len(K.parts)):
        (v, f, sl), mat, bone, mir = K.parts[i]; k = len(v) // 9; use = [0, 2, 3, 4, 5, 7]; nv = v.reshape(k, 9, 3)[:, use].reshape(-1, 3); ns = sl.reshape(k, 9, 2)[:, use].reshape(-1, 2)
        F_ = np.array([[0, 3, 2], [0, 1, 3], [1, 4, 3], [2, 3, 5], [3, 4, 5]]); F_ = F_ if list(f[0]) == [0, 1, 3] else F_[:, ::-1]; K.parts[i] = ((nv, (F_[None] + np.arange(k)[:, None, None] * 6).reshape(-1, 3), ns), mat, bone, mir)
        old = FK._soft.pop(id(v), None); old and FK._soft.__setitem__(id(nv), (K, nv, np.arange(len(nv)) // 6 * 6, bone))
CE = h(.198, .040, .085); n9 = len(K.parts)
def fuzz(P, N): return (np.linalg.norm((P - CE) / (V(.180, .185, .180) * H), axis=1) > 1) & ~((K.hp(P)[:, 0] < .12) & (K.hp(P)[:, 2] > .08) & (K.hp(P)[:, 1] > -.17)) & (((N[:, 1] < -.12) & (P[:, 2] > .04)) | ((np.abs(P[:, 2] - .175 - .2 * (P[:, 1] - .3)) < .042) & (N[:, 1] < .40)))
pelt(K, (0, .12, -.02), (.24, .46, .52), fuzz, lambda P, N: N * .12 + V(0, -.62, -.72), lambda P, N: .082 + .028 * smooth(.30, .20, P[:, 1]), .0100, lambda P, N: np.where(P[:, 2] > .20, 'head', 'chest'), lambda P, N: np.full(len(P), 'hair'), lift=-.03, width=.092, sag=.30, m=3, sway=.16, n0=160000, name='hair')
for i in range(n9, len(K.parts)):      # a hair needs 3 triangles
    (v, f, sl), mat, bone, mir = K.parts[i]; k = len(v) // 9; use = [0, 2, 4, 7]; nv = v.reshape(k, 9, 3)[:, use].reshape(-1, 3); ns = sl.reshape(k, 9, 2)[:, use].reshape(-1, 2)
    F_ = np.array([[0, 1, 2], [0, 2, 3], [1, 3, 2]]); F_ = F_ if list(f[0]) == [0, 1, 3] else F_[:, ::-1]; K.parts[i] = ((nv, (F_[None] + np.arange(k)[:, None, None] * 4).reshape(-1, 3), ns), mat, bone, mir)
    old = FK._soft.pop(id(v), None); old and FK._soft.__setitem__(id(nv), (K, nv, np.arange(len(nv)) // 4 * 4, bone))
K.pal('claw', ['#2a1020', '#ff9a4a'], rough=.6); K.claw(1.)
# ================= the furnace: a ball of boiling light
SC = V(0, .705, -.150); SR = .150; B('orbsun', 'chest', SC)
def sun(p, t, x, P, N): _, i, ed = cracks(P, .050, 4, .5, .04); n = noise3(P, 12., 3) - .5; f = smooth(.0, .30, ed); c = ramp(['#e8420c', '#ff8a1c', '#ffd050', '#fff4c8'], np.clip(.25 + .60 * f + .9 * n, 0, 1)); return c, .003 * f, np.full(len(t), .7), c * (.55 + .4 * f)[:, None]
F.fn('sun', sun); K.ball(SC, SR, 'sun', 'orbsun', False)
for k, (a, z) in enumerate(((0, .0), (58, .05), (-58, .05), (122, -.05), (-122, -.05))): a = np.radians(a); d = V(np.sin(a), np.cos(a), z * 4); F.lick(SC + d * SR * .80, d + V(0, .4, 0), .30 if k == 0 else .21, .052 if k == 0 else .040, 'orbsun', .08, .7, phase=k * 2.)
F.lick(V(0, .36, -.13), V(0, 1, 0), .20, .045, 'chest', .06, .5, more=2)
# ================= six pieces of the shell
def shell(p, t, x, P, N):
    o = P - SC; r = np.linalg.norm(o, axis=1); out = smooth(-.2, .3, (o / r[:, None] * N).sum(1)); n = noise3(P, 9., 3) - .5
    xs = x + .03 * n; g = .5 + .5 * np.cos(xs * 34.); gr = smooth(.62, 1., g) * smooth(.04, .16, x) * smooth(.90, .76, x) * smooth(.04, .18, t) * smooth(.96, .80, t)      # fine grooves from hinge to tip
    pit = smooth(.72, .80, noise3(P, 90., 2)) * gr; ember = gr * smooth(.52, .75, noise3(P * V(1, .5, 1), 26., 2)) * smooth(.85, .25, t)
    c = ramp(['#26143e', '#4a2a6e', '#74428e', '#96568e'], np.clip(.42 + .45 * N[:, 1] + .7 * n, 0, 1)); c = mix(c, X_('#2a5a86'), smooth(.55, .72, noise3(P + 3, 7., 2)) * .55); c = c * (1 - .42 * gr - .3 * pit)[:, None]
    ed = np.maximum(smooth(.84, .95, x), np.maximum(smooth(.05, .02, t), smooth(.93, .97, t))); c = mix(c, X_('#ff8a4a'), ed * .95); c = mix(c, X_('#ffa030'), ember * .9)
    inn = ramp(['#ffc850', '#ff7a1c', '#c2341c', '#6a1c2c'], np.clip(x * .80 + .25 * t + .5 * n, 0, 1)); inn = inn * (1 - .38 * gr)[:, None]; inn = mix(inn, X_('#ffe088'), ember * .95)
    sp = smooth(.16, .11, np.hypot(x * .55, (t - .62) * 1.0)); inn = mix(inn, X_('#ffc860'), sp * .7); c = mix(inn, c, out)
    return c, -.0030 * gr - .002 * pit, np.full(len(t), .55), mix(inn * (.40 + .45 * ember)[:, None], X_('#ff7a2a') * (ed * .35 + ember * .75)[:, None], out)
F.fn('shell', shell); RS = .275; PD = unit(V(0, -.60, -.80)); E1 = unit(V(0, .80, -.60)); PO = SC + PD * RS
for k, (psi, th1, op) in enumerate(((27, 132, .16), (84, 122, .20), (141, 78, .10))):      # six plates, three on each side, all of them hung on the hinge at the back; they stand open like a hand round the sun
    for sg in (1, -1):
        th = np.radians(np.linspace(9, th1, 12)); xx = np.linspace(-1, 1, 9); uu = np.linspace(0, 1, 12); hw = np.radians(25.5) * np.clip(1 - uu ** 5, 0, 1) ** .6 + .015; ps = np.radians(psi) + hw[:, None] * xx[None]; R_ = RS * (1 + op * uu[:, None] ** 1.3) * (1 - .035 * xx[None] ** 2); T_ = th[:, None]
        G = SC + (np.cos(T_) * R_)[..., None] * PD + (np.sin(T_) * np.cos(ps) * R_)[..., None] * E1 + (np.sin(T_) * np.sin(ps) * R_)[..., None] * V(1, 0, 0); G = G if sg > 0 else G * V(-1, 1, 1); nm = f'hinge{k * 2 + (sg < 0)}'; B(nm, 'chest', G[0].mean(0)); F.solid(G if sg > 0 else G[:, ::-1], .024, 'shell', nm)
# the hinge: a strong stalk of horn out of the back, two knuckles, a pin for every plate
K.hard2([V(0, .300, -.130), V(0, .375, -.240), V(0, .455, -.330), PO + PD * .004], np.array([.080, .062, .046, .040]), 'chit', 'chest', False, n=14, seg=14)
K.hard2([PO + V(-.002, 0, 0), PO + V(.040, .010, -.004), PO + V(.078, .030, -.010)], np.array([.034, .030, .016]), 'joint', 'chest', True, n=7, seg=9)
for psi in (27, 84, 141): a9 = np.radians(psi); d9 = E1 * np.cos(a9) + V(np.sin(a9), 0, 0); K.hard2([PO + d9 * .030, PO + d9 * .052 + PD * .004, PO + d9 * .072 + PD * .006], np.array([.012, .022, .006]), 'joint', 'chest', True, n=6, seg=7)
# ================= legs of a living beetle: a full thigh, a thin shin with little spines, dark soft folds at the joints
def shell_of(warm):
    def f(p, t, x, P, N):
        n = noise3(P, 22., 3) - .5; c = ramp(['#221038', '#46246a', '#6c3a88', '#94507e'], np.clip(.40 + .48 * N[:, 1] + .6 * n, 0, 1)); c = mix(c, X_('#2a5684'), smooth(.55, .72, noise3(P + 3, 16., 2)) * .5)
        low = smooth(-.05, -.75, N[:, 1]); c = mix(c, X_('#d8682c'), low * warm); c = mix(c, X_('#c8502c'), smooth(.80, .97, t) * warm * .8); c = c * (1 - .35 * smooth(.18, .0, t))[:, None]; c = mix(c, X_('#160824'), smooth(.60, .85, .5 + .5 * np.cos(t * 38 + 2 * n)) * .40)
        pit = smooth(.70, .80, noise3(P, 140., 2)); c = c * (1 - .22 * pit)[:, None]; return c, -.0010 * pit, np.full(len(t), .55), X_('#ff6a20') * (low * warm * .12)[:, None]
    return f
F.fn('leg', shell_of(.75)); F.fn('shin', shell_of(.55))
def fold(p, t, x, P, N): w = .5 + .5 * np.cos(t * 25); c = mix(np.broadcast_to(X_('#1a0a1e'), P.shape), X_('#8a2e24'), smooth(.55, .1, w)); return c, .0015 * w, np.full(len(t), .8), X_('#c8461c') * (smooth(.4, .0, w) * .25)[:, None]
F.fn('fold', fold); F.fn('spine', lambda p, t, x, P, N: (lambda c: (c, 0 * t, np.full(len(t), .5), c * .1))(ramp(['#3a1430', '#c8602c', '#ffc070'], t)))
def knee(p, d, r, bone): d = unit(d); K.hard2([p - d * r * 1.25, p - d * r * .4, p + d * r * .4, p + d * r * 1.25], np.array([.72, 1.0, .96, .66]) * r, 'fold', bone, True, n=8, seg=7, ridge=.14, rn=3)
for i, (a, kn, an, toe) in enumerate(LEG):
    thick, stout = (1.55, 1.45)[0] if i == 0 else 1.28, 1.40 if i == 0 else 1.10
    A_, B_, C_ = f'l{i}aR', f'l{i}bR', f'l{i}cR'; d1, d2, d3 = unit(kn - a), unit(an - kn), unit(toe - an); inw = unit(V(-a[0], .05, 0))
    K.hard2([a + inw * .050, a + inw * .010, a + d1 * .030], np.array([.056, .046, .026]) * (1.2 if i == 0 else 1.1), 'leg', 'chest', True, n=6, seg=8)      # the hip, deep in the body
    knee(a + d1 * .030, d1, .027 * stout, A_)
    out = unit(np.cross(d1, np.cross(V(0, 1, 0), d1))); K.hard2([lerp(a, kn, .08), lerp(a, kn, .30) + out * .010, lerp(a, kn, .58) + out * .012, lerp(a, kn, .82) + out * .004, lerp(a, kn, .99)], np.array([.026, .061, .056, .033, .019]) * np.array([1.15, thick, thick, 1.2, 1.15]), 'leg', A_, True, n=12, seg=9)
    knee(kn, d1 + d2, .023 * stout, B_)
    bow = unit(np.cross(d2, V(0, 0, 1))); bow = bow if bow[0] > 0 else -bow; K.hard2([lerp(kn, an, .03), lerp(kn, an, .26) + bow * .012, lerp(kn, an, .60) + bow * .010, lerp(kn, an, .84), lerp(kn, an, .98)], np.array([.0205, .0165, .0150, .0215, .0240]) * stout, 'shin', B_, True, n=11, seg=8)
    side = unit(np.cross(d2, V(0, 0, 1))); side = side if side[0] > 0 else -side; fwd = unit(np.cross(side, d2))
    for j, q in enumerate((.22, .34, .46, .58, .70, .82, .95)):
        p = lerp(kn, an, q) + bow * .012 * np.sin(np.pi * q); o = unit(side * .9 + fwd * (.55 if j % 2 else -.55)); K.hard2([p + o * .008, p + o * .024 + d2 * .012, p + o * .040 + d2 * .036], np.array([.0072, .0040, .0004]), 'spine', B_, True, n=4, seg=5)
    knee(an, d2 + d3, .0155 * stout, C_)
    for j, (q0, q1, r) in enumerate(((.04, .38, .0180), (.34, .66, .0152), (.62, .97, .0132))): K.hard2([lerp(an, toe, q0), lerp(an, toe, lerp(q0, q1, .72)), lerp(an, toe, q1)], np.array([r * .55, r, r * .50]) * stout, 'shin', C_, True, n=5, seg=6)
# ================= paint: deep iridescent chitin, fine grooves, embers in the seams between the plates, a glowing belly
def lit(A, N, q, P): d = np.linalg.norm(P - SC, axis=1); return smooth(.50, .17, d) * smooth(-.2, .7, ((SC - P) * N).sum(1) / d) * .8, '#ff8a3c', .30
K.coat('#5a4278', '#4a3466', '#d8784a', tex='smooth', size=.10, relief=.4, gap=.2, rough=.50, bellyw=.62, tone=.30, mouthc='#4a1424', marks=[])
old_skin = K._skin
def skin(P, N):
    rgb, hm, ro, em = old_skin(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; n = len(P); q = K.hp(P); w1 = noise3(P, 9., 3) - .5; w2 = noise3(P, 30., 2) - .5
    c = ramp(['#1e0c34', '#40205e', '#62347e', '#8a529c'], np.clip(.44 + .42 * N[:, 1] + .8 * w1 + .25 * w2, 0, 1))
    c = mix(c, X_('#24507e'), smooth(.54, .72, noise3(P + 3, 6., 3)) * .65); c = mix(c, X_('#8a2462'), smooth(.56, .74, noise3(P + 11, 7., 3)) * .60)      # the sheen of a beetle: blue and wine drifting in the violet
    e_ = np.zeros((n, 3)); body = smooth(.215, .185, P[:, 2] - .2 * (P[:, 1] - .3))
    # fine grooves along the plates
    ang = np.arctan2(A[:, 0], P[:, 1] - .27); g = .5 + .5 * np.cos((ang + .10 * w1) * 27.); gr = smooth(.66, 1., g) * body * smooth(-.15, .35, N[:, 1]) * smooth(.02, .06, A[:, 0])
    pit = smooth(.70, .80, noise3(P, 120., 2)); c = c * (1 - .40 * gr - .20 * pit)[:, None]; hm = hm - .0035 * gr - .0012 * pit; c = mix(c, X_('#b07ac0'), smooth(.20, .0, g) * body * smooth(.1, .7, N[:, 1]) * .30)
    # the face plate: fine furrows from the crown to the jaws
    hf = (1 - body) * smooth(.55, 1., .5 + .5 * np.cos(q[:, 0] * 120. + 3 * q[:, 1])) * smooth(.02, .10, q[:, 1]) * smooth(.16, .10, np.abs(q[:, 0])); c = c * (1 - .42 * hf)[:, None]; hm = hm - .0028 * hf
    face = (1 - body) * smooth(.02, .09, q[:, 2]); dim_ = noise3(P, 62., 2); po = smooth(.64, .76, dim_) * face; c = c * (1 - .42 * po)[:, None]; hm = hm - .0022 * po; c = mix(c, X_('#c48ac8'), smooth(.40, .28, dim_) * face * smooth(.0, .8, N[:, 1]) * .28)
    c = mix(c, X_('#160a2a'), smooth(.11, .20, q[:, 1]) * face * .55 * smooth(.20, .03, np.abs(q[:, 0]))); c = mix(c, X_('#5a1c3a'), smooth(-.02, -.10, q[:, 1]) * face * smooth(.13, .03, np.abs(q[:, 0])) * .65)      # dark crown, warm lip plate
    # seams: a dark overlapping lip, embers deep between
    belly = smooth(.15, -.55, N[:, 1])
    seams = [(np.abs(P[:, 2] - (.183 + .2 * (P[:, 1] - .3))), 1.0, np.ones(n)), (np.abs(P[:, 2] - (-.010 + .28 * (P[:, 1] - .3) - .8 * A[:, 0] ** 2)), 1.0, np.ones(n)), (np.abs(P[:, 2] + .085 + .7 * A[:, 0] ** 2 - .12 * (P[:, 1] - .3)), .9, smooth(.30, .22, P[:, 1]) + smooth(-.07, -.09, P[:, 2])), (np.abs(P[:, 2] + .150 + .7 * A[:, 0] ** 2 - .12 * (P[:, 1] - .3)), .8, np.ones(n)), (A[:, 0] + 9 * ((P[:, 2] > .165) | (P[:, 2] < .0) | (N[:, 1] < .2)), .7, np.ones(n))]
    for d, k, m_ in seams:
        d = d + .006 * w2; m_ = np.clip(m_, 0, 1); lip = smooth(.022, .008, d) * m_; core = smooth(.0085, .0025, d) * m_ * (.45 + .55 * smooth(-.25, .2, noise3(P, 18., 2) - .5))
        c = mix(c, X_('#160824'), lip * .85); c = mix(c, ramp(['#c8300c', '#ff7a14', '#ffc850'], core), core * k); hm = hm - .006 * lip + .001 * core; e_ = mix(e_, ramp(['#c8300c', '#ff7a14', '#ffd060'], core) * .9, core * k)
    def path(pts, w): C_ = catmull([K.hit(h(0, p[1] * .4, 0), h(*p) - h(0, p[1] * .4, 0), .5)[0] for p in pts], 90); d = cKDTree(C_).query(np.c_[A[:, 0], P[:, 1:]])[0]; return smooth(w * 2.6, w, d), smooth(w, w * .3, d)
    for pts, w, k in (([(.0, .235, .045), (.0, .220, -.035), (.0, .190, -.110)], .0052, .8), ([(.100, -.075, .195), (.150, -.105, .120), (.190, -.100, .030), (.205, -.055, -.050)], .0068, 1.0)):      # sutures on the crown and the cheeks only: none across the face, it would read as a mouth
        lip, core = path(pts, w); front = q[:, 2] > 0; lip, core = lip * front, core * front; c = mix(c, X_('#160824'), lip * .75); c = mix(c, ramp(['#c8300c', '#ff7a14', '#ffc850'], core), core * k); e_ = mix(e_, X_('#ff8a1a') * np.ones((n, 3)), core * k * .8); hm = hm - .005 * lip
    fm = (1 - body) * smooth(-.05, .03, q[:, 2]) * smooth(-.050, -.005, q[:, 1]) * smooth(.23, .15, np.abs(q[:, 0]) - .15 * np.clip(q[:, 1], 0, .2))
    c = mix(c, mix(np.broadcast_to(X_('#1e0410'), P.shape), X_('#4a0a1e'), smooth(-.3, .4, w1)), fm * .95); e_ = e_ * (1 - fm)[:, None]
    wid = .025 + .13 * np.clip(q[:, 1] - .01, 0, .2); ph = (q[:, 0] + .006 * np.sin(q[:, 1] * 55.) + .006 * w2) / wid; dl = np.abs(ph - np.round(ph)) * wid; reach = smooth(2.5, 2.1, np.abs(ph)) * smooth(-.02, .03, q[:, 1])
    groove = smooth(.011, .004, dl) * reach * fm; deep = smooth(.0040, .0008, dl) * reach * fm * np.where(np.abs(ph) < .5, 1., smooth(.20, .12, q[:, 1])) * (.20 + .80 * smooth(-.12, .22, noise3(P, 34., 2) - .5))
    c = mix(c, X_('#10020a'), groove * .8); c = mix(c, ramp(['#4a0808', '#b02c08', '#fa8416'], deep), deep); e_ = mix(e_, ramp(['#5a0a04', '#cc3c06', '#ff9420'], deep) * .80, deep); hm = hm - .006 * groove
    # the belly glows through, in soft bands
    band_ = .55 + .45 * np.cos((P[:, 2] + .5 * A[:, 0] ** 2) * 95.); bl = belly * smooth(.33, .24, P[:, 1]) * body; bc_ = ramp(['#7a1c24', '#d8501c', '#ffa030', '#ffd870'], np.clip(.2 + .75 * band_ * smooth(.16, .0, A[:, 0]) + .4 * w1, 0, 1)); c = mix(c, bc_, bl * .95); e_ = mix(e_, bc_ * (.25 + .40 * band_)[:, None], bl)
    # the nozzles: soft folds towards the mouth, a rim warmed from inside
    s_ = (A - NT) @ NA; rd = np.linalg.norm(A - NT - NA[None] * s_[:, None], axis=1); near = (np.linalg.norm(A - NT, axis=1) < .085); folds = near * smooth(.55, 1., .5 + .5 * np.cos(s_ * 290.)) * smooth(-.008, -.020, s_) * smooth(-.085, -.06, s_)
    c = c * (1 - .42 * folds)[:, None]; hm = hm - .003 * folds; lipn = near * smooth(-.006, .014, s_) * smooth(.030, .046, rd); c = mix(c, X_('#6a2040'), lipn * .85); ov = np.hypot((A[:, 0] - NT[0]) / 1.55, P[:, 1] - NT[1]); hole = near * smooth(.030, .021, ov) * smooth(-.048, -.022, s_); hc_ = ramp(['#e8701c', '#8a2416', '#24081a'], np.clip(ov / .024, 0, 1)); c = mix(c, hc_, hole); e_ = mix(e_, hc_ * .42, hole); e_ = e_ + X_('#ff7a20') * (lipn * .08)[:, None]
    # light of the furnace on the back, and the dark of the mouth
    a_, _, _ = lit(A, N, q, P); c = mix(c, X_('#ff8a3c'), a_ * .55); e_ = e_ + X_('#ff6a20') * (a_ * .18)[:, None]
    mouth = smooth(.02, .0, np.abs(P[:, 1] - (HC[1] - .050 * H - .0))) * (q[:, 2] > .17) * (np.abs(q[:, 0]) < .11) * (N[:, 2] > 0); c = mix(c, X_('#2a0c20'), mouth * .8)
    return c, hm, np.where(e_.max(1) > .1, .6, .48), e_
K._skin = skin
K.pose = dict(root=[0, 0, 0], chest=[-.05, .06, 0], neck=[0, .08, 0], head=[.05, .10, .10], l0aR=[0, -.10, 0], l1aR=[0, .15, 0], feL=[0, .1, -.25])
from wonder import wonder
wonder(K, flow=[('fire', .3)], shed=[('fire', .85)], into='sparks', trace='embers', power=tuple(SC), reach=.22)
from solid import solid; solid(K)
inv = {int(v): k for k, v in K.pi.items()}; cnt = {}
for (v, f, sl), mat, bone, mir in K.parts: s9 = np.asarray(sl); s9 = s9[:, 0] if s9.ndim > 1 else s9; k = inv.get(int(s9.max() / 2), str(mat)) if mat == 8 else 'mat%d' % mat; cnt[k] = cnt.get(k, 0) + len(f) * (2 if mir else 1)
print('parts', sum(cnt.values()), cnt)
F.save(tris=10500)
