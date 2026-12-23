"""LEAF 1, stage 2. SYLVANE, the young deer whose tree has just broken through the shell.
One idea: the ring is not closed yet. Two short branches in bud lean towards each other over its head, and only a thread of golden sparks jumps the gap.
Clear mark of the family: the light in the breast with the tree in it (here a sprout with two leaves, the seed shell still on it), the plaited rim, golden eyes, coral blossom.
Power: the light in the split breast runs up into the antlers, the buds burst one after the other, the first petals of the tail break loose and drift after every jump (Behind You)
The restless one: legs too long, one foot always in the air, bark climbs up the shins, a short cape of leaves that sticks out, the pale leaf spots of the fawn open into blossom on the haunch."""
import os; os.environ['STAGE'] = '2'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from fairykit import borrow
import hero
G_ = globals(); K = Beast('leaf_01_s2'); b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(8)
BARK = ['#1e1230', '#3e2850', '#684668', '#98708e', '#d2a8bc']; FUR = ['#0a463f', '#147a5e', '#2fb478', '#84e08c', '#dcf8b0']
for n in ('mane', 'fuzz', 'leafc', 'twig', 'jleaf', 'ear', 'petal', 'bough', 'sprout', 'sap', 'tailh'): K.pal(n, ['#22a873', '#74dc86'], rough=.55)
K.pal('gold', ['#ffb02a', '#ffd766', '#fff2c0'], glow=1.); K.pal('heart', ['#ff9d1f', '#ffd24a', '#fff0a0'], glow=(.3, .7)); K.pal('bud', ['#5c2438', '#e8546a', '#ff9c8c'], rough=.5); K.pal('mote', ['#ffd76a', '#fff2b8'], glow=1.); K.pal('shell', ['#4a2418', '#9a5a2c', '#d89a52'], rough=.6)
# ------------------------------------------------------------------ body: slim and short, on legs that are far too long
K.S, K.L, K.H = 1.04, .3, .92; H = K.H; h = K.h; HC = K.hc = V(0, 1.625, .600); NB = V(0, 1.130, .290); K.nk = [NB, V(0, 1.33, .415), V(0, 1.49, .505)]; K.nb = NB
S_, E_, W_ = V(.092, .985, .225), V(.110, .580, .275), V(.108, .100, .250); A_, N_, J_, F_ = V(.090, 1.010, -.330), V(.142, .755, -.215), V(.116, .465, -.475), V(.124, .100, -.405)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.045, -.33]); B('spine', 'hips', [0, 1.045, -.10]); B('chest', 'spine', [0, 1.030, .14]); B('neck', 'chest', NB); B('neck1', 'neck', K.nk[1]); B('head', 'neck1', HC + V(0, -.10, -.11)); B('jaw', 'head', HC + V(0, -.07, .02))
TP = catmull([V(0, 1.110, -.450), V(0, 1.190, -.565), V(0, 1.185, -.690), V(0, 1.085, -.790), V(0, .960, -.835)], 64); p_ = 'hips'
for i in range(3): p_ = B(f'tail{i}', p_, TP[i * 21])
K.tail = [TP[int(q)] for q in np.linspace(0, 63, 4)]
for n, par, js in (('f', 'chest', (S_, E_, W_)), ('b', 'hips', (A_, N_, J_, F_))):
    for i, p in enumerate(js): K.pair(n + 'abcd'[i], par if i == 0 else n + 'abcd'[i - 1], p)
b.ell('chest', [0, 1.005, .200], [.132, .180, .172], .06, rot(-6)); b.ell('chest', [0, 1.110, .235], [.098, .110, .105], .07); b.cap('spine', [0, 1.045, .10], [0, 1.062, -.24], .112, .096, .06); b.ell('hips', [0, 1.045, -.335], [.120, .138, .160], .06); b.cap('neck', [0, 1.12, .270], [0, 1.33, .410], .090, .061, .08); b.cap('neck1', [0, 1.33, .410], [0, 1.545, .530], .061, .056, .05)
b.ell('faR', S_ + V(-.004, -.020, 0), [.054, .125, .072], .05); b.cap('faR', S_, E_, .052, .034, .03); b.ell('fbR', E_, [.037, .040, .037], .018); b.cap('fbR', E_, W_, .029, .0215, .016)
b.ell('baR', [.098, .920, -.290], [.066, .150, .112], .05, rot(-14)); b.cap('baR', A_, N_, .070, .044, .03); b.cap('bbR', N_, J_, .039, .027, .024); b.ell('bbR', J_ + V(0, .006, -.006), [.030, .036, .036], .016); b.cap('bcR', J_, F_, .0265, .0215, .014); b.cap('tail0', TP[0] + V(0, -.02, .05), TP[14], .050, .030, .03); b.cap('tail0', TP[14], TP[24], .030, .018, .02)
borrow(G_, 'leaf_01', 'strand', 'rope'); TOES = []; FC, BC = catmull([S_, E_, W_], 60), catmull([A_, N_, J_, F_], 80); FE, BE = [.052, .038, .033, .027, .023], [.070, .044, .034, .027, .023]
for ph, r0, u0 in ((30, .0170, .16), (150, .0150, .34), (270, .0165, .26)):   # the bark climbs the shins; the longest roots reach the shoulder
    strand([rope(FC, FE, ph, 1.5 * (1 - u0), u) for u in np.linspace(u0, 1, 13)], [r0 * .30, r0 * .7, r0, r0, r0 * .95, r0 * .9], lambda p: 'faR' if p[1] > E_[1] else 'fbR', .005); strand([rope(BC, BE, ph + 40, 1.6 * (1 - u0), u) for u in np.linspace(u0 + .06, 1, 14)], [r0 * .30, r0 * .7, r0, r0, r0 * .95, r0 * .9], lambda p: 'baR' if p[1] > N_[1] else 'bbR' if p[1] > J_[1] else 'bcR', .005)
