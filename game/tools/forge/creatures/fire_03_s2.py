"""FIRE 3, stage 2. BRANDAREL, all wings and no brakes.
One idea: half of its flight feathers have not come yet, and where one is missing a flame has grown instead. It flies on whatever is there.
Power: the gaps in its wings; the harder it brakes the higher the fire stands in them, and burnt feathers come loose and fly along beside it.
Clear mark of the family: the ring of fire round the eye (now a ragged first mask), the flame at the nape, the feathers of coal that have let go. Brandil owns one of each, Brandavar is made of them.
The restless one: head first, feet stretched out to stop, soot down still sticking between the first smooth feathers, a hooked beak it is very proud of."""
import os; os.environ['STAGE'] = '2'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from chicks import *
from firekit import Fire
GLOW = '#ff8a3a'
K = Bird('fire_03_s2'); b, B, pal, AIR = start(K); X_, UP, X = V(1, 0, 0), V(0, 1, 0), hexc; rg = np.random.default_rng(12)
pal('dn', ['#a8300c', '#2b2830', '#3a3744', '#5a5568'], rough=.92, glow=(.18, 0.)); pal('dn_f', ['#3a1a18', '#2a2732', '#45414f', '#6b6577'], rough=.92); pal('dn_e', ['#1f1c25', '#3a2229', '#a8300e', '#ff9a30'], rough=.88, glow=(0., .55))
pal('soot', ['#17161c', '#2e2b36', '#4a4657'], barbs=.22, under=.40, rim='#7a7389', rimw=.12, rough=.7); pal('ink', ['#100f14', '#24222b', '#38343f'], barbs=.22, under=.40, rim='#5e586b', rimw=.10, rough=.7); pal('ruff', ['#14131a', '#2b2833', '#6a2416', '#ff8a2c'], barbs=.2, under=.35, rough=.75, glow=(0., .40))
pal('w_k', ['#24222b', '#1b1a21', '#211f28', '#2c2933'], rib='#0c0b10', barbs=.30, vane=40, rough=.64); pal('w_e', ['#24222b', '#1a1920', '#1c1a21', '#5a1a10', '#f0560e', '#ffc04a'], rib='#0c0b10', barbs=.30, vane=40, rough=.66, glow=(0., .55)); pal('w_g', ['#4a4656', '#635e70', '#7d778a', '#8f899b'], rib='#34313d', barbs=.30, vane=40, bars=('#35323f', (.45, .68), .028), rough=.7)
pal('brow', ['#0f0e13', '#2a2832', '#4e4a5b'], rib='#17161c', rough=.62); pal('beak', ['#ffbe3c', '#f5a22c', '#7a3f1c', '#241a18', '#110e0e'], horn=1., rough=.62); pal('beaklo', ['#ffbe3c', '#e88f26', '#4a2c20'], horn=1., rough=.62); pal('claw', ['#4a3630', '#241a18', '#100d0d'], rough=.5); pal('tongue', ['#5a120a', '#d8451c', '#ff8a3a'], rough=.6, glow=(.05, .10))
# ---- body: thrown forward, the breast nearly on the ground, everything else is still coming
PIT = 26; R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); c = V(0, .800, -.02); K.H = H = 1.06; K.hc = hc = V(0, 1.150, .520); K.S, K.L = .9, .5; h = K.h; N0 = c + fw * .25 + up * .045; T0 = c - fw * .36 + up * .02; K.nk, K.nb, K.tail = [N0, hc], N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .20); B('spine', 'hips', c - fw * .02); B('chest', 'spine', c + fw * .12); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.09, -.09) * H); B('jaw', 'head', h(0, -.04, .07)); B('tail0', 'hips', T0)
b.ell('spine', c - fw * .02, [.150, .146, .270], .08, R_); b.ell('chest', c + fw * .13 - up * .030, [.166, .162, .190], .08, R_); b.ell('hips', c - fw * .22, [.124, .120, .170], .08, R_); b.chain('neck', [N0 - fw * .06, lerp(N0, hc, .45) + V(0, .015, -.02), hc + V(0, -.06, -.07)], [.122, .098, .096], .08)
e, cc = K._e, K._c; K.nz = .4
e('head', (0, .010, -.030), (.134, .120, .160), .05); e('head', (.050, -.038, .040), (.078, .070, .100), .05); e('head', (0, .034, .060), (.100, .072, .102), .05); cc('head', (0, .000, .110), (0, -.004, .172), .058, .044, .035); e('jaw', (0, -.048, .108), (.044, .026, .070), .03)
K.eyeball((.096, .012, .096), (.76, -.01, .65), 7, .0570, 1.44, [(-1.06, -.24), (-.82, .06), (-.38, .30), (.16, .46), (.66, .46), (1.04, .14), (.92, -.38), (.48, -.76), (-.10, -.84), (-.64, -.68), (-.94, -.46)], sink=.004, hollow=(1.50, 1.38, .72), lift=.38, rim=(.0050, .0100), paint=iris(['#fff2b8', '#ffc83e', '#ff8a1e', '#e2480e', '#8a1c10'], rim='#200a0a', dark='#090507', pupil=.42, radial=True, top=.55, glow=.72))
BL = catmull([h(.036, .024, .166), h(.078, .042, .141), h(.126, .050, .082), h(.146, .040, -.005), h(.128, .020, -.105)], 60); bl = lambda t: BL[int(np.clip(t, 0, 1) * 59)]
for t0, t1, r0, r1 in ((0, .30, .007, .014), (.30, .60, .014, .013), (.60, 1., .013, .003)): b.cap('head', bl(t0), bl(t1), r0 * H, r1 * H, .024 * H)
# ---- wings thrown up and forward to brake
SH, EL, HN = c + fw * .15 + up * .085 + X_ * .125, V(.395, 1.180, -.130), V(.640, 1.420, -.010)
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', SH * m_); B('wb' + s_, 'wa' + s_, EL * m_); B('wc' + s_, 'wb' + s_, HN * m_)
b.cap('waR', SH, EL, .070, .044, .06); b.cap('wbR', EL, HN, .044, .032, .03); b.ell('wcR', HN + V(.035, .012, 0), [.050, .030, .026], .02)
# ---- legs stretched out in front: this is how it stops
J = [c - fw * .12 - up * .05 + X_ * .100, V(.170, .545, .125), V(.150, .310, -.040), V(.170, .052, .135)]
claws = legs(K, J, [.092, .050, .028, .028], ((-32, .180, .0225), (3, .215, .0245), (37, .180, .0225), (180, .120, .0210)), foot=.040); b.ell('bbR', J[1], [.055, .058, .055], .03)
K.freeze(); claws(1.); F = Fire(K, 5)
UPL = [(-.016, .118), (-.019, .172), (-.022, .218), (-.038, .248), (-.058, .262)]
K.loft([(.046, .118), (.054, .168), (.042, .220), (-.004, .258), (-.076, .264)], UPL, [.049, .048, .038, .023, .003], 'beak', 'head', n=40, ridge=.30, seg=24); K.loft([(-.015, .100), (-.019, .160), (-.023, .206), (-.039, .234)], [(-.047, .100), (-.053, .160), (-.049, .206), (-.042, .235)], [.049, .045, .034, .002], 'beaklo', 'jaw', n=24, seg=18, ridge=-.26); K.hard2([h(0, -.034, .095), h(0, -.028, .150), h(0, -.026, .188), h(0, -.034, .214)], [.022, .025, .020, .005], 'tongue', 'jaw', mirror=False, n=12, seg=12)
for r_, (o_, L_, w_) in enumerate(((-.003, .062, .0125), (.008, .062, .0115))):      # the brow of a hawk, two rows of small hard feathers
    for i in range(12):
        t = (i + .5 * (r_ % 2)) / 12.; p = bl(t) + V(0, o_, .004) * H; d = bl(min(1, t + .1)) - bl(max(0, t - .1)); p, n = K.hit(p + V(.002, .001, .006) * H, unit(V(.35 + .5 * t, .35 * (r_ - 1), 1 - .7 * t)), .3); K.hug(p, d, n, L_ * H * lerp(.75, 1., np.sin(np.pi * t)), w_ * H * (1 - .30 * t), 'brow', 'head', 'lance', .003 + .0015 * r_, .004, .14, m=6, nx=3)
