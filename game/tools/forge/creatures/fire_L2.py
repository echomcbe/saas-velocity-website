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
S, L = 1.12, .56
TL6 = [(0, 1.06, -.78), (0, .98, -1.12), (0, 1.12, -1.48), (0, 1.52, -1.68), (0, 1.96, -1.56), (0, 2.26, -1.26)]
K.body(S=S, L=L, H=.80, limb=1.55, paw=2.05, toes=4, wide=1.42, deep=1.05, waist=1.25, stance=1.12, neck=[(0, 1.12, .62), (0, 1.24, .82), (0, 1.28, .94)], head=(0, 1.290, 1.120), nr=(.250, .215, .180), tail=TL6, tr=(.135, .110, .095, .088, .084, .080))
H, HC, h, e, c = K.H, K.hc, K.h, K._e, K._c
b.ell('chest', [0, 1.00, .44], [.260, .330, .340], .10, rot(-8)); b.ell('chest', [.185, 1.02, .46], [.130, .240, .190], .08, rot(-16, 0, 6)); b.ell('hips', [.130, .98, -.56], [.130, .230, .220], .08); b.ell('chest', [0, 1.22, .30], [.150, .120, .300], .10)
K.feline(1.10, 1.08, 1.05, 1.15, 1.); e('head', (0, .110, .06), (.115, .080, .190), .06); K.nos = [(0, -.012, K.nz + .02)]
b.cut('head', h(.150, .052, .235), V(.075, .048, .070) * H, .035 * H)
K.look('fierce', at=(.146, .050, .238), look=(.56, .04, .82), size=.098, top='#d8541a', low='#ffe27a', pupil='#1c0810', lash='#1c0c10', slit=.34, tall=.62, iris=(.06, .04, .60), tilt=6, lid=.017, glow=1.)
K.ear((.190, .130, -.06), (.340, .230, -.16), .080, flat=.44, face=(.4, 0, 1), mid=.04)
# ================= the serpent: goes on from the tail, S-bend, hood, own head that looks at you over the lion's back
SP = catmull([V(*TL6[4]), V(*TL6[5]), V(0, 2.40, -.96), V(0, 2.38, -.72)], 14); SR = np.interp(np.linspace(0, 1, 14), [0, .4, .7, 1], [.082, .080, .072, .064]); B('tail5', 'tail4', V(*TL6[5])); B('snake', 'tail5', V(0, 2.40, -.86)); SH = V(0, 2.355, -.600); B('snakejaw', 'snake', SH + V(0, -.03, -.02)); RS = rot(16); sh = lambda x, y, z: SH + RS @ V(x, y, z)
for i in range(13): b.cap('tail4' if i < 4 else 'tail5' if i < 9 else 'snake', SP[i], SP[i + 1], SR[i], SR[i + 1], .03)
b.slab('tail5', SP[4], SP[10], .140, .120, unit(np.cross(V(1, 0, 0), SP[10] - SP[4])), .40, .05)      # a narrow hood
b.ell('snake', sh(0, .0, .0), [.105, .072, .130], .04, RS); b.slab('snake', sh(0, -.004, .06), sh(0, -.022, .205), .080, .046, RS @ V(0, 1, 0), .66, .03); b.cap('snake', sh(.040, .042, .125), sh(.095, .046, .020), .016, .020, .02); b.slab('snakejaw', sh(0, -.066, .0), sh(0, -.064, .185), .078, .038, RS @ V(0, 1, 0), .40, .02); b.cut('snakejaw', sh(0, -.046, .15), V(.15, .0055, .115), .008, RS @ rot(3)); b.cut('snake', sh(.076, .018, .070), V(.030, .022, .032), .012, RS)
EC, ER = sh(.066, .018, .072), .027
K.freeze(); F = FireA(K); F.eyes(glow=.75, calm=.15); RG = np.random.default_rng(17)
def seye(p, t, x, P, N): q = (np.c_[np.abs(P[:, 0]), P[:, 1:]] - EC) @ RS / ER; g = unit(V(.72, .10, .66)); d = q - (q @ g)[:, None] * g; u = np.cross(V(0, 1, 0), g); u = unit(u); r = np.linalg.norm(d, axis=1); sl = np.hypot((d @ u) / .16, d[:, 1] / .72); c = ramp(['#f4ffb8', '#7cf0a0', '#1c9a6c', '#06382c'], np.clip(r * 1.05, 0, 1)); pu = smooth(1.1, .85, sl); c = mix(c, X_('#04100c'), pu); hl = smooth(.20, .10, np.hypot(d @ u + .30, d[:, 1] - .36)); c = mix(c, X_('#e8fff2'), hl * .8); return c, 0 * t, np.full(len(t), .45), c * (.50 * (1 - pu))[:, None]
F.fn('seye', seye); K.ball(EC, ER, 'seye', 'snake')
# tongue of jade fire, two small fangs
K.pal('tooth', ['#e8d8b8', '#fffaf0'], rough=.5); K.hard2([sh(.030, -.040, .180), sh(.031, -.066, .186), sh(.029, -.090, .176)], [.0075, .006, .0006], 'tooth', 'snake', True, n=8, seg=7)
# ================= the horns: high, ridged, lit with rose from inside
def horn(p, t, x, P, N): rg = .5 + .5 * np.cos(t * 95); c = ramp(['#3a1a24', '#241820', '#4a2634', '#8a3a50', '#ff7a94'], t); gr = smooth(.35, .05, rg) * smooth(1.0, .2, t) * smooth(.0, .06, t); c = c * (1 - .20 * (1 - rg))[:, None]; c = mix(c, X_('#ff4f7e'), gr * .85); return c, .0050 * rg, np.full(len(t), .7), X_('#ff4a7a') * (gr * .75 + .7 * smooth(.85, 1., t))[:, None]
F.fn('horn', horn); K.horn([(.085, .170, .020), (.120, .330, -.040), (.215, .560, -.200), (.330, .740, -.480), (.400, .760, -.800), (.440, .640, -1.040)], (.070, .078, .066, .050, .030, .003), 'horn', rn=22, ridge=.05, n=70, seg=14)
for k, t in enumerate((.42, .60, .78, .95)): p = bez([h(*q) for q in ((.085, .170, .020), (.120, .330, -.040), (.215, .560, -.200), (.330, .740, -.480), (.400, .760, -.800), (.440, .640, -1.040))], t); F.lick(p, V(.15, 1, -.5), .15 + .05 * k, .030, 'head', .1, .5, phase=k * 2., mirror=True, core=k == 3)
# ================= the mane: blades of bronze and gold, the hottest inside
def mane(p, t, x, P, N): st = .5 + .5 * np.sin(x * 11 + t * 5); c = ramp(['#3a1410', '#8a3a1c', '#d8781c', '#ffb43a', '#ffe48a'], np.clip(t * 1.05 + .05 * st, 0, 1)); g = smooth(.45, 1., t); return c * (1 - .18 * st * (1 - t))[:, None], .0010 * st, np.full(len(t), .8), c * (.05 + .60 * g)[:, None]
def maned(p, t, x, P, N): c, h_, r, e_ = mane(p, t, x, P, N); return mix(c, X_('#a8172a'), .45 * smooth(1, .2, t)), h_, r, e_ * .8
F.fn('mane', mane); F.fn('maned', maned); NL = catmull([V(0, 1.10, .50), V(0, 1.20, .74), V(0, 1.26, .92), V(0, 1.29, 1.06)], 60); NT = unit3(np.gradient(NL, axis=0))
for r, (t0, L_, w) in enumerate(((.98, .30, .046), (.80, .42, .058), (.56, .50, .066), (.30, .52, .070))):
    m = (9, 9, 8, 7)[r]
    for i in range(m):
        a = PI * (i + (.5 if r % 2 else 0.)) / (m - (0 if r % 2 else 1)); j = int(t0 * 59); T = NT[j]; u = unit(V(0, 1, 0) - T * T[1]); d = u * np.cos(a) + V(np.sin(a), 0, 0); fl = -T * lerp(1.0, .8, np.sin(a)) + d * (.75 - .13 * r) + V(0, -.45 * np.sin(a) - .25 * (a > 2.2), 0); fl = fl * V(np.sin(a) > .05, 1, 1); s1 = 1 + .18 * np.cos(a); _, n, tp = F.swept(NL[j], d, fl, L_ * s1 * RG.uniform(.92, 1.08), w, 'head' if r == 0 else 'neck' if r < 3 else 'chest', 'mane' if r % 2 == 0 else 'maned', lift=.12, tip=.16, sag=.05, curl=RG.uniform(-.5, .5), k0=.02, n_=8)
        if r in (1, 2) and i % 2 == 0: F.lick(tp - unit(fl) * .08, unit(fl) + V(0, .5, 0), .26, .046, 'neck', .1, .6, mirror=np.sin(a) > .05, core=False)
