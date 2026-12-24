"""SKY 1, stage 2. STRATAWING, the young eagle whose storm does not listen to it yet.
One idea: everything on it is a size too big. The legs have grown first, then the feet, then the wings, in which half the feathers are still grey, and the collar of cloud slips down over one shoulder however often it pulls it up.
Clear mark of the family: the dark blue eye stripe under the eagle's ridge, the sunset beak, the collar of cloud, the crown (now one single feather that stands straight up), gold at the edge of the wing.
Power: the slipping collar; lightning gets out of it without being asked, and the first three wing feathers already end in wind.
The restless one: long shanks with big knees, patches of baby down between the first real feathers, gaps in the wings, ready to jump off anything."""
import os; os.environ['STAGE'] = '2'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from chicks import *
GLOW = '#8cc4f7'
G_ = globals(); K = Bird('sky_01_s2'); b, B, pal, AIR = start(K); X_, UP = V(1, 0, 0), V(0, 1, 0); rg = np.random.default_rng(9)
NIGHT, ROYAL, DAY, SKY, PALE, WHITE, GOLD = '#0e2158', '#1c49a4', '#3a80da', '#8cc4f7', '#d3e9ff', '#ffffff', '#ffbe3a'
pal('dn', ['#9db9e6', '#e4edff', WHITE], rough=.85, fluff=.10); pal('dn_s', ['#0f1a4c', '#1f3f93', '#3568c4'], rough=.85, fluff=.06); pal('dn_g', ['#6d84b0', '#a9bbdc', '#d5e0f4'], rough=.85, fluff=.06)
pal('wht', ['#a9c2ea', '#eef4ff', WHITE], barbs=.22, under=.25, rib=WHITE, rough=.65); pal('gry', ['#4f6694', '#8199c4', '#b4c6e6'], barbs=.25, under=.30, rib='#dbe6fa', rough=.65); pal('blu', [NIGHT, ROYAL, DAY], barbs=.25, under=.35, rim='#5a9ae8', rimw=.12, rough=.6)
pal('w_b', [ROYAL, DAY, SKY, WHITE], rib='#eaf5ff', barbs=.35, vane=40, bars=(NIGHT, (.62,), .030), rough=.6); pal('w_g', ['#435a8c', '#7089b8', '#a9bcdf', '#e3ecfb'], rib='#eef4ff', barbs=.35, vane=40, bars=('#33466f', (.45, .66), .026), rough=.6); pal('w_w', ['#8ba9da', '#d8e6fb', WHITE, WHITE], rib=WHITE, barbs=.30, vane=40, rough=.6); pal('gilt', ['#ff9d2e', '#ffc23a', '#ffe9a0'], glow=(.15, .45), rough=.5)
pal('brow', ['#0c1340', '#152566', '#234698', '#3a78d8'], rib='#2f5fb4', rough=.6); pal('beak', ['#ffd77a', '#f8b040', '#e8762e', '#a33c4e', '#46246c', '#33204a'], horn=1., rough=.66); pal('beaklo', ['#ffd77a', '#f6a83c', '#e07030', '#a33c4e'], horn=1., rough=.66); pal('claw', ['#ffb42e', '#ffd468', '#fff0c0'], rough=.5)
pal('crown', ['#dbe8fb', WHITE, WHITE, '#ffd97a', '#ffb42e'], glow=(0, .45), rib=WHITE, barbs=.2, rough=.6); pal('cloud_', ['#ffffff', '#dcd8ff', '#a9a4f0', '#6f6cd2', '#403f9c'], glow=(.26, .14), rough=.9); pal('bolt', ['#ffffff', '#f4efff', '#cfc0ff'], glow=1., rough=.4); pal('flash', ['#ffffff', '#e6dcff', '#a793ff'], glow=(1., .7), rough=.8); pal('leg', [NIGHT, '#173784', '#2356b2'], barbs=.25, under=.30, rim='#4f8edb', rimw=.10, rough=.65)
# ---- body: slim, drawn up, the breastbone still shows
PIT = 50; R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); c = V(0, 1.060, 0); K.H = H = 1.24; K.hc = hc = V(0, 1.720, .335); K.S, K.L = 1.1, .4; h = K.h; N0 = c + fw * .27 + up * .02; T0 = c - fw * .34 + up * .02; K.nk, K.nb, K.tail = [N0, hc], N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .20); B('spine', 'hips', c - fw * .02); B('chest', 'spine', c + fw * .13); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.11, -.06) * H); B('jaw', 'head', h(0, -.04, .07)); B('tail0', 'hips', T0)
b.ell('spine', c - fw * .02, [.150, .150, .290], .08, R_); b.ell('chest', c + fw * .14 - up * .030, [.168, .165, .190], .08, R_); b.ell('hips', c - fw * .21, [.132, .130, .175], .08, R_); b.chain('neck', [N0 - fw * .06, lerp(N0, hc, .45) + V(0, -.01, .035), hc + V(0, -.08, -.05)], [.118, .090, .092], .08)
e, cc = K._e, K._c; K.nz = .4
e('head', (0, .010, -.030), (.134, .122, .155), .05); e('head', (.048, -.036, .040), (.080, .070, .100), .05); e('head', (0, .034, .060), (.100, .074, .100), .05); cc('head', (0, .000, .110), (0, -.006, .180), .058, .044, .035); e('jaw', (0, -.046, .110), (.044, .026, .070), .03)
K.eyeball((.096, .012, .098), (.76, .01, .65), 9, .0555, 1.46, [(-1.06, -.26), (-.82, .02), (-.38, .26), (.16, .44), (.66, .46), (1.04, .16), (.92, -.38), (.48, -.76), (-.10, -.84), (-.64, -.68), (-.94, -.48)], sink=.004, hollow=(1.58, 1.44, .74), lift=.38, rim=(.0050, .0105), deep=1., paint=iris(['#fff0a8', '#ffcf52', '#ffab2e', '#e8741e', '#a8421c'], rim='#1c1038', dark='#0e0a24', pupil=.41, radial=True, top=.54, window=.62))
BL = catmull([h(.037, .022, .166), h(.079, .038, .141), h(.127, .046, .082), h(.147, .037, -.005), h(.129, .018, -.105)], 60); bl = lambda t: BL[int(np.clip(t, 0, 1) * 59)]
for t0, t1, r0, r1 in ((0, .30, .007, .014), (.30, .60, .014, .013), (.60, 1., .013, .003)): b.cap('head', bl(t0), bl(t1), r0 * H, r1 * H, .024 * H)
# ---- wings: shoulder, elbow, hand
SH, EL, HN = c + fw * .17 + up * .075 + X_ * .130, V(.440, 1.490, -.130), V(.770, 1.560, -.060)
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', SH * m_); B('wb' + s_, 'wa' + s_, EL * m_); B('wc' + s_, 'wb' + s_, HN * m_)
b.cap('waR', SH, EL, .072, .046, .06); b.cap('wbR', EL, HN, .046, .034, .03); b.ell('wcR', HN + V(.04, .0, 0), [.055, .030, .026], .02)
# ---- legs: the first thing that grew
J = [c - fw * .17 - up * .03 + X_ * .100, V(.165, .650, .150), V(.140, .350, -.075), V(.155, .052, .045)]
claws = legs(K, J, [.096, .052, .030, .029], ((-32, .200, .0245), (3, .240, .0265), (37, .200, .0245), (180, .135, .0230)), foot=.042); b.ell('bbR', J[1], [.058, .062, .058], .03)
K.freeze(); claws(1.)
UPL = [(-.016, .120), (-.019, .175), (-.022, .225), (-.038, .258), (-.056, .272)]
K.loft([(.046, .120), (.054, .170), (.044, .225), (.004, .268), (-.066, .275)], UPL, [.050, .050, .040, .024, .003], 'beak', 'head', n=40, ridge=.30, seg=24); K.loft([(-.015, .100), (-.019, .165), (-.023, .215), (-.039, .246)], [(-.047, .100), (-.054, .165), (-.050, .215), (-.042, .247)], [.050, .047, .036, .002], 'beaklo', 'jaw', n=24, seg=18, ridge=-.26)
for sg in (1, -1): K.hard2([h(sg * .0235, .028, .186), h(sg * .0260, .025, .197), h(sg * .0225, .020, .209)], [.0026, .0058, .0009], 'brow', 'head', mirror=False, n=10, seg=8)
for r_, (o_, L_, w_) in enumerate(((-.003, .062, .0125), (.008, .062, .0115))):
    for i in range(12):
        t = (i + .5 * (r_ % 2)) / 12.; p = bl(t) + V(0, o_, .004) * H; d = bl(min(1, t + .1)) - bl(max(0, t - .1)); p, n = K.hit(p + V(.002, .001, .006) * H, unit(V(.35 + .5 * t, .35 * (r_ - 1), 1 - .7 * t)), .3); K.hug(p, d, n, L_ * H * lerp(.75, 1., np.sin(np.pi * t)), w_ * H * (1 - .30 * t), 'dn', 'head', 'lance', .003 + .0015 * r_, .004, .14, m=6, nx=3)