def boot(bone, w, turn):
    b.ell(bone, w + V(0, -.016, .002), [.032, .042, .034], .018)
    for a, l in ((-64, .080), (-20, .100), (26, .098), (70, .078), (180, .062)):
        a = np.radians(a + turn); d = V(np.sin(a), 0, np.cos(a)); q = V(d[2], 0, -d[0]); g = w * V(1, 0, 1); wv = rr.uniform(-.008, .008); C = catmull([w + d * .008 + V(0, -.012, 0), g + d * l * .42 + V(0, .040, 0), g + d * l * .74 + q * wv + V(0, .019, 0), g + d * l + q * wv * 2 + V(0, .009, 0)], 6); R = np.interp(np.linspace(0, 1, 6), [0, .5, 1], [.0190, .0145, .0075]); [b.cap(bone, C[i], C[i + 1], R[i], R[i + 1], .009) for i in range(5)]; TOES.append((bone, C, d))
boot('fcR', W_, 8); boot('bdR', F_, 10)
# the split in the breast
KH = V(0, .985, .352); KR = (.034, .092); b.cut('chest', KH + V(0, 0, -.004), [KR[0], KR[1], .080], .012)
# ------------------------------------------------------------------ head: between child and stag
c, e = K._c, K._e; K.nos = []; K.nz = .44; EA, EL = (.125, .020, .170), (.72, .04, .69)
e('head', (0, .034, -.032), (.144, .146, .184), .06); e('head', (0, .084, .074), (.106, .072, .124), .07); c('head', (0, .024, .110), (0, -.056, .372), .087, .038, .07); e('head', (.074, -.056, .026), (.070, .098, .126), .06)
e('head', (.0215, -.078, .362), (.0285, .0300, .055), .030); e('head', (0, -.034, .420), (.0285, .0225, .028), .018); e('head', (.018, -.033, .428), (.0155, .0180, .0220), .009); c('jaw', (0, -.106, .03), (0, -.116, .345), .068, .025, .05); e('jaw', (0, -.115, .366), (.0220, .0185, .0290), .021)
e('head', (.090, .020, .116), (.070, .068, .082), .044); b.cut('head', h(.0215, -.033, .450), V(.0078, .0078, .015) * H, .005 * H, rot(0, 26, 25)); c('head', (.052, .062, .222), (.112, .072, .196), .008, .013, .040)
K.my = lambda P: K.hc[1] + H * (-.0985 + .004 * np.clip(np.abs(P[:, 0]) / H / .032, 0, 1.3) ** 2 + .024 * smooth(.370, .235, (P[:, 2] - K.hc[2]) / H) ** 1.5)
K.decal(EA, EL, .077, [(-1.08, -.24), (-.74, .16), (-.14, .44), (.48, .42), (1.08, .06), (.92, -.32), (.46, -.60), (-.18, -.68), (-.78, -.52)], -7, .013, dict(top='#8a3a06', low='#ffc23a', pupil='#1a0a12', lash='#22102a', slit=.50, tall=.54, iris=(-.05, -.12, .66), edge=.06, glow=.20))
borrow(G_, 'leaf_01', 'ring_eye', 'eyes', change={'ring_eye': [("k['tall']), calm=.7", "k['tall']), calm=.6")], 'eyes': [('smooth(.55, .85, np.abs(xy[:, 0]))', 'smooth(.62, .90, np.abs(xy[:, 0]))')]}); eyes_ = eyes; eyes0 = K._eyes; hero.eye_paint = ring_eye; K._eyes = eyes_
K.freeze()
borrow(G_, 'leaf_01', 'mesh', 'turnout', 'LP', 'leafg', 'tube', 'egg', 'PET', 'blossom', 'settle', 'lay', 'lock', 'fib', 'hq')
KN = None; B0 = h(.058, .142, -.010)
FA = unit(V(0, -.21, .50)); FU = V(0, FA[2], -FA[1]); FO = V(0, .040, .0); KN = None; B0_ = B0
def grain_(q):
    a = hq(q) - FO; al = a @ FA; hi = a @ FU; ph = np.arctan2(a[:, 0], hi + .085); la = ph * .125; e_ = V(*EA) - FO; ae = e_ @ FA; le = np.arctan2(e_[0], e_ @ FU + .085) * .125; dx, dy = la - le, (al - ae) * .72; d2 = dx ** 2 + dy ** 2 + 1e-6; rk = .062; psi = np.where(d2 > rk ** 2, dx * (1 - rk ** 2 / d2), 0) + le; kn = np.sqrt(d2); s_ = np.where(kn > rk * 1.55, psi, psi); return al, la, hi, kn, s_
def calm(q): al, la, hi, kn, s_ = grain_(q); return smooth(.135, .092, la - .16 * np.clip(al - .1, 0, 1))
def facem(q, P): al, la, hi, kn, s_ = grain_(q); n = fib(P, (60, 24, 14), 1., 4.) - .5; ed = np.interp(al, [-.090, -.03, .05, .13, .21, .28, .35, .45], [.010, .042, .056, .046, .062, .125, .25, .42]); return smooth(1.12, .88, la / ed + .55 * n) * (q[:, 1] > -.22) * smooth(-.095, -.050, al + .06 * n) * 1.
def face_(A, N, q, P):
    al, la, hi, kn, s_ = grain_(q); m = facem(q, P); w = s_ * 78 + 1.1 * (noise3(P, 9., 2) - .5) + .25 * al; ln = smooth(.30, .46, np.abs((w % 1) - .5)); bg = ramp(['#d4986a', '#f1cf98', '#fae4bc', '#f0ca9a', '#d29c78'], np.clip(np.interp(al, [.0, .09, .22, .35, .47], [0, .3, .55, .75, 1.]) + .10 * (noise3(P, 12., 3) - .5), 0, 1)); kr = smooth(.105, .060, kn); c_ = mix(bg, X('#b0683e'), ln * .46 * calm(q)); return m, mix(c_, X('#8a4630'), kr * .55), .03