# ---- the nape burns, twice as high as the feathers there
for x, z, L_, w in ((0., -.055, .40, .046), (.045, -.085, .31, .038), (-.045, -.100, .28, .036), (.012, -.140, .22, .030)): p, n = K.hit(h(x, .05, z), V(x * 4, 1, -.35), .5); F.lick(p - n * .016, unit(V(x * 5, .55, -1.)), L_, w, 'head', sway=.15, more=2)
for x, z, L_, a in ((.030, -.030, .100, .22), (.058, -.062, .090, .45), (.046, -.110, .105, .30)): p, n = K.hit(h(x, .05, z), V(x * 4, 1, -.1), .5); K.quill(p - n * .01, (a, .42, -1.), (0, 1, .5), L_ * H, .0170 * H, 'brow', 'head', 'lance', bend=.14, camber=.35, m=9, nx=3)
# ---- wing feathers: coal ones, grey young ones, and flames where one is missing
def arm(u): return lerp(SH, EL, u / .45) if u < .45 else lerp(EL, HN + V(.05, .02, 0), (u - .45) / .55)
wb_ = lambda u: 'waR' if u < .42 else 'wbR' if u < .86 else 'wcR'; DA, DB, DC = V(-.02, -.80, -.62), V(.34, -.78, -.55), V(.92, .42, -.12); wd = lambda u: unit(DA * (1 - u / .5) + DB * (u / .5) if u < .5 else lerp(DB, DC, ((u - .5) / .5) ** 1.15)); wn = lambda u: unit(V(-.25, .20, 1.) - wd(u) * (V(-.25, .20, 1.) @ wd(u)))
LEN = pch([0, .25, .5, .75, .92, 1.], [.32, .38, .42, .56, .60, .50]); kinds = 'gkek.gke.ek.eke'; n_ = len(kinds)
for i, k_ in enumerate(kinds):
    u = .03 + .97 * i / (n_ - 1); hand = u > .60; L_ = float(LEN(u)) * rg.uniform(.88, 1.10); o = arm(u) - wn(u) * (.004 + .003 * (i % 3))
    if k_ == '.': d_ = wd(u); [F.lick(arm(u) + d_ * .02 + ad_, d_ + V(.03, .10, 0), L_ * k9, .044 * k9, wb_(u), up=.22, sway=.10, mirror=True, more=2 if k9 == 1 else 1) for k9, ad_ in ((1., V(0, 0, 0)), (.68, V(.030, .012, .012)))]; continue
    K.quill(o, wd(u + rg.uniform(-.02, .02) if 0 < u < .97 else u), wn(u), L_, (.052 if hand else .062) * rg.uniform(.92, 1.08), 'w_' + k_, wb_(u), 'prim' if hand else 'cov', bend=-.08 + rg.uniform(-.05, .05), side=-.03 + rg.uniform(-.05, .05), camber=.18, twist=.16, m=13, nx=5)
    if k_ == 'e': d_ = wd(u); F.lick(o + d_ * L_ * .80 - wn(u) * .05 * L_, d_ + V(0, .22, -.10), .20 if hand else .14, .026 if hand else .020, wb_(u), sway=.10, mirror=True, more=1)
