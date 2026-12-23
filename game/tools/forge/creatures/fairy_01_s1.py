"""FAIRY 1, stage 1. LAPELIN, the kit that trips on its ears.
ONE IDEA: the ears are already as long as they will ever be, the rest has not heard of it yet. It is just about to step on one.
CLEAR MARK of the family: the moth-wing ears with the young moon on them (here still a closed eye, a thin line), three gold freckles under each eye, the crescent on the brow.
Power: one small glowing mushroom that follows him about and lights the grass; one petal has stuck to his chest, the first of a gown.
SHAPE MOTIF: the round, and the crescent. COLOUR: warm white, rose inside the ears, a breath of lilac at the tips."""
import os; os.environ['STAGE'] = '1'
import sys, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from fairykit import borrow
from eyes import alive
TAU = 2 * np.pi; D = np.radians; G_ = globals()
borrow(G_, 'fairy_01', 'Moon', 'hx', 'rgb_')
K = Moon('fairy_01_s1'); b = K.b; B = b.bone
K.pal('fur', ['#fbf6fb', '#fdfafd', '#ffffff']); K.pal('claw', ['#e8b4c8', '#f6dce6']); K.pal('whisk', ['#ffffff', '#efe2f0']); K.pal('stem', ['#efdcec', '#fff8ee'], glow=(.10, .35)); K.pal('cap', ['#ffd27a', '#ffe2a0', '#fff6e8', '#f6b9d2', '#e58ab8', '#c56aae'], glow=(1.0, .34)); K.pal('wart', ['#fffaf2'], glow=.35)
K.pal('petal1', ['#e88ab8', '#f9bcd6', '#fff0f6'], rib='#e87fb0', rimw=.08, rim='#ffffff', glow=(.10, .14)); K.pal('blade', ['#8d5cba', '#c98ad0', '#f6b9d2'], glow=(.0, .3))
# ================================================================ the body: a round loaf on four short paws, hind feet far too long
K.S, K.L, K.H = .24, .14, 1.0; H = K.H; h = K.h; K.alive = .05; K.shade = (.95, .88, .97); HC = K.hc = V(0, .405, .165)
NB = V(0, .275, .075); K.nb = NB; K.nk = [NB]; PH = V(0, .195, -.115)
B('root', None, [0, 0, 0]); B('hips', 'root', PH); B('spine', 'hips', [0, .205, -.035]); B('chest', 'spine', [0, .205, .045]); B('neck', 'chest', NB); B('head', 'neck', h(0, -.09, -.07)); B('jaw', 'head', h(0, -.09, .02)); B('tail0', 'hips', V(0, .235, -.225))
b.ell('hips', [0, .192, -.120], [.128, .134, .136], .06, rot(-8)); b.cap('spine', [0, .205, -.07], [0, .215, .03], .118, .108, .08); b.ell('chest', [0, .208, .060], [.100, .112, .098], .06, rot(-14)); b.ell('chest', [0, .222, .108], [.070, .078, .058], .06); b.cap('neck', [0, .262, .070], h(0, -.05, -.050), .084, .082, .07)
b.ell('tail0', [0, .246, -.258], [.040, .042, .040], .022)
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
ep = K.drop(b.arrays(), [h(*EA)], ed)[0]; b.ell('head', ep + (ed * .036 + ev * .004) * H, V(.116, .108, .036) * H, .050 * H, ER_, -1); b.ell('head', ep - ed * .0880 * H, V(.112, .106, .0800) * H, .008 * H, ER_)
b.cut('head', h(0, -.060, .222), np.array([.0018, .013, .012]) * H, .007 * H); b.cut('head', h(.0120, -.034, .222), np.array([.0046, .0020, .006]) * H, .003 * H, rot(0, 24, -34)); K.my = lambda P: K.hc[1] + (-.086 + .006 * np.clip((K.hc[2] + .19 * K.H - P[:, 2]) / (.07 * K.H), 0, 2) ** 2) * K.H
EYES['lune'] = [(-1.00, -.20), (-.76, .42), (-.18, .78), (.44, .80), (1.02, .42), (.96, -.24), (.46, -.72), (-.22, -.82), (-.78, -.62)]
K.look('lune', at=EA, look=EL, size=.0880, top='#1b0d4a', low='#e48ad0', tilt=ET_, lid=0, iris=(.02, -.01, .60), lash='#4a2a68')
borrow(G_, 'fairy_01', 'moon_eye', 'lid', change={'moon_eye': [("    for hx_, hy_, a_, b_ in ((-.105, .195, .105, .090), (.20, -.105, .042, .036)):", "    for hx_, hy_, a_, b_ in ():"), ('/ .50; halo', '/ .66; halo'), ('/ .405; p', '/ .56; p'), ("hexc('#32184f'), c.shape", "hexc('#5a3576'), c.shape")]})
hero_.eye_paint = lambda x, y, shape, **k: (lambda q: alive(q[0], q[1], x, y, iris=(.03, .0, .66), pupil=(.84, .86), calm=1))(moon_eye(x, y, shape, **k))
lid((0, 1, 2, 3, 4), .10, .0056, -.0010, .012)
# ================================================================ the ears: up, over, and all the way down to the grass in front of his paws
EP = [(.074, .135, -.050), (.112, .222, -.062), (.190, .262, -.046), (.278, .196, .004), (.318, .040, .050), (.306, -.130, .098), (.258, -.285, .150), (.208, -.366, .222), (.168, -.380, .330)]; EC = catmull([h(*p) for p in EP], 41); et = np.linspace(0, 1, 41); EW = PchipInterpolator([0, .07, .20, .38, .54, .68, .80, .90, .96, .99, 1], [.030, .038, .058, .084, .106, .116, .106, .078, .048, .020, .004])
EN = V(.10, .55, 1.); ET = unit3(np.gradient(EC, axis=0)); EN = unit3(EN - ET * (ET @ EN)[:, None]); ES = np.cross(ET, EN); ES = ES * np.sign(ES[20, 0]); par = 'head'
for i in range(4): K.pair('ea' + 'abcd'[i], par, EC[i * 10]); par = 'ea' + 'abcd'[i]
for i in range(3): b.cap('eaaR', EC[i] - EN[i] * .014, EC[i + 1] - EN[i + 1] * .014, .036 - .007 * i, .029 - .007 * i, .040 if i == 0 else .010)
K.freeze()
borrow(G_, 'fairy_01', 'grid', 'PW', 'petal', 'lathe', 'mushroom')
SHEETS = []; BL = ('glow',); CAM = V(.74, .10, .67)
RECT = dict(earin=('night', 0, 0, 512, 1024), earout=('night', 512, 0, 1024, 1024), light=('glow', 0, 0, 512, 512), ground=('glow', 512, 0, 1024, 512), down=('glow', 0, 512, 128, 896), downb=('glow', 128, 512, 256, 896), spark=('glow', 256, 512, 512, 768))
borrow(G_, 'fairy_01', 'sheet', 'hats', 'disc', 'sprite', 'down', change={'down': [("lift_, mirror, m=13, n=5)", "lift_, mirror, m=13, n=5, name='down')"), ("sheet('down', P", "sheet(name, P")]})
m, n = 41, 13; T_ = np.tile(et[:, None], (1, n)); X_ = np.tile(np.linspace(-1, 1, n)[None], (m, 1)); cu = np.interp(et, [0, .10, .22, .45, .75, 1], [1.25, 1.05, .60, .30, .20, .10])[:, None]; hem = 1 + .05 * np.sin(T_ * 26) * smooth(.30, .5, T_) * smooth(.95, .85, T_); wv = EW(et)[:, None] * H
PE = EC[:, None] + ES[:, None] * (wv * X_ * hem)[..., None] + EN[:, None] * (wv * cu * np.abs(X_) ** 1.8 - .006 + .012 * np.sin(T_ * 19 + X_ * 1.8) * smooth(.3, .6, T_) * np.abs(X_))[..., None]; PE[..., 1] = np.maximum(PE[..., 1], .016 + .010 * np.abs(X_)); NE_ = unit3(np.cross(np.gradient(PE, axis=0), np.gradient(PE, axis=1))); NE_ = NE_ * np.sign((NE_[20] @ EN[20]).mean()); th = (.0060 * (1 - np.abs(X_) ** 4))[..., None]; we = hats(['eaaR', 'eabR', 'eacR', 'eadR'], T_, [0, .25, .50, .75])
sheet('earin', PE + NE_ * th, NE_, T_, X_ * .5 + .5, we, True); sheet('earout', PE - NE_ * th, -NE_, T_, X_ * .5 + .5, we, True)
# ---- one petal has stuck to his chest
p, n_ = K.hit(V(0, .238, .06), V(.34, -.02, 1.), .4); pd = unit(V(.55, .80, .0) - n_ * (V(.55, .80, .0) @ n_)); petal([p - pd * .046 + n_ * .004, p + n_ * .013, p + pd * .056 + n_ * .020], n_, .040, 'petal1', 'chest', 'round', cup=.30, m=12, q=7, th=.0020)
# ---- the mushroom that follows him about: his light
MP = V(-.235, .020, .235); B('orb0', 'root', MP); mushroom(MP, V(.16, 1, .10), .076, 'orb0', 1); sprite(MP + V(0, .100, 0), .185, 'orb0', 'light'); disc('ground', V(MP[0], .006, MP[2]), V(0, 1, 0), .270, [('orb0', np.ones(1))], k=3, seg=30)
for j, (x, y, z, r) in enumerate(((-.31, .20, .20, .024), (-.17, .25, .27, .017), (-.27, .29, .29, .013))): sprite(V(x, y, z), r, 'orb0')
# ---- fluff: breast, cheeks, crown and rump. Every lock follows the skin
def coatof(c, d, T, L, w, bone, li, name='down'): q, _ = K.hit(c, unit(V(*d)), .5); down(q, V(*T), L, w, bone, li, abs(q[0]) > .012, m=9, name=name)
for y, As, L, li in ((.262, (0, 34, 66), .074, .34), (.232, (18, 50), .070, .32), (.196, (0, 34, 64), .062, .28)):
    for a in As: coatof(V(0, y, .05), (np.sin(D(a)), .10, np.cos(D(a))), (.25 * np.sin(D(a)), -1, .1), L, .020, 'chest', li)
