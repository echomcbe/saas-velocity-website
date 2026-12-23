"""FIRE 11. BOMBASTION, the Walking Cannon.
ONE IDEA: a beetle so full of fire that its shell has burst; it is very sorry about it.
Impossible body: where the belly should be a small roaring sun hangs in the air; the six smooth pieces of the shell hover round it and would like to close again.
Animal family: bombardier beetle: round and low, six short legs, elbowed feelers, two barrels.
FACE: half of the whole animal: smooth, round, with big worried amber eyes.
HIS RING: the muzzle ring of the great barrels. MOTIF: the burst sphere. Big: shell pieces round the sun. Medium: barrels. Small: domed knees and feeler tips.
COLOUR: aubergine, coral, amber, white-hot core.
DIFFERS from the class: smallest, six legs, dark and smooth, floating pieces; the sun is a ball inside a broken shell, not a disc.
Power: the furnace sun that feeds both barrels, Open Furnace / Third Warning."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
PI = np.pi; GLOW = '#ff9a3c'
K = Beast('fire_11'); b = K.b; B = b.bone; K.alive = .09; K.shade = (.48, .42, .66)
H = K.H = .66; K.S, K.L = .3, .3; HC = K.hc = V(0, .355, .300); h = K.h; e, c = K._e, K._c
B('root', None, [0, 0, 0]); B('chest', 'root', [0, .285, .02]); B('neck', 'chest', [0, .30, .13]); B('head', 'neck', HC + V(0, -.04, -.10)); B('jaw', 'head', HC + V(0, -.07, .02))
b.ell('chest', [0, .290, .030], [.180, .135, .165], .05); b.ell('chest', [0, .275, -.13], [.120, .085, .110], .06); b.cap('neck', [0, .30, .08], [0, .33, .22], .12, .11, .05)
for i, (P, r) in enumerate((([(.120, .250, .110), (.275, .285, .185), (.315, .035, .250)], .040), ([(.140, .250, .010), (.325, .290, .010), (.375, .035, .010)], .042), ([(.120, .250, -.100), (.290, .285, -.170), (.335, .035, -.225)], .044))):
    K.limb(f'l{i}', 'chest', P, [r * .9, r * .95, r * .75], None, bulge=(1.1, 1.25), k=.03); q = V(*P[2]); b.ell(f'l{i}bR', q + V(.010, -.002, .014), [.042, .034, .050], .02); b.ell(f'l{i}bR', V(*P[1]), [.050, .046, .050], .02)
# ================= head
K.nz = .28; e('head', (0, .02, .0), (.265, .235, .235), .07); e('head', (.130, -.080, .070), (.130, .115, .145), .07); e('head', (0, -.080, .185), (.110, .080, .075), .07); e('head', (0, .185, .060), (.120, .060, .120), .07); e('jaw', (0, -.165, .120), (.120, .055, .120), .05)
for i in range(6): x = (i + .3) / 6 * .13; y_ = -.125 + 1.6 * x * x; b.cut('jaw', h(x, y_, .20), V(.13 / 6 * 1.25, .0062, .14) * H, .008 * H, rot(0, 0, np.degrees(np.arctan(3.2 * x))))
K.my = lambda P: HC[1] + (-.125 + 1.6 * np.clip(np.abs(P[:, 0]) / H, 0, .13) ** 2) * H; K.mz = (.06, .36); K.nos = []; b.cut('head', h(.150, .035, .220), V(.100, .095, .060) * H, .035 * H)
EYES['worry'] = [(-.96, .02), (-.62, .56), (-.02, .74), (.56, .58), (.98, .14), (.90, -.26), (.48, -.64), (-.12, -.74), (-.72, -.48)]
K.look('worry', at=(.148, .035, .215), look=(.42, .06, .90), size=.122, top='#c23a12', low='#ffcf5a', pupil='#1a0a1c', lash='#1c1026', slit=.50, tall=.58, iris=(.0, -.02, .80), tilt=-9, lid=.014, glow=.9)
K.freeze(); F = FireA(K); F.eyes(glow=.55, calm=.15)
# ================= feelers and jaws
def horn(p, t, x, P, N): rg = .5 + .5 * np.cos(t * 44); c = ramp(['#3d2448', '#8a4048', '#d8743c', '#ffc060'], t); return c * (1 - .16 * rg)[:, None], -.0008 * rg, np.full(len(t), .7), c * (smooth(.75, 1., t) * .6)[:, None]
F.fn('horn', horn); K.pair('fe', 'head', h(.09, .20, .12)); K.hard2([h(.085, .19, .11), h(.15, .32, .19), h(.27, .43, .22), h(.36, .42, .34), h(.45, .47, .40)], np.array([.030, .024, .021, .020, .034]) * H, 'horn', 'feR', True, n=22, seg=9); K.ball(h(.455, .475, .405), .036 * H, 'horn', 'feR')
K.hard2([h(.075, -.150, .20), h(.105, -.185, .285), h(.060, -.195, .345), h(.018, -.180, .355)], np.array([.030, .028, .018, .003]) * H, 'horn', 'jaw', True, n=16, seg=9)
# ================= the furnace: a ball of boiling light
SC = V(0, .640, -.150); SR = .150; B('orbsun', 'chest', SC)
def sun(p, t, x, P, N): _, i, ed = cracks(P, .050, 4, .5, .04); n = noise3(P, 12., 3) - .5; f = smooth(.0, .30, ed); c = ramp(['#e8420c', '#ff8a1c', '#ffd050', '#fff4c8'], np.clip(.25 + .60 * f + .9 * n, 0, 1)); return c, .003 * f, np.full(len(t), .7), c * (.55 + .4 * f)[:, None]
F.fn('sun', sun); K.ball(SC, SR, 'sun', 'orbsun', False)
for k, (a, z) in enumerate(((0, .0), (58, .05), (-58, .05), (122, -.05), (-122, -.05))): a = np.radians(a); d = V(np.sin(a), np.cos(a), z * 4); F.lick(SC + d * SR * .80, d + V(0, .4, 0), .30 if k == 0 else .21, .052 if k == 0 else .040, 'orbsun', .08, .7, phase=k * 2.)
F.lick(V(0, .36, -.13), V(0, 1, 0), .20, .045, 'chest', .06, .5, more=2)
# ================= six pieces of the shell
def shell(p, t, x, P, N):
    o = P - SC; r = np.linalg.norm(o, axis=1); out = smooth(-.2, .3, (o / r[:, None] * N).sum(1)); n = noise3(P, 9., 3) - .5; g = .5 + .5 * np.cos(x * 15.7); c = ramp(['#2a1c40', '#4a3468', '#6a4a86'], np.clip(.45 + .5 * N[:, 1] + .5 * n, 0, 1)); c = c * (1 - .30 * smooth(.55, 1., g) * smooth(.05, .3, x))[:, None]; ed = np.maximum(smooth(.80, .93, x), np.maximum(smooth(.05, .02, t), smooth(.93, .97, t))); c = mix(c, X_('#ff8a5a'), ed * .95); inn = ramp(['#ffd060', '#ff8a24', '#c2401c'], np.clip(x + .4 * n, 0, 1)); sp = smooth(.16, .11, np.hypot(x * .55, (t - .62) * 1.0)); c = mix(c, X_('#ffb04a'), sp * .9); c = mix(inn, c, out); return c, -.002 * smooth(.6, 1., g) * out, np.full(len(t), .62), mix(inn * .55, X_('#ff7a3a') * (ed * .35 + sp * .5)[:, None], out)
F.fn('shell', shell); RS = .285
for k, (a, tw, push) in enumerate(((31, .0, .020), (92, .10, .045), (150, -.06, .030))):
    for sg in (1, -1):
        la = np.radians(np.linspace(-66, 60, 15)); xx = np.linspace(-1, 1, 11); hw = np.radians(27) * np.sqrt(np.clip(1 - np.abs(np.linspace(-1, 1, 15)) ** 2.6, 0, 1)) + .02; az = np.radians(a) + hw[:, None] * xx[None]; L9 = la[:, None] + 0 * az; R_ = RS * (1 - .02 * xx[None] ** 2); G = np.stack([np.sin(az) * np.cos(L9) ** .75 * R_, np.cos(az) * np.cos(L9) ** .75 * R_, np.sin(L9) * R_ * 1.12], -1); ctr = G.reshape(-1, 3).mean(0); G = (G - ctr) @ rot(tw * 57, 0, tw * 40).T + ctr * (1 + push / np.linalg.norm(ctr) * 1.6); G = G * V(sg, 1, 1) + SC; nm = f'orb{k * 2 + (sg < 0)}'; B(nm, 'chest', G.reshape(-1, 3).mean(0)); F.solid(G, .026, 'shell', nm)
# ================= the two barrels
def barrel(p, t, x, P, N): rg = smooth(.45, .75, .5 + .5 * np.cos(t * 70)) * smooth(.60, .5, t); c = ramp(['#5a2c38', '#b05a2c', '#f0983c', '#ffd88a', '#ffb03c', '#ff7a1c', '#ffe9a8'], t); n = noise3(P * V(3, 3, .6), 18., 2) - .5; c = c * (1 - .28 * rg + .22 * n)[:, None]; hot = smooth(.62, .74, t); return c, -.002 * rg, np.full(len(t), .6), c * (hot * .85 + .06)[:, None]
F.fn('barrel', barrel); K.pair('bar', 'chest', (.17, .34, -.14)); ax = unit(V(.26, .30, 1.)); P0 = V(.225, .375, -.245); F.lathe(P0, ax, [(0, .004), (.004, .036), (.030, .058), (.10, .066), (.20, .062), (.30, .068), (.345, .088), (.375, .096), (.392, .088), (.385, .070), (.34, .058), (.24, .050), (.235, .004)], 'barrel', 'barR', True, 22)
K.hard2([V(.10, .30, -.10), V(.18, .33, -.17), P0 + ax * .06], np.array([.050, .050, .040]), 'horn', 'barR', True, n=10, seg=10); F.lick(P0 + ax * .33, ax + V(0, .3, 0), .15, .040, 'barR', .06, .6, mirror=True, core=False)
# ================= paint
def lit(A, N, q, P): d = np.linalg.norm(P - SC, axis=1); return smooth(.50, .17, d) * smooth(-.2, .7, ((SC - P) * N).sum(1) / d) * .8, '#ff8a3c', .30
def cheek(A, N, q, P): return np.exp(-((np.abs(q[:, 0]) - .215) / .06) ** 2 - ((q[:, 1] + .085) / .05) ** 2) * (q[:, 2] > 0) * .75, '#ff7a5a', .12
K.coat('#5a4278', '#4a3466', '#d8784a', tex='slick', size=.05, relief=.5, rough=.70, bellyw=.62, tone=.14, mouthc='#4a1424', marks=[
    K.m_head('#7a5c98', (0, .20, .10), (.20, .12, .22), .5), K.m_head('#ffb27a', (0, -.12, .20), (.17, .095, .15), .35), cheek, K.m_line('#ff8a5a', [(0, .262, .02), (.045, .235, .12), (.03, .175, .205), (0, .14, .235)], .012, .35, head=True),
    K.m_dots('#ff9a5a', [(.275, .285, .185), (.325, .290, .010), (.290, .285, -.170)], .044, .25), K.m_below('#2a1a3a', .075, .03), K.m_region('#ffa24a', (0, .20, .02), (.16, .05, .16), .4, .25), lit])
K.pose = dict(root=[0, 0, 0], chest=[-.05, .06, 0], neck=[0, .08, 0], head=[.05, .10, .10], l0aR=[0, -.15, 0], l0aL=[0, -.18, 0], l1aR=[0, .15, 0], feL=[0, .1, -.25])
from wonder import wonder
wonder(K, flow=[('fire', .3)], shed=[('fire', .85)], into='sparks', trace='embers', power=tuple(SC), reach=.22)
F.save(tris=42000)
