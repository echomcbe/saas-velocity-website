"""PAUSED, second draft, not approved (24 December). Go on only after the coordinator's word.
NEXT, in this order: 1. plain grey head and body, judged for proportion and a likeable quokka (round pear body, short wide head, round ears IN FRONT of the petals), 2. colour, 3. magic.
Keep from draft 1: petal collar, leaf back, seed face, straight mouth. Faults of draft 1: ears hidden, so no quokka to be read; belly and pouch bleached to a pale blob; bare pink feet; dark rings round the eyes; bald nape.
The answers to these faults are already written into this file, but their picture has not been judged."""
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
# ================================================================ the body: a pear that sits
H = K.H = 1.04; K.S, K.L = .60, .24; K.alive = .05; K.shade = (.90, .82, .70); HC = K.hc = V(0, .945, .095); K.nk = [V(0, .72, .02), V(0, .80, .045)]; K.nb = K.nk[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .235, -.05]); B('spine', 'hips', [0, .42, -.04]); B('chest', 'spine', [0, .58, -.01]); B('neck', 'chest', K.nk[0]); B('head', 'neck', h(0, -.12, -.08)); B('jaw', 'head', h(0, -.10, .03))
b.ell('hips', [0, .285, -.035], [.275, .240, .262], .10); b.ell('spine', [0, .455, -.015], [.232, .210, .215], .12); b.ell('chest', [0, .630, .005], [.172, .150, .158], .11); b.cap('neck', [0, .68, .01], h(0, -.05, -.06), .135, .140, .09)
BK = [V(.165, .270, -.040), V(.268, .245, .170), V(.242, .070, -.050), V(.262, .036, .250)]; FR = [V(.142, .655, .070), V(.226, .500, .135), V(.128, .455, .275), V(.075, .435, .318)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
al = lambda a, c: align(c - a)
b.ell('baR', lerp(BK[0], BK[1], .52) + V(.004, -.012, -.012), [.104, .172, .152], .06, al(BK[0], BK[1])); b.cap('bbR', BK[1] + V(0, -.02, -.02), BK[2], .070, .046, .05); b.cap('bcR', BK[2] + V(0, -.008, .01), BK[3] + V(0, .004, -.04), .052, .046, .03)
for i, (dx, dz, r) in enumerate(((-.036, .040, .024), (.000, .066, .029), (.038, .034, .023))): b.cap('bcR', BK[3] + V(dx * .7, .006, -.03), BK[3] + V(dx, -.010, dz), r * 1.1, r, .010)      # a long foot, three round toes
b.cap('faR', FR[0], FR[1], .058, .043, .05); b.cap('fbR', FR[1], FR[2], .042, .029, .03); b.ell('fcR', lerp(FR[2], FR[3], .45), [.030, .040, .024], .014, al(FR[2], FR[3]))
for i in range(4): a = (i - 1.5) / 1.5; q = lerp(FR[2], FR[3], .60) + V(-.004, a * .021, .004); b.cap('fcR', q, q + V(-.040, a * .012 - .012, -.006 + .006 * (1 - abs(a))), .0112, .0088, .005)
K.claws = []; K.nos = []
TP = [V(0, .145, -.235), V(0, .085, -.350), V(0, .046, -.470), V(0, .040, -.590), V(0, .070, -.690)]; TL = catmull(TP, 49); K.tail = TP; p_ = 'hips'      # the tail: one strong root
for i in range(4): p_ = B(f'tail{i}', p_, TL[i * 12])
for i in range(0, 48, 3): b.cap(f'tail{i // 12}', TL[i], TL[i + 3], *(np.interp([i / 48., (i + 3) / 48.], [0, .25, .7, 1], [.092, .056, .032, .012])), .03)
# ---------------------------------------------------------------- the pouch: a deep bowl with a soft lip
PC = V(0, .315, .205); b.ell('hips', [0, .345, .250], [.128, .082, .105], .022, rot(16), -1)
LIP = catmull([V(-.142, .372, .172), V(-.112, .300, .226), V(0, .262, .258), V(.112, .300, .226), V(.142, .372, .172)], 25)
for i in range(24): b.cap('hips', LIP[i], LIP[i + 1], .021, .021, .018)
# ================================================================ the head: broad and flat like a flower, a short blunt muzzle, heavy old lids
K.nz = .27; e_('head', (0, .022, -.030), (.226, .204, .140), .06); e_('head', (0, .060, .040), (.150, .110, .098), .07); e_('head', (.118, -.062, .040), (.100, .088, .086), .06); c_('head', (0, -.018, .090), (0, -.050, .200), .088, .056, .06); e_('head', (.030, -.074, .205), (.036, .032, .042), .022); e_('head', (0, -.034, .254), (.034, .023, .018), .010); e_('jaw', (0, -.118, .110), (.066, .034, .092), .05); e_('jaw', (0, -.112, .185), (.034, .022, .040), .035)
EA, EL = (.112, .026, .110), (.52, .04, .85); SHAPE = [(-1.04, -.16), (-.74, .22), (-.16, .34), (.44, .30), (1.02, .02), (.90, -.34), (.44, -.62), (-.18, -.68), (-.74, -.50)]
ep, eu, ev, ed = K.seat_eye(EA, EL, 3, .088, SHAPE); K.eyelid((0, 1, 2, 3, 4), .17, .0115, .0010, .012); K.eyelid((0, 1, 2, 3, 4), .40, .0085, -.0010, .012); K.eyelid((5, 6, 7, 8), -.17, .0065, -.0010, .012)
K.my = lambda P: K.hc[1] + (-.100 - .10 * np.clip(K.hc[2] / K.H + .27 - P[:, 2] / K.H, 0, .12)) * K.H; b.cut('head', h(.0165, -.036, .266), np.array([.0070, .0040, .009]) * H, .003 * H, rot(0, 24, -26))
K.pair('eaR', 'head', h(.150, .165, .020)); EC = h(.196, .246, .052); ER = rot(4, 24, -36); b.cap('eaR', h(.130, .140, .015), h(.176, .214, .040), .050 * H, .046 * H, .03); b.ell('eaR', EC, V(.082, .090, .030) * H, .024, ER); b.ell('eaR', EC + ER @ V(0, .006, .030), V(.058, .066, .019) * H, .012, ER, -1)
K.nline = catmull([V(0, .60, 0), *K.nk, h(0, 0, -.03)], 60); K.bline = catmull([K.nk[0], V(0, .45, -.1), V(0, .3, -.2), TP[0]], 60); K.freeze()
# ================================================================ colour: light that climbs from the pouch
def mk(pts): return catmull([V(*p) for p in pts], 80)
VEIN = [mk(p) for p in (((.10, .375, .19), (.115, .50, .19), (.085, .62, .165), (.075, .74, .14)), ((.13, .35, .17), (.20, .45, .11), (.185, .60, .06), (.13, .74, .03)), ((.115, .50, .19), (.155, .56, .15), (.15, .66, .13), (.17, .70, .08)), ((.14, .33, .16), (.245, .36, .05), (.235, .50, -.06), (.15, .68, -.10)), ((.245, .36, .05), (.27, .30, -.08), (.21, .32, -.19), (.12, .48, -.21)), ((.13, .30, .19), (.24, .22, .22), (.30, .14, .10), (.27, .06, .10), (.27, .06, .28)), ((.02, .43, .21), (.03, .54, .195), (.022, .66, .165), (.02, .76, .14)))]
VT = cKDTree(np.vstack(VEIN)); VK = np.tile(np.linspace(0, 1, 80), len(VEIN))
GA = np.pi * (3 - np.sqrt(5)); SN = np.arange(1, 420); SR = .0148 * np.sqrt(SN); SEED = np.c_[SR * np.cos(SN * GA), SR * np.sin(SN * GA)]; ST = cKDTree(SEED); SC0 = V(0, -.022)
def coat(A, N, q, P):
    n = len(A); w = noise3(P, 5., 3) - .5; f1 = noise3(P * V(1, .5, 1), 22., 2) - .5
    y = A[:, 1]; bk = smooth(.12, -.12, A[:, 2] - .08 * smooth(.40, .28, y) + .22 * w); c = ramp(['#6e3628', '#a8562c', '#d07f32', '#e8a23e', '#f4bc55'], y / .60 + .25 * w); grn = ramp(['#4c5a26', '#5f7a2c', '#86a23a', '#b4bf55'], (y - .10) / .72 + .4 * w); c = mix(c, grn, bk * smooth(.07, .20, y) * .95)
    sun = np.exp(-(np.linalg.norm((P - PC) * V(1, .82, 1), axis=1) / .215) ** 2) * smooth(-.35, .25, N[:, 2]); c = mix(c, hexc('#ffbe4a'), sun * .55); e = hexc('#ff8a22') * (.30 * sun)[:, None]
    root = smooth(.15, .045, y); st_ = noise3(P * V(7, 2.2, 1.3), 9., 3) - .5; c = mix(c, ramp(['#33191a', '#5c2f26', '#8d4c34', '#c07848'], .45 + 2.4 * st_ + .3 * N[:, 1]), root * .95)
    d, j = VT.query(A); t = VK[j]; ln = np.exp(-(d / .0060) ** 2); ha = np.exp(-(d / .026) ** 2); c = mix(c, hexc('#ffe48a'), ln * .85); e += hexc('#ffa92e') * (.85 * ln + .09 * ha)[:, None]
    ins = smooth(1.10, .90, np.linalg.norm((P - V(0, .345, .250)) / V(.128, .082, .105), axis=1)) * (N[:, 2] > -.4); de = np.clip((y - .27) / .15, 0, 1); c = mix(c, ramp(['#ff9a30', '#d8501e', '#6e2018', '#3a1214'], de), ins); e = mix(e, ramp(['#ff9022', '#d2420f', '#5a1408', '#200606'], de) * .55, ins)
    # the face: a seed disc, ember at the rim, umber in the middle, seeds that wander outwards
    x, yy, z = q[:, 0], q[:, 1], q[:, 2]; hd = smooth(.33, .27, np.linalg.norm(q * V(1, 1, .9), axis=1)) * smooth(-.075, -.035, z) * smooth(-.24, -.17, yy); r = np.hypot(x, (yy - SC0[1]) * 1.05); fc = ramp(['#2c1420', '#351722', '#4a1f24', '#7a3226', '#c4602a', '#f59a36'], r / .240 + .12 * w)
    ds, js = ST.query(np.c_[x, yy - SC0[1]]); g = smooth(.0072, .0030, ds) * smooth(.095, .150, r) * smooth(.262, .205, r); near = eyed(np.c_[np.abs(P[:, 0]), P[:, 1:]]); g = g * smooth(1.25, 1.7, near); arm = .5 + .5 * np.sin(js * TAU / 21. * 1. + 0 * r); fc = mix(fc, hexc('#ffd27a'), g * (.40 + .50 * arm)); fe = hexc('#ffa838') * (g * (.25 + .75 * arm) * .9)[:, None]
    mz = smooth(.115, .060, np.hypot(x, (yy + .068) * 1.15)) * smooth(.10, .17, z); fc = mix(fc, ramp(['#a8603c', '#d08c50', '#eeb56e'], .5 + 1.2 * w + .3 * N[:, 1]), mz * .85); br = np.exp(-((near - 1.28) / .16) ** 2); fc = mix(fc, hexc('#7a3226'), br * .35); fe = fe * (1 - br)[:, None]
    ns = smooth(1.12, .94, np.linalg.norm((np.c_[np.abs(x), yy, z] - V(0, -.032, .258)) / V(.036, .025, .024), axis=1)); fc = mix(fc, hexc('#2c1420'), ns); s = np.abs(P[:, 1] - K.my(P)) / H; fc = mix(fc, hexc('#5a2a24'), np.exp(-(s / .0032) ** 2) * smooth(.150, .185, z) * (1 - ns) * .7); fc = mix(fc, hexc('#5a2a24'), np.exp(-(x / .0030) ** 2) * smooth(-.106, -.098, yy) * smooth(-.052, -.060, yy) * (z > .2) * .7)
    c = mix(c, fc, hd); e = mix(e, fe, hd); ear = smooth(.115, .085, np.linalg.norm(A - EC, axis=1)) * (yy > .13); c = mix(c, ramp(['#8a4a26', '#e08f3a', '#ffd070'], (yy - .15) / .15), ear); inn = ear * smooth(.050, .036, np.linalg.norm((A - EC) @ ER * V(1, .85, 0), axis=1)) * (N[:, 2] > 0); c = mix(c, hexc('#f58a5a'), inn * .8); e += hexc('#ff7a3a') * (.35 * inn)[:, None]; return c, e
K.coatfn = coat; EDX = K.dec[0]
def eyed(P): d = P - K.ep; return np.hypot(d @ EDX['u'], (d @ EDX['v'] + .008) * 1.55) / EDX['z'] + 9. * (np.abs(d @ K.ed) > .10 * H)
def paint(A, N, q, P): c, e = coat(A, N, q, P); return np.ones(len(A)), c, e.max(1) / np.maximum(c.max(1), .05)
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
def pouch(P): return np.linalg.norm((P - V(0, .345, .250)) / V(.150, .100, .13), axis=1)
def keep(P, N): q = hq(P); return (eyed(P) > 1.45) & (np.linalg.norm(q - V(0, -.034, .25), axis=1) > .046) & ~((np.abs(P[:, 1] - K.my(P)) < .006 * H) & (q[:, 2] > .15)) & (P[:, 1] > .030) & (pouch(P) > 1.) & ~((P[:, 2] > .235) & (P[:, 1] < .10)) & (np.linalg.norm(P - FR[3], axis=1) > .062) & ~(onface(P) & (q[:, 2] > .02) & (np.linalg.norm(q[:, :2] - V(0, -.02), axis=1) < .215) & (q[:, 2] > .17))
def flow(P, N): q = hq(P); f = onface(P)[:, None]; o = np.c_[q[:, 0], q[:, 1] + .03, 0 * q[:, 0] - .05]; return np.where(f, unit3(o), V(0, -1., -.12))
def flen(P, N): q = hq(P); r = np.hypot(q[:, 0], q[:, 1] + .02); return np.where(onface(P), np.interp(r, [.05, .15, .24], [.012, .017, .034]), np.interp(P[:, 1], [.05, .15, .40, .75], [.016, .036, .052, .056]) * np.where(bone_of(P) == 'fcR', .4, np.where(bone_of(P) == 'fbR', .62, 1.)))
K.pelt([0, .03, -.66], [.40, 1.26, .42], keep, flow, flen, lambda P, N: .0085 + .21 * flen(P, N), lambda P, N: bone_of(P), lambda P, N: np.full(len(P), 'fur'), lift=.07, width=.26, sag=.12, n0=150000, m=3, sway=.16)
K.pal('leaf', ['#5b7028', '#7f9a34', '#a8b946', '#dcd06a'], glow=(.0, .10)); K.pal('leaf2', ['#46602c', '#64843a', '#8fa844', '#c8c75c'], glow=(.0, .08))
def lkeep(P, N): q = hq(P); return (P[:, 1] > .13) & (P[:, 2] < np.where(P[:, 1] > .74, -.045, .10 - .22 * smooth(.42, .15, P[:, 1]))) & ~((q[:, 1] > .10) & (q[:, 2] > -.08)) & (P[:, 2] > -.36) & ~np.isin(bone_of(P), ['fbR', 'fcR', 'bbR', 'bcR'])
K.pelt([0, .10, -.40], [.40, 1.20, .20], lkeep, lambda P, N: np.tile(V(0, -1., -.10), (len(P), 1)) + V(.25, 0, 0), lambda P, N: np.interp(P[:, 1], [.12, .40, .75], [.080, .110, .100]), .044, lambda P, N: bone_of(P), lambda P, N: np.where(noise3(P, 9., 2) > .5, 'leaf', 'leaf2'), lift=.13, width=.24, sag=.10, n0=50000, m=5, sway=.22, seed=5, name='leaves')
K.pal('leafg', ['#a8892c', '#d8a838', '#f2c650', '#ffe694'], glow=(.0, .22))      # towards the light the leaves turn to gold and grow smaller, until they are fur again
def gkeep(P, N): z0 = .10 - .22 * smooth(.42, .15, P[:, 1]); return (P[:, 1] > .11) & (P[:, 1] < .74) & (P[:, 2] >= z0 - .05) & (P[:, 2] < z0 + .17) & (P[:, 0] > .10) & (pouch(P) > 1.5) & ~np.isin(bone_of(P), ['fcR', 'bcR'])
K.pelt([0, .10, -.40], [.40, .80, .34], gkeep, lambda P, N: np.tile(V(.1, -1., -.45), (len(P), 1)), lambda P, N: .070 - .10 * np.clip(P[:, 2] - (.10 - .22 * smooth(.42, .15, P[:, 1])), 0, .35), lambda P, N: .040 + .10 * np.clip(P[:, 2] - (.10 - .22 * smooth(.42, .15, P[:, 1])), 0, .3), lambda P, N: bone_of(P), lambda P, N: np.where(noise3(P, 7., 2) + (P[:, 2] - .02) * 1.6 > .5, 'leafg', 'leaf'), lift=.12, width=.23, sag=.10, n0=40000, m=4, sway=.3, seed=6, name='gold leaves')
# ================================================================ the collar: three rows of petals, and the last row is light
SEC = 8
for i in range(SEC): a = (i + .5) / SEC * TAU; B(f'sep{"abcdefgh"[i]}', 'head', h(.20 * np.sin(a), .02 + .20 * np.cos(a), -.05))
def vein(t, x, s): return smooth(.62, .30, np.abs(np.sin((x * (3.2 - .8 * t) + .10 * np.sin(t * 7 + s)) * np.pi))) * smooth(0, .12, t) * smooth(1., .7, t)
def petal_(cs, glow, s):
    def f(t, x): w = nz(t, x, 3, 3.5, s, 3) - .5; v = vein(t, x, s); mid = np.exp(-(x / .10) ** 2); c = ramp2(cs, t * .98 + .14 * w); c = c * (1 - .16 * v - .10 * mid)[..., None]; ed_ = smooth(.70, .98, np.abs(x)); c = mix(c, hexc('#fff3b8'), ed_ * .45 * smooth(.15, .5, t)); return c, 1. + 0 * t, ramp2(['#ff7a1e', '#ff9c22', '#ffc040', '#ffe08a'], t) * (glow * (np.exp(-(t / .34) ** 2) + .35 * v * (1 - t) + .25 * smooth(.6, 1., t)))[..., None]
    return f
G.tex('petA', 192, 512, petal_(['#c8401c', '#ee7a1e', '#ffb01e', '#ffcf30', '#ffe677', '#fff4c0'], .55, 1), True); G.tex('petB', 192, 512, petal_(['#a8341c', '#dc621c', '#f7981c', '#ffbe2a', '#ffd95a', '#ffefa6'], .40, 2), True); G.tex('petC', 192, 512, petal_(['#8f2c1e', '#c8501e', '#ee861e', '#ffac2a', '#ffcc55', '#ffe89a'], .32, 3), True)
def lightpet(t, x): v = nz(t, x, .8, 3.2, 4, 2); a = smooth(1., .15, np.abs(x)) * smooth(.12, .40, t) * smooth(1., .40, t) ** 1.2 * (.45 + .8 * v); return ramp2(['#ffb030', '#ffcf60', '#ffe9a8', '#fff6da'], t), a * .85, ramp2(['#ff9a26', '#ffc044', '#ffdc88', '#ffeec0'], t) * .70
G.tex('petL', 128, 512, lightpet)
PM, PN = 13, 7; pt = np.linspace(0, 1, PM); PWID = PchipInterpolator([0, .15, .42, .68, .86, .96, 1], [.30, .58, 1., .88, .50, .20, .015])(pt)
def petal(name, a, r0, L, w, lean, curl, z0, cup=.34, tw=0., bend=0.):
    """One petal at angle a (0 = up). lean: forwards at the root; curl: how far the tip goes back."""
    o = V(np.sin(a), np.cos(a), 0); s = V(np.cos(a), -np.sin(a), 0); down = smooth(-.15, -.95, np.array([np.cos(a)]))[0]; L = L * (1 - .20 * down); lean = lean + .42 * down; z0 = z0 + .035 * down
    C = h(o[0] * r0, .015 + o[1] * r0, z0) + (o * (pt * L)[:, None] + Z_ * (L * (lean * np.sin(pt * 1.9) / 1.0 - curl * pt ** 2.4))[:, None] + s * (bend * L * pt ** 2)[:, None]) + V(0, -1, 0) * (.05 * L * pt ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); S = unit3(s + Z_ * tw - T * (T @ (s + Z_ * tw))[:, None]); N = unit3(np.cross(S, T)); N = N * np.sign(N[2, 2] + 1e-6); x = np.linspace(-1, 1, PN)
    P = C[:, None] + S[:, None] * (w * PWID[:, None] * x)[..., None] + N[:, None] * ((cup * w * PWID)[:, None] * (np.abs(x) ** 1.8)[None] - .010 * np.exp(-(x / .22) ** 2)[None] * (1 - pt)[:, None])[..., None]; k = np.tile(smooth(0, .45, pt)[:, None], (1, PN)); G.sheet(name, P, [('head', 1 - k), (f'sep{"abcdefgh"[int((a % TAU) / TAU * SEC) % SEC]}', k)], N[4])
for row, (n, r0, L, w, lean, curl, z0, nm) in enumerate(((21, .188, .270, .053, .46, .46, .000, ('petA',)), (21, .186, .350, .060, .26, .40, -.030, ('petB', 'petA')), (18, .176, .400, .064, .06, .30, -.062, ('petC', 'petB')))):
    for i in range(n):
        a = (i + .5 * (row % 2) + rg.uniform(-.16, .16)) / n * TAU; nr = np.exp(-((abs((a + np.pi) % TAU - np.pi) - .68) / .26) ** 2) * (row < 2)      # behind the ears the petals lie back
        petal(nm[i % len(nm)], a, r0, L * rg.uniform(.88, 1.10), w * rg.uniform(.9, 1.1), (lean + rg.uniform(-.07, .07)) * (1 - 1.1 * nr), curl + rg.uniform(-.10, .14), z0 - .05 * nr, tw=rg.uniform(-.25, .25), bend=rg.uniform(-.12, .12))
for i in range(16): a = (i + .3 + rg.uniform(-.2, .2)) / 16 * TAU; petal('petL', a, .20, .62 * rg.uniform(.85, 1.15) * (1 - .35 * (np.cos(a) < -.5)), .085, .04, .22, -.075, bend=rg.uniform(-.2, .2))
K.pal('sepal', ['#4a6428', '#6f8c34', '#9db244', '#d6cf6c'], rib='#d6cf6c', glow=(.02, .10))
for row, (n, r0, L, w, z0) in enumerate(((13, .165, .215, .044, -.085), (11, .110, .200, .048, -.125))):      # green sepals close the flower from behind
    for i in range(n): a = (i + .5 * row + rg.uniform(-.12, .12)) / n * TAU; o = V(np.sin(a), np.cos(a), 0); p = h(o[0] * r0, .02 + o[1] * r0, z0); l = L * rg.uniform(.85, 1.15); G.petal([p - o * .03, p + o * l * .5 - Z_ * .030, p + o * l - Z_ * rg.uniform(.02, .06)], V(0, 0, -1) + o * .3, w, 'sepal', 'head', 'leaf', cup=-.20, m=8, q=5)
K.pal('floret', ['#7a2c1c', '#c85a20', '#ffae2c', '#fff0a8'], glow=(.10, .75))
for i in range(74):      # the ring of small florets between face and petals
    a = i * GA; r = .196 + .020 * ((i * 7) % 5) / 4.; o = V(np.sin(a), np.cos(a), 0)
    if o[1] > .55 and abs(abs(o[0]) - .62) < .16: continue
    p0 = h(o[0] * r * .96, .018 + o[1] * r * .92, .012 + .01 * (i % 3)); l = rg.uniform(.030, .046); d = unit(o * .55 + Z_ * .85); G.tube([p0 - d * .02, p0 + d * l * .6, p0 + d * l + o * .006], [.0055, .0060, .0030], 'floret', 'head', n=4, seg=5)
# ================================================================ the afternoon in the pouch
SUN = PC + V(0, .022, .016); B('sol', 'hips', SUN); K.pal('sol', ['#ff8a26', '#ffb83a', '#ffe07a'], glow=.9); G.ball(SUN, .044, 'sol', 'sol', seg=18, n=11); NM = 14; MR = .030 + .085 * np.linspace(0, 1, NM) ** 1.2; MA = .26 * (1 - np.linspace(0, 1, NM)) ** 1.6 + .004
def mist(t, x): k_ = np.clip((t * NM).astype(int), 0, NM - 1); q = k_ / (NM - 1.); return ramp2(['#fff0b0', '#ffcf58', '#ffa838', '#ff8a3a'], q), MA[k_], ramp2(['#ffe9a0', '#ffc04a', '#ff962e', '#ff7a2c'], q) * .9
G.tex('mist', 16, 280, mist)
for k_, r_ in enumerate(MR): th_, ph_ = np.meshgrid(np.linspace(.02, np.pi - .02, 8), np.linspace(0, TAU, 13), indexing='ij'); dr = np.stack([np.sin(th_) * np.cos(ph_), np.cos(th_), np.sin(th_) * np.sin(ph_)], -1); G.sheet('mist', SUN + dr * r_, 'sol', dr, np.full(th_.shape, (k_ + .5) / NM), 0 * th_)
def glowup(t, x): a = np.exp(-(x / .45) ** 2) * smooth(0, .12, 1 - t) * (1 - t) * 0 + np.exp(-(x / (.25 + .35 * t)) ** 2) * smooth(0, .10, t) * smooth(1., .15, t) ** 1.4 * (.55 + .5 * nz(t, x, 1.2, 4, 12, 3)); return ramp2(['#ffd060', '#ffe08a', '#fff0c0'], t), np.clip(a, 0, 1) * .26 * smooth(1., .7, np.abs(x)), ramp2(['#ff9a28', '#ffb64a', '#ffd27a'], t) * .6
G.tex('rise', 128, 384, glowup)
for a in np.linspace(-.75, .75, 6): d = unit(V(np.sin(a) * .8, 1., .42)); G.band('rise', [SUN, SUN + d * .16, SUN + d * .34], [.045, .070, .11], unit(np.cross(d, V(.2, .1, 1))), 'sol', m=8, n=5)
def star(t, x): g = rays(x, 2 * t - 1, .95); c = ramp2(['#ffc850', '#fff2c0'], g * 1.4); return c, g * smooth(1, .85, np.hypot(x, 2 * t - 1)), c
G.tex('star', 128, 128, star)
for i, (x, y, z, r) in enumerate(((-.09, .47, .33, .022), (.05, .53, .36, .016), (.12, .60, .34, .026), (-.15, .62, .33, .018), (.03, .44, .37, .012))): G.sprite('star', V(x, y, z), r, 'sol')
# ================================================================ roots: feet and tail end in fine root hairs
K.pal('root', ['#5c2f26', '#7a402e', '#b06a44', '#ffc27a'], glow=(.0, .30), rough=.95)
for i in range(13):
    j = 14 + i * 2 + rg.integers(0, 3); a = i * 2.4; o = X_ * np.sin(a) + V(0, abs(np.cos(a)) * .5, 0); d = unit(TL[min(48, j + 4)] - TL[j - 2]); L = rg.uniform(.07, .16); p = TL[min(j, 48)]; e2 = p + d * L + o * L * .55; e2[1] = max(e2[1], .012); G.tube([p, p + d * L * .5 + o * L * .18, e2], [.011, .007, .0015], 'root', f'tail{min(3, j // 12)}', n=7, seg=6)
for dx, dz, L in ((-.036, .040, .055), (.0, .066, .070), (.038, .034, .060)): p = BK[3] + V(dx, -.012, dz); L *= 1.5; q_ = p + V(dx * .4, .004, L * .45); G.tube([p - V(0, 0, .03), q_, p + V(dx * 1.3 - .008, -.014, L)], [.021, .013, .002], 'root', 'bcR', n=8, seg=7, mirror=True); G.tube([p, q_, p + V(dx * .5 + .022, -.014, L * .85)], [.015, .010, .002], 'root', 'bcR', n=8, seg=6, mirror=True)
# ================================================================ the eye: pale leaf green round a low old sun
def eye(x, y, shape, **k):
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = .0, -.10, .66; r = np.hypot(x - ix, y - iy) / ir; an = np.arctan2(y - iy, x - ix)
    c = ramp2(['#ffd25a', '#f2c850', '#cfd070', '#a3c07a', '#6f9a72', '#3f6a58'], (r - .34) / .72); pe = .5 + .5 * np.cos(an * 13 + 5 * r); c = mix(c, hexc('#ffe9a0'), smooth(.45, .9, pe) * np.exp(-((r - .56) / .13) ** 2) * .75); c = mix(c, hexc('#2a1a1a'), smooth(.90, 1.16, r) * .9); e = c * (.42 * smooth(.95, .4, r) * smooth(.5, -.5, (y - iy) / ir) + .12)[..., None]
    p = smooth(1.08, .92, np.hypot((x - ix) / .46, (y - iy) / .34) / ir * 1.0); c = mix(c, hexc('#160a10'), p); e = e * (1 - p)[..., None]; inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#1e0e10'), c.shape), c, inn); e = e * inn[..., None]; up = .020 + .050 * smooth(-.10, .30, y); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=(ix, iy, ir), pupil=(.46, .34), calm=.6, edge=.07, glow=.8)
hero_.eye_paint = eye
# ================================================================ the pose: sits, leans a little towards you, one paw on the pouch as if to say: not yet
K.pose = dict(hips=[0, .0, D(-3)], spine=[D(1), .04, D(-2)], chest=[D(2), .05, D(2)], neck=[D(2), .06, D(4)], head=[D(4), .06, D(8)], faR=[D(12), 0, 0], fbR=[D(10), 0, 0], faL=[D(-6), 0, D(-4)], tail0=[0, .30, 0], tail1=[0, .30, 0], tail2=[0, .25, 0], eaR=[0, 0, D(-6)], eaL=[D(8), 0, D(4)])
from wonder import wonder
wonder(K, flow=[], trace='light', power='sol', reach=.22); solid(K)
G.install(); K.save(res=.0060, tris=30000)
