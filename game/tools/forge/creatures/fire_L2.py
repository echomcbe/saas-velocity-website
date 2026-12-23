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
K.feline(1.72, 1.36, 1.0, .5, .7); NZ = K.nz; e('head', (0, .110, .02), (.155, .078, .230), .07)
b.slab('head', h(0, .078, .170), h(0, .022, NZ - .055), .112 * H, .094 * H, V(0, 1, .14), .50, .05 * H)      # the bridge of the nose: long, broad and flat like a plank
e('head', (.064, -.066, NZ - .075), (.072, .056, .100), .022); e('head', (.176, -.018, .140), (.052, .050, .125), .04); c('head', (.120, -.020, .260), (.090, -.030, .420), .050, .050, .06)      # whisker cushions, cheek bones
e('head', (0, .004, NZ + .018), (.080, .030, .036), .012); e('head', (0, -.030, NZ + .016), (.040, .026, .030), .010); b.cut('head', h(0, -.092, NZ + .040), V(.0055, .044, .060) * H, .010 * H)      # broad leather nose, narrow below, and the cleft that divides the lip
b.slab('jaw', h(0, -.165, .10), h(0, -.166, NZ - .115), .108 * H, .076 * H, V(0, 1, 0), .52, .05 * H); e('jaw', (0, -.176, NZ - .075), (.062, .044, .064), .03)      # strong chin
K.nos = [(0, -.008, NZ + .02)]; b.cut('head', h(.046, -.010, NZ + .046), V(.019, .010, .026) * H, .005 * H, rot(0, 36, -20))
b.cut('head', h(.152, .050, .250), V(.060, .046, .070) * H, .034 * H); c('head', (.080, .122, .290), (.206, .112, .140), .021, .026, .060)      # one calm ridge of bone, level, not drawn down to the nose
EYES['lion'] = [(-1.0, -.16), (-.62, .26), (-.05, .50), (.52, .44), (.98, .12), (.62, -.26), (.05, -.44), (-.55, -.40)]; K.look('lion', at=(.142, .044, .240), look=(.62, .04, .78), size=.102, top='#a8480e', low='#ffc83e', pupil='#14060a', lash='#2c1210', slit=.20, tall=.66, iris=(.02, .02, .60), tilt=3, lid=.006, glow=1.); K.dec[-1]['paint']['edge'] = .05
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
EY = K.h(.142, .044, .240); NO = V(0, .03, NZ + .05); PAD = V(.064, -.066, NZ - .075)
def reg(q):      # how pale the coat is: whisker cushions, lip, chin and a soft place under the eye
    f = lambda c_, r: smooth(1.15, .70, np.linalg.norm((q - V(*c_)) / V(*r), axis=1)); return np.clip(np.maximum.reduce([f(PAD, (.098, .074, .135)), f((.0, -.185, NZ - .12), (.14, .075, .24)), .75 * f((.135, -.030, .265), (.060, .030, .065))]), 0, 1)
def leather(q): return np.minimum(np.linalg.norm((q - V(0, .004, NZ + .022)) / V(.088, .037, .050), axis=1), np.linalg.norm((q - V(0, -.032, NZ + .022)) / V(.046, .032, .044), axis=1))
def fkeep(P, N): q = K.hp(P); return (q[:, 2] > -.12) & (np.linalg.norm((P - EY) / (V(.112, .066, .100) * H), axis=1) > 1) & (leather(q) > 1) & (np.abs(P[:, 1] - K.my(P)) > .009 * H) & ((q[:, 0] > .010) | (q[:, 1] > -.03) | (q[:, 1] < -.135))
def far9(P): return np.clip((NZ - K.hp(P)[:, 2]) / (NZ + .1), 0, 1)
def fcol(P, N): q = K.hp(P); r = reg(q) + .25 * (noise3(P, 30., 2) - .5); return np.where(r > .5, 'fuB', np.where(noise3(P, 11., 2) > .60, 'fuD', 'fuA'))
F.fn('fuA', strand(['#a85c1c', '#dc9238', '#f6c068'], lines=2)); F.fn('fuB', strand(['#c08a50', '#ecc890', '#fff0cc'], lines=2)); F.fn('fuD', strand(['#8a4416', '#c87c2c', '#eaa850'], lines=2))
pelt(K, h(0, -.32, -.12), h(.36, .32, .85), fkeep, lambda P, N: unit3(P - h(*NO)) + V(0, -.10, -.35), lambda P, N: lerp(.013, .080, far9(P) ** 1.5), lambda P, N: lerp(.0062, .0170, far9(P) ** 1.3), lambda P, N: np.where((P[:, 1] < K.my(P)) & (K.hp(P)[:, 2] > .05), 'jaw', 'head'), fcol, lift=.030, width=.13, sag=.03, m=2, sway=.12, n0=260000, name='face')
def hair(A, N, q, P):      # the same coat painted under the hair: fine strokes that run from the nose over the whole face
    o = q - NO; r = np.linalg.norm(o, axis=1); w = o / (r[:, None] + 1e-6); g = np.log(r + .05)[:, None] * V(1.7, .9, 1.3); s1 = noise3(w * 52 + g * 2, 1., 2); s2 = noise3(w * 110 + g * 3, 1., 2); st_ = lerp(s1, s2, smooth(.15, .45, r)); c = ramp(['#b4641e', '#dc9238', '#eeb256'], np.clip(.5 + 1.4 * q[:, 1] + .5 * (noise3(P, 7., 2) - .5), 0, 1)); c = mix(c, X_('#ecc890'), reg(q)); c = c * (.66 + .62 * st_)[:, None]; return smooth(-.16, -.04, q[:, 2]) * smooth(.40, .32, q[:, 0]) * smooth(-.36, -.30, q[:, 1]), c, 0.
