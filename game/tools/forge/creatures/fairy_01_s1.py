"""FAIRY 1, stage 1. LAPELIN, the kit that trips on its ears.
ONE IDEA: the ears have grown first. One tries to stand like a wing, the other trails in the grass, and his paw is already on it.
CLEAR MARK of the family: the eye of the moth on each ear. In Lapelin it is still a thin new moon lying on its side, in Lapelisse it is half open, in Lapelune it is awake, three gold freckles under each eye, the crescent on the brow.
Power: one small glowing mushroom that follows him about and lights the grass; in the fur of his chest sits a closed bud of light with one petal stuck to it, the first of a gown.
SHAPE MOTIF: the round, and the crescent. COLOUR: warm white, rose inside the ears, a breath of lilac at the tips."""
import os; os.environ['STAGE'] = '1'
import sys, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from fairykit import borrow, pelt, gleam
from eyes import alive
TAU = 2 * np.pi; D = np.radians; G_ = globals()
borrow(G_, 'fairy_01', 'Moon', 'hx', 'rgb_')
K = Moon('fairy_01_s1'); b = K.b; B = b.bone
K.pal('fur', ['#fbf6fb', '#fdfafd', '#ffffff']); K.pal('claw', ['#e8b4c8', '#f6dce6']); K.pal('whisk', ['#ffffff', '#efe2f0']); K.pal('stem', ['#efdcec', '#fff8ee'], glow=(.10, .35)); K.pal('cap', ['#ffd27a', '#ffe2a0', '#fff6e8', '#f6b9d2', '#e58ab8', '#c56aae'], glow=(1.0, .34)); K.pal('wart', ['#fffaf2'], glow=.35)
[K.pal(q_, c_p, glow=(.11, .17)) for q_, c_p in (('pw', ['#ecd2e0', '#fbeef4', '#ffffff']), ('pr', ['#ecbdd6', '#f9dbe9', '#fff4f9']), ('pl', ['#cf9cd8', '#ecc6e8', '#fbeaf6']))]; K.pal('bud', ['#ffb3c0', '#ffd9a8', '#fff0c4', '#fffdf0'], glow=(.55, .95)); K.pal('petal1', ['#e88ab8', '#f9bcd6', '#fff0f6'], rib='#e87fb0', rimw=.08, rim='#ffffff', glow=(.22, .30)); K.pal('blade', ['#8d5cba', '#c98ad0', '#f6b9d2'], glow=(.0, .3))
# ================================================================ the body: a round loaf on four short paws, hind feet far too long
K.S, K.L, K.H = .24, .14, 1.0; H = K.H; h = K.h; K.alive = .05; K.shade = (.95, .88, .97); HC = K.hc = V(0, .385, .160)
NB = V(0, .265, .075); K.nb = NB; K.nk = [NB]; PH = V(0, .195, -.115)
B('root', None, [0, 0, 0]); B('hips', 'root', PH); B('spine', 'hips', [0, .205, -.035]); B('chest', 'spine', [0, .205, .045]); B('neck', 'chest', NB); B('head', 'neck', h(0, -.09, -.07)); B('jaw', 'head', h(0, -.09, .02)); B('tail0', 'hips', V(0, .235, -.225))
b.ell('hips', [0, .192, -.120], [.128, .134, .136], .06, rot(-8)); b.cap('spine', [0, .205, -.07], [0, .215, .03], .118, .108, .08); b.ell('chest', [0, .208, .060], [.100, .112, .098], .06, rot(-14)); b.ell('chest', [0, .222, .108], [.070, .078, .058], .06); b.cap('neck', [0, .262, .070], h(0, -.05, -.050), .084, .082, .07)
b.ell('tail0', [0, .262, -.276], [.050, .052, .050], .014)
FR = [V(.056, .172, .085), V(.068, .108, .060), V(.064, .056, .086), V(.064, .022, .118)]; BK = [V(.080, .168, -.118), V(.116, .118, -.066), V(.100, .044, -.160), V(.106, .022, -.040)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.cap('faR', FR[0], FR[1], .040, .031, .04); b.cap('fbR', FR[1], FR[2], .030, .0255, .02); b.ell('fcR', FR[3] + V(0, .003, -.012), [.0275, .0225, .038], .016)
b.ell('baR', lerp(BK[0], BK[1], .45), [.054, .078, .080], .05, rot(20)); b.cap('bbR', BK[1], BK[2], .034, .026, .03); b.cap('bcR', BK[2] + V(0, -.012, -.004), BK[3] + V(0, .002, 0), .0265, .0245, .016)
for J_, bn_, w in ((FR[3] + V(0, .002, .020), 'fcR', .0115), (BK[3] + V(0, .002, .018), 'bcR', .0110)):      # three soft toes
    for g in (-1, 0, 1): b.ell(bn_, J_ + V(g * .0145, -.002 - .002 * abs(g), -.004 * abs(g)), [w, .0125, .016], .007)
K.claws = []; K.nos = []
# ================================================================ the head: nearly as big as the body, high round brow, the face set low
c_, e_ = K._c, K._e; K.nz = .25
e_('head', (0, .046, -.028), (.158, .152, .162), .06); e_('head', (0, .072, .060), (.120, .096, .104), .07); c_('head', (0, .004, .100), (0, -.036, .176), .078, .048, .06); e_('head', (.084, -.044, .044), (.086, .080, .092), .06)
e_('head', (.0205, -.060, .184), (.030, .028, .033), .022); e_('head', (0, -.032, .2135), (.0165, .0120, .0120), .009); e_('jaw', (0, -.094, .098), (.044, .030, .076), .045); e_('jaw', (0, -.088, .158), (.023, .019, .034), .024)
EA, EL, ET_ = (.098, .012, .114), (.70, .03, .71), 2; ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); eu, ev = eu * np.cos(D(ET_)) + ev * np.sin(D(ET_)), ev * np.cos(D(ET_)) - eu * np.sin(D(ET_)); ER_ = np.stack([eu, ev, ed], 1)
ep = K.drop(b.arrays(), [h(*EA)], ed)[0]; b.ell('head', ep + (ed * .036 + ev * .004) * H, V(.096, .090, .028) * H, .038 * H, ER_, -1); b.ell('head', ep - ed * .0640 * H, V(.0925, .0880, .0640) * H, .007 * H, ER_)
b.cut('head', h(0, -.060, .222), np.array([.0018, .013, .012]) * H, .007 * H); b.cut('head', h(.0120, -.034, .222), np.array([.0046, .0020, .006]) * H, .003 * H, rot(0, 24, -34)); K.my = lambda P: K.hc[1] + (-.086 + .006 * np.clip((K.hc[2] + .19 * K.H - P[:, 2]) / (.07 * K.H), 0, 2) ** 2) * K.H
EYES['lune'] = [(-.77, -.14), (-.65, .34), (-.20, .66), (.30, .67), (.72, .36), (.79, -.10), (.53, -.55), (.02, -.71), (-.50, -.57)]; EYES['big'] = EYES['lune']
K.look('lune', at=EA, look=EL, size=.0790, top='#1b0d4a', low='#e48ad0', tilt=ET_, lid=0, iris=(.02, -.01, .60), lash='#24162e')
borrow(G_, 'fairy_01', 'moon_eye', 'lid', change={'moon_eye': [("    for hx_, hy_, a_, b_ in ((-.105, .195, .105, .090), (.20, -.105, .042, .036)):", "    for hx_, hy_, a_, b_ in ():"), ('/ .50; halo', '/ .66; halo'), ('/ .405; p', '/ .56; p'), ("['#ffc2d8', '#e09ad8', '#a56cc4', '#5f3a92', '#38205f']", "['#7a4a94', '#5a3680', '#3c2466', '#2a184c', '#22123e']"), ("hexc('#32184f'), c.shape", "hexc('#24162e'), c.shape"), ('up = .030 + .070 * smooth(-.10, .34, y) + .040 * smooth(.35, 1.05, x) * smooth(-.1, .3, y)', 'up = .030 + .030 * smooth(-.05, .40, y)')]})
hero_.eye_paint = lambda x, y, shape, **k: (lambda q: gleam(*alive(q[0], q[1], x, y, iris=(.03, .0, .66), pupil=(.84, .86), calm=1, glint=0), x, y, size=(.100, .125), k=.74))(moon_eye(x, y, shape, **k))
lid((0, 1, 2, 3, 4), .10, .0046, -.0010, .010)
# ================================================================ the ears: up, over, and all the way down to the grass
EPS = dict(R=[(.066, .132, -.075), (.094, .206, -.100), (.124, .300, -.122), (.156, .392, -.130), (.192, .478, -.124), (.232, .556, -.106), (.276, .622, -.078)], L=[(-.066, .132, -.075), (-.096, .206, -.098), (-.160, .232, -.066), (-.220, .176, -.006), (-.246, .062, .046), (-.240, -.056, .094), (-.222, -.164, .142), (-.206, -.246, .196), (-.200, -.300, .270)])
ECS = {q: catmull([h(*p) for p in P], 41) for q, P in EPS.items()}; et = np.linspace(0, 1, 41); EW = PchipInterpolator([0, .07, .20, .38, .54, .68, .80, .90, .96, .99, 1], [.020, .026, .040, .056, .068, .073, .066, .049, .030, .013, .003])
ENS, ESS = {}, {}
for q, n0_ in (('R', V(.55, .10, .83)), ('L', V(.25, .35, 1.))): T_ = unit3(np.gradient(ECS[q], axis=0)); N_ = unit3(n0_ - T_ * (T_ @ n0_)[:, None]); S_ = np.cross(T_, N_); ENS[q], ESS[q] = N_, S_ * np.sign(S_[20, 0])
EC, EN = ECS['R'], ENS['R']
for q in 'RL':
    par = 'head'
    for i in range(4): B('ea' + 'abcd'[i] + q, par, ECS[q][i * 10]); par = 'ea' + 'abcd'[i] + q