for r_, (cnt, q0, L_, w_, off, ks) in enumerate(((13, .0, .50, .056, .012, 'kgkkegk'), (14, -.02, .30, .048, .022, 'kkgk'), (15, -.035, .15, .038, .030, 'k'))):
    for i in range(cnt):
        u = (i + .5 * (r_ % 2)) / cnt; k_ = ks[(i * 3 + r_) % len(ks)]
        for sg in ((1, -1) if r_ < 2 else (1,)): K.quill(arm(u) + wd(u) * q0 + wn(u) * off * sg, wd(u), wn(u) * sg, float(LEN(u)) * L_ * rg.uniform(.92, 1.08), w_, {'k': 'ink', 'g': 'soot', 'e': 'ruff'}[k_] if r_ else 'w_' + k_, wb_(u), 'cov', bend=.02, side=rg.uniform(-.03, .03), camber=.16, twist=.10, m=8, nx=3, back=sg > 0 and r_ == 0)
ad = lambda u: unit(arm(min(1, u + .04)) - arm(max(0, u - .04)))
for i in range(16):
    u = lerp(.13, .97, i / 15); o = arm(u); e1 = unit(np.cross(ad(u), wn(u))); e1 = e1 if e1[1] > 0 else -e1
    for j in range(8): a = 2 * PI * (j + .5 * (i % 2)) / 8; p, n = K.hit(o, e1 * np.cos(a) + wn(u) * np.sin(a), .2); K.hug(p, wd(u) * .55 + ad(u) * .75, n, .112 * lerp(1.1, .8, u), .0245 * lerp(1.1, .85, u), 'soot' if (i * 5 + j * 3) % 4 == 0 else 'ink', wb_(u), 'lance' if i > 11 else 'cov', .003, .012, .22, m=7, nx=3)
