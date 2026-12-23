"""The young ones of NAPESTRY: Naplet (stage 1) and Napirro (stage 2). One body plan, AGE says which.

The mark that goes through all three: glowing calf stripes on night velvet, and a ring of breath at the end of the nose.
Naplet: real tapir calves wear stripes and spots until they are half a year old. Hers are stripes of light, and the spots are small stars. She is all night still, there
is no cloud on her but the tail, one round puff. She has just blown her very first ring, no bigger than a bun, and is squinting at it.
Napirro: the change has begun at the wrong end. The front is night, the back is already cream-coloured down with the last baby stripes in violet, and the border runs as it
likes. The trunk is long enough to breathe dreams with, but he sneezes: the rings come out crooked, and one of them has landed on his ear.
Power: Naplet, the one small ring at her nose. Napirro, the flower at the tip of his trunk."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit, forge, math
from forge import _prim as kit_prim, _fieldn as forge_fieldn
from numba import njit, prange
from scipy.ndimage import gaussian_filter1d
pi = np.pi; AGE = int(os.environ.get('AGE', 1)); ag = lambda a, c: (a, c)[AGE - 1]
G_ = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'magic_04.py')).read()   # the grown one: her young borrow her tools
def borrow(a, z, *swap):
    i = G_.index(a); s = G_[i:G_.index(z, i)]
    for p, q in swap: assert p in s, p; s = s.replace(p, q)
    exec(compile(s, 'magic_04:' + a[:20], 'exec'), globals())
borrow('# Which muscles matter', "GLOW = '#c98be0'")
K = Beast(f'magic_04_s{AGE}'); b = K.b; B = b.bone; H = K.H = ag(.80, .86)
borrow("K.pal('dream'", '# ------------------------------------------------------------------ skeleton'); K.pal('stard', ['#ffe9b8', '#fffdf4'], glow=.9, rough=.7); K.pal('flufs', ['#b98be8', '#8a5ad0'], rough=.95)
# ------------------------------------------------------------------ skeleton
if AGE == 1:
    CHE, SPI, HIP = V(0, .495, .165), V(0, .505, -.030), V(0, .510, -.230); NK = [V(0, .530, .300), V(0, .600, .375), V(0, .655, .425)]; K.hc = hc = V(0, .735, .490)
    F = [V(.104, .455, .235), V(.122, .325, .200), V(.112, .190, .232), V(.114, .068, .232)]; R_ = [V(.096, .480, -.240), V(.146, .335, -.190), V(.130, .205, -.300), V(.128, .066, -.275)]
    TL = [V(0, .575, -.385), V(0, .610, -.435), V(0, .640, -.460)]; TK = [V(0, -.035, .340), V(0, -.080, .410), V(0, -.112, .485), V(0, -.105, .555), V(0, -.062, .605), V(0, -.005, .622), V(0, .045, .610)]; RT = [.100, .084, .071, .061, .053, .048, .046]
else:
    CHE, SPI, HIP = V(0, .800, .260), V(0, .815, -.040), V(0, .835, -.350); NK = [V(0, .850, .470), V(0, .955, .615), V(0, 1.050, .715)]; K.hc = hc = V(0, 1.125, .815)
    F = [V(.146, .720, .345), V(.170, .515, .300), V(.156, .290, .338), V(.156, .096, .338)]; R_ = [V(.130, .775, -.370), V(.202, .550, -.310), V(.180, .320, -.460), V(.172, .086, -.430)]
    TL = [V(0, .950, -.640), V(0, 1.030, -.800), V(0, 1.150, -.850)]; TK = [V(0, -.025, .400), V(0, -.090, .520), V(0, -.120, .650), V(0, -.085, .770), V(0, .000, .850), V(0, .105, .875), V(0, .195, .845)]; RT = [.098, .083, .073, .064, .056, .050, .046]
h = K.h
B('root', None, [0, 0, 0]); B('hips', 'root', HIP); B('spine', 'hips', SPI); B('chest', 'spine', CHE); B('neck', 'chest', NK[0]); B('neck1', 'neck', NK[1]); B('head', 'neck1', h(0, -.06, -.12)); B('jaw', 'head', h(0, -.10, .02))
for i in range(6): B(f'trunk{i}', f'trunk{i-1}' if i else 'head', h(*TK[i]))
B('tail0', 'hips', TL[0]); B('tail1', 'tail0', TL[1])
for n, par_, P in (('f', 'chest', F), ('b', 'hips', R_)):
    for i, c in enumerate('abcd'): K.pair(n + c, par_ if i == 0 else n + 'abcd'[i - 1], P[i])
K.pair('ear', 'head', h(.130, .125, -.090)); K.fr, K.bk, K.S, K.L, K.nk, K.nb, K.tail = F, R_, ag(.56, .92), ag(.26, .36), NK, NK[0], TL
PUFF = []; rc_ = np.random.default_rng(11); ZC = -.205
borrow('def puff(bone, c, r', 'BIGC = ['); borrow('def toe(bone', 'x, y, z = F[3]; b.ell(')
# ------------------------------------------------------------------ body: a bun on four stumps, or a barrel that has started to rise behind
if AGE == 1:
    b.ell('chest', [0, .470, .145], [.158, .158, .185], .08); b.ell('chest', [0, .440, .235], [.118, .124, .105], .07); b.ell('spine', [0, .455, -.040], [.170, .165, .205], .08); b.ell('hips', [0, .485, -.215], [.158, .160, .165], .08); b.ell('hips', [.080, .455, -.225], [.090, .125, .110], .06)
    lr = dict(fa=(.076, .060), fb=(.056, .043), fc=(.043, .044), ba=(.094, .066), bb=(.060, .044), bc=(.044, .046)); nr = [.140, .116, .106, .104]
else:
    b.ell('chest', [0, .770, .225], [.200, .235, .275], .10, rot(-8)); b.ell('chest', [0, .715, .370], [.145, .180, .155], .08); b.cap('spine', [0, .775, .13], [0, .790, -.17], .222, .226, .11); b.ell('chest', [.125, .735, .305], [.088, .195, .120], .06, rot(-20, 0, 8))
    lr = dict(fa=(.082, .066), fb=(.062, .046), fc=(.043, .042)); nr = [.190, .156, .134, .130]
b.slab('neck', NK[0] + V(0, -.02, -.06), NK[1], nr[0], nr[1], V(1, 0, 0), .84, .09); b.slab('neck1', NK[1], NK[2], nr[1], nr[2], V(1, 0, 0), .86, .08); b.slab('neck1', NK[2], h(0, -.02, -.06), nr[2], nr[3], V(1, 0, 0), .90, .08)
for n, P in (('f', F), ('b', R_))[:ag(2, 1)]:
    for i, c in enumerate('abc'): r0, r1 = lr[n + c]; b.cap(n + c + 'R', P[i], P[i + 1], r0, r1, .040 if i == 0 else .022)
    d = P[1] - P[0]; b.ell(n + 'aR', lerp(P[0], P[1], .42) + V(.004, .01, 0), [lr[n + 'a'][0] * .98, np.linalg.norm(d) * .58, lr[n + 'a'][0] * 1.22], .045, align(d)); d = P[2] - P[1]; b.ell(n + 'bR', lerp(P[1], P[2], .26) + V(.003, 0, -.003), [lr[n + 'b'][0] * .96, np.linalg.norm(d) * .40, lr[n + 'b'][0] * 1.16], .030, align(d))
b.ell('fcR', F[2] + V(0, 0, .008), V(1.07, 1.10, 1.08) * lr['fc'][0] + .004, .022)
if AGE == 2:   # behind the ring that is not there yet: a young cloud, few heads, still low
    BIGC = [((0, .825, -.370), (.236, .226, .270)), ((0, 1.000, -.350), (.165, .165, .185)), ((.135, .900, -.420), (.150, .160, .180)), ((0, .930, -.575), (.155, .155, .150))]
    for c, q in BIGC: puff('hips', c, q, .06)
    for i, a in enumerate((8, 38, 70, 100, 134, 168)): s9, c9 = np.sin(np.radians(a)), np.cos(np.radians(a)); puff('spine', (.186 * s9, .785 + .200 * c9, -.170 - .050 * (i % 2)), (.080, .058, .074, .056, .076, .060)[i], .040)
    HEADS = []
    for _ in range(700):
        c, q = BIGC[int(rc_.integers(len(BIGC)))]; d = unit(rc_.normal(size=3) * V(1, .8, 1) + V(0, .7, -.15)); p = V(*c) + d * V(*q) * .93; p[0] = abs(p[0]); rr = rc_.choice([.105, .080, .058, .042], p=[.15, .25, .35, .25])
        if p[0] < rr * .75: p[0] = 0.
        if p[2] > -.23 or p[1] < .84 or any(np.sqrt((((p - V(*c2)) / V(*q2)) ** 2).sum()) < .80 for c2, q2 in BIGC) or any(np.linalg.norm(p - h_) < .66 * (rr + r2) for h_, r2 in HEADS): continue
        HEADS.append((p, rr)); puff('hips' if p[2] < -.30 else 'spine', p, (rr * 1.05, rr * .90, rr * 1.05), .026)
        if len(HEADS) >= 24: break
    TLC = catmull([V(0, .930, -.660), V(0, .965, -.780), V(0, 1.050, -.860), V(0, 1.150, -.865), V(0, 1.195, -.800), V(0, 1.170, -.745)], 22); tr9 = np.interp(np.linspace(0, 1, 22), [0, .3, .6, .85, 1], [.092, .068, .042, .024, .012])
    for i in range(21): b.cap('tail0' if i < 10 else 'tail1', TLC[i], TLC[i + 1], tr9[i], tr9[i + 1], .026)
    for i in range(2, 20, 4): puff('tail0' if i < 10 else 'tail1', TLC[i] + V(abs(np.sin(i * 2.1)) * .5, .4, .1) * tr9[i], tr9[i] * .70, .016)
    LGC = catmull([R_[0] + V(.04, -.07, 0), R_[1], lerp(R_[1], R_[2], .55), R_[2], lerp(R_[2], R_[3], .6), R_[3]], 20); lr9 = np.interp(np.linspace(0, 1, 20), [0, .3, .55, .8, 1], [.122, .090, .064, .052, .055]); lb = lambda i: 'baR' if i < 5 else 'bbR' if i < 12 else 'bcR'
    for i in range(19): b.cap(lb(i), LGC[i], LGC[i + 1], lr9[i], lr9[i + 1], .024)
    for i in (2, 6, 11): puff(lb(i), LGC[i] + V(np.sin(i * 1.9), .25, np.cos(i * 1.9)) * lr9[i] * .42, lr9[i] * .68, .028)
    x, y, z = R_[3]
    for dx, dz, q in ((0, .006, (.074, .058, .080)), (-.045, .062, .043), (.008, .076, .045), (.050, .050, .042), (.036, -.030, .044)): puff('bdR', (x + dx, .052 if np.ndim(q) else .042, z + dz), q, .018)
else:
    for c, r in ((TL[0], .050), (TL[1], .058), (TL[1] + V(.034, -.012, .004), .040), (TL[2], .042), (TL[1] + V(0, -.034, -.016), .040)): puff('tail0' if r > .045 else 'tail1', tuple(c), r, .020)
for bone, P in (('fdR', F[3]), ('bdR', R_[3]))[:ag(2, 1)]:
    x, y, z = P; k9 = ag(.74, .80); b.ell(bone, [x, .060 * k9, z + .018 * k9], V(.076, .062, .086) * k9, .024); [toe(bone, (x + dx * k9, .040 * k9, z + dz * k9), yw, s9 * k9) for dx, dz, yw, s9 in ((0, .088, 0, 1.08), (-.054, .058, -30, .92), (.056, .056, 32, .92), (.082, -.014, 68, .70))[:4 if bone[0] == 'f' else 3]]

# ------------------------------------------------------------------ head: more forehead than nose
c_, e_ = K._c, K._e; K.nz = .80; MZ = ag(.310, .400)
e_('head', ag((0, .040, -.045), (0, .035, -.050)), ag((.206, .206, .215), (.190, .202, .222)), .08); e_('head', (0, ag(.095, .110), .055), ag((.115, .105, .150), (.102, .108, .175)), .08); c_('head', (0, .015, .08), (0, ag(-.030, -.018), MZ), ag(.142, .146), ag(.104, .102), .08); e_('head', (.100, -.060, .010), ag((.092, .132, .150), (.082, .140, .155)), .07); c_('head', (.106, -.050, .130), (.058, -.072, MZ - .10), .036, .024, .07)
NT = 60; TP = catmull([h(*q) for q in TK], NT); TR = np.interp(np.linspace(0, 1, NT), np.linspace(0, 1, 7), RT) * H; TT = unit3(np.gradient(TP, axis=0)); tb = lambda i: f'trunk{int(min(5, i / (NT - 1) * 6))}'
borrow('for i in range(0, NT - 1, 2): j = min', "c_('jaw'", ('(6, 9, 13, 16, 21, 25, 31, 36, 42)', ag('(9, 15, 22, 30, 39)', '(7, 11, 16, 21, 27, 34, 42)')), ('.0105]', ag('.0080]', '.0090]')))
c_('jaw', (0, -.158, .02), (0, -.156, MZ - .110), .098, .054, .08); e_('jaw', (0, -.154, MZ - .060), (.044, .026, .044), .035); K.mouth(-.126, .14, MZ - .02, .0010, .2, 3.); b.p.pop(); K.nos = []
b.cap('head', h(.120, .115, -.085), h(.140, .160, -.095), .062 * H, .048 * H, .035); borrow('def ear(P, prof', 'EAR = ear(')
EAR = ear([(.122, .118, -.085), (.164, .200, -.092), (.210, .292, -.102), (.246, .372, -.118), (.264, .428, -.140)], ([0, .14, .40, .66, .86, 1], [.55, .76, 1., .94, .62, .10]), ag(.128, .116), (.36, .02, 1.), flat=.40, wall=.018)
# eyes: wide awake long after bedtime
EA, EL, EZ, ET_ = ag(V(.158, .030, .142), V(.152, .040, .150)), ag((.78, .05, .62), (.80, .05, .60)), ag(.106, .092), 5.
borrow('ed = unit(V(*EL))', "b.slab('head', pf - ed * .012")
b.slab('head', pf - ed * .012 * H, pf + ed * .20 * H, 1.30 * ez, 1.30 * ez, ev, ag(.92, .84), .026 * H, -1); b.ell('head', pf - ed * .044 * H, [1.38 * ez, 1.20 * ez, .050 * H], .005 * H, np.stack([eu, ev, ed], 1))
ALM = ag([(-1.02, -.12), (-.74, .38), (-.10, .72), (.52, .68), (1.02, .22), (.88, -.28), (.36, -.62), (-.22, -.66), (-.78, -.46)], [(-1.06, -.16), (-.74, .28), (-.10, .56), (.54, .50), (1.06, .10), (.88, -.32), (.36, -.60), (-.22, -.63), (-.80, -.47)])
BALL = lambda x, y: (-.042 + .050 * np.sqrt(np.clip(1 - (x / 1.38) ** 2 - (y / 1.20) ** 2, .02, 1))) * H
borrow('on_eye = lambda x, y', 'for pts, off, rad in'); borrow('for pts, off, rad in', 'K.decal(tuple(EA)', ('[(-1.0, .54), (-.52, .80), (.05, .92), (.60, .80), (1.08, .42)]', ag('[(-1.0, .66), (-.52, 1.00), (.05, 1.14), (.60, 1.00), (1.08, .56)]', '[(-1.0, .60), (-.52, .92), (.05, 1.04), (.60, .92), (1.08, .50)]')), ('[.0030, .0080, .0115, .0120, .0110, .0080, .0030]', ag('[.0020, .0050, .0070, .0074, .0070, .0050, .0020]', '[.0024, .0062, .0088, .0092, .0086, .0062, .0024]')))
borrow('K.decal(tuple(EA)', 'K.freeze()', ('iris=(.0, -.08, .62)', ag('iris=(.0, .0, .84)', 'iris=(.0, -.03, .74)')))
K.freeze(); borrow('# ------------------------------------------------------------------ softer skin, and tools', '# ------------------------------------------------------------------ lids and ear rims', ("'fluf', 'flufe')", "'fluf', 'flufe', 'flufs', 'stard')"))
borrow('# ------------------------------------------------------------------ lids and ear rims', '# ------------------------------------------------------------------ the flower at the tip', ('np.arctan2((y_ + .10) / .52, x_ / 1.14)', 'np.arctan2((y_ - .03) / .68, x_ / 1.10)'), ('eu * 1.62 * np.cos(an) + ev * 1.16 * np.sin(an)', 'eu * 1.42 * np.cos(an) + ev * 1.28 * np.sin(an)'),
    ('(.0100 + .0085 * upl)', '(.0075 + .0045 * upl)'), ('(.0085 + .0110 * upl)', '(.0060 + .0062 * upl)'), ('((.84, .62), (1.0, .85))', ag('((1.0, .60),)', '((.86, .55), (1.0, .75))')), ('(.0150 - .0040 * (1 - np.abs(tm)))', '(.0128 - .0034 * (1 - np.abs(tm)))'))
# ------------------------------------------------------------------ the nose that will be a flower, and the first rings
borrow('def lathe(', 'for i in range(6): a = (i + .5) * pi / 3; q = Rt', ('.043 + .092 * s ** 2.2', ag('.0355 + .026 * s ** 2.2', '.0385 + .050 * s ** 2.2')), ('-.035 + .150 * s - .030 * s ** 6', ag('-.022 + .058 * s - .014 * s ** 6', '-.030 + .092 * s - .020 * s ** 6')), ('(.004, .030, 1., 0.)', ag('(.004, .004, 1., 0.)', '(.004, .016, 1., 0.)')), ('THR = TIP + tx * .085', ag('THR = TIP + tx * .034', 'THR = TIP + tx * .056')))
WOB = ag(.045, .115)
borrow('def dreamring(', 'RC0 = V(0, 1.00', ('M = V(*c) + rd * R', 'M = V(*c) + rd * (R * (1 + WOB * np.sin(3 * a + 1. + seed)))[:, None]'), ('rd * (R + o * np.cos(p_))[:, None]', 'rd * (R * (1 + WOB * np.sin(3 * a + 1. + seed)) + o * np.cos(p_))[:, None]'))
if AGE == 1: C1 = THR + tx * .095 + V(0, .010, .010); dreamring(C1, unit(tx + V(.10, .15, .35)), .070, .0105, 'ring1', 'trunk5', 56, .7, 2, 4)
else:
    dreamring(THR + tx * .080, unit(tx + V(.12, 0, .10)), .074, .0110, 'ring1', 'trunk5', 56, .7, 2, 4); dreamring(THR + tx * .33 + V(0, .015, -.045), unit(tx + V(-.2, .1, -.55)), .135, .0165, 'ring2', 'chest', 80, 2.1, 2, 5)
    q9 = 13; dreamring(EC_[q9] * V(-1, 1, 1), ET3[q9] * V(-1, 1, 1) + V(-.10, 0, .22), ER_[q9] * 1.16, .0110, 'ring3', 'earL', 64, 3.3, 2, 4)
# ------------------------------------------------------------------ pose
borrow('BN = lambda:', "turn('hips', 0);")
if AGE == 1:
    turn('hips', 0); turn('spine', 0, 3); turn('chest', 1, 6); stand('b', 'R', -7, .4); stand('b', 'L', 8, .4); stand('f', 'R', 9, 0); stand('f', 'L', -9, 0)
    turn('neck', 5, 12); turn('neck1', 7, 19); turn('head', 6, 25, -11); turn('jaw', 4, 25, -11)
else:
    turn('hips', 0); turn('spine', 0, 3); turn('chest', 2, 6); stand('b', 'R', -8, .4); stand('b', 'L', 7, .4); stand('f', 'R', 12, 0); stand('f', 'L', 4, 0)
    turn('neck', 8, 11); turn('neck1', 13, 18); turn('head', 14, 24, -5); turn('jaw', 8, 24, -5)
for i in range(6): put(f'trunk{i}', world('head'))
put('earR', world('head') @ rot(0, 8, 0)); put('earL', world('head') @ rot(*ag((6, 24, 16), (-4, 14, 6))))

# ------------------------------------------------------------------ colour
borrow('# ------------------------------------------------------------------ colour: the night', '# the stripes and dots of the calf coat', ('smooth(-.255, -.30, A[:, 2])', ag('0 * A[:, 2]', 'smooth(ZC - .01, ZC - .05, A[:, 2] + .030 * np.sin(A[:, 1] * 21.) + .020 * np.sin(A[:, 0] * 34.))')))
borrow('DP, DR = [], []', 'CC = catmull(')
CC = catmull(ag([V(0, .505, -.345), V(0, .470, -.12), V(0, .470, .12), V(0, .530, .285), V(0, .615, .385), V(0, .665, .430)], [V(0, .840, -.560), V(0, .800, -.30), V(0, .775, .00), V(0, .775, .30), V(0, .870, .500), V(0, 1.020, .690)]), 200); CT = unit3(np.gradient(CC, axis=0)); CS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(CC, axis=0), axis=1))]
SC, SR = [], []
def star(p, n, r, a0):
    """A small soft star that lies in the coat."""
    u = unit(np.cross(n, V(.13, 1, .07))); w = np.cross(n, u); a = np.arange(20) / 20 * 2 * pi; q = .5 + .5 * np.cos(5 * a); rr = r * (.46 + .54 * q ** 1.6); O = [np.array([p + (u * np.cos(x + a0) + w * np.sin(x + a0)) * k * s for x, s in zip(a, rr)]) for k in (.5, 1.)]; Q = onskin(np.vstack([[p], *O])); Nq = grads(K.base, Q); Q = Q + Nq * np.r_[.0125, np.full(20, .0112), np.full(20, .0070)][:, None]
    f = [[0, 1 + j, 1 + (j + 1) % 20] for j in range(20)] + [q for j in range(20) for q in ([1 + j, 21 + j, 1 + (j + 1) % 20], [1 + (j + 1) % 20, 21 + j, 21 + (j + 1) % 20])]; mesh(Q, f, np.r_[1., np.full(20, .7), np.zeros(20)], .5, 'stard', 'chest', True, lambda m: n); SC.append(p); SR.append(r)
rs = np.random.default_rng(8); ray = lambda s, a: (lambda j: (K.hit(CC[j], np.cross(CT[j], V(1, 0, 0)) * np.cos(np.radians(a)) + V(1, 0, 0) * np.sin(np.radians(a)), .7), CT[j]))(min(199, int(np.searchsorted(CS, s))))
if AGE == 1:   # stripe, stars, stripe, stars: as on every tapir calf
    for r_, a in enumerate((20, 47, 73, 99)):
        end = CS[-1] - (.00, .05, .12, .30)[r_]
        if r_ % 2 == 0:
            for i, s in enumerate(np.arange(.05, end, .082)): (p, n), t_ = ray(s, a); dash(p, t_, .046, .0078)
        else:
            for i, s in enumerate(np.arange(.07, end, .092)): (p, n), t_ = ray(s, a + rs.uniform(-4, 4)); star(p, n, (.0225, .0165, .0195)[i % 3], rs.uniform(0, 1.2))
    for o, d, r in ((h(0, -.05, .02), (.86, -.42, .02), .0150), (h(0, -.06, .10), (.80, -.62, .20), .0110), (h(0, .10, .02), (.45, 1., .30), .0130), (h(0, .10, -.06), (.62, 1., -.35), .0165)): p, n = K.hit(o, unit(V(*d)), .4); star(p, n, r, rs.uniform(0, 1.2))
else:
    for r_, a in enumerate((22, 50, 78, 104)):
        for i, s in enumerate(np.arange((.16, .24, .20, .34)[r_], CS[-1] - (.02, .05, .16, .32)[r_], .085)):
            (p, n), t_ = ray(s, a); dash(p, t_, .048 if (i + r_) % 4 else 0, .0092 if (i + r_) % 4 else .0110)
for i in range(ag(12, 8), 54, ag(9, 6)): up_ = np.cross(TT[i], V(1, 0, 0)); dash(TP[i] + (up_ * np.cos(np.radians(50)) + V(1, 0, 0) * np.sin(np.radians(50))) * TR[i], TT[i], ag(.014, .018), .0056 - .0022 * i / 57)
for P in (F, R_)[:ag(2, 1)]:
    for t, y_ in ((.35, 0), (.75, 30)):
        c = lerp(P[1], P[2], t)
        for a in range(0, 360, 72): d = V(np.sin(np.radians(a + y_)), 0, np.cos(np.radians(a + y_))); p = K.hit(c, d, .3)[0]; dash(p, V(0, 1, 0), .018, .0052)
borrow('DP, DR = np.array(DP)', '# ------------------------------------------------------------------ the coat: velvet', ("smooth(.02, .62, z)", ag("smooth(-.35, .30, z)", "smooth(.00, .45, z)")))
# ------------------------------------------------------------------ the coat
from fairykit import pelt
borrow('TPT, EAT = cKDTree(TP)', 'def long_(P, N)', ('smooth(.74, .60, P[:, 1]) * (P[:, 2] < .75)', ag('smooth(.37, .29, P[:, 1]) * (P[:, 2] < .42)', 'smooth(.56, .45, P[:, 1]) * (P[:, 2] < .62)')), ('(x / 1.52, (y + .02) / 1.14)', '(x / 1.34, (y - .02) / 1.20)'), ('axis=1) < .062)', ag('axis=1) < .044)', 'axis=1) < .050)')), ('(P[:, 1] > .105)', ag('(P[:, 1] > .082)', '(P[:, 1] > .090)')))
ST = cKDTree(np.array(SC) if SC else np.array([[9., 9, 9]])); SR = np.array(SR if SR else [.01]); keep0 = keep; keep = lambda P, N: keep0(P, N) & (lambda d, j: d > SR[j] * .60)(*ST.query(P))
def long_(P, N): tr, hd_, lg, j = parts_(P); return (ag(.046, .052) * (1 - lg) + ag(.026, .030) * lg) * (1 - hd_) + (lerp(ag(.022, .023), ag(.040, .040), smooth(.12, .42, np.linalg.norm(P - h(0, -.06, .36), axis=1))) * (1 - tr) + ag(.017, .021) * tr) * hd_
def gap_(P, N): tr, hd_, lg, j = parts_(P); d, k = dT.query(P); return np.where(d < DR[k] * 1.1, .0086, (ag(.0150, .0185) * (1 - lg) + ag(.0115, .0145) * lg) * (1 - hd_) + (ag(.0112, .0122) * (1 - tr) + ag(.0088, .0112) * tr) * hd_)
borrow('def tone_(P, N)', 'bn_ = lambda'); bn_ = lambda P, N: np.where(P[:, 2] > ag(.42, .68), 'head', 'chest'); hi_ = V(.34, hc[1] + .30, TP[:, 2].max() + .08)
pelt(K, (0, .075, ag(-.42, -.30)), hi_, keep, flow, long_, gap_, bn_, tone_, lift=ag(.17, .10), width=ag(.125, .145), sag=.04, sway=ag(.20, .14), n0=ag(300000, 380000), m=3)
if AGE == 1: pelt(K, (0, .50, -.58), (.16, .74, -.36), lambda P, N: incloud(P) > .30, lambda P, N: N * .3 + V(0, .5, -.6), lambda P, N: .034 + 0 * P[:, 0], .0105, lambda P, N: np.full(len(P), 'tail0'), lambda P, N: np.full(len(P), 'fluf'), lift=.55, width=.24, sag=0., sway=.6, n0=60000, m=3, name='fluf')
else:
    wind_ = lambda P: smooth(-.27, -.17, P[:, 2])[:, None]
    def ftone(P, N): d, k = dT.query(P); return np.where((d < DR[k] * 1.6) & (P[:, 2] < ZC), 'flufs', np.where((P[:, 2] < -.62) & (P[:, 1] > .85), 'flufe', 'fluf'))
    pelt(K, (0, .08, -1.0), (.42, 1.40, -.08), lambda P, N: incloud(P) > .30, lambda P, N: (V(0, .10, -1.) + N * .4) * (1 - wind_(P)) + V(0, .05, 1.) * wind_(P), lambda P, N: lerp(.036, .072, smooth(.30, .95, P[:, 1])), lambda P, N: lerp(.0165, .0225, smooth(.30, .85, P[:, 1])), lambda P, N: np.where(P[:, 2] > -.3, 'spine', 'hips'), ftone, lift=.40, width=.24, sag=-.03, sway=.45, n0=220000, m=3, name='fluf')
NODASH = [1.]
borrow('def m_dusk(A, N, q, P)', 'K.coat(', ('smooth(.42, -.16, A[:, 2]', ag('0 * smooth(.42, -.16, A[:, 2]', 'smooth(.28, -.10, A[:, 2]')), ('smooth(.12, -.14, A[:, 2])', 'smooth(.06, -.14, A[:, 2])'))
K.coat(*ag(('#1d1760', '#30268c', '#4a3aa6'), ('#19144f', '#271f7a', '#3e2e98')), 'fur', .010, .30, bellyw=.40, marks=MK, nose=None, mouthc='#100e38', tone=.12, gap=.20, rough=.86)
borrow('base_hard = K._hard', 'base_skin = K._skin', ('smooth(.30, 1.55, P[z][:, 1])', ag('smooth(.52, .68, P[z][:, 1])', 'smooth(.20, 1.12, P[z][:, 1])'))); hard0 = hard
def hard(k, P, sv, N, ed_):
    c, hm, r, e = hard0(k, P, sv, N, ed_)
    if k != 8: return c, hm, r, e
    i = np.floor(sv / 2 + 1e-4).astype(int); t = np.clip(sv - 2 * i, 0, 1); z = i == K.pi['stard']
    if z.any(): c[z] = mix(hexc('#ffd98c'), hexc('#fffdf2'), smooth(0, .7, t[z])); e[z] = c[z] * lerp(.55, .95, t[z])[:, None]
    z = i == K.pi['flufs']
    if z.any(): c[z] = mix(hexc('#6a3cc0'), hexc('#b78cf0'), t[z]); e[z] = c[z] * .25; r[z] = .95
    return c, hm, r, e
K._hard = hard
borrow('base_skin = K._skin', 'from wonder import wonder', ('smooth(.35, 1.55, P[on][:, 1])', ag('smooth(.52, .68, P[on][:, 1])', 'smooth(.20, 1.12, P[on][:, 1])')), ('np.abs(A[on][:, 2] + .12)', 'np.abs(A[on][:, 2] + .16)'), ('((A[:, 2] + .05) / .13)', '((A[:, 2] + .15) / .10)'), ('(ringl * .20)', ag('(ringl * 0.)', '(ringl * .10)')), ('np.clip(l_ - .10, 0, None) / .22', ag('np.clip(l_ - .04, 0, None) / .10', 'np.clip(l_ - .07, 0, None) / .16')))
from wonder import wonder
POW = C1 if AGE == 1 else THR0
wonder(K, colors=['#241f74', '#ff9fc4', '#fff0c4'], trace='stars', power=tuple(float(q) for q in POW), reach=ag(.085, .13), flow=['dream'], **ag({}, dict(ends=[('flufe', .25, 1.10)], into='bubbles')))
