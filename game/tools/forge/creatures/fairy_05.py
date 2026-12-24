"""FAIRY 5. DORMIOCHE, the baker of dreams.
ONE IDEA: its tail is the dream it is baking. Far bigger than the sleeper himself it rises behind him like dough in a warm oven, lit from inside, and out of its tip come the dreams, first soft and pale, then golden: a boat, a house, a bird.
CLEAR MARK of the family: the tail and the hood. Dormini has one thistle seed for a tail and sleeps under an acorn cup; Dormuffin's tail has risen on one side only and the mushroom has slipped over his eyes; here hood and tail have come out just right.
Power: warmth and sleep. A lantern fruit glows in his paw, the inside of the tail is hot, and whatever leaves it finds the one who dreamed it.
SHAPE MOTIF: round loaf below, one great soft wave above. COLOUR: biscuit gold and cream; the dream in rose, lavender and mint."""
import sys, os, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from eyes import alive
from fairykit import borrow, pelt, gleam
TAU = 2 * np.pi; D = np.radians; G_ = globals()
class Baker(Beast):
    def _eyes(s, iris, one, S=512): q = super()._eyes(iris, one, S); q['rough'] = .85; q['v'] = q['v'] + q['n'] * .0008; return q
K = Baker('fairy_05'); b = K.b; B = b.bone
[K.pal(q_, c_p, glow=g_) for q_, c_p, g_ in (('ba', ['#c48c4c', '#d9a566', '#f0cd9a'], (.08, .14)), ('bb', ['#efd6b4', '#fff1de', '#fffbf4'], (.16, .22)), ('bc', ['#9c6a3a', '#b98350', '#d9ab78'], (.07, .12)), ('bd', ['#4c3020', '#6f472c', '#9c6c44'], (.03, .07)), ('bu', ['#f3cfa4', '#ffe6c6', '#fff6e8'], (.34, .42)),
    ('t0', ['#e09a50', '#f8c98a', '#fff0d2'], (.40, .26)), ('t1', ['#f08a90', '#fbb9bc', '#ffe9e4'], (.46, .28)), ('t2', ['#a98ae6', '#ccb6f6', '#f3eaff'], (.46, .28)), ('t3', ['#74cfae', '#b2ecd4', '#f0fff8'], (.44, .28)), ('t4', ['#ffb878', '#ffe0b4', '#fffaf0'], (.60, .34)))]
K.pal('cap', ['#ffcf86', '#ffe6bc', '#fff3e0', '#f7b0b0', '#ea7f8c', '#d9606f', '#c94e64'], glow=(.55, .05)); K.pal('wart', ['#fff6e6', '#fffdf6'], glow=.14); K.pal('claw', ['#5a3a30', '#8a6250']); K.pal('whisk', ['#fff6ea', '#e6cfae']); K.pal('twig', ['#7a5230', '#a87a4a', '#8fae5e'])
K.pal('pod', ['#f0902e', '#ffb648', '#ffd67a', '#ff9e4a'], glow=(.75, .55)); K.pal('rib', ['#c8621e', '#e88a36'], glow=.25); K.pal('dough', ['#f6d6a8', '#fff0d6', '#fffaf0'], glow=(.30, .30)); K.pal('bun', ['#c27a32', '#efb260', '#ffe2a4'], glow=(.30, .42)); K.pal('sail', ['#ffd0cc', '#fff2ec', '#ffffff'], rim='#ffffff', rimw=.08, glow=(.35, .40)); K.pal('lamp', ['#ffe08a', '#fff6cc'], glow=1.); K.pal('honeyl', ['#4f7a44', '#7fae62', '#b8d694'])
# ================================================================ the body: he sits up, round as a loaf, big feet in front of him
K.S, K.L, K.H = .42, .3, 1.0; H = K.H; h = K.h; K.alive = .05; K.shade = (1., .88, .80); HC = K.hc = V(0, .575, .085); TC = V(0, .345, .015); K.nb = V(0, .46, .05); K.nk = [K.nb]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .200, -.030)); B('chest', 'hips', TC); B('head', 'chest', h(0, -.10, -.05)); B('jaw', 'head', h(0, -.09, .05))
b.ell('hips', V(0, .210, -.020), [.192, .184, .186], .06); b.ell('hips', V(0, .200, .060), [.158, .150, .140], .06); b.ell('chest', TC, [.144, .150, .136], .08); b.cap('chest', TC + V(0, .05, .01), h(0, -.07, -.03), .120, .118, .07)
AR = [V(.106, .392, .080), V(.176, .300, .128), V(.146, .318, .222), V(.128, .330, .262)]; LE = [V(.112, .190, .000), V(.206, .150, .086), V(.158, .036, .040), V(.166, .024, .150)]
for n_, l, par in (('b', AR, 'chest'), ('l0', LE, 'hips')):
    pr = par
    for q, p in zip('abc', l): K.pair(n_ + q, pr, p); pr = n_ + q