for i, (dy, L_) in enumerate(((.22, .085), (.04, .100), (-.14, .080))): p, n = K.hit(h(.1, .008 - .014 * i, -.085), V(1, 0, -.6), .4); K.hug(p, (0, dy * .5 - .06, -1.), n, .8 * L_ * H, .0125 * H, 'brow', 'head', 'lance', .003, .005, .16, m=7, nx=3)   # they lie flat: standing off they would read as lashes
# ---- the crown: one feather, straight up, very proud of itself; a few short ones where the others will come
p, _ = K.hit(h(0, .05, -.010), V(0, 1, -.05), .5); K.quill(p - V(0, .02, 0), (.05, 1, -.22), (0, .22, 1), .315 * H, .0330 * H, 'crown', 'head', 'plume', bend=-.10, side=.03, camber=.35, twist=.10, mirror=False, m=16, nx=5)
for x, z, L_, a in ((.024, -.040, .115, .24), (.050, -.075, .095, .45), (.0, -.080, .120, .0), (.028, -.115, .100, .2)): p, n = K.hit(h(x, .05, z), V(x * 4, 1, -.1), .5); K.quill(p - n * .01, (a, .50, -1.), (0, 1, .5), L_ * H, .0190 * H, 'crown' if x < .03 else 'dn', 'head', 'plume', bend=.14, camber=.35, mirror=x > 0, m=10, nx=3)
# ---- wing feathers: blue ones, grey ones, white ones, and two that are missing
def arm(u): return lerp(SH, EL, u / .45) if u < .45 else lerp(EL, HN + V(.06, .01, 0), (u - .45) / .55)
wb_ = lambda u: 'waR' if u < .42 else 'wbR' if u < .86 else 'wcR'; DA, DB, DC = V(-.10, -1., -.42), V(.22, -.95, -.40), V(1., .16, -.22); wd = lambda u: unit(DA * (1 - u / .5) + DB * (u / .5) if u < .5 else lerp(DB, DC, ((u - .5) / .5) ** 1.15)); wn = lambda u: unit(V(-.30, .16, 1.) - wd(u) * (V(-.30, .16, 1.) @ wd(u)))
LEN = pch([0, .25, .5, .75, .92, 1.], [.36, .42, .47, .60, .62, .52]); melt = lambda a, sd: lambda t, x, v: smooth(a, 1.02, t + .12 * x ** 2 + .16 * (noise3(np.c_[x * 1.6, t * 1.2, 0 * t] + sd, 3., 2) - .5) * smooth(.4, .8, t))
kinds = 'wgbgw.bgbbgb.bbwb'; n_ = len(kinds)
for i, k_ in enumerate(kinds):
    if k_ == '.': continue
    u = .03 + .97 * i / (n_ - 1); hand = u > .60; L_ = float(LEN(u)) * rg.uniform(.88, 1.10); K.quill(arm(u) - wn(u) * (.004 + .003 * (i % 3)), wd(u + rg.uniform(-.02, .02) if 0 < u < .97 else u), wn(u), L_, (.056 if hand else .066) * rg.uniform(.92, 1.08), 'w_' + k_, wb_(u), 'plume' if hand else 'cov', bend=-.08 + rg.uniform(-.05, .05), side=-.03 + rg.uniform(-.05, .05), camber=.18, twist=.16, m=13, nx=5)
    if i in (13, 14, 16): AIR.part(melt(.60, 5. * i)); d_ = wd(u); tp = arm(u) + d_ * L_ * .80 + wn(u) * -.05 * L_; AIR.band([tp, tp + d_ * .18, tp + d_ * .34 + V(0, .02, -.07), tp + d_ * .46 + V(0, .06, -.18)], np.cross(d_, wn(u)), np.array([.006, .020, .016, .003]), 'wcR', e0=.20, e1=.45, edge=.05, streaks=1., fold=0., ends=(.25, .60), nx=5, m=12, mirror=True, pal='puff_')