for i in range(3): b.cap('eaaR', EC[i] - EN[i] * .014, EC[i + 1] - EN[i + 1] * .014, .029 - .006 * i, .023 - .006 * i, .030 if i == 0 else .010)
K.freeze()
borrow(G_, 'fairy_01', 'grid', 'PW', 'petal', 'lathe', 'mushroom')
SHEETS = []; BL = ('glow',); CAM = V(.74, .10, .67)
RECT = dict(earin=('night', 0, 0, 512, 1024), earout=('night', 512, 0, 1024, 1024), light=('glow', 0, 0, 512, 512), ground=('glow', 512, 0, 1024, 512), down=('glow', 0, 512, 128, 896), downb=('glow', 128, 512, 256, 896), spark=('glow', 256, 512, 512, 768))
borrow(G_, 'fairy_01', 'sheet', 'hats', 'disc', 'sprite', 'down', change={'down': [("lift_, mirror, m=13, n=5)", "lift_, mirror, m=13, n=5, name='down')"), ("sheet('down', P", "sheet(name, P")]})
m, n = 41, 13; T_ = np.tile(et[:, None], (1, n)); X_ = np.tile(np.linspace(-1, 1, n)[None], (m, 1)); cu = np.interp(et, [0, .10, .22, .45, .75, 1], [.80, .72, .50, .30, .20, .10])[:, None]; hem = 1 + .05 * np.sin(T_ * 26) * smooth(.30, .5, T_) * smooth(.95, .85, T_); wv = EW(et)[:, None] * H
for q in 'RL':
    EC, EN, ES = ECS[q], ENS[q], ESS[q]; PE = EC[:, None] + ES[:, None] * (wv * X_ * hem)[..., None] + EN[:, None] * (wv * cu * np.abs(X_) ** 1.8 - .006 + .010 * np.sin(T_ * 15 + X_ * 1.8) * smooth(.3, .6, T_) * np.abs(X_))[..., None]; NE_ = unit3(np.cross(np.gradient(PE, axis=0), np.gradient(PE, axis=1))); NE_ = NE_ * np.sign((NE_[20] @ EN[20]).mean()); th = (.0060 * (1 - np.abs(X_) ** 4))[..., None]; we = hats([f'ea{k}{q}' for k in 'abcd'], T_, [0, .25, .50, .75])
    sheet('earin', PE + NE_ * th, NE_, T_, X_ * .5 + .5, we); sheet('earout', PE - NE_ * th, -NE_, T_, X_ * .5 + .5, we)
