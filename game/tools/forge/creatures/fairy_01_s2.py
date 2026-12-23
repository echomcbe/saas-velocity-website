"""FAIRY 1, stage 2. LAPELISSE, who practises turns that mostly end in the grass.
ONE IDEA: the middle of a turn that is not going to work. The legs have grown and nobody has told the rest of her; one ear stands like a wing, the other has given up.
CLEAR MARK of the family: the eye of the moth on each ear. In Lapelin it sleeps, here it is half open, in Lapelune it is awake. Besides that three gold freckles, the crescent on the brow. The mushroom that followed the kit now rides on her head.
Power: a thin new moon wobbles above her, and the turn itself leaves a ribbon of moonlight in the air; the first evening colour and the first star have come out on her haunch, light opens under her toes.
SHAPE MOTIF: the crescent and the uneven petal. COLOUR: pearl, rose, the first heather violet."""
import os; os.environ['STAGE'] = '2'
import sys, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from fairykit import borrow, pelt
from eyes import alive
TAU = 2 * np.pi; D = np.radians; G_ = globals()
borrow(G_, 'fairy_01', 'Moon', 'hx', 'rgb_')
K = Moon('fairy_01_s2'); b = K.b; B = b.bone
borrow(G_, 'fairy_01', 'steps')
steps('m', 9, [('#fdeef4', '#fcd9e7', '#f8b6d3', '#ec8fbf'), ('#fbe2ee', '#f9c3dc', '#e898ca', '#b97ccb'), ('#f6d3e8', '#eea6d2', '#c47fce', '#8d60bd')], rim='#ffffff', rimw=.06, glow=(.12, .24))
for i in range(9): K.pals[f'm{i}']['silk'] = .16
K.pal('fur', ['#fbf6fb', '#fdfafd', '#ffffff']); K.pal('claw', ['#d9a6c0', '#ecd3dd']); [K.pal(q_, c_p, glow=(.11, .17)) for q_, c_p in (('pw', ['#fbeef3', '#fffafc', '#ffffff']), ('pr', ['#f8d6e4', '#fdeaf2', '#fffafc']), ('pl', ['#e2b8e0', '#f3d6ee', '#fdf2f9']))]; K.pal('whisk', ['#ffffff', '#efe2f0']); K.pal('twig', ['#fbe9f1', '#e9c4de', '#c79bd6', '#ecd6ea'], glow=.05)
K.pal('stem', ['#efdcec', '#fff8ee'], glow=(.05, .28)); K.pal('cap', ['#ffd27a', '#ffe2a0', '#fff6e8', '#f6b9d2', '#e58ab8', '#c56aae'], glow=(.95, .24)); K.pal('wart', ['#fffaf2'], glow=.2)
K.pal('bloom', ['#f7a8cb', '#ffdfea', '#ffffff'], rib='#f7a0c6', rimw=.08, glow=(.30, .14)); K.pal('heart', ['#ffc14e', '#ffe9a8'], glow=.75); K.pal('blade', ['#8d5cba', '#c98ad0', '#f6b9d2', '#ffe9b8'], glow=(.0, .45))
# ================================================================ the body: a small trunk on four stilts with knobbly knees
K.S, K.L, K.H = .78, .34, 1.0; H = K.H; h = K.h; K.alive = .05; K.shade = (.94, .86, .97); HC = K.hc = V(0, .848, .325)
NK = [V(0, .655, .196), V(0, .708, .230), V(0, .752, .246)]; K.nk = NK; K.nb = NK[0]; PH = V(0, .540, -.220)
B('root', None, [0, 0, 0]); B('hips', 'root', PH); B('spine', 'hips', [0, .560, -.05]); B('chest', 'spine', [0, .562, .085]); B('neck', 'chest', NK[0]); B('neck1', 'neck', NK[1]); B('head', 'neck1', h(0, -.07, -.09)); B('jaw', 'head', h(0, -.09, .03))
b.ell('hips', [0, .548, -.232], [.128, .150, .165], .08, rot(-10)); b.cap('spine', [0, .566, -.16], [0, .572, .03], .112, .102, .09); b.ell('chest', [0, .562, .105], [.106, .134, .142], .07, rot(-16)); b.ell('chest', [0, .602, .168], [.088, .106, .082], .06, rot(-24))
b.chain(['chest', 'neck', 'neck1', 'neck1'], [V(0, .612, .170), NK[0], NK[1], NK[2], h(0, -.03, -.075)], (.108, .098, .088, .083, .084), .08)
FR = [V(.066, .548, .150), V(.086, .366, .076), V(.070, .128, .122), V(.068, .026, .166)]; BK = [V(.080, .528, -.205), V(.146, .350, .000), V(.116, .176, -.306), V(.112, .026, -.200)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
al_ = lambda a, c: align(c - a)
b.ell('faR', lerp(FR[0], FR[1], .34) + V(.002, 0, -.004), [.044, .104, .062], .050, al_(FR[0], FR[1])); b.cap('faR', FR[0], FR[1], .046, .031, .04); b.cap('fbR', FR[1], lerp(FR[1], FR[2], .45), .032, .0285, .02); b.cap('fbR', lerp(FR[1], FR[2], .45), FR[2], .0285, .0215, .02); b.ell('fcR', FR[2], [.0240, .0250, .0250], .012); b.cap('fcR', FR[2], FR[3] + V(0, .012, -.016), .0220, .0225, .014); b.ell('fcR', FR[3] + V(0, .002, .002), [.0285, .0225, .0370], .014)
b.ell('baR', lerp(BK[0], BK[1], .42) + V(-.004, .000, -.028), [.086, .172, .158], .07, al_(BK[0], BK[1])); b.ell('baR', lerp(BK[0], BK[1], .40) + V(-.002, -.050, -.078), [.066, .090, .092], .06, al_(BK[0], BK[1])); b.ell('bbR', BK[1], [.0450, .0500, .0480], .035); b.cap('bbR', BK[1], BK[2] + V(0, .008, .006), .0480, .0235, .035); b.ell('bbR', lerp(BK[1], BK[2], .32), [.040, .100, .054], .03, al_(BK[1], BK[2])); b.ell('bcR', BK[2], [.0260, .0350, .0320], .016); b.cap('bcR', BK[2], BK[3] + V(0, .012, -.020), .0235, .0225, .016); b.ell('bcR', BK[3] + V(0, .001, -.002), [.0290, .0220, .0480], .014)
for J_, bn_, w, zz in ((FR[3], 'fcR', .0135, .030), (BK[3], 'bcR', .0135, .040)):      # three soft toes on every paw
    for g in (-1, 0, 1): b.ell(bn_, J_ + V(g * .0165, -.003 - .001 * abs(g), zz - .005 * abs(g)), [w, .0150, .0190], .006)
K.claws = []; K.nos = []
# ================================================================ the head: her grown-up face, with the high brow of a child still on it
c_, e_ = K._c, K._e; K.nz = .32
e_('head', (0, .050, -.030), (.150, .148, .166), .06); e_('head', (0, .070, .068), (.114, .092, .116), .07); c_('head', (0, .026, .115), (0, -.026, .236), .080, .050, .06); e_('head', (.080, -.046, .046), (.082, .082, .100), .06)
e_('head', (.022, -.058, .246), (.032, .032, .040), .024); e_('head', (0, -.024, .284), (.0205, .0145, .0145), .011); e_('jaw', (0, -.096, .125), (.046, .034, .100), .05); e_('jaw', (0, -.088, .208), (.025, .021, .040), .026)
EA, EL, ET_ = (.098, .026, .122), (.73, .06, .68), 4; ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); eu, ev = eu * np.cos(D(ET_)) + ev * np.sin(D(ET_)), ev * np.cos(D(ET_)) - eu * np.sin(D(ET_)); ER_ = np.stack([eu, ev, ed], 1)
ep = K.drop(b.arrays(), [h(*EA)], ed)[0]; b.ell('head', ep + (ed * .034 + ev * .006) * H, V(.088, .080, .028) * H, .036 * H, ER_, -1); b.ell('head', ep - ed * .0600 * H, V(.0840, .0790, .0600) * H, .007 * H, ER_)
b.cut('head', h(0, -.056, .292), np.array([.0020, .015, .014]) * H, .008 * H); b.cut('head', h(.0145, -.026, .294), np.array([.0056, .0024, .007]) * H, .0035 * H, rot(0, 24, -34)); K.my = lambda P: K.hc[1] + (-.086 + .006 * np.clip((K.hc[2] + .25 * K.H - P[:, 2]) / (.08 * K.H), 0, 2) ** 2) * K.H
EYES['lune'] = [(-.69, -.12), (-.57, .30), (-.17, .57), (.27, .58), (.64, .31), (.71, -.08), (.47, -.47), (.02, -.61), (-.45, -.49)]; EYES['big'] = EYES['lune']
K.look('lune', at=EA, look=EL, size=.0840, top='#1b0d4a', low='#e48ad0', tilt=ET_, lid=0, iris=(.02, -.01, .60), lash='#24162e')
borrow(G_, 'fairy_01', 'moon_eye', 'lid', change={'moon_eye': [("    for hx_, hy_, a_, b_ in ((-.105, .195, .105, .090), (.20, -.105, .042, .036)):", "    for hx_, hy_, a_, b_ in ():"), ('/ .50; halo', '/ .58; halo'), ('/ .405; p', '/ .48; p'), ("['#ffc2d8', '#e09ad8', '#a56cc4', '#5f3a92', '#38205f']", "['#7a4a94', '#5a3680', '#3c2466', '#2a184c', '#22123e']"), ("hexc('#32184f'), c.shape", "hexc('#24162e'), c.shape"), ('up = .030 + .070 * smooth(-.10, .34, y) + .040 * smooth(.35, 1.05, x) * smooth(-.1, .3, y)', 'up = .030 + .030 * smooth(-.05, .40, y)')]})
hero_.eye_paint = lambda x, y, shape, **k: (lambda q: alive(q[0], q[1], x, y, iris=(.03, .0, .58), pupil=(.82, .84), calm=1))(moon_eye(x, y, shape, **k))
lid((0, 1, 2, 3, 4), .10, .0048, -.0012, .010)
# ================================================================ ears: nearly as long as they will be, narrow, the wings still creased
EP = [(.062, .124, -.050), (.098, .300, -.068), (.170, .540, -.105), (.256, .770, -.170), (.336, .960, -.240), (.392, 1.095, -.315), (.430, 1.190, -.390)]; EC = catmull([h(*p) for p in EP], 41); et = np.linspace(0, 1, 41); EW = PchipInterpolator([0, .07, .20, .38, .54, .68, .80, .90, .96, .99, 1], [.034, .040, .062, .104, .128, .126, .104, .070, .040, .016, .004]); EN = V(.36, .10, 1.); ET = unit3(np.gradient(EC, axis=0)); EN = unit3(EN - ET * (ET @ EN)[:, None]); ES = np.cross(ET, EN); ES = ES * np.sign(ES[20, 0]); par = 'head'
for i in range(4): K.pair('ea' + 'abcd'[i], par, EC[i * 10]); par = 'ea' + 'abcd'[i]
for i in range(3): b.cap('eaaR', EC[i] - EN[i] * .018, EC[i + 1] - EN[i + 1] * .020, .036 - .008 * i, .028 - .008 * i, .042 if i == 0 else .010)
K.freeze()
borrow(G_, 'fairy_01', 'grid', 'PW', 'petal', 'blossom', 'tube', 'lathe', 'mushroom')
borrow(G_, 'fairy_01', 'NS', 'SHEETS', 'CAM', 'RECT', 'sheet', 'hats', 'disc', 'sprite', 'down'); BL = ('veil', 'glow')
m, n = 41, 13; T_ = np.tile(et[:, None], (1, n)); X_ = np.tile(np.linspace(-1, 1, n)[None], (m, 1)); cu = np.interp(et, [0, .10, .22, .45, .75, 1], [1.25, 1.10, .70, .34, .22, .10])[:, None]; hem = 1 + .05 * np.sin(T_ * 34) * smooth(.30, .5, T_) * smooth(.95, .85, T_); side = np.where(X_ > 0, 1.14, .84); wv = EW(et)[:, None] * H
PE = EC[:, None] + ES[:, None] * (wv * X_ * side * hem)[..., None] + EN[:, None] * (wv * cu * np.abs(X_) ** 1.8 - .008 + .026 * np.sin(T_ * 19 + X_ * 1.8) * smooth(.3, .6, T_) * np.abs(X_))[..., None]; NE_ = unit3(np.cross(np.gradient(PE, axis=0), np.gradient(PE, axis=1))); NE_ = NE_ * np.sign((NE_[20] @ EN[20]).mean()); th = (.0050 * (1 - np.abs(X_) ** 4))[..., None]; we = hats(['eaaR', 'eabR', 'eacR', 'eadR'], T_, [0, .25, .50, .75])
sheet('earin', PE + NE_ * th, NE_, T_, X_ * .5 + .5, we, True); sheet('earout', PE - NE_ * th, -NE_, T_, X_ * .5 + .5, we, True)
# ---- a thin new moon, not quite steady yet
MC = h(.0, .560, .040); MR = .072; B('orb0', 'head', MC); a, c = np.meshgrid(np.linspace(0, np.pi, 15), np.linspace(0, TAU, 29), indexing='ij'); d = np.stack([np.sin(a) * np.sin(c), np.cos(a), np.sin(a) * np.cos(c)], -1); sheet('moon', MC + d * MR, d, a / np.pi, c / TAU, [('orb0', np.ones_like(a))]); disc('halo', MC - V(.45, 0, .89) * .03, V(.45, 0, .89), .200, [('orb0', np.ones(1))])
# ---- the skirt: petals of every length round her waist, some already long, some hardly there
RS = np.random.default_rng(17); WZ = V(0, .562, -.105)
for i in range(5): B(f'veil{i}', 'hips', WZ + V(np.sin(i / 5 * TAU), np.cos(i / 5 * TAU), 0) * .10)
for lay, (nn_, z0, k, of) in enumerate(((15, -.030, 1., 0.), (13, .012, .64, .5))):
    for i in range(nn_):
        a = (i + of) / nn_ * TAU; o = V(np.sin(a), np.cos(a), 0); low = smooth(-.55, -.95, o[1]); L = (.135 + .115 * RS.uniform(0, 1) ** 1.3 * (1 if (i * 5 + lay) % 3 else 1.25)) * k * (1 - .45 * low); q, n0 = K.hit(WZ + V(0, 0, z0), o, .4); back = V(0, -.10, -1.); w = RS.uniform(.042, .058) * (.8 + .3 * k); s_ = RS.uniform(-.25, .25)
        C = [q - o * .010, q + o * L * .36 + back * L * .22, q + o * L * .72 + back * L * .66 + V(0, -.02, 0) * L * 4 * .3, q + o * L * (.92 + .1 * s_) + back * L * 1.12 + V(0, -.035, 0) + np.cross(o, V(0, 0, 1)) * s_ * L * .5]; petal(C, V(0, 0, .75) + o * .75, w, f'm{int(np.clip(8 - 5 * lay - RS.integers(0, 4), 0, 8))}', f'veil{int(((a / TAU) * 5 + .5) % 5)}', 'round', cup=.30, wave=.16, ph=i * 1.9, m=12, q=7, th=.0018)
