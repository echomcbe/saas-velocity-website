"""The young ones of SELDIEL: Seldew (stage 1) and Seldhorn (stage 2). One body plan, AGE says which.

The mark that goes through all three: two crystals side by side on the head, and between them a small piece of the other country at dawn.
Seldew: a damp plum-coloured calf, all knees. The horns are two round buds, the gate between them is one drop of dew, and if you look closely the dawn is in it.
It is quite solid; only at the ankles the ground of the other country still clings to it as fog.
Seldhorn: legs first. The horns are as long as the ears and do not meet yet, so the dawn between them flickers like a small fire and will not stay in. Its hind feet have
started to turn into mist, half a mane keeps blowing off, and the first gold line has come out and cannot draw yet: it ties loops.
Power: Seldew, the drop between the buds. Seldhorn, the open strip of dawn between its short horns."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit, hero, forge, math
from forge import _prim as kit_prim, _fieldn as forge_fieldn
from numba import njit, prange
from scipy.ndimage import gaussian_filter1d
pi = np.pi; AGE = int(os.environ.get('AGE', 1)); ag = lambda a, c: (a, c)[AGE - 1]
G_ = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'magic_02.py')).read()   # the grown one: her young borrow her tools
def borrow(a, z, *swap):
    i = G_.index(a); s = G_[i:G_.index(z, i)]
    for p, q in swap: assert p in s, p; s = s.replace(p, q)
    exec(compile(s, 'magic_02:' + a[:20], 'exec'), globals())
borrow('# Which muscles matter', "GLOW = '#ffc98a'")
K = Beast(f'magic_02_s{AGE}'); b = K.b; B = b.bone; H = K.H = ag(.92, .80)
borrow('VE = lambda', '# ------------------------------------------------------------------ skeleton'); K.pal('peltw', ['#d9c6ee', '#fff6ff'], rough=.95)
if AGE == 1: K.pal('horn', ['#5a2f9c', '#a06ee0', '#e6c2f6', '#fff0dc'], glow=.10, rough=.26)

# ------------------------------------------------------------------ skeleton
if AGE == 1:
    CHE, SPI, HIP = V(0, .420, .105), V(0, .425, -.060), V(0, .415, -.215); NK = [V(0, .455, .185), V(0, .535, .240), V(0, .600, .270)]; K.hc = hc = V(0, .715, .325)
    F = [V(.072, .395, .165), V(.090, .285, .112), V(.082, .182, .156), V(.086, .096, .146)]; R_ = [V(.068, .400, -.220), V(.112, .290, -.130), V(.090, .190, -.292), V(.094, .098, -.258)]
    TL = [V(0, .470, -.315), V(0, .485, -.372), V(0, .430, -.420), V(0, .350, -.430)]
else:
    CHE, SPI, HIP = V(0, .835, .165), V(0, .850, -.080), V(0, .850, -.330); NK = [V(0, .885, .255), V(0, 1.015, .355), V(0, 1.155, .430)]; K.hc = hc = V(0, 1.285, .510)
    F = [V(.074, .790, .315), V(.088, .600, .222), V(.080, .335, .266), V(.082, .108, .258)]; R_ = [V(.068, .840, -.345), V(.108, .610, -.195), V(.088, .385, -.475), V(.090, .108, -.415)]
    TL = [V(0, .890, -.455), V(0, .915, -.575), V(0, .870, -.715), V(0, .780, -.840), V(0, .770, -.980), V(0, .860, -1.070)]
h = K.h; NT = len(TL) - 1
B('root', None, [0, 0, 0]); B('hips', 'root', HIP); B('spine', 'hips', SPI); B('chest', 'spine', CHE); B('neck', 'chest', NK[0]); B('neck1', 'neck', NK[1]); B('head', 'neck1', h(0, -.10, -.11)); B('jaw', 'head', h(0, -.07, .02))
for i in range(NT): B(f'tail{i}', f'tail{i-1}' if i else 'hips', TL[i])
for n, par_, P in (('f', 'chest', F), ('b', 'hips', R_)):
    for i, c in enumerate('abcd'): K.pair(n + c, par_ if i == 0 else n + 'abcd'[i - 1], P[i])
K.pair('ear', 'head', h(.092, .075, -.070)); K.fr, K.bk, K.S, K.L, K.nk, K.nb, K.tail = F, R_, ag(.42, .86), ag(.20, .32), NK, NK[0], TL
# ------------------------------------------------------------------ body: a little barrel on stilts with big knees
if AGE == 1:
    b.ell('chest', [0, .400, .100], [.106, .114, .125], .07); b.ell('chest', [0, .395, .180], [.070, .084, .060], .06); b.ell('spine', [0, .388, -.055], [.116, .112, .155], .07); b.ell('hips', [0, .412, -.215], [.102, .106, .108], .07); b.ell('hips', [.056, .372, -.225], [.060, .084, .078], .05)
    lr = dict(fa=(.050, .040), fb=(.037, .0265), fc=(.0245, .0225), ba=(.070, .050), bb=(.042, .0265), bc=(.0265, .0225)); kn = (.0340, .035, .0345); nr = [.104, .080, .066, .070]; HK = .80
else:
    b.ell('chest', [0, .770, .190], [.092, .148, .180], .07, rot(-10)); b.ell('chest', [0, .800, .305], [.062, .098, .072], .06); b.cap('spine', [0, .830, .06], [0, .855, -.26], .086, .074, .08); b.ell('spine', [0, .790, -.02], [.082, .090, .170], .07, rot(8)); b.ell('hips', [0, .850, -.340], [.086, .094, .130], .07); b.ell('hips', [.050, .770, -.350], [.056, .140, .108], .05, rot(-14, 0, 5))
    lr = dict(fa=(.042, .033), fb=(.031, .0200), fc=(.0190, .0160), ba=(.060, .042), bb=(.036, .0205), bc=(.0200, .0165)); kn = (.0285, .034, .0290); nr = [.094, .062, .040, .048]; HK = .92
for i in range(2): b.slab('neck' if i == 0 else 'neck1', NK[i], NK[i + 1], nr[i], nr[i + 1], V(1, 0, 0), .82, .10)
b.slab('neck1', NK[2], h(0, -.02, -.07), nr[2], nr[3], V(1, 0, 0), .86, .08); b.cap('neck1', h(0, -.075, .040), lerp(NK[1], NK[2], .45) + V(0, 0, .020), .032, ag(.050, .036), .08); b.cap('neck1', h(.046, -.060, -.025), lerp(NK[1], NK[2], .45) + V(.022, 0, .004), .036, .030, .07); b.cap('neck', lerp(NK[1], NK[2], .7) + V(.024, 0, 0), F[0] + V(.008, .02, -.02), .018, .034, .06)
for n, P in (('f', F), ('b', R_)):
    for i, c in enumerate('abc'):
        if AGE == 2 and n + c == 'bc': front = len(b.p)   # from the hock down it is only fog; the muscle stays as a guide
        r0, r1 = lr[n + c]; b.cap(n + c + 'R', P[i], P[i + 1], r0, r1, .035 if i == 0 else .016)
    d = P[1] - P[0]; b.ell(n + 'aR', lerp(P[0], P[1], .42) + V(.004, .01, 0), [lr[n + 'a'][0] * .98, np.linalg.norm(d) * .55, lr[n + 'a'][0] * 1.28], .035, align(d)); d = P[2] - P[1]; b.ell(n + 'bR', lerp(P[1], P[2], .24) + V(.003, 0, -.003), [lr[n + 'b'][0] * .92, np.linalg.norm(d) * .36, lr[n + 'b'][0] * 1.20], .024, align(d))
b.ell('fcR', F[2] + V(0, .004, .005), kn, .010); b.ell('fcR', F[2] + V(0, .008, -.022), [.013, .020, .012], .010); b.cap('fcR', F[2] + V(0, -.034, -.017), F[3] + V(0, .018, -.018), .0080, .0085, .007)
if AGE == 1: b.ell('bcR', R_[2] + V(0, .008, -.012), [.0300, .036, .0330], .012)
else: b.ell('bbR', R_[2] + V(0, .010, -.010), [.0240, .032, .0270], .012)
borrow('def hoof(bone, j, k=1.)', "hoof('fdR'", *ag([('(.074, .74, -.014), (.056, .90, -.006), (.030, 1.0, .002), (.006, 1.06, .008)', '(.052, .74, -.010), (.040, .90, -.004), (.022, 1.0, .002), (.005, 1.06, .006)'), ('c = V(x, .066, z + .036)', 'c = V(x, .048, z + .024)'), ('z + .036 +', 'z + .024 +'), ('z + .045 * k', 'z + .030 * k')], [])); hoof('fdR', F[3], HK)
if AGE == 1: hoof('bdR', R_[3], HK); GUIDE = b.arrays()
for i in range(NT): b.cap(f'tail{i}', TL[i], TL[i + 1], ag(.030, .046) * (1 - i / NT * .75), ag(.030, .046) * (1 - (i + 1) / NT * .75), .03)
if AGE == 1:
    del b.p[-1:]   # the last piece of the tail is a tuft of fog
else:
    GUIDE = b.arrays(); tl_ = b.p[-NT:]; keep_ = [q for q in b.p[front + 1:-NT]]; b.p[front:] = keep_ + tl_[:1]

# ------------------------------------------------------------------ head: a high round forehead, a short soft muzzle
c_, e_ = K._c, K._e; K.nz = ag(.33, .42); j2 = lambda a, c: ag(a, c)
if AGE == 1:
    e_('head', (0, .036, -.030), (.126, .128, .148), .06); e_('head', (0, .062, .052), (.100, .074, .108), .07); c_('head', (0, .000, .08), (0, -.052, .270), .076, .044, .08); e_('head', (.060, -.046, .015), (.056, .080, .108), .05); e_('head', (0, -.054, .296), (.040, .030, .032), .03)
    c_('jaw', (0, -.082, .02), (0, -.092, .235), .054, .028, .05); e_('jaw', (0, -.093, .258), (.028, .019, .030), .024); b.cut('head', h(.0200, -.048, .327), V(.0058, .0074, .012) * H, .005 * H, rot(0, 30, 30)); K.mouth(-.0850, .16, .34, .0008, .2, -8.)
else:
    e_('head', (0, .034, -.035), (.114, .118, .146), .06); e_('head', (0, .064, .060), (.086, .060, .120), .07); c_('head', (0, .014, .10), (0, -.048, .345), .070, .037, .08); e_('head', (.055, -.042, .015), (.051, .084, .112), .05); c_('head', (0, .034, .14), (0, -.028, .330), .026, .017, .03); e_('head', (0, -.056, .372), (.0320, .026, .028), .030)
    c_('jaw', (0, -.074, .02), (0, -.086, .305), .052, .024, .05); e_('jaw', (0, -.087, .330), (.0240, .017, .029), .024); b.cut('head', h(.0175, -.050, .398), V(.0054, .0072, .012) * H, .005 * H, rot(0, 30, 30)); K.mouth(-.0800, .21, .42, .0008, .2, -8.)
b.p.pop(); K.nos = []; borrow('def ear(P, prof', 'EAR = ear(')
EAR = ear([(.086, .072, -.060), (.150, .096, -.100), (.232, .096, -.150), (.312, .062, -.200), (.372, .010, -.235)] if AGE == 1 else [(.082, .082, -.065), (.142, .130, -.105), (.226, .178, -.170), (.312, .210, -.255), (.388, .222, -.345)], ([0, .12, .42, .72, .90, 1], [.44, .64, 1., .76, .44, .18]), ag(.094, .080), (.50, .20, .84))
EA, EL, EZ, ET_ = ag(V(.110, .012, .106), V(.100, .018, .122)), ag((.82, .03, .57), (.78, .04, .63)), ag(.094, .094), 2.
borrow("ed = unit(V(*EL)); eu = unit(", '_a = np.radians(74)', *([('iris=(.02, -.01, .86)', 'iris=(.02, .02, .94)'), ('ALM = [(-1.12, -.24), (-.74, .20), (-.08, .46), (.56, .42), (1.16, .04), (.88, -.30), (.36, -.50), (-.22, -.54), (-.80, -.42)]', 'ALM = [(-1.08, -.08), (-.74, .42), (-.08, .70), (.56, .64), (1.10, .20), (.90, -.26), (.36, -.54), (-.22, -.58), (-.80, -.40)]')] if AGE == 1 else []))
_a = np.radians(ag(82, 76)); hd = V(0, np.sin(_a), -np.cos(_a)); hb = V(0, np.cos(_a), np.sin(_a)); GH = ag(.104, .330); H0 = ag(h(0, .152, -.020), h(0, .126, -.040))
b.cap('head', H0 + V(ag(.044, .032), -.045, 0), H0 + V(ag(.044, .036), .008, 0), ag(.030, .034), ag(.026, .029), .030); K.freeze()
if AGE == 2: borrow('_c = catmull(np.c_[np.array(ALM[1:5])', '# ------------------------------------------------------------------ softer skin')
borrow('# ------------------------------------------------------------------ softer skin', '# ------------------------------------------------------------------ the gate: two crystal horns')

# ------------------------------------------------------------------ the gate, before it is one
borrow('def crystal_horn(', 'GH = .96;'); borrow('def mote(c, r, bone', 'rooted = lambda C'); borrow('def tube(C, r, up, pal', '# ------------------------------------------------------------------ her power')
if AGE == 1:
    GP = PchipInterpolator([0, .5, 1.], [.044, .046, .036]); lean_ = lambda t: 0. * np.asarray(t)
    P_ = [H0 + V(.046, -.030, 0), H0 + V(.050, .000, .000), H0 + V(.052, .030, -.002), H0 + V(.050, .060, -.006), H0 + V(.044, .086, -.012), H0 + V(.039, .100, -.015)]
    crystal_horn(P_, [.021, .0235, .0255, .0225, .0125, .0010], 'horn', 'head', n=26); G0 = H0 + hd * .058
    K.hard2([H0 + hd * q for q in (.026, .031, .042, .057, .073, .096)], [.0010, .0110, .0198, .0204, .0112, .0004], 'sky', 'head', mirror=False, n=22, seg=20)   # one drop of dew that has not fallen
else:
    GP = PchipInterpolator([0, .25, .55, .82, 1.], [.036, .072, .090, .084, .070]); lean_ = lambda t: -.022 * np.sin(pi * np.clip(t, 0, 1) ** .9)
    borrow('gate = lambda x, t', 'crystal_horn([gate('); crystal_horn([gate(.034, -.08), *[gate(GP(t), t) for t in np.linspace(0, .97, 12)], gate(.066, 1.05)], [.0295, .0290, .0265, .0235, .0205, .0170, .0110, .0012], 'horn', 'head', n=40); XW = .100
    borrow('def pane(top, zoff', 'hill_ = lambda', ('X * .214', 'X * XW'), ('-.013 * smooth(1., .84', '-.010 * smooth(1.2, 1.1'), ('.026 * smooth(.17, .07', '.014 * smooth(.20, .07'))
    flick = lambda x: .62 + .13 * np.sin(x * 62 + .6) + .06 * np.sin(x * 131 + 2.) - 14. * x * x; hill_ = lambda a, k, s: (lambda x: a + s * (.050 * np.sin(x * 48 + k) + .026 * np.sin(x * 104 + 2.3 * k)))
    pane(flick, .0, 'sky', n=22, m=33, t0=.02); pane(hill_(.270, 1.2, .8), .005, 'hill', n=7, m=25, t0=.02); G0 = gate(0., .36, .012)

# ------------------------------------------------------------------ mist
BY = ag(.415, .845); borrow('rooted = lambda C', 'FLOW = [', ('V(0, 1.01, z)', 'V(0, BY, z)'), ('V(0, 1.08, -.50)', 'TL[0]'), ('TAIL = catmull([TL[0], *TL[1:]]', 'TAIL = catmull([*TL]')) if AGE == 1 else borrow('rooted = lambda C', 'FLOW = [', ('V(0, 1.01, z)', 'V(0, BY, z)'), ('V(0, 1.08, -.50)', 'TL[0]'))
borrow('CR = catmull([h(0, .150', 'MA = [(', ('V(0, 1.03, .16)', 'V(0, BY, .06)'))
K.pal('puff', ['#d9c4ea', '#f3e6f8', '#fffaff'], glow=.10, rough=.95)
def puff(c, r, bone, n=8, m=12):
    a, q = np.meshgrid(np.linspace(-pi / 2, pi / 2, n), np.linspace(0, 2 * pi, m, endpoint=False), indexing='ij'); v = np.stack([np.cos(a) * np.cos(q), np.sin(a), np.cos(a) * np.sin(q)], 2).reshape(-1, 3) * r + c; f = np.array([z for i in range(n - 1) for j in range(m) for z in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]); e = v[f[m * 6]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (e.mean(0) - c) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, .995, n), m) + 2 * K.T('puff'), np.full(len(v), .5)]), 8, bone, True))
if AGE == 1:   # fog that clings to four small feet, and a tuft of it on the tail
    for bone, P, sd_ in (('fcR', F, 0), ('bcR', R_, 1)):
        for k in range(8):   # a small boot of cloud: puffs, large and small, open in front where the hoof looks out
            q = .62 + (2 * pi - 1.24) * k / 7; r9 = (.0200, .0165, .0225, .0180, .0235, .0170, .0215, .0185)[(k + 3 * sd_) % 8]; puff(V(P[3][0] + .036 * np.sin(q), .050 + .010 * np.sin(k * 2.4 + sd_), P[3][2] + .004 + .036 * np.cos(q)), r9, bone)
        t = np.linspace(0, 1, 28); q = 1.2 + sd_ + 3.6 * t; pe = smooth(.45, 1., t); yy = lerp(.062, .108, t); cz = np.interp(yy, [P[3][1], P[2][1]], [P[3][2], P[2][2]]); C = np.c_[P[3][0] + np.sin(q) * .036, yy, cz + np.cos(q) * .036 * (1 - pe * .5) - .050 * pe ** 1.4]; tongue(C, C - np.c_[np.full(28, P[3][0]), C[:, 1], cz], .0095, 'fog', bone, mirror=True, wob=sd_, ink=False)
    for k, (x, L) in enumerate(((0., 1.), (.016, .82), (-.016, .76))): C = catmull([TL[2] + V(x * .3, .010, .006), TL[2] + V(x, -.028, -.014), TL[3] + V(x * 1.4, .008 + .02 * (1 - L), -.020), TL[3] + V(x * 1.2, -.052 * L, .004), TL[3] + V(x * .6, -.088 * L, .034)], 26); tongue(C, C * 0 + V(.2, .1, -1.), .024, 'fog', 'tail2', mirror=False, wob=k, ink=False)
else:
    for k, (ct, w, mir) in enumerate((
        ([lp(.50, 60, .020), lp(.62, 70, .030), lp(.74, 110, .026), lp(.88, 160, .024), lp(1., 200, .040)], .024, True), ([lp(.50, -30, .020), lp(.62, -50, .028), lp(.76, -30, .024), lp(.90, 10, .022), lp(1., 40, .034)], .024, True), ([lp(.52, 180, .020), lp(.66, 200, .028), lp(.80, 180, .024), lp(.96, 150, .034)], .020, True), ([lp(.50, 100, .024), lp(.60, 96, .050), lp(.70, 92, .085), lp(.76, 80, .120)], .016, True),
        ([bp(-.30, 8), tp(.06, 0, .03), tp(.28, 8), tp(.52, -14), tp(.76, 10), tp(.98, 0, .02)], .036, False), ([bp(-.36, 26), tp(.12, 62, .04), tp(.34, 74), tp(.58, 60), tp(.84, 70, .03)], .030, True), ([tp(.10, 160, .03), tp(.30, 178), tp(.52, 170), tp(.74, 185, .05)], .028, False))):
        C, N = hug(ct, [.0, .003, .006, .006, .004, .004], m=34); tongue(C, N, w, 'fog', 'hips', mirror=mir, wob=k * 1.7)
    ML_ = [(.06, .40, 0, 16, .3, .036), (.12, .36, 1, 8, 1.1, .034), (.13, .34, -1, 6, 1.9, .034), (.26, .36, 0, 10, 2.6, .036), (.33, .30, 1, 4, .7, .032), (.36, .31, -1, 4, 1.5, .032), (.48, .26, 0, 6, 3.3, .030)]
    for k, (u, L, sd, lf, ph, w) in enumerate(ML_):   # half a mane: short tufts that stand off the neck; the wind takes a flake from the end of some
        for j in range(3): o = j - 1; C, N = drift(min(1., max(0., u + o * .022)), L * (1.05 - .13 * ((j + k) % 3)), sd + .5 * o, lf + 8 * o, ph + .5 * o); i_ = np.linspace(0, 39, 24).round().astype(int); tongue(rooted(C[i_]), np.vstack([N[:1], N[i_]]), w * (.70, .92, .62)[j], 'mane', 'neck', flat=.42, mirror=False, wob=k * 2.3 + j, ink=False)
    def loops(L, spec):   # the pen turns once round itself and goes on
        o_, a = [], 0
        for c, r in spec: i = int(c * (len(L) - 1)); T = unit(L[i + 1] - L[i - 1]); U = unit(V(0, .35, -1.) - T * (V(0, .35, -1.) @ T)); f = np.linspace(0, 2 * pi, 60)[:, None]; o_ += [L[a:i], L[i] + r * (T * np.sin(f) + U * (1 - np.cos(f))) + V(.012, 0, 0) * np.sin(f / 2)]; a = i + 1
        return np.vstack(o_ + [L[a:]])
    # the first gold line: out of the dawn, two loops too many, and then a hind foot, drawn a little too big
    q = np.linspace(0, 1, 200); A9 = catmull([gate(.0, .40, -.010), gate(.02, .52, -.09), V(.060, 1.610, .180), V(.130, 1.500, .000), V(.150, 1.310, -.090), V(.130, 1.110, -.170), V(.120, .985, -.290)], 200); A9 = loops(A9, ((.36, .058), (.70, .038)))
    LR_ = lambda t: float(np.interp(t, [0, .3, .5, .65, .85, 1.], [.090, .066, .050, .044, .048, .056])); HF = lp(.99, 0, 0.); ft = [HF + V(.004, y, z) for y, z in ((.020, -.050), (-.026, -.040), (-.036, .030), (-.032, .092), (.000, .074), (.030, .050))]
    C = np.vstack([A9, catmull([A9[-1], bp(-.37, 62) + V(.012, 0, 0), *[lp(t, 92, LR_(t)) for t in np.linspace(.22, .96, 9)], *ft, *[lp(t, -92, LR_(t)) for t in (.84, .74, .66)]], 200)[4:]]); l_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; C = np.stack([np.interp(np.linspace(0, l_[-1], 420), l_, C[:, k]) for k in range(3)], 1); C = np.vstack([C[:1], gaussian_filter1d(C, 2.6, axis=0, mode='nearest')[1:-1], C[-1:]])[np.linspace(0, 419, 210).round().astype(int)]; t = np.linspace(0, 1, 210)
    tube(C, .0040 * (.40 + .60 * smooth(0, .08, t)) * (1 + .2 * np.sin(t * 23)), V(1, .2, .1), 'beam', 'hips', seg=5)
nm_all = [q[0] for q in b.bones]

# ------------------------------------------------------------------ pose
borrow('BN = lambda: (', "turn('hips', 0); turn('spine'"); HY = float(os.environ.get('HY', ag(26, 34)))
if AGE == 1:   # newly on its feet: knees apart, head on one side, one ear asks a question
    turn('hips', 2, -4, -2); turn('spine', 1, -2); turn('chest', 1, 0, 2)
    for leg, sd_, a, ro in (('f', 'R', 10, 9), ('f', 'L', -9, -10), ('b', 'R', -8, 8), ('b', 'L', 8, -8)): [turn(leg + c + sd_, q, 0, r9) for c, q, r9 in zip('abcd', (a, a * .4, -a * .2, 0), (ro, ro * .7, ro * .5, 0))]
    turn('neck', 4, HY * .25, 2); turn('neck1', 6, HY * .55, 5); turn('head', 2, HY, 11); turn('jaw', 2, HY, 11); put('earR', world('head') @ rot(0, 4, 14)); put('earL', world('head') @ rot(0, 16, 16)); turn('tail0', 0, 8); turn('tail1', 0, 18); turn('tail2', 0, 24)
else:          # ready to jump: neck up, ears in two directions, one hind foot already off the ground
    turn('hips', -2, 3); turn('spine', 0, 2); turn('chest', 3, 3); stand('f', 'R', 9, .2); stand('f', 'L', -7, 0); stand('b', 'L', 8, .4)
    for c, q in zip('abcd', (16, -14, 30, 20)): turn('b' + c + 'R', q)
    turn('neck', 6, HY * .25); turn('neck1', 10, HY * .6); turn('head', -4, HY); turn('jaw', -4, HY); put('earR', world('head') @ rot(0, -26, -10)); put('earL', world('head') @ rot(0, 22, -14)); turn('tail0', 6, 0); turn('tail1', 10, 12); turn('tail2', 4, 20)

# ------------------------------------------------------------------ lids, ear rims, the sign that is not finished
borrow('def sk(az, y, zc=.05)', 'inlay(SK([(.4, .138)'); p = onskin([sk(0, ag(.070, .084))])[0]; mote(p * V(0, 1, 1), ag(.0070, .0055), 'head', 'ink'); INL.append(np.array([p]))
borrow('# the lids: skin that runs', '# a soft round rim on the ears', ('eu * 1.48', 'eu * 1.34'), ('ev * 1.06', 'ev * .95')); borrow('# a soft round rim on the ears', '# ------------------------------------------------------------------ the coat', *ag([('(.0112 - .0036', '(.0140 - .0036')], []))
BROW = onskin([EO + (eu * x + ev * y) * ez + ed * .012 for x, y in catmull([(-.80, 1.00, 0), (-.20, 1.24, 0), (.45, 1.24, 0), (1.00, .98, 0)], 30)[:, :2]]); BT = cKDTree(BROW); BRW_ = ag(.0165, .0085)   # white eyebrows

# ------------------------------------------------------------------ the coat: longer and softer than the mother's; on the little one it is still damp and lies in points
from fairykit import pelt
EAC = catmull(EAR[0], 120); EAW = np.interp(np.linspace(0, 1, 120), np.linspace(0, 1, len(EAR[1])), EAR[1]); INT = cKDTree(np.vstack(INL)); NOSE = h(0, -.042, ag(.335, .405)); PEG = H0 + V(ag(.045, .035), 0, 0); Y0 = ag(.105, .150)
nkT = cKDTree(np.array([lerp(NK[1], NK[2], t) for t in np.linspace(.5, 1, 9)])); headness = lambda P: smooth(-.16, -.06, ((P - hc) @ unit(V(0, .8, .6))) / H); tpn = lambda P: np.linalg.norm(P - NOSE, axis=1) / H; LY = ag((.33, .27), (.72, .60)); legness = lambda P: smooth(*LY, P[:, 1])
def keep(P, N):
    d_, j = cKDTree(EAC).query(P); ear_ = (d_ < EAW[j] * 1.25 + .004) & (j > 22); q = P - EO; x, y = q @ eu / ez, q @ ev / ez; eye_ = (np.hypot(x / 1.24, (y + .02) / .88) < 1.) & (np.abs(q @ ed) < .09); mouth_ = (np.abs(P[:, 1] - K.my(P)) < .0055) & (tpn(P) < .20)
    return ~(ear_ | eye_ | mouth_ | (INT.query(P)[0] < .0070) | (tpn(P) < .058) | (np.linalg.norm(P - PEG, axis=1) < .034)) & (P[:, 1] > Y0) & (P[:, 2] > ag(-.40, -.60))
def flow(P, N):
    hd_ = headness(P)[:, None]; lg = legness(P)[:, None]; f = unit3(P - NOSE + V(0, .05, .02)) + V(0, -.12, -.10); bk_ = (smooth(.24, .06, P[:, 2]) * smooth(BY + .20, BY + .05, P[:, 1]))[:, None]; nk_ = V(0, -1., -.45) * (1 - bk_) + V(0, -.36, -1.) * bk_; return f * hd_ + (nk_ * (1 - lg) + V(0, -1., -.16) * lg) * (1 - hd_)
br_ = lambda P: smooth(BRW_ * 1.1, BRW_ * .6, BT.query(P)[0])
upn = lambda P: smooth(NK[1][1] - .02, NK[2][1], P[:, 1])
def long_(P, N): hd_ = headness(P); return (hd_ * lerp(.0085, .0240, smooth(.05, .32, tpn(P))) + (1 - hd_) * (ag(.030, .031 - .011 * upn(P)) * (1 - legness(P)) + ag(.0145, .0135) * legness(P))) * (1 - br_(P)) + ag(.0205, .0150) * br_(P)
def gap_(P, N): hd_ = headness(P); return (hd_ * lerp(.0060, .0098, smooth(.05, .30, tpn(P))) + (1 - hd_) * ((ag(.0118, .0124) - .0016 * upn(P)) * (1 - legness(P)) + .0106 * legness(P))) * (1 - .30 * br_(P))
def tone_(P, N): g_ = np.random.default_rng(5).random(len(P)); return np.where(br_(P) > .5, 'peltw', np.where(g_ < .05, 'pelts', np.where(g_ < .5, 'peltb', 'pelt')))
PELT = pelt(K, (0, Y0 - .02, -.62), (.26, hc[1] + .24, .95), keep, flow, long_, gap_, lambda P, N: np.where(headness(P) > .5, 'head', 'chest'), tone_, lift=lambda P, N: .08 + .05 * br_(P), width=.165, sag=.04, sway=ag(.22, .15), n0=260000, m=3)

# ------------------------------------------------------------------ colour: plum, and mist where the other country begins
borrow('def edge(d, w, s=.0016)', "BODY = ["); US = .96 / GH; ML = ag(.46, .30)
BODY = ag(['#42194c', '#6a2e74', '#8f4c98', '#b070b6', '#cd9ed0', '#e6cbe8', '#f7eaf9', '#fff8ff'], ['#2c1242', '#4a2272', '#6c3a9c', '#905cba', '#b88cd6', '#dabdea', '#f3e4f9', '#fff8ff'])
def far(P):
    y, z = P[:, 1], P[:, 2]
    if AGE == 1: return np.clip(.20 + .09 * smooth(.10, -.30, z) + .16 * smooth(.40, .28, y) * smooth(.2, -.1, np.abs(z)) + .66 * smooth(.165, .040, y) + .60 * smooth(-.345, -.440, z), 0, 1)
    return np.clip(np.interp(z, [-1.05, -.65, -.45, -.15, .20, .50, .75], [1., .88, .56, .34, .26, .18, .03]) + .50 * smooth(.46, .20, y) * smooth(-.05, -.30, z) + .24 * smooth(.40, .08, y) * smooth(-.05, .1, z), 0, 1)
borrow('def m_body', 'def arch_('); borrow('def m_dust', 'MK = [m_body')
m_brow = lambda A, N, q, P: (br_(A), ag('#f6ecff', '#ead6f4'), .06)
MK = [m_body, m_dust, K.m_head(ag('#8f4f9a', '#7a46a8'), (0, -.02, ag(.22, .27)), (.055, .080, .17), .7), K.m_head(ag('#4a2054', '#331150'), tuple(EA), (.092, .060, .09), .4), m_earin, m_earedge, m_eartip, K.m_head(ag('#e0b4dc', '#a06cc8'), (0, -.032, ag(.315, .385)), (.064, .058, .080), ag(.72, .62)), m_brow,
      brush('#12051f', [K.hit(h(0, y, z), V(1, -.10, k_), .25)[0] for y, z, k_ in (((-.076, .312, .9), (-.079, .285, .35), (-.082, .245, .05), (-.075, .210, .0), (-.060, .182, .0)) if AGE == 1 else ((-.070, .385, .9), (-.074, .355, .35), (-.077, .310, .05), (-.072, .260, .0), (-.056, .212, .0)))], .0028, (.8, 1., 1., .9, .6, .2), dry=0.)]
K.coat('#2a1050', '#2a1050', '#45207a', 'slick', .05, .5, bellyw=.50, marks=MK, nose=None, mouthc=ag('#8a4c90', '#5c3288'), tone=.10, gap=.10, rough=.78)
borrow('base_hard = K._hard', 'from wonder import wonder', ('u_ = P[z][:, 0]; S =', 'u_ = P[z][:, 0] * US; S ='), ('(v_ - .405) * GH)', '(v_ - .405) * .96)'), ('v_ * GH * 7.5', 'v_ * .96 * 7.5'), ('np.c_[u_, v_ * GH, 0', 'np.c_[u_, v_ * .96, 0'), ('/ .74, 0, 1) ** .85', '/ ML, 0, 1) ** .85'), ('.60 + .55 * smooth(.0, .55, tt)', '.80 + .30 * smooth(.0, .60, tt)'), ('> .0105; hc_', '> .0040; hc_'), ('np.clip(l_ - .22, 0, None) / .20', 'np.clip(l_ - %s, 0, None) / %s' % ag(('.03', '.05'), ('.08', '.10'))), ("for nm in ('pelt', 'peltb', 'pelts'):", "for nm in ('pelt', 'peltb', 'pelts', 'peltw'):"))
from wonder import wonder
wonder(K, sky='land', window=['sky'], colors=['#3a2490', '#ff86c0', '#fff0c4'], heart=tuple(float(q) for q in G0), ends=[('fog', .45, .99)] + ag([], [('mane', .55, .99)]), into='mist', power=tuple(float(q) for q in G0), reach=ag(.045, .11), flow=[('fog', .30)] + ag([], ['mane', ('beam', .10)]), trace='light')