# ================= three collars, fused by one band of fire
j = 14; CC, CN = NL[j] + V(0, -.040, .0), unit(NT[j] + V(0, -.35, 0)); 
def bronze(p, t, x, P, N): n = noise3(P, 26., 3) - .5; c = ramp(['#6a3418', '#b8702e', '#e8a850'], np.clip(.5 + .7 * n + .3 * N[:, 1], 0, 1)); return c, .001 * n, np.full(len(t), .55), c * .06
def hornr(p, t, x, P, N): rg = .5 + .5 * np.cos(t * 240); c = ramp(['#c8a888', '#f0e0c4'], rg); return c, .002 * rg, np.full(len(t), .7), c * .04
def scaler(p, t, x, P, N): rg = np.abs(np.sin(t * 150)); c = ramp(['#0c1614', '#1c2c28'], rg); return mix(c, X_('#3ad69a'), smooth(.18, .02, rg)), .002 * rg, np.full(len(t), .5), X_('#3ad69a') * (smooth(.18, .02, rg) * .6)[:, None]
def fused(p, t, x, P, N): n = noise3(P, 13., 3); u = np.arctan2(P[:, 0], P[:, 1] - CC[1]); c = ramp(['#ffd45a', '#ff8a2a', '#ff5a7e', '#ff9a3a', '#6af0b0', '#ffd45a'], np.abs(u) / PI * .8 + .4 * (n - .3)); return c, 0 * t, np.full(len(t), .7), c * .85
F.fn('bronze', bronze); F.fn('hornr', hornr); F.fn('scaler', scaler); F.fn('fused', fused)
B('ring3', 'chest', CC); RR = .405
for off, nm, r_, k_ in ((.052, 'bronze', .036, 1.), (0., 'hornr', .034, 1.035), (-.052, 'scaler', .036, 1.07)): K.ringof(CC + CN * off, RR * k_, r_, nm, 'chest', CN, n=64, wave=.012, waves=5)
K.ringof(CC + CN * .026, RR * 1.03, .026, 'fused', 'chest', CN, n=64); K.ringof(CC - CN * .026, RR * 1.065, .026, 'fused', 'chest', CN, n=64)
# ================= the hill on the back: a black ridge, pines in rows, evening fire between the trunks
def pine(p, t, x, P, N): n = noise3(P, 40., 2); c = ramp(['#0c1a16', '#17322a', '#2a5040'], np.clip(.35 + .5 * N[:, 1] + .4 * (n - .5), 0, 1)); lo = smooth(.1, -.7, N[:, 1]); return mix(c, X_('#ff7a2a'), lo * .75), 0 * t, np.full(len(t), .9), X_('#ff6a1c') * (lo * .45)[:, None]
F.fn('pine', pine); BL = catmull([V(0, 1.10, .30), V(0, 1.08, .0), V(0, 1.06, -.35), V(0, 1.02, -.70)], 60)
def bonez(z): return 'chest' if z > .16 else 'spine' if z > -.32 else 'hips'
for row, (a, cnt, kh) in enumerate(((0, 8, 1.), (24, 7, .82), (46, 6, .62))):
    for i in range(cnt):
        t = (i + .5 + .25 * (row % 2)) / cnt; q = BL[int(np.clip(t, 0, 1) * 59)]; ar = np.radians(a + RG.uniform(-4, 4) * (a > 0)); p, n = K.hit(q, V(np.sin(ar), np.cos(ar), 0), .7); hh = .27 * kh * (.70 + .5 * np.sin(PI * np.clip(t * .95 + .05, 0, 1))) * RG.uniform(.85, 1.15); w = hh * .30; ax = unit(V(0, 1, 0) + n * .35 + V(0, 0, -.12)); F.lathe(p - ax * .02, ax, [(0, .10 * w), (hh * .16, .10 * w), (hh * .14, w), (hh * .44, .42 * w), (hh * .40, .78 * w), (hh * .68, .30 * w), (hh * .64, .54 * w), (hh * 1.05, .004)], 'pine', bonez(q[2]) , a > 0, 7)