# ---- the turn leaves a ribbon of moonlight in the air
th_ = np.linspace(D(205), D(500), 9); u9 = np.linspace(0, 1, 9); W1 = [V(np.sin(t) * lerp(.30, .60, u), lerp(.90, .16, u ** .85) + .05 * np.sin(t * 2), .02 + np.cos(t) * lerp(.34, .62, u)) for t, u in zip(th_, u9)]; WC = catmull(W1, 90); wu = np.linspace(0, 1, 90)
MB = [('veil5', 'chest', 20), ('veil6', 'spine', 45), ('veil7', 'hips', 72)]
for q, pr, i in MB: B(q, pr, WC[i])
wh = lambda t: hats([q for q, _, _ in MB], t, [0, .36, .68])
borrow(G_, 'fairy_01', 'stream2')
WW = PchipInterpolator([0, .10, .35, .65, .88, 1], [.010, .034, .062, .066, .040, .010])(wu); N0, S0 = stream2('beam', WC, WW, .5 * np.sin(wu * 7.5 + .6), wav=.14); a = wu * 13.; stream2('strand', WC + N0 * (WW * 1.15 * np.sin(a) * .8)[:, None] + S0 * (WW * 1.15 * np.cos(a))[:, None], .008 + .006 * np.sin(np.pi * wu), 0 * wu, n=3)
for j in range(24): u = (j + .5) / 24 * .92 + .04; i = int(u * 89); a = j * 2.4; o = WW[i] * (.2 + 1.3 * ((j * 7) % 11) / 11); sprite(WC[i] + S0[i] * o * np.cos(a) + N0[i] * (o * np.sin(a) * .8 + .02), (.013, .018, .015, .034, .016, .024)[j % 6], lambda t, u=u: wh(np.full_like(t, u)))
# ---- light opens under her toes
for n_, J in (('halof', FR), ('halob', BK)):
    K.pair(n_, 'fc' if J is FR else 'bc', J[3])
    for s in ((1,) if J is FR else ()): disc('ripple', J[3] * V(s, 0, 1) + V(0, -.012, .010), V(0, 1, 0), .120, [(n_ + ('R' if s > 0 else 'L'), np.ones(1))])