F.fn('dot', lambda p, t, x, P, N: (np.ones((len(t), 3)) * X_('#3c1812'), 0 * t, np.full(len(t), .8), np.zeros((len(t), 3))))
for r9 in range(4):      # whisker fields: four curved rows of small dark roots, each a little hill
    for i9 in range(5): o9 = h(PAD[0] * .3, PAD[1] - .010, PAD[2] - .05); d9 = h(.092 - .002 * r9, -.030 - .0215 * r9 - .006 * i9, NZ - .015 - .030 * i9 - .004 * r9) - o9; p9, n9 = K.hit(o9, unit(d9), .3); F.lathe(p9 - n9 * .002, n9, [(0, .0062), (.0035, .0050), (.0055, .0005)], 'dot', 'head', True, 7)
pelt(K, (0, .16, .10), (.75, 1.25, .95), lambda P, N: (P[:, 0] > .10) & (N[:, 1] > -.75), lambda P, N: np.c_[0 * P[:, 0], np.full(len(P), -1.), np.full(len(P), -.45)], lambda P, N: lerp(.055, .13, smooth(.25, .9, P[:, 1])), lambda P, N: lerp(.026, .046, smooth(.25, .9, P[:, 1])), lambda P, N: nearbone(K, P), lambda P, N: np.where(noise3(P, 5., 2) > .56, 'fuC', 'fuA'), lift=.08, width=.12, m=3, sway=.22, seed=6, name='shoulder')
K.coat('#c8772e', '#b8622a', '#e8b070', tex='fur', size=.030, relief=1.1, rough=.85, tone=.20, gap=.32, nose='#3a141c', bellyw=.5, mouthc='#4a1018', mouthglow=.4, marks=[
    zones, furnace, rosef, hill, K.m_below('#3a141c', .16, .10), snakeskin, belly,
    hair, K.m_head('#3a1a1c', (0, .004, NZ + .022), (.086, .036, .050), .18), K.m_head('#3a1a1c', (0, -.032, NZ + .022), (.044, .031, .044), .18), K.m_head('#3a1814', (0, -.090, NZ + .02), (.007, .046, .075), .3), K.m_head('#5a2a18', (.142, .044, .245), (.098, .054, .08), .35)])
K.pose = dict(root=[-.075, -.05, 0], hips=[-.04, -.14, 0], spine=[.02, .12, 0], chest=[.08, .10, 0], neck=[.02, .14, 0], head=[-.04, -.22, .04], jaw=[.04, 0, 0], faR=[-.58, 0, .03], fbR=[.70, 0, 0], fcR=[.40, 0, 0], faL=[.10, 0, -.03], fbL=[-.10, 0, 0], baR=[.26, 0, 0], bbR=[-.12, 0, 0], baL=[-.30, 0, 0], bbL=[.20, 0, 0], serp1=[0, -.34, 0], serp2=[0, -.26, 0], serp4=[0, .28, 0], serp5=[0, .20, 0], serp7=[0, .24, 0], serphead=[.10, .20, 0])
from wonder import wonder
wonder(K, flow=[('mane', .4), ('fire', .3)], shed=[('mane', .85)], into='embers', trace='embers', power=(0, .84, 1.02), reach=.40)
from solid import solid; solid(K)
F.save(tris=56000)