for i in range(9): t = (i + .1) / 9; q = BL[int(t * 59)]; ar = np.radians(12 + 22 * (i % 2)); p, n = K.hit(q, V(np.sin(ar), np.cos(ar), 0), .7); F.lick(p - n * .02, V(0, 1, -.45), .20 + .08 * np.sin(i * 2.), .046, bonez(q[2]), .1, .4, phase=i * 1.6, mirror=True)
# ================= jade fire along the serpent
TLN = catmull([V(*q) for q in TL6] + [V(0, 2.40, -.96), V(0, 2.38, -.72)], 80); TT = unit3(np.gradient(TLN, axis=0)); TTREE = cKDTree(TLN)
F.stuff('jade', ['#e8ffc0', '#8af5b0', '#22c88e', '#0f8a78'], glow=(.85, .55), dense=.9, streak=.8, edge='#c8ffd0', rag=1.)
for i, u in enumerate(np.linspace(.12, .90, 13)):
    j = int(u * 79); d = np.cross(TT[j], V(1, 0, 0)); d = d if d @ (TLN[j] - V(0, 1.7, -.9)) > 0 else -d; p, n = K.hit(TLN[j], d, .4); bn = f'tail{min(5, int(u * 6.2))}'; L_ = (.22 + .10 * np.sin(PI * u)) * RG.uniform(.85, 1.15); f_ = unit(d * .8 - TT[j] * .8 + V(0, .25, 0)); F.veil([p - d * .03, p + f_ * L_ * .35 + d * .03, p + f_ * L_ * .7, p + f_ * L_ + V(0, .05, 0)], [.060, .070, .045, .008], 'jade', bn, TT[j], bn, .15, n=9, m=4)