b.cap('baR', AR[0], AR[1], .046, .034, .04); b.cap('bbR', AR[1], AR[2], .032, .0215, .02); b.ell('bcR', lerp(AR[2], AR[3], .4), [.0215, .0185, .0250], .010)
for g in (-1, 0, 1): b.cap('bcR', lerp(AR[2], AR[3], .55) + V(g * .0100, 0, 0), AR[3] + V(g * .0190, -.006 * abs(g), .018), .0078, .0056, .004); K.hard2([AR[3] + V(g * .0186, -.006 * abs(g), .014), AR[3] + V(g * .0205, -.006 * abs(g) - .001, .026), AR[3] + V(g * .0215, -.006 * abs(g) - .008, .035)], [.0046, .0034, .0006], 'claw', 'bcR', n=8, seg=6)
b.ell('l0aR', lerp(LE[0], LE[1], .5), [.082, .100, .104], .06, rot(16)); b.cap('l0bR', LE[1], LE[2], .040, .026, .03); b.cap('l0cR', LE[2] + V(0, -.008, -.01), LE[3] + V(0, 0, -.02), .0270, .0235, .02)
for g in (-1.5, -.5, .5, 1.5): b.cap('l0cR', LE[3] + V(g * .0120, .000, -.012), LE[3] + V(g * .0225, -.005, .030 - .008 * abs(g)), .0098, .0068, .004); K.hard2([LE[3] + V(g * .0220, -.004, .026 - .008 * abs(g)), LE[3] + V(g * .0245, -.004, .040 - .008 * abs(g)), LE[3] + V(g * .0260, -.012, .049 - .008 * abs(g))], [.0056, .0040, .0007], 'claw', 'l0cR', n=8, seg=6)
K.claws = []; K.nos = []; K.nz = .26
# ================================================================ the tail: a wave of dough
TP = [V(0, .170, -.170), V(0, .130, -.330), V(0, .220, -.520), V(0, .450, -.630), V(0, .730, -.620), V(0, .960, -.480), V(0, 1.060, -.260), V(0, 1.020, -.070)]; TL = catmull(TP, 61); TR = PchipInterpolator([0, .12, .30, .50, .66, .82, .93, 1], [.040, .070, .128, .176, .186, .152, .102, .056])(np.linspace(0, 1, 61)); par = 'hips'; NT = 6
for i in range(NT): B(f'tail{i}', par, TL[i * 10]); par = f'tail{i}'
for i in range(0, 60, 3): b.cap(f'tail{min(NT - 1, i // 10)}', TL[i], TL[i + 3], TR[i] * .80, TR[min(60, i + 3)] * .80, .03)
rp = np.random.default_rng(3); TT = unit3(np.gradient(TL, axis=0)); TU = np.cross(TT, V(1, 0, 0)); PUFF = []
for k, u in enumerate(np.linspace(.16, .98, 13)):      # lumps, as dough has them when it rises
    j = int(u * 60); a = k * 2.4; e = V(1, 0, 0) * abs(np.sin(a)) * .8 + TU[j] * np.cos(a); r = TR[j] * rp.uniform(.56, .74); c = TL[j] + e * TR[j] * .52; b.ell(f'tail{min(NT - 1, j // 10)}', c, [r, r * .92, r * .96], .022); PUFF.append((c, r, j))
