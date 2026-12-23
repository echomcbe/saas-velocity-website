"""FIRE L2. TRIMAERA, the Hill That Never Went Out.
ONE IDEA: a lion, a goat and a snake sat on a burning hill; in the morning there was one animal, and the hill was still burning on its back.
Impossible body: along the spine the hillside itself goes on: a black ridge with pines and evening fire between them. Three fires run through one body, gold in the lion, rose in the horns, jade in the snake; they mix only in the ring round the neck.
Animal family: lion with the high swept horns of a goat; the tail is a serpent with a head and a will of its own.
FACE: lion, broad and fierce, golden eyes; over it the other opinion, black, narrow, jade eyes.
ITS RING: three collars, bronze, horn and black scale, melted together by a band of fire. MOTIF: three strands. Big: lion, horns, snake. Medium: mane blades. Small: pines.
COLOUR: bronze rose, crimson, jade flame, black.
DIFFERS from the class: two faces, three colours of fire, a landscape on the back; prowling, the head low, the snake high.
Power: the furnace chest inside the collars, Three Collars / All Three Agree."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
PI = np.pi; GLOW = '#ffa050'
K = Beast('fire_L2'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.52, .42, .56)
S, L = .98, .58
SPT = [(0, .92, -.66), (0, .84, -.98), (0, .86, -1.32), (0, 1.10, -1.60), (0, 1.48, -1.62), (0, 1.82, -1.42), (0, 2.12, -1.30), (0, 2.44, -1.34), (0, 2.68, -1.18), (0, 2.70, -.90)]      # one living S: back from the hip, up, and rearing over the lion
K.body(S=S, L=L, H=.94, limb=2.05, paw=2.30, toes=4, wide=1.62, deep=1.10, waist=1.45, stance=1.16, neck=[(0, 1.02, .60), (0, 1.07, .84), (0, 1.07, 1.02)], head=(0, 1.040, 1.220), nr=(.320, .270, .220), tail=[(0, .90, -.70 - .01 * i) for i in range(6)], tr=(.15,) * 6)
b.p = [q for q in b.p if not str(q[1]).startswith('tail')]; b.bones = [q for q in b.bones if not q[0].startswith('tail')]; b.names = {q[0]: i for i, q in enumerate(b.bones)}      # no tail bones: the game would curl them; the serpent is a chain of its own and keeps its S
H, HC, h, e, c = K.H, K.hc, K.h, K._e, K._c
# shoulders like a hill: a deep chest, great blades that stand above the line of the back
b.ell('chest', [0, .84, .46], [.340, .360, .360], .12, rot(-8)); b.ell('chest', [.225, .92, .42], [.170, .290, .230], .08, rot(-18, 0, 8)); b.ell('chest', [.130, 1.14, .26], [.130, .130, .230], .09, rot(-8)); b.ell('hips', [.165, .82, -.58], [.150, .250, .250], .08); b.ell('spine', [0, .80, -.08], [.250, .230, .380], .12)
f, r = K.fr, K.bk; b.ell('faR', lerp(f[0], f[1], .45), [.135, .200, .160], .05, rot(-30)); b.ell('fbR', f[1] + V(0, .01, -.05), [.055, .060, .055], .03); b.ell('baR', lerp(r[0], r[1], .45), [.150, .230, .210], .06, rot(-24)); b.cap('bcR', r[2] + V(0, .035, -.055), r[2] + V(0, -.03, -.01), .034, .040, .02)
# ================= the lion: long flat skull, broad square muzzle, wide nose, ridge over the eye out of the bone
K.feline(1.62, 1.42, 1.05, .8, .6); e('head', (0, .105, .02), (.150, .080, .230), .07); e('head', (0, -.105, .400), (.080, .058, .070), .05); e('head', (0, -.010, K.nz + .020), (.074, .040, .034), .014); c('head', (0, .085, .160), (0, .008, .535), .092, .090, .05); c('head', (.052, -.050, .480), (.050, -.075, .555), .062, .056, .04); e('head', (.180, -.012, .150), (.050, .042, .120), .035); b.slab('jaw', h(0, -.160, .10), h(0, -.158, .525), .122 * H, .086 * H, V(0, 1, 0), .55, .05 * H)
K.nos = [(0, -.012, K.nz + .02)]; b.cut('head', h(.044, -.016, K.nz + .046), V(.018, .011, .026) * H, .005 * H, rot(0, 32))
b.cut('head', h(.155, .048, .245), V(.062, .042, .070) * H, .030 * H); c('head', (.070, .100, .300), (.205, .118, .150), .026, .034, .055)
K.look('fierce', at=(.142, .044, .235), look=(.58, .04, .81), size=.082, top='#c2400e', low='#ffd24a', pupil='#1c0810', lash='#4a2014', slit=.26, tall=.70, iris=(.05, .02, .74), tilt=5, lid=.006, glow=1.); K.dec[-1]['paint']['edge'] = .03
K.ear((.190, .130, -.06), (.340, .230, -.16), .080, flat=.44, face=(.4, 0, 1), mid=.04)
# ================= the serpent: goes on from the tail, S-bend, hood, own head that looks at you over the lion's back
SN = 44; SP = catmull([V(*q) for q in SPT], SN); SR = np.interp(np.linspace(0, 1, SN), [0, .12, .35, .65, .85, 1], [.200, .172, .135, .108, .092, .084]); NS = 9; SB = [f'serp{min(NS - 1, int(i / (SN - 1) * NS))}' for i in range(SN)]; pr = 'hips'
for q in range(NS): pr = B(f'serp{q}', pr, SP[SB.index(f'serp{q}')])
B('serphead', 'serp8', V(0, 2.70, -.94)); SH = V(0, 2.660, -.780); B('serpjaw', 'serphead', SH + V(0, -.04, -.02)); RS = rot(14); Z9 = 1.55; sh = lambda x, y, z: SH + RS @ V(x, y, z) * Z9; UP9 = RS @ V(0, 1, 0)
for i in range(SN - 1): b.cap(SB[i], SP[i], SP[i + 1], SR[i], SR[i + 1], .03)
for q0, q1 in ((28, 33), (33, 38)): b.slab(SB[q0], SP[q0], SP[q1], (.115, .200)[q0 > 30], (.200, .120)[q0 > 30], unit(np.cross(V(1, 0, 0), SP[q1] - SP[q0])), .36, .05)      # a hood
b.ell('serphead', sh(0, .0, .0), V(.105, .066, .125) * Z9, .04, RS); b.slab('serphead', sh(0, -.004, .06), sh(0, -.022, .215), .078 * Z9, .044 * Z9, UP9, .62, .03); b.cap('serphead', sh(.046, .036, .130), sh(.100, .030, .000), .008 * Z9, .013 * Z9, .035); b.slab('serpjaw', sh(0, -.066, .0), sh(0, -.064, .195), .076 * Z9, .036 * Z9, UP9, .38, .02); b.cut('serpjaw', sh(0, -.046, .15), V(.15, .0050, .125) * Z9, .008, RS @ rot(3)); b.cut('serphead', sh(.076, .016, .072), V(.028, .022, .032) * Z9, .012, RS); b.cut('serphead', sh(.020, .004, .222), V(.006, .005, .010) * Z9, .004, RS)
EC, ER = sh(.066, .016, .074), .027 * Z9
K.freeze(); F = FireA(K); F.eyes(glow=.95, calm=0., fibre=1.4, glint=.5, shadow=.3, edge=.03); RG = np.random.default_rng(17)
def seye(p, t, x, P, N): q = (np.c_[np.abs(P[:, 0]), P[:, 1:]] - EC) @ RS / ER; g = unit(V(.72, .10, .66)); d = q - (q @ g)[:, None] * g; u = np.cross(V(0, 1, 0), g); u = unit(u); r = np.linalg.norm(d, axis=1); sl = np.hypot((d @ u) / .16, d[:, 1] / .72); c = ramp(['#f4ffb8', '#7cf0a0', '#1c9a6c', '#06382c'], np.clip(r * 1.05, 0, 1)); pu = smooth(1.1, .85, sl); c = mix(c, X_('#04100c'), pu); hl = smooth(.20, .10, np.hypot(d @ u + .30, d[:, 1] - .36)); c = mix(c, X_('#e8fff2'), hl * .8); return c, 0 * t, np.full(len(t), .45), c * (.50 * (1 - pu))[:, None]
F.fn('seye', seye); K.ball(EC, ER, 'seye', 'serphead')
# tongue of jade fire, two small fangs
K.pal('tooth', ['#e8d8b8', '#fffaf0'], rough=.5); K.hard2([sh(.030, -.040, .180), sh(.031, -.066, .186), sh(.029, -.090, .176)], [.011, .009, .0008], 'tooth', 'serphead', True, n=8, seg=7)
# ================= the horns: high, ridged, lit with rose from inside
def horn(p, t, x, P, N): rg = .5 + .5 * np.cos(t * 120); n = noise3(P, 24., 3) - .5; c = ramp(['#4a2c22', '#33201e', '#241618', '#2c1a1c', '#5a2420', '#e0602a'], np.clip(t + .04 * n, 0, 1)) * (1 - .30 * (1 - rg) + .25 * n)[:, None]; hot = smooth(.80, 1., t); return c, .0055 * rg, np.full(len(t), .8), X_('#ff6a24') * (hot * .8)[:, None]
F.fn('horn', horn); K.horn([(.085, .170, .020), (.120, .330, -.040), (.215, .560, -.200), (.330, .740, -.480), (.400, .760, -.800), (.440, .640, -1.040)], (.082, .090, .076, .058, .034, .003), 'horn', rn=22, ridge=.05, n=70, seg=14)
# ================= the mane: blades of bronze and gold, the hottest inside
def mane(p, t, x, P, N): st = .5 + .5 * np.sin(x * 11 + t * 5); c = ramp(['#2c100e', '#6a2414', '#b8501a', '#f08a24', '#ffd060'], np.clip(t * 1.05 + .05 * st, 0, 1)); g = smooth(.45, 1., t); return c * (1 - .18 * st * (1 - t))[:, None], .0010 * st, np.full(len(t), .8), c * (.05 + .60 * g)[:, None]
def maned(p, t, x, P, N): c, h_, r, e_ = mane(p, t, x, P, N); return mix(c, X_('#a8172a'), .45 * smooth(1, .2, t)), h_, r, e_ * .8
F.fn('mane', mane); F.fn('maned', maned); NL = catmull([V(0, .96, .46), V(0, 1.02, .70), V(0, 1.05, .92), V(0, 1.045, 1.14)], 60); NT = unit3(np.gradient(NL, axis=0))
F.fn('mn1', strand(['#3a140e', '#8a3016', '#d8701e', '#ffb43c'], '#ffd860', 3)); F.fn('mn2', strand(['#2a0e0e', '#6a2012', '#b84a18', '#f08a2a'], lines=3)); F.fn('mn3', strand(['#2a0c10', '#7a1a1c', '#c03420', '#ff7a2a'], '#ffb040', 3)); MT = cKDTree(NL)
def mkeep(P, N): d, j = MT.query(P); return (j > 1) & (P[:, 2] > .30) & ((K.hp(P)[:, 2] < -.10) | (K.hp(P)[:, 1] < -.36)) & (P[:, 1] > .52)
def mflow(P, N): d, j = MT.query(P); lo = smooth(.55, -.45, N[:, 1]); return -NT[j] * lerp(1.3, .55, lo)[:, None] + N * .30 + np.c_[0 * lo, -.35 - 1.1 * lo, 0 * lo]
def ml(P, N): return .36 * lerp(.85, 1.25, noise3(P, 6., 2)) * lerp(1., 1.15, smooth(.3, -.4, N[:, 1])) * smooth(1.32, .95, P[:, 2]).clip(.62, 1)
MP = pelt(K, (0, .45, .28), (.70, 1.60, 1.30), mkeep, mflow, ml, .036, lambda P, N: nearbone(K, P), lambda P, N: (lambda u: np.where(u > .58, 'mn1', np.where(u > .46, 'mn3', 'mn2')))(noise3(P, 9., 2)), lift=.34, width=.060, sag=.16, m=6, sway=.24, name='mane')      # lock over lock of hair, every one runs out to a point
F.stuff('mhair', ['#8a2c16', '#c8541a', '#f08a2a', '#ffb84a'], glow=(.10, .40), dense=1., streak=.66, edge='#ffd060', rag=1.5, root=.10)
fringe(F, K, [((0, y9, .44), (np.sin(a9), 0, np.cos(a9))) for y9 in (.80, .70) for a9 in (.12, .62, 1.10)], .46, .085, 'mhair', 'chest', (.05, -1., -.12))
for i, (a9, t9) in enumerate(((.35, .80), (.85, .72), (1.35, .80), (1.85, .70), (.60, .58), (1.15, .55), (1.65, .58))): q9 = NL[int(t9 * 59)]; T9 = NT[int(t9 * 59)]; d9 = V(np.sin(a9), np.cos(a9), 0); p9, n9 = K.hit(q9, d9, .6); F.lick(p9 + d9 * .10 - T9 * .12, d9 * .55 - T9 + V(0, .55, 0), .30, .050, 'neck' if t9 > .6 else 'chest', .1, .6, phase=i * 1.9, mirror=True, core=False)
# ================= three collars, fused by one band of fire
j = 10; CC, CN = NL[j] + V(0, -.040, .0), unit(NT[j] + V(0, -.35, 0)); 
def bronze(p, t, x, P, N): n = noise3(P, 26., 3) - .5; c = ramp(['#6a3418', '#b8702e', '#e8a850'], np.clip(.5 + .7 * n + .3 * N[:, 1], 0, 1)); return c, .001 * n, np.full(len(t), .55), c * .06
def hornr(p, t, x, P, N): rg = .5 + .5 * np.cos(t * 240); c = ramp(['#c8a888', '#f0e0c4'], rg); return c, .002 * rg, np.full(len(t), .7), c * .04
def scaler(p, t, x, P, N): rg = np.abs(np.sin(t * 150)); c = ramp(['#0c1614', '#1c2c28'], rg); return mix(c, X_('#3ad69a'), smooth(.18, .02, rg)), .002 * rg, np.full(len(t), .5), X_('#3ad69a') * (smooth(.18, .02, rg) * .6)[:, None]
def fused(p, t, x, P, N): n = noise3(P, 13., 3); u = np.arctan2(P[:, 0], P[:, 1] - CC[1]); c = ramp(['#ffd45a', '#ff8a2a', '#ff5a7e', '#ff9a3a', '#6af0b0', '#ffd45a'], np.abs(u) / PI * .8 + .4 * (n - .3)); return c, 0 * t, np.full(len(t), .7), c * .85
F.fn('bronze', bronze); F.fn('hornr', hornr); F.fn('scaler', scaler); F.fn('fused', fused)
RR = .425
# ================= the hill on the back: a black ridge, pines in rows, evening fire between the trunks
def pine(p, t, x, P, N): n = noise3(P, 40., 2); c = ramp(['#0c1a16', '#17322a', '#2a5040'], np.clip(.35 + .5 * N[:, 1] + .4 * (n - .5), 0, 1)); lo = smooth(.1, -.7, N[:, 1]); return mix(c, X_('#ff7a2a'), lo * .75), 0 * t, np.full(len(t), .9), X_('#ff6a1c') * (lo * .45)[:, None]
F.fn('pine', pine); BL = catmull([V(0, .98, .30), V(0, .92, .0), V(0, .90, -.35), V(0, .88, -.72)], 60)
def bonez(z): return 'chest' if z > .16 else 'spine' if z > -.32 else 'hips'
for row, (a, cnt, kh) in enumerate(((0, 9, 1.25), (24, 8, 1.05), (46, 7, .80))):
    for i in range(cnt):
        t = (i + .5 + .25 * (row % 2)) / cnt; q = BL[int(np.clip(t, 0, 1) * 59)]; ar = np.radians(a + RG.uniform(-4, 4) * (a > 0)); p, n = K.hit(q, V(np.sin(ar), np.cos(ar), 0), .7); hh = .27 * kh * (.70 + .5 * np.sin(PI * np.clip(t * .95 + .05, 0, 1))) * RG.uniform(.85, 1.15); w = hh * .30; ax = unit(V(0, 1, 0) + n * .35 + V(0, 0, -.12)); F.lathe(p - ax * .02, ax, [(0, .10 * w), (hh * .16, .10 * w), (hh * .14, w), (hh * .44, .42 * w), (hh * .40, .78 * w), (hh * .68, .30 * w), (hh * .64, .54 * w), (hh * 1.05, .004)], 'pine', bonez(q[2]) , a > 0, 7)
for i in range(17):      # one line of fire runs along the ridge between the trees, high at the shoulder
    t = (i + .3) / 17; q = BL[int(t * 59)]; ar = np.radians((10, 30, 50)[i % 3]); p, n = K.hit(q, V(np.sin(ar), np.cos(ar), 0), .7); F.lick(p - n * .02, V(np.sin(ar) * .4, 1, -.6), (.52, .36, .24)[i % 3] * (1.15 - .35 * t), (.080, .062, .046)[i % 3], bonez(q[2]), .1, .4, phase=i * 1.6, mirror=True, more=1 if i % 3 == 0 else 0, core=i % 3 == 0)
# ================= jade fire along the serpent
TLN = catmull([V(*q) for q in SPT] + [V(0, 2.67, -.70)], 80); TT = unit3(np.gradient(TLN, axis=0)); TTREE = cKDTree(TLN)
F.stuff('jade', ['#e8ffc0', '#8af5b0', '#22c88e', '#0f8a78'], glow=(.85, .55), dense=.9, streak=.8, edge='#c8ffd0', rag=1.)
for i, u in enumerate(np.linspace(.24, .93, 15)):
    j = int(u * 79); d = np.cross(TT[j], V(1, 0, 0)); p, n = K.hit(TLN[j], d, .4); bn = f'serp{min(8, int(u * 9))}'; L_ = (.22 + .10 * np.sin(PI * u)) * RG.uniform(.85, 1.15); f_ = unit(d * .8 - TT[j] * .8 + V(0, .25, 0)); F.veil([p - d * .03, p + f_ * L_ * .35 + d * .03, p + f_ * L_ * .7, p + f_ * L_ + V(0, .05, 0)], [.060, .070, .045, .008], 'jade', bn, TT[j], bn, .15, n=9, m=4)
# ================= claws, teeth
K.pal('claw', ['#2a161a', '#8a5a40', '#f0d9b0'], rough=.5); K.claw(1.7); K.hard2([h(.092, -.085, K.nz - .050), h(.097, -.125, K.nz - .028), h(.090, -.178, K.nz - .050)], np.array([.020, .015, .001]) * H, 'tooth', 'head', True, n=10, seg=8)
# ================= paint: bronze lion, crimson middle, black snake; seams of the three fires
def zones(A, N, q, P): z = P[:, 2]; n = noise3(P, 3.5, 3) - .5; t = smooth(.30, -.75, z + .25 * n); d, j = TTREE.query(P); t = np.maximum(t, smooth(.30, .12, d) * (j > 2)); return smooth(.02, .3, t) * (np.linalg.norm(q, axis=1) > .5), ramp(['#a8501f', '#8a1c2a', '#2c141e', '#101614'], np.clip(t, 0, 1)), 0.
def snakeskin(A, N, q, P): d, j = TTREE.query(P); on = smooth(.32, .24, d) * smooth(3, 9, j) + (np.linalg.norm(P - SH, axis=1) < .46); on = np.clip(on, 0, 1); _, i, ed = cracks(P * V(1, 1, 1), .045, 3, .35, .05); hot = smooth(.10, .02, ed); c = mix(ramp(['#0a1210', '#1c2e2a'], np.clip(.4 + .5 * N[:, 1] + .5 * (i - .5), 0, 1)), X_('#38d89c'), hot * .75); return on, c, hot * .55 * smooth(.35, .6, noise3(P, 4., 2) + .1)
def belly(A, N, q, P): d, j = TTREE.query(P); f = -np.cross(TT[j], V(1, 0, 0)); m = (f * N).sum(1); return smooth(.45, .75, m) * smooth(.22, .16, d) * smooth(20, 40, j), ramp(['#d8f0b0', '#58c890'], np.abs(((j / 79. * 34) % 1) - .5) * 2), .22
def furnace(A, N, q, P): l, i, ed = cracks(P, .115, 5, .5, .05); d = np.linalg.norm((P - V(0, .80, .78)) / V(.28, .34, .26), axis=1); return smooth(.11, .02, ed) * smooth(1.15, .5, d), ramp(['#ffe48a', '#ff8a24'], np.clip(d, 0, 1)), .95
def rosef(A, N, q, P): l, i, ed = cracks(P * V(1, .6, 1), .16, 9, .5, .05); w = smooth(.40, .05, P[:, 2]) * smooth(-.80, -.35, P[:, 2]) * smooth(1.05, .85, P[:, 1]) * smooth(.40, .58, noise3(P, 3., 2) + .08); return smooth(.075, .015, ed) * w, '#ff4f7a', .8
def hill(A, N, q, P): m = smooth(.86, .98, P[:, 1] + .10 * (noise3(P, 7., 3) - .5) + .05 * P[:, 2]) * smooth(.46, .30, P[:, 2]) * smooth(-.86, -.70, P[:, 2]); l, i, ed = cracks(P, .07, 5, .5, .05); return m, mix(X_('#1a1216'), X_('#ff7a24'), smooth(.12, .02, ed) * .9), .55 * smooth(.12, .02, ed)
F.fn('fuA', strand(['#7a3a14', '#c8742a', '#f0a850'])); F.fn('fuB', strand(['#6a3a1c', '#b07840', '#e0b078'])); F.fn('fuC', strand(['#34120e', '#7a2c18', '#c05a22']))
EY = K.h(.142, .044, .235)
def fkeep(P, N): q = K.hp(P); return (q[:, 2] > -.12) & (np.linalg.norm((P - EY) / (V(.100, .066, .100) * H), axis=1) > 1) & (np.linalg.norm((q - V(0, -.012, K.nz + .02)) / V(.088, .052, .07), axis=1) > 1) & (np.abs(P[:, 1] - K.my(P)) > .016 * H) & (np.linalg.norm((q - V(.085, .170, .020)) / V(.10, .12, .10), axis=1) > 1)
def far9(P): return np.clip((K.nz - K.hp(P)[:, 2]) / (K.nz + .1), 0, 1)
FP = pelt(K, h(0, -.30, -.12), h(.36, .30, .80), fkeep, lambda P, N: unit3(P - h(0, .03, K.nz + .05)) + V(0, -.12, -.35), lambda P, N: lerp(.026, .085, far9(P)), lambda P, N: lerp(.0105, .0200, far9(P)), lambda P, N: np.where((P[:, 1] < K.my(P)) & (K.hp(P)[:, 2] > .05), 'jaw', 'head'), lambda P, N: (lambda q: np.where((q[:, 1] < -.075) & (q[:, 2] > .22), 'fuB', np.where((np.linalg.norm((q - V(.150, .085, .22)) / V(.11, .05, .13), axis=1) < 1) | (q[:, 0] < .022) & (q[:, 1] > .1), 'fuC', 'fuA')))(K.hp(P)), lift=.07, width=.125, sag=.04, m=3, sway=.18, name='face')
FT = cKDTree(FP)
def chin(P, N): q = K.hp(P); return (q[:, 2] > .20) & (q[:, 1] < -.06) & (np.abs(N[:, 1]) < .80) & (FT.query(P)[0] > .016) & (np.abs(P[:, 1] - K.my(P)) > .010 * H) & (np.linalg.norm((q - V(0, -.012, K.nz + .02)) / V(.088, .052, .07), axis=1) > 1)
pelt(K, h(0, -.34, .10), h(.30, -.02, .85), chin, lambda P, N: np.c_[P[:, 0] * .8, np.full(len(P), -1.), 0 * P[:, 0]] + N * .05, .030, .0115, lambda P, N: np.where(P[:, 1] < K.my(P), 'jaw', 'head'), 'fuB' if False else (lambda P, N: np.full(len(P), 'fuB')), lift=.07, width=.125, sag=.04, m=3, sway=.18, name='chin')      # short fur on lip and chin, only the line of the mouth stays free
pelt(K, (0, .16, .10), (.75, 1.25, .95), lambda P, N: (P[:, 0] > .10) & (N[:, 1] > -.75), lambda P, N: np.c_[0 * P[:, 0], np.full(len(P), -1.), np.full(len(P), -.45)], lambda P, N: lerp(.055, .13, smooth(.25, .9, P[:, 1])), lambda P, N: lerp(.026, .046, smooth(.25, .9, P[:, 1])), lambda P, N: nearbone(K, P), lambda P, N: np.where(noise3(P, 5., 2) > .56, 'fuC', 'fuA'), lift=.08, width=.12, m=3, sway=.22, seed=6, name='shoulder')
K.coat('#c8772e', '#b8622a', '#e8b070', tex='fur', size=.030, relief=1.1, rough=.85, tone=.20, gap=.32, nose='#3a141c', bellyw=.5, mouthc='#4a1018', mouthglow=.4, marks=[
    zones, furnace, rosef, hill, K.m_below('#3a141c', .16, .10), snakeskin, belly,
    K.m_head('#2c1016', (0, -.008, K.nz + .045), (.094, .052, .062), .25), K.m_head('#8a5028', (0, -.10, .46), (.16, .10, .16), .5), K.m_head('#4a2018', (0, -.140, .47), (.15, .034, .12), .5), K.m_head('#6a2418', (.150, .050, .24), (.085, .050, .10), .5), K.m_head('#e89a48', (0, .06, .26), (.045, .16, .22), .4), K.m_line('#ffc05a', [(.05, .13, .26), (.11, .20, .14), (.12, .26, -.02)], .014, .7, head=True), K.m_dots('#4a141a', [(.060, -.060, .53), (.085, -.080, .50), (.060, -.092, .52)], .0075, head=True)])
K.pose = dict(root=[-.075, -.05, 0], hips=[-.04, -.14, 0], spine=[.02, .12, 0], chest=[.08, .10, 0], neck=[.02, .14, 0], head=[-.02, .18, .06], jaw=[.04, 0, 0], faR=[-.58, 0, .03], fbR=[.70, 0, 0], fcR=[.40, 0, 0], faL=[.10, 0, -.03], fbL=[-.10, 0, 0], baR=[.26, 0, 0], bbR=[-.12, 0, 0], baL=[-.30, 0, 0], bbL=[.20, 0, 0], serp1=[0, -.34, 0], serp2=[0, -.26, 0], serp4=[0, .28, 0], serp5=[0, .20, 0], serp7=[0, .24, 0], serphead=[.10, .20, 0])
from wonder import wonder
wonder(K, flow=[('mane', .4), ('fire', .3)], shed=[('mane', .85)], into='embers', trace='embers', power=(0, .84, 1.02), reach=.40)
from solid import solid; solid(K)
F.save(tris=56000)