# ---- the breast: soft down, longer than she can keep tidy
for row, (k, L, w, nr, li) in enumerate(((.05, .100, .028, 8, .24), (.55, .110, .029, 8, .30), (1.05, .100, .027, 7, .36))):
    c = lerp(V(0, .604, .172), NK[0], k); T = unit(NK[0] - V(0, .604, .172))
    for i in range(nr): a = np.pi * (i + (.5 if row % 2 else 0.)) / (nr - (0 if row % 2 else 1)) * .98; u = V(0, -T[2], T[1]) * np.cos(a) + V(1, 0, 0) * np.sin(a); q, n0 = K.hit(c, u, .4); fr = .5 + .5 * np.cos(a); down(q, -T + V(.2 * np.sin(i * 2.3 + row), 0, 0), L * (.62 + .52 * fr), w * (.8 + .3 * fr), 'neck' if k > .5 else 'chest', li, bool(np.sin(a) > .06))
for sg, (y, z) in ((1, (.590, -.395)),): q, _ = K.hit(V(0, y, -.25), V(0, .25, -1.), .4); [down(q + V(dx, dy, .01), V(dx * 9, .55 + dy * 8, -1), .085, .024, 'hips', .75, abs(dx) > .001, m=9) for dx, dy in ((0, 0), (.016, -.012), (.012, .016))]
# ---- short soft fur on head, throat and breast; on the haunch the skin itself carries the evening
borrow(G_, 'fairy_01', 'eq', 'onskin'); KQ = K.dec[0]
K.pal('pu', ['#fbdfe8', '#fff0f3', '#fffbfa'], glow=(.34, .42))
def fur():
    HT = h(0, -.040, .262); hd_ = lambda P: np.linalg.norm(((P - K.hc) / H - V(0, .02, .06)) * V(1, 1, .72), axis=1) < .222; tp = lambda P: np.linalg.norm(P - HT, axis=1) / H; ex = lambda P: ((P - ep) @ KQ['u'] / KQ['z'], (P - ep) @ KQ['v'] / KQ['z']); fk_ = [h(*onskin(a, c)) for a, c in ((-.28, -1.04), (.13, -1.10), (.52, -1.02))]
    def keep(P, N):
        x, y = ex(P); q = (P - K.hc) / H; hh = hd_(P); moon = (np.hypot(q[:, 0], q[:, 1] - .120) < .042) & (q[:, 2] > .05); mouth = (np.abs(P[:, 1] - K.my(P)) < .007) & (q[:, 2] > .13); fr = np.min([np.linalg.norm(P - f, axis=1) for f in fk_], 0) < .009
        return ~(hh & (((np.hypot((x + .06) / .84, y / .70) < 1.) & (q[:, 2] > .02)) | moon | mouth | fr | (np.linalg.norm(q - V(0, -.026, .292), axis=1) < .036))) & (P[:, 1] > .062)
    SG = [('faR', FR[0], FR[1], .062), ('fbR', FR[1], FR[2], .046), ('fcR', FR[2], FR[3], .040), ('baR', BK[0], BK[1], .110), ('bbR', BK[1], BK[2], .062), ('bcR', BK[2], BK[3], .044)]
    def seg(P): dd = np.array([np.linalg.norm(P - (a + (c - a) * np.clip((P - a) @ (c - a) / ((c - a) @ (c - a)), 0, 1)[:, None]), axis=1) / r for _, a, c, r in SG]); w = dd.argmin(0); ok = (dd.min(0) < 1) & ~hd_(P) & ((w % 3 > 0) | ((np.abs(P[:, 0]) > .052) & (P[:, 1] < np.where(w == 0, .520, .600)))); return np.where(ok, w, -1)
    low = lambda P: (seg(P) >= 0) & (seg(P) % 3 > 0)      # below elbow and knee the fur is short
    def flow(P, N):
        q = (P - K.hc) / H; f = q - V(0, -.03, .27); f = f / (np.linalg.norm(f, axis=1, keepdims=True) + 1e-9) + V(0, -.20, 0) * smooth(.02, -.10, q[:, 1])[:, None] + V(0, .10, -.3) * smooth(.04, .12, q[:, 1])[:, None] + V(0, -.25, -.60) * smooth(.05, .11, np.abs(q[:, 0]))[:, None]; g_ = seg(P); sd = np.array([unit(c - a) for _, a, c, _ in SG])[np.maximum(g_, 0)] + V(0, 0, -.30); return np.where(hd_(P)[:, None], f, np.where((g_ >= 0)[:, None], sd, lerp(V(0, -.30, -1.), V(0, -1., -.45), smooth(-.02, .08, P[:, 2])[:, None])))
    def pal(P, N): q = (P - K.hc) / H; hh = hd_(P); s_ = np.where(hh, 5. * np.clip(.0 - q[:, 2], 0, 1) * smooth(.12, .02, q[:, 1]), .8 * smooth(.12, .0, P[:, 2])) + .25 * (noise3(P, 14., 2) - .5); return np.where(N[:, 1] < -.12, 'pu', np.array(['pw', 'pr', 'pl'])[np.searchsorted([.26, .60], s_)])
    pelt(K, (0, .03, -.46), (.26, 1.10, .66), keep, flow, lambda P, N: np.where(hd_(P), lerp(.009, .028, smooth(.03, .24, tp(P))), np.where(low(P), .022, lerp(.032, .038, smooth(-.02, .06, P[:, 2])))), lambda P, N: np.where(hd_(P), lerp(.0054, .0100, smooth(.03, .22, tp(P))), np.where(low(P), .0112, .0138)), lambda P, N: ['head' if hh else SG[g_][0] if g_ >= 0 else 'neck' if y > .665 and z > -.02 else 'chest' if z > -.03 else 'spine' if z > -.16 else 'hips' for hh, g_, y, z in zip(hd_(P), seg(P), P[:, 1], P[:, 2])], pal, lift=.09, width=.125, sway=.09, n0=420000)
