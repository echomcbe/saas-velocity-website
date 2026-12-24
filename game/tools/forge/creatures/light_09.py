"""LIGHT 9. QUOKKASOL, the Keeper of the Good Day.  Size 0.8 m
ONE IDEA: a sunflower that sat down beside you: the face is its seed disc, and in the pouch it keeps the last hour of one long afternoon, whose light climbs through its veins into every petal.
Power: the low afternoon sun in the pouch; its light rises in the veins of the coat, fills the collar and lets the outermost petals go as light; Pouch Lamp, then The Best Day So Far.
STORY: it meets every boat and sits down by whoever looks saddest. The face has a secret: a little sun far too old for its smile.
IMPOSSIBLE: seeds that wander out over the face, a coat of leaves on feet of root, petals that end as light.
MOTIF: the seed spiral (face, eye, collar). COLOUR: umber and ember face, gold into butter petals, leaf green back, coral roots."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from lightkit2 import *
import hero as hero_
from eyes import alive
K = Lit('light_09'); G = Glow(K); b = K.b; B = b.bone; h = K.h; c_, e_ = K._c, K._e; rg = np.random.default_rng(9)
# ================================================================ the body: a heavy pear that has sat down, with folds where he sits
H = K.H = 1.10; K.S, K.L = .60, .24; K.alive = .05; K.shade = (.90, .82, .70); HC = K.hc = V(0, .822, .150); K.nk = [V(0, .625, .045), V(0, .700, .080)]; K.nb = K.nk[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .215, -.05]); B('spine', 'hips', [0, .36, -.05]); B('chest', 'spine', [0, .50, .00]); B('neck', 'chest', K.nk[0]); B('head', 'neck', h(0, -.13, -.09)); B('jaw', 'head', h(0, -.10, .03))
b.ell('hips', [0, .240, -.060], [.292, .232, .262], .10); b.ell('spine', [0, .400, -.050], [.238, .245, .220], .12); b.ell('chest', [0, .560, .020], [.196, .150, .182], .11); b.cap('neck', [0, .58, .02], h(0, -.05, -.07), .178, .182, .11); b.ell('hips', [0, .105, -.040], [.245, .100, .235], .06)
b.ell('spine', [0, .418, .052], [.214, .118, .192], .040); b.ell('hips', [0, .205, .070], [.254, .190, .228], .034)      # the soft belly lies in two rolls
BK = [V(.165, .235, -.060), V(.262, .215, .140), V(.232, .062, -.060), V(.268, .040, .300)]; FR = [V(.146, .575, .095), V(.246, .452, .180), V(.170, .392, .306), V(.112, .346, .336)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
al = lambda a, c: align(c - a)
b.ell('baR', [.232, .205, .030], [.106, .160, .188], .045, rot(-16, 6, -8)); b.cap('bbR', [.262, .150, .110], BK[2], .066, .050, .05); b.cap('bcR', BK[2], BK[3] + V(0, .006, -.06), .058, .050, .03)
for i, (dx, dz, r) in enumerate(((-.040, .034, .028), (-.002, .066, .034), (.039, .030, .027))): b.cap('bcR', BK[3] + V(dx * .6, .008, -.06), BK[3] + V(dx, -.010, dz), r * 1.2, r, .012)      # long flat foot, the middle toe strongest
b.cap('faR', FR[0], FR[1], .064, .050, .028); b.cap('fbR', FR[1], FR[2], .047, .034, .009); b.ell('fcR', lerp(FR[2], FR[3], .4), [.037, .046, .030], .009, al(FR[2], FR[3]))
for i in range(4): a = (i - 1.5) / 1.5; q = lerp(FR[2], FR[3], .66) + V(a * .012, a * .024, 0); b.cap('fcR', q, q + V(-.034, -.016 + a * .008, .004 - .008 * abs(a)), .0138, .0112, .004)
K.claws = []; K.nos = []
TP = [V(0, .150, -.255), V(0, .092, -.370), V(0, .058, -.490), V(0, .046, -.600), V(0, .046, -.690)]; TL = catmull(TP, 49); K.tail = TP; p_ = 'hips'      # a short thick tail to lean on
for i in range(4): p_ = B(f'tail{i}', p_, TL[i * 12])
for i in range(0, 48, 3): b.cap(f'tail{i // 12}', TL[i], TL[i + 3], *(np.interp([i / 48., (i + 3) / 48.], [0, .25, .7, 1], [.112, .080, .050, .026])), .04)
# ---------------------------------------------------------------- the pouch: a deep bowl with a soft lip
PC = V(0, .285, .245); SUN = V(0, .334, .262)
if True:
    b.ell('hips', [0, .345, .300], [.112, .068, .125], .012, rot(10), -1); LIP = catmull([V(-.136, .372, .212), V(-.110, .300, .274), V(0, .262, .300), V(.110, .300, .274), V(.136, .372, .212)], 25)
    for i in range(24): b.cap('hips', LIP[i], LIP[i + 1], .027, .027, .010)
# ================================================================ the head: round brow, broad cheeks, a short blunt muzzle
K.nz = .28; e_('head', (0, .020, -.035), (.200, .186, .192), .06); e_('head', (0, .070, .055), (.128, .098, .098), .08); e_('head', (.112, -.066, .040), (.120, .104, .122), .07); c_('head', (0, -.034, .100), (0, -.056, .200), .112, .076, .07); e_('head', (.036, -.082, .212), (.046, .038, .046), .022); e_('head', (0, -.032, .268), (.045, .031, .023), .010); e_('jaw', (0, -.128, .110), (.078, .040, .100), .05); e_('jaw', (0, -.130, .190), (.040, .025, .044), .03)
EA, EL = (.114, .022, .120), (.60, .05, .80); SHAPE = [(-1.00, -.12), (-.74, .38), (-.14, .62), (.46, .54), (.96, .12), (.86, -.36), (.42, -.68), (-.16, -.74), (-.74, -.54)]
ep, eu, ev, ed = K.seat_eye(EA, EL, 5, .055, SHAPE, ball=(.063, .060, .050), sink=.0535, socket=(.064, .058, .026), so=.024); K.eyelid((0, 1, 2, 3, 4), .15, .0090, .0, .010); K.eyelid((5, 6, 7, 8), -.15, .0060, .0, .010)
MO = K.drop(b.arrays(), [h(*p) for p in catmull([V(0, -.106, .24), V(.022, -.117, .23), V(.046, -.114, .22), V(.066, -.102, .20), V(.080, -.084, .18)], 14)], unit(V(.35, -.05, 1.)))
MT = cKDTree(catmull(MO, 80)); K.my = lambda P: K.hc[1] + (-.108 + .50 * np.clip(.235 - (P[:, 2] - K.hc[2]) / K.H, 0, .07)) * K.H; b.cut('head', h(.0185, -.036, .280), np.array([.0080, .0042, .009]) * H, .003 * H, rot(0, 24, -26))
K.pair('ea', 'head', h(.118, .150, -.040)); EC = h(.150, .212, -.030); ER = rot(-4, 24, -26); b.cap('eaR', h(.100, .130, -.045), h(.138, .185, -.035), .050 * H, .046 * H, .03); b.ell('eaR', EC, V(.072, .074, .027) * H, .022, ER); b.ell('eaR', EC + ER @ V(0, .006, .027), V(.052, .055, .018) * H, .010, ER, -1)
K.nline = catmull([V(0, .52, 0), *K.nk, h(0, 0, -.03)], 60); K.bline = catmull([K.nk[0], V(0, .42, -.1), V(0, .3, -.2), TP[0]], 60); K.freeze()
# ================================================================ colour: light that climbs from the pouch
def mk(pts):
    P = catmull([V(*p) for p in pts], 80)
    for _ in range(12): P = P - grads(K.base, P) * field(K.base, P)[:, None] * .8
    return P
VEIN = [mk(p) for p in (((.10, .375, .19), (.115, .50, .19), (.085, .62, .165), (.075, .74, .14)), ((.13, .35, .17), (.20, .45, .11), (.185, .60, .06), (.13, .74, .03)), ((.115, .50, .19), (.155, .56, .15), (.15, .66, .13), (.17, .70, .08)), ((.14, .33, .20), (.255, .36, .05), (.235, .48, -.08), (.15, .62, -.10)), ((.255, .36, .05), (.28, .30, -.10), (.21, .34, -.24), (.12, .48, -.24)), ((.02, .43, .21), (.03, .54, .195), (.022, .66, .165), (.02, .76, .14)))]
VT = cKDTree(np.vstack(VEIN)); VK = np.tile(np.linspace(0, 1, 80), len(VEIN))
GA = np.pi * (3 - np.sqrt(5)); SN = np.arange(1, 420); SR = .0148 * np.sqrt(SN); SEED = np.c_[SR * np.cos(SN * GA), SR * np.sin(SN * GA)]; ST = cKDTree(SEED); SC0 = V(0, -.022)
_A = b.arrays(); _m = np.isin(_A[:, 1], [b.names[q] for q in ('faR', 'fbR', 'fcR')]) & (_A[:, 21] > 0); ARMS, BODY = _A[_m], _A[~_m]
def coat(A, N, q, P):
    n = len(A); w = noise3(P, 5., 3) - .5; f1 = noise3(P * V(1, .5, 1), 22., 2) - .5
    y = A[:, 1]; bk = smooth(.12, -.12, A[:, 2] - .08 * smooth(.40, .28, y) + .22 * w); c = ramp(['#6e3628', '#a8562c', '#d07f32', '#e8a23e', '#f4bc55'], y / .60 + .25 * w); grn = ramp(['#4c5a26', '#5f7a2c', '#86a23a', '#b4bf55'], (y - .10) / .72 + .4 * w); c = mix(c, grn, bk * smooth(.07, .20, y) * .95)
    arm = smooth(.007, -.007, field(ARMS, A) - field(BODY, A)); c = mix(c, ramp(['#e0a050', '#d39148', '#c07c3a'], (y - .34) / .22 + .3 * w), arm)      # every point asks whose skin it is, so no arm colour falls on the belly
    bel = smooth(1.05, .55, np.linalg.norm((A - V(0, .24, .27)) / V(.22, .21, .16), axis=1)); c = mix(c, hexc('#ffd890'), bel * .60 * (1 - arm))
    sun = (1 - .8 * arm) * np.exp(-(np.linalg.norm((P - PC) * V(1, .82, 1), axis=1) / .215) ** 2) * smooth(-.35, .25, N[:, 2]); c = mix(c, hexc('#ffbe4a'), sun * .30); e = hexc('#ff8a22') * (.10 * sun)[:, None]
    root = smooth(.15, .045, y); st_ = noise3(P * V(7, 2.2, 1.3), 9., 3) - .5; c = mix(c, ramp(['#8a5230', '#a86c3e', '#c08850', '#d6a468'], .50 + 1.3 * st_ + .3 * N[:, 1]), root * .90)
    d, j = VT.query(A); t = VK[j]; ln = np.exp(-(d / .0048) ** 2) * (.45 + .55 * smooth(.35, .6, noise3(P, 11., 2))); ha = np.exp(-(d / .026) ** 2); c = mix(c, hexc('#ffe48a'), ln * .85); e += hexc('#ffa92e') * (.60 * ln + .08 * ha)[:, None]
    ins = smooth(1.10, .90, np.linalg.norm((P - V(0, .345, .300)) / V(.112, .068, .125), axis=1)) * (N[:, 2] > -.4) * (1 - arm); ds_ = np.linalg.norm(P - SUN, axis=1); nr_ = np.exp(-((ds_ - .046) / .030) ** 2); c = mix(c, mix(np.broadcast_to(hexc('#4a1f12'), c.shape), hexc('#c25a1c'), nr_), ins); e = mix(e, hexc('#d2560c') * (.30 * nr_)[:, None], ins)
    li = np.clip((unit3(SUN - P) * N).sum(1) + .25, 0, 1) * (1 - ins) * (.95 * np.exp(-(ds_ / .125) ** 2) + .42 * np.exp(-(ds_ / .40) ** 2) * (y > .50)); c = mix(c, hexc('#ffb050'), np.clip(li, 0, 1) * .45); e += hexc('#ff7e1c') * (.42 * li)[:, None]      # its light on paws, rim and chin
    # the face: a seed disc, ember at the rim, umber in the middle, seeds that wander outwards
    x, yy, z = q[:, 0], q[:, 1], q[:, 2]; hd = smooth(.33, .27, np.linalg.norm(q * V(1, 1, .9), axis=1)) * smooth(-.075, -.035, z) * smooth(-.24, -.17, yy); r = np.hypot(x, (yy - SC0[1]) * 1.05); fc = ramp(['#c98444', '#c07838', '#b0622c', '#a04e26', '#b85a24', '#f0902e'], r / .245 + .16 * w)
    ds, js = ST.query(np.c_[x, yy - SC0[1]]); g = smooth(.0072, .0030, ds) * smooth(.120, .185, r) * smooth(.275, .225, r); near = eyed(np.c_[np.abs(P[:, 0]), P[:, 1:]]); g = g * smooth(1.25, 1.7, near); arm = .5 + .5 * np.sin(js * TAU / 21. * 1. + 0 * r); fc = mix(fc, hexc('#ffd27a'), g * (.40 + .50 * arm)); fe = hexc('#ffa838') * (g * (.25 + .75 * arm) * .9)[:, None]
    an_ = np.arctan2(yy + .045, x); rr = np.linalg.norm(np.c_[x, yy + .045, z - .27], axis=1); sf = .6 * noise3(np.c_[np.cos(an_) * 15, np.sin(an_) * 15, rr * 13], 1., 2) + .4 * noise3(np.c_[np.cos(an_) * 34, np.sin(an_) * 34, rr * 26], 1., 2) - .5; fc = fc * (1 + 1.5 * sf)[:, None]      # fine lying hair, painted: no hard shadow strokes on brow and cheeks
    mz = smooth(.115, .060, np.hypot(x, (yy + .068) * 1.15)) * smooth(.10, .17, z); fc = mix(fc, ramp(['#d99c5a', '#f2c485', '#ffe0ae'], .5 + 1.2 * w + .3 * N[:, 1]), mz * .78); br = np.exp(-((near - 1.28) / .16) ** 2); fc = mix(fc, hexc('#f2c485'), br * .45); fe = fe * (1 - br)[:, None]
    ns = smooth(1.12, .94, np.linalg.norm((np.c_[np.abs(x), yy, z] - V(0, -.031, .272)) / V(.047, .033, .029), axis=1)); fc = mix(fc, hexc('#2c1420'), ns); fc = mix(fc, hexc('#4a2220'), np.exp(-(MT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]])[0] / .0050) ** 2) * (1 - ns) * .8); fc = mix(fc, hexc('#5a2a24'), np.exp(-(x / .0030) ** 2) * smooth(-.106, -.098, yy) * smooth(-.052, -.060, yy) * (z > .2) * .7)
    c = mix(c, fc, hd); e = mix(e, fe, hd); ear = smooth(.115, .085, np.linalg.norm(A - EC, axis=1)) * (yy > .13); c = mix(c, ramp(['#8a4a26', '#e08f3a', '#ffd070'], (yy - .15) / .15), ear); inn = ear * smooth(.062, .046, np.linalg.norm((A - EC) @ ER * V(1, .85, 0), axis=1)) * (N[:, 2] > 0); c = mix(c, hexc('#eba274'), inn * .8); e += hexc('#ff7a3a') * (.12 * inn)[:, None]; return c, e
K.coatfn = coat; EDX = K.dec[0]
def eyed(P): d = P - K.ep; return np.hypot(d @ EDX['u'], (d @ EDX['v'] + .003) * 1.20) / EDX['z'] + 9. * (np.abs(d @ K.ed) > .10 * H)
def paint(A, N, q, P): c, e = K.coatfn(A, N, q, P); return np.ones(len(A)), c, e.max(1) / np.maximum(c.max(1), .05)
K.coat('#e8a94a', '#ffd27a', '#ffe2a0', 'fur', .030, .40, tone=.05, gap=.10, rough=.92, nose=None, mouthc='#5a2a24', marks=[paint]); K.furpal('fur')
# ================================================================ the coat: short plush, and on back and flanks it grows into small soft leaves
def bone_of(P):
    A_ = b.arrays(); ids = [q[0] for q in b.bones]; best = np.full(len(P), 9.); o = np.zeros(len(P), int)
    for i in np.unique(A_[:, 1]).astype(int):
        z = A_[(A_[:, 1] == i) & (A_[:, 21] > 0)]
        if len(z): d = field(z, P); m = d < best; best[m] = d[m]; o[m] = i
    return np.array([ids[i][:-1] + 'R' if ids[i][-1] in 'LR' and ids[i][:-1] + 'R' in ids else ids[i] for i in o])
def hq(P): return (P - HC) / H
def onface(P): q = hq(P); return (np.linalg.norm(q, axis=1) < .32) & (q[:, 1] > -.20)
def pouch(P): return np.linalg.norm((P - V(0, .335, .290)) / V(.142, .104, .15), axis=1)
def keep(P, N): q = hq(P); return ((P[:, 2] > -.07) | (P[:, 1] < .13) | (q[:, 1] > .12)) & ~((np.linalg.norm(((P - EC) @ ER)[:, :2], axis=1) < .100) & (((P - EC) @ ER)[:, 2] > -.012) & (q[:, 1] > .150)) & (eyed(P) > 1.10) & (np.linalg.norm(q - V(0, -.032, .266), axis=1) > .046) & (MT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]])[0] > .010) & ~(onface(P) & (q[:, 2] > .020 + .16 * (noise3(P, 24., 2) - .5))) & (P[:, 1] > .030) & (pouch(P) > 1.) & ~((P[:, 2] > .270) & (P[:, 1] < .10)) & (np.linalg.norm(P - FR[3], axis=1) > .046) 
def flow(P, N):      # from the nose outwards over cheeks and brow; on the body down and back, parting round the belly
    f = smooth(.36, .26, np.linalg.norm(hq(P), axis=1))[:, None] * (hq(P)[:, 1:2] > -.22); o = unit3(P - h(0, -.045, .27)) + V(.05, -.10, -.30); w = noise3(P, 6., 2)[:, None] - .5; ft = ((P[:, 1] < .09) & (P[:, 2] > -.1))[:, None]; bd = V(.10, -1., -.30) + V(1.1, 0, .5) * w; bd = np.where(ft, V(0, -.15, 1.), bd); bd = np.where((P[:, 2] < -.30)[:, None], V(0, -.25, -1.), bd); return o * f + bd * (1 - f)
def flen(P, N):
    q = hq(P); dn = np.linalg.norm(P - h(0, -.034, .27), axis=1) / H; f = smooth(.36, .28, np.linalg.norm(q, axis=1)) * (q[:, 1] > -.22); fl = np.interp(dn, [.04, .12, .22, .32, .44], [.008, .015, .029, .048, .060]) * np.where((q[:, 1] > .14) & (P[:, 0] > .10), .55, 1.); bn = bone_of(P); bd = np.interp(P[:, 1], [.03, .10, .20, .45, .70], [.014, .026, .044, .058, .060]) * np.where(bn == 'fcR', .30, np.where(bn == 'fbR', .46, np.where(bn == 'bcR', .8, 1.))); return fl * f + bd * (1 - f)
K.pelt([0, .03, -.66], [.40, 1.26, .42], keep, flow, flen, lambda P, N: .0070 + .135 * flen(P, N), lambda P, N: bone_of(P), lambda P, N: np.full(len(P), 'fur'), lift=lambda P, N: np.where(onface(P), .008, .028), width=.15, sag=.05, n0=190000, m=3, sway=.24)
K.pal('leaf', ['#5b7028', '#7f9a34', '#a8b946', '#dcd06a'], glow=(.0, .10)); K.pal('leaf2', ['#46602c', '#64843a', '#8fa844', '#c8c75c'], glow=(.0, .08))
def lkeep(P, N): q = hq(P); return (P[:, 1] > .13) & (P[:, 2] < np.where(P[:, 1] > .64, -.005, .10 - .22 * smooth(.42, .15, P[:, 1]))) & ~((q[:, 1] > .10) & (q[:, 2] > -.08)) & (P[:, 2] > -.36) & ~np.isin(bone_of(P), ['faR', 'fbR', 'fcR', 'bbR', 'bcR'])
K.pelt([0, .10, -.40], [.40, 1.20, .20], lkeep, lambda P, N: np.tile(V(0, -1., -.10), (len(P), 1)) + V(.25, 0, 0), lambda P, N: np.interp(P[:, 1], [.12, .40, .75], [.080, .110, .100]), .044, lambda P, N: bone_of(P), lambda P, N: np.where(noise3(P, 9., 2) > .5, 'leaf', 'leaf2'), lift=.13, width=.24, sag=.10, n0=90000, m=5, sway=.22, seed=5, name='leaves')
K.pal('leafg', ['#a8892c', '#d8a838', '#f2c650', '#ffe694'], glow=(.0, .22))      # towards the light the leaves turn to gold and grow smaller, until they are fur again
def gkeep(P, N): z0 = .10 - .22 * smooth(.42, .15, P[:, 1]); return (P[:, 1] > .11) & (P[:, 1] < .60) & (P[:, 2] >= z0 - .09) & (P[:, 2] < z0 + .20) & (P[:, 0] > .09) & (pouch(P) > 1.5) & ~np.isin(bone_of(P), ['faR', 'fbR', 'fcR', 'bcR'])
K.pelt([0, .10, -.40], [.40, .80, .34], gkeep, lambda P, N: np.tile(V(.1, -1., -.45), (len(P), 1)), lambda P, N: .070 - .10 * np.clip(P[:, 2] - (.10 - .22 * smooth(.42, .15, P[:, 1])), 0, .35), lambda P, N: .027 + .13 * np.clip(P[:, 2] - (.10 - .22 * smooth(.42, .15, P[:, 1])), 0, .3), lambda P, N: bone_of(P), lambda P, N: np.where(noise3(P, 7., 2) + (P[:, 2] - (.05 - .22 * smooth(.42, .15, P[:, 1]))) * 2.6 > .5, 'leafg', 'leaf'), lift=.12, width=.23, sag=.10, n0=90000, m=4, sway=.3, seed=6, name='gold leaves')
# ================================================================ the collar: three rows of petals, and the last row is light
SEC = 8
for i in range(SEC): a = (i + .5) / SEC * TAU; B(f'sep{"abcdefgh"[i]}', 'head', h(.20 * np.sin(a), .02 + .20 * np.cos(a), -.05))
def vein(t, x, s): return smooth(.62, .30, np.abs(np.sin((x * (3.2 - .8 * t) + .10 * np.sin(t * 7 + s)) * np.pi))) * smooth(0, .12, t) * smooth(1., .7, t)
def petal_(cs, glow, s):
    def f(t, x): w = nz(t, x, 3, 3.5, s, 3) - .5; v = vein(t, x, s); mid = np.exp(-(x / .10) ** 2); c = ramp2(cs, t * .98 + .14 * w); c = c * (1 - .16 * v - .10 * mid)[..., None]; ed_ = smooth(.70, .98, np.abs(x)); c = mix(c, hexc('#fff3b8'), ed_ * .45 * smooth(.15, .5, t)); return c, 1. + 0 * t, ramp2(['#ff7a1e', '#ff9c22', '#ffc040', '#ffe08a'], t) * (glow * (np.exp(-(t / .34) ** 2) + .35 * v * (1 - t) + .25 * smooth(.6, 1., t)))[..., None]
    return f
def under(t, x):      # the petals above the pouch are lit by its sun
    c, a, e = petal_(['#c8401c', '#ee7a1e', '#ffb01e', '#ffcf30', '#ffe677', '#fff4c0'], .55, 5)(t, x); g = smooth(.35, 1., t); return mix(c, hexc('#ff9a34'), g * .50), a, e + hexc('#ff7a18') * (.34 * g)[..., None]
G.tex('petU', 192, 512, under, True); G.tex('petA', 192, 512, petal_(['#c8401c', '#ee7a1e', '#ffb01e', '#ffcf30', '#ffe677', '#fff4c0'], .55, 1), True); G.tex('petB', 192, 512, petal_(['#a8341c', '#dc621c', '#f7981c', '#ffbe2a', '#ffd95a', '#ffefa6'], .40, 2), True); G.tex('petC', 192, 512, petal_(['#8f2c1e', '#c8501e', '#ee861e', '#ffac2a', '#ffcc55', '#ffe89a'], .32, 3), True)
def lightpet(t, x): a = smooth(1., .10, np.abs(x)) * smooth(.12, .40, t) * smooth(1., .40, t) ** 1.2 * (.86 + .14 * np.cos(x * 9)); return ramp2(['#ffa41e', '#ffb82e', '#ffc94a', '#ffdc78'], t), a * .80, ramp2(['#ff9416', '#ffaa22', '#ffbc3a', '#ffcc58'], t) * .55
G.tex('petL', 128, 512, lightpet)
PM, PN = 13, 7; pt = np.linspace(0, 1, PM); PWID = PchipInterpolator([0, .15, .42, .68, .86, .96, 1], [.30, .58, 1., .84, .42, .13, .005])(pt)
def petal(name, a, r0, L, w, lean, curl, z0, cup=.34, tw=0., bend=0.):
    """One petal at angle a (0 = up). lean: forwards at the root; curl: how far the tip goes back."""
    o = V(np.sin(a), np.cos(a), 0); s = V(np.cos(a), -np.sin(a), 0); down = smooth(-.15, -.95, np.array([np.cos(a)]))[0]; L = L * (1 - .34 * down); lean = lean + .50 * down; z0 = z0 + .060 * down
    C = h(o[0] * r0, .015 + o[1] * r0, z0) + (o * (pt * L)[:, None] + Z_ * (L * (lean * np.sin(pt * 1.9) / 1.0 - curl * pt ** 2.4))[:, None] + s * (bend * L * pt ** 2)[:, None]) + V(0, -1, 0) * (.05 * L * pt ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); S = unit3(s + Z_ * tw - T * (T @ (s + Z_ * tw))[:, None]); N = unit3(np.cross(S, T)); N = N * np.sign(N[2, 2] + 1e-6); x = np.linspace(-1, 1, PN)
    P = C[:, None] + S[:, None] * (w * PWID[:, None] * x)[..., None] + N[:, None] * ((cup * w * PWID)[:, None] * (np.abs(x) ** 1.8)[None] - .010 * np.exp(-(x / .22) ** 2)[None] * (1 - pt)[:, None])[..., None]; k = np.tile(smooth(0, .45, pt)[:, None], (1, PN)); G.sheet(name, P, [('head', 1 - k), (f'sep{"abcdefgh"[int((a % TAU) / TAU * SEC) % SEC]}', k)], N[4])
for row, (n, r0, L, w, lean, curl, z0, nm) in enumerate(((21, .196, .250, .053, .36, .20, -.060, ('petA',)), (21, .192, .330, .060, .20, .16, -.088, ('petB', 'petA')), (18, .182, .385, .064, .04, .10, -.115, ('petC', 'petB')))):
    for i in range(n):
        a = (i + .5 * (row % 2) + rg.uniform(-.16, .16)) / n * TAU; nr = np.exp(-((abs((a + np.pi) % TAU - np.pi) - .62) / .30) ** 2) * (row < 2)      # behind the ears the petals lie back
        petal('petU' if np.cos(a) < -.55 and row < 2 else nm[i % len(nm)], a, r0, L * rg.uniform(.74, 1.16), w * rg.uniform(.82, 1.14), (lean + rg.uniform(-.07, .07)) * (1 - 1.1 * nr), curl + rg.uniform(-.10, .14), z0 - .05 * nr, tw=rg.uniform(-.30, .30), bend=rg.uniform(-.12, .12) if rg.random() > .2 else rg.choice([-.34, .34]))
for i in range(16): a = (i + .3 + rg.uniform(-.2, .2)) / 16 * TAU; petal('petL', a, .20, .60 * rg.uniform(.85, 1.15) * (1 - .35 * (np.cos(a) < -.5)), .115, .04, .22, -.125, bend=rg.uniform(-.2, .2))
def brow(C, w, name):      # one small petal has slipped and hangs over his brow
    C = catmull([h(*p) for p in C], PM); T = unit3(np.gradient(C, axis=0)); S = unit3(X_ + V(0, .22, 0) - T * (T @ (X_ + V(0, .22, 0)))[:, None]); N = np.cross(S, T); N = N * np.sign((N @ V(0, .6, .8)).sum()); x = np.linspace(-1, 1, PN); P = C[:, None] + S[:, None] * (w * PWID[:, None] * x)[..., None] - N[:, None] * ((.30 * w * PWID)[:, None] * (np.abs(x) ** 1.8)[None])[..., None]; G.sheet(name, P, 'head', N[4])
brow([(-.004, .190, -.040), (-.010, .240, .030), (-.022, .224, .116), (-.036, .150, .172)], .040, 'petA')
K.pal('sepal', ['#4a6428', '#6f8c34', '#9db244', '#d6cf6c'], rib='#d6cf6c', glow=(.02, .10))
for row, (n, r0, L, w, z0) in enumerate(((13, .172, .215, .044, -.140), (11, .118, .190, .048, -.196))):      # green sepals close the flower from behind
    for i in range(n):
        a = (i + .5 * row + rg.uniform(-.12, .12)) / n * TAU; o = V(np.sin(a), np.cos(a), 0)
        if o[1] < -.45: continue
        p = h(o[0] * r0, .02 + o[1] * r0, z0); l = L * rg.uniform(.85, 1.15); G.petal([p - o * .03, p + o * l * .5 - Z_ * .030, p + o * l - Z_ * rg.uniform(.02, .06)], V(0, 0, -1) + o * .3, w, 'sepal', 'head', 'leaf', cup=-.20, m=8, q=5)
K.pal('earh', ['#e6ac80', '#f2c9a0', '#fbe0bc'])      # fine pale hair in the ears, from the rim inwards and up
for i in range(34):
    a = D(150 + 140 * i / 33 + rg.uniform(-2, 2)); r0 = rg.uniform(.030, .052); o = V(np.sin(a), np.cos(a), 0); lp = V(o[0] * r0, o[1] * r0 + .004, .014) * H; dl = V(-o[0] * .75 + .12 + rg.uniform(-.08, .08), .85, .10) * rg.uniform(.030, .052); p = EC + ER @ lp; G.petal([p - ER @ dl * .15, p + ER @ (dl * .55 + V(0, 0, .004)), p + ER @ (dl * V(1, 1, .7))], ER @ V(0, 0, 1), .0030, 'earh', 'eaR', 'lock', m=4, q=3, mirror=True)
K.pal('floret', ['#7a2c1c', '#c85a20', '#ffae2c', '#fff0a8'], glow=(.10, .75))
for i in range(74):      # the ring of small florets between face and petals
    a = i * GA; r = .206 + .018 * ((i * 7) % 5) / 4.; o = V(np.sin(a), np.cos(a), 0)
    if o[1] > .45 and abs(abs(o[0]) - .60) < .20: continue
    p0 = h(o[0] * r * .96, .018 + o[1] * r * .92, -.052 + .01 * (i % 3) + .05 * (o[1] < -.3)); l = rg.uniform(.030, .046); d = unit(o * .55 + Z_ * .85); G.tube([p0 - d * .02, p0 + d * l * .6, p0 + d * l + o * .006], [.0055, .0060, .0030], 'floret', 'head', n=4, seg=5)
# ================================================================ the afternoon in the pouch
B('sol', 'hips', SUN); K.pal('sol', ['#d23c08', '#ec5a0c', '#ff8420'], glow=.26); G.ball(SUN, .046, 'sol', 'sol', seg=18, n=11); NM = 14; MR = .047 + .055 * np.linspace(0, 1, NM) ** 1.2; MA = .055 * (1 - np.linspace(0, 1, NM)) ** 1.6 + .004
def mist(t, x): k_ = np.clip((t * NM).astype(int), 0, NM - 1); q = k_ / (NM - 1.); return ramp2(['#ff9a2a', '#ff8e24', '#ff861e', '#ff7e1a'], q), MA[k_], ramp2(['#ff8a1e', '#ff7e18', '#ff7414', '#ff6e12'], q) * .5
G.tex('mist', 16, 280, mist)
for k_, r_ in enumerate(MR): th_, ph_ = np.meshgrid(np.linspace(.02, np.pi - .02, 8), np.linspace(0, TAU, 13), indexing='ij'); dr = np.stack([np.sin(th_) * np.cos(ph_), np.cos(th_), np.sin(th_) * np.sin(ph_)], -1); G.sheet('mist', SUN + dr * r_, 'sol', dr, np.full(th_.shape, (k_ + .5) / NM), 0 * th_)
def glowup(t, x): a = np.exp(-(x / .45) ** 2) * smooth(0, .12, 1 - t) * (1 - t) * 0 + np.exp(-(x / (.25 + .35 * t)) ** 2) * smooth(0, .10, t) * smooth(1., .15, t) ** 1.4 * (.55 + .5 * nz(t, x, 1.2, 4, 12, 3)); return ramp2(['#ffd060', '#ffe08a', '#fff0c0'], t), np.clip(a, 0, 1) * .09 * smooth(1., .7, np.abs(x)), ramp2(['#ff9a28', '#ffb64a', '#ffd27a'], t) * .6
G.tex('rise', 128, 384, glowup)
for a in np.linspace(-.75, .75, 6): d = unit(V(np.sin(a) * .8, 1., .42)); G.band('rise', [SUN, SUN + d * .16, SUN + d * .34], [.045, .070, .11], unit(np.cross(d, V(.2, .1, 1))), 'sol', m=8, n=5)
def star(t, x): g = rays(x, 2 * t - 1, .95); c = ramp2(['#ffc850', '#fff2c0'], g * 1.4); return c, g * smooth(1, .85, np.hypot(x, 2 * t - 1)), c
G.tex('star', 128, 128, star)
for i, (x, y, z, r) in enumerate(((-.025, .49, .36, .020), (.05, .53, .36, .016), (.12, .60, .34, .026), (-.07, .60, .37, .018), (.03, .44, .37, .012))): G.sprite('star', V(x, y, z), r, 'sol')
# ================================================================ roots: feet and tail end in fine root hairs
K.pal('root', ['#6a3828', '#7a4430', '#8a5238', '#b07a4a'], rough=.95)
for i in range(13):
    j = 14 + i * 2 + rg.integers(0, 3); a = i * 2.4; o = X_ * np.sin(a) + V(0, abs(np.cos(a)) * .5, 0); d = unit(TL[min(48, j + 4)] - TL[j - 2]); L = rg.uniform(.07, .16); p = TL[min(j, 48)]; e2 = p + d * L + o * L * .55; e2[1] = max(e2[1], .012); G.tube([p, p + d * L * .5 + o * L * .18, e2], [.011, .007, .0015], 'root', f'tail{min(3, j // 12)}', n=7, seg=6)
# ================================================================ the eye: pale leaf green round a low old sun
def eye(x, y, shape, **k):
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = .02, -.04, .96; r = np.hypot(x - ix, y - iy) / ir; an = np.arctan2(y - iy, x - ix)
    c = ramp2(['#c87a34', '#4a2618', '#1c0f0e', '#0c0708'], .5 + .75 * (y - iy) / ir + .10); c = mix(c, hexc('#0e0808'), smooth(.80, 1.06, r) * .9); e = c * (.35 * smooth(.3, -.7, (y - iy) / ir))[..., None]
    p = smooth(1.08, .92, np.hypot((x - ix) / .46, (y - iy) / .46) / ir); c = mix(c, hexc('#160a10'), p); e = e * (1 - p)[..., None]; inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#1e0e10'), c.shape), c, inn); e = e * inn[..., None]; up = .020 + .050 * smooth(-.10, .30, y); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=(ix, iy, ir), pupil=(.46, .46), calm=.7, edge=.07, glow=.5)
hero_.eye_paint = eye
# ================================================================ the pose: sits, leans a little towards you, one paw on the pouch as if to say: not yet
K.pose = dict(hips=[0, D(2), D(-1)], spine=[D(2), .03, D(-7)], chest=[D(5), .05, D(-3)], neck=[D(2), .06, D(6)], head=[D(-2), .10, D(11)], tail0=[0, .32, 0], tail1=[0, .30, 0], tail2=[0, .25, 0], eaR=[D(4), D(4), D(-9)], eaL=[D(-6), D(-10), D(3)], baL=[0, D(-12), D(1)], baR=[0, D(4), D(1)])
PB = lambda n: (n, b.bones[b.names[n]][2]); CH = [PB('hips'), PB('spine'), PB('chest')]
for s_ in (1, -1): plant(K, 'f', FR, FR[3] * V(s_, 1, 1) + V(.012 * s_ + .006, .024, .014), s_, CH, unit(FR[3] - FR[2]) * V(s_, 1, 1))      # both paws on the rim, warming at the sun
from wonder import wonder
wonder(K, flow=[], trace='light', power='sol', reach=.22); solid(K)
G.install(); K.save(res=.0060, tris=30000)