def cracks_(q, P):   # fine cracks in the wood: from the roots of the antlers over the brow, and down the temple; the sap in them is his power
    al, la, hi, kn, s_ = grain_(q); ph = la / .125; sd = np.where(P[:, 0] < 0, 7.3, 0.); o = np.zeros(len(P)); g = np.zeros(len(P))
    for k, (a0, a1, p0, p1, w) in enumerate(((-.05, .30, .62, .12, .0042), (-.05, .15, 1.02, .66, .0034), (.09, .235, .40, .52, .0024), (.03, .13, .50, .16, .0022), (-.05, .20, 1.62, 1.86, .0040), (.07, .30, 1.74, 1.50, .0024), (.02, .12, 1.70, 2.10, .0022))):
        u = (al - a0) / (a1 - a0); n = noise3(np.c_[al * 15, sd + k * 3.1, 0 * al], 1., 2) - .5 + .35 * (noise3(np.c_[al * 48, sd + k * 5.7, 0 * al], 1., 2) - .5); d = np.abs(ph - lerp(p0, p1, u) - .13 * n) * .125; on = smooth(-.02, .03, u) * smooth(1., .82, u); w_ = w * (1.05 - .75 * np.clip(u, 0, 1)); o = np.maximum(o, smooth(1.25, .55, d / w_) * on); g = np.maximum(g, np.exp(-(d / (w_ * 3.4)) ** 2) * on)
    o, g = [z * (P[:, 1] > K.hc[1] - .14) * smooth(.050, .070, kn) for z in (o, g)]; return o, g, smooth(.24, -.02, al)
def glowm(A, N, q, P): o, g, up = cracks_(q, P); return np.maximum(smooth(.0, .5, o), g * .55) * facem(q, P), mix(X('#2f9a52'), X('#c8ff9a'), smooth(.25, .9, o) * (.55 + .45 * up)), .12 + (.35 + .80 * up) * smooth(.25, .9, o)
borrow(G_, 'leaf_01_s1', 'leafspots', 'spotm', change={'leafspots': [("V(0, np.interp(z, [-9, 9], [K.S, K.S]), z)", "V(0, 1.045, z)")]}); SPT = leafspots(((-.44, -.02, 6, 14), (-.45, .00, 6, 40), (-.44, -.04, 6, 66), (-.43, -.22, 4, 92)), .084, 6)
# ------------------------------------------------------------------ short fur in layers
def flow_(p, n): d = V(.0, -.40, -1.) if p[2] > -.30 else V(.05, -.95, -.55); return unit(d - n * (d @ n))
def fuzz(rows, L_, W):
    for z, m, a0, a1 in rows:
        for i in range(m):
            a = np.radians(lerp(a0, a1, (i + rr.uniform(.2, .8)) / m)); q = K.hit(V(0, 1.040, z + rr.uniform(-.015, .015)), V(np.sin(a), np.cos(a), 0), .5)
            if q is None or q[0][0] < .006: continue
            p, n = q; d = unit(flow_(p, n) + np.cross(n, flow_(p, n)) * rr.uniform(-.35, .35)); l = L_ * rr.uniform(.75, 1.25); P = np.array([p - n * .012 - d * l * .1, p + n * .004 + d * l * .30, p + n * .004 + d * l * .68, p + n * .010 + d * l]); C, _ = settle(P[1:], .004, .010); C[-1] += n * .008; bn = 'baR' if p[2] < -.19 and p[1] < .96 else 'faR' if p[2] > .13 and p[1] < .94 else 'hips' if p[2] < -.24 else 'spine' if p[2] < .06 else 'chest'; lock(np.vstack([P[:1], C]), n, W * rr.uniform(.8, 1.2), 'fuzz', bn, True, .34, 5, 5, .3)
fuzz([(z, 10, 3, 150) for z in np.linspace(.20, -.46, 12)], .092, .0155)
borrow(G_, 'leaf_01_s1', 'tuftat')
for i in range(330):   # head
    y = 1 - 1.75 * (i + .5) / 330; a = i * 2.39996; d = V(abs(np.sqrt(max(0, 1 - y * y)) * np.sin(a)), y, np.sqrt(max(0, 1 - y * y)) * np.cos(a)); q = K.hit(h(0, .02, -.01), d, .5)
    if q is None: continue
    p = q[0]; r_ = (p - HC) / H
    if facem(r_[None], p[None])[0] > .12 or np.linalg.norm((r_ - V(*EA)) * V(1, 1, .9)) < .088 or r_[2] > .22: continue
    tuftat(h(0, .02, -.01), d, (.10, -.25 - .6 * (r_[1] < 0), -1.) if r_[2] < .11 else (.70, .25 if r_[1] > .03 else -.45, -.60), .058, .0112, 'head')
