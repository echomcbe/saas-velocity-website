"""WATER 4, STAGE 1. CORALET, the crab that will be Coralcazar. The spiral, the eyes and the coral come from water_04.py, the body is its own.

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
K.H = H = .66; K.hc = V(0, .420, .240); K.S, K.L = .5, .6; K.nk = [V(0, .40, .1)]; K.nb = V(0, .40, .05); K.tail = [V(0, .40, -.2)] * 2; h = K.h
B('root', None, [0, 0, 0]); B('chest', 'root', V(0, .340, .040)); B('head', 'chest', V(0, .350, .130)); B('castle', 'chest', V(0, .180, .0)); B('perch', 'root', V(0, 0, 0)); exec(G4('UP = V(0, 1, 0)', '# ---'))
# ================= the crab: a round face in the window, two mittens on the sill, six short legs under the house
b.ell('head', (0, .335, .150), (.215, .185, .165), .06); b.ell('chest', (0, .300, .020), (.200, .170, .190), .06); b.ell('chest', (0, .175, .020), (.215, .075, .215), .05)
SB, EC, ER = V(.086, .400, .215), V(.122, .455, .268), .100
B('eyesR', 'head', SB); B('eyesL', 'head', SB * V(-1, 1, 1)); b.cap('eyesR', SB, EC, .070, .080, .04); b.ell('eyesR', EC, V(1, 1, 1) * (ER - .003), .014)
LEG = dict(l0=[(.120, .165, .150), (.250, .235, .280), (.345, .140, .365), (.360, .010, .390)], l1=[(.170, .165, .030), (.330, .240, .050), (.445, .135, .060), (.470, .010, .055)], l2=[(.120, .165, -.110), (.260, .225, -.220), (.360, .125, -.305), (.380, .010, -.330)]); LC = []
for n, q in LEG.items():
    P = [V(*p) for p in q]; K.pair(n + 'a', 'chest', P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2]); s_ = .92 if n == 'l2' else 1.
    b.cap(n + 'aR', P[0], P[1], .052 * s_, .046 * s_, .03); b.cap(n + 'bR', P[1], P[2], .046 * s_, .034 * s_, .012); T = catmull([P[2], lerp(P[2], P[3], .5) + unit(V(P[2][0], 0, P[2][2])) * .014, P[3]], 7); R_ = np.array([.036, .037, .034, .028, .020, .012, .005]) * s_; [b.cap(n + 'cR', T[i], T[i + 1], R_[i], R_[i + 1], .010) for i in range(6)]
    [LC.append((*lerp(P[i], P[i + 1], f), f, i, .045)) for i in range(3) for f in np.linspace(0, 1, 10)]
LC = np.array(LC); LK = KD(LC[:, :3])
# ================= the house: the grown one's spiral, short and round, its mouth is the window
AX = unit(V(.10, .84, -.54)); AC = V(0, .400, .215); GR = np.log(2.55) / TAU; RT, RC, HT = .300, .175, .600; TH = TAU * 2.25
AN = unit(V(0, .13, 1.)); AF = FR(UP, AN); AF = np.stack([AF[:, 0], unit(np.cross(AN, AF[:, 0])), AN], 1); AF = AF * V(1 if AF[0, 0] > 0 else -1, 1, 1)
E0 = unit(np.cross(AX, V(0, 0, 1))); E0 = E0 if E0[0] > 0 else -E0; E90 = np.cross(AX, E0); E90 = E90 if E90[2] > 0 else -E90
exec(G4('def core(', 'NT, NP = 172', ('.13 * np.exp', '.03 * np.exp'), ('.035 * np.sin(th * 9.)', '.012 * np.sin(th * 9.)'), ('(.03 - .52 * th)', '(.013 - .20 * th)'))); exec(G4('def ringpt(', 'def archring')); RA = RT * 1.0
CLA = np.radians(-43.); pin = lambda da, r, z: ringpt(np.array([CLA + da]), np.array([r]), np.array([z]))[0]
K.pair('cla', 'chest', V(.170, .270, .200)); K.pair('clb', 'cla', pin(0, .215, .062)); b.cap('claR', V(.150, .270, .200), pin(.02, .205, .050), .040, .046, .03); PA = pin(0, .232, .088); b.ell('clbR', PA, (.070, .062, .054), .02, rot(0, 0, 45))
for da, r0, r1, z1, w in ((.200, .036, .0235, .066, .385), (-.200, .036, .0235, .066, .385)): b.cap('clbR', PA, pin(da * .92, .315, .112), .046, .039, .016); b.cap('clbR', pin(da * .92, .315, .112), pin(da * .60, .392, .080), .039, .017, .010)      # two fat fingers over the rim, tips closing
K.nz = .35; K.nos = []; EYES['peep'] = [(-1.00, -.06), (-.76, .46), (-.26, .72), (.30, .74), (.80, .46), (1.02, -.02), (.74, -.54), (.20, -.80), (-.36, -.78), (-.80, -.52)]
K.look('peep', at=tuple((EC - K.hc) / H), look=(.30, .02, .95), size=.086 / H, top='#1a78a8', low='#c8ffff', tilt=3, lid=0); exec(G4('E_ = K.dec[-1]', 'for f in np.linspace(-.8')); K.freeze()
exec(G4('def part(', 'def doors')); K.base = b.arrays(); exec(G4('def lids(', "K.pal('lid'", ('lerp(.030, .042, hv)', 'lerp(.016, .024, hv)'), ('lerp(.0075, .0170, hv)', 'lerp(.0036, .0070, hv)'), ('.0010 - .016 *', '.0007 - .0110 *')))
K.pal('lid', ['#d64f78']); K.pals['lid']['fn'] = lambda t, u, P, N: (ramp([X('#8f2a56'), X('#e2587a'), X('#ff8f8c')], np.clip(t * 1.6, 0, 1)), 0 * t, 0 * t + .36, 0 * P); lids()
exec(G4('NT, NP = 172', 'STREET = ', ('NT, NP = 172, 34', 'NT, NP = 132, 40'), ('np.linspace(0, TAU * 1.3, 112), np.linspace(TAU * 1.3, TH, 61)', 'np.linspace(0, TAU * 1.2, 92), np.linspace(TAU * 1.2, TH, 41)')))
def shellp(t, u, P, N):
    th_ = t / .9985 * TH; p_ = (u * TAU + np.pi) % TAU - np.pi; w1, w2 = noise3(P, 5., 3) - .5, noise3(P + 3, 22., 3) - .5; k = np.clip(th_ / TH, 0, 1)
    c = ramp([X('#ffe9cf'), X('#ffd0ae'), X('#ffab90'), X('#fb8688'), X('#e85f80'), X('#c9487a')], np.clip(.02 + 1.15 * k ** .8 + .20 * w1, 0, 1)); gl = np.abs(np.sin(th_ * 13. + 1.6 * np.sin(p_ * 1.5) + 1.2 * w1)); c = c * (1 - .13 * smooth(.35, .0, gl))[:, None]      # the lines of every month it grew
    bd = smooth(.150, .110, np.abs(p_ - .62 + .03 * np.sin(th_ * 5.))); c = mix(c, X('#e2587a'), bd * .80); b2 = smooth(.050, .030, np.abs(p_ - .30)) + smooth(.040, .022, np.abs(p_ - .92)); c = mix(c, X('#fff6e6'), np.clip(b2, 0, 1) * .75); dt = smooth(.30, .20, np.hypot(((th_ * 26 / TAU) % 1 - .5) * .9, (p_ - .62) / .26)); c = mix(c, X('#fff3df'), dt * .85)      # one ribbon with pearls runs up to the tip
    lo = smooth(-.6, -1.8, p_); c = mix(c, mix(X('#fff3df'), X('#8fe6cc'), smooth(.30, .10, P[:, 1])), lo * .55); c = c * (1 + .10 * w2)[:, None]; h_ = .0030 * smooth(0, .4, gl) + .0060 * dt + .0025 * bd + .0008 * w2; ne = smooth(.42, .0, th_); e = X('#ffb46a') * (.10 * ne)[:, None]; return c, h_, np.full(len(t), .38), e
K.pal('wall', ['#ffab90']); K.pals['wall']['fn'] = shellp; part(v, f, Tg.ravel() / TH, Pg.ravel() / TAU, 'wall', 'castle')
# the window: a rim of eleven round stones, behind it warm lamp light
NS = 11
def rim():
    na, nb = NS * 9, 14; a = np.arange(na) / na * TAU + np.pi / 2; k = (np.arange(na) / na * NS + .5) % 1; e = np.minimum(k, 1 - k); sc = .70 + .30 * smooth(.0, .30, e) ** .7; q = np.arange(nb) / nb * TAU; A_, Q_ = [i.ravel() for i in np.meshgrid(np.arange(na), np.arange(nb), indexing='ij')]; r = RA + .012 + np.cos(q[Q_]) * .043 * sc[A_]; z = .026 + np.sin(q[Q_]) * .045 * sc[A_]; v = ringpt(a[A_], r, z); f = grid(na + 1, nb) % (na * nb); o = ringpt(a[A_], np.full(len(A_), RA + .012), np.full(len(A_), .026)); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - o[f[:, 0]])).sum() > 0 else f[:, ::-1]; part(v, f, A_ / na, Q_ / nb, 'rim', 'castle')
def rimp(t, u, P, N): i = np.floor(t * NS + .5) % NS; k = (t * NS + .5) % 1; e = np.minimum(k, 1 - k); idn = np.abs(np.sin(i * 12.9898) * 43758.5453) % 1; w1, w2 = noise3(P, 9., 3) - .5, noise3(P + 4, 30., 3) - .5; c = ramp([X('#f0a07c'), X('#ffc49a'), X('#ffe2bf')], np.clip(.2 + .7 * idn + .4 * w1 + .15 * N[:, 1], 0, 1)); c = mix(c, X('#a8485e'), smooth(.13, .03, e) * .75); r = np.linalg.norm((P - AC) - ((P - AC) @ AN)[:, None] * AN, axis=1); inn = smooth(RA + .010, RA - .025, r); c = mix(c, X('#ffe7a8'), inn * .45); return c * (1 + .12 * w2)[:, None], .0016 * w2, np.full(len(t), .60), X('#ffc070') * (.22 * inn)[:, None]
K.pal('rim', ['#ffc49a']); K.pals['rim']['fn'] = rimp; rim()
n_, m_ = 10, 44; q = np.linspace(0, 1, n_); a = np.arange(m_) / m_ * TAU; v = np.concatenate([ringpt(a, np.full(m_, (RA - .012) * (1 - .30 * i ** 1.4)), np.full(m_, .020 - .25 * i)) for i in q]); f = grid(n_, m_); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (AC - v[f].mean(1))).sum() > 0 else f[:, ::-1]; k0 = (n_ - 1) * m_; v = np.vstack([v, ringpt(np.zeros(1), np.zeros(1), np.array([-.23]))]); f = np.vstack([f, np.array([[k0 + j, k0 + (j + 1) % m_, len(v) - 1] for j in range(m_)]), np.array([[k0 + (j + 1) % m_, k0 + j, len(v) - 1] for j in range(m_)])])
K.pal('hall', ['#ffcf8a']); K.pals['hall']['fn'] = lambda t, u, P, N: (ramp([X('#ffdca0'), X('#f7a066'), X('#a84a52'), X('#5a2348')], np.clip(t * 1.3, 0, 1)), 0 * t, 0 * t + .6, ramp([X('#ffd58c'), X('#ffab5c'), X('#d9603c')], np.clip(t * 1.2, 0, 1)) * (.62 * smooth(1., .2, t) + .10)[:, None]); part(v, f, np.r_[np.repeat(q, m_), 1.], np.r_[np.tile(a / TAU, n_), 0], 'hall', 'castle')
# one sprig of coral that has moved in, and three barnacles beside it
K.pal('stag', ['#ff7f77']); K.pals['stag']['fn'] = lambda t, u, P, N: ((lambda n: (ramp([X('#c9427a'), RED, PINK, X('#ffd3bd'), CREAM], np.clip(t * 1.05 + .25 * n, 0, 1)), .0015 * n, 0 * t + .55, PINK * (.10 * t)[:, None]))(noise3(P, 26., 3) - .5)); exec(G4('COR = []', 'bush(2.25', ('OF = V(1.2, 0, 0)', 'OF = V(1.2, 0, 0); L_ = L_ * 1.')))
bush(1.30, 1.15, .078, .021, 5); rg = np.random.default_rng(5); K.pal('barn', ['#cbbfae']); exec(G4('def lathe(', 'def lids')); exec(G4('def barnp(', "K.pals['barn']")); K.pals['barn']['fn'] = barnp
for a1, p1, r in ((5.05, -.05, .024), (5.22, -.30, .018), (4.86, -.28, .014)): p = skinpt(a1, p1)[0]; d = unit(p - core(np.array([a1]))[0][0]); lathe([(r * 1.1, -.010), (r * .92, r * .35), (r * .58, r * 1.0), (r * .46, r * 1.05), (r * .30, r * .70), (.001, r * .62)], 11, p, d, 'barn', 'castle', None, [0, .3, .72, .78, .92, .998])
# ================= the sea in the window: a pane that is only there near the rim, and what runs over the sill
WAT = []; WS = (320, 1024); K.pal('drop', ['#c8fbe4']); K.pals['drop']['fn'] = lambda t, u, P, N: (0 * P + X('#d4fbe6'), 0 * t, 0 * t + .3, 0 * P + X('#8eebc8') * .5)
def pane():
    nr, na = 10, 72; r = np.linspace(0, 1, nr); a = np.linspace(0, TAU, na); Rr, Aa = [i.ravel() for i in np.meshgrid(r, a, indexing='ij')]; rr_ = lerp(.185, RA - .024, Rr); v = ringpt(Aa, rr_, .062 + .030 * (1 - Rr) + .004 * np.sin(Rr * 19.)); f = grid(nr, na, False); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g @ AN).sum() > 0 else f[:, ::-1]; WAT.append((v, f, np.c_[.004 + .992 * Aa / TAU, (4 + Rr * 152) / WS[0]]))
def spill():
    lo = -np.pi / 2; C = catmull([ringpt(np.array([lo + d_]), np.array([r_]), np.array([z_]))[0] for d_, r_, z_ in ((.10, .262, .060), (.08, .292, .084), (.05, .330, .074), (.02, .368, .058), (.0, .420, .054), (-.01, .470, .058))], 34); T = unit3(np.gradient(C, axis=0)); x = unit3(np.cross(T, AN + 0 * T)); n = np.cross(x, T); n = n * np.sign((n * AN).sum(1, keepdims=True) + 1e-9); s = np.linspace(0, 1, 34); w = np.interp(s, [0, .2, .45, .75, .92, 1], [.052, .044, .031, .020, .017, .002]); m = 13; q = np.linspace(0, TAU, m); v = (C[:, None] + x[:, None] * (np.cos(q)[None] * w[:, None])[..., None] + n[:, None] * (np.sin(q)[None] * np.minimum(w * .5, .013)[:, None])[..., None]).reshape(-1, 3); f = grid(34, m, False); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - C[f[:, 0] // m])).sum() > 0 else f[:, ::-1]; WAT.append((v, f, np.c_[.004 + .992 * np.repeat(s, m), (168 + np.tile(q / TAU, 34) * 146) / WS[0]])); return C[-1]
pane(); tip_ = spill(); B('veil0', 'castle', tip_); K.ball(tip_ + V(0, -.006, 0), .0150, 'drop', 'veil0', False, (1, 1.2, 1))
for a_, r_, z_, s_ in ((1.15, .225, .150, .0110), (1.42, .270, .190, .0075), (2.10, .200, .130, .0065)): K.ball(ringpt(np.array([a_]), np.array([r_]), np.array([z_]))[0], s_, 'drop', 'castle', False)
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
    n = len(P); x, y, z = A.T; w1, w2, w3 = noise3(P, 6., 3) - .5, noise3(P + 5, 20., 3) - .5, noise3(P + 9, 60., 2) - .5; d, j = LK.query(A); f, sg = LC[j, 3], LC[j, 4]; on = smooth(1.75, 1.35, d / LC[j, 5]) * smooth(.150, .200, x + .3 * smooth(.20, .10, y)) * (y < .30)
    c = ramp([X('#d84a78'), X('#f7708a'), X('#ff8f98'), X('#ffb0a4'), X('#ffd3bd')], np.clip(.52 - .34 * N[:, 1] + .7 * w1, 0, 1)); fk = smooth(.60, .72, noise3(P + 2, 30., 2)) * smooth(-.1, .5, N[:, 1]); c = mix(c, X('#ffe2cf'), fk * .55)
    L3 = (sg + f) / 3.; lc = ramp([X('#f7708a'), X('#ff8f98'), X('#ffc0a4'), X('#c9f0c0'), X('#62e0b8'), X('#1fae9c')], np.clip(L3 + .14 * w1, 0, 1)); jn = np.exp(-((f - np.where(sg > 1.5, 0, 1)) / .10) ** 2) * (sg > .5); lc = mix(lc, CREAM, jn * .55); lc = mix(lc, X('#ffd9c4'), smooth(-.1, -.8, N[:, 1]) * .45 * (L3 < .7)); c = mix(c, lc, on)
    dc = np.linalg.norm(A - PA, axis=1); cl = smooth(.200, .165, dc) * smooth(.150, .165, z + .35 * (x - .15)) * (x > .1); r_ = np.linalg.norm((A - AC) - ((A - AC) @ AN)[:, None] * AN, axis=1); cc = ramp([X('#e2587a'), X('#ff8590'), X('#ffb29c'), X('#ffe0c8')], np.clip((r_ - .20) / .19 + .3 * w1, 0, 1)); gn = cracks(P, .030, 6, .5); kn = smooth(.50, .82, gn[2]) * smooth(.46, .62, gn[1]) * smooth(.1, .6, N @ AN) * smooth(.36, .33, r_); cc = mix(cc, X('#fff3df'), kn * .9); cc = mix(cc, X('#8f2f58'), smooth(.372, .388, r_) * .75); c = mix(c, cc, cl)
    e = np.linalg.norm(A - EC, axis=1); ey = smooth(.128, .108, e) * smooth(.20, .24, z) * smooth(.36, .40, y); c = mix(c, X('#ef5f86'), ey * .6); c = c * (1 + .12 * w2 + .08 * w3)[:, None]; dk = smooth(.20, .08, z) * smooth(.24, .30, y); c = c * (1 - .45 * dk)[:, None]      # darker where it goes into the house
    K.em_ = mix(GREEN, LIGHT, .2) * (on * smooth(.62, .95, L3) * .38)[:, None] + X('#ffb46a') * (.10 * (1 - on) * (1 - cl) * smooth(.22, .10, z))[:, None]; K.rel = .0030 * kn * cl + .0010 * w3; K.ro = .08 * w2; return np.ones(n), c, 0.
K.coat('#f7708a', '#f7708a', '#ffd3bd', 'slick', .05, relief=.12, tone=.0, bellyw=.5, rough=.42, marks=[coat])
K.pose = dict(chest=[-.05, .10, -.05], head=[0, .06, 0], castle=[-.02, 0, -.04], eyesR=[-.02, .10, .04], eyesL=[.03, .22, .06], l0aR=[0, -.10, 0], l1aL=[0, .12, 0], l2aR=[0, .10, 0], clbL=[.0, .0, .10])
from wonder import wonder
wonder(K, trace='bubbles', power=tuple(AC + AN * .05), reach=.30)
K.save(res=.0046, tris=26000)
