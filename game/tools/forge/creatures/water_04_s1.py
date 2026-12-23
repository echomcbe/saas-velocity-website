"""WATER 4, STAGE 1. CORALET, the crab that will be Coralcazar. The eyes, the coral and the way of painting come from water_04.py, body and house are its own.

Power: the sea stands upright in its window, thin as a breath; a little of it runs over the sill, and it is embarrassed about that.
ONE IDEA: it lives behind one round window and watches you go by. Only the eyes and two mittens on the sill are outside, and they are ready to be gone.
THE MARK that goes through all three stages: a lit round window with standing water. Here one, at stage 2 a cottage has three, at stage 3 a whole castle is full of them.
WHAT IS STILL A CHILD: the shell is smooth, a snail's house nobody has built on yet; one sprig of coral has moved in. Eyes as large as the window allows, six short legs that carry it all.
RING: the window. SHAPE MOTIF: the round arch. OUTLINE: a round snail's house on tiptoe with a coral sprig on top.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from family import reader
G4 = reader('water_04'); exec(G4('import sys', 'OFF = V(')); OFF = V(0, 0, 0); exec(G4('class Crab', "K = Crab('"))
exec(G4('def iris', 'hero.eye_paint', ('ix, iy, ir = -.02, -.03, .66', 'ix, iy, ir = .00, .00, .90'), ('np.hypot(dx, dy - .04) - .275, np.maximum(np.abs(dx) - .275, -(dy - .04) - .34)', 'np.hypot(dx, dy - .04) - .44, np.hypot(dx, dy - .04) - .44'), ("X('#4b1a26'), I.shape), X('#1c0a12')", "X('#a83a5c'), I.shape), X('#5a1a36')"), ("X('#1a0810'), c.shape), c, inn)", "X('#7a2348'), c.shape), c, inn)"))); hero.eye_paint = iris
K = Crab('water_04_s1'); K.lift = 0.; K.alive = .5; K.shade = (.86, .46, .62); b = K.b; B = b.bone
K.H = H = .62; K.hc = V(0, .370, .200); K.S, K.L = .5, .6; K.nk = [V(0, .32, .1)]; K.nb = V(0, .32, .05); K.tail = [V(0, .40, -.2)] * 2; h = K.h
B('root', None, [0, 0, 0]); B('chest', 'root', V(0, .260, .040)); B('head', 'chest', V(0, .280, .110)); B('castle', 'chest', V(0, .200, -.060)); B('perch', 'root', V(0, 0, 0)); exec(G4('UP = V(0, 1, 0)', '# ---'))
# ================= the crab: a round face in the window, two mittens on the sill, six short legs under the house
b.ell('head', (0, .300, .150), (.200, .150, .160), .06); b.ell('chest', (0, .250, .030), (.190, .130, .190), .06); b.ell('chest', (0, .165, .010), (.215, .070, .215), .05)
SB, EC, ER = V(.078, .345, .205), V(.112, .418, .262), .097
B('eyesR', 'head', SB); B('eyesL', 'head', SB * V(-1, 1, 1)); b.cap('eyesR', SB, EC, .070, .080, .04); b.ell('eyesR', EC, V(1, 1, 1) * (ER - .003), .014)
LEG = dict(l0=[(.120, .160, .160), (.300, .232, .335), (.395, .140, .425), (.412, .010, .452)], l1=[(.170, .160, .030), (.415, .225, .055), (.515, .125, .066), (.540, .010, .062)], l2=[(.120, .160, -.120), (.325, .205, -.295), (.420, .118, -.375), (.442, .010, -.405)]); LC = []
for n, q in LEG.items():
    P = [V(*p) for p in q]; K.pair(n + 'a', 'chest', P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2]); s_ = .92 if n == 'l2' else 1.
    b.cap(n + 'aR', P[0], P[1], .052 * s_, .046 * s_, .03); b.cap(n + 'bR', P[1], P[2], .046 * s_, .034 * s_, .012); T = catmull([P[2], lerp(P[2], P[3], .5) + unit(V(P[2][0], 0, P[2][2])) * .014, P[3]], 7); R_ = np.array([.036, .037, .034, .028, .020, .012, .005]) * s_; [b.cap(n + 'cR', T[i], T[i + 1], R_[i], R_[i + 1], .010) for i in range(6)]
    [LC.append((*lerp(P[i], P[i + 1], f), f, i, .045)) for i in range(3) for f in np.linspace(0, 1, 60)]
LC = np.array(LC); LK = KD(LC[:, :3])
# ================= the house: a smooth snail's shell. One single whorl winds up to the tip; y runs up its axis, a round it (0 right, 90 degrees front)
HB = V(0, .245, -.085); HF = FR(unit(V(.05, 1, -.16)), V(0, 0, 1)); HL = .80; LEAN = HF[:, 0] * .110 + HF[:, 2] * -.150; KW, HH, NW, T0, KR = 1.70, .800, 4, -.2, 10
def sw(y): return (np.clip(y, 0, 9) / HL) ** 1.7
def hp(a, y, r): a, y, r = np.broadcast_arrays(*[np.asarray(i, float) for i in (a, y, r)]); return HB + HF[:, 0] * (np.cos(a) * r)[..., None] + HF[:, 2] * (np.sin(a) * r)[..., None] + HF[:, 1] * y[..., None] + LEAN * sw(y)[..., None]
def unhp(P): q = P - HB; y = q @ HF[:, 1]; [y := (q - LEAN * sw(y)[:, None]) @ HF[:, 1] for _ in range(2)]; q = q - LEAN * sw(y)[:, None]; x, z = q @ HF[:, 0], q @ HF[:, 2]; return np.arctan2(z, x) % TAU, y, np.hypot(x, z)
YT = lambda t: np.where(t > 0, HH * (1 - KW ** -np.maximum(t, 0)), HH * np.log(KW) * t); TY = lambda y: np.where(y > 0, -np.log(np.clip(1 - y / HH, 1e-3, 1)) / np.log(KW), y / (HH * np.log(KW)))
EN = PI([-.2, -.17, -.08, .10, .32, .55, .78, 1.], [.05, .17, .285, .348, .352, .322, .275, .232]); env = lambda t: np.where(t < 1, EN(np.clip(t, -.2, 1)), .232 * KW ** -(np.maximum(t, 1) - 1)) * (1 - smooth(NW - .35, NW, t) * .9)
def shellr(t, f): return env(t) * (1 + smooth(.25, .95, t) * (.115 * np.sin(np.pi * f) ** .75 - .040))
def put(v, f, inside, *r): g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); ok = np.linalg.norm(g, axis=1) > 1e-10; f, g = f[ok], g[ok]; f = f if (g * (v[f].mean(1) - inside(v[f].mean(1)))).sum() > 0 else f[:, ::-1]; part(v, f, *r)
axis_ = lambda q: hp(0 * q[:, 0], np.clip(unhp(q)[1], .05, 9), 0 * q[:, 0])
def core(a): a = np.atleast_1d(a); return hp(a, .30 + 0 * a, 0 * a), np.stack([HF[:, 0] * np.cos(q) + HF[:, 2] * np.sin(q) for q in a]), 1 + 0 * a
def skinpt(a, t, k=1.): a, t = np.broadcast_arrays(np.atleast_1d(a) * 1., np.atleast_1d(t) * 1.); return hp(a, YT(t), shellr(t, (t - a / TAU) % 1) * k)
AC, AN, RA = V(0, .462, .262), unit(V(0, .13, 1.)), .250; AF = FR(UP, AN); AF = np.stack([AF[:, 0], unit(np.cross(AN, AF[:, 0])), AN], 1); AF = AF * V(1 if AF[0, 0] > 0 else -1, 1, 1)
exec(G4('def ringpt(', 'def archring'))
CLA = np.radians(-58.); pin = lambda da, r, z: ringpt(np.array([CLA + da]), np.array([r]), np.array([z]))[0]
K.pair('cla', 'chest', V(.150, .225, .200)); K.pair('clb', 'cla', pin(0, .205, .062)); b.cap('claR', V(.130, .225, .200), pin(.02, .165, .050), .038, .044, .03); PA = pin(0, .222, .086); b.ell('clbR', PA, (.066, .058, .052), .02, rot(0, 0, 45)); CL = [(PA, PA, .064)]
for da in (.235, -.235): q = [PA, pin(da * .98, .276, .112), pin(da * .70, .328, .086)]; b.cap('clbR', q[0], q[1], .044, .038, .016); b.cap('clbR', q[1], q[2], .038, .017, .010); CL += [(q[0], q[1], .041), (q[1], q[2], .030)]      # two fat fingers over the sill, tips closing
b.cap('claR', V(.130, .225, .200), V(.130, .225, .200), .030, .030, .02); CL.append((V(.130, .225, .200), pin(.02, .165, .050), .042)); CP = np.concatenate([np.c_[np.linspace(p, q, 14), np.full(14, r_)] for p, q, r_ in CL]); CK = KD(CP[:, :3]); clq = lambda Q: (lambda d, j: (d / CP[j, 3]).min(1))(*CK.query(Q, k=30))
K.nz = .35; K.nos = []; EYES['peep'] = [(-1.00, -.06), (-.76, .46), (-.26, .72), (.30, .74), (.80, .46), (1.02, -.02), (.74, -.54), (.20, -.80), (-.36, -.78), (-.80, -.52)]
K.look('peep', at=tuple((EC - K.hc) / H), look=(.30, .02, .95), size=.086 / H, top='#1a78a8', low='#c8ffff', tilt=3, lid=0); exec(G4('E_ = K.dec[-1]', 'for f in np.linspace(-.8')); K.freeze()
exec(G4('def part(', 'def doors')); K.base = b.arrays(); exec(G4('def lids(', "K.pal('lid'", ('lerp(.030, .042, hv)', 'lerp(.016, .024, hv)'), ('lerp(.0075, .0170, hv)', 'lerp(.0036, .0070, hv)'), ('.0010 - .016 *', '.0007 - .0110 *')))
K.pal('lid', ['#d64f78']); K.pals['lid']['fn'] = lambda t, u, P, N: (ramp([X('#8f2a56'), X('#e2587a'), X('#ff8f8c')], np.clip(t * 1.6, 0, 1)), 0 * t, 0 * t + .36, 0 * P); lids()
m = 80; nq = int(round((NW - T0 + 1) * KR)) + 1; I_, J_ = [i.ravel() for i in np.meshgrid(np.arange(nq), np.arange(m), indexing='ij')]; t_ = np.clip(T0 - 1 + (I_ + KR * J_ / m) / KR, T0, NW); f_ = (T0 + I_ / KR + 1e-9) % 1; v = hp(J_ / m * TAU, YT(t_), shellr(t_, f_))
i, j = [k.ravel() for k in np.meshgrid(np.arange(nq - 1), np.arange(m), indexing='ij')]; up = np.where(j == m - 1, KR, 0); idx = lambda i, j: np.minimum(i, nq - 1) * m + j % m; f = np.concatenate([np.c_[idx(i, j), idx(i + 1, j), idx(i + up, j + 1)], np.c_[idx(i + 1, j), idx(i + 1 + up, j + 1), idx(i + up, j + 1)]])
def shellc(k, along, f_, P, w1, w2):
    """One paint for house and porch. k: 0 at the mouth, 1 at the tip; along: how far round, in radians; f_: 0..1 across the whorl."""
    c = ramp([X('#ffe9cf'), X('#ffd3b0'), X('#ffb294'), X('#fb8f8c'), X('#ea6684'), X('#cf4d7e')], np.clip(.04 + 1.0 * k + .22 * w1, 0, 1)); gl = np.abs(np.sin(along * 11. + .7 * w1)); c = c * (1 - .11 * smooth(.30, .0, gl))[:, None]      # the lines of every month it grew
    bd = smooth(.115, .095, np.abs(f_ - .50)); c = mix(c, X('#e2587a'), bd * .85); b2 = smooth(.030, .018, np.abs(f_ - .345)) + smooth(.030, .018, np.abs(f_ - .655)); c = mix(c, X('#fff6e6'), np.clip(b2, 0, 1) * .85); return c * (1 + .10 * w2)[:, None], .0022 * smooth(0, .35, gl) + .0020 * bd + .0008 * w2, bd
def shellp(t, u, P, N):
    a, y, r = unhp(P); t_ = TY(y); f_ = (t_ - a / TAU) % 1; w1, w2 = noise3(P, 5., 3) - .5, noise3(P + 3, 24., 3) - .5; k = np.clip(t_ / 3.4, 0, 1); c, h_, bd = shellc(k, a, f_, P, w1, w2)
    wh = np.maximum(env(t_), .03); n_ = 13.; da = ((a * n_ / TAU) % 1 - .5) * TAU / n_ * wh; dy = (f_ - .5) * (YT(t_ + .5) - YT(t_ - .5)); dt = smooth(.0165, .0115, np.hypot(da, dy) / np.clip(wh / .30, .35, 1.)); c = mix(c, X('#fff6e6'), dt * .95)      # one ribbon with pearls runs up to the tip
    su = np.minimum(f_, 1 - f_) * smooth(.6, 1., t_) + (1 - smooth(.6, 1., t_)); c = c * (1 - .42 * smooth(.09, .0, su))[:, None]; lo = smooth(.02, -.10, y + .06 * w1); c = mix(c, mix(X('#8fe6cc'), X('#fff3df'), .35), lo * .6); return c, h_ + .0050 * dt, np.full(len(t), .36), X('#ff9a86') * .035 + X('#fff6e6') * (.10 * dt)[:, None]
K.pal('wall', ['#ffab90']); K.pals['wall']['fn'] = shellp; put(v, f, axis_, t_ / NW * .9, J_ / m, 'wall', 'castle')
# the last piece of the whorl flares out to the window
s_ = np.linspace(0, 1, 11); m_ = 56; a = np.arange(m_) / m_ * TAU; R_ = np.interp(s_, [0, .12, .5, 1], [RA + .016, RA + .004, RA - .010, RA - .070]); Z_ = .010 - .36 * s_; v = np.concatenate([ringpt(a, np.full(m_, R_[i]), np.full(m_, Z_[i])) - V(0, .070 * s_[i] ** 2, 0) for i in range(11)]); C_ = np.stack([AC + AF[:, 2] * z - V(0, .070 * q ** 2, 0) for q, z in zip(s_, Z_)]); f = grid(11, m_); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - C_[f[:, 0] // m_])).sum() > 0 else f[:, ::-1]
def porchp(t, u, P, N): w1, w2 = noise3(P, 5., 3) - .5, noise3(P + 3, 24., 3) - .5; a = np.arctan2((P - AC) @ AF[:, 1], (P - AC) @ AF[:, 0]); d = (a - np.radians(62) + np.pi) % TAU - np.pi; c, h_, bd = shellc(.06 + .10 * t, t * 1.5, np.clip(.5 + d / TAU * 3.4, 0, 1), P, w1, w2); return c, h_, np.full(len(t), .36), X('#ffb46a') * (.10 * smooth(.35, .0, t))[:, None]
K.pal('porch', ['#ffd3b0']); K.pals['porch']['fn'] = porchp; part(v, f, np.repeat(s_, m_), np.tile(a / TAU, 11), 'porch', 'castle')
# the window: a rim of fifteen round stones, behind it warm lamp light
NS = 15
def rim():
    na, nb = NS * 9, 14; a = np.arange(na) / na * TAU + np.pi / 2; k = (np.arange(na) / na * NS + .5) % 1; e = np.minimum(k, 1 - k); sc = .58 + .42 * smooth(.0, .42, e) ** .6; q = np.arange(nb) / nb * TAU; A_, Q_ = [i.ravel() for i in np.meshgrid(np.arange(na), np.arange(nb), indexing='ij')]; r = RA + .010 + np.cos(q[Q_]) * .037 * sc[A_]; z = .026 + np.sin(q[Q_]) * .041 * sc[A_]; v = ringpt(a[A_], r, z); f = grid(na + 1, nb) % (na * nb); o = ringpt(a[A_], np.full(len(A_), RA + .012), np.full(len(A_), .026)); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - o[f[:, 0]])).sum() > 0 else f[:, ::-1]; part(v, f, A_ / na, Q_ / nb, 'rim', 'castle')
def rimp(t, u, P, N): i = np.floor(t * NS + .5) % NS; k = (t * NS + .5) % 1; e = np.minimum(k, 1 - k); idn = np.abs(np.sin(i * 12.9898) * 43758.5453) % 1; w1, w2 = noise3(P, 9., 3) - .5, noise3(P + 4, 30., 3) - .5; c = ramp([X('#f0a07c'), X('#ffc49a'), X('#ffe2bf')], np.clip(.2 + .7 * idn + .4 * w1 + .15 * N[:, 1], 0, 1)); c = mix(c, X('#a8485e'), smooth(.13, .03, e) * .75); r = np.linalg.norm((P - AC) - ((P - AC) @ AN)[:, None] * AN, axis=1); inn = smooth(RA + .010, RA - .025, r); c = mix(c, X('#ffe7a8'), inn * .45); return c * (1 + .12 * w2)[:, None], .0016 * w2, np.full(len(t), .60), X('#ffc070') * (.22 * inn)[:, None]
K.pal('rim', ['#ffc49a']); K.pals['rim']['fn'] = rimp; rim()
n_, m_ = 10, 44; q = np.linspace(0, 1, n_); a = np.arange(m_) / m_ * TAU; v = np.concatenate([ringpt(a, np.full(m_, (RA - .012) * (1 - .30 * i ** 1.4)), np.full(m_, .020 - .25 * i)) for i in q]); f = grid(n_, m_); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (AC - v[f].mean(1))).sum() > 0 else f[:, ::-1]; k0 = (n_ - 1) * m_; v = np.vstack([v, ringpt(np.zeros(1), np.zeros(1), np.array([-.23]))]); f = np.vstack([f, np.array([[k0 + j, k0 + (j + 1) % m_, len(v) - 1] for j in range(m_)]), np.array([[k0 + (j + 1) % m_, k0 + j, len(v) - 1] for j in range(m_)])])
K.pal('hall', ['#ffcf8a']); K.pals['hall']['fn'] = lambda t, u, P, N: (ramp([X('#ffdca0'), X('#f7a066'), X('#a84a52'), X('#5a2348')], np.clip(t * 1.3, 0, 1)), 0 * t, 0 * t + .6, ramp([X('#ffd58c'), X('#ffab5c'), X('#d9603c')], np.clip(t * 1.2, 0, 1)) * (.62 * smooth(1., .2, t) + .10)[:, None]); part(v, f, np.r_[np.repeat(q, m_), 1.], np.r_[np.tile(a / TAU, n_), 0], 'hall', 'castle')
# one sprig of coral that has moved in, and three barnacles beside it
K.pal('stag', ['#ff7f77']); K.pals['stag']['fn'] = lambda t, u, P, N: ((lambda n: (ramp([X('#c9427a'), RED, PINK, X('#ffd3bd'), CREAM], np.clip(t * 1.05 + .25 * n, 0, 1)), .0015 * n, 0 * t + .55, PINK * (.10 * t)[:, None]))(noise3(P, 26., 3) - .5)); exec(G4('COR = []', 'bush(2.25', ('OF = V(1.2, 0, 0)', 'OF = V(1.2, 0, 0); L_ = L_ * 1.')))
bush(np.radians(38), 1.22, .062, .0165, 5); rg = np.random.default_rng(5); K.pal('barn', ['#cbbfae']); exec(G4('def lathe(', 'def lids')); exec(G4('def barnp(', "K.pals['barn']", ("X('#6f5f58'), X('#a8927c'), X('#cfb99a')", "X('#c98f84'), X('#f0c9ac'), X('#fff0dc')"))); K.pals['barn']['fn'] = barnp
for a1, p1, r in ((np.radians(4), .30, .022), (np.radians(-7), .44, .016), (np.radians(13), .46, .013)): p = skinpt(a1, p1)[0]; d = unit(p - core(np.array([a1]))[0][0]); lathe([(r * 1.1, -.010), (r * .92, r * .35), (r * .58, r * 1.0), (r * .46, r * 1.05), (r * .30, r * .70), (.001, r * .62)], 11, p, d, 'barn', 'castle', None, [0, .3, .72, .78, .92, .998])
# ================= the sea in the window: a pane that is only there near the rim, and what runs over the sill
WAT = []; WS = (320, 1024); K.pal('drop', ['#c8fbe4']); K.pals['drop']['fn'] = lambda t, u, P, N: (0 * P + X('#d4fbe6'), 0 * t, 0 * t + .3, 0 * P + X('#8eebc8') * .5)
def pane():
    nr, na = 10, 72; r = np.linspace(0, 1, nr); a = np.linspace(0, TAU, na); Rr, Aa = [i.ravel() for i in np.meshgrid(r, a, indexing='ij')]; rr_ = lerp(.150, RA - .022, Rr); v = ringpt(Aa, rr_, .062 + .030 * (1 - Rr) + .004 * np.sin(Rr * 19.)); f = grid(nr, na, False); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g @ AN).sum() > 0 else f[:, ::-1]; WAT.append((v, f, np.c_[.004 + .992 * Aa / TAU, (4 + Rr * 152) / WS[0]]))
def spill():
    lo = -np.pi / 2; C = catmull([ringpt(np.array([lo + d_]), np.array([r_]), np.array([z_]))[0] for d_, r_, z_ in ((.10, .216, .056), (.08, .242, .078), (.05, .276, .072), (.02, .308, .058), (.0, .352, .054), (-.01, .398, .058))], 34); T = unit3(np.gradient(C, axis=0)); x = unit3(np.cross(T, AN + 0 * T)); n = np.cross(x, T); n = n * np.sign((n * AN).sum(1, keepdims=True) + 1e-9); s = np.linspace(0, 1, 34); w = np.interp(s, [0, .2, .45, .75, .92, 1], [.043, .036, .025, .016, .013, .002]); m = 13; q = np.linspace(0, TAU, m); v = (C[:, None] + x[:, None] * (np.cos(q)[None] * w[:, None])[..., None] + n[:, None] * (np.sin(q)[None] * np.minimum(w * .5, .013)[:, None])[..., None]).reshape(-1, 3); f = grid(34, m, False); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - C[f[:, 0] // m])).sum() > 0 else f[:, ::-1]; WAT.append((v, f, np.c_[.004 + .992 * np.repeat(s, m), (168 + np.tile(q / TAU, 34) * 146) / WS[0]])); return C[-1]
pane(); tip_ = spill(); B('veil0', 'castle', tip_); K.ball(tip_ + V(0, -.006, 0), .0125, 'drop', 'veil0', False, (1, 1.2, 1))
for a_, r_, z_, s_ in ((1.25, .195, .140, .0105), (1.50, .235, .180, .0070), (2.10, .180, .125, .0062)): K.ball(ringpt(np.array([a_]), np.array([r_]), np.array([z_]))[0], s_, 'drop', 'castle', False)
def waterimage():
    H_, W_ = WS; C, AL, EM = np.zeros((H_, W_, 3)), np.zeros((H_, W_)), np.zeros((H_, W_, 3)); im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8)
    for r0, r1, k in ((0, 160, 0), (164, 320, 1)):
        q, t = [i.ravel() for i in np.meshgrid(np.clip((np.arange(r1 - r0) - 4) / (r1 - r0 - 8), 0, 1), np.arange(W_) / (W_ - 1), indexing='ij')]; cs, sn = np.cos(t * TAU), np.sin(t * TAU)
        if k == 0: n1 = noise3(np.c_[cs * 2, sn * 2, q * 1.5], 1.2, 3) - .5; rp = np.exp(-((((q + .10 * n1) * 4.2) % 1 - .5) / .13) ** 2) * smooth(.0, .5, q); fo = smooth(.88, .97, q + .10 * n1); c = mix(mix(X('#7fe8c4'), X('#d6ffec'), rp), X('#f6fffa'), fo); al = np.clip(smooth(.05, 1., q) ** 1.4 * (.34 + .5 * n1) + .34 * rp * q, 0, .72); al = np.maximum(al, fo * .9); e = c * (al * .42)[:, None]
        else: st_ = noise3(np.c_[cs * 0 + q * 7, t * 4., q * 0], 1.4, 3) - .5; c = ramp([X('#d6ffec'), X('#7cecc8'), X('#35c3a6')], np.clip(.35 + 1.1 * st_ + .3 * t, 0, 1)); fo = np.max([smooth(.16, .28, st_), smooth(.10, .0, t), smooth(.86, 1., t) * .7], 0); c = mix(c, X('#f6fffa'), fo); al = np.clip(.66 + .3 * st_ + .3 * fo, 0, .96) * smooth(0, .03, t); e = c * (.20 + .14 * fo)[:, None]
        C[r0:r1], AL[r0:r1], EM[r0:r1] = c.reshape(r1 - r0, W_, 3), al.reshape(r1 - r0, W_), e.reshape(r1 - r0, W_, 3)
    return Image.fromarray(np.dstack([im(srgb(C)), im(AL)]), 'RGBA'), Image.fromarray(im(srgb(EM)))
exec(G4('WG0 = kit.write_glb', 'kit.write_glb = write')); kit.write_glb = write
# ================= paint: pink above, cream below, the toes already sea-glass
def coat(A, N, q, P):
    n = len(P); x, y, z = A.T; w1, w2, w3 = noise3(P, 6., 3) - .5, noise3(P + 5, 20., 3) - .5, noise3(P + 9, 60., 2) - .5; d, j = LK.query(A); f, sg = LC[j, 3], LC[j, 4]; on = smooth(1.75, 1.35, d / LC[j, 5]) * smooth(.150, .200, x + .3 * smooth(.20, .10, y)) * (y < .30) * smooth(1.2, 1.5, clq(A))
    c = ramp([X('#d84a78'), X('#f7708a'), X('#ff8f98'), X('#ffb0a4'), X('#ffd3bd')], np.clip(.52 - .34 * N[:, 1] + .7 * w1, 0, 1)); fk = smooth(.62, .70, noise3(P + 2, 26., 2)) * smooth(-.1, .5, N[:, 1]) * (z > .1); c = mix(c, X('#ffc4bd'), fk * .45)
    L3 = (sg + f) / 3.; lc = ramp([X('#f7708a'), X('#ff8f98'), X('#ffc0a4'), X('#c9f0c0'), X('#62e0b8'), X('#1fae9c')], np.clip(L3 + .14 * w1, 0, 1)); jn = np.exp(-((f - np.where(sg > 1.5, 0, 1)) / .10) ** 2) * (sg > .5); lc = mix(lc, CREAM, jn * .55); lc = mix(lc, X('#ffd9c4'), smooth(-.1, -.8, N[:, 1]) * .45 * (L3 < .7)); c = mix(c, lc, on)
    cl = smooth(1.50, 1.18, clq(A)); r_ = np.linalg.norm((A - AC) - ((A - AC) @ AN)[:, None] * AN, axis=1); cc = ramp([X('#e2587a'), X('#fb7f8c'), X('#ffac9a'), X('#ffdcc4')], np.clip((r_ - .150) / .185 + .25 * w1, 0, 1)); cc = mix(cc, X('#8f2f58'), smooth(.318, .336, r_) * .75); kn = 0 * x; c = mix(c, cc, cl)
    e = np.linalg.norm(A - EC, axis=1); ey = smooth(.124, .104, e) * smooth(.17, .22, z) * smooth(.31, .36, y); c = mix(c, X('#ef5f86'), ey * .6); c = c * (1 + .12 * w2 + .08 * w3)[:, None]; dk = smooth(.17, .05, z) * smooth(.20, .27, y); c = c * (1 - .45 * dk)[:, None]      # darker where it goes into the house
    K.em_ = mix(GREEN, LIGHT, .2) * (on * smooth(.62, .95, L3) * .38)[:, None] + X('#ffb46a') * (.10 * (1 - on) * (1 - cl) * smooth(.22, .10, z))[:, None]; K.rel = .0030 * kn * cl + .0010 * w3; K.ro = .08 * w2; return np.ones(n), c, 0.
K.coat('#f7708a', '#f7708a', '#ffd3bd', 'slick', .05, relief=.12, tone=.0, bellyw=.5, rough=.42, marks=[coat])
K.pose = dict(chest=[-.05, .10, -.05], head=[0, .06, 0], castle=[-.02, 0, -.04], eyesR=[-.02, .10, .04], eyesL=[.03, .22, .06], l0aR=[0, -.10, 0], l1aL=[0, .12, 0], l2aR=[0, .10, 0], clbL=[.0, .0, .10])
from wonder import wonder
K.pal('feel', ['#7c2338', '#d9463f', '#ffb8a6'], rings=0); B('feelR', 'head', V(.048, .425, .270)); B('feelL', 'head', V(-.048, .425, .270)); exec(G4("K.pals['feel']['fn']", 'K.hard2([(.225')); K.hard2([(.044, .405, .262), (.054, .440, .305), (.092, .500, .352), (.150, .535, .372), (.196, .518, .366), (.205, .482, .356)], np.array([.0105, .0090, .0070, .0052, .0040, .0015]), 'feel', 'feelR', n=34, seg=6)
wonder(K, trace='bubbles', power=tuple(AC + AN * .05), reach=.30)
K.save(res=.0046, tris=26000)