for t in np.linspace(.06, .96, 11):   # neck
    j = int(t * 59); NL_ = catmull([V(0, 1.10, .240), K.nk[0], K.nk[1], K.nk[2], HC + V(0, -.02, -.09)], 60); o = NL_[j]
    for a in np.linspace(8, 172, 8): a = np.radians(a + rr.uniform(-8, 8)); tuftat(o, (np.sin(a), .4 * np.cos(a), -np.cos(a)), (.05, -1, -.40), .082, .0140, 'neck1' if t > .55 else 'neck')
for C_, us, bn1, bn2, uc in ((FC, (.02, .09, .16, .23, .30, .37), 'faR', 'fbR', .46), (BC, (.06, .12, .18, .24, .30, .36, .42), 'baR', 'bbR', .30)):   # upper legs
    for u in us:
        o = C_[int(u * (len(C_) - 1))]
        for a in np.linspace(0, 300, 6): a = np.radians(a + rr.uniform(-20, 20)); tuftat(o, (np.sin(a), 0, np.cos(a)), (0, -1, -.15), .074, .0128, bn1 if u < uc else bn2)
NL = catmull([V(0, 1.06, .235), K.nk[0], K.nk[1], K.nk[2], HC + V(0, -.02, -.09)], 60)
def nring(t, a, far=.5): j = t * 59; o = V(*[np.interp(j, np.arange(60), NL[:, i]) for i in range(3)]); T = unit(NL[min(59, int(j) + 2)] - NL[max(0, int(j) - 2)]); U = unit(V(0, 0, -1) + T * T[2]); d = U * np.cos(a) + V(1, 0, 0) * np.sin(a); p, n = K.hit(o, d, far); return p, n, T
for row, (t, L_, m, W) in enumerate(((.95, .150, 9, .0180), (.84, .155, 9, .0190), (.72, .160, 9, .0195), (.60, .165, 9, .0200), (.48, .165, 9, .0205), (.36, .150, 8, .0205))):   # a mane that has only just started: throat and crest
    for i in range(m):
        a = (i + (.5 if row % 2 else .08)) / m * pi * .985; p, n, T = nring(t, a); fr = smooth(1.9, 2.9, a); L2 = L_ * rr.uniform(.8, 1.2) * (1 + .25 * fr); dn = unit(V(.05 * np.sin(a), -1, lerp(-.50, .30, fr))); sd = np.cross(dn, n); wv = rr.uniform(.4, 1.) * (-1) ** (i + row) * .018; P = np.array([p - n * .02 + V(0, .02, 0), p + dn * L2 * .25, p + dn * L2 * .55 + sd * wv, p + dn * L2 * .8 - sd * wv * .6, p + dn * L2 + sd * wv * 1.2]); C, g = lay(P, .008 + .0025 * (5 - row), 8, .006); lock(C, g, W * rr.uniform(.85, 1.15), 'mane', 'neck1' if t > .6 else 'neck', True, .42, 7, 6, .35)
# ------------------------------------------------------------------ the short cape: real leaves, too many of them, none lies as it should
for row, (z, y0, m, a0, a1, L_, W) in enumerate(((-.115, 1.045, 6, 6, 88, .150, .042), (-.030, 1.045, 7, 3, 98, .155, .044), (.055, 1.045, 7, 6, 106, .155, .044), (.135, 1.045, 7, 3, 104, .150, .042), (.205, 1.070, 6, 8, 96, .140, .040))):
    for i in range(m):
        a = np.radians(lerp(a0, a1, (i + (.5 if row % 2 else .15)) / m) + rr.uniform(-3, 3)); q = K.hit(V(0, y0, z + rr.uniform(-.012, .012)), V(np.sin(a), np.cos(a), .10), .5)
        if q is None: continue
        p, n = q; d = V(.10, -.42 - .5 * np.sin(a), -1.); d = unit(d - n * (d @ n) + np.cross(n, d) * rr.uniform(-.22, .22)); l = L_ * rr.uniform(.82, 1.2); up = rr.uniform(.10, .34) + (.30 if rr.random() < .22 else 0); P = np.array([p - n * .008, p + d * l * .30 + n * .020, p + d * l * .66 + n * (.018 + l * up * .45), p + d * l + n * (.012 + l * up)]); leafg(P, n - d * .2, W * rr.uniform(.85, 1.15), 'leafc', 'chest' if z > .04 else 'spine', p[0] > .010, .30, .32, .04, 5, 9, 5)
# ------------------------------------------------------------------ haunch: the leaf spots of the fawn open, one after the other
k_ = 0
for p, d, L_ in zip(SPT[0], SPT[1], SPT[3]):
    if p[2] > -.20 or p[0] < .02: continue
    n = K.hit(p + unit(p - V(0, 1.045, p[2])) * -.05, unit(p - V(0, 1.045, p[2])), .2); n = unit(p - V(0, 1.045, p[2])) if n is None else n[1]; bn = 'baR' if p[2] < -.19 and p[1] < .96 else 'hips'; k_ += 1
    if k_ % 3 == 0: blossom(p + n * .012, n + V(0, .25, -.1), .050 * (1.15 if k_ % 2 else .9), bn, True, k_, .42)
    elif k_ % 3 == 1: egg(p + n * .012, V(.8, 1.3, .8) * .0135, 'bud', bn, True, n + V(0, .4, -.6), 7, 8)
