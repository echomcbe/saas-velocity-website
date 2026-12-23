"""DARK 7. POSSUMBRA, the One Who Dies Beautifully. 0.9 m.
ONE IDEA: the body lies in a dramatic faint, belly up; its teal ghost, far more awake and far more elegant, rises from the breast on a thread of light and looks at us.
Power: the breast, where the thread of light begins; the ghost slips out along it, flies through you and comes home by the long way.
WHAT CANNOT BE: it is there twice. The heavy one is asleep, the one without weight looks after it.
A FACE: below a ragged bone-white face with closed eyes, above the same face made of light with two clear open eyes.
LINE: a loose heap on the ground and one long S that climbs out of it. COLOUR: dove violet and bone below, deep teal light above, rose only on nose, paws and tail.
The ghost has bones of its own (ghost0, ghost1, ghosthead, ghostarm: a short chain, so that it leans only a little when he runs). At rest the body stands on its four feet and the ghost floats over the back; the faint is the pose."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import hero, kit
from forge import Body, polygonise
import fast_simplification as fs
from darkkit2 import *
import darkkit as dk
GLOW = '#79d9cf'
K = use2(Pawed('dark_07')); b = K.b; K.alive = .06; K.shade = (.64, .60, .78); K.orn = 1.
B = b.bone; H = .47; HC = V(0, .215, .285); K.H, K.hc, K.S, K.L = H, HC, .2, .25
# ============================================================ the heavy one, standing at rest
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .185, -.170]); B('spine', 'hips', [0, .195, -.03]); B('chest', 'spine', [0, .180, .090]); B('neck', 'chest', [0, .195, .175]); B('head', 'neck', HC + V(0, -.04, -.13) * H); B('jaw', 'head', HC + V(0, -.10, .02) * H)
TAIL = [(0, .170, -.290), (0, .125, -.400), (0, .098, -.520), (0, .112, -.640), (0, .175, -.715), (0, .245, -.700), (0, .262, -.630), (0, .225, -.590), (0, .185, -.615)]; K.tail = [V(*q) for q in TAIL]; q = 'hips'
for i in range(5): q = B(f'tail{i}', q, TAIL[i])
K.nk = [V(0, .195, .175)]; K.nb = K.nk[0]
AR = [V(.070, .165, .110), V(.093, .096, .066), V(.088, .034, .105)]; LG = [V(.078, .170, -.170), V(.112, .098, -.125), V(.100, .034, -.185)]
for n_, par_, J_ in (('f', 'chest', AR), ('b', 'hips', LG)):
    q = par_
    for k, j in zip('abc', J_): K.pair(n_ + k, q, j); q = n_ + k
E_ = lambda bn, q, r, k, R=None: b.ell(bn, V(*q), list(r), k, R)
E_('hips', (0, .180, -.170), (.112, .108, .130), .08); E_('spine', (0, .180, -.030), (.115, .110, .150), .08); E_('chest', (0, .180, .090), (.098, .100, .115), .08); b.cap('neck', V(0, .185, .11), V(0, .210, .235), .082, .076, .06)
b.cap('faR', AR[0], AR[1], .040, .028, .035); b.cap('fbR', AR[1], AR[2], .027, .019, .02); b.cap('baR', LG[0], LG[1], .056, .036, .045); b.cap('bbR', LG[1], LG[2], .034, .020, .025)
TOE = []
for bn, W0_, sp in (('fcR', AR[2], 1.), ('bcR', LG[2], 1.1)):   # small rosy hands with fine fingers
    E_(bn, W0_ + V(0, -.010, .012), (.020, .014, .024), .012)
    for i, a in enumerate((-.95, -.45, 0., .45, .95)): d = V(np.sin(a), 0, np.cos(a)); s0 = W0_ + V(np.sin(a) * .013, -.012, .022); s1 = s0 + d * .022 * sp + V(0, .004, 0); s2 = s1 + d * .019 * sp + V(0, -.007, 0); b.cap(bn, s0, s1, .0074, .0070, .004); b.cap(bn, s1, s2, .0070, .0058, .002); TOE.append((bn, s2, d))
TL, tb = smooth_tail(TAIL, (.027, .0175, .0140, .0125, .0110, .0092, .0075, .0058, .0028), n=60, root=((0, .178, -.235), .055))
h = K.h
def skull(e, c):   # both of them have the same head: narrow skull, long fine snout
    e('head', (0, .035, -.030), (.185, .165, .210), .06); e('head', (.095, -.045, .060), (.090, .092, .125), .06); c('head', (0, .025, .130), (0, -.058, .430), .108, .038, .06); e('head', (0, -.050, .462), (.034, .028, .026), .010); e('head', (.024, -.074, .400), (.028, .024, .060), .020); c('jaw', (0, -.125, .080), (0, -.112, .385), .058, .020, .04)
skull(K._e, K._c); K.nz = .48
AT = np.array((.098, .045, .190)); b.cut('head', h(*(AT + V(.05, .01, .03))), V(.050, .040, .040) * H, .030 * H); b.ell('head', h(*(AT + V(-.022, -.004, -.020))), V(.052, .044, .048) * H, .012 * H)
b.cut('head', h(.016, -.050, .490), V(.008, .007, .010) * H, .005 * H)
b.ell('head', h(.115, .140, -.030), V(.045, .040, .035) * H, .030 * H)
K.my = lambda P: K.hc[1] + H * (-.098 - .02 * (P[:, 2] - K.hc[2]) / H); K.mz = (9., 9.1); K.nos = []
K.freeze()
NL = catmull([V(0, .185, .08), V(0, .195, .17), HC], 60); BL = catmull([V(0, .190, .150), V(0, .185, .05), V(0, .185, -.08), V(0, .180, -.20), V(0, .175, -.26)], 80); K.nline, K.bline = NL, BL
# ============================================================ ragged grizzled fur
R0 = np.random.default_rng(7); J = lambda k=.2: 1 + R0.uniform(-k, k); HA, HG, HF, HL, HW = [], [], [], [], []; uh = lambda q: (q - K.hc) / H
def hair(q, n, d, L_, w, bone, d2=None, mirror=True, to=None, sink=.004, m=6, prof=([0, .15, .45, .8, 1], [.70, .95, 1., .80, .40]), lift=.006, cross=0.):
    d = unit(V(*d)); d2 = d if d2 is None else unit(V(*d2)); n0 = len(ST); stroke([q - n * sink, q + d * L_ * .34 + n * lift * .6, q + lerp(d, d2, .6) * L_ * .68 + n * lift, q + lerp(d, d2, .9) * L_], w, n, bone, mirror, prof=prof, cross=cross, kind=int(R0.integers(4)), m=m, cup=.10, nc=3); (HA if to is None else to).extend(ST[n0:]); del ST[n0:]
bz = lambda z: 'chest' if z > .03 else 'spine' if z > -.10 else 'hips'
for i, t in enumerate(np.linspace(.99, .02, 19)):
    for a in np.linspace(0, 3.14, 13) - (.13 if i % 2 else 0):
        a = abs(a); q, T, n = K.aim(BL, t, a, .4)
        if np.linalg.norm(q - BL[int(t * 79)]) > .150: continue
        fl = .35 + .65 * smooth(.4, 1.1, a); d = V(0, -.35 * np.sin(a), -1) + n * .22 * fl; hair(q, n, d, .092 * J(.25), .0165, bz(q[2]), d + V(0, -.5 * np.sin(a), 0) + n * .15 * fl, a > .02)
        if (i + int(a * 5)) % 2 == 0: hair(q, n, d + n * .15 * fl, .110 * J(.3), .0038, bz(q[2]), d + n * (.30 * fl - .08) + V(0, -.2, 0), a > .02, to=HG, lift=.012 * fl)
for i, t in enumerate(np.linspace(1., .1, 8)):
    for a in np.linspace(0, 3.14, 12) - (.14 if i % 2 else 0):
        a = abs(a); q, T, n = K.aim(NL, t, a, .4)
        if np.linalg.norm(q - NL[int(t * 59)]) > .13: continue
        if t > .55 and a > .9:   # the pale throat: fine hair, not flakes
            for da in (-.10, 0, .10):
                q, T, n = K.aim(NL, t + R0.uniform(-.05, .05) if t < .95 else t, min(3.14, a + da), .4)
                if np.linalg.norm(q - NL[int(t * 59)]) < .13: hair(q, n, -T + n * .10, .046 * J(.25), .0052, 'neck', None, a + da < 3.12, to=HF, m=4)
            continue
        hair(q, n, -T + n * .10, .060 * J(.2), .0135, 'neck' if t > .35 else 'chest', None, a > .02)
for (P0, P1, bn) in ((AR[0], AR[1], 'faR'), (AR[1], AR[2], 'fbR'), (LG[0], LG[1], 'baR'), (LG[1], LG[2], 'bbR')):
    D = unit(P1 - P0); u_ = unit(np.cross(D, V(1, .2, .3))); w_ = np.cross(D, u_); lo = bn[1] == 'b'
    for i in range(6):
        o = lerp(P0, P1, (.15 if not lo else -.02) + .85 * i / 6)
        for a in np.arange(9) / 9 * 6.283 + .35 * (i % 2):
            n0 = u_ * np.cos(a) + w_ * np.sin(a); q, n = K.hit(o, n0, .10)
            if np.linalg.norm(q - o) > (.034 if lo else .062): continue
            hair(q, n, D + n * .15, (.036 if lo else .056) * J(.2), .0105 if lo else .014, bn, None, True, to=HL)
eq_ = h(*AT)
ED0 = unit(V(.66, .22, .72)); ec_, en_ = K.hit(h(.02, .0, .10), h(*(AT + V(-.003, -.020, .0))) - h(.02, .0, .10), .3); eu_ = unit(np.cross(V(0, 1, 0), ED0)); ev_ = np.cross(ED0, eu_)
LIDC = np.array([ec_ + eu_ * u_ * .046 * H + ev_ * (-.016 + .026 * u_ * u_) * H for u_ in np.linspace(-1, 1, 40)]); LIDT = cKDTree(LIDC @ np.array([eu_, ev_]).T)   # the closed lid: one hanging curve, laid on the skin
onlid = lambda P: LIDT.query((np.atleast_2d(P) * V(1, 1, 1)) @ np.array([eu_, ev_]).T)[0]
gz = np.random.default_rng(17); PT = []   # short soft dense hair, evenly sown
for i in range(7000):
    zc = gz.uniform(-.06, .43); a = gz.uniform(-1.5708, 1.5708); q, n = K.hit(h(0, lerp(.02, -.055, zc / .43), zc), V(np.cos(a), np.sin(a), gz.uniform(-.35, .2) - .5 * (zc < 0)), .35); u = uh(q)
    if u[2] > .436 or u[2] < -.16 or u[0] < 0: continue
    if np.linalg.norm((q - ec_) @ np.array([eu_, ev_ * 1.35]).T) < .0265 and np.linalg.norm(q - ec_) < .05: continue
    g = np.linalg.norm(u - V(0, -.05, .46)); r_ = .0032 + .0080 * g
    if PT and np.min(np.linalg.norm(np.array(PT) - q, axis=1)) < r_: continue
    PT.append(q); d = (u - V(0, -.03, .50)) * V(.9, .8, 1); L_ = (.016 + .062 * g ** 1.3) * J(.25)
    if np.linalg.norm(q + unit(d) * L_ - ec_) < .027: L_ *= .45
    if np.linalg.norm(q + unit(d) * L_ - ec_) < .023: continue
    n0 = len(ST); d = unit(d); d2 = unit(d + n * .10); stroke([q - n * .0012, q + d * L_ * .5 + n * (.0012 + .004 * g), q + lerp(d, d2, .8) * L_ + n * (.001 + .006 * g)], .0021 + .0046 * g, n, 'head', u[0] > .006, prof=([0, .4, 1], [.8, 1., .45]), cross=0., kind=int(gz.integers(4)), m=4, cup=.10, nc=2); (HF if u[2] > -.05 + .10 * (u[1] > .08) else HA).extend(ST[n0:]); del ST[n0:]
print('face hairs', len(PT))
# ears: black leaves with a rosy edge
K.pal('earin', ['#1c1826', '#2c2636', '#c98f9c'], rim='#d9a3ac', rimw=.12, rough=.85); K.pal('earout', ['#14111c', '#201b2b', '#b98592'], rough=.9); K.pal('claw', ['#8f8c96', '#f3efe6'], rough=.35); K.pal('tongue', ['#b8606e', '#e98f9c', '#e08a96'], rough=.35); K.pal('white', ['#a9a4b8', '#f3efe6', '#f3efe6'], rough=.5)
EC, EW, EF, ES = dish((.108, .125, -.025), (.215, .330, -.070), .085, (.40, .10, 1.), cup=.45, m=16, n=9, prof=([0, .15, .4, .68, .88, 1], [.55, .84, 1., .90, .58, .0])); eu = unit(EC[-1] - EC[0])
for x in np.linspace(-.8, .8, 7): hair(EC[1] + ES * EW[2] * x - EF * .20 * EW[2], EF, eu + ES * x * .3 + EF * .5, .034 * J(.3), .008, 'head', to=HF, lift=.001)
for x in np.linspace(-.8, .8, 6): hair(EC[1] + ES * EW[2] * x - EF * .5 * EW[2], -EF, eu + ES * x * .3 - EF * .2, .040 * J(.3), .010, 'head', lift=.001)
for bn, p, d in TOE: K.hard2([p - d * .013, p - d * .001, p + d * .006 + V(0, -.001, 0), p + d * .012 + V(0, -.005, 0)], [.0034, .0040, .0028, .0004], 'claw', bn, n=8, seg=8)
for i, (y, z) in enumerate(((-.050, .400), (-.065, .385), (-.055, .365), (-.075, .355))): q, n = K.hit(h(.01, y, z), V(1, 0, .2), .1); l = (.055, .070, .082, .072)[i]; up = (.25, .0, .15, -.25)[i]; K.hard2([q - n * .002, q + V(.34, up * .5 + .10, -.10) * l, q + V(.55, up + .16, -.50) * l, q + V(.62, up * 1.1 + .10, -1.0) * l], [.0008, .0007, .0005, .0002], 'white', 'head', n=12, seg=5)
q, n = K.hit(h(.0, -.104, .350), V(1, 0, .15), .1); td = unit(V(.72, -.62, .30)); K.hard2([q - V(.012, 0, .002), q + n * .001, q + td * .013 + V(.002, 0, 0), q + td * .030, q + td * .041 + V(-.003, -.002, .001)], [.0070, .0082, .0094, .0086, .0020], 'tongue', 'head', False, flat=.36, n=20, seg=12)   # out of the corner of the mouth, hanging, for the drama
# ============================================================ the light one: its own small body of light, standing upright over the breast
G0 = V(0, .180, .090); GH = .44; GC = V(0, .800, .160); gh = lambda x, y, z: GC + V(x, y, z) * GH
SP = catmull([G0, V(0, .290, .045), V(0, .390, .120), V(0, .500, .125), V(0, .610, .070), V(0, .700, .080), GC + V(0, -.03, -.03)], 80)
q = 'root'   # not on the breast: in the game the ghost has to stay upright when the body rolls over
GJ = (0, 40)
for i, j in enumerate(GJ): q = B(f'ghost{i}', q, SP[j])
B('ghosthead', 'ghost1', GC + V(0, -.05, -.05) * GH); GA = [V(.046, .672, .092), V(.100, .590, .110), V(.072, .560, .185)]
for c_, s_ in (('L', -1), ('R', 1)): B('ghostarm' + c_, 'ghost1', GA[0] * V(s_, 1, 1)); B('ghosthand' + c_, 'ghostarm' + c_, GA[1] * V(s_, 1, 1))
g_ = Body(); g_.names = dict(b.names); RT = PchipInterpolator([0, .10, .30, .45, .62, .78, .90, 1.], [.0035, .0050, .0120, .030, .052, .064, .054, .048])
for i in range(40): u0, u1 = i / 40, (i + 1) / 40; g_.cap('chest', SP[int(u0 * 79)], SP[int(u1 * 79)], float(RT(u0)), float(RT(u1)), .012 if u0 > .4 else .004)
skull(lambda bn, q, r, k: g_.ell('chest', gh(*q), V(*r) * GH, k * GH), lambda bn, p, q, r0, r1, k: g_.cap('chest', gh(*p), gh(*q), r0 * GH, r1 * GH, k * GH * 2.))
ED = unit(V(.52, .06, .85)); EY = gh(.094, .038, .185)
g_.cap('chest', GA[0], GA[1], .024, .017, .02); g_.cap('chest', GA[1], GA[2], .017, .011, .012)
for a in (-.7, -.25, .2, .65): d = unit(V(np.sin(a) - .2, -.35 + .3 * a, 1.)); g_.cap('chest', GA[2], GA[2] + d * .022, .0085, .0065, .006); g_.cap('chest', GA[2] + d * .022, GA[2] + d * .040 + V(0, -.010, 0), .0062, .0040, .004)
eb, et = gh(.100, .120, -.025), gh(.212, .305, -.055); eR = align(et - eb, (.35, 0, 1)); g_.ell('chest', lerp(eb, et, .52), V(.086 * GH, np.linalg.norm(et - eb) * .56, .022 * GH), .020 * GH, eR); g_.cut('chest', lerp(eb, et, .55) + V(.3, 0, .95) * .022 * GH, V(.066 * GH, np.linalg.norm(et - eb) * .44, .020 * GH), .010 * GH, eR)
GAr = g_.arrays()
GHT = V(0, .640, .085)   # its heart
def tint(P, N):   # its colour: clear teal at the edge, brighter and brighter towards the heart, the face nearly white
    rim = np.clip(1 - np.abs(N[:, 2]), 0, 1) ** 1.3; q = (P - GC) / GH; x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; hd = smooth(.34, .24, np.linalg.norm(q * V(1, 1, .6), axis=1)); face = hd * smooth(-.10, .10, z + .10 * (y < .05) - .5 * np.maximum(0, y - .10)); ht = np.exp(-(np.linalg.norm((P - GHT) * V(1, .8, .35), axis=1) / .042) ** 2)
    c = ramp(['#0f6a74', '#1c969a', '#3cb8b2', '#a8f2e6'], np.clip(.30 + .25 * (1 - rim) + .10 * N[:, 1], 0, 1)); c = mix(c, X('#c9fbf0'), face * .74); c = mix(c, X('#e6fff9'), ht * .9)
    patch = smooth(1.25, .75, np.hypot((x - .100) / .066, (y - .040 - .10 * (x - .1)) / .056)) * smooth(.06, .10, z); c = mix(c, X('#17838a'), patch * .8); ear = smooth(.12, .20, y) * smooth(.06, .10, x); c = mix(c, X('#17838a'), ear * .5 * (1 - rim)); no = smooth(1.15, .85, np.linalg.norm((q - V(0, -.050, .462)) / V(.040, .034, .034), axis=1)); c = mix(c, X('#0f6a74'), no * .85)
    a = .20 + .20 * (1 - rim) + .46 * ht + .44 * face + .22 * patch + .35 * no + .55 * hd * smooth(.05, -.06, z) - .06 * ear; a = np.clip(a, 0, .95) * smooth(.475, .625, P[:, 1] + .010 * np.sin(P[:, 0] * 160.) + .008 * np.sin(P[:, 2] * 130.)); em = c * (.12 + .12 * (1 - rim) + .24 * face + .85 * ht)[:, None] * (1 - .4 * patch)[:, None]; return c, em, a
def ghost(bn, bi, one, S):
    v, f = polygonise(GAr, [0, .12, -.10], [.20, 1.02, .46], .0050); f = f[v[f].mean(1)[:, 1] > .468]; v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=9000, agg=3); v = v.astype(float); n = grads(GAr, v); fn_ = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (fn_ * n[f].mean(1)).sum() > 0 else f[:, ::-1]
    Z = 1024; x0, x1, y0, y1, z0, z1 = -.21, .21, .44, 1.00, -.12, .44; col, emi, al = np.zeros((Z, 3 * Z, 3)), np.zeros((Z, 3 * Z, 3)), np.zeros((Z, 3 * Z)); gy, gx = np.mgrid[0:Z, 0:Z]; A_, Y_ = ((gx + .5) / Z).ravel(), (y0 + (gy + .5) / Z * (y1 - y0)).ravel()
    for sd in range(3):   # looked at from the front, from behind and from the side, every texel painted where it lies in space
        ax = 2 if sd < 2 else 0; dr = V(0, 0, 0); dr[ax] = -1. if sd != 1 else 1.; P = np.c_[x0 + A_ * (x1 - x0), Y_, np.full(len(Y_), .46 if sd == 0 else -.12)] if sd < 2 else np.c_[np.full(len(Y_), .21), Y_, z0 + A_ * (z1 - z0)]
        for _ in range(46): P = P + dr * (np.clip(field(GAr, P), -.02, .03) * .9)[:, None]
        ok = (np.abs(field(GAr, P)) < .002) & (np.abs(P[:, 0]) < .22) & (P[:, 2] > -.13) & (P[:, 2] < .47); ok &= P[:, 0] > -.002 if sd == 2 else True; I2 = np.c_[A_, Y_]; idx = np.nonzero(ok)[0]; t_ = cKDTree(I2[idx]).query(I2[~ok], workers=-1)[1]; P[~ok] = P[idx][t_]; c, e_, a = tint(P, grads(GAr, P)); sl = slice(sd * Z, (sd + 1) * Z); col[:, sl], emi[:, sl], al[:, sl] = c.reshape(Z, Z, 3), e_.reshape(Z, Z, 3), a.reshape(Z, Z)
    fn_ = unit3(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])); mid = v[f].mean(1); hd_ = np.linalg.norm((mid - GC) * V(1, 1, .6), axis=1) < .30 * GH; ear_ = (mid - GC)[:, 1] > .075 * GH; pan = np.where((np.abs(fn_[:, 0]) + .6 * np.abs(fn_[:, 1]) * hd_ > np.abs(fn_[:, 2])) & hd_ & ~ear_, 2, np.where(fn_[:, 2] < 0, 1, 0)); V_, N_, U_, F_, W_ = [], [], [], [], []; o = 0
    for sd in range(3):
        ff = f[pan == sd]; id_, inv = np.unique(ff, return_inverse=True); p = v[id_]; V_.append(p); N_.append(n[id_]); U_.append(np.c_[(np.clip((p[:, 0] - x0) / (x1 - x0) if sd < 2 else (p[:, 2] - z0) / (z1 - z0), .002, .998) + sd) / 3, (p[:, 1] - y0) / (y1 - y0)]); F_.append(inv.reshape(-1, 3) + o); o += len(p)
        w = np.zeros((len(p), len(bn)), np.float32); k = smooth(SP[40][1] - .09, SP[40][1] + .07, p[:, 1]); w[:, bi['ghost0']] = 1 - k; w[:, bi['ghost1']] = k
        hd = smooth(.715, .750, p[:, 1] + .30 * np.maximum(0, p[:, 2] - .16)); w *= (1 - hd)[:, None]; w[:, bi['ghosthead']] += hd; ax_ = np.abs(p[:, 0]); s_ = np.where(p[:, 0] < 0, 'L', 'R')
        def segd(a, z): t = np.clip(((np.c_[ax_, p[:, 1:]] - a) @ (z - a)) / ((z - a) @ (z - a)), 0, 1); return np.linalg.norm(np.c_[ax_, p[:, 1:]] - a - t[:, None] * (z - a), axis=1)
        d1, d2 = segd(GA[0], GA[1]), np.minimum(segd(GA[1], GA[2]), segd(GA[2], GA[2] + V(0, -.01, .04))); am = smooth(.034, .024, np.minimum(d1, d2)) * smooth(.040, .062, ax_ + .5 * np.maximum(0, p[:, 2] - .13)); hh = smooth(.062, .052, np.linalg.norm(np.c_[ax_, p[:, 1:]] - GA[2] - V(-.012, -.012, .020), axis=1)) * (p[:, 2] > .160) * (p[:, 1] < .62); am = np.maximum(am, hh); hn = np.maximum(smooth(-.008, .008, d1 - d2), hh)
        for c_ in 'LR': z = s_ == c_; w[z] *= (1 - am[z])[:, None]; w[z, bi['ghostarm' + c_]] += am[z] * (1 - hn[z]); w[z, bi['ghosthand' + c_]] += am[z] * hn[z]
        W_.append(w)
    return dict(name='ghost', v=np.vstack(V_), n=np.vstack(N_), uv=np.vstack(U_), f=np.vstack(F_), w=np.vstack(W_), color=rgba_(col, al), emit=img_(emi), rough=.6, double=False, blend=True, groups=[(0, len(f))])
def eye(D, sg):   # clear and awake: deep water with a pale ring, one light
    d0 = ED * V(sg, 1, 1); d0 = unit(lerp(d0, unit(V(.30 * sg, .02, .95)), .55)); u_ = unit(np.cross(V(0, 1, 0), d0)); w_ = np.cross(d0, u_); x, y = D @ u_, D @ w_; fr = D @ d0; r = np.hypot(x, y); r = np.where(fr < 0, 2., r); a = np.arctan2(y, x); ir = ramp(['#9ff5e2', '#3cc9bb', '#12727c', '#04303a'], np.clip((r - .36) / .52 + .10 * np.sin(a * 23.) * np.sin(a * 9. + 1) + .45 * smooth(-.3, .5, y) - .10, 0, 1)); c = mix(ir, X('#04222a'), smooth(.50, .44, np.hypot(x * 1.08, y * .94))); c = mix(c, X('#063640'), smooth(.80, .90, r)); hl = smooth(.15, .11, np.hypot(x + .24, y - .30)) * (fr > 0); c = mix(c, V(1, 1, 1), hl); bk = smooth(.05, -.15, fr); c = mix(c, X('#5fcfc6'), bk); return c, c * (.95 * smooth(.84, .72, r) + .5 * hl + .15 * bk)[:, None]
EYS = [ball(f'geye{i}', tuple(EY * V(sg, 1, 1) - ED * V(sg, 1, 1) * .005), .0250, 'ghosthead', lambda D, sg=sg: eye(D, sg), Z=384, n=18, m=30, rough=.25) for i, sg in enumerate((1, -1))]
# what is loose on it streams: cheeks, breast and shoulders thin out like breath
def wisp(q, n, d, L_, w, bone, d2, mirror=True): n0 = len(ST); d, d2 = unit(V(*d)), unit(V(*d2)); s_ = unit(np.cross(d, n)) * R0.uniform(-.10, .10) * L_; stroke([q - n * .002, q + d * L_ * .3 + n * .006 + s_, q + lerp(d, d2, .6) * L_ * .68 + n * .012 - s_ * .5, q + lerp(d, d2, .9) * L_ + s_], w, n, bone, mirror, prof=([0, .2, .5, .8, 1], [.7, 1., .75, .4, .1]), cross=0., m=6, cup=.1, nc=2); HW.extend(ST[n0:]); del ST[n0:]
def on(o, d, far=.2): t = np.linspace(0, far, 200); f = field(GAr, V(*o) + unit(V(*d)) * t[:, None]); k = np.nonzero(f > 0)[0]; p = V(*o) + unit(V(*d)) * t[k[0] if len(k) else -1]; return p, grads(GAr, p[None])[0]
HV = []
for r, z in enumerate((-.01, -.05, -.09, -.13)):   # cheeks and neck: long fine hair that is already half air
    for i in range(20):
        an = -1.55 + 3.0 * i / 19 + .06 * (r % 2); q, n = on(gh(0, .0, z), V(np.cos(an), np.sin(an), -.05))
        if q[1] > gh(0, .07, 0)[1] or r < 1 and an < -.9: continue
        wisp(q, n, V(.35 * n[0], .4 * n[1], -1) + n * .10, (.050 + .012 * r) * J(.35), .0029, 'ghosthead', V(.25 * n[0], .3 * n[1] - .55, -1))
for i in range(9):
    for a in np.linspace(.1, 3.05, 12) + (.13 if i % 2 else 0): j = min(76, 50 + 3 * i); o = SP[j]; q, n = on(o, V(np.sin(a), 0, -np.cos(a))); wisp(q, n, V(0, -1, 0) + n * .12, .100 * J(.4), .0029, 'ghost1', V(0, -1, -.15) + n * .02)
for k in range(12):   # the lower half is only threads of light, they run together in the sleeper's breast
    ph = k * 2.39996; ro = .30 + .70 * ((k * 5) % 12) / 11; C = np.array([SP[int(u * 60)] + V(np.cos(ph + u * 2.6), 0, np.sin(ph + u * 2.6)) * (.002 + .046 * ro * u ** 1.5 + .010 * np.sin(np.pi * u) * np.sin(k * 1.7 + 5 * u)) for u in np.linspace(.0, 1, 18)]); n0 = len(ST); stroke(C, .0030 + .0014 * (k % 3), V(0, 0, 1) if k % 2 else V(.6, 0, .8), ['ghost0', 'ghost0', 'ghost1'], prof=([0, .2, .5, .8, 1], [.6, .9, 1., .9, .5]), cross=0., along=True, nc=2); HV += ST[n0:]; del ST[n0:]
# ============================================================ paint of the heavy one
TT = cKDTree(TL)
def tail(A, N, q, P):
    d, j = TT.query(P); t = j / 59.; on_ = smooth(.055, .040, d) * smooth(-.300, -.330, P[:, 2]); return on_, None, 0.
def tailc(col, f_): return lambda A, N, q, P: (lambda dj: (smooth(-.295, -.325, P[:, 2]) * f_(dj[1] / 59.), col, 0.))(TT.query(P))
rg = lambda t: .45 + .55 * smooth(-.5, .5, np.sin(t * 6.283 * 27.))
face = lambda A, N, q, P: (smooth(-.07, .03, q[:, 2] - .35 * np.maximum(0, q[:, 1] - .06) + .06 * (noise3(P, 30., 2) - .5)) * (P[:, 2] > .15), '#e9e3dc', .0)
shut = [(.052, .030, .235), (.075, .012, .232), (.105, .010, .212), (.132, .026, .180)]
patch = lambda A, N, q, P: (smooth(1.25, .70, np.hypot((np.abs(q[:, 0]) - .096) / .064, (q[:, 1] - .028) / .046)) * (q[:, 2] > .08) * .55, '#6d6478', 0.)
def lid(A, N, q, P): M = np.c_[np.abs(P[:, 0]), P[:, 1:]]; return smooth(.0030, .0017, onlid(M)) * smooth(.040, .034, np.linalg.norm(M - ec_, axis=1)), '#0a0710', 0.
nose = lambda A, N, q, P: (smooth(1.2, .9, np.linalg.norm((q - V(0, -.048, .466)) / V(.042, .036, .036), axis=1)), '#d98f9b', .0)
lips = lambda A, N, q, P: (smooth(.0046, .0020, np.abs(P[:, 1] - K.my(P)) / H) * smooth(.18, .24, q[:, 2]) * smooth(.445, .42, q[:, 2]), '#4a3842', 0.)
CT = cKDTree(np.array([p for _, p, _ in TOE] + [AR[2] + V(0, -.012, .02), LG[2] + V(0, -.012, .02)]))
hands = lambda A, N, q, P: (smooth(.036, .024, CT.query(A)[0]), '#d99aa4', .0)
legs = lambda A, N, q, P: (smooth(.115, .070, P[:, 1]) * (np.abs(P[:, 0]) > .05) * (P[:, 2] > -.26) * .9, '#211c2b', 0.)
K.coat('#4a4654', '#57525f', '#8f8c96', 'fur', .006, .5, tone=.35, bellyw=.35, nose=None, mouthc='#7a4a55', rough=.85, marks=[legs, tailc('#6a5a68', lambda t: 0 * t + 1.), tailc('#c79aa2', rg), tailc('#2a2433', lambda t: smooth(.16, .02, t)), face, patch, lid, nose, lips, hands])
dk.ready()
# ============================================================ the faint. D: where every bone should look in the end, in the world
def face_to(bone, D): K.pose[bone] = dk.eul(D @ dk.world(dk.par[bone])[0].T)
YW = -10; AZ = np.radians(55); K.pose = {}   # flat on its back, the head rolled over onto its cheek with the ear under it, the tail let go
face_to('hips', rot(0, YW, 0) @ rot(0, 0, 184)); face_to('spine', rot(0, YW + 3, 0) @ rot(0, 0, 188)); face_to('chest', rot(0, YW + 8, 0) @ rot(0, 0, 196)); face_to('neck', rot(2, YW + 20, 0) @ rot(0, 0, 240)); face_to('head', rot(14, YW + 34, 0) @ rot(0, 0, 286))
for i, (pt, yw) in enumerate(((-36, 0), (-35, 6), (-5, 14), (0, 24), (0, 34))): face_to(f'tail{i}', rot(0, YW + yw, 0) @ rot(pt, 0, 0) @ rot(0, 0, (150, 105, 90, 90, 90)[i]))
def reach(limb, bone, off, pole): S0 = dk.world(limb[0])[1]; limb_to(limb, S0 + V(*off), pole)
CR_ = V(np.cos(AZ), 0, -np.sin(AZ)); CF_ = V(np.sin(AZ), 0, np.cos(AZ)); up = V(0, 1, 0); LR = lambda r, u_, f: tuple(CR_ * r + up * u_ + CF_ * f)   # right, up, towards us, as the camera sees it
reach(('faR', 'fbR', 'fcR'), 0, LR(-.030, .100, .060), LR(.6, .2, .5)); reach(('faL', 'fbL', 'fcL'), 0, LR(-.075, .105, .01), LR(-.8, .2, .1))
reach(('baR', 'bbR', 'bcR'), 0, LR(.045, .135, .045), LR(-.6, .2, .6)); reach(('baL', 'bbL', 'bcL'), 0, LR(.020, .145, -.005), LR(-.8, .2, -.2))
for q, r_ in (('fcR', 70), ('fcL', 60), ('bcR', 14), ('bcL', 18)): R9 = dk.world(dk.par[q])[0]; K.pose[q] = dk.eul(R9 @ rot(r_, 0, 0) @ R9.T)
face_to('ghost0', rot(0, 24, 0) @ rot(0, 0, 4)); face_to('ghost1', rot(0, 44, 0) @ rot(0, 0, -5)); face_to('ghosthead', rot(0, 46, 0) @ rot(6, 0, -9)); K.pose['ghostarmL'] = [-.2, 0, -.55]; K.pose['ghosthandL'] = [-.5, 0, -.3]
def front_only(fn, sg):   # the eye balls have no back: nothing of them shows through from behind
    def g(*a_): o = fn(*a_); m_ = o['n'][o['f']].mean(1) @ (ED * V(sg, 1, 1)); o['f'] = o['f'][m_ > -.10]; return o
    return g
EYS = [front_only(e_, sg) for e_, sg in zip(EYS, (1, -1))]
extras([ghost] + EYS + [strokes(lst=HL, edge=.15, root=.5, deep='#120f1a', main='#241f30', rim='#4a4458', hot='#7a7488', glow=.0, dry=.15, name='legs', strong=1., seed=3.), strokes(lst=HA, edge=.25, root=.75, deep='#2a2634', main='#5a5566', rim='#8f8a9e', hot='#cfcad4', glow=.0, dry=.18, name='fur', strong=1., seed=9.), strokes(lst=HF, thread=True, fade=.40, main='#cfc8c6', rim='#ece6de', hot='#fffaf2', glow=.0, name='face', strong=1., seed=4.), strokes(lst=HG, thread=True, main='#8f8a9e', rim='#d6d0d8', hot='#f3efe6', glow=.0, name='guard', seed=6.), strokes(lst=HW, thread=True, main='#3cb8b2', rim='#7fe0d6', hot='#c9fbf0', glow=.40, name='breath', seed=8., strong=.46), strokes(lst=HV, thread=True, main='#3cb8b2', rim='#8fe9dd', hot='#c9fbf0', glow=.8, name='silk', seed=3., strong=.90, fade=.02)])
def done(out, tex, skin, hard, sheet=None, res=.0040, tris=40000, head_tex=2.8):   # as in hero.py, but the draft of something this small needs a finer grid than 9 mm
    if os.environ.get('DRAFT'): res, tris = .0050, 34000
    K.eyes = []; K.finish(out, skin, hard, sheet, {}, tex, res=res, tris=tris, head_tex=head_tex); import json; json.dump(dict(H=float(K.H), hc=[float(q) for q in K.hc], lid='#3cb8b2', whole=['ghost', 'silk']), open(out + '.json', 'w'))
K.done = done
from wonder import wonder
wonder(K, trace='mist', heart=(0, .18, .09), pulse=.8, power='chest', reach=.25)
if __name__ == '__main__': K.save(res=.0040, tris=40000)
