"""FIRE 11. BOMBASTION, the Walking Cannon.
ONE IDEA: a beetle so full of fire that its shell has burst; it is very sorry about it.
Impossible body: where the belly should be a small roaring sun hangs in the air; the six smooth plates of the shell hang open on their hinge at the back and would like to close again.
Animal family: bombardier beetle: round and low, six short legs, elbowed feelers, two barrels.
FACE: a true beetle: broad horn plate, strong jaws, great compound eyes with the furnace light at their foot; it holds its head low and shy.
HIS RING: the muzzle ring of the great barrels. MOTIF: the burst sphere. Big: shell pieces round the sun. Medium: barrels. Small: domed knees and feeler tips.
COLOUR: aubergine, coral, amber, white-hot core.
DIFFERS from the class: smallest, six legs, dark and smooth, plates open like a hand; the sun is a ball inside a broken shell, not a disc.
Power: the furnace sun that feeds both barrels, Open Furnace / Third Warning."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
PI = np.pi; GLOW = '#ff9a3c'
K = Beast('fire_11'); b = K.b; B = b.bone; K.alive = .09; K.shade = (.48, .42, .66)
H = K.H = .66; K.S, K.L = .3, .3; HC = K.hc = V(0, .355, .300); h = K.h; e, c = K._e, K._c
B('root', None, [0, 0, 0]); B('chest', 'root', [0, .285, .02]); B('neck', 'chest', [0, .30, .13]); B('head', 'neck', HC + V(0, -.04, -.10)); B('jaw', 'head', HC + V(0, -.07, .02))
b.ell('chest', [0, .290, .030], [.180, .135, .165], .05); b.ell('chest', [0, .275, -.13], [.120, .085, .110], .06); b.cap('neck', [0, .30, .08], [0, .33, .22], .12, .11, .05)
KNEE = [(.275, .365, .200), (.330, .375, .005), (.290, .365, -.190)]
LEG = []
for i, (hip, kn, an, toe) in enumerate((((.110, .260, .110), KNEE[0], (.345, .105, .300), (.360, .020, .375)), ((.130, .255, .000), KNEE[1], (.415, .110, .010), (.470, .020, .030)), ((.110, .260, -.100), KNEE[2], (.355, .105, -.290), (.385, .020, -.365)))):      # insect legs: inside only a thin core, the armour follows below
    K.limb(f'l{i}', 'chest', [hip, kn, an, toe], [.013, .010, .0075, .0055], None, bulge=(0, 0, 0), k=.012); LEG.append([V(*q) for q in (hip, kn, an, toe)])
    q, w = V(*an), V(*toe)
    for sg in (-1, 1): d = unit(unit((w - q) * V(1, 0, 1)) + np.cross(V(0, 1, 0), unit(w - q)) * sg * .5); K.claws.append((f'l{i}cR', w + d * .004, d + V(0, -.2, 0), .55))
# the neck shield behind the head
b.ell('chest', [0, .372, .105], [.175, .120, .095], .035, rot(14)); b.cap('chest', [0, .468, .170], [.120, .430, .165], .018, .016, .02); b.cap('chest', [.120, .430, .165], [.182, .345, .140], .016, .014, .02)
# ================= head: a beetle's own: low, broad, a plate of horn over strong jaws, great eyes of many cells at the sides
K.nz = .30; e('head', (0, .0, .0), (.225, .170, .200), .07); b.slab('head', h(0, .060, .110), h(0, -.105, .200), .088 * H, .060 * H, V(0, .45, 1), .40, .025 * H); b.cut('head', h(0, -.020, .232), V(.090, .0050, .030) * H, .004 * H, rot(18)); e('head', (0, -.135, .195), (.046, .022, .030), .010); e('head', (.206, .044, .095), (.132, .152, .140), .010); e('jaw', (0, -.120, .100), (.110, .050, .100), .04); c('head', (0, .158, .118), (.086, .150, .098), .013, .012, .006)      # the hard front rim of the head shield, level, between the eyes
K.my = lambda P: HC[1] - .60 * H + 0 * P[:, 0]; K.mz = (.06, .36); K.nos = []
EYES['cells'] = [(np.cos(a) * 1., np.sin(a) * .98) for a in np.radians(np.arange(180, -180, -36))]
EL = unit(V(.72, .10, .68)); K.look('cells', at=V(.206, .044, .095) + EL * .121, look=EL, size=.112, top='#4a1410', low='#ffb43c', pupil='#14060c', lash='#1c1026', tilt=-6, lid=0, iris=(.0, .0, 1.02))
def cells(x, y, s):      # honeycomb, after creatures/fairy_03.py
    r3 = 3 ** .5; X, Y = x / s, y / s; a = np.stack([X % 1 - .5, Y % r3 - r3 / 2]); b_ = np.stack([(X - .5) % 1 - .5, (Y - r3 / 2) % r3 - r3 / 2]); z = (a ** 2).sum(0) < (b_ ** 2).sum(0); g = np.where(z[None], a, b_); q = np.abs(g); f = np.modf(np.abs(np.sin(np.round((X - g[0]) * 2) * 12.9898 + np.round((Y - g[1]) * 2 / r3) * 78.233) * 43758.5453))[0]; return 1 - 2 * np.maximum(q[0] * .5 + q[1] * r3 / 2, q[0]), f
def coal_eye(x, y, shape, **k):      # dark as plum, the furnace light gathered at its foot
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); r = np.hypot(x / .9, y / .9); cw, cf = cells(x * (1 + .10 * r * r), y * (1 + .10 * r * r), .130); low = np.clip(.50 - .62 * y + .10 * x, 0, 1); c = ramp(['#1a0a1c', '#34122a', '#7a2420', '#d8601c', '#ffb43c', '#ffe89a'], low.ravel()).reshape(*n, 3); c = c * (.72 + .55 * cf)[..., None]; c = c * (1 - .58 * smooth(.17, .03, cw))[..., None]
    e_ = c * (.08 + .42 * low ** 2)[..., None]; p_ = smooth(1.25, .70, np.hypot(x / .34, (y - .02) / .44)); c = mix(c, hexc('#12060e'), .86 * p_); e_ = e_ * (1 - .9 * p_)[..., None]; inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#1c1026'), c.shape), c, inn); e_ = e_ * inn[..., None]; c, e_ = alive(c, e_, x, y, iris=(.0, .0, .98), pupil=(.34, .44), calm=1, edge=.05, glint=.6); return np.dstack([c, smooth(.012, -.012, d - .035)]), e_
hero_.eye_paint = coal_eye; K.freeze(); F = FireA(K)
# ================= chitin: smooth and calm; colour changes only where one part ends and the next begins
def chit(p, t, x, P, N): n = noise3(P, 14., 3) - .5; c = ramp(['#3a2654', '#5a3f7e', '#6e5096'], np.clip(.50 + .42 * N[:, 1] + .5 * n, 0, 1)); en = np.maximum(smooth(.10, .03, t), smooth(.90, .97, t)); c = mix(c, X_('#d8704a'), en * .9); return c, 0 * t, np.full(len(t), .56), c * .03
F.fn('chit', chit); F.fn('joint', lambda p, t, x, P, N: (lambda c: (c, 0 * t, np.full(len(t), .62), c * .10))(ramp(['#8a3a34', '#e07a4a', '#ffb070'], np.clip(.45 + .45 * N[:, 1] + .4 * (noise3(P, 30., 2) - .5), 0, 1))))
# ================= feelers and jaws
def horn(p, t, x, P, N): rg = .5 + .5 * np.cos(t * 44); c = ramp(['#3d2448', '#8a4048', '#d8743c', '#ffc060'], t); return c * (1 - .16 * rg)[:, None], -.0008 * rg, np.full(len(t), .7), c * (smooth(.75, 1., t) * .6)[:, None]
F.fn('horn', horn); F.fn('horn2', lambda p, t, x, P, N: horn(p, .25 + .5 * t, x, P, N)); K.pair('fe', 'head', h(.09, .20, .12)); FC = catmull([h(.085, .16, .11), h(.13, .33, .16), h(.24, .47, .22), h(.40, .52, .32), h(.55, .46, .43)], 12)      # eleven links, each a little thinner
for i in range(11): r9 = lerp(.0175, .0095, i / 10) * H; q, w9 = FC[i], FC[i + 1]; K.hard2([q, lerp(q, w9, .25), lerp(q, w9, .75), lerp(q, w9, .97)], np.array([.45, .95, 1.15, .55]) * r9, 'horn' if i % 2 else 'horn2', 'feR', True, n=7, seg=7)
K.hard2([h(.085, -.115, .19), h(.150, -.150, .29), h(.120, -.165, .385), h(.030, -.160, .415)], np.array([.042, .038, .024, .003]) * H, 'horn', 'jaw', True, n=16, seg=9)
K.hard2([h(.070, -.150, .17), h(.090, -.215, .23), h(.075, -.240, .30), h(.085, -.265, .33)], np.array([.016, .012, .012, .007]) * H, 'horn', 'jaw', True, n=12, seg=7)
F.fn('bris', strand(['#2a1838', '#6a4a86', '#d8784a'], lines=2)); CE = h(.198, .040, .085)
pelt(K, h(0, -.22, -.22), h(.34, .24, .22), lambda P, N: (np.linalg.norm((P - CE) / (V(.185, .190, .185) * H), axis=1) > 1) & ~((K.hp(P)[:, 0] < .10) & (K.hp(P)[:, 2] > .10)) & (N[:, 1] < -.25), lambda P, N: N * .5 + V(0, -.5, .2), .034, .030, 'head' if False else (lambda P, N: np.full(len(P), 'head')), lambda P, N: np.full(len(P), 'bris'), lift=.45, width=.06, sag=.10, m=3, sway=.3, name='bristles')      # sparse stiff hairs of a beetle
K.pal('claw', ['#3a2040', '#ff9a5a'], rough=.6); K.claw(1.)
# ================= the furnace: a ball of boiling light
SC = V(0, .705, -.150); SR = .150; B('orbsun', 'chest', SC)
def sun(p, t, x, P, N): _, i, ed = cracks(P, .050, 4, .5, .04); n = noise3(P, 12., 3) - .5; f = smooth(.0, .30, ed); c = ramp(['#e8420c', '#ff8a1c', '#ffd050', '#fff4c8'], np.clip(.25 + .60 * f + .9 * n, 0, 1)); return c, .003 * f, np.full(len(t), .7), c * (.55 + .4 * f)[:, None]
F.fn('sun', sun); K.ball(SC, SR, 'sun', 'orbsun', False)
for k, (a, z) in enumerate(((0, .0), (58, .05), (-58, .05), (122, -.05), (-122, -.05))): a = np.radians(a); d = V(np.sin(a), np.cos(a), z * 4); F.lick(SC + d * SR * .80, d + V(0, .4, 0), .30 if k == 0 else .21, .052 if k == 0 else .040, 'orbsun', .08, .7, phase=k * 2.)
F.lick(V(0, .36, -.13), V(0, 1, 0), .20, .045, 'chest', .06, .5, more=2)
# ================= six pieces of the shell
def shell(p, t, x, P, N):
    o = P - SC; r = np.linalg.norm(o, axis=1); out = smooth(-.2, .3, (o / r[:, None] * N).sum(1)); n = noise3(P, 9., 3) - .5; g = .5 + .5 * np.cos(x * 15.7); c = ramp(['#2a1c40', '#4a3468', '#6a4a86'], np.clip(.45 + .5 * N[:, 1] + .5 * n, 0, 1)); c = c * (1 - .30 * smooth(.55, 1., g) * smooth(.05, .3, x))[:, None]; ed = np.maximum(smooth(.80, .93, x), np.maximum(smooth(.05, .02, t), smooth(.93, .97, t))); c = mix(c, X_('#ff8a5a'), ed * .95); inn = ramp(['#ffd060', '#ff8a24', '#c2401c'], np.clip(x + .4 * n, 0, 1)); sp = smooth(.16, .11, np.hypot(x * .55, (t - .62) * 1.0)); c = mix(c, X_('#ffb04a'), sp * .9); c = mix(inn, c, out); return c, -.002 * smooth(.6, 1., g) * out, np.full(len(t), .62), mix(inn * .55, X_('#ff7a3a') * (ed * .35 + sp * .5)[:, None], out)
F.fn('shell', shell); RS = .275; PD = unit(V(0, -.60, -.80)); E1 = unit(V(0, .80, -.60)); PO = SC + PD * RS
for k, (psi, th1, op) in enumerate(((27, 132, .16), (84, 122, .20), (141, 78, .10))):      # six plates, three on each side, all of them hung on the hinge at the back; they stand open like a hand round the sun
    for sg in (1, -1):
        th = np.radians(np.linspace(9, th1, 16)); xx = np.linspace(-1, 1, 11); uu = np.linspace(0, 1, 16); hw = np.radians(25.5) * np.clip(1 - uu ** 5, 0, 1) ** .6 + .015; ps = np.radians(psi) + hw[:, None] * xx[None]; R_ = RS * (1 + op * uu[:, None] ** 1.3) * (1 - .035 * xx[None] ** 2); T_ = th[:, None]
        G = SC + (np.cos(T_) * R_)[..., None] * PD + (np.sin(T_) * np.cos(ps) * R_)[..., None] * E1 + (np.sin(T_) * np.sin(ps) * R_)[..., None] * V(1, 0, 0); G = G if sg > 0 else G * V(-1, 1, 1); nm = f'hinge{k * 2 + (sg < 0)}'; B(nm, 'chest', G[0].mean(0)); F.solid(G if sg > 0 else G[:, ::-1], .024, 'shell', nm)
# the hinge: a strong stalk of horn out of the back, two knuckles, a pin for every plate
K.hard2([V(0, .300, -.130), V(0, .375, -.240), V(0, .455, -.330), PO + PD * .004], np.array([.080, .062, .046, .040]), 'chit', 'chest', False, n=14, seg=14)
K.hard2([PO + V(-.002, 0, 0), PO + V(.040, .010, -.004), PO + V(.078, .030, -.010)], np.array([.034, .030, .016]), 'joint', 'chest', True, n=10, seg=12)
for psi in (27, 84, 141): a9 = np.radians(psi); d9 = E1 * np.cos(a9) + V(np.sin(a9), 0, 0); K.ball(PO + d9 * .050 + PD * .004, .021, 'joint', 'chest', True)
# the armour of the legs: thigh, shin, foot, each one clean spindle, a round joint between them
for i, (a, kn, an, toe) in enumerate(LEG):
    a0 = lerp(a, kn, .04); K.hard2([a0, lerp(a, kn, .32), lerp(a, kn, .72), lerp(a, kn, .96)], np.array([.021, .034, .024, .014]), 'chit', f'l{i}aR', True, n=14, seg=12); K.ball(a, .027, 'joint', f'l{i}aR', True); K.ball(kn, .0205, 'joint', f'l{i}bR', True)
    K.hard2([lerp(kn, an, .05), lerp(kn, an, .30), lerp(kn, an, .74), lerp(kn, an, .97)], np.array([.0125, .0215, .0140, .0095]), 'chit', f'l{i}bR', True, n=14, seg=10); K.ball(an, .0135, 'joint', f'l{i}cR', True)
    for t in (.08, .40, .70): K.hard2([lerp(an, toe, t), lerp(an, toe, t + .17), lerp(an, toe, t + .29)], np.array([.0070, .0115, .0060]), 'chit', f'l{i}cR', True, n=7, seg=8)
# ================= the two barrels
def barrel(p, t, x, P, N):      # a closed joint of the shell: plum like the plates, ribbed, embers only in its last seams
    hot = smooth(.80, .90, t); rg = smooth(.90, .99, .5 + .5 * np.cos(t * 19)) * (t < .7); n = noise3(P, 14., 3) - .5; c = ramp(['#3a2654', '#5a3f7e', '#6a4c92', '#523872'], t) * (1 + .20 * n)[:, None]; c = mix(c, X_('#2a1a3c'), rg * .6); c = mix(c, ramp(['#c8501a', '#ff9a30', '#ffd070'], np.clip((t - .82) / .18, 0, 1)), hot); return c, -.0015 * rg, np.full(len(t), .56), c * (.03 + .75 * hot)[:, None]
F.fn('barrel', barrel); ax = unit(V(.26, .30, 1.)); P0 = V(.225, .375, -.245); F.lathe(P0, ax, [(0, .004), (.004, .036), (.030, .060), (.080, .072), (.130, .074), (.180, .066), (.225, .054), (.262, .046), (.276, .043), (.280, .037), (.270, .031), (.225, .026), (.190, .002)], 'barrel', 'chest', True, 22)
K.hard2([V(.10, .30, -.10), V(.18, .33, -.17), P0 + ax * .06], np.array([.050, .050, .040]), 'horn', 'chest', True, n=10, seg=10)
# ================= paint
def lit(A, N, q, P): d = np.linalg.norm(P - SC, axis=1); return smooth(.50, .17, d) * smooth(-.2, .7, ((SC - P) * N).sum(1) / d) * .8, '#ff8a3c', .30
K.coat('#5a4278', '#4a3466', '#d8784a', tex='smooth', size=.10, relief=.4, gap=.2, rough=.56, bellyw=.62, tone=.30, mouthc='#4a1424', marks=[
    K.m_head('#7a5c98', (0, .20, .10), (.20, .12, .22), .5), K.m_line('#2e1c44', [(0, .215, .03), (0, .150, .150), (0, .060, .200)], .008, head=True), K.m_line('#2e1c44', [(0, -.055, .235), (.050, -.050, .225), (.092, -.030, .185)], .009, head=True), K.m_line('#2a1838', [(.105, .070, .11), (.098, -.02, .18), (.070, -.120, .20)], .016, head=True), K.m_line('#ff8a5a', [(0, .262, .02), (.045, .235, .12), (.03, .175, .205), (0, .14, .235)], .012, .35, head=True),
    K.m_below('#2a1a3a', .075, .03), K.m_region('#ffa24a', (0, .20, .02), (.16, .05, .16), .4, .25), lit])
K.pose = dict(root=[0, 0, 0], chest=[-.05, .06, 0], neck=[0, .08, 0], head=[.05, .10, .10], l0aR=[0, -.10, 0], l1aR=[0, .15, 0], feL=[0, .1, -.25])
from wonder import wonder
wonder(K, flow=[('fire', .3)], shed=[('fire', .85)], into='sparks', trace='embers', power=tuple(SC), reach=.22)
from solid import solid; solid(K)
F.save(tris=42000)