# ---- tail: the first fork, one side longer than the other, fire at both ends
td = unit(-fw * .80 + V(0, .10, -.25)); tn = unit(np.cross(X_, td)); tn = tn if tn[1] > 0 else -tn
for i, (a, L_, k_) in enumerate(((0, .30, 'g'), (11, .37, 'k'), (-12, .35, 'k'), (23, .47, 'e'), (-25, .41, 'k'), (35, .55, 'e'), (-38, .47, 'e'))):
    a_ = rad(a); d_ = unit(td * np.cos(a_) + X_ * np.sin(a_)); K.quill(T0 - td * .06 + X_ * .008 * i * np.sign(a) - tn * .005 * i, d_, tn, L_, .054, 'w_' + k_, 'tail0', 'prim' if abs(a) > 20 else 'tail', bend=.06, side=.06 * np.sign(a), camber=.16, twist=-.05 * np.sign(a), mirror=False, m=11)
    if k_ == 'e' and abs(a) > 30: F.lick(T0 + d_ * L_ * .74, d_ + V(0, .22, 0), .26, .030, 'tail0', sway=.12, more=2)
# ---- body feathers in rows; soot down sticks out where they have not come yet
tone_ = lambda p: 'soot' if noise3(np.array([p]), 5.2, 2)[0] > .52 else 'ink'
for i in range(12):
    q = i / 11; o = c + fw * lerp(.31, -.34, q); k = 9
    for j in range(k):
        a = PI * (j + .5 * (i % 2)) / (k - .5); d = -up * np.cos(a) + X_ * np.sin(a)
        if a > PI + .01: continue
        p, n = K.hit(o, d, .5); mid = np.sin(a) < .02; p[0] *= not mid; strip = a < .75 and q < .62; K.hug(p, -fw + rg.uniform(-.12, .12) * X_ * (not mid), n, .125 * rg.uniform(.9, 1.1), .039, 'ruff' if strip else tone_(p), 'chest' if q < .30 else 'spine' if q < .68 else 'hips', 'cov', .004, .012, .18, mirror=not mid, m=7, nx=3)
for i in range(8):
    q = i / 7; o = lerp(N0 - fw * .02, hc + V(0, -.07, -.06) * H, q)
    for j in range(7):
        a = PI * (j + .5 * (i % 2)) / 6.5; ax = unit(hc - N0); s1 = unit(np.cross(X_, ax)); d = X_ * np.sin(a) + s1 * np.cos(a) * -1
        if a > PI + .01: continue
        p, n = K.hit(o, d, .3); mid = np.sin(a) < .02; p[0] *= not mid; K.hug(p, -ax, n, .110, .032, 'ruff' if n[1] < -.35 else tone_(p), 'neck', 'lance', .005, .014, .18, mirror=not mid, m=7, nx=3)
for A_, B_, bn, rows, k, L_ in ((J[0], J[1], 'baR', (.12, .34, .56, .78, .98), 9, .120), (J[1], J[2], 'bbR', (.10, .28, .46), 7, .095)):
    for i, t in enumerate(rows):
        for j in range(k): a = 2 * PI * (j + .5 * (i % 2)) / k; p, n = K.hit(lerp(A_, B_, t), V(np.cos(a), .05, np.sin(a)), .3); K.hug(p, (.02, -1, .3 if bn == 'baR' else -.6), n, L_ * rg.uniform(.85, 1.15), .030, 'ink' if (i * 7 + j * 3) % 4 else 'soot', bn, 'lance', .004, .020, .26, m=6, nx=3)
