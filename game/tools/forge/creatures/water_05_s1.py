"""WATER 5, STAGE 1. LUTRIK, the pup that will be Lutravier. Colours, eyes, whiskers and the pebble come from water_05.py, the body is its own.

Power: the last hand's breadth of its tail has begun to run. It has not noticed; it wonders where the wet spot comes from.
ONE IDEA: a pup that cannot sink. It lies on a slice of river as on a pillow, and the slice comes along wherever it wants to go.
THE MARK that goes through all three stages: the amber pebble that is alight. Here on the tummy between both paws, at stage 2 behind the shell, at stage 3 it rolls in the river of the body.
WHAT IS STILL A CHILD: a head as big as the belly, eyes too large, short arms, feet it can look at all day.
RING: the rim of the pillow, a scallop of water. SHAPE MOTIF: the scallop fan. Big: the pillow. Medium: the soles with their spread toes. Small: the arcs where brown turns to cream. OUTLINE: a bean with two fans at one end.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from family import reader
G5, G1 = reader('water_05'), reader('water_01'); exec(G5('import sys', 'class Otter')); exec(G5('class Otter', "K = Otter('"))
exec(G5('def iris', 'hero.eye_paint', ('ix, iy, ir = -.03, .02, .80', 'ix, iy, ir = .02, .00, .84'), ('r / .42', 'r / .52'), ('pupil=(.42, .42)', 'pupil=(.52, .52)'), ("X('#1c0814'), c.shape), c, inn)", "X('#7a3034'), c.shape), c, inn)"))); hero.eye_paint = iris
K = Otter('water_05_s1'); K.lift = .05; K.alive = .5; K.shade = (.86, .52, .60); b = K.b; B = b.bone
K.H = H = .80; K.hc = V(0, .585, -.325); K.S, K.L = .5, .7; h = K.h
# ================= the body, a bean on its back: y, z, half width, half height, from the rump to the neck
ST = np.array([(.135, .262, .080, .076), (.150, .190, .132, .122), (.192, .060, .168, .162), (.268, -.085, .160, .152), (.355, -.190, .132, .126), (.440, -.262, .108, .104)])
M_ = 600; q_ = np.linspace(0, 5, M_); C = catmull(np.c_[np.zeros(6), ST[:, :2]], M_); CW, CH = PI(range(6), ST[:, 2])(q_), PI(range(6), ST[:, 3])(q_); CT = unit3(np.gradient(C, axis=0)); CU = np.c_[np.zeros(M_), -CT[:, 2], CT[:, 1]]; CS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; CK = KD(C)      # CU looks to the tummy side, up
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .165, .150)); B('spine', 'hips', V(0, .205, .040)); B('chest', 'spine', V(0, .310, -.140)); B('neck', 'chest', V(0, .430, -.250)); B('head', 'neck', h(0, -.10, .02)); B('jaw', 'head', h(0, -.10, .02))
K.nk = [C[-1]]; K.nb = C[-90]; K.tail = [V(0, .135, .26), V(0, .10, .36)]
bone_at = lambda z: 'hips' if z > .10 else 'spine' if z > -.06 else 'chest' if z > -.225 else 'neck'
g_ = np.linspace(0, M_ - 1, 24).astype(int)
for a, c in zip(g_[:-1], g_[1:]): m = (a + c) // 2; b.slab(bone_at(C[m, 2]), C[a], C[c], CW[a], CW[c], CU[m], float((CH[a] + CH[c]) / (CW[a] + CW[c])), .06)
b.cap('neck', C[-1], h(0, -.06, -.04), .104, .120, .07)
# ================= short arms that keep a pebble, feet in the air
K.base = b.arrays(); PB = K.hit(V(0, .22, .085), V(0, 1, .28), .5); PB = PB[0] + PB[1] * .040
FA, FB, FC = V(.108, .338, -.120), V(.176, .300, -.028), V(.122, PB[1] - .012, PB[2] - .022); HA, HB, HC_ = V(.092, .170, .150), V(.180, .222, .262), V(.158, .168, .368)
for n, p, j in (('fa', 'chest', FA), ('fb', 'fa', FB), ('fc', 'fb', FC), ('ba', 'hips', HA), ('bb', 'ba', HB), ('bc', 'bb', HC_)): K.pair(n, p, j)
b.cap('faR', FA, FB, .054, .044, .05); b.cap('fbR', FB, FC, .044, .033, .03); b.cap('baR', HA, HB, .088, .064, .06); b.cap('bbR', HB, HC_, .062, .044, .035)
PAW = V(.080, PB[1] + .000, PB[2] + .004); b.cap('fcR', FC, PAW, .036, .033, .015); FING = []
for j, (e, z_) in enumerate(((52, .10), (18, .42), (-14, .60))):      # three fingers round the pebble
    d = unit(V(.62 * np.cos(np.radians(e)), np.sin(np.radians(e)) * .8, z_)); p1 = PB + d * .060; p2 = PB + unit(d * V(.45, 1, 1)) * .057; p1 = lerp(p1, p2, .35); b.cap('fcR', PAW, p1, .021, .0165, .014); FING.append(p1)
SU = unit(V(.20, .95, .16)); SX = unit(V(1, 0, 0) - SU * SU[0]); SN = np.cross(SX, SU); SO = HC_ + SU * .058 + SN * .012; RF = np.stack([SX, SU, SN], 1)      # a foot: up, across, out of the sole
b.ell('bcR', HC_ - SU * .012, (.044, .046, .046), .03, RF); b.ell('bcR', SO, (.052, .068, .029), .025, RF); TOES = []
for i in range(5): a = np.radians((i - 2) * 25 + 3); d = SU * np.cos(a) + SX * np.sin(a); o = SO + SU * .034 + SX * (i - 2) * .0165; l = .068 * (1 - .07 * abs(i - 2) ** 1.5); p1 = o + d * l * .6 + SN * .003; p2 = o + d * l + SN * .010; b.cap('bcR', o, p1, .0155, .0130, .012); b.cap('bcR', p1, p2, .0130, .0125, .006); TOES.append((p1, p2, d))
for (a1, a2, _a), (c1, c2, _c) in zip(TOES[:-1], TOES[1:]): [b.cap('bcR', lerp(SO + SU * .02, a2, f), lerp(SO + SU * .02, c2, f), .0060, .0060, .007) for f in (.36, .48, .60, .72, .83)]      # the web
# ================= the tail: fur to the middle, from there on it runs
TQ = catmull([V(*q) for q in ((0, .140, .225), (0, .100, .345), (0, .080, .465), (0, .090, .585), (0, .150, .690), (0, .255, .735), (0, .365, .715), (0, .425, .645), (0, .410, .580), (0, .355, .572))], 241); TS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(TQ, axis=0), axis=1))]; TS /= TS[-1]; TT = unit3(np.gradient(TQ, axis=0)); TR = PI([0, .15, .35, .52, .60], [.076, .066, .057, .040, .010]); TJ = [0, 45, 90, 135, 180]
for i, j in enumerate(TJ[:4]): B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', TQ[j])
ends = [j for j in range(0, 241, 6) if TS[j] < .60]
for a, c in zip(ends[:-1], ends[1:]): b.cap(f'tail{min(3, a // 45)}', TQ[a], TQ[c], float(TR(TS[a])), float(TR(TS[c])), .05 if a < 12 else .012)
TF = np.zeros((241, 3)); u = unit(np.cross(TT[0], V(1, 0, 0))); TBN = V(1, 0, 0)
for i in range(241): u = unit(u - TT[i] * (u @ TT[i])); TF[i] = u
TG_ = np.cross(TT, TF)
def tring(j, a, r): return TQ[j] + (TF[j] * np.cos(a) + TG_[j] * np.sin(a)) * r
for k, (a, j1) in enumerate(((0., 156), (.9, 146), (1.8, 160), (2.7, 150))):      # the last fur lies on the water in wet points
    js = np.linspace(96, j1, 9).astype(int); f = np.linspace(0, 1, 9); r = np.interp(f, [0, .35, .7, 1], [.026, .021, .012, .002]); p = [tring(j, a + (.25 * f_ if a else 0.), float(np.interp(TS[j], [.35, .5, .62, .75], [.040, .040, .036, .034]))) for j, f_ in zip(js, f)]; p = [q * V(1 if q[0] >= 0 else -1, 1, 1) for q in p]
    for i in range(8): b.cap(f'tail{min(3, js[i] // 45)}', p[i], p[i + 1], r[i], r[i + 1], .014 if i < 2 else .005)
# ================= head: round skull, a short wide muzzle, ears like two buttons set low
e_, c_ = K._e, K._c
e_('head', (0, .020, -.035), (.222, .196, .216), .06); e_('head', (.122, -.070, .040), (.116, .096, .132), .08); e_('head', (.112, .036, .098), (.112, .112, .078), .05); e_('head', (0, -.054, .160), (.096, .070, .090), .06); e_('head', (.054, -.066, .200), (.068, .054, .056), .026); e_('head', (0, .000, .190), (.042, .040, .070), .035)
e_('jaw', (0, -.126, .110), (.088, .042, .110), .05); e_('jaw', (0, -.142, .176), (.058, .036, .046), .030); e_('head', (0, -.016, .252), (.038, .026, .022), .010); b.cut('head', h(.021, -.020, .272), V(.0085, .0055, .012) * H, .004 * H, rot(0, 30, -25))
e_('head', (.184, .108, -.080), (.060, .064, .032), .024, rot(0, 38, -24)); b.cut('head', h(.208, .118, -.054), V(.036, .040, .024) * H, .010 * H, rot(0, 38, -24))
ES = [(-1.0, -.04), (-.78, .46), (-.30, .66), (.24, .64), (.74, .38), (1.02, -.10), (.78, -.44), (.28, -.68), (-.28, -.68), (-.78, -.44)]
K.nz = .32; K.nos = []; K.mouth(-.114, .165, .235, .0050, .046, 0., 0.); b.p.pop(); K.mz = (9., 9.); K.decal((.118, .024, .150), (.60, .05, .80), .098, ES, -5, 0, dict(top='#6b3a16', low='#d09040', pupil='#0d0608', lash='#0c0608', slit=.5, tall=.8, iris=(.0, .0, .84), glow=.4, white=None))
exec(G5('E_ = K.dec[-1]', '# ---', ('ER = .135', 'ER = .125')))
# ================= fur in points: a wet quiff, cheeks, elbows
K.pal('fur', ['#5c2036', '#a5463f', '#d47a68'], rough=.55); K.pal('cream', ['#ffd6bb', '#fff1de', '#fffaf0'], rough=.6); K.pal('plume', ['#a5463f', '#d47a68', '#ffc9b0', '#fffaf2'], rough=.5); K.freeze(); exec(G5('def tuft', 'for y, a, l, w'))
for x, z, l, w, tp, dx in ((.004, .05, .120, .026, .20, .15), (-.030, .02, .090, .021, .16, -.35), (.036, .01, .085, .020, .16, .60)): lk(h(x * .5, .08, z), (x * 2.2, 1, .1), (dx, .34, -.80), l, w, 'plume', .08, tp, False)
K.base = b.arrays()
# ================= helpers and lids of the grown one, whiskers of water, the favourite pebble
exec(G5('def part(', "K.pal('lid'", ('Ed, -.02, .012)', 'Ed, -.060, .012)'))); K.pal('lid', ['#a5463f']); K.pals['lid']['fn'] = lambda t, u, P, N: (ramp([X('#5a2030'), X('#8f3e3a'), CHEST], np.clip(t * 1.5, 0, 1)), 0 * t, .36 + .3 * t, 0 * P); lids()
K.pal('stache', ['#9af5e2']); K.pals['stache']['fn'] = lambda t, u, P, N: (ramp([FOAM, AQUA, X('#5fdcf0'), FOAM], t), 0 * t, 0 * t + .3, ramp([FOAM, AQUA, X('#5fdcf0'), FOAM], t) * .30); K.pal('drop', ['#9af5e2']); K.pals['drop']['fn'] = lambda t, u, P, N: (mix(AQUA, FOAM, smooth(-.3, .5, N[:, 1])), 0 * t, 0 * t + .2, mix(JADE, FOAM, smooth(-.4, .8, N[:, 1])) * .55)
exec(G5('def stache', 'stache()', ('(-.050, .190, .34, .0034), (-.080, .240, .06, .0042), (-.110, .180, -.28, .0032)', '(-.050, .100, .34, .0030), (-.076, .125, .06, .0036), (-.102, .092, -.28, .0028)'), ('h(.120, y, .238)', 'h(.120, y, .222)'))); stache()
B('orb0', 'spine', PB); exec(G5('PEB = []', 'def pebbles')); exec(G5('def pebp', "K.pals['pebble']")); K.pals['pebble']['fn'] = pebp
n_, m_ = 15, 26; a, c = np.meshgrid(np.linspace(0, np.pi, n_), np.arange(m_) / m_ * TAU, indexing='ij'); s = np.stack([np.sin(a) * np.cos(c), np.cos(a), np.sin(a) * np.sin(c)], -1).reshape(-1, 3); f = face(s, quads(n_, m_, True), s[quads(n_, m_, True)[:, 0]]); RP_ = rot(16, 20, 12); v = (s * (1 + .05 * np.sin(s @ V(3, 1, 2) * 2.))[:, None] * V(1.10, .82, .96)) @ RP_.T * .049 + PB; part(v, f, np.full(len(v), .5 / 13), s[:, 1] * .5 + .5, 'pebble', 'orb0')
# ================= water: the pillow it lies on, a scallop from above, and the end of the tail
WAT = []; WS = (1024, 1024); BAND = dict(top=(4, 560), under=(568, 760), tail=(768, 1020)); exec(G1('def grid_', "B('veil1'")); B('veil0', 'root', V(0, .06, 0)); B('perch', 'root', V(0, 0, 0))
NR = 11; SR, HZ, YW = .432, -.430, .132
def pillow(th, r, under):
    """th: -1..1 across the fan, r: 0 at the hinge (behind the head) .. 1 at the rim"""
    a = th * np.radians(84); w = np.cos(np.pi * NR * (th * .5 + .5)) ** 2; R_ = (2 * SR * np.cos(a * .985) ** .92 + .016 * (1 - np.abs(th) ** 3)) * (1 - .050 * w * smooth(1., .93, np.abs(th))); x, z = 1.04 * r * R_ * np.sin(a), HZ + r * R_ * np.cos(a); rho = np.clip(np.hypot(x / 1.04, z - HZ - SR) / (SR * 1.05), 0, 1); th_ = (1 - rho ** 5.) ** .5 * smooth(1., .90, np.abs(th)); y0 = YW - .022 * smooth(.70, 1., rho) + .008 * np.cos(x * 9.) * rho
    return np.stack([x, y0 + (.010 * th_ + .010 * (.5 - w) * smooth(.12, .5, r) * th_ if not under else -.118 * th_), z], -1)
for under, bd in ((False, 'top'), (True, 'under')):
    n, m = NR * 8 + 1, 26; th, r = np.linspace(-1, 1, n), np.linspace(0, 1, m) ** .8; Th, Rr = np.meshgrid(th, r, indexing='ij'); v = pillow(Th.ravel(), Rr.ravel(), under); f = grid_(n, m); addw(v, turned(v, f, V(0, -1. if under else 1., 0)), (Th.ravel() + 1) / 2, Rr.ravel(), bd, ('veil0', None, None))
js = np.arange(100, 241, 3); RW = np.interp(TS[js], [.40, .50, .62, .78, .90, 1.], [.020, .040, .046, .040, .026, .002]); m = 25; aa = np.linspace(0, TAU, m); v = (TQ[js][:, None] + (TF[js][:, None] * np.cos(aa)[None, :, None] + TG_[js][:, None] * np.sin(aa)[None, :, None]) * RW[:, None, None]).reshape(-1, 3); f = grid_(len(js), m); tw = np.repeat((TS[js] - TS[100]) / (1 - TS[100]), m); addw(v, turned(v, f, (v - np.repeat(TQ[js], m, 0))[f[:, 0]]), tw, np.tile(aa / TAU, len(js)), 'tail', ('tail2', 'tail3', np.repeat(smooth(118, 150, js), m)))
for o, r_ in ((V(.004, .300, .575), .013), (V(-.004, .250, .580), .008)): K.ball(o, r_, 'drop', 'tail3', False, (1, 1.25, 1))
exec(G5('def sheet_', 'def paint'))
def waterimage():
    H_, W_ = WS; C_, AL, EM = np.zeros((H_, W_, 3)), np.zeros((H_, W_)), np.zeros((H_, W_, 3)); im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8)
    for b_ in BAND:
        r0, r1 = BAND[b_]; q, t = [e.ravel() for e in np.meshgrid(np.clip((np.arange(r1 - r0) - 2) / (r1 - r0 - 4), 0, 1), np.clip((np.arange(W_) / (W_ - 1) - .004) / .992, 0, 1), indexing='ij')]
        if b_ == 'tail':      # runs from fur to foam
            a = q * TAU + t * 4.; cs, sn = np.cos(a), np.sin(a); n1 = noise3(np.c_[cs * .9, sn * .9, t * 2.6], 1.6, 3) - .5; st_ = noise3(np.c_[cs * 3.4, sn * 3.4, t * 2.2 + n1 * .5], 1., 3) - .5; lc = noise3(np.c_[cs * 5, sn * 5, t * 22], 1., 3) - .5; fl = smooth(.78, .97, np.abs((st_ * 4.5 + n1 * 1.2) % 1 - .5) * 2)
            c = ramp([X('#4fe0b4'), X('#27c2a8'), X('#1c9fc4'), X('#2b6cec'), X('#7fc4ff')], np.clip(.95 * t + .5 * n1, 0, 1)); fo = np.max([fl * .6, smooth(.16, .02, t + .12 * lc) * .9, smooth(.80, .96, t + .12 * lc)], 0); c = mix(c, FOAM, fo); al = np.maximum(np.clip(.52 + .4 * n1 + .2 * st_, .3, .8), fo * .96); e = c * (.18 + .20 * fo)[:, None]
        else:
            th = t * 2 - 1; r = np.clip(q, 0, 1) ** .8; P = pillow(th, r, b_ == 'under'); c, _h, al, e = sheet_(np.clip(.10 + .90 * r, 0, 1), th * .86, P); lc = noise3(P, 34., 3) - .5; k = np.abs(field(K.base, P)); fo = smooth(.034, .006, k + .050 * lc)
            if b_ == 'top': c = mix(c, FOAM, fo * .95); al = np.maximum(al * smooth(0, .06, r) + .10, fo * .95); e = mix(e, FOAM * .32, fo)
            else: c = mix(X('#1c9fc4'), c, .55); al = np.clip(al * .55, .10, .5); e = e * .5
        C_[r0:r1], AL[r0:r1], EM[r0:r1] = c.reshape(r1 - r0, W_, 3), al.reshape(r1 - r0, W_), e.reshape(r1 - r0, W_, 3)
    return Image.fromarray(np.dstack([im(srgb(C_)), im(np.clip(AL, 0, 1))]), 'RGBA'), Image.fromarray(im(srgb(EM)))
exec(G1('def withwater', 'WG0 = kit', ('(bn, up) in WAT', '(bn, b2, up) in WAT'), ('if up is not None', 'if b2 is not None'), ("names.index('wave0')", 'names.index(b2)'))); WG0 = kit.write_glb; kit.write_glb = withwater
# ================= the coat: brown back, cream front with an edge of small arcs, warm light of the pebble on the tummy
LP = np.concatenate([np.linspace(a, c, 14) for a, c in ((FA, FB), (FB, FC), (FC, PAW))]); LR = np.concatenate([np.linspace(a, c, 14) for a, c in ((.054, .044), (.044, .033), (.033, .034))]); LK_ = KD(LP); GP = np.concatenate([np.linspace(a, c, 14) for a, c in ((HA, HB), (HB, HC_))]); GR = np.concatenate([np.linspace(a, c, 14) for a, c in ((.088, .064), (.062, .044))]); GK = KD(GP); TK = KD(TQ)
def coat(A, N, q, P):
    n = len(P); x, y, z = A.T; d, j = CK.query(A); D = A - C[j]; a = np.arctan2(x / CW[j], (D * CU[j]).sum(1) / CH[j]) / np.pi; s = CS[j]; w1, w2, w3 = noise3(P, 4., 3) - .5, noise3(np.c_[P[:, 0] * 24, a * 14, s * 5], 1., 3) - .5, noise3(P + 7, 60., 2) - .5; qx, qy, qz = np.abs(q[:, 0]), q[:, 1], q[:, 2]; em = np.zeros((n, 3)); hd = smooth(-.215, -.170, qy + .32 * qz) * smooth(.02, -.03, z)
    c = ramp([TAN, ROSE, CHEST, CHEST * .72, UMBER], np.clip(-.02 + 1.12 * a + .40 * w1 + .20 * w2, 0, 1))
    ld, lj = LK_.query(A); arm = smooth(1.45, 1.10, ld / LR[lj]) * smooth(8, 16, lj); ca = ramp([CHEST * .75, CHEST, X('#bd5c50')], np.clip(lj / 34 + .4 * w1 + .2 * w2, 0, 1)); gd, gj = GK.query(A); leg = smooth(1.40, 1.10, gd / GR[gj]) * smooth(4, 13, gj); cl = ramp([CHEST * .75, CHEST, X('#bd5c50')], np.clip(gj / 27 + .4 * w1 + .2 * w2, 0, 1)); foot = smooth(.052, .036, gd * 0 + np.abs(((A - HC_) @ SU) - .055) - .055) * smooth(.12, .10, np.linalg.norm(A - SO, axis=1)); td, tj = TK.query(P); tail = smooth(1.5, 1.15, td / np.maximum(TR(np.minimum(TS[tj], .60)), .030)) * smooth(.06, .14, TS[tj]); ct = ramp([CHEST * .9, CHEST, ROSE, X('#ffb7a0'), X('#ffe6d8')], np.clip(TS[tj] / .62 + .35 * w1 + .2 * w2, 0, 1)); lim = np.max([arm, leg, foot, tail], 0)
    arc = np.abs(np.sin(s * 40.)); el = (a - np.interp(s, [0, .10, .30, .50], [.16, .27, .31, .30])) - .030 * (1 - np.sqrt(np.clip(1 - (1 - arc) ** 2, 0, 1))) + .020 * w2; cm = smooth(.010, -.010, el) * (1 - lim); cr = ramp([WARM, CREAM, X('#fffaf0')], np.clip(.75 - 1.4 * a + .5 * w2 + .3 * w1, 0, 1)); c = mix(c, cr, cm); ln = np.exp(-((el - .036) / .010) ** 2) * (1 - lim); c = mix(c, WARM, ln * .5)
    c = mix(c, ca, arm); c = mix(c, cl, np.maximum(leg, foot)); c = mix(c, ct, tail); em += X('#ff9a86') * (.20 * tail * smooth(.38, .60, TS[tj]))[:, None]
    # cream mittens with a scalloped cuff
    ga = np.abs(np.sin(np.arctan2(A[:, 1] - FC[1], x - FC[0]) * 3.)); gl_ = smooth(.006, -.006, np.linalg.norm(A - PB, axis=1) - .098 - .014 * ga) * arm; c = mix(c, ramp([WARM, CREAM, X('#fffaf0')], np.clip(.55 + .8 * w1 + .3 * w2, 0, 1)), gl_)
    # the soles: a fan of pads, warm and bare; between the toes a little water
    r = A - SO; e1, e2, e3 = r @ SX, r @ SU, r @ SN; so = smooth(.004, .012, e3) * foot; c = mix(c, TAN, so * .55); pr = np.hypot(e1 / .040, (e2 + .012) / .044); pad = smooth(1.06, .92, pr) * so; hinge = np.hypot(e1, e2 + .058); gr = smooth(.30, .12, np.abs((hinge / .0165) % 1 - .5) * 2 * 0 + np.abs(np.sin(np.arctan2(e1, e2 + .058) * 9.))) * pad; bean = 0. * x
    for p1, p2, d_ in TOES: bean = np.maximum(bean, smooth(1.12, .88, np.linalg.norm(A - (p2 + SN * .008), axis=1) / .0125))
    c = mix(c, X('#8a3a4c'), np.maximum(pad, bean * so) * .85); c = mix(c, X('#d98a86'), gr * .45); web = smooth(.044, .058, e2) * foot * (1 - bean) * smooth(.0140, .0170, np.min([np.linalg.norm(A - lerp(p1, p2, f_), axis=1) for p1, p2, _ in TOES for f_ in (0, .5, 1.)], 0)); c = mix(c, mix(JADE, AQUA, smooth(.06, .11, e2)), web * .80); em += AQUA * (.16 * web)[:, None]
    # head: a brown cap, cream from the whisker pads over the cheeks to the throat
    hb = np.interp(qz, [-.30, -.10, .04, .13, .20, .28], [-.090, -.062, -.040, -.032, -.028, -.032]) + .020 * w2; hc_ = ramp([UMBER, CHEST, X('#c46355'), ROSE, TAN], np.clip(.56 - 2.2 * (qy + .02) + .4 * w1 + .20 * w2, 0, 1)); hc_ = mix(hc_, ramp([WARM, CREAM, X('#fffaf0')], np.clip(.60 + 3.0 * (hb - qy) + .4 * w2, 0, 1)), smooth(.012, -.012, qy - hb)); hc_ = mix(hc_, CHEST * .9, smooth(.082, .060, np.linalg.norm(A - EO, axis=1)) * .30)
    Q3 = np.c_[qx, qy, qz]; ear = smooth(.074, .060, np.linalg.norm((Q3 - V(.188, .112, -.075)) * V(1, 1, .9), axis=1)); inn = ear * smooth(.048, .032, np.linalg.norm(Q3 - V(.208, .118, -.056), axis=1)); hc_ = mix(hc_, CHEST, ear * .5 * (1 - inn)); hc_ = mix(hc_, X('#ffb7a0'), inn * .8)
    ns = smooth(1.12, .94, np.linalg.norm((Q3 - V(0, -.016, .254)) / V(.040, .028, .030), axis=1)); hc_ = mix(hc_, X('#4a1530'), ns); hc_ = mix(hc_, X('#a04a62'), ns * smooth(.2, .9, N[:, 1]) * .6); nl = smooth(.009, .004, qx) * smooth(-.036, -.042, qy) * smooth(-.112, -.100, qy) * smooth(.20, .22, qz); ml_ = smooth(.0056, .0018, np.abs(qy + .112 - 1.2 * qx * qx)) * smooth(.060, .036, qx) * smooth(.12, .16, qz); hc_ = mix(hc_, X('#7a3444'), np.maximum(nl, ml_) * .8); c = mix(c, hc_, hd)
    # the light of the pebble
    gw = smooth(.20, .055, np.linalg.norm(P - PB, axis=1)) * np.clip(.35 + .65 * ((PB - P) * N).sum(1) / (np.linalg.norm(P - PB, axis=1) + 1e-6), 0, 1); c = mix(c, c * V(1.1, .92, .70) + AMBER * .10, gw * .8); em += AMBER * (.30 * gw ** 1.5)[:, None]
    K.wet = np.clip(ns * .9 + tail * smooth(.35, .55, TS[tj]) * .7, 0, 1); K.em_ = em; K.rel = .0006 * w3 - .002 * np.maximum(nl, ml_) * hd - .0012 * gr; return np.ones(n), c, 0.
def flow(p, n_):
    d, j = CK.query(np.c_[np.abs(p[:, 0]), p[:, 1:]]); f = -CT[j] + np.c_[np.sign(p[:, 0]) * .35, 0 * d, 0 * d]; hd = (p[:, 1] > .43)[:, None]; td, tj = TK.query(p); t = (td < .085)[:, None] & (p[:, 2:] > .30); return unit3(np.where(t, TT[tj], np.where(hd, np.c_[p[:, 0] * 2.5, -.25 + 0 * d, -1. + 0 * d], f)))
K.coat('#a5463f', '#a5463f', '#fff1de', 'fur', .0125, relief=.34, tone=.10, gap=.30, bellyw=.5, mouthc='#240a14', rough=.56, marks=[coat], flow=flow)
K.pose = dict(neck=[.02, .05, .02], head=[.02, .16, .12], baL=[-.16, .04, .06], bcL=[.04, 0, .16], bcR=[0, 0, -.06], tail0=[.02, -.42, 0], tail1=[0, -.62, 0], tail2=[0, -.46, .06], tail3=[0, -.30, .06])
from wonder import wonder
wonder(K, trace='ripples', power=tuple(TQ[205]), reach=.20)
K.save(res=.0046, tris=34000)