for a, L in ((0, .075), (28, .068), (58, .060)): coatof(h(0, .046, -.028), (np.sin(D(a)) * .62, 1, .34 - .2 * np.sin(D(a))), (.4 * np.sin(D(a)), .25, -1), L, .018, 'head', .42)
for y, z, L in ((-.050, .000, .078), (-.084, .020, .070), (-.015, -.03, .070)): coatof(h(0, y, z), (1, -.2, -.1), (.35, -.35, -1), L, .018, 'head', .34)
for e_l, As in ((62, (0, 60, 120, 180)), (20, (0, 45, 90, 135, 180)), (-25, (30, 90, 150))):
    for a in As: coatof(V(0, .246, -.258), (np.sin(D(a)) * np.cos(D(e_l)), np.sin(D(e_l)), -np.cos(D(a)) * np.cos(D(e_l))), (np.sin(D(a)) * .5, .5, -1), .046, .017, 'tail0', .55, 'downb')
for y, z, L in ((.225, -.16, .080), (.170, -.20, .076), (.262, -.09, .076)): coatof(V(0, y, z), (1, .15, -.35), (.1, -.35, -1), L, .022, 'hips', .20)
for y, z, L, dy in ((-.054, .180, .17, .10), (-.066, .174, .15, -.16)): p, nn = K.hit(h(0, y, z), V(1, 0, .25), .2); d = unit(V(1, dy, .10)); L *= H; K.hard2([p - d * .006, p + d * L * .4 + V(0, .012, 0), p + d * L * .8 + V(0, .004, -.02), p + d * L + V(0, .014, -.05)], [.0013, .0011, .0008, .0003], 'whisk', 'head', n=12, seg=5)
# ================================================================ painting
borrow(G_, 'fairy_01', 'axes', 'nz', 'spark', 'R3')
def paint():
    M = {q: (np.zeros((1024, 1024, 4)), np.zeros((1024, 1024, 3))) for q in ('night', 'glow')}
    def put(name, c, a, e): mat, x0, y0, x1, y1 = RECT[name]; M[mat][0][y0:y1, x0:x1, :3] = c; M[mat][0][y0:y1, x0:x1, 3] = a; M[mat][1][y0:y1, x0:x1] = e
    # inside of the ear: rose, a few soft veins, and near the tip the moon is still asleep, one thin curved line
    t, x = axes('earin'); ax = np.abs(x); cl = nz(t, x, 7, 1.3, 1); c = R3(['#fff4f4', '#ffdbe4', '#fbbfd6', '#f3a9d0', '#e39ad2', '#cf98dc'], t + .12 * (cl - .5)); c = c * (.92 + .16 * cl)[..., None]; fan = t * 5.5 - ax ** 1.35 * (1.3 + .6 * t); ve = np.abs((fan % 1) - .5) * 2; l = np.clip(smooth(.90, 1., ve) * smooth(.05, .22, ax) * smooth(.90, .70, ax) * smooth(.12, .24, t) * .40 + np.exp(-(x / .035) ** 2) * smooth(.92, .6, t) * .45, 0, 1); c = mix(c, hexc('#fff2f6'), l)
    ry, rx = (t - .70) * .92, x * EW(t); r = np.hypot(rx, ry + .012) / .048; an = np.abs(np.degrees(np.arctan2(rx, ry + .012))); cr = np.exp(-((r - 1.) / .13) ** 2) * smooth(74, 58, an); c = mix(c, hexc('#a45cb8'), cr * .95)
    hm = smooth(.80, .95, ax + .06 * (nz(t, x, 60, 5, 6, 2) - .5)); c = mix(c, hexc('#fffafc'), hm); put('earin', c, 1, c * (.13 * smooth(.1, .5, t) * (1 - hm))[..., None])
    t, x = axes('earout'); ax = np.abs(x); f = nz(t, x, 16, 14, 4, 3); c = R3(['#fdf8fb', '#fffafc', '#fdeef5', '#f3d2ea', '#d9aee0'], t * .92 + .10 * (f - .5)); c = c * (.95 + .09 * f)[..., None]; put('earout', c, 1, c * .04)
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
borrow(G_, 'fairy_01', 'm_lip', 'eq', 'onskin')
K.coat('#fdf6f9', '#fffbfc', '#fffefe', 'fur', .026, .46, tone=.035, gap=.07, nose=None, mouthc='#f6dfe8', marks=[
    m_soft, K.m_head('#fcd6e4', (.112, .092, .100), (.070, .034, .060), .9), K.m_head('#ffbcd2', (.104, -.066, .110), (.046, .028, .060), .9), m_glowside, moonmark,
    K.m_dots('#ffcf6e', [onskin(-.26, -1.14), onskin(.14, -1.18), onskin(.52, -1.10)], [.0036, .0046, .0036], .6, head=True),
    K.m_head('#f59abb', (0, -.030, .2235), (.0165, .0110, .017), .12), K.m_line('#d397b4', [(0, -.044, .2260), (0, -.058, .2250), (0, -.070, .2220)], .0026, head=True, taper=False), m_lip])
# ================================================================ the pose: he looks up, very pleased, and does not see that his paw is already on his own ear
borrow(G_, 'fairy_01', 'euler', 'euler_m', 'turn', 'aim', 'plant')
K.pose = dict(neck=[D(4), .10, 0], head=[D(-6), .30, D(13)], tail0=[D(-10), 0, 0], eaaL=[D(-4), D(6), D(10)], eabL=[0, 0, D(6)], eaaR=[0, D(-4), D(-9)], eabR=[0, 0, D(-5)], orb0=[0, 0, D(-6)])
aim('f', FR, [(.38, -.62, .72), (.30, -.55, .78), (.14, -.40, .90)], 1); plant('f', FR, -.014, -1); plant('b', BK, .010, 1); plant('b', BK, -.022, -1)
from wonder import wonder
wonder(K, trace='blossoms', power='orb0', reach=.10)
K.save(tris=30000)