# ---- three feathers have let go and fly along, the fire behind them
for i, (q, d_, L_, s9) in enumerate(((V(.88, 1.02, .30), V(.50, .62, .55), .200, 1.), (V(-.98, 1.22, .22), V(-.62, .55, .50), .230, 1.1), (V(-.74, .74, .42), V(-.45, .50, .70), .155, .8))):
    d_ = unit(d_); B(f'orb{i}', 'chest', q); K.quill(q - d_ * L_ * .5, d_, (-d_[2], .3, d_[0]), L_, .036 * s9, 'w_e' if i < 2 else 'w_k', f'orb{i}', 'prim', bend=.10, side=.05, camber=.3, mirror=False, m=11, nx=5); F.lick(q - d_ * L_ * .22, -d_ + V(0, .16, 0), .19 * s9, .026 * s9, f'orb{i}', sway=.12, up=.3, more=1)
K.lay()
# ---- the face in short feathers; the ring of fire is a ragged mask now; what is left of the soot down
eb = K.ball; EO = eb['c'] + eb['d'] * eb['R']; T_ = cKDTree(BL); BK = h(0, .0, .180); hd = lambda P: np.linalg.norm((P - hc) / V(1, 1, 1.15), axis=1) < .185 * H
near = lambda P: np.minimum(np.linalg.norm(P - EO, axis=1) - eb['z'], np.linalg.norm(P - BK, axis=1) - .062 * H)
def kf(P, N): return hd(P) & (near(P) > .24 * eb['z']) & (T_.query(P)[0] > .023 * H) & (P[:, 1] > hc[1] - .150 * H)
down(K, kf, lambda P, N: lerp(.022, .056, smooth(.0, .13, near(P))), lambda P, N: lerp(.0140, .0270, smooth(.0, .12, near(P))), lambda P, N: np.where(near(P) < .030, 'dn_e', 'dn_f'), 'head', hc - V(hc[0], .22, .26), hc + V(.24, .24, .30), flow=lambda P, N: unit3((P - h(0, .01, .18))) + V(0, -.12, -.60), lift=.16, width=.42)
def kd(P, N): v = noise3(P + 2.3, 4.6, 2); return ~hd(P) & (v > .62) & (P[:, 1] > .58) & (P[:, 1] < 1.10) & (P[:, 0] < .28)
down(K, kd, .072, .030, 'dn', lambda P, N: np.where((P - c) @ fw > .22, 'neck', np.where((P - c) @ fw > .06, 'chest', np.where((P - c) @ fw > -.12, 'spine', 'hips'))), (0, .55, -.42), (.30, 1.12, .45), lift=.50, name='rest of the down', width=.40)
def feet(A, N, q, P): v = np.where(A[:, 1] < .10, np.hypot(A[:, 0] - J[3][0], A[:, 2] - J[3][2]), A[:, 1]) / .0210; sm = smooth(.72, .96, np.abs((v % 1) - .5) * 2) * smooth(-.4, .3, np.where(A[:, 1] < .10, N[:, 1], N[:, 2])); c_ = mix(X('#3a3440'), X('#1c1a21'), smooth(.4, -.5, N[:, 1])); return smooth(.34, .30, A[:, 1]), mix(c_, X('#ff6a14'), sm * .80), .38 * sm
def ring(A, N, q, P): D = A - eb['c']; u, v = D @ eb['u'] / eb['z'], D @ eb['v'] / eb['z']; d_ = poly(u, v, eb['shape']); n1 = noise3(P, 50., 3) - .5; m = smooth(.46, .30, d_ + .30 * n1 - .12 * smooth(.2, 1.2, u)) * smooth(.085, .13, d_) * (D @ eb['d'] > 0); return m, ramp(['#c2340a', '#ff8a22', '#ffc24a'], np.clip(.60 + 1.6 * n1 - 1.0 * (d_ - .2), 0, 1)), .46
K.coat('#24222b', '#2c2933', '#1b1a21', 'slick', .05, marks=[feet, K.m_lid('#0d0708', .0012, .0045, .6), ring], tone=.12, gap=.2)
K.shade = (.64, .48, .48); K.lift = .0; K.pose = dict(neck=[.02, .10, 0], head=[-.06, .22, .10], jaw=[.16, 0, 0], waR=[.0, .0, .06], waL=[.0, .0, .08]); K.alive = .05
from wonder import wonder
wonder(K, flow=[('fire', .3)], shed=[('fire', .85), ('w_e', .8)], into='embers', trace='embers', power=tuple(arm(.80) + wd(.80) * .2), reach=.40)
F.save(res=.0060, tris=26000, head_tex=1.8)