# ---- a closed bud of light sits in the fur of his chest, one petal has stuck to it
p, n_ = K.hit(V(0, .215, .06), V(.50, .02, 1.), .4); pd = unit(V(.10, 1., .0) - n_ * (V(.10, 1., .0) @ n_)); ps = np.cross(pd, n_); p = p + n_ * .006
p = p + n_ * .006; K.hard2([p - pd * .036, p - pd * .022 + n_ * .003, p + n_ * .006, p + pd * .026 + n_ * .004, p + pd * .054], [.0050, .0170, .0205, .0110, .0008], 'bud', 'chest', mirror=False, n=18, seg=14)
petal([p - pd * .040 - ps * .006 + n_ * .004, p - pd * .020 - ps * .020 + n_ * .018, p + pd * .004 - ps * .030 + n_ * .018, p + pd * .026 - ps * .040 + n_ * .012], n_ - ps * .7, .019, 'petal1', 'chest', 'round', cup=.40, m=12, q=7, th=.0016); sprite(p + n_ * .030, .105, 'chest', 'light')
borrow(G_, 'fairy_01', 'eq', 'onskin')
# ---- the mushroom that follows him about: his light
MP = V(.290, .020, -.262); B('orb0', 'root', MP); mushroom(MP, V(-.16, 1, .14), .082, 'orb0', 1); sprite(MP + V(0, .100, 0), .185, 'orb0', 'light')
for j, (x, y, z, r) in enumerate(((.35, .19, -.24, .022), (.24, .23, -.26, .016), (.31, .27, -.29, .012))): sprite(V(x, y, z), r, 'orb0')
KQ = K.dec[0]
K.pal('pu', ['#fbdfe8', '#fff0f3', '#fffbfa'], glow=(.34, .42))
def fur():
    HT = h(0, -.044, .190); hd_ = lambda P: np.linalg.norm(((P - K.hc) / H - V(0, .02, .03)) * V(1, 1, .80), axis=1) < .212; tp = lambda P: np.linalg.norm(P - HT, axis=1) / H; ex = lambda P: ((P - ep) @ KQ['u'] / KQ['z'], (P - ep) @ KQ['v'] / KQ['z'])
    fk_ = [h(*onskin(a, c)) for a, c in ((-.26, -1.14), (.14, -1.18), (.52, -1.10))]
    arm = lambda P: (lambda a, c: np.linalg.norm(P - (a + (c - a) * np.clip((P - a) @ (c - a) / ((c - a) @ (c - a)), 0, 1)[:, None]), axis=1))(lerp(FR[0], FR[1], .55), FR[2])
    def keep(P, N):
        x, y = ex(P); q = (P - K.hc) / H; hh = hd_(P); moon = (np.hypot(q[:, 0], q[:, 1] - .120) < .042) & (q[:, 2] > .05); mouth = (np.abs(P[:, 1] - K.my(P)) < .007) & (q[:, 2] > .10); fr = np.min([np.linalg.norm(P - f, axis=1) for f in fk_], 0) < .009
        return ~(hh & (((np.hypot((x + .06) / .92, y / .80) < 1.) & (q[:, 2] > -.02)) | moon | mouth | fr | (np.linalg.norm(q - V(0, -.034, .216), axis=1) < .030))) & (P[:, 1] > .030) & ((arm(P) > .042) | ((arm(P) < .0345) & (np.abs(P[:, 0]) > .040) & (P[:, 1] < .135))) & ~((P[:, 1] < .085) & (P[:, 2] > -.02) & (np.abs(P[:, 0]) < .034))
    LS = [(FR[1], FR[2]), (FR[2], FR[3]), (BK[1], BK[2]), (BK[2] + V(0, -.012, 0), BK[3])]; LD = np.array([unit(c - a) for a, c in LS]); LB = ['fbR', 'fcR', 'bbR', 'bcR']
    def limb(P): dd = np.array([np.linalg.norm(P - (a + (c - a) * np.clip((P - a) @ (c - a) / ((c - a) @ (c - a)), 0, 1)[:, None]), axis=1) for a, c in LS]) / np.array([.034, .032, .036, .034])[:, None]; return np.where(((dd.min(0) < 1) | (P[:, 1] < .045)) & (P[:, 1] < np.where(dd.argmin(0) < 2, .120, .110)), dd.argmin(0), -1)
    def flow(P, N):
        q = (P - K.hc) / H; f = q - V(0, -.03, .20); f = f / (np.linalg.norm(f, axis=1, keepdims=True) + 1e-9) + V(0, -.20, 0) * smooth(.02, -.10, q[:, 1])[:, None] + V(0, .10, -.3) * smooth(.04, .12, q[:, 1])[:, None] + V(0, -.25, -.60) * smooth(.05, .11, np.abs(q[:, 0]))[:, None]; tl = np.linalg.norm(P - V(0, .262, -.276), axis=1) < .062; lg = limb(P); return np.where(hd_(P)[:, None], f, np.where(tl[:, None], P - V(0, .235, -.215), np.where((lg >= 0)[:, None], LD[np.maximum(lg, 0)] + V(0, -.15, -.20), V(0, -.55, -1.) * np.ones((len(P), 1)))))
    def bone(P, N):
        J = [('faR', FR[0], FR[1]), ('fbR', FR[1], FR[2]), ('baR', BK[0], BK[1]), ('bbR', BK[1], BK[2])]; dd = np.array([np.linalg.norm(P - (lambda t: a + (c - a) * t[:, None])(np.clip((P - a) @ (c - a) / ((c - a) @ (c - a)), 0, 1)), axis=1) for _, a, c in J]); w = dd.argmin(0); near = dd.min(0) < np.array([.036, .034, .075, .036])[w]
        return ['head' if hh else 'tail0' if tl else LB[g_] if g_ >= 0 else J[i][0] if n_ else 'chest' if z > -.01 else 'hips' for hh, tl, g_, i, n_, z in zip(hd_(P), np.linalg.norm(P - V(0, .262, -.276), axis=1) < .062, limb(P), w, near, P[:, 2])]
    def pal(P, N):
        q = (P - K.hc) / H; hh = hd_(P); s_ = np.where(hh, 6. * np.clip(-.01 - q[:, 2], 0, 1) * smooth(.12, .02, q[:, 1]), .45 * smooth(-.04, -.22, P[:, 2]) + .55 * smooth(.14, .06, P[:, 1])) + .25 * (noise3(P, 14., 2) - .5); return np.where(N[:, 1] < -.04, 'pu', np.array(['pw', 'pr', 'pl'])[np.searchsorted([.26, .60], s_)])
    pelt(K, (0, .02, -.32), (.24, .60, .40), keep, flow, lambda P, N: np.where(hd_(P), lerp(.009, .026, smooth(.03, .20, tp(P))), np.where(limb(P) >= 0, .015, .034)), lambda P, N: np.where(hd_(P), lerp(.0052, .0094, smooth(.03, .18, tp(P))), np.where(limb(P) >= 0, .0080, .0112)), bone, pal, lift=lambda P, N: np.where(np.linalg.norm(P - V(0, .262, -.276), axis=1) < .062, .55, np.where(hd_(P), .09, .15)), width=.125, sway=.13, n0=190000)