fur()
# ---- the mushroom of the kit has found the best place
p, nq = K.hit(h(.0, .050, -.030), V(.50, .84, .34), .4); mushroom(p - nq * .004, nq * .8 + V(.10, .5, .1), .042, 'head', 1); sprite(p + nq * .06, .075, 'head', 'light')
for y, z, L, dy in ((-.052, .245, .23, .10), (-.066, .238, .20, -.16)): p, n_ = K.hit(h(0, y, z), V(1, 0, .25), .2); d = unit(V(1, dy, .10)); L *= H; K.hard2([p - d * .006, p + d * L * .4 + V(0, .016, 0), p + d * L * .8 + V(0, .006, -.03), p + d * L + V(0, .022, -.07)], [.0016, .0013, .0009, .0004], 'whisk', 'head', n=14, seg=5)
# ================================================================ painting: the sheets of the grown one, younger colours, a new moon
borrow(G_, 'fairy_01', 'put', 'axes', 'nz', 'spark', 'DUSK', 'THREE', 'R3', 'paint', 'extra', change={
    'paint': [("al = al * smooth(0, .03, t) * smooth(1., .90, t); c = R3(['#fff3d0'", "al = al * smooth(0, .34, t) * smooth(1., .50, t); c = R3(['#fff3d0'"), ("* smooth(0, .06, t) * smooth(1., .92, t); c = R3(['#ffdf98'", "* smooth(0, .34, t) * smooth(1., .50, t); c = R3(['#ffdf98'"), ("e = mix(e, hexc('#ffcf6e') * .95, cr)", "e = mix(e, hexc('#ffcf6e') * .95, cr); ly = ry - .006 + 3.2 * rx ** 2; lm = smooth(1.16, 1.06, r) * smooth(-.0015, .0015, ly); c = mix(c, hexc('#e59fd0'), lm); e = mix(e, hexc('#e59fd0') * .20, lm); la = smooth(1.16, 1.06, r) * np.exp(-(ly / .0032) ** 2); c = mix(c, hexc('#54327f'), la * .9); e = e * (1 - la)[..., None]"), ("['#fff2f4', '#ffd0df', '#f3a6cf', '#cf88cb', '#a169ba', '#7c50a4', '#633d8e', '#6d4598', '#b98ad0']", "['#fff4f4', '#ffdbe4', '#fbbad5', '#ec9fcf', '#d08ace', '#b57ac6', '#a06cba', '#a873c0', '#d3a6de']"), ("put(N_, Ne, 'moon', c * .55, 1, c * .62)", "lit = smooth(.16, .52, (q @ unit(V(-.86, .34, .16))).reshape(t.shape))[..., None]; dk = hexc('#a98acd'); put(N_, Ne, 'moon', mix(dk * np.ones_like(c), c, lit[..., 0]) * .55, 1, c * .85 * lit + dk * .26 * (1 - lit))")],
    'extra': [("('night', 'door', 'veil', 'glow')", "('night', 'veil', 'glow')")]})