# ------------------------------------------------------------------ ears: leaves, both up
for L_, W, d, pal_n in ((.315, .066, V(.94, .34, -.26), 'ear'), (.190, .038, V(.86, -.10, -.40), 'ear')): d = unit(d); p, n = K.hit(h(.05, .065, -.075), V(1, .16, -.10), .4); leafg([p - n * .02, p + d * L_ * .30 + V(0, .014, 0), p + d * L_ * .68 + V(0, .012, 0), p + d * L_ + V(0, -.026, -.01)], V(.12, .40, .95), W, pal_n, 'head', True, .42, .30, .03, 5, 15, 9)
p, n = K.hit(h(.05, .090, -.010), V(1, .62, .20), .4); blossom(p + n * .016, V(.70, .40, .72), .062, 'head', False, .4, .34, True); g = unit(V(.55, .95, -.1)); leafg([p, p + g * .035 + V(0, 0, .008), p + g * .070, p + g * .098], V(.3, .2, 1), .019, 'jleaf', 'head', False, .25, .3, .0, 4, 8, 5)
for i in range(11):   # tuft between the antlers
    a = lerp(-70, 70, i / 10) + rr.uniform(-6, 6); x_ = np.sin(np.radians(a)); L_ = .080 * (1 - .25 * abs(x_)) * rr.uniform(.85, 1.2); p, n = K.hit(h(x_ * .034, .05, .010 + .022 * (i % 2)), V(x_ * .25, 1, .12), .4); f = unit(V(x_ * .95, .35, .55 - .5 * (i % 2))); lock([p - n * .010, p + n * L_ * .30 + f * L_ * .12, p + n * L_ * .44 + f * L_ * .45, p + n * L_ * .30 + f * L_ * .85], n + V(0, .2, .3), .0115, 'mane', 'head', False, .45, 7, 6, .4)
# ------------------------------------------------------------------ the ring is still open: two plaited branches in bud, sparks jump the gap
LEAN = .34; EX, EY, EZ = V(1, 0, 0), V(0, np.cos(LEAN), -np.sin(LEAN)), V(0, np.sin(LEAN), np.cos(LEAN)); RX, RY = .285, .285; CC = V(0, B0[1], B0[2]) + EY * (RY + .05)
def ring(deg, dr=0., dz=0.): a = np.radians(deg); return CC + EX * (RX + dr) * np.sin(a) - EY * (RY + dr) * np.cos(a) + EZ * (dz - .05 * np.sin(a) ** 2)
rad_ = lambda deg: EX * np.sin(np.radians(deg)) - EY * np.cos(np.radians(deg)); tan_ = lambda deg: EX * np.cos(np.radians(deg)) + EY * np.sin(np.radians(deg))
RC = catmull([B0 - EY * .035, B0 + EX * .012 + EY * .025, B0 + EX * .050 + EY * .048] + [ring(q) for q in (32, 55, 80, 105, 128, 146)], 80); near = lambda deg: RC[int(np.argmin(np.linalg.norm(RC - ring(deg), axis=1)))]
for k, r0 in ((0, .0235), (1, .0215)): C = np.array([rope(RC, [.009, .017, .019, .016, .012, .006], k * 180, 2.6, u) for u in np.linspace(0, 1, 46)]); tube(C, [r0 * 1.15, r0 * 1.08, r0, r0 * .82, r0 * .60, r0 * .22], 'bough', 'head', 46, 8, True, .0, .75)
def twig(p, d0, d1, l, r0, n=12): d0, d1 = unit(d0), unit(d1); return tube([p - d0 * r0, p + d0 * l * .35, p + d0 * l * .62 + d1 * l * .14, p + d0 * l * .74 + d1 * l * .45], [r0, r0 * .75, r0 * .5, .0026], 'twig', 'head', n, 6, True, .35, 1.)
for i, (deg, l, r0) in enumerate(((44, .205, .0170), (76, .185, .0150), (106, .140, .0120), (130, .095, .0090))):
    p = near(deg); C, T, _ = twig(p, rad_(deg) + tan_(deg) * .25 + EZ * .12, tan_(deg) * .5 + rad_(deg) * .45 + EY * .9, l, r0)
    if i in (1,): blossom(C[-1] - T[-1] * .004, T[-1] * .55 + EZ * .9, .058, 'head', True, deg, .42, True)
    elif i == 3: blossom(C[-1], T[-1] * .8 + EZ * .6, .036, 'head', True, deg, .8)
    else: egg(C[-1] + T[-1] * .010, V(.8, 1.4, .8) * .0165, 'bud', 'head', True, T[-1], 7, 9)
    for q, sg in ((6, 1), (9, -1)): d = unit(T[q] + tan_(deg) * sg * .9 + EZ * .2); leafg([C[q], C[q] + d * .032 + EZ * .006, C[q] + d * .062 + EZ * .008, C[q] + d * .088], EZ, .018, 'jleaf', 'head', True, .25, .3, .0, 4, 7, 5)
    if l > .15: egg(C[7] + rad_(deg) * .014 + EZ * .012, V(.8, 1.35, .8) * .0115, 'bud', 'head', True, T[7] + EZ * .5, 6, 8)