for r_, (cnt, q0, L_, w_, off, ks) in enumerate(((13, .0, .50, .058, .012, 'bgbwbgb'), (14, -.02, .30, .050, .022, 'gbbgwb'), (15, -.035, .15, .040, .030, 'b'))):
    for i in range(cnt):
        u = (i + .5 * (r_ % 2)) / cnt; k_ = ks[(i * 3 + r_) % len(ks)]
        for sg in ((1, -1) if r_ < 2 else (1,)): K.quill(arm(u) + wd(u) * q0 + wn(u) * off * sg, wd(u), wn(u) * sg, float(LEN(u)) * L_ * rg.uniform(.92, 1.08), w_, {'b': 'blu', 'g': 'gry', 'w': 'wht'}[k_] if r_ else 'w_' + k_, wb_(u), 'cov', bend=.02, side=rg.uniform(-.03, .03), camber=.16, twist=.10, m=8, nx=3, back=sg > 0 and r_ == 0)
ad = lambda u: unit(arm(min(1, u + .04)) - arm(max(0, u - .04)))
for i in range(17):   # small feathers wrap the arm all round, blue in front, a few golden ones in a row along the edge
    u = lerp(.13, .97, i / 16); o = arm(u); e1 = unit(np.cross(ad(u), wn(u))); e1 = e1 if e1[1] > 0 else -e1
    for j in range(8): a = 2 * PI * (j + .5 * (i % 2)) / 8; p, n = K.hit(o, e1 * np.cos(a) + wn(u) * np.sin(a), .2); K.hug(p, wd(u) * .55 + ad(u) * .75, n, .118 * lerp(1.1, .8, u), .0255 * lerp(1.1, .85, u), 'gilt' if (abs(np.sin(a) - .72) < .22 and np.cos(a) < 0 and i % 2 and u > .35) else 'dn_g' if (i * 5 + j * 3) % 9 == 0 else 'blu', wb_(u), 'lance' if i > 12 else 'cov', .003, .012, .22, m=7, nx=3)