K.extra = [extra]; _wg = kit_.write_glb
borrow(G_, 'fairy_01', 'write_glb'); kit_.write_glb = write_glb
# ================================================================ the coat: pearl, and on the haunch the first evening of her life
def m_dusk(A, N, q, P):
    s = np.clip((.02 - A[:, 2]) / .50 + .16 * (noise3(P, 3.4, 4) - .5) + .3 * (A[:, 1] - .56), 0, 1) * smooth(.10, .38, A[:, 1]) * smooth(.75, .63, A[:, 1]); s = np.maximum(s * 1.0, .34 * smooth(.16, .03, A[:, 1])); cb = smooth(.52, .70, noise3(P * V(1, 3.4, .9), 4.0, 4)) * smooth(.30, .5, s); c = ramp(['#fffbfb', '#fdf1f5', '#fbdfea', '#f6cbe1', '#e9b0d8', '#d093cd', '#b27cc6', '#9466b4'], s); return np.ones(len(A)), mix(c, hexc('#ffc3d6'), cb * .5), .05 + .10 * smooth(.35, .7, s)
borrow(G_, 'fairy_01', 'skinpt'); S3 = [(V(*skinpt(.570, -.235)), .062)]
borrow(G_, 'fairy_01', 'm_night', 'm_chin', 'm_moonlit', 'moonmark', 'LIP', 'LT', 'm_lip', change={'m_chin': [('smooth(.98, 1.08, A[:, 1])', 'smooth(.62, .70, A[:, 1])')], 'm_moonlit': [('smooth(1.0, .34, r)', 'smooth(.80, .28, r)')]})
K.coat('#fdf4f8', '#fffafc', '#fffdfd', 'fur', .028, .40, tone=.04, gap=.08, nose=None, mouthc='#f3e2ec', marks=[
    m_dusk, m_chin, m_night, m_moonlit, moonmark,
    K.m_dots('#ffcf6e', [onskin(-.28, -1.04), onskin(.13, -1.10), onskin(.52, -1.02)], [.0040, .0052, .0040], .7, head=True),
    K.m_head('#f08fb4', (0, -.022, .296), (.0205, .0130, .020), .12), K.m_line('#c98ab0', [(0, -.040, .300), (0, -.056, .299), (0, -.069, .296)], .0030, head=True, taper=False)])