for i, deg in enumerate((36, 60, 68, 90, 98, 116, 122, 138, 145)): p = near(deg); s_ = (-1) ** i; d = unit(rad_(deg) * s_ + tan_(deg) * .8 + EZ * .15 * (-1) ** (i // 2)); q = p + rad_(deg) * s_ * .018; l = .082 + .02 * np.sin(i * 2.1); leafg([q, q + d * l * .35 + EZ * .008, q + d * l * .7 + EZ * .008, q + d * l], EZ, .021, 'jleaf', 'head', True, .25, .3, .0, 4, 7, 5)
for i, deg in enumerate((50, 84, 112, 134)): p = near(deg); n = unit(EZ + rad_(deg) * .4 * (-1) ** i); egg(p + n * .026, V(.8, 1.35, .8) * .0125, 'bud', 'head', True, n + EY * .8, 6, 8)
for i, q in enumerate(np.linspace(150, 210, 8)): egg(ring(q, .006 * np.sin(i * 2.2), .008 * np.cos(i * 3.)), V(1.5, .9, .9) * (.0062 + .0030 * np.cos((q - 180) / 30 * 1.5)), 'gold', 'head', False, tan_(q), 6, 8)
for a, l in ((.6, .06), (1.5, .08), (2.6, .06), (4.3, .08)):   # roots of the antlers grip the brow
    d = V(np.cos(a), 0, np.sin(a)); pts = [B0 + EY * .026 + d * .013]
    for s_ in (.4, .75, 1.): o = B0 + d * (.018 + l * s_ * .7) + V(0, .10, 0); g = np.linspace(0, .4, 200); fz = field(K.base, o - V(0, 1, 0) * g[:, None]); i_ = np.nonzero(fz < 0)[0]; pts.append(o - V(0, g[i_[0]] if len(i_) else .1, 0) + V(0, .006 * (1 - s_) - .003, 0))
    tube(pts, [.0170, .0125, .0080, .0022], 'twig', 'head', 9, 6, True, 0., .4)
# ------------------------------------------------------------------ the mark: the split breast, plaited rim, and in it the sprout that has just thrown off its shell
def RP(a, r=1.):   # rim point, laid on the breast
    x, y = np.sin(a) * (KR[0] + .012) * r, np.cos(a) * (KR[1] + .012) * r; g = np.linspace(.62, .10, 260); fz = field(BASE0, np.c_[np.full(260, x), np.full(260, KH[1] + y), g]); i_ = np.nonzero(fz < 0)[0]; return V(x, KH[1] + y, g[i_[0]] if len(i_) else KH[2])
bb = b.p[:]; b.p = [q for q in b.p if q[-1] > 0]; BASE0 = b.arrays(); b.p = bb
RM = np.array([RP(a) for a in np.linspace(0, 2 * pi, 70)]); RD = np.array([unit(V(np.sin(a), np.cos(a), 0)) for a in np.linspace(0, 2 * pi, 70)])
for k in range(3): w_ = np.linspace(0, 2 * pi, 70) * 8 + k * 2.094; tube(RM + (RD * np.cos(w_)[:, None] + V(0, 0, 1) * np.sin(w_)[:, None]) * .0080 + V(0, 0, .002), [.0098] * 4, 'bough', 'chest', 70, 6)
SB = KH + V(0, -.056, -.008); B('orb1', 'chest', SB); egg(SB, V(.0190, .0215, .0190), 'heart', 'orb1', False, (0, 1, 0), 9, 12); ST, _, _ = tube([SB + V(0, .012, 0), SB + V(.006, .046, .004), SB + V(-.004, .080, .008), SB + V(.001, .104, .012)], [.0062, .0052, .0044, .0030], 'sap', 'orb1', 12, 6)
for q, a, l, w in ((11, .25, .058, .0195), (11, 2.89, .056, .0190), (11, 1.57, .034, .0110), (6, .5, .026, .0085)): d = unit(V(np.cos(a), .55, np.sin(a) * .6 + .20)); leafg([ST[q], ST[q] + d * l * .35 + V(0, .004, 0), ST[q] + d * l * .7 + V(0, .003, 0), ST[q] + d * l - V(0, .004, 0)], V(0, .7, .9) - d * .2, w, 'sprout', 'orb1', False, .25, .2, .02, 4, 9, 5)
for sg in (1, -1): leafg([SB + V(sg * .006, -.022, .010), SB + V(sg * .024, -.012, .012), SB + V(sg * .030, .008, .010), SB + V(sg * .034, .022, .004)], V(sg, -.2, .3), .015, 'shell', 'orb1', False, -.35, .1, .0, 2, 7, 5)
for x, y, z, r in ((.018, .050, .030, .0050), (-.018, .020, .026, .0040), (.006, .078, .045, .0038), (-.010, -.030, .040, .0034)): egg(KH + V(x, y, z), V(1, 1, 1) * r, 'mote', 'orb1', False, (0, 1, 0), 5, 7)
# ------------------------------------------------------------------ tail: the bud has burst; it flags like a deer's, half of it blossom
TT = unit3(np.gradient(TP, axis=0)); tb = lambda q: f'tail{min(2, int(q * 3))}'
for row in range(5):
    t = .04 + row * .17; j = int(t * 63); T = TT[j]; U = unit(np.cross(T, V(1, 0, 0)))
    for i in range(5): a = (i + .5 * (row % 2)) / 4.5 * pi; d = U * np.cos(a) + V(1, 0, 0) * np.sin(a); rd = np.interp(t, [0, .3, 1], [.046, .036, .014]); l = .19 * rr.uniform(.85, 1.2); j2 = min(63, int(j + l / .60 * 63)); E1 = TP[j2] + TT[63] * max(0, j + l / .60 * 63 - 63) / 63 * .60; wv = rr.uniform(-.018, .018); P = np.array([TP[j] + d * rd * .4, lerp(TP[j], E1, .33) + d * (rd + .012), lerp(TP[j], E1, .68) + d * (rd * .8 + .020) + V(wv, 0, 0), E1 + d * (.020 + .012 * (i % 2)) + V(wv, 0, 0)]); P[:, 0] = np.maximum(P[:, 0], .003); lock(P, d, .024 * rr.uniform(.85, 1.15), 'tailh', tb(min(.99, t + .06)), True, .45, 8, 6)
for t, a, R_ in ((.10, .4, .056), (.12, 1.5, .054), (.28, .9, .056), (.32, 2.0, .046), (.46, .3, .050), (.52, 1.4, .048), (.68, .8, .042), (.74, 1.9, .036), (.90, .5, .032)): j = int(t * 63); U = unit(np.cross(TT[j], V(1, 0, 0))); d = unit(U * np.cos(a) + V(1, 0, 0) * np.sin(a)); blossom(TP[j] + d * np.interp(t, [0, .3, 1], [.056, .054, .032]), d + V(0, .15, 0), R_, tb(t), True, R_ * 90, .42)
# ------------------------------------------------------------------ the first petals break loose and drift after the jump
for i, bn in enumerate(('orb2', 'orb3', 'orb4')): f = pi / 2 - i * 2 * pi / 3; B(bn, 'root', V(np.sin(f), .8, np.cos(f)) * .8)
PL = catmull([V(.05, 1.10, -.72), V(.24, 1.08, -.90), V(.52, .96, -.84), V(.74, .78, -.52), V(.82, .60, -.08), V(.74, .50, .34)], 200); PT = unit3(np.gradient(PL, axis=0)); r3 = np.random.default_rng(5); FL = []
for i in range(120):
    u = r3.uniform(0, 1) ** 1.35; j = int(u * 199); T = PT[j]; o1 = unit(np.cross(T, V(0, 1, 0))); o2 = np.cross(o1, T); w_ = np.interp(u, [0, .2, 1], [.080, .085, .035]); p = PL[j] + o1 * np.clip(r3.normal(), -1.6, 1.6) * w_ + o2 * np.clip(r3.normal(), -1.6, 1.6) * w_; l = r3.uniform(.7, 1.2) * np.interp(u, [0, 1], [.078, .046])
    if len(FL) >= 34 or any(np.linalg.norm(p - q) < .072 for q in FL) or field(K.base, p[None])[0] < .05: continue
    FL.append(p); bn = 'tail2' if u < .10 else 'orb2' if u < .5 else 'orb3'; d = unit(T + r3.normal(size=3) * .55); n = unit(r3.normal(size=3) + V(.5, .3, .8)); leafg([p - d * l * .5, p - d * l * .15 + n * l * .06, p + d * l * .2 + n * l * .16, p + d * l * .5 + n * l * .34], n, l * .40, 'petal' if i % 6 else 'jleaf', bn, False, .20, .10, .0, 2, 6, 5, PET, .002, False)
# ------------------------------------------------------------------ where it steps, something opens
for bn, C, d in TOES:
    q = V(d[2], 0, -d[0])
    if rr.random() < .5: p = C[3] + V(0, .012, 0) + q * rr.choice([-1, 1]) * .010; blossom(p, V(0, 1, 0) + d * .5 + q * rr.uniform(-.3, .3), .026 * rr.uniform(.8, 1.2), bn, True, rr.uniform(0, 6), .5)
    s_ = rr.choice([-1, 1]); p = C[4] + q * s_ * .006; g = unit(d * .4 + q * s_ * .7 + V(0, .9, 0)); l = rr.uniform(.040, .060); leafg([p, p + g * l * .4, p + g * l * .75 + d * .004, p + g * l + d * .010], V(0, .5, 0) + d - g * .3, .0095, 'sprout', bn, True, .3, .2, .0, 2, 5, 3, LP, .002, False)
B('perch0', 'root', V(0, 0, 0))
for (x, z), k, nb in (((-.112, .420), .85, 4), ((.105, -.10), .60, 2)):
    egg(V(x, .003, z), V(.042, .007, .042) * k, 'gold', 'perch0', False, (0, 1, 0), 5, 12)
    for i in range(nb): f = i * 2.399 + x * 9; r = (.032 + .045 * np.sqrt(i / nb)) * k; q = V(x + np.sin(f) * r, 0, z + np.cos(f) * r); tip = q + V(np.sin(f) * .02, (.080 - .012 * i) * k, np.cos(f) * .02); tube([q - V(0, .01, 0), lerp(q, tip, .5) + V(.004, 0, 0), tip], [.0042, .0034, .0028], 'sap', 'perch0', 5, 4); blossom(tip, V(np.sin(f) * .5, 1, np.cos(f) * .5 + .2), (.046 - .004 * i) * k, 'perch0', False, f, .5)
    for i in range(10): f = i * 2.399 + 1; r = (.02 + .075 * np.sqrt(i / 10)) * k; q = V(x + np.sin(f) * r, -.01, z + np.cos(f) * r); g = unit(V(np.sin(f) * .5, 1, np.cos(f) * .5)); l = r3.uniform(.05, .09) * k; leafg([q, q + g * l * .5, q + g * l + V(np.sin(f), -.2, np.cos(f)) * l * .22], V(np.sin(f), .3, np.cos(f)), .009 * k, 'sprout', 'perch0', False, .3, .2, .0, 2, 5, 3, LP, .002, False)
# ------------------------------------------------------------------ paint
borrow(G_, 'leaf_01_s1', 'legbark', 'furc', 'coat_', 'bark_', 'shinsap', 'nose_', 'lips_', 'lash_', change={
    'legbark': [('smooth(.300, .215, P[:, 1] + .13 * n)', 'smooth(.70, .56, P[:, 1] + .34 * n + .10 * (P[:, 2] < -.05))')],
    'furc': [('P[:, 1] > .80', 'P[:, 1] > 1.18'), ('smooth(.38, .80, P[:, 1])', 'smooth(.70, 1.20, P[:, 1])'), ('.30 + .34 * up', '.24 + .32 * up'), ('smooth(.52, .46, P[:, 1] + .05 * (g - .5))', 'smooth(.98, .91, P[:, 1] + .05 * (g - .5))'), ('smooth(.36, .42, P[:, 1])', 'smooth(.80, .86, P[:, 1])'), ('smooth(.40, .46, P[:, 1])', 'smooth(.82, .88, P[:, 1])')],
    'nose_': [('V(0, -.038, .348)', 'V(0, -.032, .436)'), ('.030 * (1', '.0305 * (1'), ('.0255', '.0265'), ('0 * wx + .034', '0 * wx + .038'), ("X('#7a3a50'), X('#d88a94')", "X('#64304a'), X('#b87080')")],
    'lips_': [('smooth(.196, .228, z)', 'smooth(.232, .272, z)'), ('(z > .30)', '(z > .385)'), ('smooth(-.095, -.088, q[:, 1])', 'smooth(-.100, -.093, q[:, 1])'), ('smooth(-.058, -.066, q[:, 1])', 'smooth(-.054, -.062, q[:, 1])'), ('[.19, .24, .29]', '[.23, .29, .35]')],
    'lash_': [('V(.182, .024, .090), V(.186, .034, .058), V(.180, .052, .022)', 'V(.172, .034, .112), V(.180, .048, .070), V(.174, .076, .014)')]})
def split_(A, N, q, P): d = np.linalg.norm((A - KH) * V(1.6, .78, .35), axis=1); g = fib(P, (90, 14, 90), 1.); return smooth(.112, .080, d + .050 * (g - .5)), ramp(BARK, np.clip(.36 + 1. * (g - .5), 0, 1)), 0.
def splitin(A, N, q, P): v = (A - KH) / V(KR[0] + .002, KR[1] + .002, .084); d = np.linalg.norm(v, axis=1); m = smooth(1.10, .98, d) * (((KH - P) * N).sum(1) > 0); return m, ramp(['#ffd25a', '#ee8418', '#8a340e'], np.clip((A[:, 2] - KH[2] + .070) / .085, 0, 1)), .85
K.coat('#22a873', '#22a873', '#22a873', 'bare', .04, 1., tone=.04, gap=.2, nose=None, mouthc='#5a2030', rough=.71, marks=[coat_, bark_, shinsap, split_, splitin, face_, glowm, lash_, nose_, lips_])
skin0, pal0 = K._skin, K._pal; borrow(G_, 'leaf_01_s1', 'skin', change={'skin': [('P[:, 1] > .80', 'P[:, 1] > 1.18'), ('smooth(.196, .228, q[:, 2])', 'smooth(.232, .272, q[:, 2])')]})
borrow(G_, 'leaf_01', 'pal', change={'pal': [('smooth(1.35, .50, P[:, 1])', 'smooth(1.30, .90, P[:, 1])'), ('smooth(1.30, 1.42, P[:, 1])', 'smooth(1.22, 1.34, P[:, 1])'), ("['#3a2a5c', '#7a4a98', '#c882c4', '#ff9a9c', '#ffd8b8']", "['#177058', '#4bb07c', '#f0a890', '#ff8f88', '#ffe2c4']")]}); pal_ = pal
def pal(p, t, x, P, N, wob=0.):
    nm = next(k for k, v in K.pals.items() if v is p); s_ = np.abs(x - .5) * 2
    if nm == 'fuzz': c_, g, m = furc(P, N); c_ = c_ * (.90 + .20 * smooth(.2, 1., t) - .10 * s_ ** 2)[:, None]; return c_, .0014 * (noise3(np.c_[x * 14, t * 2, P[:, 2] * 3], 1., 2) - .5), np.full(len(t), .66), c_ * (.05 * m)[:, None]
    if nm == 'leafc':   # leaves of the cape: every one its own green, young ones lime, a few already turn coral at the tip
        i_ = np.floor(noise3(P, 2.6, 2) * 40); u = (np.sin(i_ * 12.9898) * 43758.5453) % 1; vn = np.maximum(smooth(.10, .03, s_), smooth(.09, .03, np.abs(((t - s_ * .16) * 6 % 1) - .5)) * .7 * smooth(1., .7, s_)); c_ = ramp(['#0b4a44', '#157a5c', '#2fae70', '#8ade80'], np.clip(.10 + t * .70 + .22 * s_ + .35 * (noise3(P, 6., 2) - .5), 0, 1)) * (.88 + .24 * noise3(P, 40., 2))[:, None]; c_ = mix(c_, X('#d8f7a0'), vn * .55); c_ = mix(c_, X('#ff9a84'), smooth(.72, 1., t + .5 * (noise3(P, 5., 2) - .5)) * .45); return c_, -.0012 * vn, np.full(len(t), .58), c_ * (.06 + .12 * vn)[:, None]
    c_, hm, ro, em = pal_(p, t, x, P, N, wob)
    if nm == 'ear': c_ = mix(c_, X('#ffd0c0'), .06)
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.70, .57, .74); K.alive = .10
# ------------------------------------------------------------------ pose: never still; one foreleg in the air, it looks round for the next thing
K.pose = dict(neck=[-.08, .16, 0], neck1=[.02, .16, 0], head=[.10, .20, -.10], faL=[-1.00, 0, -.04], fbL=[1.55, 0, 0], fcL=[.25, 0, 0], faR=[.06, 0, .05], baR=[.16, 0, .03], bbR=[-.10, 0, 0], baL=[-.20, 0, -.03], bbL=[.12, 0, 0], tail0=[.10, .16, 0], tail1=[.05, .12, 0], root=[0, -.12, 0])
from wonder import wonder
wonder(K, into='petals', shed=['petal'], flow=[('mane', .4), ('leafc', .5), ('tailh', .1)], trace='blossoms', power=tuple(KH), reach=.20)
K.save(res=.0052, tris=26000, head_tex=2.4)