# ---- tail: short, one feather out of line
td = unit(-fw * .72 + V(0, -.30, -.45)); tn = unit(np.cross(X_, td)); tn = tn if tn[1] > 0 else -tn
for i, (a, L_, k_) in enumerate(((0, .46, 'b'), (13, .45, 'g'), (-14, .43, 'w'), (27, .40, 'b'), (-31, .44, 'g'), (47, .30, 'w'))): a_ = rad(a); K.quill(T0 - td * .06 + X_ * .008 * i * np.sign(a) - tn * .005 * i, td * np.cos(a_) + X_ * np.sin(a_), tn, L_, .064, 'w_' + k_, 'tail0', 'tail', bend=.06, camber=.16, twist=-.05 * np.sign(a), mirror=False, m=11)
# ---- body feathers in rows, each patch its own colour, as they came
def tone_(p): v = noise3(np.array([p]) * V(1, 1, 1), 5.2, 2)[0]; return 'gry' if v > .55 else 'blu' if (p[1] > c[1] + .02 and p[2] < .0 and v > .40) else 'wht'
for i in range(12):
    q = i / 11; o = c + fw * lerp(.33, -.34, q); k = 9
    for j in range(k):
        a = PI * (j + .5 * (i % 2)) / (k - .5); d = -up * np.cos(a) + X_ * np.sin(a)
        if a > PI + .01: continue
        p, n = K.hit(o, d, .5); mid = np.sin(a) < .02; p[0] *= not mid; K.hug(p, -fw + rg.uniform(-.12, .12) * X_ * (not mid), n, .135 * rg.uniform(.9, 1.1), .042, tone_(p), 'chest' if q < .30 else 'spine' if q < .68 else 'hips', 'cov', .004, .012, .18, mirror=not mid, m=7, nx=3)