# ================================================================ the head: round, short soft snout, small round ears that carry the hood
c_, e_ = K._c, K._e
e_('head', (0, .028, -.018), (.182, .160, .176), .06); e_('head', (.080, -.046, .038), (.094, .078, .092), .07); c_('head', (0, -.018, .110), (0, -.050, .196), .066, .034, .06); e_('head', (0, -.040, .226), (.0150, .0115, .0110), .008); e_('jaw', (0, -.092, .118), (.034, .022, .054), .04)
K.pair('ea', 'head', h(.142, .070, -.020)); ER2 = rot(0, 38, -24); b.ell('eaR', h(.182, .108, -.026), V(.066, .070, .020) * H, .030 * H, ER2); b.ell('eaR', h(.182, .108, -.026) + ER2 @ V(0, 0, .022) * H, V(.049, .053, .018) * H, .012 * H, ER2, -1)
EYES['dorm'] = [(-.94, -.12), (-.80, .34), (-.40, .60), (.12, .66), (.62, .52), (.94, .18), (.92, -.24), (.58, -.68), (.02, -.84), (-.56, -.66)]; EYES['big'] = EYES['dorm']
EA, EL = (.114, .008, .100), (.76, .08, .64); ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); t6 = D(-4); eu, ev = eu * np.cos(t6) + ev * np.sin(t6), ev * np.cos(t6) - eu * np.sin(t6); ER_ = np.stack([eu, ev, ed], 1); ep = K.drop(b.arrays(), [h(*EA)], ed)[0]
b.ell('head', ep + ed * .024 * H, V(.082, .074, .022) * H, .034 * H, ER_, -1); b.ell('head', ep - ed * .0480 * H, V(.0780, .0700, .0510) * H, .009 * H, ER_)
K.my = lambda P: K.hc[1] + (-.084 + .008 * np.clip((K.hc[2] + .19 * K.H - P[:, 2]) / (.06 * K.H), 0, 2) ** 2) * K.H
K.look('dorm', at=EA, look=EL, size=.0690, top='#1c0f08', low='#e8a856', tilt=-4, lid=0, iris=(.0, .0, 1.02), lash='#2a1810')
def dream_eye(x, y, shape, **k):
    """Dark as a bakery before five, and at the foot of it the oven has just been opened."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); low = np.clip(.42 - .62 * y - .06 * x, 0, 1); c = ramp(['#120906', '#24120a', '#4a2614', '#94501f', '#e89a44', '#ffe0a0'], low.ravel()).reshape(*n, 3); w_ = noise3(np.c_[(x * 3).ravel(), (y * 5).ravel(), np.zeros(x.size)], 1., 3).reshape(n); c = c * (.86 + .30 * w_)[..., None]; e = c * (.04 + .36 * low ** 2)[..., None]
    p = smooth(1.25, .70, np.hypot(x / .44, (y - .02) / .48)); c = mix(c, hexc('#0c0604'), .90 * p); e = e * (1 - .9 * p)[..., None]; inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#2a1810'), c.shape), c, inn); e = e * inn[..., None]; up = .034 + .050 * smooth(.0, .5, y); c, e = gleam(*alive(c, e, x, y, iris=(.0, .0, .98), pupil=(.42, .48), calm=1, edge=.06, glint=0), x, y, k=.66); return np.dstack([c, smooth(.012, -.012, d - up)]), e
hero_.eye_paint = dream_eye; K.freeze()
# ================================================================ helpers and thin things
SHEETS = []; SZ = dict(glow=512); BL = ('glow',); CAM = V(.62, .10, .78); RECT = dict(light=('glow', 0, 0, 256, 256), spark=('glow', 256, 0, 512, 256), puff=('glow', 0, 256, 256, 512), steam=('glow', 256, 256, 384, 512))
borrow(G_, 'fairy_03', 'sheet', 'sprite', 'rope', 'grid', 'PW', 'petal', 'put', 'axes', 'nz', 'R3'); borrow(G_, 'fairy_01', 'lathe')
# ================================================================ the hood: a mushroom that sits on both ears like a baker's cap, rolled at the rim, sprinkled with sugar
CU = unit(V(-.09, 1, -.25)); CR = align(CU); CP = h(0, .128, -.026); cp_ = np.array([(.02, .030), (.40, .012), (.74, -.030), (.90, -.078), (1.00, -.092), (1.09, -.066), (1.12, -.012), (1.07, .060), (.93, .160), (.72, .272), (.47, .358), (.22, .404), (.002, .418)]); cq = catmull(np.c_[cp_, np.zeros(len(cp_))], 34)[:, :2]; B('hood', 'head', CP); lathe(CP, CR, [(max(r, .0005) * .232 * H, y * .40 * H) for r, y in cq], np.linspace(0, 1, 34), 'cap', 'hood', 44); vfu = K.parts[-1][0]; vc = vfu[0] - CP; vfu[0][:] = vfu[0] + unit3(vc) * (.016 * H * (noise3(vfu[0], 9., 3) - .5))[:, None]; vfu[2][:, 0] = np.floor(vfu[2][:, 0]) + np.clip(vfu[2][:, 0] % 1 + .16 * (noise3(vfu[0] + 3., 26., 3) - .5), .001, .998)      # a grown thing, not a turned one
rs = np.random.default_rng(8)
for k in range(46):      # sugar: large grains on top, small ones toward the rim
    i = 14 + int(19 * (k / 46.) ** .8); g = k * 2.39996; r, y = cq[min(32, i)]; dr = cq[min(33, i + 1)] - cq[i - 1]; nn = unit(V(dr[1] * .40, -dr[0] * .232, 0) * -1); q_ = CR[:, 0] * np.cos(g) + CR[:, 2] * np.sin(g); nn = unit(q_ * abs(nn[0]) + CR[:, 1] * abs(nn[1])); w = (.0060 + .0150 * rs.uniform() ** 3) * (1.25 if k > 24 else .85) * H; lathe(CP + (q_ * r * .232 + CR[:, 1] * y * .40) * H, align(nn), [(w, -.15 * w), (w * .92, .28 * w), (w * .55, .58 * w), (.0004, .68 * w)], [0, .4, .8, 1], 'wart', 'hood', 8)
for g in (.5, 2.1, 3.7): q_ = CR[:, 0] * np.cos(g) * .3 + CR[:, 2] * np.sin(g) * .3; o = CP + CU * .160 * H; petal([o, o + (CU * .4 + q_ * 2.2) * .030 * H, o + (CU * .55 + q_ * 3.3) * .062 * H], CU - q_ * .3, .020 * H, 'honeyl', 'hood', 'leaf', cup=.3, m=8, q=5, th=.0016)      # three small leaves where the stalk was
# ================================================================ fur: short and dense on the body, on the tail long, soft and lit from below
KU, KV, KZ = K.dec[0]['u'], K.dec[0]['v'], K.dec[0]['z']; eyexy = lambda A: (((np.c_[np.abs(A[:, 0]), A[:, 1:]] - ep) @ KU) / KZ, ((np.c_[np.abs(A[:, 0]), A[:, 1:]] - ep) @ KV) / KZ); LQ = [cKDTree(np.vstack([lerp(l[k], l[k + 1], np.linspace(0, 1, 20)[:, None]) for k in range(3)])) for l in (AR, LE)]; TQ = cKDTree(TL); PC = np.array([q[0] for q in PUFF])
COL = dict(ba='#d9a566', bb='#fff1de', bc='#b98350', bd='#6f472c', t0='#f8c98a', t1='#fbb9bc', t2='#ccb6f6', t3='#b2ecd4', t4='#ffe0b4')
def zone(P):
    """1 body, 2 head, 3 arm, 4 leg, 5 tail, 6 ear; place on the limb; place on the tail."""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = (P - K.hc) / H; da, ja = LQ[0].query(A); dl, jl = LQ[1].query(A); dt, jt = TQ.query(P); hd = (np.linalg.norm(q / V(1.05, .95, 1.02), axis=1) < .212) | (np.linalg.norm(q - V(0, -.052, .200), axis=1) < .066); ear = np.linalg.norm((A - h(.182, .108, -.026)) / H, axis=1) < .080; z = np.where(ear, 6, np.where(hd, 2, np.where((da < .050) & (ja > 7), 3, np.where((dl < .046) & (jl > 26), 4, np.where((jt > 7) & ((P[:, 2] < -.205) | ((jt > 44) & (dt < .22))), 5, 1))))); return z, np.where(z == 3, ja, jl), jt
def tint(P):
    z, j, u = zone(P); q = (P - K.hc) / H; w = noise3(P, 15., 3) - .5; x, y = eyexy(P); a_ = np.abs(q[:, 0]); bdk = (np.abs(y - .10 - .25 * (x - 1.)) < .34 * smooth(2.7, .9, x)) & (x > .55) & (x < 2.6); face = np.where((q[:, 1] < -.036 + .20 * w * .3 - .35 * np.clip(a_ - .09, 0, 1)) | ((a_ < .026 - .20 * np.clip(q[:, 1] + .02, 0, 1)) & (q[:, 2] > .10) & (q[:, 1] < .085)) | (np.linalg.norm(q - V(0, -.045, .205), axis=1) < .062), 'bb', np.where(bdk, 'bd', np.where((q[:, 2] < -.06) | (q[:, 1] > .10), 'bc', 'ba')))
    belly = np.where((P[:, 2] > .055 + .5 * np.abs(P[:, 0]) + .06 * w) & (P[:, 1] < .50), 'bb', np.where(P[:, 2] < -.06 + .10 * w, 'bc', 'ba')); k = np.linalg.norm(P[:, None] - PC[None] * 1., axis=2).argmin(1); s_ = u / 60. + .22 * w + .035 * np.sin(k * 2.3); tl = np.array(['ba', 't0', 't4', 't1', 't2', 't3', 't4'])[np.searchsorted([.16, .30, .42, .60, .77, .92], s_)]
    return np.where(z == 2, face, np.where(z == 6, 'bc', np.where(z == 3, np.where(j < 38, 'ba', 'bb'), np.where(z == 4, 'ba', np.where(z == 5, tl, belly)))))
def coatof():
    HT = h(0, -.046, .205); ht = lambda P: np.linalg.norm(P - HT, axis=1) / H; z_ = lambda P: zone(P)[0]
    capin = lambda P: ((P - CP) @ CU > -.012 * H) & (np.linalg.norm((P - CP) - ((P - CP) @ CU)[:, None] * CU, axis=1) < .236 * H)
    def keep(P, N):
        z, j, u = zone(P); x, y = eyexy(P); mouth = (np.abs(P[:, 1] - K.my(P)) < .006) & (P[:, 2] - K.hc[2] > .11); inn = (z == 6) & ((P - h(.182, .108, -.026)) @ (ER2 @ V(0, 0, 1.)) > .004); return ~((z == 2) & ((np.hypot(x / 1.03, y / .92) < 1.) | mouth | (np.linalg.norm((P - K.hc) / H - V(0, -.040, .230), axis=1) < .027))) & ~((z == 3) & (j > 55)) & ~((z == 4) & (j > 57)) & ~inn & ~(capin(P) & (z != 6) & (z != 5)) & ~((z == 1) & (P[:, 1] < .035))
    def flow(P, N):
        z, j, u = zone(P); q = (P - K.hc) / H; f = q - V(0, -.045, .22); f = f / (np.linalg.norm(f, axis=1, keepdims=True) + 1e-9) + V(0, -.20, 0) * smooth(.02, -.10, q[:, 1])[:, None] + V(0, -.2, -.5) * smooth(.06, .12, np.abs(q[:, 0]))[:, None]; la = np.array([unit(AR[1] - AR[0]), unit(AR[2] - AR[1]), unit(AR[3] - AR[2])])[np.minimum(j // 20, 2)]; lb = np.array([unit(LE[1] - LE[0]), unit(LE[2] - LE[1]), unit(LE[3] - LE[2])])[np.minimum(j // 20, 2)]; o = P * 0 + V(0, -1., -.15); tl = TT[u] * .75 + unit3(P - TL[u]) * .55
        return np.select([(z == 2)[:, None], (z == 3)[:, None], (z == 4)[:, None], (z == 5)[:, None], (z == 6)[:, None]], [f, la + V(0, -.4, 0), lb, tl, V(.6, .6, -.5) * np.ones((len(P), 1))], o)
    def bone(P, N): return ['head' if z == 2 else 'eaR' if z == 6 else ('baR' if j < 20 else 'bbR') if z == 3 else ('l0bR' if j < 40 else 'l0cR') if z == 4 else f'tail{min(NT - 1, u // 10)}' if z == 5 else 'l0aR' if (abs(x) > .125 and y < .27 and zz > -.09) else 'chest' if y > .29 else 'hips' for z, j, u, x, y, zz in zip(*zone(P), P[:, 0], P[:, 1], P[:, 2])]
    def pal(P, N): t = tint(P); return np.where((N[:, 1] < -.15) & np.isin(t, ('bb', 'ba')) & (zone(P)[0] != 4), 'bu', t)
    pelt(K, (0, .0, -.86), (.36, 1.30, .40), keep, flow, lambda P, N: np.select([z_(P) == 2, z_(P) == 5, z_(P) == 6, z_(P) >= 3], [lerp(.010, .036, smooth(.03, .24, ht(P))) * (1 - .5 * smooth(-.055, -.095, (P[:, 1] - K.hc[1]) / H) * smooth(.06, .12, (P[:, 2] - K.hc[2]) / H)), .080, .022, .024], .054), lambda P, N: np.select([z_(P) == 2, z_(P) == 5, z_(P) == 6, z_(P) >= 3], [lerp(.0060, .0120, smooth(.03, .22, ht(P))), .0205, .0105, .0098], .0150), bone, pal, lift=lambda P, N: np.where(z_(P) == 5, .42, .13), width=.118, sway=.12, n0=260000)
coatof()
for y, z, L, dy in ((-.040, .196, .170, .16), (-.052, .192, .185, -.02), (-.062, .186, .160, -.20)): p, nn = K.hit(h(0, y, z), V(1, 0, .25), .2); d = unit(V(1, dy, .10)); L *= H; K.hard2([p - d * .006, p + d * L * .4 + V(0, .012, 0), p + d * L * .8 + V(0, .002, -.02), p + d * L + V(0, -.012, -.05)], [.0013, .0011, .0008, .0003], 'whisk', 'head', n=12, seg=5)
# ================================================================ the lantern: a ripe lantern fruit on its stalk, held up in one paw
HL = AR[3] + V(.004, .010, .006); B('lamp', 'bcR', HL); LP = HL + V(.012, -.146, .012); rope(catmull([HL + V(-.030, .020, -.010), HL + V(0, .012, .004), LP + V(.008, .100, .004), LP + V(0, .060, 0)], 14), np.linspace(.0062, .0042, 14), np.linspace(0, 1, 14), 'twig', 'lamp', V(1, 0, 0), 6)
podr = lambda u: np.interp(u, [0, .10, .35, .62, .85, 1], [.005, .034, .0580, .0520, .0247, .0015]); uu = np.linspace(0, 1, 15); lathe(LP + V(0, .060, 0), align(V(0, -1, 0)), [(podr(u) * .96, u * .140) for u in uu], uu, 'pod', 'lamp', 20)
for k in range(6): g = k / 6 * TAU + .3; e = V(np.cos(g), 0, np.sin(g)); rope(np.array([LP + V(0, .060 - u * .140, 0) + e * podr(u) * 1.03 for u in uu]), .0029 * np.sin(np.pi * np.clip(uu * .94 + .03, 0, 1)) + .0006, uu, 'rib', 'lamp', e, 5)
sprite(LP + V(0, -.004, 0), .215, 'lamp', 'light')
# ================================================================ the dreams: they rise from the tip of the tail, pale first, then golden
def boat(c, s, pal, bone, R):
    f = lambda x, y, z: c + R @ (V(x, y, z) * s); K.hard2([f(-1., .30, 0), f(-.62, .02, 0), f(0, -.10, 0), f(.62, .02, 0), f(1., .30, 0)], np.array([.03, .26, .34, .26, .03]) * s, pal, bone, mirror=False, n=16, seg=12); K.hard2([f(0, .1, 0), f(.01, 1.36, 0)], np.array([.045, .030]) * s, 'twig', bone, mirror=False, n=4, seg=6); petal([f(.06, .30, .02), f(.10, .75, .03), f(.05, 1.30, .02)], R @ V(.2, 0, 1.), .52 * s, 'sail', bone, 'leaf', cup=.35, m=9, q=5, th=.02 * s)
def house(c, s, pal, bone, R):
    f = lambda x, y, z: c + R @ (V(x, y, z) * s); K.hard2([f(0, -.62, 0), f(0, -.56, 0), f(0, -.1, 0), f(0, .34, 0), f(0, .42, 0)], np.array([.30, .58, .64, .60, .42]) * s, pal, bone, mirror=False, n=14, seg=14); K.hard2([f(0, .26, 0), f(0, .34, 0), f(.02, .74, 0), f(.07, 1.16, 0)], np.array([.70, .84, .46, .03]) * s, 'cap', bone, mirror=False, n=14, seg=14); K.ball(f(0, -.08, .60), .17 * s, 'lamp', bone, mirror=False); K.hard2([f(.40, .50, 0), f(.42, 1.02, 0)], np.array([.10, .12]) * s, pal, bone, mirror=False, n=5, seg=8)
def bird(c, s, pal, bone, R):
    f = lambda x, y, z: c + R @ (V(x, y, z) * s); K.hard2([f(-1.0, .22, 0), f(-.55, .10, 0), f(0, .0, 0), f(.45, .16, 0), f(.72, .34, 0), f(.96, .32, 0)], np.array([.10, .22, .42, .32, .26, .03]) * s, pal, bone, mirror=False, n=20, seg=12)
    for sg in (1, -1): petal([f(.16, .18, .24 * sg), f(.02, .62, .80 * sg), f(-.34, .86, 1.46 * sg)], R @ V(.7, .5, -.3 * sg), .46 * s, 'sail', bone, 'round', cup=.3, m=9, q=5, th=.03 * s)
TI = TL[-1]; ry = lambda a, r=0.: rot(0, a) @ rot(0, 0, r)
for i, (fn, p, s, pal, a, r) in enumerate(((boat, V(-.150, 1.160, .040), .088, 'bun', 32, 9), (house, V(-.345, 1.010, .150), .074, 'bun', 22, -10), (bird, V(-.440, 1.310, .060), .086, 'bun', 236, -10))): B(f'orb{i}', 'root', p); fn(p, s, pal, f'orb{i}', ry(a, r)); sprite(p, s * 2.5, f'orb{i}', 'light')
for i, (p, r) in enumerate(((V(-.040, 1.075, .010), .030), (V(-.250, 1.235, .090), .017), (V(-.200, .965, .120), .020))): B(f'orb{i + 3}', 'root', p); K.ball(p, r, 'dough', f'orb{i + 3}', mirror=False, sq=(1.08, .90, 1.0)); sprite(p, r * 2.6, f'orb{i + 3}', 'light')
for j in (18, 30, 42, 52): sprite(TL[j] + V(.0, .0, .02), TR[j] * 1.7, f'tail{min(NT - 1, j // 10)}', 'light')
for i in range(12): j = 24 + 3 * i; g = i * 2.4; p = TL[min(60, j)] + V(np.sin(g), 0, 0) * TR[min(60, j)] * 1.35 + TU[min(60, j)] * np.cos(g) * TR[min(60, j)] * 1.35; sprite(p, (.012, .020, .015)[i % 3], f'tail{min(NT - 1, min(60, j) // 10)}')
# ================================================================ painting
def paint():
    M = {m: (np.zeros((z, z, 4)), np.zeros((z, z, 3))) for m, z in SZ.items()}
    t, x = axes('light'); r = np.hypot(x, 2 * t - 1); g = .46 * np.exp(-(r / .18) ** 2) + .32 * np.exp(-(r / .42) ** 2); c = R3(['#fffaf0', '#ffe2a8', '#ffc090', '#f7a0a8'], r * 1.3); put(M, 'light', c, np.clip(g, 0, 1) * smooth(1., .72, r), c)
    t, x = axes('spark'); y = 2 * t - 1; r = np.hypot(x, y); g = np.exp(-(r / .10) ** 2) + .7 * np.exp(-(np.abs(x) / .025 + np.abs(y) / .34)) + .7 * np.exp(-(np.abs(y) / .025 + np.abs(x) / .34)); c = R3(['#ffffff', '#fff2d0', '#ffd09a'], r * 1.5); put(M, 'spark', c, np.clip(g, 0, 1) * smooth(1., .7, r), c)
    U8 = lambda a: (srgb(np.clip(a, 0, 1)) * 255 + .5).astype(np.uint8); return {m: (Image.fromarray(np.dstack([U8(q[0][..., :3]), (np.clip(q[0][..., 3], 0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), Image.fromarray(U8(q[1]))) for m, q in M.items()}
borrow(G_, 'fairy_03', 'extra', change={'extra': [("('leafm', 'wingm', 'glow')", "('glow',)")]}); K.extra = [extra]; _wg = kit_.write_glb; borrow(G_, 'fairy_03', 'write_glb'); kit_.write_glb = write_glb
# ================================================================ the coat under the fur
def m_tint(A, N, q, P): z = tint(P); ks = list(COL); c = np.array([hexc(COL[k]) for k in ks]); return np.ones(len(A)), c[np.array([ks.index(k) for k in z])], .06
def m_oven(A, N, q, P): z, j, u = zone(P); return (z == 5) * smooth(.12, .3, u / 60.) * .8, ramp(['#ffb060', '#ff9c86', '#c89cf0', '#a4ecd0'], np.clip(u / 60. * 1.1 - .1, 0, 1)), .55      # hot inside
def m_paws(A, N, q, P): z, j, u = zone(P); return ((z == 3) | (z == 4)) * smooth(54, 58, j), '#b9807a', .04
def m_ear(A, N, q, P): z, j, u = zone(P); return (z == 6) * smooth(.000, .010, (A - h(.182, .108, -.026)) @ (ER2 @ V(0, 0, 1.))), '#f4b6a0', .10
def m_eyerim(A, N, q, P): x, y = eyexy(A); return smooth(1.16, 1.02, np.hypot(x / 1.0, y / .90)) * (np.linalg.norm(q, axis=1) < .4) * (q[:, 2] > -.02), '#3a2214', 0.
def m_lamp(A, N, q, P): d = LP * V(1, 1, 1) - P; r = np.linalg.norm(d, axis=1); return smooth(.34, .05, r) * np.clip((N * d).sum(1) / r + .20, 0, 1) * .7, '#ffc070', .40      # the lantern on breast and chin
K.coat('#b98350', '#d9a566', '#fff1de', 'fur', .024, .3, tone=.06, gap=.08, nose=None, mouthc='#8a5a3a', marks=[m_tint, m_oven, m_paws, m_ear, m_eyerim, K.m_head('#d9808a', (0, -.038, .2330), (.0190, .0140, .0165), .10), K.m_line('#8a5040', [(0, -.050, .232), (0, -.062, .228), (0, -.074, .220)], .0026, head=True, taper=False), m_lamp])
# ================================================================ the pose: one paw holds up the lantern, he listens whether somebody is still awake
K.pose = dict(chest=[D(2), D(4), D(3)], head=[D(5), D(10), D(-8)], eaR=[0, 0, D(-4)], eaL=[0, 0, D(6)], tail0=[0, D(-8), 0], tail1=[0, D(-8), D(-3)], tail2=[0, 0, D(-7)], tail3=[0, 0, D(-7)], tail4=[0, D(6), D(2)], tail5=[0, D(8), D(6)])
borrow(G_, 'fairy_03', 'euler', 'turn', 'aimleg'); aimleg('b', AR, [(.86, -.28, .42), (.30, .42, .86), (.22, .30, .93)]); aimleg('b', AR, [(-.66, -.62, .42), (.52, .10, .85), (.70, .25, .66)], 'L')
R_ = np.eye(3); [R_ := (lambda e: rot(np.degrees(e[0]), np.degrees(e[1]), np.degrees(e[2])))(K.pose[k]) @ R_ for k in ('bcR', 'bbR', 'baR')]; K.pose['lamp'] = euler(R_.T)      # the lantern hangs straight down
from fairykit import follow; follow(K)      # the fur bends with the skin
from wonder import wonder
wonder(K, trace='dust', power=tuple(LP), reach=.12)
K.save(tris=28000)
