"""POISON 2, stage 2. VIALCLAW, the half-grown Scorvial. One idea: an apprentice with its first own bottle, and it walks as if it were carrying soup.
All tail joints are still plain horn, only the last one has become glass: far too big, blown crooked, with a seam that never closed, so a little light and a little venom leak out.
One claw has shot up and is as big as the face, the other is still the small one from last year. It tiptoes on legs that are too long, so that nothing spills.
The mark of the family is the bottle: here one, wonky and full to the brim. The green breaks out under the shell only here and there."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import kit, struct
from plans import *
K = Beast('poison_02_s2'); GLOW = '#5a6a2a'; B = K.b.bone; rad = np.radians; PI = np.pi
DY, HS = .175, 1.52  # how high he stands on his legs; how much larger the face is than the old one
K.H = H = .50 * HS; HC0 = V(0, .315 + DY, .52); K.hc = V(0, .372 + DY, .545); K.S, K.L = .5, .6; h = K.h
for n_, p_, at_ in (('root', None, (0, 0, 0)), ('hips', 'root', (0, .29 + DY, -.40)), ('spine', 'hips', (0, .30 + DY, -.10)), ('chest', 'spine', (0, .30 + DY, .20)), ('head', 'chest', (0, .32 + DY, .32)), ('jaw', 'head', (0, .30 + DY, .62))): B(n_, p_, at_)
K.nk = [K.hc]; K.tail = [V(0, .35 + DY, -.5)] * 2
# ------------------------------------------------------------------ outline of the body: half width, top and lower edge of the armour at every z
ZS = [-.60, -.50, -.36, -.18, .02, .20, .40, .56]; WZ = PchipInterpolator(ZS, [.095, .140, .196, .238, .252, .240, .214, .184]); YT = PchipInterpolator(ZS, DY + np.array([.395, .415, .440, .460, .468, .462, .448, .425])); YB = PchipInterpolator(ZS, DY + np.array([.270, .262, .250, .240, .235, .235, .240, .245]))
for z0, z1, bn in ((.42, .20, 'chest'), (.20, 0., 'chest'), (0., -.20, 'spine'), (-.20, -.38, 'hips'), (-.38, -.55, 'hips')): K.b.slab(bn, V(0, .272 + DY, z0), V(0, .272 + DY, z1), WZ(z0) * .93, WZ(z1) * .93, V(0, 1, 0), .44, .05)
# ------------------------------------------------------------------ head: the face under the brow of the carapace
e, c = K._e, K._c
e('head', (0, -.03, .02), (.40, .17, .30), .06); e('head', (.17, -.030, .20), (.205, .128, .135), .06); e('head', (0, -.025, .250), (.080, .100, .105), .05); e('head', (.225, .055, .10), (.135, .078, .145), .05); e('head', (.30, -.10, .13), (.13, .10, .14), .05)
c('jaw', (.085, -.115, .26), (.078, -.150, .385), .088, .070, .02); e('jaw', (.078, -.158, .395), (.064, .060, .060), .02)
EC = V(.150, .000, .206); ECW, ERW = h(*EC), .148 * H; e('head', (.232, .050, .150), (.078, .055, .080), .05); K.b.cut('head', h(.222, .004, .356), V(.140, .102, .095) * H, .012 * H, rot(0, 22, 0)); e('head', tuple(EC), (.148, .148, .148), .004)  # first a socket, then the ball that lies in it
EYES['glass'] = [(-1.0, .04), (-.74, .44), (-.18, .62), (.44, .54), (.90, .22), (1.0, -.16), (.72, -.50), (.16, -.68), (-.42, -.62), (-.84, -.34)]
K.look('glass', at=(.205, .006, .338), look=(.37, .06, .93), size=.118, top='#4a9008', low='#e0fa48', glow=.60, slit=.33, tall=.80, tilt=-6, lid=0, iris=(.02, -.02, .84), pupil='#120a1c', lash='#1c1236')
_d = K.dec[-1]; _D = K.b.arrays(); _S = _d['shape']; _i = int(np.argmax(_S[:, 0])) + 1; LIDP = []
def lidrow(pts, up, r_, out, n=21, k=.010):  # the rim of the eye: the same chitin as the head, laid round the ball
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(_D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; R_ = r_ * H * (.55 + .45 * np.sin(np.pi * np.clip(np.linspace(0, 1, n) * .9 + .06, 0, 1)) ** .6); LIDP.append(q_)
    for i in range(n - 1): K.b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
lidrow(_S[:_i], .20, .019, .003); lidrow(_S[:_i], .36, .022, -.004, k=.016); lidrow(np.vstack([_S[_i - 1:], _S[:1]]), -.17, .015, .001); lidrow(np.vstack([_S[_i - 1:], _S[:1]]), -.34, .017, -.006, k=.02)
# ------------------------------------------------------------------ eight legs: four pairs, one gesture, opened like a fan
LEGS = [[(.155, .385, .28), (.350, .600, .390), (.545, .735, .500), (.690, .270, .650), (.720, .004, .690)], [(.175, .390, .16), (.395, .625, .205), (.620, .775, .262), (.790, .280, .335), (.820, .004, .350)],
        [(.175, .390, .04), (.395, .625, -.045), (.625, .775, -.130), (.800, .280, -.255), (.832, .004, -.285)], [(.160, .385, -.08), (.370, .610, -.250), (.565, .750, -.460), (.715, .275, -.700), (.745, .004, -.765)]]
LR = [(.058, .060, .034), (.033, .042, .023), (.021, .028, .0140), (.0135, .0155, .0060)]  # thin start, swelling, narrow joint: hard blades, the last one a dagger
for i, l in enumerate(LEGS):
    P = [V(*q) for q in l]; par = 'chest'
    for j in range(4):
        q = f'l{i}' + 'abcd'[j]; K.pair(q, par, P[j]); par = q; a, b_ = P[j], P[j + 1]; r0, rm, r1 = LR[j]; m = lerp(a, b_, .34) + V(0, .010 if j < 2 else 0, 0) + (unit(V(a[0], 0, a[2])) * .014 if j == 2 else 0); sd = unit(np.cross(b_ - a, V(0, 1, .01)))
        K.b.slab(q + 'R', a, m, r0 * .86, rm, sd, .62, .006 if j else .05); K.b.slab(q + 'R', m, b_, rm, r1, sd, .62, .010)
        if j < 3: K.b.ell(q + 'R', b_, V(1, 1, 1) * r1 * 1.22, .003)
# ------------------------------------------------------------------ arms of the claws (the hands are two different sculptures, below)
AR = [V(.145, .235 + DY, .44), V(.440, .330 + DY, .560), V(.540, .330 + DY, .800)]; K.pair('fa', 'chest', AR[0]); K.pair('fb', 'fa', AR[1]); K.pair('fc', 'fb', AR[2])
K.b.cap('faR', AR[0], lerp(AR[0], AR[1], .5), .055, .068, .05); K.b.cap('faR', lerp(AR[0], AR[1], .5), AR[1], .068, .050, .03); m = lerp(AR[1], AR[2], .48) + V(.012, .012, 0); K.b.cap('fbR', AR[1], m, .046, .074, .014); K.b.cap('fbR', m, AR[2], .074, .044, .03); K.b.ell('fbR', AR[2], V(.047, .047, .047), .012)
K.b.cap('chest', h(.29, -.060, -.07), h(.46, -.046, -.05), .110 * H, .090 * H, .05); K.b.cap('faR', h(.45, -.066, -.06), lerp(AR[0], AR[1], .62), .084 * H, .066, .045)  # the shoulder: soft skin that runs on under the edge of the shell, so nothing stands open when the arm moves
K.freeze()
# ------------------------------------------------------------------ colours of the added parts (the real pictures are painted further down)
for n_, col, k_ in (('plate', '#241a3c', {}), ('carap', '#241a3c', {}), ('chela', '#241a3c', {}), ('venom', '#8ef01f', {}), ('rib', ['#161022', '#33214f', '#6d5596'], dict(rough=.8)), ('cuff', ['#120d1e', '#2c1d48', '#5c4684'], dict(rough=.8)), ('lame', '#241a3c', {}), ('browp', '#241a3c', {}), ('bristle', ['#1a1226', '#6a5488', '#c9b6e6'], dict(rough=.8)), ('cord', ['#c07cff', '#e2c2ff'], dict(glow=.15)),
                    ('bub', ['#b9f54a', '#f0ffc4', '#ffffff'], dict(glow=.55, rough=.2)), ('tooth', ['#3f5418', '#a9a47e', '#ece4c8'], dict(rough=.62)), ('sting', ['#161022', '#2c1d48', '#54387e', '#9ad83c', '#efffb0'], dict(rough=.6, glow=(0, .25))), ('drop', ['#7fdc14', '#d2ff4a', '#f6ffc4'], dict(glow=.6, rough=.15)), ('claw', ['#33214f', '#171022', '#0c0814'], dict(rough=.62)), ('eyelet', '#0a0812', {})): K.pal(n_, col, **k_)
# ------------------------------------------------------------------ armour: one surface S(a, t), a = side to side, t = front to rear, given a round rim
jag = lambda a, k: .0052 * np.sin(a * 17 + 2.1 * k) + .0040 * np.sin(a * 41 + 1.3 * k) + .0060 * np.clip(np.sin(a * 11.3 + 4.7 * k) - .72, 0, 1) * 3  # chips in an old edge
def shellplate(S, th, pal, bone, na=31, nt=11, t0=0., lip=0):  # lip: the front edge is closed and round too, the higher the number the shorter the rounding
    a = np.sin(np.linspace(-1, 1, na) * PI / 2 * .985); t = t0 + (1 - t0) * np.sin(np.linspace(0, 1, nt) * PI / 2) ** 1.0; t = np.r_[0, .004, .014, .032, .06, .10, .16 + .84 * np.sin(np.linspace(0, 1, nt - 6) * PI / 2)] if lip else t; A_, T_ = np.meshgrid(a, t, indexing='ij'); X = S(A_, T_); e_ = 1e-3; du = S(np.clip(A_ + e_, -1, 1), T_) - S(np.clip(A_ - e_, -1, 1), T_); dv = S(A_, np.clip(T_ + e_, 0, 1)) - S(A_, np.clip(T_ - e_, 0, 1)); N_ = unit3(np.cross(dv, du)); N_ = N_ * np.sign((N_ @ V(0, 1, .0)).sum()); w = th * np.sqrt(np.clip(1 - np.abs(A_) ** 14, 0, 1)) * np.sqrt(np.clip(1 - T_ ** 20, 0, 1)); w = w * (np.sqrt(np.clip(1 - np.clip(1 - T_ / .06, 0, 1) ** 2, 0, 1)) * np.clip(1 - np.abs(A_) ** 7, 0, 1) ** .5 if lip else 1.); w[[0, -1]] = 0; w[:, -1] = 0; w[:, 0] = 0 if lip else w[:, 0]
    v = np.concatenate([(X + N_ * w[..., None]).reshape(-1, 3), (X - N_ * w[..., None]).reshape(-1, 3)]); n0 = na * nt; f = []
    for i in range(na - 1):
        for j in range(nt - 1): p, q, r_, s_ = i * nt + j, (i + 1) * nt + j, i * nt + j + 1, (i + 1) * nt + j + 1; f += [[p, r_, q], [q, r_, s_], [n0 + p, n0 + q, n0 + r_], [n0 + q, n0 + s_, n0 + r_]]
    f = np.array(f); g = f[(na // 2 * (nt - 1) + nt // 2) * 4]; nn = np.cross(v[g[1]] - v[g[0]], v[g[2]] - v[g[0]]); f = f if nn[1] > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.tile(T_.ravel() * .999, 2) + 2 * K.T(pal), np.concatenate([np.abs(A_).ravel(), np.abs(A_).ravel() + 2])]), 8, bone, False))
def arch(a, z, up=0.):
    """Point on the armour: a flat, broad vault with a soft keel."""
    f_ = np.abs(a) * PI / 2; w, y0, y1 = WZ(z) + up * .8, YB(z), YT(z) + up; return np.stack([np.sign(a) * w * np.sin(f_) ** .86, y0 + (y1 - y0) * np.cos(f_) ** .70 + .010 * np.exp(-(a / .075) ** 2), z], -1)
TZ = [.245, .150, .045, -.065, -.175, -.280, -.375, -.470, -.565]  # seven back plates (and one short last one), each slides under the one before
for i in range(8):
    z0, z1 = TZ[i] + .045, TZ[i + 1]
    def S(a, t, z0=z0, z1=z1, i=i): edge = -.020 * (1 - a * a) - .040 * np.exp(-((np.abs(a) - .90) / .085) ** 2) * (1 - .06 * i); z = z0 + (z1 - z0) * t + edge * t ** 3 + jag(a, i) * t ** 6; return arch(a, z, -.010 + .046 * t ** 1.5)
    shellplate(S, .0100, 'plate', 'chest' if i < 1 else 'spine' if i < 4 else 'hips', na=33, nt=8)
# the carapace: vault over the head, two brow lobes with the notch between them, front edge bent down like the peak of a cap
def carap(a, t):
    aa = np.abs(a); zf = .700 - .060 * np.exp(-(a / .10) ** 2) - .120 * aa ** 2.6; z = zf + (.215 - zf) * t - .035 * np.exp(-((aa - .90) / .09) ** 2) * t ** 4; fr = smooth(.36, 0., t); p = arch(a * (1 - .34 * smooth(.80, .02, t)), np.minimum(z, .56), -.004 + .022 * t ** 2); p[..., 2] = z; k_ = smooth(1.0, .30, t)[..., None]
    lobe = np.exp(-((aa - .24) / .20) ** 2); p[..., 1] += fr * (.030 * lobe - .040 * np.exp(-(a / .13) ** 2) - .012) - .050 * smooth(.16, 0., t) ** 1.6 - .006 * smooth(.34, 0., t) * smooth(.05, .16, aa) * smooth(.95, .24, aa); return lerp(p, K.hc + (p - HC0) * HS, k_)
shellplate(carap, .012, 'carap', 'head', na=41, nt=22, lip=1)
# the brow: three worn plates on each side that lie over each other like roof tiles, the inner one on top
for k, (a0, a1, t1, up_) in enumerate(((.600, .900, .28, .004), (.330, .690, .32, .012))):
    for sd in (1, -1):
        def T3(a, t, a0=a0, a1=a1, t1=t1, up_=up_, sd=sd, k=k): m_ = (a0 + a1) / 2 - .10 * (a1 - a0) * t; w_ = (a1 - a0) / 2 * (1 - .62 * t ** 2.4) * (1 - .10 * (1 - t) ** 6); A_ = m_ + a * w_; q = carap(sd * A_, np.clip(.105 + t * t1 * (1 + 1.6 * jag(a * 1.3, k + 3)), 0, 1)); o = q - (K.hc + (V(sd * .16, .325 + DY, .43) - HC0) * HS); return q + unit3(o.reshape(-1, 3)).reshape(o.shape) * ((up_ + .006 + .007 * t * (1 - np.abs(a) ** 3)) * HS)[..., None]
        shellplate(T3, .0165, 'browp', 'head', na=19, nt=17, lip=1)
# ------------------------------------------------------------------ small eyes, a row of three at each side, and the two little pincers of the mouth
EYL, FANGD = [], []
for q, r_ in (((.40, .000, .270), .0138), ((.425, -.046, .238), .0108), ((.435, -.084, .200), .0084)): p, n = K.hit(h(0, q[1], q[2] - .12), V(q[0], .0, .12), .4); K.ball(p - n * r_ * .38, r_, 'eyelet', 'head'); EYL.append((p - n * r_ * .38, n, r_)); K.ringof(p + n * r_ * .16, r_ * 1.14, r_ * .30, 'claw', 'head', axis=tuple(n), mirror=True, n=11)
for q, w_ in (([(.100, -.150, .420), (.112, -.190, .452), (.094, -.232, .462), (.060, -.252, .450)], (.036, .032, .020, .002)), ([(.050, -.155, .425), (.044, -.186, .450), (.034, -.212, .452), (.022, -.224, .440)], (.026, .021, .013, .002))): K.hard2([h(*z) for z in q], np.array(w_) * H, 'claw', 'jaw', n=16, seg=10); r_ = (.0070, .0050)[w_[0] < .03]; q_ = h(*q[-1]); FANGD.append((q_ - V(0, r_ * 1.75, 0), r_ * 1.05))
for x0, y0, z0, r1 in ((.080, -.118, .330, 6), (.078, -.150, .390, 9)):
    for a in np.linspace(-1.9, 1.9, r1): p, n = K.hit(h(x0, y0, z0), V(np.sin(a), -np.cos(a) * .9 + .25, .42), .2); L_ = .030 * (1 + .35 * np.sin(a * 5 + z0 * 40)); K.hard2([p - n * .004, p + n * L_ * .5 + V(0, -.002, .003), p + n * L_ + V(0, -.012, .010)], [.0021, .0014, .0003], 'bristle', 'jaw', n=5, seg=4)
# ------------------------------------------------------------------ the claws: each is its own little sculpture in its own space (x: across the pincer, y: thickness, z: forward)
CL = {}
def chela(prims, o, R, bone, name, res=.0052, tris=7000):
    from skimage.measure import marching_cubes
    q = kit.Body(); prims(q); A2 = q.arrays(); lo, hi = V(-.20, -.13, -.06), V(.20, .13, .66); n = np.ceil((hi - lo) / res).astype(int); g = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * res for i in range(3)], indexing='ij'), -1).reshape(-1, 3); d = field(A2, g + V(1, 0, 0)).reshape(n); v, f, _, _ = marching_cubes(d, 0.); v = v * res + lo; f = f[:, ::-1]; v, f = kit.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=tris, agg=2); v = v.astype(float); vol = np.einsum('ij,ij->i', v[f[:, 0]], np.cross(v[f[:, 1]], v[f[:, 2]])).sum(); f = f if vol > 0 else f[:, ::-1]
    CL[name] = (V(*o), R, A2); K.parts.append(((V(*o) + v @ R.T * CS, f, np.c_[np.full(len(v), .5) + 2 * K.T('chela'), np.full(len(v), dict(crP=0., crF=.1, cuP=.2, cuF=.3)[name])]), 8, bone, False))
CS = 1.32
def frame(d, x): d = unit(V(*d)); x = unit(V(*x) - d * np.dot(V(*x), d)); return np.stack([x, np.cross(d, x), d], 1)
def fing(q, pts, rr, flat, k=.02, m=26):
    C = catmull([V(*p) + V(1, 0, 0) for p in pts], m); R_ = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(rr)), rr)
    for i in range(m - 1): q.slab('x', C[i], C[i + 1], R_[i], R_[i + 1], V(0, 1, 0), flat, k if i < 3 else .0015)
CRF, CRM = [(-.050, 0, .19), (-.098, 0, .285), (-.092, 0, .375), (-.020, 0, .452)], [(.058, 0, .185), (.112, 0, .275), (.104, 0, .365), (.030, 0, .440)]; CUF, CUM = [(-.030, 0, .16), (-.075, 0, .285), (-.078, 0, .420), (-.010, 0, .560)], [(.034, 0, .155), (.090, 0, .275), (.096, 0, .405), (.034, 0, .540)]
def grains(q, pts, rr, sg, n, r, t0=.03, t1=.80):
    C = catmull([V(*p) + V(1, 0, 0) for p in pts], 60); T = unit3(np.gradient(C, axis=0)); R_ = np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(rr)), rr)
    for i, t in enumerate(np.linspace(t0, t1, n)): j = int(t * 59); out = unit(np.cross(T[j], V(0, 1, 0))) * sg; q.ell('x', C[j] + out * R_[j] * .93, V(1, 1, 1) * r * (1.05 - .55 * t) * (1 + .22 * (i % 2)), .005)
def cr_palm(q):
    q.ell('x', V(1.0, 0, .125), V(.118, .088, .135), .04); q.ell('x', V(.955, 0, .160), V(.078, .078, .105), .008); grains(q, CRF, (.056, .046, .036, .005), 1, 9, .0145)
    for i in range(7): a_ = -.95 + .34 * i; [q.ell('x', V(1.055 + .012 * np.sin(a_), .066 * y_, .125 + .110 * np.sin(a_)), V(1, 1, 1) * .0125, .005) for y_ in (1, -1)]
    q.ell('x', V(1.0, 0, .020), V(.094, .078, .036), .006); q.cap('x', V(1, 0, -.012), V(1, 0, .05), .040, .055, .04); fing(q, CRF, (.056, .046, .036, .005), .92, .045)
def cr_fin(q): fing(q, CRM, (.044, .042, .032, .005), .92); grains(q, CRM, (.044, .042, .032, .005), -1, 8, .0135)
def cu_palm(q): q.ell('x', V(1.0, 0, .100), V(.066, .056, .120), .04); q.ell('x', V(1.0, 0, .018), V(.060, .052, .030), .006); grains(q, CUF, (.036, .031, .022, .003), 1, 13, .0095); q.cap('x', V(1, 0, -.012), V(1, 0, .05), .038, .046, .04); fing(q, CUF, (.036, .031, .022, .003), .78, .04)
def cu_fin(q): fing(q, CUM, (.030, .029, .020, .003), .78); grains(q, CUM, (.030, .029, .020, .003), -1, 13, .0090)
RC, RU = frame((-.05, .80, .60), (1, .16, .06)), frame((-.62, .46, .64), (.35, .90, -.10)); oR, oL = AR[2], AR[2] * V(-1, 1, 1)
# the cutter is built folded up, so the game reads it as an arm, and the pose opens it out to the side
d0, d1 = unit(V(-.20, .86, .47)), RU[:, 2]; w = np.cross(d0, d1); WX = np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]]); RO = np.eye(3) + WX + WX @ WX / (1 + d0 @ d1); RU = RO.T @ RU; RC, RU = RC * 1.42, RU * .74; OPEN = [float(np.arctan2(RO[2, 1], RO[2, 2])), float(-np.arcsin(RO[2, 0])), float(np.arctan2(RO[1, 0], RO[0, 0]))]
for s_, o, R, m in (('R', oR, RC, CRM[0]), ('L', oL, RU, CUM[0])): B('fd' + s_, 'fc' + s_, o + R @ V(*m) * CS)
chela(cr_palm, oR, RC, 'fcR', 'crP', tris=5600); chela(cr_fin, oR, RC, 'fdR', 'crF', tris=2900); chela(cu_palm, oL, RU, 'fcL', 'cuP', tris=4600); chela(cu_fin, oL, RU, 'fdL', 'cuF', tris=2700)
def saw(pts, rr, o, R, bone, sg, n, L_, w, rake, blunt):
    """Teeth along the inner edge of a finger, in even steps, growing smaller to the tip."""
    C = catmull([V(*p) for p in pts], 60); T = unit3(np.gradient(C, axis=0)); R_ = np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(rr)), rr)
    for t in np.linspace(.26, .90, n): j = int(t * 59); k_ = 1.12 - .62 * t; inn = -unit(np.cross(T[j], V(0, 1, 0))) * sg; p = C[j] + inn * R_[j] * .80; d = unit(inn - T[j] * rake); l = L_ * k_; q = [p, p + d * l * .45, p + d * l * .82, p + d * l]; K.hard2([o + R @ z * CS for z in q], np.array([w, w * .94, w * .66, w * .16] if blunt else [w, w * .62, w * .26, w * .04]) * k_ * CS * np.linalg.norm(R[:, 0]), 'tooth', bone, False, n=9 if blunt else 6, seg=10 if blunt else 8)
for pts, rr, sg, bn in ((CRF, (.056, .046, .036, .005), 1, 'fcR'), (CRM, (.044, .042, .032, .005), -1, 'fdR')): saw(pts, rr, oR, RC, bn, sg, 6, .030, .0165, .15, True)
for pts, rr, sg, bn in ((CUF, (.036, .031, .022, .003), 1, 'fcL'), (CUM, (.030, .029, .020, .003), -1, 'fdL')): saw(pts, rr, oL, RU, bn, sg, 13, .030, .0095, .75, False)
# ------------------------------------------------------------------ the tail: five flasks and the great drop, held in keels of horn, curled into a ring
FI = np.linspace(-97, -455, 15); RR_ = np.interp(FI, [-455, -350, -240, -97], [.250, .372, .405, .425]); TL = catmull([V(0, .345 + DY, -.46), V(0, .335 + DY, -.55)] + [V(0, .760 + DY + r_ * np.sin(rad(f_)), -.61 + r_ * np.cos(rad(f_))) for f_, r_ in zip(FI, RR_)], 900); TS = 1.10; TB = V(0, .335 + DY, -.55); TL = TB + (TL - TB) * V(1, TS, TS); al = np.r_[0, np.cumsum(np.linalg.norm(np.diff(TL, axis=0), axis=1))]; ats = lambda s_: np.array([np.interp(s_, al, TL[:, i]) for i in range(3)])
SEG = [.085, .330, .575, .815, 1.050, 1.270, 1.660]; SEG = [q * TS for q in SEG]; RB = [.094, .092, .089, .085, .080, .232]; J = [ats(s_) for s_ in SEG]; LV = [.70, .62, .66, .60, .56, .84]; GL = []
for i in range(6): B(f'tail{i}', f'tail{i-1}' if i else 'hips', J[i])
K.b.cap('hips', V(0, .325 + DY, -.50), J[0], .098, .074, .05); K.freeze()
prof = lambda t, R0, last=False: .062 + (R0 - .062) * np.clip(np.sin(PI * np.clip(t, 0, 1) ** (.92 if not last else .80)), 0, 1) ** .72 * (1 - (.0 if not last else .10) * t)
def lathe(a, b_, r, nt=30, ns=40, u=None):
    """Surface of revolution between two points; r: function of t. Returns points (nt x ns), t and angle, and faces."""
    d = unit(b_ - a); u = V(1, 0, 0) if u is None else u; u = unit(u - d * np.dot(u, d)); w = np.cross(d, u); t = np.linspace(0, 1, nt); th = np.arange(ns) / ns * 2 * PI; rr = r(t); v = a + d * (t * np.linalg.norm(b_ - a))[:, None, None] + (u[None] * np.cos(th)[:, None] + w[None] * np.sin(th)[:, None])[None] * rr[:, None, None]; f = []
    for i in range(nt - 1):
        for j in range(ns): k = (j + 1) % ns; p, q, m_, o = i * ns + j, i * ns + k, (i + 1) * ns + j, (i + 1) * ns + k; f += [[p, q, m_], [q, o, m_]]
    f = np.array(f); v = v.reshape(-1, 3); g = f[nt // 2 * ns * 2]; nn = np.cross(v[g[1]] - v[g[0]], v[g[2]] - v[g[0]]); mid = lerp(a, b_, .5); f = f if np.dot(nn, v[g[0]] - mid) > 0 else f[:, ::-1]; return v, f, np.repeat(t, ns), np.tile(th, nt)
def wonk(v, a, b_):  # blown crooked: the belly hangs to one side, one shoulder is dented
    d = b_ - a; l = np.linalg.norm(d); d = d / l; o = v - a; t = np.clip(o @ d / l, 0, 1); q = o - (t * l)[:, None] * d; s_ = np.sin(PI * t) ** 1.4; dn = unit(V(.86, -.10, .50)); r_ = np.linalg.norm(q, axis=1) + 1e-6; den = np.exp(-((t - .34) / .16) ** 2) * np.clip(-(q @ dn) / r_, 0, 1) ** 3; return a + (t * l)[:, None] * d + q * (1 - .34 * den)[:, None] + dn * (.052 * s_)[:, None]
def pearl(p, r_, pal, bone):  # a small ball that costs little
    n, m = 6, 8; a, b = np.linspace(-PI / 2, PI / 2, n), np.arange(m) / m * 6.283; v = np.stack([np.outer(np.cos(a), np.cos(b)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(b))], 2).reshape(-1, 3) * r_ + p; f = [[i * m + j, (i + 1) * m + j, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)] + [[i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m] for i in range(n - 1) for j in range(m)]; K.parts.append(((v, np.array(f), np.c_[np.repeat(np.linspace(0, .99, n), m) + 2 * K.T(pal), np.zeros(n * m)]), 8, bone, False))
def lame(a, b_, ra, rb, bone, ns, arm):
    v, f, t, th = lathe(a, b_, lambda t: np.interp(t, [0, .10, .78, .93, 1.], [ra * .92, ra, rb * 1.05, rb * 1.09, rb * .90]), 7, ns); K.parts.append(((v, f, np.c_[t * .999 + 2 * K.T('lame'), np.full(len(v), arm)]), 8, bone, True))
for a, b_, bn, rr in ((AR[0], AR[1], 'faR', (.060, .073, .074, .064)), (AR[1], AR[2], 'fbR', (.052, .073, .080, .062))):
    for j, (t0, t1) in enumerate(((.66, .97), (.40, .74), (.14, .48))): off = V(.012, .012, 0) * (bn == 'fbR') * np.sin(PI * (t0 + t1) / 2); lame(lerp(a, b_, t0) + off, lerp(a, b_, t1) + off, rr[2 - j] * 1.02, rr[3 - j] * 1.07, bn, 20, 1.)
for i, l in enumerate(LEGS):
    P = [V(*q) for q in l]
    for j in (0, 1, 2):
        a, b_ = P[j], P[j + 1]; r1 = LR[j][2]; d = unit(b_ - a); bn = f'l{i}' + 'abc'[j] + 'R'; o_ = unit(V(P[2][0], 0, P[2][2]) * V(1, 0, 1) + V(0, .9, 0)); o_ = unit(o_ - d * (o_ @ d)); q0 = b_ - d * r1 * .9 + o_ * r1 * .9; L_ = (.030, .070, .034)[j]
        K.hard2([q0 - o_ * .010 - d * .012, q0 + o_ * L_ * .42 + d * L_ * .12, q0 + o_ * L_ * .80 + d * L_ * .52, q0 + o_ * L_ + d * L_ * 1.05], np.array([.0165, .0115, .0062, .0006]) * (1., 1.15, .8)[j], 'claw', bn, n=9, seg=7)
        if j: w = P[2] - P[1]; un = unit(np.cross(d, unit(np.cross(d, V(P[2][0], 0, P[2][2]))))); un = un * np.sign(un @ V(-P[2][0], -.6 * (j == 1), -P[2][2])); [K.hard2([lerp(a, b_, t) + un * lerp(LR[j][1], r1, t) * .75, lerp(a, b_, t) + un * (lerp(LR[j][1], r1, t) + .012 * (1.2 - .5 * t)) + d * .010, lerp(a, b_, t) + un * (lerp(LR[j][1], r1, t) + .021 * (1.2 - .5 * t)) + d * .026], [.0058, .0036, .0004], 'claw', bn, n=5, seg=5) for t in ((.40, .56, .72) if j == 1 else (.34, .47, .60, .73))]
    a, b_ = P[3], P[4]; K.hard2([lerp(a, b_, .30), lerp(a, b_, .52), lerp(a, b_, .78), b_], [.0150, .0135, .0085, .0012], 'claw', f'l{i}dR', n=14, seg=9)
TC = TB + (V(0, .760 + DY, -.61) - TB) * TS; LIGHT = unit(V(.55, .62, .56)); rg = np.random.default_rng(4)
for i in range(6):
    a, b_ = J[i], J[i + 1]; d = unit(b_ - a); l = np.linalg.norm(b_ - a); bn = f'tail{i}'; last = i == 5; a1, b1 = a + d * .030, b_ - d * (.022 if not last else .0); r = lambda t: prof(t, RB[i], last); inn = unit(np.cross(d, V(1, 0, 0))); inn = inn if np.dot(inn, TC - lerp(a, b_, .5)) > 0 else -inn
    if last: g0 = lathe(a1, b1, r, 20, 24, LIGHT); GL.append(((wonk(g0[0], a1, b1),) + g0[1:], bn, b1 - a1))
    else: g0 = lathe(a - d * .004, b_ + d * .012, lambda t: np.interp(t, [0, .10, .34, .62, .84, .95, 1], np.array([.62, .84, .96, 1., .93, .80, .60]) * RB[i]), 17, 24); K.parts.append(((g0[0], g0[1], np.c_[g0[2] * .999 + 2 * K.T('cuff'), np.zeros(len(g0[0]))]), 8, bn, False))
    # venom with a level surface
    q0, q1 = lerp(a1, b1, .05), lerp(a1, b1, .95); v, f, t, th = lathe(q0, q1, lambda t: np.maximum(prof(.05 + .9 * t, RB[i], last) - .017, .004) * np.sqrt(np.clip(1 - np.abs(2 * t - 1) ** 9, 0, 1)), 17, 22); lo, hi = v[:, 1].min(), v[:, 1].max(); lv = lerp(lo, hi, LV[i]); depth = np.clip((v[:, 1] - lo) / (lv - lo), 0, 1); v[:, 1] = np.minimum(v[:, 1], lv); v = wonk(v, a1, b1) if last else v; v[:, 1] = np.minimum(v[:, 1], lv); (K.parts.append(((v, f, np.c_[depth * .998 + 2 * K.T('venom'), np.full(len(v), i * .1)]), 8, bn, False)) if last else 0)
    # bubbles: a few pearls that rest under the glass and a froth on the surface
    for z in range(11 if last else 0):
        th_ = rg.uniform(0, 6.283); t_ = rg.uniform(.2, .8); up_ = V(1, 0, 0); w = np.cross(d, up_); o_ = unit(up_ * np.cos(th_) + w * np.sin(th_)); r_ = rg.choice([.007, .0105, .015]); p = lerp(a1, b1, t_) + o_ * (r(t_) - .013 - r_ * .45)
        if p[1] < lv + .004: pearl(p, r_, 'bub', bn)
    # joint: a flared cuff in front of every flask
    if last: cu = lathe(a - d * .030, a + d * .048, lambda t: np.interp(t, [0, .10, .38, .60, .82, .96, 1], np.array([.030, .058, .068, .060, .072, .066, .050]) * 1.22), 11, 20); K.parts.append(((cu[0], cu[1], np.c_[cu[2] * .999 + 2 * K.T('cuff'), np.zeros(len(cu[0]))]), 8, bn, False))
    # keels: four ribs of horn that hold the glass, the inner pair ends in a tooth
    if not last:
        o_ = -inn; K.hard2([lerp(a, b_, .55) + o_ * RB[i] * .84, lerp(a, b_, .80) + o_ * RB[i] * 1.12, b_ + o_ * RB[i] * 1.30 + d * .012, b_ + o_ * RB[i] * 1.36 + d * .050], [.024, .018, .009, .0008], 'rib', bn, False, n=11, seg=8)  # one tooth on the back of every joint
    else:
        for an in (0, 72, 144, 216, 288): o_ = unit(inn * np.cos(rad(an)) + V(1, 0, 0) * np.sin(rad(an))); tt = np.linspace(0, .62, 7); K.hard2(list(wonk(np.array([a1 + d * (t * l) + o_ * (r(t) + .003) for t in tt]), a1, b1)), [.022, .020, .017, .014, .011, .007, .001], 'rib', bn, False, n=16, seg=7)
# the sting: horn that grows out of the last drop and turns to clear green at the point, where one drop waits
e_ = [ats(s_ * TS) for s_ in (1.635, 1.70, 1.79, 1.90, 2.00, 2.08)]; K.hard2(e_, [.082, .064, .044, .027, .0135, .0014], 'sting', 'tail5', False, n=44, seg=20); q_ = e_[-1]; r_ = .0215; K.hard2([q_ + V(0, .004, .004), q_ + V(0, -r_ * .5, 0), q_ + V(0, -r_ * 1.2, 0), q_ + V(0, -r_ * 2.0, 0), q_ + V(0, -r_ * 2.6, 0), q_ + V(0, -r_ * 2.95, 0)], [.002, .006, r_ * .62, r_, r_ * .72, r_ * .05], 'drop', 'tail5', False, n=22, seg=14)
# ------------------------------------------------------------------ paint
ink, ink2, vio, pur, lil, pale = [hexc(q) for q in ('#171127', '#2c1e4c', '#53308c', '#8a3fe0', '#c79bff', '#eadcff')]
def drop(x, y, w):  # a drop on its side: round in front (y = -1), drawn out to a point behind (y = 1). < 1 is inside
    y = np.asarray(y); k = np.sqrt(np.clip(1 - y * y, 0, 1)) * (1 - .62 * smooth(-.6, 1., y)); return np.where(np.abs(y) < 1, np.abs(x) / (w * k + 1e-4), 9.)
def stain(c, m, core='#7a2fd4', lite='#b56bff', line='#dcbcff', y=None):
    c = c * (1 - .45 * smooth(1.7, 1.0, m))[:, None]; q = mix(hexc(core), hexc(lite), smooth(1., -1., y) if y is not None else smooth(1, 0, m)); q = mix(q, hexc(line), smooth(.72, .84, m)); return mix(c, q, smooth(1.05, .93, m))
LN = []; LT = []
for i, l in enumerate(LEGS):
    P = np.array(l)
    for j in range(4): q = np.linspace(0, 1, 30); LN.append(P[j] + (P[j + 1] - P[j]) * q[:, None]); LT.append(np.c_[np.full(30, i), j + q])
q = np.linspace(0, 1, 40); LN += [AR[0] + (AR[1] - AR[0]) * q[:, None], AR[1] + (AR[2] - AR[1]) * q[:, None]]; LT += [np.c_[np.full(40, 9), q], np.c_[np.full(40, 9), 1 + q]]; LP = np.vstack(LN); LG = np.vstack([np.gradient(z, axis=0) for z in LN]); LG = unit3(LG); LX = unit3(np.cross(LG, V(0, 1, 0))); LU = np.cross(LX, LG); LS = np.concatenate([np.full(len(z), np.linalg.norm(z[-1] - z[0])) for z in LN]); LK, LT = cKDTree(LP), np.vstack(LT)
EDGE, GLO = hexc('#8f7cb4'), hexc('#a8f02c'); FILM = ['#0b3a34', '#167a56', '#2b2a7c', '#8e2680', '#4a1660', '#0f6a50', '#0b3a34']
def shell(P, N, c, hm, ro, k, hollow, wear):
    """Old shell: matt, fine pores, scratches, a dusty bloom as on a dark plum, an oily film deep in the hollows, and edges that are chipped and worn pale. k: where it is shell."""
    a = noise3(P, 48., 2); b_ = noise3(P + 9., 130., 2) - .5; w = noise3(P + 4., 8., 3) - .5; g = noise3(P + 2., 24., 3); pit = smooth(.60, .70, a) * k; hollow = np.clip(hollow, 0, 1); wear = np.clip(wear, 0, 1)
    c = mix(c, hexc('#75639f'), .34 * k) if c.mean() < .5 else c; c = c * (1 + (.22 * b_ + .55 * w) * k)[:, None]; dust = k * smooth(.05, .45, hollow + .5 * w) * smooth(1.05, .55, hollow) * (.55 + .9 * g); c = mix(c, hexc('#75699c'), np.clip(.17 * dust, 0, .3))
    fk = k * smooth(.42, .95, hollow + .30 * w); ph = (noise3(P + 6., 9., 2) * 2.6 + hollow * 1.1) % 1; c = mix(c, ramp(FILM, ph) * (.75 + .5 * g)[:, None], .52 * fk); c = c * (1 - .42 * pit)[:, None]
    R_ = Rot3; sc = np.maximum(smooth(.745, .80, noise3((P @ R_) * V(9, 260, 260), 1., 2)), smooth(.755, .81, noise3((P @ R_.T) * V(260, 11, 260) + 3, 1., 2))) * k * (1 - hollow) * smooth(.52, .66, noise3(P + 15., 7., 2) + .30 * np.clip(wear, 0, 1)); c = mix(c, hexc('#7a6ba0'), .30 * sc)  # scratches only where he really rubs against the stone
    nk = smooth(.40, .56, noise3(P + 1., 105., 3)); co = smooth(.50, .62, noise3(P + 8., 62., 3)) * smooth(.0, .5, wear); c = mix(c, hexc('#3f6a44'), .40 * co * k); e_ = wear * nk * (1 - .6 * co) * k; c = mix(c, EDGE, .55 * e_ * wear)
    hm = hm - .0024 * pit + .0007 * b_ * k - .0007 * sc - .0018 * co * k - .0012 * wear * (1 - nk) * k; ro = lerp(ro, np.clip(.87 + .10 * w + .05 * pit - .30 * e_ - .20 * fk, .52, .96), k); return c, hm, ro
_a = rad(31); Rot3 = np.array([[np.cos(_a), 0, np.sin(_a)], [0, 1, 0], [-np.sin(_a), 0, np.cos(_a)]]) @ np.array([[1, 0, 0], [0, np.cos(.7), -np.sin(.7)], [0, np.sin(.7), np.cos(.7)]])
def window(P, c, hm, ro, em, m, y, br, sd=0.):
    """A drop of clear horn in the shell: behind it the venom turns. m < 1 is inside, br: how bright."""
    if m.min() > 1.25: return c, hm, ro, em
    br = np.reshape(np.broadcast_to(br, (len(P),)), (-1, 1)) * (.06 + 1.15 * smooth(.48, .58, noise3(P + 40., 4.2, 2)))[:, None]
    ins = smooth(.88, .78, m); lip = smooth(1.16, .98, m) * smooth(.78, .90, m); n1 = noise3(P + sd, 15., 3); n2 = noise3(P + V(0, .05, 0) + .05 * np.stack([n1, 0 * n1, n1], 1), 30., 3); band = .5 + .5 * np.sin(20 * n1 + 9 * n2); L_ = np.clip(smooth(.92, .30, m) * (.42 + .58 * band) + .10 * y * (np.abs(y) < 1), 0, 1); q = ramp(['#0a1f12', '#1f5c10', '#64bf16', '#c2f43c', '#f2ffb0'], L_); bb = smooth(.735, .77, noise3(P + 5., 62., 1)) * smooth(.80, .6, m); q = mix(q, hexc('#f4ffc4'), .8 * bb)
    c = c * (1 - .55 * smooth(1.7, 1.05, m) * (m > .8))[:, None]; c = mix(c, EDGE * .62, .75 * lip * smooth(.35, .6, noise3(P, 55., 2) + .15)); c = mix(c, q, ins); em = mix(em, q * (.16 + .62 * L_)[:, None] * np.reshape(br, (-1, 1)), ins) + GLO * (.07 * np.reshape(br, (-1, 1)) * smooth(1.7, 1.0, m)[:, None] * (1 - ins)[:, None]); hm = hm + .0045 * lip - .0040 * ins; return c, hm, lerp(ro, .34, ins), em
def vein(P, c, em, hm, d, br, w=.0042):  # a thin channel of venom under the shell: a bright thread, and its light in the shell round it
    br = br * (.10 + 1.25 * smooth(.46, .60, noise3(P + 40., 4.2, 2))); d = np.abs(d + .0045 * (noise3(P + 11., 20., 2) - .5) * 2); w = w * (.7 + .8 * noise3(P + 12., 16., 2)); core = smooth(w * 1.25, w * .45, d); halo = np.exp(-(d / (w * 3.6)) ** 2); pu = .62 + .55 * noise3(P + 13., 11., 2); c = mix(c * (1 - .35 * halo * (1 - core))[:, None], hexc('#d2f85a'), core * np.clip(br * 1.2, 0, 1)); return c, em + (hexc('#c8ff4a') * (core * .85)[:, None] + GLO * (.17 * halo)[:, None]) * (br * pu)[:, None], hm - .0016 * core
def armway(P):  # distance from the channel that runs down the upper side of the arm, and how far down
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d, j = LKA.query(A, workers=-1); j = j + 240 * 2 * 0; o_ = A - LPA[j]; s = LTA[j]; return np.where((o_ * LUA[j]).sum(1) > 0, (o_ * LXA[j]).sum(1) - .016 * np.sin(s * 6.5), 9.), s
_n = len(LP) - 80; LPA, LUA, LXA, LTA = LP[_n:], LU[_n:], LX[_n:], LT[_n:, 1]; LKA = cKDTree(LPA); BODY = K.base; LIDT = [cKDTree(catmull(q_, 90)) for q_ in LIDP]
def _skin(P, N):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; em = np.zeros((n, 3)); hm = np.zeros(n); big = noise3(P, 5., 3) - .5; ro = np.full(n, .84); occ = np.clip(1 - field(BODY, P + N * .032) / .032, 0, 1); wear = np.zeros(n)
    # soft skin between the armour: folds that follow the plates
    c = mix(hexc('#2c1d44'), hexc('#4d3a6c'), smooth(.10, -.9, N[:, 1] + .4 * big)); fo = np.sin(P[:, 2] * 118 + 2. * np.abs(P[:, 0]) * 9); c = c * (1 + .16 * fo)[:, None]; hm += .0030 * fo; c = c * (.62 + .38 * smooth(.36, .24, P[:, 1] - DY))[:, None]
    # legs and arms: black violet, a little paler and dusty towards the foot, a chipped ring at every joint
    d, j = LK.query(A, workers=-1); L_ = LT[j].copy(); L_[:, 1] += np.clip(((A - LP[j]) * LG[j]).sum(1) / LS[j], -.6 / 29, .6 / 29); leg = smooth(.112, .094, d) * smooth(.215, .255, A[:, 0]); arm = (L_[:, 0] == 9); s = L_[:, 1]
    top = smooth(-.3, .7, N[:, 1] + .3 * big); lc = mix(mix(hexc('#241736'), hexc('#120d1e'), top), mix(hexc('#4c3a66'), hexc('#2a1c42'), top), smooth(1.2, 3.4, s) * ~arm); lc = mix(lc, hexc('#0f0b18'), smooth(3.62, 3.92, s) * ~arm)
    jd = np.abs(s - np.round(s)) * (np.round(s) > .5) + 9. * (np.round(s) < .5); wear = np.maximum(wear, leg * smooth(.030, .014, np.abs(jd - .070)) * (s % 1 > .5)); rg = np.where(arm, np.sin(s * 95 + 3 * big), .35 * np.sin(s * 60 + 4 * big)); o_ = A - LP[j]; ux, uy = (o_ * LX[j]).sum(1), (o_ * LU[j]).sum(1); an = np.arctan2(ux, uy); ke = smooth(.30, .08, np.abs(an)) * ~arm * smooth(.02, .12, jd); gr = np.sin(an * 6 + 2 * big) * ~arm; lc = mix(lc, hexc('#7d68ac'), .55 * smooth(.20, .06, jd) * smooth(.02, .06, jd) * ~arm); lc = mix(lc, hexc('#8a75b8'), .42 * ke); lc = lc * (1 + .13 * rg + .10 * gr)[:, None] * (1 - .72 * smooth(.040, .012, jd))[:, None]; wear = np.maximum(wear, .8 * leg * ke); hm = lerp(hm, -.004 * smooth(.045, .010, jd) + .0010 * rg + .0010 * gr + .0030 * ke, leg); c = mix(c, lc, leg)
    # the face: a dark mask, a plum shadow round each eye that runs out to the temple, folds that follow the lid
    hd = smooth(-.10, .04, q[:, 2]) * (1 - leg); fc = mix(hexc('#1d1430'), hexc('#0f0b18'), smooth(-.20, .10, q[:, 1])); m = np.linalg.norm((Q - V(.205, .005, .33)) / V(.185, .125, .30), axis=1); fc = mix(fc, hexc('#513a86'), .45 * smooth(1.10, .70, m)); wear = np.maximum(wear, .8 * hd * smooth(.050, .022, np.abs(m - .98)) * smooth(.09, .02, q[:, 1]))
    fc = mix(fc, hexc('#140e22'), .45 * smooth(.050, .11, q[:, 1]) * smooth(.04, .12, Q[:, 0])); ch = smooth(.104, .096, kit.seg_d(Q, V(.085, -.115, .27), V(.078, -.152, .385))[1] + .02 * smooth(.32, .26, q[:, 2])) * smooth(.23, .25, q[:, 2]); cc = mix(hexc('#1d1332'), hexc('#3d2a60'), smooth(.28, .46, q[:, 2])); gl = np.sin(q[:, 2] * 150 + 3 * big); cc = cc * (1 + .14 * gl)[:, None] * (1 - .5 * smooth(.020, .004, Q[:, 0]))[:, None]; hm += .0010 * gl * ch * hd; dg = np.minimum(np.linalg.norm(Q - V(.106, -.172, .440), axis=1), np.linalg.norm(Q - V(.050, -.172, .440), axis=1)); cc = mix(cc, hexc('#150e24'), smooth(.066, .040, dg)); wear = np.maximum(wear, hd * ch * .8 * smooth(.008, .003, np.abs(dg - .066))); fc = mix(fc, cc, ch); c = mix(c, fc, hd)
    for e_ in K.dec: r_ = np.linalg.norm(A - e_['o'], axis=1) / e_['z']; so = np.exp(-(r_ / 1.10) ** 4); fo = np.sin(r_ * 34 + 5 * (noise3(P, 7., 2) - .5)) * smooth(.95, 1.15, r_) * smooth(2.0, 1.4, r_) * hd * (1 - ch); c = c * (1 - .20 * so)[:, None] * (1 + .10 * fo)[:, None]; hm += .0012 * fo
    lf = np.minimum.reduce([q_.query(A, workers=-1)[0] for q_ in LIDT]) / H; lm = smooth(.042, .020, lf) * hd * (1 - ch); lg = noise3(P * V(60, 24, 60), 1., 3) - .5; c = mix(c, mix(hexc('#3c2a6a'), hexc('#7258ac'), smooth(-.2, .9, N[:, 1] + .7 * lg)), .80 * lm); c = c * (1 + .45 * lg * lm)[:, None]; hm += .0020 * lg * lm; wear = np.maximum(wear, .45 * lm * smooth(.010, .004, lf))
    c, hm, ro = shell(P, N, c, hm, ro, np.maximum(leg, hd), occ, wear); aw, s_ = armway(P); on = leg * arm; c2, e2, h2 = vein(P, c, em, hm, aw, .75 + .30 * s_); return mix(c, c2, on), lerp(hm, h2, on), ro, mix(em, e2, on)
_hard0 = K._hard; LOC = {0: 'crP', 1: 'crF', 2: 'cuP', 3: 'cuF'}
def _plate(t, x, P, N, car): und = (x > 1.5) * 1.; c, h_, r_, e = _plate0(t, x, P, N, car); c, e = lilac(c, e, P, np.where(x > 1.5, x - 2, x), t, und, float(car)); return c, h_, r_, e
def _plate0(t, x, P, N, car):
    n = len(t); und = x > 1.5; x = np.where(und, x - 2, x); big = noise3(P, 4., 3) - .5; c = mix(hexc('#110d1c'), hexc('#2b1d46'), smooth(.45, 1., x + .35 * big)); hm = np.zeros(n); ro = np.full(n, .86); em = np.zeros((n, 3)); z = P[:, 2]; ax = np.abs(P[:, 0]); n0 = noise3(P, 7., 2) - .5
    gl = np.sin(t * (88 if car else 44) + 5 * n0) * (.5 + 1.1 * noise3(P + 3, 9., 2)); c = c * (1 + .17 * gl)[:, None]; hm += .0011 * gl  # rings of growth, as the plate grew
    if not car:
        zc = lambda z: np.interp(z, [-.60, -.42, -.20, .02, .20], [.030, .070, .128, .150, .120]); wd = np.interp(z, [-.60, -.30, .05, .20], [.020, .034, .042, .038]); y = (t - .58) / .25; W_ = [(drop(ax - zc(z) + .010 * y, -y, wd), -y)]; hol = smooth(.52, .10, t); wear = np.maximum(smooth(.905, .955, t), smooth(.950, .975, x)); wear = np.maximum(wear, .8 * smooth(.0075, .004, ax) * smooth(.2, .35, t)); br = np.interp(z, [-.60, .20], [.45, .85]); dv = ax - zc(z) - .008 * np.sin(z * 26); bv = br * (.35 + .65 * smooth(.15, .45, t))
        cr = np.sin(ax * 330 + 4 * n0) * smooth(.78, .84, t) * smooth(.955, .92, t); hm += .0022 * cr; c = c * (1 + .24 * cr)[:, None]  # small ridges along the rear edge
    else:
        y = (t - .60) / .27; y2 = (t - .66) / .24; W_ = [(drop(x - .44 + .08 * y, -y, .085), -y), (drop(x, -y2, .036), -y2)]; g = smooth(.030, .010, np.abs(x - .72 - .05 * np.sin(t * 5))) * smooth(.12, .2, t) * smooth(.95, .85, t); hm -= .005 * g; hol = np.maximum.reduce([g, smooth(.20, .04, x) * smooth(.55, .30, t), .8 * smooth(.30, .44, t) * smooth(.62, .48, t) * smooth(.55, .9, x)]); wear = np.maximum.reduce([smooth(.945, .975, t), smooth(.955, .975, x)]); cr = np.sin(ax * 330 + 4 * n0) * smooth(.86, .90, t) * smooth(.975, .95, t); hm += .0020 * cr; c = c * (1 + .22 * cr)[:, None]
        way = catmull([V(.42, 1.0, 0) * V(.30, .48, 0), V(.44, .60, 0) * V(.30, .48, 0), V(.56, .36, 0) * V(.30, .48, 0), V(.80, .24, 0) * V(.30, .48, 0), V(1.0, .20, 0) * V(.30, .48, 0)], 900); dv, _ = cKDTree(way).query(np.c_[x * .30, t * .48, 0 * x], workers=-1); br = np.full(n, .9); bv = br * 1.
    c, hm, ro = shell(P, N, c, hm, ro, np.ones(n), hol, wear); mw = np.minimum.reduce([q[0] for q in W_]); c2, e2, hm = vein(P, c, em, hm, np.where(mw < .9, 9., dv), bv); c, em = c2, e2
    for i, (m, y_) in enumerate(W_): c, hm, ro, em = window(P, c, hm, ro, em, m, y_, br, 3. * i)
    c = np.where(und[:, None], mix(hexc('#2a1a44'), hexc('#0d0916'), smooth(.14, .50, x)), c); return c, hm, ro, em * (~und)[:, None]
def lilac(c, e, P, x, t, und, front):  # x: from the middle (0) to the side (1), t: from the front to the rear edge
    g = noise3(P + 33., 26., 3); k = np.maximum.reduce([smooth(.86, .965, np.abs(x)), smooth(.90, .965, t), .9 * smooth(.075, .018, t) * front]) * smooth(.22, .50, g + .16) * (1 - und); e = e * (1 - .8 * k)[:, None]
    lo = np.maximum(und * smooth(.05, .20, t), smooth(.984, .996, np.abs(x)) * smooth(.10, .20, t)) * (.6 + .8 * g); return mix(mix(c, hexc('#b7a0ea'), .62 * k), hexc('#4f8a24'), .55 * np.clip(lo, 0, 1)), e + hexc('#8ef01f') * (.20 * lo)[:, None]
def _tile(t, x, P, N): und = (x > 1.5) * 1.; c, h_, r_, e = _tile0(t, x, P, N); c, e = lilac(c, e, P, np.where(x > 1.5, x - 2, x), t, und, 1.); return c, h_, r_, e
def _tile0(t, x, P, N):  # the plates of the brow
    n = len(t); x = np.where(x > 1.5, x - 2, x); n0 = noise3(P, 9., 2) - .5; c = mix(hexc('#0f0b19'), hexc('#241739'), smooth(.8, .0, t + .3 * n0)); gl = np.sin(t * 64 + 6 * n0) * (.5 + noise3(P + 3, 9., 2)); cr = np.sin(x * 15 + 17 * P[:, 2] + 9 * n0) * smooth(.46, .66, noise3(P + 21, 15., 2)) * smooth(.60, .78, t + .22 * n0) * smooth(.95, .86, t); return (*shell(P, N, c * (1 + .26 * gl + .16 * cr)[:, None], .0016 * gl + .0012 * cr, np.full(n, .86), np.ones(n), .55 * smooth(.35, .75, x) * smooth(.9, .5, t), np.maximum.reduce([smooth(.92, .97, t), smooth(.935, .97, x), .95 * smooth(.050, .025, t)])), np.zeros((n, 3)))
def _lame(t, x, P, N):  # the rings of armour on arms and legs
    n = len(t); arm = x > .5; n0 = noise3(P, 9., 2) - .5; up_ = smooth(-.4, .7, N[:, 1] + .4 * n0); ft = np.where(arm, 0, smooth(.45, .80, np.abs(P[:, 0]))); c = mix(mix(hexc('#2c1d48'), hexc('#130e20'), up_), mix(hexc('#4a3768'), hexc('#2a1c42'), up_), ft); c = mix(c, hexc('#6f5a9c'), .46 * smooth(.50, .95, t) * ~arm); gl = np.sin(t * 30 + 5 * n0); hm = .0011 * gl; c, hm, ro = shell(P, N, c * (1 + .17 * gl)[:, None], hm, np.full(n, .86), np.ones(n), smooth(.42, .05, t), smooth(.80, .90, t)); aw, s_ = armway(P); c2, em, h2 = vein(P, c, np.zeros((n, 3)), hm, aw, (.75 + .30 * s_) * (.45 + .55 * smooth(.1, .4, t))); return mix(c, c2, arm), np.where(arm, h2, hm), ro, em * arm[:, None]
def _chela(x, P, N):
    n = len(P); i = np.clip(np.round(x * 10), 0, 3).astype(int); c = np.zeros((n, 3)); hm = np.zeros(n); ro = np.full(n, .86); em = np.zeros((n, 3))
    for j in np.unique(i):
        z = i == j; o, R, A2 = CL[LOC[int(j)]]; g_ = np.linalg.norm(R[:, 0]); R = R / g_; q = (P[z] - o) @ R / (CS * g_); nl = N[z] @ R; cr = j < 2; tip = .45 if cr else .56; big = noise3(P[z], 6., 3) - .5; t = q[:, 2] / tip; k = mix(hexc('#2c1d46'), hexc('#110d1c'), smooth(-.1, .5, t + .4 * big)); k = mix(k, hexc('#35214f'), .8 * smooth(.62, 1., t)); gl = np.sin(q[:, 2] * 120 + 6 * big) * (.4 + 1.2 * noise3(P[z] + 3, 9., 2)); k = k * (1 + .17 * gl)[:, None]; h_ = .0012 * gl; e_ = np.zeros((z.sum(), 3)); r_ = np.full(z.sum(), .86)
        occ = np.clip(1 - field(A2, q + V(1, 0, 0) + nl * .024) / .024, 0, 1); bump = np.clip(field(A2, q + V(1, 0, 0) - nl * .010) / -.010, 0, 1); wear = smooth(.86, .60, bump) * smooth(.3, .0, occ)
        pts = dict(zip((0, 1, 2, 3), (CRF, CRM, CUF, CUM)))[int(j)]; C = catmull([V(*p) for p in pts], 80); D, jj = cKDTree(C[:, [0, 2]]).query(q[:, [0, 2]], workers=-1); sg = 1 if j in (0, 2) else -1; T = unit3(np.gradient(C, axis=0)); inn = np.c_[-T[:, 2], T[:, 0] * 0, T[:, 0]] * -1 * sg; w = np.interp(jj / 79., [0, .33, .66, 1], (.056, .046, .036, .005) if cr else (.036, .031, .022, .003)); io = ((q - C[jj]) * inn[jj]).sum(1) / w; f_ = smooth(.18, .30, jj / 79.) * smooth(1.9, 1.5, D / w)
        k, h_, r_ = shell(P[z], N[z], k, h_, r_, np.ones(z.sum()), occ, np.maximum(wear, .8 * smooth(.95, 1.02, t))); ck = smooth(.010, .003, np.abs(q[:, 2] - .012)); k = k * (1 - .5 * ck)[:, None]
        # the channel comes in at the wrist, feeds the window and runs on into both fingers, brighter to the point
        wins = [(drop(q[:, 0] - .012, (q[:, 2] - .145) / .092, .050), (q[:, 2] - .145) / .092)] if j == 0 else [(drop(q[:, 0], (q[:, 2] - .115) / .082, .026), (q[:, 2] - .115) / .082)] if j == 2 else []
        c0 = C[0]; way = [V(0, 0, -.02), V(.012, 0, .05), V(c0[0] * .5, 0, c0[2] * .9)] if j in (0, 2) else [V(c0[0], 0, c0[2] - .03)]; way = catmull(way + [C[a] + inn[a] * -.25 * np.interp(a / 79., [0, 1], [.05, .004]) for a in (6, 24, 42, 60, 74)], 1600); dv, jv = cKDTree(way[:, [0, 2]]).query(q[:, [0, 2]], workers=-1); br = .85 + .75 * jv / 1599.
        mw = np.minimum.reduce([a[0] for a in wins]) if wins else np.full(z.sum(), 9.); k, e_, h_ = vein(P[z], k, e_, h_, np.where(mw < .9, 9., dv * CS * g_), br, .0040)
        for m, y in wins: k, h_, r_, e_ = window(P[z], k, h_, r_, e_, m, y, 1.15, 7. + j)
        # the inside of the pincers is wet with venom: it gathers at the teeth and runs down in streaks
        n1 = noise3(np.c_[jj * .16, q[:, 1] * 26, 0 * w], 1., 3); wt = f_ * smooth(.10 + .55 * n1, .40 + .55 * n1, io); g = ramp(['#1f5c10', '#5fb814', '#b8f038', '#efffa8'], np.clip(.15 + .75 * smooth(.2, .95, io) + .5 * (n1 - .5), 0, 1)); k = mix(k, g, .92 * wt); e_ = e_ + g * (.42 * wt)[:, None]; r_ = lerp(r_, .26, wt); h_ = h_ + .0022 * wt
        c[z], hm[z], ro[z], em[z] = k, h_, r_, e_
    return c, hm, ro, em
def _hard(k, P, sv, N, ed):
    c, h_, r, e_ = _hard0(k, P, sv, N, ed); nm = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = K.sidev
    for j in np.unique(i):
        z = i == j; a = nm[j]
        if a in ('plate', 'carap'): c[z], h_[z], r[z], e_[z] = _plate(t[z], x[z], P[z], N[z], a == 'carap')
        elif a == 'browp': c[z], h_[z], r[z], e_[z] = _tile(t[z], x[z], P[z], N[z])
        elif a == 'lame': c[z], h_[z], r[z], e_[z] = _lame(t[z], x[z], P[z], N[z])
        elif a in ('rib', 'cuff', 'claw', 'sting'): T_ = t[z]; gl = np.sin(T_ * dict(rib=70, cuff=26, claw=46, sting=95)[a] + 3 * (noise3(P[z], 12., 2) - .5)); k_ = 1. - .9 * smooth(.62, .78, T_) * (a == 'sting'); q = shell(P[z], N[z], c[z] * (1 + .16 * gl * k_)[:, None], .0010 * gl * k_, r[z], .85 * k_ + 0 * T_, .35 + 0 * T_, .6 * smooth(.86, .95, T_) * (a == 'cuff')); c[z], h_[z], r[z] = q
        elif a == 'eyelet':  # small, dark, wet, each with one deep green spark
            A_ = np.c_[np.abs(P[z][:, 0]), P[z][:, 1:]]; D = np.stack([np.linalg.norm(A_ - q[0], axis=1) for q in EYL]); w = D.argmin(0); g = np.zeros((z.sum(), 3)); g2 = g.copy()
            for q in range(len(EYL)): o, d, r_ = EYL[q]; m = w == q; u = (A_[m] - o) / r_; f_ = unit(d + V(0, .05, .55)); cs = u @ f_; lo = (u - cs[:, None] * f_) @ V(0, -1, 0); ring = smooth(.60, .74, cs) * smooth(.93, .80, cs) * (.10 + .90 * smooth(-.05, .55, lo)); k_ = mix(hexc('#08060e'), hexc('#1c1430'), smooth(.55, .1, cs)); k_ = mix(k_, hexc('#0f5a26'), .62 * ring); k_ = mix(k_, hexc('#9fe08a'), .55 * smooth(.984, .997, u @ unit(f_ + V(.10, .42, .10)))); g[m] = k_; g2[m] = hexc('#1fae3c') * (.12 * ring)[:, None]
            c[z] = g; e_[z] = g2; r[z] = .72
        elif a == 'chela': c[z], h_[z], r[z], e_[z] = _chela(x[z], P[z], N[z])
        elif a == 'venom': u = t[z]; w = noise3(P[z] * V(1, 1.6, 1), 13., 3); q = ramp(['#1f5a06', '#4fae0c', '#8cec1c', '#c8ff46'], np.clip(u * .92 + .30 * (w - .5), 0, 1)); q = mix(q, hexc('#f2ffb4'), smooth(.965, .995, u) * .75); c[z] = q; e_[z] = q * (.30 + .42 * u)[:, None]; r[z] = .25
    return c, h_, r, e_
K._skin, K._hard = _skin, _hard; K.alive = .06; K.shade = (.50, .42, .70)
# ------------------------------------------------------------------ real glass: a clear shell over every flask, painted once with its reflections, added to the file as a see-through material
def glass(bn, bi, one, S):
    from PIL import Image
    v, n, uv, f, w, o = [], [], [], [], [], 0
    ns = 24; u = np.linspace(0, 1, ns + 1)
    for (q, g, t, th), bone, ax in GL:
        nt = len(q) // ns; wrap = lambda a: np.concatenate([a, a[:, :1]], 1); p = wrap(q.reshape(nt, ns, 3)).reshape(-1, 3); nn = wrap(kit.normals(q, g).reshape(nt, ns, 3)).reshape(-1, 3); m = nt * (ns + 1)
        G = np.array([k for i in range(nt - 1) for j in range(ns) for k in ([i * (ns + 1) + j, i * (ns + 1) + j + 1, (i + 1) * (ns + 1) + j], [i * (ns + 1) + j + 1, (i + 1) * (ns + 1) + j + 1, (i + 1) * (ns + 1) + j])]); z = G[ns * nt]; G = G if np.cross(p[z[1]] - p[z[0]], p[z[2]] - p[z[0]]) @ nn[z[0]] > 0 else G[:, ::-1]
        T_ = t.reshape(nt, ns)[:, 0]; v.append(p); n.append(nn); uv.append(np.c_[np.tile(u, nt), np.repeat(T_ * .98 + .01, ns + 1)]); f.append(G + o); o += m; w.append(one(m, bone))
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); X = lambda c0: np.abs((x - c0 + .5) % 1 - .5); band = lambda c0, wd, a, b_: smooth(wd, wd * .55, X(c0 + .02 * np.sin(y * 3))) * smooth(a, a + .10, y) * smooth(b_, b_ - .16, y); neck = np.maximum(smooth(.16, .02, y), smooth(.86, .98, y)); hi = np.maximum.reduce([band(0., .034, .20, .74), .55 * band(.075, .010, .26, .66), .85 * smooth(.030, .018, np.hypot(X(0.) * 1.0, (y - .83) * .55)), .38 * band(.55, .020, .30, .78)]); al = np.clip(.10 + .34 * neck + hi * .86, 0, 1); col = mix(np.broadcast_to(hexc('#c9f7a8'), (S, S, 3)), hexc('#ffffff'), smooth(.1, .5, hi)); col = mix(col, hexc('#a78ad0'), neck * .5 * (1 - hi)); em = Image.fromarray((srgb(col * (hi * .55)[..., None]).clip(0, 1) * 255).astype(np.uint8))
    return dict(name='glass', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray((np.dstack([srgb(col), al]).clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA'), emit=em, rough=.08, blend=True)
K.extra = [glass]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [glass(bn, bi, one, 512)], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] == 'glass': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
import hero; from eyes import alive; _ep = hero.eye_paint
def eye_paint(x, y, shape, **k):  # the pupil is a drop too: round below, drawn out to a point above
    pu = hexc(k.get('pupil', '#120a1c')); sl, tl = k.get('slit', .2), k.get('tall', .8); c, e = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0., 'edge': .05}); ix, iy, ir = k['iris']; Y = (y - iy + .10 * ir) / (tl * ir); m = smooth(1.10, .92, drop(x - ix - .02 * Y, Y, sl * ir * 1.35)) * (c[..., 3] > 0); ins = smooth(.012, -.012, hero.poly(x.ravel(), y.ravel(), hero.catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2] if len(shape) > 5 else shape).reshape(x.shape) + .02); m = m * ins
    q = mix(c[..., :3], pu, m); e = e * (1 - m)[..., None]; c, e = alive(np.dstack([q, c[..., 3]]), e, x, y, iris=(.02, -.02, .84), pupil=(.37, .84), light=(-.34, .20), fibre=1.5, shadow=.50, glow=.70, glint=.40, edge=.05)
    n_ = lambda f, k_: noise3(np.c_[x.ravel() * f, y.ravel() * f, 0 * x.ravel() + k_], 1., 3).reshape(x.shape) - .5; f_ = (1 + .55 * n_(5., 1.) + .42 * n_(26., 2.)) * lerp(.55, 1., smooth(.62, .30, y - .06 * x)); c[..., :3] = c[..., :3] * f_[..., None]; e[..., :3] = e[..., :3] * f_[..., None]; return c, e  # grain, and the shade of the brow on the upper half
hero.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512):  # the drawn eye lies exactly on the ball of the eye, the rim cuts it with a clean line
    p = _ey(iris, one, S); v = p['v']; c_ = ECW * np.where(v[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = unit3(v - c_); p['n'] = d; p['v'] = c_ + d * (ERW + .0016); p['rough'] = .85; return p
K._eyes = _eyes; _sk, _hd = K._skin, K._hard
def moult(P, N, c, e, h_):  # half of the soft grey coat of last year still hangs on: pale rags with a white, torn edge
    s_ = noise3(P * V(1, .8, .8) + 60., 5.2, 3) + .05 * (noise3(P + 7., 34., 2) - .5) - .10 * smooth(.22, .40, P[:, 2]) * (np.abs(P[:, 0]) < .36) + .03 * smooth(-.2, -.7, P[:, 2]); k = smooth(.553, .566, s_) * (1 - np.clip(e.max(1) * 5, 0, 1)); ed = np.exp(-((s_ - .556) / .006) ** 2) * (1 - np.clip(e.max(1) * 5, 0, 1)); g = noise3(P, 90., 2) - .5; pale = ramp(['#6f6592', '#a89dc6', '#d9d2ea'], np.clip(.42 + .42 * N[:, 1] + .5 * g, 0, 1)); return mix(mix(c, pale, .90 * k), hexc('#f3eefb'), .75 * ed), h_ + .0022 * k
def _skin2(P, N): c, h_, r, e = _sk(P, N); c, h_ = moult(P, N, c, e, h_); return c, h_, r, e
def _hard2(k, P, sv, N, ed):
    c, h_, r, e = _hd(k, P, sv, N, ed); nm = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm) - 1).astype(int); z = np.isin(i, [nm.index(q) for q in ('plate', 'carap', 'cuff', 'lame', 'rib')])
    if z.any(): c[z], h_[z] = moult(P[z], N[z], c[z], e[z], h_[z])
    return c, h_, r, e
K._skin, K._hard = _skin2, _hard2
K.pose = dict(chest=[-.05, .05, .03], head=[-.06, .14, -.10], tail0=[0, -.20, 0], tail1=[0, -.16, 0], tail2=[0, -.10, 0], tail3=[0, -.06, 0], faR=[-.04, .16, 0], faL=[.02, -.06, 0], fcL=OPEN, l0aR=[0, -.10, 0], l1aL=[0, .08, 0], l2aR=[0, -.06, 0])
# ============================================================ the power at work: venom that glows, runs and hisses, and the breath that rises from it
import struct
from PIL import Image
PI2 = 6.283185; SOL, MIS = [[], [], [], [], 0], [[], [], [], [], 0]; K.b.bone('perch', 'root', [0, 0, 0]); RX = np.random.default_rng(17)
def putx(M, v, f, u, w): M[0].append(np.asarray(v, float)); M[1].append(np.asarray(f, int) + M[4]); M[2].append(u); M[3].append((w, len(v))); M[4] += len(v)
def gridx(n, m): return np.array([k for i in range(n - 1) for j in range(m - 1) for k in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])])
def dropx(p, r, w, st=1.5, t0=0., t1=.9, n=8, m=9): a, q = np.linspace(-PI2 / 4, PI2 / 4, n), np.arange(m + 1) / m * PI2; k = np.sin(a); wd = np.cos(a) * (np.where(k > 0, 1 - .72 * np.clip(k, 0, 1) ** 1.3, 1) if st > 1.05 else 1.); putx(SOL, np.stack([np.outer(wd, np.cos(q)), np.outer(k * st, np.ones(m + 1)), np.outer(wd, np.sin(q))], 2).reshape(-1, 3) * r + p, gridx(n, m + 1), np.c_[np.tile(np.arange(m + 1) / m, n) * .34 + .02, np.repeat(np.linspace(t0, t1, n), m + 1)], w)
def tubex(P, r, w, u0=.42, u1=.66, seg=6): n = len(P); T = unit3(np.gradient(P, axis=0)); A2 = unit3(np.cross(T, V(.31, .27, .91))); B2 = np.cross(T, A2); a = np.arange(seg + 1) / seg * PI2; r = np.broadcast_to(r, (n,)); putx(SOL, (P[:, None] + (A2[:, None] * np.cos(a)[None, :, None] + B2[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3), gridx(n, seg + 1), np.c_[np.tile(lerp(u0, u1, np.arange(seg + 1) / seg), n), np.repeat(np.linspace(.01, .99, n), seg + 1)], w)
def leafx(q, d, L_, w_, up, w, n=9): C = q + d * (np.linspace(0, 1, n) * L_)[:, None] + V(0, 1, 0) * (.10 * L_ * np.sin(PI2 / 2 * np.linspace(0, 1, n)))[:, None]; s_ = unit(np.cross(d, up)); x = np.linspace(-1, 1, 5); W_ = w_ * np.sin(PI2 / 2 * np.linspace(.03, 1, n) ** .8); nn = np.cross(s_, d); putx(SOL, (C[:, None] + s_ * (x[None] * W_[:, None])[..., None] + nn * (.35 * W_[:, None] * np.abs(x)[None] ** 1.6)[..., None]).reshape(-1, 3), gridx(n, 5), np.c_[np.tile(.70 + .28 * (x * .5 + .5), n), np.repeat(np.linspace(.01, .99, n), 5)], w)
PUDS = []
def glasspud(bn, bi, one, S):  # flat shining puddles: a soft edge that runs out into nothing, and rings that spread where a drop has landed
    v, f, u, o_ = [], [], [], 0; m, g = 24, 8; tau = 2 * np.pi; a = np.arange(m + 1) / m * tau; r = np.linspace(0, 1., g); i, j = np.meshgrid(np.arange(g - 1), np.arange(m), indexing='ij'); q0 = (i * (m + 1) + j).ravel(); F0 = np.vstack([np.c_[q0, q0 + m + 1, q0 + 1], np.c_[q0 + 1, q0 + m + 1, q0 + m + 2]])
    for c0, R_, sd in PUDS:
        ed = 1 + .10 * np.cos(2 * a + sd) + .07 * np.cos(3 * a + 2 * sd) + .03 * np.cos(5 * a - sd); y = .0018 + .0030 * np.exp(-((r - .36) / .06) ** 2) + .0018 * np.exp(-((r - .64) / .07) ** 2); q = np.stack([c0[0] + (r[:, None] * R_ * 1.25 * ed[None]) * np.sin(a)[None], c0[1] + y[:, None] * np.ones(m + 1)[None], c0[2] + (r[:, None] * R_ * 1.25 * ed[None]) * np.cos(a)[None] * .92], -1).reshape(-1, 3)
        z = q[F0[len(F0) // 2]]; F = F0 if np.cross(z[1] - z[0], z[2] - z[0])[1] > 0 else F0[:, ::-1]; v.append(q); f.append(F + o_); o_ += len(q); u.append(np.c_[(.5 + .495 * r[:, None] * np.sin(a)[None]).ravel(), (.5 - .495 * r[:, None] * np.cos(a)[None]).ravel()])
        for k in range(7 if R_ > .09 else 4 if R_ > .045 else 3):  # half domes that swell and burst
            b0 = sd + k * 2.4; rb = R_ * (.30, .17, .23, .12, .19, .10, .14)[k]; cb = c0 + V(np.sin(b0), 0, np.cos(b0) * .92) * R_ * (.30 + .52 * ((k * .618) % 1)); el, az = np.meshgrid(np.linspace(0, PI2 / 4, 4), np.arange(11) / 10 * PI2, indexing='ij'); q = cb + np.stack([np.cos(el) * np.sin(az), np.sin(el) * .92, np.cos(el) * np.cos(az)], -1).reshape(-1, 3) * rb; F = gridx(4, 11); z = q[F[8]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - cb) > 0 else F[:, ::-1]; rr_ = (1 - el / (PI2 / 4)) * .066; v.append(q); f.append(F + o_); o_ += len(q); u.append(np.c_[(.075 + rr_ * np.sin(az)).ravel(), (.075 - rr_ * np.cos(az)).ravel()])
    v, f, u = np.vstack(v), np.vstack(f), np.vstack(u); T_ = 512; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.) * 2 - 1; r = np.hypot(x, y); n1 = noise3(np.c_[x.ravel() * 3, y.ravel() * 3, 0 * x.ravel()], 1., 3).reshape(T_, T_); sw = .55 + .45 * np.cos(np.arctan2(-y, x) - 2.1); rg = .62 * np.exp(-((r - .34) / .020) ** 2) * sw + .34 * np.exp(-((r - .60) / .022) ** 2) * sw[::-1] + .55 * np.exp(-(r / .07) ** 2); hl = np.exp(-((r - .52) / .07) ** 2) * smooth(.75, .2, np.abs(np.angle(np.exp(1j * (np.arctan2(-y, x) - 2.3)))))
    c = ramp(['#f2ff9a', '#b8f24a', '#63d85a', '#2fb890'], np.clip(r * .95 + .35 * (n1 - .5), 0, 1).ravel()).reshape(T_, T_, 3); c = mix(c, hexc('#fbffd8'), np.clip(.70 * rg + .85 * hl, 0, .92)); al = np.clip(.68 * smooth(.93, .70, r + .16 * (n1 - .5)) + .30 * rg * smooth(1., .7, r) + .4 * hl, 0, .92); im = lambda q: (srgb(np.clip(q, 0, 1)) * 255 + .5).astype(np.uint8); rb = np.hypot(x + .85, y + .85) / .132; B_ = rb < 1.08; hb = smooth(.24, .12, np.hypot(x + .885, y + .895) / .132); c = np.where(B_[..., None], mix(mix(hexc('#a8ec3c'), hexc('#f2ffb8'), smooth(.55, 1., rb)), hexc('#ffffff'), hb), c); al = np.where(B_, np.clip(.26 + .60 * smooth(.45, 1., rb) + .7 * hb, 0, .95), al)
    return dict(name='glasspud', v=v, n=kit.normals(v, f), uv=u, f=f, w=one(len(v), 'perch'), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * (.08 + .16 * np.clip(rg, 0, 1))[..., None])), rough=.05, blend=True)
def puddlex(c0, R_, sd, w='perch'):  # a flat mirror of venom with a few drops that jump where one has landed
    PUDS.append((np.asarray(c0, float), R_, sd))
    for k in range(5 if R_ > .06 else 3): a_ = sd + k * PI2 / 5; dropx(c0 + V(np.sin(a_), 0, np.cos(a_)) * R_ * (.20 + .10 * (k % 2)) + V(0, .024 + .022 * ((k * 3) % 5), 0), .0056 + .0016 * (k % 3), w, 1.25, n=6, m=7)
def wispx(C, wd, w, sd, twist=1.2, n=34, m=6):  # a breath: two thin veils that cross and turn round each other
    C = catmull(C, n); t = np.linspace(0, 1, n); T = unit3(np.gradient(C, axis=0)); U = unit3(np.cross(T, V(.2, .1, .97))); Q = np.cross(T, U); W_ = np.interp(t, np.linspace(0, 1, len(wd)), wd); x = np.linspace(-1, 1, m)
    for k in range(2): a = twist * PI2 * t * .5 + k * PI2 / 4 + sd; S_ = U * np.cos(a)[:, None] + Q * np.sin(a)[:, None]; N_ = np.cross(T, S_); v = (C[:, None] + S_[:, None] * (x[None] * W_[:, None])[..., None] + N_[:, None] * (.30 * W_[:, None] * np.cos(x * 2.4 + 6 * t[:, None] + sd))[..., None]).reshape(-1, 3); putx(MIS, v, gridx(n, m), np.c_[np.repeat(t, m) * .98 + .01, (np.tile(x * .5 + .5, n) + (int(sd * 7 + k) % 2)) / 2], w)
def _w(one, n, w): return one(n, w) if isinstance(w, str) else sum(one(n, k) * np.broadcast_to(x, n)[:, None].astype(np.float32) for k, x in w)
def _pack(M, one): return dict(v=np.vstack(M[0]), n=kit.normals(np.vstack(M[0]), np.vstack(M[1])), uv=np.vstack(M[2]), f=np.vstack(M[1]), w=np.vstack([_w(one, n, w) for w, n in M[3]]))
def _im(q): return (srgb(np.clip(q, 0, 1)) * 255 + .5).clip(0, 255).astype(np.uint8)
def venomx(one, S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(S, S, 3); g = R(['#f3ff8a', '#d4fb4c', '#98ee3a', '#48d468', '#1fa08a', '#0f5a78'], y); g = mix(g, V(1, 1, 1), .8 * np.exp(-((x - .13) / .025) ** 2 - ((y - .62) / .10) ** 2)); c, e = g * .82, g * (.34 - .14 * y)[..., None]; L = (x >= .40) & (x < .69); g = R(STEM, y); c[L] = g[L]; e[L] = (g * (.05 + .30 * smooth(.6, 1., y))[..., None])[L]; L = x >= .69; xs = np.abs((x - .84) / .14); u_ = np.clip((x - .70) / .28, 0, 1); n_ = noise3(np.c_[np.cos(u_ * PI2).ravel() * 2, np.sin(u_ * PI2).ravel() * 2, y.ravel() * 5], 1.6, 3).reshape(S, S); g = R(['#1c0c30', '#3a1560', '#6a2790', '#a04ab4'], y / .66 * (.75 + .5 * n_)); e2 = g * .05; sp = np.zeros((S, S))
    for y0, k, r_ in ((.10, 3, .055), (.27, 5, .050), (.43, 8, .040), (.56, 11, .026)):  # spots of venom on the cap
        for i in range(k): du = np.abs((u_ - (i + .37 * k * y0 * 3 + .12 * np.sin(i * 9.1 + k)) / k + .5) % 1 - .5) * PI2 * np.sin(y0 / .66 * 1.45) * .42; sp = np.maximum(sp, smooth(r_, r_ * .6, np.hypot(du, y - y0) * (1 + .3 * np.sin(i * 5.3))))
    sp = sp * (y < .64); g = mix(g, hexc('#d6ff6a'), sp); e2 = mix(e2, hexc('#b4f43c') * .55, sp); gi = smooth(.67, .70, y); st = .5 + .5 * np.cos(u_ * PI2 * 26); gg = mix(hexc('#3f7a14') * .7, hexc('#e2ff90'), st); g = mix(g, gg, gi); e2 = mix(e2, gg * .50, gi); c[L] = g[L]; e[L] = e2[L]
    print('venom', sum(len(q) for q in SOL[1])); return dict(name='venom', color=Image.fromarray(_im(c)), emit=Image.fromarray(_im(e)), rough=.35, double=True, **_pack(SOL, one))
def hazex(one, S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); b_ = (y * 2) % 1; k = (y > .5) * 1.; wv = b_ + .13 * np.sin(x * 15 + 3 * k) + .06 * np.sin(x * 37 + 1); n1 = noise3(np.c_[x.ravel() * 9 + 5 * k.ravel(), wv.ravel() * 3.2, k.ravel() * 3], 1., 3).reshape(S, S); n2 = noise3(np.c_[x.ravel() * 5, wv.ravel() * 11, k.ravel() * 7 + 2], 1., 3).reshape(S, S); al = smooth(0, .42, b_) * smooth(1, .58, b_) * smooth(0, .06, x) * smooth(1., .45, x) * (.12 + .88 * smooth(.36, .68, .7 * n1 + .3 * n2)) * MISTA; c = ramp(MIST, np.clip(x * .95 + .25 * (n1 - .5), 0, 1).ravel()).reshape(S, S, 3)
    return dict(name='hazex', color=Image.fromarray(np.dstack([_im(c), (al.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(_im(c * .30)), rough=.9, blend=True, double=True, **_pack(MIS, one))
_wx = kit.write_glb
def write_glbx(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wx(path, bones, parts + [venomx(one), hazex(one), glasspud(bn, bi, one, 512), glassdrop(bn, bi, one, 512)], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('hazex', 'glasspud', 'glassdrop'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glbx; K.extra = list(getattr(K, 'extra', [])) + [lambda bn, bi, one, S: venomx(one), lambda bn, bi, one, S: hazex(one), glasspud]
def Rmx(p, y, r): cx, sx, cy, sy, cz, sz = np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r); return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def posed(bone, p):  # where a point of the rest pose is in the picture
    pr = {q[0]: q[1] for q in K.b.bones}; a_ = {q[0]: np.asarray(q[2], float) for q in K.b.bones}; ch = []; n = bone
    while n: ch.append(n); n = pr[n]
    R, o, pm = np.eye(3), None, None
    for m in ch[::-1]: o = a_[m] if o is None else o + R @ (a_[m] - a_[pm]); R = Rmx(*K.pose.get(m, [0, 0, 0])) @ R; pm = m
    return o + R @ (np.asarray(p, float) - a_[bone])
def toperch(p): return Rmx(*K.pose.get('root', [0, 0, 0])).T @ np.asarray(p, float)  # a place in the picture, for things on the ground
def sproutx(x, z_, L_, sg, face):  # a strange sprout that curls up where venom fell
    t = np.linspace(0, 1, 40); fi = PI2 / 4 + sg * PI2 * 1.35 * np.clip((t - .30) / .70, 0, 1) ** 1.5; dx = np.cumsum(np.c_[np.cos(fi), np.sin(fi)] * (L_ * 2.6 / 40 * (1 - .78 * t))[:, None], 0); ax = V(np.cos(face), 0, -np.sin(face)); C = V(x, -.004, z_) + ax * dx[:, :1] + V(0, 1, 0) * dx[:, 1:]; Rr = Rmx(*K.pose.get('root', [0, 0, 0])).T; C2 = C @ Rr.T; tubex(C2, L_ * np.interp(t, [0, .2, .9, 1], [.085, .062, .032, .044]), 'perch')
    for j, s2 in ((6, 1), (10, -1), (14, 1), (18, -1)): d_ = unit(ax * s2 + V(0, .5, 0)) @ Rr.T; q = C2[j]; tt = np.linspace(0, 1, 5); tubex(q + d_ * (tt * L_ * .20)[:, None], L_ * .034 * (1 - .96 * tt), 'perch', .42, .66, 5)
    for s2 in (1, -1): d_ = unit(ax * .8 * s2 + V(0, .55, 0) + np.cross(ax, V(0, 1, 0)) * .45 * s2) @ Rr.T; leafx(C2[4], d_, L_ * .72, L_ * .17, V(0, 1, .4), 'perch')
STEM, LEAF, X_LINE = ['#2a1850', '#4a2688', '#7d38d0', '#b8ff4a'], ['#2a1850', '#4a2688', '#7d38d0'], hexc('#c79bff'); MIST, MISTA = ['#f0ffa0', '#c4f86a', '#92e870', '#b49cf6', '#d0aaff'], 1.
for i, L_ in ((5, .46),):  # warm breath that slips out at the neck of the bottle
    a = J[i]; sd = 1 if i % 2 else -1; wispx([a + V(.05 * sd, .03, 0), a + V(.085 * sd, .08 + .1 * L_, -.01), a + V(.055 * sd, .06 + .45 * L_, -.03), a + V(.10 * sd, .05 + .75 * L_, -.045), a + V(.06 * sd, .05 + 1.1 * L_, -.05)], [.024, .056, .076, .082, .046], f'tail{i}', i * .9)
dnw = unit(V(.86, -.10, .50)); sm = lerp(J[5], J[6], .62) + dnw * (RB[5] + .046)  # the seam that never closed: drops creep out of it and run down
for k in range(6): dropx(sm + V(0, -.030 * k - .004 * k * k, .004 * np.sin(k * 2.)), .0165 - .0014 * k, 'tail5', 1.25 + .10 * k, n=7, m=8)
q_ = e_[-1] - V(0, r_ * 2.95, 0); y0 = posed('tail5', q_)[1]; y = .075
CLR = [(q_ - V(0, y, 0), .0170 - .0016 * k, 2.0, 'tail5') for k, y in enumerate((.075, .160))] + [(p_ * V(sx, 1, 1), r2, 1.9, 'jaw') for p_, r2 in FANGD for sx in (1, -1)]
for p_, r2, st, bn in CLR: dropx(p_ - V(0, r2 * .20, 0), r2 * .46, bn, 1.0, n=14, m=18)  # the light inside
def glassdrop(bn, bi, one, S):  # clear venom: thin above, heavy below
    n, m = 26, 26; a, q = np.linspace(-PI / 2, PI / 2, n), np.arange(m + 1) / m * PI2; k = np.sin(a); wd = np.cos(a) * np.where(k > 0, 1 - .93 * np.clip(k, 0, 1) ** .92, 1); f0 = gridx(n, m + 1); v, f, u = [], [], []
    for i, (p_, r2, st, _) in enumerate(CLR): X_ = np.stack([np.outer(wd, np.cos(q)), np.outer(np.where(k > 0, k * st, k), np.ones(m + 1)), np.outer(wd, np.sin(q))], 2).reshape(-1, 3); g = f0; z = X_[g[m]]; g = g if np.cross(z[1] - z[0], z[2] - z[0]) @ z.mean(0) > 0 else g[:, ::-1]; v.append(X_ * r2 + p_); f.append(g + i * len(X_)); u.append(np.c_[np.tile(np.arange(m + 1) / m, n) * .98 + .01, np.repeat(np.linspace(.99, .01, n), m + 1)])
    v, f = np.vstack(v), np.vstack(f); y, x = np.mgrid[0:256, 0:256] / 255.; dx = lambda c0: np.abs((x - c0 + .5) % 1 - .5); hi = np.maximum(smooth(1.1, .5, np.hypot(dx(.17) / .055, (y - .50) / .13)), .6 * smooth(1.1, .4, np.hypot(dx(.62) / .05, (y - .72) / .05))); c = ramp(['#f4ffc0', '#c8f84a', '#86dc1c', '#3c9a1a', '#1c6a3a'], y.ravel()).reshape(256, 256, 3); c = mix(c, V(1, 1, 1), .85 * hi); al = np.clip(np.interp(y, [0, .3, .6, .9, 1], [.70, .42, .40, .66, .80]) + .6 * hi, 0, 1)
    nn = kit.normals(v, f).reshape(len(CLR), n, m + 1, 3); nn[:, :, 0] = nn[:, :, -1] = unit3((nn[:, :, 0] + nn[:, :, -1]).reshape(-1, 3)).reshape(len(CLR), n, 3); im = lambda q: (srgb(q.clip(0, 1)).clip(0, 1) * 255 + .5).astype(np.uint8); return dict(name='glassdrop', v=v, n=nn.reshape(-1, 3), uv=np.vstack(u), f=f, w=np.vstack([one(n * (m + 1), q_[3]) for q_ in CLR]), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * (.16 + .5 * hi)[..., None])), rough=.12, blend=True)
K.extra.append(glassdrop)
def thread(o, R, F, M, bF, bM, at_, sag, r0, beads):
    CF, CM = [catmull([V(*p) for p in q], 60) for q in (F, M)]; j = int(at_ * 59); a, b_ = o + R @ CF[j] * CS, o + R @ CM[j] * CS; T3_ = np.stack([posed(bF, a + V(*e)) - posed(bF, a) for e in np.eye(3)], 1); dn = T3_.T @ V(0, -1, 0); t = np.linspace(0, 1, 26); P = a + (b_ - a) * t[:, None] + dn * (sag * 4 * t * (1 - t))[:, None]; tubex(P, r0 * (1 + 2.2 * np.abs(2 * t - 1) ** 5), [(bF, np.repeat(1 - t, 6)), (bM, np.repeat(t, 6))], .05, .33, 5); SOL[2][-1][:, 1] = .10 + .22 * np.repeat(np.abs(2 * t - 1), 6)
    for u, r_ in beads: k = int(u * 25); dropx(P[k] + dn * r_ * .5, r_, [(bF, 1 - u), (bM, u)], 1.25, n=10, m=12)
thread(oR, RC, CRF, CRM, 'fcR', 'fdR', .985, .045, .0036, ((.38, .0105), (.60, .0150))); thread(oR, RC, CRF, CRM, 'fcR', 'fdR', .80, .085, .0028, ((.52, .0125),)); thread(oL, RU, CUF, CUM, 'fcL', 'fdL', .985, .040, .0032, ((.55, .0115),)); thread(oL, RU, CUF, CUM, 'fcL', 'fdL', .72, .070, .0026, ((.42, .0105), (.66, .0080)))
def toad(x, z_, h_, R_, lx, lz, sd):  # a toadstool that has just shot up: bent stem, spotted cap, glowing gills
    t = np.linspace(0, 1, 9); C = V(x, -.004, z_) + V(lx, 0, lz) * h_ * (t ** 1.7)[:, None] + V(0, h_, 0) * t[:, None]; tubex(C, R_ * np.interp(t, [0, .15, .8, 1], [.34, .24, .19, .22]), 'perch', .42, .66, 6); ax = unit(C[-1] - C[-3]); u = unit(np.cross(ax, V(.3, .1, 1))); w = np.cross(u, ax); pr = np.array([(0, .92), (.34, .86), (.66, .66), (.90, .34), (1., .06), (.94, -.06), (.55, .10), (.16, .16)]); m = 13; a = np.arange(m + 1) / m * PI2; wob = 1 + .07 * np.cos(2 * a + sd) + .04 * np.cos(3 * a + 2 * sd)
    v = (C[-1] + (u * np.cos(a)[:, None] + w * np.sin(a)[:, None])[None] * (pr[:, :1] * R_ * wob[None])[..., None] + ax * (pr[:, 1:] * R_)[..., None]).reshape(-1, 3); f = gridx(8, m + 1); g = v[f[2 * m * 2 + 2]]; f = f if np.cross(g[1] - g[0], g[2] - g[0]) @ (g.mean(0) - C[-1]) > 0 else f[:, ::-1]; putx(SOL, v, f, np.c_[np.tile(.70 + .28 * a / PI2, 8), np.repeat([.01, .16, .34, .52, .66, .70, .86, .99], m + 1)], 'perch')
for x, z_, R_, sd in ((.34, 1.02, .105, 2.), (.18, 1.10, .046, 5.), (-.52, .84, .050, 8.)): puddlex(V(x, 0, z_), R_, sd)  # what was spilled
for i, (x, z_, h_, R_, lx, lz) in enumerate(((.45, 1.00, .110, .038, .28, .05), (.40, .93, .070, .027, .1, -.3), (-.58, .80, .066, .025, -.3, .0))): toad(x, z_, h_, R_, lx, lz, i * 1.7)
for x, z_, k, sd in ((.34, 1.02, .8, .4),): wispx([V(x, .01, z_), V(x + .05 * k, .08 * k, z_), V(x - .03 * k, .15 * k, z_ - .01), V(x + .03 * k, .24 * k, z_ - .02)], [.05 * k, .055 * k, .05 * k, .026 * k], 'perch', sd)
from wonder import wonder
wonder(K, power='tail5', trace='bubbles', colors=['#53308c', '#8cec1c', '#eaffb0'])
K.save(res=.0064, tris=26000, head_tex=1.8)
