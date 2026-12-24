"""FIRE 5, the young ones of Salabrasa. AGE 1: SALABIT, a wriggly black newt, all head, eyes and round toes. AGE 2: SALABRIN, longer than it can manage (fire_05_s2.py runs this file with AGE = 2).
Power: two gills like matchsticks just lit; when it holds its breath they flare up higher than the creature is long. Later: the stream on its back runs hot from nape to tail and swings over into the open ring, where the first sun is being born.
MARK       The tail that keeps a fire: a small hook round one ember; an open ring with a flame in it; the closed ring round the sun in Salabrasa. And the lemon spots: three, then two loose rows, then they fly.
SHAPE      A flat river stone of a head on a short sausage. Then a long ribbon on short legs whose back half is still on its way.
COLOUR     Midnight blue, honey amber, lava orange, lemon.
A newt's own mouth: long, flat, shut. The warmth is in the eyes and in the head that tips to one side."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
AGE = globals().get('AGE', 1); A_ = lambda one, two: one if AGE == 1 else two
os.environ['STAGE'] = str(AGE)
import plans; from firekit import *
plans.STAGE = 3      # the shapes below are already those of a child
GLOW = '#ffb03c'; ID = f'fire_05_s{AGE}'; PI = np.pi; PAINT = {}
class Newt(Beast):
    def _skin(s, P, N): return paint(P, N)
K = Newt(ID); b = K.b; B = b.bone; K.shade = (.46, .50, .74); K.alive = .10
# ============================================================ body: one line from the tip of the tail to the nape
H = K.H = A_(.62, .52); HC = K.hc = A_(V(0, .285, .345), V(0, .50, .98)); h = K.h; c, e = K._c, K._e; K.nz = .43; K.nos = [(.050, .046, .432)]
TAIL = A_([V(0, .150, -.24), V(0, .118, -.40), V(0, .098, -.56), V(0, .130, -.72), V(0, .245, -.815), V(0, .375, -.785), V(0, .425, -.680), V(0, .375, -.600), V(0, .310, -.625)],
          [V(0, .245, -.60), V(0, .205, -.92), V(0, .140, -1.26), V(0, .115, -1.62), V(0, .190, -1.96), V(0, .420, -2.16), V(0, .680, -2.12), V(0, .800, -1.90), V(0, .720, -1.69)])
TRUNK = A_([V(0, .165, -.12), V(0, .170, .02), V(0, .185, .15), V(0, .225, .25)], [V(0, .270, -.36), V(0, .285, -.06), V(0, .295, .24), V(0, .330, .50), V(0, .400, .72), V(0, .465, .86)])
NT, NB = A_((52, 26), (80, 46)); LINE = catmull(TAIL, NT); CL = np.vstack([LINE[::-1], catmull([TAIL[0]] + TRUNK, NB + 1)[1:]]); n9 = len(CL)
CR = np.concatenate([np.interp(np.linspace(0, 1, NT), [0, .15, .35, .6, .8, 1], A_([.108, .082, .062, .046, .034, .012], [.118, .098, .078, .058, .042, .012]))[::-1], np.interp(np.linspace(0, 1, NB), [0, .3, .6, .85, 1], A_([.112, .132, .136, .126, .112], [.122, .130, .140, .124, .108]))])
CT_ = unit3(np.gradient(CL, axis=0)); DN = np.c_[0 * CT_[:, 0], -CT_[:, 2], CT_[:, 1]]; CS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(CL, axis=0), axis=1))]; CTREE = cKDTree(CL)
z_ = A_((-.22, -.08, .06, .20), (-.56, -.22, .16, .56)); at = lambda z: np.array([np.interp(z, CL[NT:, 2], CL[NT:, k]) for k in range(3)])
B('root', None, [0, 0, 0]); B('hips', 'root', TAIL[0]); B('spine', 'hips', at(z_[1])); B('chest', 'spine', at(z_[2])); B('neck', 'chest', at(z_[3])); B('head', 'neck', HC + V(0, -.04, -.17) * H / .62); B('jaw', 'head', HC + V(0, -.06, .02) * H / .62)
q = 'hips'; TJ = [int(k) for k in np.linspace(5, NT - 8, A_(6, 8))]
for i, k in enumerate(TJ): B(f'tail{i}', q, LINE[k]); q = f'tail{i}'
def bone_at(i):      # index along CL
    if i < NT: k = NT - 1 - i; j = int(np.searchsorted(TJ, k, side='right')) - 1; return 'hips' if j < 0 else f'tail{j}'
    z = CL[i][2]; return 'hips' if z < z_[1] else 'spine' if z < z_[2] else 'chest' if z < z_[3] else 'neck'
for i in range(n9 - 1): b.cap(bone_at(i), CL[i], CL[i + 1], CR[i], CR[i + 1], .012 if i < NT * .7 else .05)
if AGE == 1: b.ell('spine', V(0, .150, .03), V(.150, .125, .185), .06)      # a full little belly
else: b.ell('chest', V(0, .300, .30), V(.165, .150, .230), .08); b.ell('hips', V(0, .275, -.44), V(.150, .135, .190), .08)
TOES = []
def leg(n, par, pts, rad, toes, spread, fw, k=1.):
    P = [V(*q) for q in pts]; K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2]); b.cap(n + 'aR', P[0], P[1], rad[0], rad[1], .05); b.cap(n + 'bR', P[1], P[2], rad[1], rad[2], .025); c_ = V(P[2][0], .030 * k, P[2][2]) + fw * .020 * k; b.ell(n + 'cR', c_, V(.044, .028, .044) * k, .020)
    for i in range(toes): a = np.arctan2(fw[0], fw[2]) + (i - (toes - 1) / 2) * spread; d = V(np.sin(a), 0, np.cos(a)); L_ = (.074 + .012 * np.sin(PI * (i + .5) / toes)) * k; b.cap(n + 'cR', c_ + d * .025 * k, c_ + d * L_, .0150 * k, .0135 * k, .010); t = c_ + d * (L_ + .010 * k) - V(0, .006 * k, 0); b.ell(n + 'cR', t, V(.0235, .0205, .0235) * k, .008); TOES.append(t)
if AGE == 1: leg('f', 'chest', [(.095, .150, .135), (.178, .125, .165), (.205, .052, .215)], (.046, .037, .031), 4, .60, unit(V(.45, 0, 1))); leg('b', 'hips', [(.085, .140, -.175), (.176, .128, -.145), (.200, .052, -.180)], (.050, .040, .032), 5, .48, unit(V(.70, 0, 1)))
else: leg('f', 'chest', [(.110, .290, .360), (.262, .245, .400), (.300, .080, .505)], (.066, .050, .042), 4, .58, unit(V(.35, 0, 1)), 1.55); leg('b', 'hips', [(.100, .265, -.440), (.262, .250, -.360), (.300, .080, -.450)], (.072, .054, .044), 5, .47, unit(V(.55, 0, 1)), 1.60)
KN = A_(1., 1.55); K.nk = [at(z_[3]), HC]; K.nb = K.nk[0]; K.tail = TAIL
# ============================================================ head: a flat river stone, the eyes sit up on the corners
e('head', (0, .015, -.045), (.285, .165, .285), .09); e('head', (0, -.014, .205), (.236, .100, .235), .09); e('head', (.175, -.030, .060), (.130, .110, .220), .07); e('head', (0, .022, .350), (.112, .056, .100), .06); c('head', (0, .120, -.02), (0, .055, .370), .050, .036, .06); c('head', (.120, .120, .262), (.318, .150, -.010), .022, .030, .05); e('jaw', (0, -.114, .155), (.212, .054, .250), .045); e('jaw', (0, -.150, -.02), (.190, .080, .200), .08); e('jaw', (0, -.092, .292), (.180, .050, .150), .035)
if AGE == 1: e('head', (0, .075, -.050), (.262, .170, .262), .09)
else: c('head', (0, .11, -.20), (0, .100, .10), .10, .06, .08)
LX = [0, .06, .12, .18, .23, .270, .36]; LY = A_([-.078, -.078, -.079, -.079, -.077, -.081, -.092], [-.070, -.073, -.079, -.081, -.079, -.083, -.094]); lipy = lambda x: PchipInterpolator(LX, LY)(np.clip(np.abs(x), 0, .36))
for x_ in np.linspace(0, .256, 44): b.cut('jaw', h(x_, float(lipy(x_)), .40 - 2.6 * x_ ** 2), V(.012, A_(.0018, .0026) * (1 - .75 * (x_ / .262) ** 4), .17) * H, .0028 * H, rot(0, 0, np.degrees(np.arctan2(float(lipy(x_ + .01) - lipy(max(0, x_ - .01))), .02))))
b.cut('head', h(*K.nos[0]), V(.011, .008, .015) * H, .005 * H); K.my = lambda P: HC[1] + H * lipy(P[:, 0] / H); K.mz = (.02, .55)
EYES['newt'] = [(np.cos(a) * 1.0, np.sin(a) * (.84 if np.sin(a) > 0 else .90)) for a in np.linspace(PI, -PI, 12, endpoint=False)]
EA, EL, ES = A_(((.212, .105, .150), (.60, .16, .78), .118), ((.215, .112, .140), (.66, .12, .74), .100)); b.ell('head', h(*(V(*EA) - unit(V(*EL)) * .050)), [ES * H * 1.36] * 3, .05) if AGE == 2 else None; eyeball(K, 'newt', EA, EL, ES, 0, 1.16, hollow=A_((1.30, 1.12, .72), (1.24, 1.12, .74)), rim=A_((.0070, .0150), (.0125, .0260)), top='#d9480a', low='#ffd23c', pupil='#07060f', lash='#0a0a1c', slit=A_(.50, .44), tall=A_(.52, .46), iris=(-.04, -.02, .80), glow=1.)
if AGE == 2:      # the bed of the stream, from the nape down to the tail
    for i in range(12, n9 - 3): w = CR[i]; b.cut('spine', CL[i] - DN[i] * w * 1.02, [.010 + .13 * w, .15 * w, .05], .014, np.stack([V(1, 0, 0), -DN[i], CT_[i]], 1))
K.nline = catmull([at(z_[2]), at(z_[3]), HC], 40); K.bline = catmull([at(z_[3]), at(0), TAIL[1]], 40); K.freeze(); F = Fire(K); F.eyes(off=.0, glow=.55, calm=.35, glint=.40)
# ============================================================ colours of the added parts
def p_match(p, t, x, P, N): n = noise3(P, 40., 3) - .5; hot = smooth(.18, .62, t + .5 * n); c = mix(X_('#4a1210'), ramp(['#c22c0a', '#ff7a14', '#ffc84a'], np.clip(t + n * .4, 0, 1)), hot); return c, .0012 * n, np.full(len(t), .6), c * (hot * .75)[:, None]
def p_stick(p, t, x, P, N): c = mix(X_('#1b1c40'), X_('#7a2418'), smooth(.35, 1., t)); return c, 0 * t, np.full(len(t), .4), X_('#ff5a10') * (smooth(.70, 1., t) * .30)[:, None]
def p_gill(p, t, x, P, N): n = noise3(P, 22., 3); q = np.clip(t * 1.0 + .22 * (n - .5), 0, 1); c = ramp(['#3a1430', '#8a1e1c', '#dc420e', '#ff9426', '#ffd86a'], q); return c, -.002 * n, np.full(len(t), .45), c * lerp(.12, .55, smooth(.2, .9, t))[:, None]
def p_sun(p, t, x, P, N): n = noise3(P, 30., 3); c = ramp(['#fff3a8', '#ffe45a', '#ffc42a', '#ff8a18', '#f0500e'], np.clip(t * 1.05 - .10 + .30 * (n - .5), 0, 1)); return c, 0 * t, np.full(len(t), .4), c * .75
F.fn('match', p_match); F.fn('stick', p_stick); F.fn('gill', p_gill); F.fn('sun', p_sun)
# ============================================================ gills
def ball(o, r, pal, bone, mirror=False, ax=(0, 1, 0), sq=1.): a = unit(V(*ax)); K.hard2([o + a * r * sq * k for k in (-1., -.92, -.6, 0, .6, .92, 1.)], np.array([.05, .39, .80, 1., .80, .39, .05]) * r, pal, bone, mirror, n=12, seg=14)
if AGE == 1:      # two matchsticks, just lit
    d = unit(V(.86, .56, -.24)); p, n = K.hit(h(.10, .04, -.15), d, .5); K.pair('gill0', 'head', p - d * .01); K.hard2([p - d * .020, p + d * .010, p + d * .048, p + d * .086], [.0185, .0150, .0115, .0110], 'stick', 'gill0R', True, n=10, seg=10); m_ = p + d * .100; K.hard2([m_ + d * z for z in (-.024, -.016, .0, .016, .027, .032)], [.010, .0205, .0265, .0235, .0120, .002], 'match', 'gill0R', True, n=14, seg=14)
    F.lick(m_ + d * .004, d * .35 + V(0, 1, 0), .235, .037, 'gill0R', sway=.10, mirror=True, more=1); F.lick(m_ + V(.012, .0, .010), d * .9 + V(0, .7, .1), .130, .022, 'gill0R', sway=.12, mirror=True, more=0)
else:             # three short feathers a side; one of them already burns, the others only smoulder
    for k9, (p0, d0, L_, up_, fl) in enumerate((((.150, .080, -.190), (.62, .80, -.42), .210, .030, .30), ((.160, .015, -.170), (1.0, .34, -.40), .190, .040, .20), ((.150, -.060, -.130), (.95, -.18, -.42), .135, .035, .13))):
        d = unit(V(*d0)); p, n = K.hit(h(*p0), d, .5); bn = f'gill{k9}'; K.pair(bn, 'head', p - d * .01); Q_ = [p - d * .025, p + d * L_ * .33 + V(0, 0, -.01), p + d * L_ * .68 + V(0, up_ * .4, -.02), p + d * L_ + V(0, up_ * 1.25, -.04)]; K.hard2(Q_, [.021, .015, .010, .003], 'gill', bn + 'R', True, n=14, seg=9); Q = catmull(Q_, 21); T = unit3(np.gradient(Q, axis=0))
        for j in range(4, 20, 4):
            for sg in (-1, 1): u = j / 20; s9 = unit(np.cross(V(0, 0, 1.), T[j])) * sg; g = unit(T[j] * .9 + s9 * lerp(.75, .4, u)); l = L_ * .42 * (1.1 - .5 * u); K.hard2([Q[j] - g * .006, Q[j] + g * l * .35 + s9 * l * .07, Q[j] + g * l * .7 + s9 * l * .05, Q[j] + g * l], np.array([.8, 1., .6, .05]) * .0105, 'gill', bn + 'R', True, flat=.5, n=9, seg=6)
        F.lick(Q[17], T[17] + V(0, .7, 0), fl, .030 + .030 * fl, bn + 'R', sway=.12, mirror=True, more=1 if k9 == 0 else 0); F.lick(Q[8], T[8] * .5 + V(0, 1, -.1), fl * .62, .024, bn + 'R', sway=.12, mirror=True, more=0)
# ============================================================ the fire the tail keeps
tb = f'tail{len(TJ) - 1}'; LC = A_(V(0, .262, -.705), V(0, .455, -1.905)); B('orb0', tb, LC)
if AGE == 1: ball(LC, .034, 'match', 'orb0', ax=(.3, .8, .3)); F.lick(LC + V(0, .012, 0), V(0, 1, .05), .190, .032, 'orb0', sway=.10, more=1); F.lick(LC + V(.012, .004, -.010), V(.25, 1, -.35), .110, .021, 'orb0', sway=.12, more=0)
else:
    ball(LC, .062, 'sun', 'orb0', ax=(.2, .8, .4))
    for d, L_, w in ((V(0, 1, .05), .62, .068), (V(.18, 1, -.45), .42, .050), (V(-.16, 1, .48), .36, .046), (V(.55, .8, .1), .24, .034), (V(-.55, .8, -.1), .22, .032)): F.lick(LC + V(0, .02, 0), d, L_, w, 'orb0', sway=.10, more=1 if L_ > .5 else 0)
    for k, i in enumerate(range(14, n9 - 4, 6)):      # the stream stands up here and there; it has not learned to burn all along
        w = CR[i]; s_ = (.55, 1.0, .38, .80, .30)[k % 5]; d = -DN[i] - CT_[i] * .8; F.lick(CL[i] - DN[i] * w * .90, d, (.10 + .75 * w) * s_ * 1.55, .014 + .20 * w * s_, bone_at(i), sway=.14, more=0)
    B('orb1', 'chest', at(.10) + V(.05, .42, 0)); O1 = at(.10) + V(.05, .42, 0); ball(O1, .040, 'sun', 'orb1'); B('orb2', 'chest', at(-.22) + V(-.02, .31, 0)); ball(at(-.22) + V(-.02, .31, 0), .024, 'sun', 'orb2')      # the first spots have let go of the skin
# ============================================================ coat
up_at = lambda i, a, sd=1: K.hit(CL[i], V(sd, 0, 0) * np.sin(a) - DN[i] * np.cos(a), CR[i] * 2.4)[0]
if AGE == 1:      # three spots, no more: brow, back, root of the tail
    SPQ = np.array([K.hit(h(.075, 0, .035), V(0, 1, 0), .3)[0], up_at(NT + 11, .62), up_at(NT - 12, .45)]); SPR = np.array([.034, .046, .030]); SIDE = lambda P: P
else:
    Q = [(up_at(i, A_(0, .78) + .26 * (-1) ** k), (.30 + .10 * np.cos(k * 1.7)) * CR[i]) for k, i in enumerate(range(16, n9 - 2, 7))]; Q += [(K.hit(h(*p), V(.3, 1, 0), .3)[0], r) for p, r in (((.125, 0, -.17), .024), ((.052, 0, .12), .012))]; SPQ = np.array([p for p, r in Q]); SPR = np.array([r for p, r in Q]); SIDE = lambda P: np.c_[np.abs(P[:, 0]), P[:, 1:]]
FR9 = np.random.default_rng(5); FQ = []
for k in range(A_(26, 80)): i = int(FR9.integers(int(NT * .25), n9 - 1)); FQ.append((up_at(i, FR9.uniform(.1, 1.7)), FR9.uniform(.0025, .0060) * A_(1., 1.35)))
FRT, FRR = cKDTree(np.array([p for p, r in FQ])), np.array([r for p, r in FQ])
MID = A_(NT + 12, NT + 20)
def coal(P, k, cell, c, hm, ro, em):
    """Dark crust over orange: the toes that stood in the embers."""
    _, i, e = cracks(P, cell, 9, .45, .05); w = .11 + .10 * noise3(P, .45 / cell, 2); hot = smooth(w, w * .35, e); ha = smooth(w * 3.2, w, e); cr = ramp(['#0e0b0d', '#1c1416', '#30211f'], np.clip(.2 + .7 * i, 0, 1)); hc = ramp(['#c8340a', '#ff7a18', '#ffc04a'], np.clip(hot + .5 * (i - .5), 0, 1)); q = mix(mix(cr, X_('#5a1a0a'), ha * .8), hc, hot); e9 = X_('#ff4a10') * (ha * .22)[:, None] + hc * (hot * .80)[:, None]
    return mix(c, q, k), hm * (1 - k) - .0035 * hot * k, lerp(ro, .85, k), em * (1 - k)[:, None] + e9 * k[:, None]
def paint(P, N):
    """Midnight blue, wet and smooth; honey below with a small fire behind it."""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; s1 = A_(1.7, 1.2); n1, n2, n3 = noise3(P * s1, 4., 3) - .5, noise3(P * s1, 26., 3) - .5, noise3(P * s1, 80., 2) - .5; c = ramp(['#070a22', '#0f1744', '#1b2c74', '#3a52b0'], np.clip(.36 + .34 * N[:, 1] + .60 * n1 + .16 * n2, 0, 1)); c = mix(c, X_('#4a2a80'), smooth(.0, .30, noise3(P * s1 + 9, 3.2, 3) - .5) * .45); hm = (.0008 * n2 + .0005 * n3) / s1; gr = noise3(P * s1, 170., 2) - .5; c = mix(c, X_('#5b3fb0'), smooth(.15, .95, N[:, 1]) * smooth(-.28, .22, noise3(P * s1 + 3, 6.5, 3) - .5) * .36); c = c * (1 + .28 * gr)[:, None]; hm = hm + .0008 * gr / s1; ro = np.clip(.30 + .24 * gr, .16, .5); em = np.zeros((len(P), 3))
    d, j = CTREE.query(P); jf = np.clip(j + ((P - CL[j]) * CT_[j]).sum(1) / np.gradient(CS)[j], 0, n9 - 1); at9 = lambda A9: np.stack([np.interp(jf, np.arange(n9), a9) for a9 in A9.T], 1); o = P - at9(CL); dn = (o * unit3(at9(DN))).sum(1) / np.interp(jf, np.arange(n9), CR); s_ = np.interp(jf, np.arange(n9), CS); hd = smooth(-.10, .02, z) * smooth(.62, .50, np.linalg.norm(P - HC, axis=1) / H); lim = smooth(A_(.140, .185), A_(.112, .150), A[:, 0]); wv = np.abs(((s_ * A_(11., 5.2) + .10 * np.sin(s_ * 9)) % 1) - .5) * 2
    # belly: honey, the border licks up like slow flames; the fire sits under the heart
    m = smooth(-.05, .05, dn - A_(.34, .16) - .9 * smooth(NT * .62, NT * .22, jf) - .05 * n1 + .30 * wv ** 1.7) * lim * (1 - hd * smooth(-.24, -.16, y)); hot = np.exp(-((s_ - CS[MID]) / A_(.085, .36)) ** 2); fl = noise3(P * V(2.4, .75, 2.4) * s1 + V(0, 0, 3), 5.5, 3); v = np.clip(A_(.20, .22) + .62 * hot + .55 * (fl - .5) + .12 * dn, 0, 1); hc_ = ramp(['#3a1208', '#8a340a', '#d2700f', '#ffa82c', '#ffdf7a'], v); c = mix(c, hc_, m); em = em + hc_ * (m * lerp(.10, .55, hot))[:, None]; rim = m * (1 - m) * 4; c = mix(c, X_('#ffc45a'), rim * .45); ro = lerp(ro, .22, m)
    if AGE == 2: ba = smooth(.42, .28, np.abs(((s_ * 6.4) % 1) - .5) * 2 + .10 * dn) * m * smooth(.62, .30, np.abs(s_ - CS[MID])) * smooth(.98, .75, dn); c = mix(c, X_('#1b1238'), ba * .85); em = em * (1 - .9 * ba)[:, None]; hm = hm + .003 * ba
    # the stream (second age)
    ri = np.zeros(len(P))
    if AGE == 2:
        up = -dn; wd = np.abs(P[:, 0]) / (.010 + .13 * CR[j]); on = smooth(.55, .80, up) * (j > 11) * (1 - hd); gap = smooth(.40, .56, noise3(np.c_[s_ * 1.6, 0 * s_, 0 * s_ + 7], 2.6, 2) + .16); ri = smooth(1.02, .75, wd + .22 * n2) * on * gap; ne = smooth(2.8, 1.0, wd) * on; m9 = noise3(P, 24., 3); lv = ramp(['#ffe070', '#ffb02c', '#ff6a10', '#c42a08'], np.clip(wd * .7 + 1.1 * (m9 - .5) + .1, 0, 1)); c = mix(c, X_('#08081a'), ne * .7); em = em + X_('#c8300c') * (ne * (1 - ri) * .16)[:, None]; c = mix(c, lv, ri); em = mix(em, lv * .80, ri)
    # lemon spots, wet and bright, with a thin dark seat
    ds, k = cKDTree(SPQ).query(SIDE(P)); u = ds / SPR[k] + .20 * n1; so = smooth(1.02, .88, u) * (1 - ri); se = smooth(1.34, 1.05, u) * (1 - so) * (1 - ri); c = mix(c, X_('#050718'), se * .8); sc = ramp(['#ff9e18', '#ffcf30', '#fff08a'], np.clip(1.15 - .6 * u, 0, 1)); c = mix(c, sc, so); em = em * (1 - so)[:, None] + sc * (so * .55)[:, None]; hm = hm + A_(.0024, .0035) * smooth(1.05, .7, u) * so
    df, kf = FRT.query(A); fr = smooth(1.05, .75, df / FRR[kf]) * (1 - so) * (1 - se) * (1 - m) * (1 - ri) * (1 - hd); c = mix(c, X_('#8fa4ff'), fr * .55); em = em + X_('#5a78ff') * (fr * .10)[:, None]      # a little night sky on the back
    # face: a paler muzzle, the shut line of the mouth, a grain of light at its hinge
    fa = smooth(-.05, .14, z) * (np.linalg.norm(P - HC, axis=1) < .66 * H); mu = fa * smooth(.05, .30, z) * smooth(.13, -.02, y); c = mix(c, X_('#34387e'), mu * .50 * (1 - so)); dy = np.abs(y - lipy(x)); li = smooth(.0085, .0032, dy) * fa * (x < .272) * (N[:, 2] > -.6); lp = smooth(.055, .016, dy) * (1 - li) * fa * (x < .30); hg = smooth(.18, .255, x); ro = lerp(ro, .82, smooth(.10, .05, dy) * fa * (x < .34)); hm = hm * (1 - .6 * lp); c = mix(c, X_('#0a0716'), li); c = mix(c, X_('#8a3a18'), li * hg * .4); hm = hm - .003 * li
    ch = fa * smooth(-.09, -.16, y); c = mix(c, X_('#b8641c'), ch * .40 * (1 - li)); no = np.linalg.norm(np.c_[x, y, z] - np.array(K.nos[0]), axis=1); c = mix(c, X_('#050512'), smooth(.020, .012, no))
    B_ = K.ball; re = np.linalg.norm(A - B_['c'], axis=1) / B_['R']; ey = smooth(1.42, 1.08, re); c = mix(c, X_('#0a0c26'), ey * .55); so_ = smooth(1.03, .99, re); c = mix(c, X_('#05050e'), so_); em = em * (1 - so_)[:, None]
    tp = smooth(.027 * KN, .019 * KN, cKDTree(np.array(TOES)).query(A)[0]) * smooth(.75, .1, N[:, 1]); c, hm, ro, em = coal(P, tp, A_(.0135, .020), c, hm, ro, em); return c, hm, ro, em
K.coat('#131b48', '#131b48', '#131b48')
if AGE == 1: K.pose = dict(hips=[0, -.34, 0], spine=[0, .34, .02], chest=[-.04, .28, 0], neck=[-.05, .06, 0], head=[-.10, .10, .17], faR=[-.10, .30, .34], fbR=[-.30, 0, .10], faL=[0, .10, 0], baR=[0, .16, 0], baL=[0, .20, 0], tail0=[0, -.26, 0], tail1=[0, -.30, 0], tail2=[0, -.26, 0], tail3=[0, -.16, 0])
else: K.pose = dict(hips=[0, -.42, 0], spine=[0, .34, 0], chest=[-.02, .36, 0], neck=[-.06, .22, 0], head=[.04, .22, .08], faR=[0, .32, .12], fbR=[-.24, 0, 0], faL=[0, -.18, 0], baR=[0, -.22, 0], baL=[0, .28, 0], tail0=[0, -.30, 0], tail1=[0, -.36, 0], tail2=[0, -.38, 0], tail3=[0, -.30, 0], tail4=[0, .10, 0])
from wonder import wonder
wonder(K, flow=[('fire', .30)], shed=[('fire', .85)], into='embers', trace=A_('embers', 'light'), power=tuple(A_(h(0, .30, -.10), LC)), reach=A_(.18, .26))
F.save(tris=A_(34000, 48000))