# ================================================================ the pose: middle of the turn. One hind leg has overtaken her, one forepaw looks for the ground, the ears come later
borrow(G_, 'fairy_01', 'euler', 'euler_m', 'turn', 'aim', 'plant')
K.pose = dict(chest=[0, 0, 0], neck=[D(-4), D(8), D(5)], neck1=[0, D(8), D(4)], head=[D(5), D(12), D(-15)], eaaR=[D(-6), .05, D(-6)], eabR=[D(-6), 0, D(-6)], eacR=[D(-14), 0, D(-10)], eadR=[D(-20), 0, D(-8)], eaaL=[D(4), .10, D(16)], eabL=[D(10), .10, D(46)], eacL=[D(12), 0, D(42)], eadL=[D(8), 0, D(18)], orb0=[0, 0, D(14)])
plant('f', FR, .020, 1); aim('f', FR, [(.16, -.66, .74), (.42, -.88, .24), (.34, -.90, .26)], -1); plant('b', BK, .060, -1); aim('b', BK, [(.30, -.86, .10), (.24, -.46, -.86), (.20, -.62, -.76)], 1)
for n_, s_ in (('f', 'R'), ('f', 'L'), ('b', 'R'), ('b', 'L')):
    G = np.eye(3)
    for q in 'abc': G = euler_m(K.pose[f'{n_}{q}{s_}']) @ G
    K.pose[f'halo{n_}{s_}'] = euler(G.T)
from wonder import wonder
wonder(K, trace='blossoms', power='orb0', reach=.18)
K.save(tris=38000)