for i in range(8):
    q = i / 7; o = lerp(N0 - fw * .02, hc + V(0, -.09, -.045) * H, q)
    for j in range(7):
        a = PI * (j + .5 * (i % 2)) / 6.5; d = V(np.sin(a), 0, np.cos(a))
        if a > PI + .01: continue
        p, n = K.hit(o, d, .3); mid = np.sin(a) < .02; p[0] *= not mid; K.hug(p, -lerp(fw, UP, .3 + .5 * q), n, .115, .034, 'gry' if noise3(p[None], 6., 2)[0] > .57 else 'wht', 'neck', 'hackle' if False else 'lance', .005, .014, .18, mirror=not mid, m=7, nx=3)
for A_, B_, bn, rows, k, L_ in ((J[0], J[1], 'baR', (.12, .34, .56, .78, .98), 9, .130), (J[1], J[2], 'bbR', (.10, .28, .46), 7, .110)):
    for i, t in enumerate(rows):
        for j in range(k): a = 2 * PI * (j + .5 * (i % 2)) / k; p, n = K.hit(lerp(A_, B_, t), V(np.cos(a), .05, np.sin(a)), .3); K.hug(p, (.02, -1, -.2 if bn == 'baR' else -.5), n, L_ * rg.uniform(.85, 1.15), .032, 'leg' if (i * 7 + j * 3) % 5 else 'gry', bn, 'lance', .004, .020, .26, m=6, nx=3)