# ---- fluff: breast, cheeks, crown and rump. Every lock follows the skin
def coatof(c, d, T, L, w, bone, li, name='down'): q, _ = K.hit(c, unit(V(*d)), .5); down(q, V(*T), L, w, bone, li, abs(q[0]) > .012, m=9, name=name)
for y, z, L, dy in ((-.058, .180, .17, -.12), (-.070, .174, .15, -.36)): p, nn = K.hit(h(0, y, z), V(1, 0, .25), .2); d = unit(V(1, dy, .10)); L *= H; K.hard2([p - d * .006, p + d * L * .4 + V(0, .012, 0), p + d * L * .8 + V(0, .004, -.02), p + d * L + V(0, .014, -.05)], [.0013, .0011, .0008, .0003], 'whisk', 'head', n=12, seg=5)
# ================================================================ painting
borrow(G_, 'fairy_01', 'axes', 'nz', 'spark', 'R3')
def paint():
    M = {q: (np.zeros((1024, 1024, 4)), np.zeros((1024, 1024, 3))) for q in ('night', 'glow')}
    def put(name, c, a, e): mat, x0, y0, x1, y1 = RECT[name]; M[mat][0][y0:y1, x0:x1, :3] = c; M[mat][0][y0:y1, x0:x1, 3] = a; M[mat][1][y0:y1, x0:x1] = e
    # inside of the ear: rose, a few soft veins, and near the tip a thin new moon, lying on its side
    t, x = axes('earin'); ax = np.abs(x); cl = nz(t, x, 7, 1.3, 1); c = R3(['#fff4f4', '#ffdbe4', '#fbbfd6', '#f3a9d0', '#e39ad2', '#cf98dc'], t + .12 * (cl - .5)); c = c * (.92 + .16 * cl)[..., None]; fan = t * 5.5 - ax ** 1.35 * (1.3 + .6 * t); ve = np.abs((fan % 1) - .5) * 2; l = np.clip(smooth(.90, 1., ve) * smooth(.05, .22, ax) * smooth(.90, .70, ax) * smooth(.12, .24, t) * .40 + np.exp(-(x / .035) ** 2) * smooth(.92, .6, t) * .45, 0, 1); c = mix(c, hexc('#fff2f6'), l)
    ry, rx = (t - .66) * .66, x * EW(t); r = np.hypot(rx, ry) / .030; r2 = np.hypot(rx - .0150, ry + .0085) / .0275; ring_ = np.exp(-((r - 1.42) / .30) ** 2); c = mix(c, hexc('#b878c8'), .55 * ring_); cr = smooth(1.03, .97, r) * smooth(.97, 1.03, r2); c = mix(c, hexc('#ffe6a4'), cr); mk = cr
    hm = smooth(.80, .95, ax + .012 * (nz(t, x, 60, 5, 6, 2) - .5)); c = mix(c, hexc('#fffafc'), hm); put('earin', c, 1, c * (.13 * smooth(.1, .5, t) + .10 * hm + .45 * mk)[..., None])
    t, x = axes('earout'); ax = np.abs(x); f = nz(t, x, 16, 14, 4, 3); c = R3(['#fdf8fb', '#fffafc', '#fdeef5', '#f3d2ea', '#d9aee0'], t * .92 + .10 * (f - .5)); c = c * (.95 + .09 * f)[..., None]; put('earout', c, 1, c * .15)
    t, x = axes('light'); r = np.hypot(x, 2 * t - 1); g = .50 * np.exp(-(r / .22) ** 2) + .30 * np.exp(-(r / .50) ** 2); c = R3(['#fff6d8', '#ffdf9c', '#ffc3b0', '#f0a6d8'], r * 1.4); put('light', c, np.clip(g, 0, 1) * smooth(1., .7, r), c * .9)
    t, x = axes('ground'); r = np.hypot(x, 2 * t - 1); w = nz(t, x, 9, 4.5, 21, 4); al = (.62 * np.exp(-(r / .34) ** 2) + .30 * np.exp(-((r - .70 - .03 * (w - .5)) / .045) ** 2) * (.4 + .9 * w)); c = R3(['#fff0c4', '#ffd8a0', '#f9b8c8', '#dfa8e4'], r * 1.1); put('ground', c, np.clip(al, 0, 1) * smooth(1., .88, r), c * .85)
    t, x = axes('spark'); g = np.maximum(spark(x, 2 * t - 1, .62), .30 * np.exp(-(np.hypot(x, 2 * t - 1) / .30) ** 2)); c = mix(np.tile(hexc('#ffd98a'), (*t.shape, 1)), hexc('#fffdf0'), smooth(.25, .7, g)); put('spark', c, g * smooth(1., .85, np.hypot(x, 2 * t - 1)), c)
    for name, cs in (('down', ['#fdf6fa', '#fffafc', '#fffcfe', '#ffffff']), ('downb', ['#fff6fa', '#fdeaf4', '#f3d0ea', '#dcb0e2'])): t, x = axes(name); ax = np.abs(x); sl = nz(t, x, 2.2, 6.5, 41, 3); c = R3(cs, t) * (.95 + .08 * sl)[..., None]; al = smooth(1., .35, ax) * smooth(.02, .42, t) * smooth(1., .66, t) * (.70 + .6 * (sl - .5) * smooth(.3, .8, t) * 2); put(name, c, np.clip(al, 0, 1) * .95, c * .10)
    U8 = lambda a: (srgb(np.clip(a, 0, 1)) * 255 + .5).astype(np.uint8); return dict(night=(Image.fromarray(U8(M['night'][0][..., :3])), Image.fromarray(U8(M['night'][1]))), glow=(Image.fromarray(np.dstack([U8(M['glow'][0][..., :3]), (np.clip(M['glow'][0][..., 3], 0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), Image.fromarray(U8(M['glow'][1]))))
borrow(G_, 'fairy_01', 'extra', change={'extra': [("('night', 'door', 'veil', 'glow')", "('night', 'glow')"), ("double=mat != 'door'", 'double=True')]})
K.extra = [extra]; _wg = kit_.write_glb
borrow(G_, 'fairy_01', 'write_glb'); kit_.write_glb = write_glb
# ================================================================ the coat: warm white. Rose where the skin shines through, lilac only at paws and tail
def m_soft(A, N, q, P): s = np.clip(.20 * (noise3(P, 6., 3) - .5) + .55 * smooth(-.10, -.24, A[:, 2]) + .35 * smooth(.10, .02, A[:, 1]), 0, 1); return np.ones(len(A)), ramp(['#fffcfb', '#fef4f7', '#fbe2ee', '#ecc6e6'], s), .05
def m_glowside(A, N, q, P): d = MP + V(0, .10, 0) - P; r = np.linalg.norm(d, axis=1); return smooth(.42, .08, r) * np.clip((N * d).sum(1) / r + .1, 0, 1) * .8, '#ffe0a8', .30      # the lamp of the mushroom on his fur
def moonmark(A, N, q, P): d1, d2 = np.hypot(q[:, 0], q[:, 1] - .126), np.hypot(q[:, 0], q[:, 1] - .139); return smooth(.0250, .0228, d1) * smooth(.0215, .0235, d2) * (q[:, 2] > .05) * .85, '#ffce7a', .45
LIP = [tuple((K.hit(h(0, np.interp(a, [0, 25, 55, 80, 100], [-.078, -.086, -.086, -.077, -.062]), .13), V(np.sin(D(a)), 0, np.cos(D(a))), .4)[0] - K.hc) / H) for a in range(1, 98, 8)]; LT = cKDTree(catmull(LIP, 300))
borrow(G_, 'fairy_01', 'm_lip'); fur()
K.coat('#fdf6f9', '#fffbfc', '#fffefe', 'fur', .026, .46, tone=.035, gap=.07, nose=None, mouthc='#f6dfe8', marks=[
    m_soft, m_glowside, moonmark,
    K.m_dots('#ffcf6e', [onskin(-.26, -1.14), onskin(.14, -1.18), onskin(.52, -1.10)], [.0036, .0046, .0036], .6, head=True),
    K.m_head('#f59abb', (0, -.030, .2235), (.0165, .0110, .017), .12), K.m_line('#d397b4', [(0, -.044, .2260), (0, -.058, .2250), (0, -.070, .2220)], .0026, head=True, taper=False)])
# ================================================================ the pose: he looks up, very pleased, and does not see that his paw is already on his own ear
borrow(G_, 'fairy_01', 'euler', 'euler_m', 'turn', 'aim', 'plant')
K.pose = dict(neck=[D(4), .10, 0], head=[D(-4), .26, D(9)], tail0=[D(-10), 0, 0], eacR=[0, 0, D(-6)], eadR=[0, 0, D(-10)], orb0=[0, 0, D(6)])
aim('f', FR, [(-.62, -.60, .52), (-.52, -.46, .72), (-.40, -.36, .84)], -1); plant('f', FR, -.014, 1); plant('b', BK, .010, 1); plant('b', BK, -.022, -1)
def lay(s_, y0=.016):
    """Turns the second joint of an ear until its lowest place just lies on the ground."""
    ch = ['neck', 'head'] + [f'ea{q}{s_}' for q in 'abcd']; hd = {q[0]: np.array(q[2], float) for q in b.bones}; W_ = hats([f'ea{q}{s_}' for q in 'abcd'], et, [0, .25, .50, .75]); C0 = ECS[s_]; best = None
    for r in np.linspace(-70, 70, 141):
        K.pose[f'eab{s_}'] = [0, 0, D(r)]; M = np.eye(4); P = np.zeros((41, 3)); w = dict(W_)
        for q in ch:
            p = (M @ np.r_[hd[q], 1])[:3]; R = np.eye(4); R[:3, :3] = euler_m(K.pose.get(q, [0, 0, 0])); R[:3, 3] = p - R[:3, :3] @ p; M = R @ M
            if q in w: P += np.ravel(w[q])[:, None] * (np.c_[C0, np.ones(41)] @ M.T)[:, :3]
        e = abs(P[:, 1].min() - y0) + .0002 * abs(r); best = min(best or (9, 0), (e, r))
    K.pose[f'eab{s_}'] = [0, 0, D(best[1])]; print('ear', s_, best)
lay('L')
from fairykit import follow; follow(K)      # the fur bends with the skin
from wonder import wonder
wonder(K, trace='blossoms', power='orb0', reach=.10)
K.save(tris=30000)