# ================= claws, teeth
K.pal('claw', ['#2a161a', '#8a5a40', '#f0d9b0'], rough=.5); K.claw(1.7); K.hard2([h(.052, -.105, K.nz - .045), h(.054, -.150, K.nz - .035), h(.050, -.195, K.nz - .055)], np.array([.015, .012, .001]) * H, 'tooth', 'head', True, n=10, seg=8)
# ================= paint: bronze lion, crimson middle, black snake; seams of the three fires
def zones(A, N, q, P): z = P[:, 2]; n = noise3(P, 3.5, 3) - .5; t = smooth(.30, -.75, z + .25 * n); d, j = TTREE.query(P); t = np.maximum(t, smooth(.30, .12, d) * (j > 2)); return smooth(.02, .3, t) * (np.linalg.norm(q, axis=1) > .5), ramp(['#a8501f', '#8a1c2a', '#2c141e', '#101614'], np.clip(t, 0, 1)), 0.
def snakeskin(A, N, q, P): d, j = TTREE.query(P); on = smooth(.24, .17, d) * smooth(3, 9, j) + (np.linalg.norm(P - SH, axis=1) < .30); on = np.clip(on, 0, 1); _, i, ed = cracks(P * V(1, 1, 1), .045, 3, .35, .05); hot = smooth(.10, .02, ed); c = mix(ramp(['#0a1210', '#1c2e2a'], np.clip(.4 + .5 * N[:, 1] + .5 * (i - .5), 0, 1)), X_('#38d89c'), hot * .75); return on, c, hot * .55 * smooth(.35, .6, noise3(P, 4., 2) + .1)
def belly(A, N, q, P): d, j = TTREE.query(P); f = -np.cross(TT[j], V(1, 0, 0)); s_ = np.where((np.cross(TT[j], V(1, 0, 0)) * (TLN[j] - V(0, 1.7, -.9))).sum(1) > 0, 1, -1); m = (f * s_[:, None] * N).sum(1); return smooth(.45, .75, m) * smooth(.22, .16, d) * (j > 30), ramp(['#d8f0b0', '#58c890'], np.abs(((j / 79. * 34) % 1) - .5) * 2), .22
def furnace(A, N, q, P): l, i, ed = cracks(P, .115, 5, .5, .05); d = np.linalg.norm((P - V(0, .92, .74)) / V(.26, .34, .24), axis=1); return smooth(.11, .02, ed) * smooth(1.15, .5, d), ramp(['#ffe48a', '#ff8a24'], np.clip(d, 0, 1)), .95
def rosef(A, N, q, P): l, i, ed = cracks(P * V(1, .6, 1), .16, 9, .5, .05); w = smooth(.40, .05, P[:, 2]) * smooth(-.80, -.35, P[:, 2]) * smooth(1.05, .85, P[:, 1]) * smooth(.40, .58, noise3(P, 3., 2) + .08); return smooth(.075, .015, ed) * w, '#ff4f7a', .8
def hill(A, N, q, P): m = smooth(.98, 1.10, P[:, 1] + .10 * (noise3(P, 7., 3) - .5) + .05 * P[:, 2]) * smooth(.46, .30, P[:, 2]) * smooth(-.86, -.70, P[:, 2]); l, i, ed = cracks(P, .07, 5, .5, .05); return m, mix(X_('#1a1216'), X_('#ff7a24'), smooth(.12, .02, ed) * .9), .55 * smooth(.12, .02, ed)
K.coat('#c8772e', '#b8622a', '#e8b070', tex='fur', size=.040, relief=.7, rough=.85, tone=.20, gap=.32, nose='#3a141c', bellyw=.5, mouthc='#4a1018', mouthglow=.4, marks=[
    zones, furnace, rosef, hill, K.m_below('#3a141c', .16, .10), snakeskin, belly,
    K.m_head('#f0c890', (0, -.11, .36), (.13, .085, .14), .3), K.m_head('#5a1a1c', (.150, .055, .23), (.110, .062, .11), .4), K.m_head('#e89a48', (0, .06, .26), (.045, .16, .22), .4), K.m_line('#ffc05a', [(.05, .13, .26), (.11, .20, .14), (.12, .26, -.02)], .014, .7, head=True), K.m_line('#5a1a1c', [(.10, -.02, .36), (.16, -.06, .28), (.21, -.10, .14)], .016, head=True), K.m_dots('#4a141a', [(.055, -.055, .425), (.075, -.075, .405), (.055, -.085, .42)], .0085, head=True)])
K.pose = dict(root=[0, -.05, 0], hips=[.03, -.12, 0], spine=[.02, .12, 0], chest=[.05, .10, 0], neck=[.04, .12, 0], head=[-.04, .16, .06], jaw=[.10, 0, 0], faR=[-.62, 0, .02], fbR=[.70, 0, 0], fcR=[.55, 0, 0], faL=[.14, 0, 0], fbL=[-.06, 0, 0], baR=[.22, 0, 0], bbR=[-.12, 0, 0], baL=[-.26, 0, 0], bbL=[.18, 0, 0], tail0=[0, -.35, 0], tail1=[0, -.20, 0], tail2=[0, 0, -.12], tail3=[0, .30, -.12], tail4=[.05, .35, 0], tail5=[.05, .30, 0], snake=[.15, .20, 0])
from wonder import wonder
wonder(K, flow=[('mane', .4), ('fire', .3)], shed=[('mane', .85)], into='embers', trace='embers', power=(0, .92, .98), reach=.40)
F.save(tris=56000)