K.lay()
# ---- the face in short soft feathers, and what is left of the baby down
eb = K.ball; EO = eb['c'] + eb['d'] * eb['R']; T_ = cKDTree(BL); BK = h(0, .0, .185); hd = lambda P: np.linalg.norm((P - hc) / V(1, 1, 1.15), axis=1) < .185 * H
# the stripe of an osprey: from the corner of the beak through the eye to the nape, blue in the skin and in every feather that grows there
ML = catmull([h(.050, .018, .150), EO + V(0, .006, .010) * H, h(.140, .010, .020), h(.128, .000, -.050), h(.095, -.010, -.130)], 80); MT = cKDTree(ML)
def stripe(P): d, j = MT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]]); return d / (np.interp(j / 79., [0, .18, .42, .62, 1.], [.016, .040, .046, .040, .010]) * H)
def mask(A, N, q, P): return smooth(1.10, .92, stripe(A)) * hd(A), '#1c3c8c', 0.
near = lambda P: np.minimum(np.linalg.norm(P - EO, axis=1) - eb['z'], np.linalg.norm(P - BK, axis=1) - .062 * H)
def kf(P, N): return hd(P) & (near(P) > .10 * eb['z']) & (T_.query(P)[0] > .023 * H) & (P[:, 1] > hc[1] - .150 * H)
down(K, kf, lambda P, N: lerp(.026, .062, smooth(.0, .13, near(P))), lambda P, N: lerp(.0150, .0290, smooth(.0, .12, near(P))), lambda P, N: np.where(noise3(P, 7., 2) + .25 * smooth(.02, -.10, (P[:, 2] - hc[2])) > .66, 'dn_g', np.where(stripe(P) < 1., 'dn_s', 'dn')), 'head', (0, 1.45, .05), (.30, 2.0, .70), flow=lambda P, N: unit3((P - h(0, .01, .18))) + V(0, -.12, -.60), lift=.18, width=.42)
def kd(P, N): v = noise3(P + 2.3, 4.6, 2); return ~hd(P) & (v > .60) & (P[:, 1] > .72) & (P[:, 1] < 1.52) & (P[:, 0] < .30)
down(K, kd, .082, .030, lambda P, N: np.where(noise3(P, 9., 2) > .5, 'dn', 'dn_g'), lambda P, N: np.where(P[:, 1] > 1.36, 'neck', np.where((P - c) @ fw > .06, 'chest', np.where((P - c) @ fw > -.12, 'spine', 'hips'))), (0, .70, -.40), (.32, 1.55, .45), lift=.50, name='rest of the down', width=.40)
# ---- the collar that slips: it hangs over the right shoulder and one cloud is already falling
AIR.bone('veil1', 'chest', V(.03, 1.40, .20)); scarf(K, AIR, (.045, 1.395, .205), (.50, 1, .42), .225, .108, 'veil1', 'cloud_', n=38, thick=(1.12, 1.0), seed=5, e0=.14)
AIR.bone('veil2', 'chest', V(.34, 1.20, .30)); AIR.bank([(V(.330, 1.150, .330) + rg.normal(0, .030, 3), rg.uniform(.050, .080)) for _ in range(9)] + [(V(.385, 1.020, .365) + rg.normal(0, .018, 3), rg.uniform(.028, .046)) for _ in range(5)], (.4, .2, 1), 'veil2', 'cloud_', seed=8, m=11, mirror=False, deep=.62, e0=.14, own=.26, dark=-.02)
borrow(G_, 'sky_01', 'zap', 'fork', 'strike', change={'zap': [('8, bone, True)', '8, bone, False)')], 'strike': [('mirror=True', 'mirror=False')]}); rb = np.random.default_rng(6)
strike(V(.390, 1.010, .375), (.30, -1, .10), .40, .0056, 'veil2', rb); strike(V(-.200, 1.480, .270), (-1., .42, .15), .28, .0044, 'veil1', rb)
# ---- skin
def feet(A, N, q, P): g = smooth(.03, .11, np.hypot(A[:, 0] - J[3][0], A[:, 2] - J[3][2])) * (A[:, 1] < .12); v = np.where(A[:, 1] < .10, np.hypot(A[:, 0] - J[3][0], A[:, 2] - J[3][2]), A[:, 1]) / .026; sc = smooth(.74, .97, np.abs((v % 1) - .5) * 2) * smooth(-.1, .5, np.maximum(N[:, 2], N[:, 1])) * .30; return smooth(.47, .43, A[:, 1]), mix(mix(ramp(['#7dbcf8', '#4a88e0', '#2348a0'], np.clip(A[:, 1] / .44, 0, 1)), hexc('#ffc23a'), g), hexc('#f2f8ff'), sc) * (1 - .30 * smooth(.3, -.7, N[:, 1]))[:, None], .08 * g
def blueback(A, N, q, P): return smooth(1.0, .85, A[:, 1]) * .85, '#27509e', 0.
K.coat('#8aa2cc', '#dbe6fa', '#eef4ff', 'feather', .045, marks=[blueback, feet, mask, K.m_lid('#0b0f2a', .0016, .0050, .60)], tone=.10, gap=.25)
K.shade = (.74, .82, 1.); K.lift = .0
K.pose = dict(spine=[-.03, .02, .02], chest=[.0, -.04, .05], neck=[.02, .06, -.03], head=[.06, .12, .08], waR=[.0, .10, .10], wbR=[0, .05, .10], waL=[.0, .05, .16], wbL=[.0, .20, -.10], baR=[-.10, 0, .06], bbR=[.20, 0, 0], bcR=[-.10, 0, 0], baL=[.12, 0, -.03], bbL=[-.10, 0, 0], bdL=[-.02, 0, .03]); K.alive = .05
from wonder import wonder
wonder(K, ends=[AIR.fade], into='mist', trace='mist', colors=['#1a1f66', '#7f8cf0', '#ffffff'], power=(.03, 1.34, .30), reach=.36)
from solid import solid
solid(K)
K.save(tris=20000)
