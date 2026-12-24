"""FAIRY 4. WRENARIA, the voice in the garden.
ONE IDEA: every note she sings leaves her beak as a petal, flies over her shoulder and takes its place in the fan behind her. The fan is the song: petal beside petal, from the deep notes in cobalt over violet and sky to the high ones in rose. The sound still runs through it: rings of light stand on every second petal, wide in the deep notes, narrow in the high ones.
CLEAR MARK of the family: petals of song, and the jewel mask round the eye. Wrenlet has one shut bud for a tail and three bright feathers behind the eye; in Wrenelle three petals lean to one side and the mask is half done; here fan and mask are complete.
Power: her voice can be seen: ripples open before the beak, a ring of seven petals stands in them, and what flies on from there is hers to throw.
SHAPE MOTIF: small round ball below, one huge open half circle above. COLOUR: cobalt, violet, sky and rose on a white breast."""
import sys, os, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from eyes import alive
from fairykit import borrow, pelt, gleam
TAU = 2 * np.pi; D = np.radians; G_ = globals()
class Singer(Beast):
    def _eyes(s, iris, one, S=512): q = super()._eyes(iris, one, S); q['rough'] = .85; q['v'] = q['v'] + q['n'] * .0008; return q
K = Singer('fairy_04'); b = K.b; B = b.bone
[K.pal(q_, c_p, glow=g_) for q_, c_p, g_ in (('az', ['#2f7be0', '#5cb8fa', '#b8ecff'], (.16, .30)), ('cb', ['#2442b4', '#3a6ae6', '#7cb0fa'], (.10, .18)), ('nv', ['#1a1f58', '#2a3184', '#4d58b8'], (.06, .12)), ('vi', ['#5636b0', '#835ae0', '#bd98f6'], (.12, .20)), ('wh', ['#a79fc4', '#f1e8e6', '#fffaf1'], (.02, .10)), ('ls', ['#b9b4f0', '#dcd4fc', '#f6eeff'], (.14, .20)))]
K.pal('beak', ['#262c70', '#39439a', '#6f82d8'], glow=(.04, .10)); K.pal('claw', ['#2a2f72', '#7f8fe0']); K.pal('tongue', ['#a83f7c', '#ff9cc4', '#ffd0e4'], glow=(.25, .45)); K.pal('nt', ['#7ad4ff', '#ffd0ec', '#fff6fb'], glow=(.5, .9))
# ================================================================ the body: a ball on two thin legs, breast out, leaning back into the note
K.S, K.L, K.H = .42, .2, .92; H = K.H; h = K.h; K.alive = .05; K.shade = (.84, .86, 1.); HC = K.hc = V(0, .668, .112); TC = V(0, .432, -.010); K.nb = V(0, .56, .05); K.nk = [K.nb]
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('head', 'chest', h(0, -.10, -.05)); B('jaw', 'head', h(0, -.030, .090)); TB = V(0, .418, -.178); B('tail0', 'chest', TB); FU = unit(V(0, 1, -.30)); FN = unit(V(0, .30, 1)); B('tail1', 'tail0', TB + FU * .30); B('tail2', 'tail1', TB + FU * .62)
b.ell('chest', TC, [.152, .150, .188], .06, rot(-34)); b.ell('chest', TC + V(0, .040, .070), [.136, .136, .118], .06); b.cap('chest', TC + V(0, .06, .04), h(0, -.06, -.02), .118, .112, .07); b.cap('tail0', TC + V(0, -.010, -.10), TB + V(0, .015, -.020), .092, .040, .06)
LG = [[V(.062, .360, .004), V(.092, .270, .058), V(.088, .172, -.030), V(.092, .018, .012)]]; l = LG[0]; K.pair('l0a', 'chest', l[0]); K.pair('l0b', 'l0aR'[:-1], l[2]); K.pair('l0c', 'l0b', l[3])
b.cap('l0aR', l[0], l[1], .056, .034, .04); b.cap('l0aR', l[1], l[2], .030, .0125, .02); b.cap('l0bR', l[2], l[3], .0105, .0095, .008); b.ell('l0bR', l[2], [.0135, .0135, .0135], .006)
for a, L in ((-26, .072), (4, .084), (32, .070), (183, .058)): d = V(np.sin(D(a)), 0, np.cos(D(a))); q = l[3] + V(0, -.004, 0); b.cap('l0cR', q, q + d * L * .55 + V(0, .003, 0), .0098, .0088, .006); b.cap('l0cR', q + d * L * .55 + V(0, .003, 0), q + d * L, .0088, .0070, .004); K.hard2([q + d * L * .96, q + d * (L + .012) + V(0, .002, 0), q + d * (L + .026) - V(0, .006, 0)], [.0066, .0046, .0008], 'claw', 'l0cR', n=8, seg=7)
K.claws = []; K.nos = []
# ================================================================ the head: round, a fine beak wide open, a dark bright eye
c_, e_ = K._c, K._e
K.beak([(.010, .128), (.014, .192), (.006, .252), (-.012, .304)], r=(.166, .158, .160), width=.036, low=[(-.018, .128), (-.022, .182), (-.022, .232), (-.020, .270)]); K.nz = .26
e_('head', (0, .040, -.030), (.158, .140, .150), .06); e_('head', (.070, -.044, .026), (.092, .078, .090), .06); c_('head', (0, .002, .100), (0, -.006, .150), .060, .036, .05)
EYES['wren'] = [(-.92, -.06), (-.80, .42), (-.42, .74), (.10, .82), (.58, .66), (.90, .30), (.92, -.16), (.62, -.62), (.08, -.84), (-.50, -.66)]; EYES['big'] = EYES['wren']
EA, EL = (.112, .022, .082), (.84, .05, .54); ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); ER_ = np.stack([eu, ev, ed], 1); ep = K.drop(b.arrays(), [h(*EA)], ed)[0]
b.ell('head', ep + ed * .018 * H, V(.056, .053, .017) * H, .026 * H, ER_, -1); b.ell('head', ep - ed * .0350 * H, V(.0510, .0485, .0380) * H, .006 * H, ER_)
K.my = lambda P: np.full(len(P), -9.); K.look('wren', at=EA, look=EL, size=.0460, top='#1a1450', low='#8fd0ff', tilt=0, lid=0, iris=(.0, .0, 1.02), lash='#10123a')
def song_eye(x, y, shape, **k):
    """Night blue above, a morning sky at the foot, and in it faint rings, as if the last note still swung there."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); r = np.hypot(x / .92, y / .92); low = np.clip(.48 - .60 * y + .08 * x, 0, 1); c = ramp(['#0c0c34', '#1c1a5e', '#3b33a0', '#5f74dc', '#8fd0ff', '#ffe2f2'], low.ravel()).reshape(*n, 3); g = smooth(.55, .95, np.cos((np.hypot(x, y + .22) - .1) * 30)) * smooth(.25, .75, low); c = mix(c, hexc('#e4f6ff'), .22 * g); e = c * (.05 + .34 * low ** 2)[..., None]
    p = smooth(1.22, .74, np.hypot(x / .40, (y - .02) / .46)); c = mix(c, hexc('#070722'), .90 * p); e = e * (1 - .9 * p)[..., None]; inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#10123a'), c.shape), c, inn); e = e * inn[..., None]; up = .024 + .020 * smooth(.0, .5, y); c, e = gleam(*alive(c, e, x, y, iris=(.0, .0, .98), pupil=(.40, .46), calm=1, edge=.06, glint=0), x, y, k=.72); return np.dstack([c, smooth(.012, -.012, d - up)]), e
hero_.eye_paint = song_eye; WR = V(.128, .486, .040); K.pair('wa', 'chest', WR); b.ell('waR', WR + V(.014, -.040, -.050), [.030, .070, .100], .04, rot(-24)); K.freeze()
# ================================================================ thin things: petals and feathers cut out sharp, sound as soft light
SHEETS = []; SZ = dict(petalm=2048, glow=1024); BL = ('glow',); CAM = V(.56, .10, .82)
RECT = dict(**{n_: ('petalm', 192 * i, 0, 192 * i + 192, 2048) for i, n_ in enumerate(('fana', 'fanb', 'fanc', 'fand', 'ringa', 'ringb', 'ringc', 'ringd'))}, cape=('petalm', 1536, 0, 1792, 768), capeb=('petalm', 1792, 0, 2048, 768), jewel=('petalm', 1536, 768, 1664, 1024), jewelb=('petalm', 1664, 768, 1792, 1024), quill=('petalm', 1536, 1024, 1792, 2048), quillb=('petalm', 1792, 1024, 2048, 2048),
            light=('glow', 0, 0, 256, 256), spark=('glow', 256, 0, 512, 256), wave=('glow', 512, 0, 1024, 512), notea=('glow', 0, 256, 128, 640), noteb=('glow', 128, 256, 256, 640), notec=('glow', 256, 256, 384, 640), stream=('glow', 384, 512, 512, 1024))
borrow(G_, 'fairy_03', 'sheet', 'disc', 'sprite', 'down', 'rope', 'put', 'axes', 'nz', 'R3')
def quill(name, C, n, w, wt, cup=.20, m=14, q=5, mirror=False, twist=0.):
    """A feather or petal along the points C, facing n; the outline is painted, the sheet only carries it. wt: bone, or [(bone, weight along the length)]."""
    C = catmull([V(*p) for p in C], m); T = unit3(np.gradient(C, axis=0)); nn = np.tile(unit(V(*n)), (m, 1)); nn = unit3(nn - T * (T * nn).sum(1)[:, None]); sd = np.cross(T, nn); t = np.linspace(0, 1, m); a = (twist * t)[:, None]; nn, sd = nn * np.cos(a) + sd * np.sin(a), sd * np.cos(a) - nn * np.sin(a); X = np.linspace(-1, 1, q); W = w * np.interp(t, [0, .25, 1], [.55, 1., 1.])
    P = C[:, None] + sd[:, None] * (W[:, None] * X[None])[..., None] + nn[:, None] * (cup * W[:, None] * (X[None] ** 2 - .3))[..., None]; N = unit3(nn[:, None] - sd[:, None] * (2 * cup * X)[None, :, None]); U = np.tile(t[:, None], (1, q)); sheet(name, P, N, U, np.tile(X[None] * .5 + .5, (m, 1)), [(wt, np.ones_like(U))] if isinstance(wt, str) else [(k, np.tile(f(t)[:, None], (1, q))) for k, f in wt], mirror)
rg = np.random.default_rng(11)
# ================================================================ the fan: the song so far, thirteen notes from deep to high
FT1, FT2 = lambda t: .40 * smooth(.18, .42, t) * smooth(.80, .52, t), lambda t: .35 * smooth(.52, .80, t); FW3 = [('tail0', lambda t: 1 - FT1(t) - FT2(t)), ('tail1', FT1), ('tail2', FT2)]      # the fan stays one piece: only its tips give a little
def note(ph, L, w, name, z, lean=.10): d = FU * np.cos(D(ph)) + V(np.sin(D(ph)), 0, 0); o = TB + FN * z; quill(name, [o + d * .01, o + d * L * .34 - FN * .030 * L, o + d * L * .70 - FN * lean * .55 * L, o + d * L - FN * lean * .40 * L], FN, w, FW3, cup=.16, m=18, q=7)
for i in range(12): ph = -66 + 12. * i; note(ph, (.86 + .10 * np.cos(D(ph)) - .02 * (i % 2)), .098, ('ringa', 'fana', 'ringa', 'fanb', 'ringb', 'fanb', 'ringc', 'fanc', 'ringc', 'fand', 'ringd', 'fand')[i], .000 + .0035 * (i % 2) + .001 * i)      # the back row, long
for i in range(9): ph = -56 + 14. * i; note(ph, .60 + .06 * np.cos(D(ph)), .078, ('fana', 'ringb', 'fanb', 'fanb', 'ringc', 'fanc', 'fand', 'ringd', 'fand')[i], .022 + .0035 * (i % 2) + .001 * i, .04)
for i in range(7): ph = -48 + 16. * i; note(ph, .34 + .03 * np.cos(D(ph)), .056, ('fanb', 'fanc', 'fanc', 'fanc', 'fanc', 'fand', 'fand')[i], .042 + .003 * (i % 2), .0)
note(-80, .66, .084, 'fana', .012, .04)      # the newest one
# ================================================================ feathers: short and dense, an azure crown and cheek, a dark band through the eye, a white breast
KU, KV, KZ = K.dec[0]['u'], K.dec[0]['v'], K.dec[0]['z']; eyexy = lambda A: (((np.c_[np.abs(A[:, 0]), A[:, 1:]] - ep) @ KU) / KZ, ((np.c_[np.abs(A[:, 0]), A[:, 1:]] - ep) @ KV) / KZ); LL = cKDTree(np.vstack([lerp(l[0], l[1], np.linspace(0, 1, 20)[:, None]), lerp(l[1], l[2], np.linspace(0, 1, 20)[:, None]), lerp(l[2], l[3], np.linspace(0, 1, 20)[:, None])])); COL = dict(az='#5cb8fa', cb='#3a6ae6', nv='#2a3184', vi='#835ae0', wh='#cfc6da', ls='#dcd4fc')
BAND = cKDTree(np.array([h(*q) for q in catmull([V(.030, -.004, .150), V(.105, .020, .100), V(.150, .024, .000), V(.128, .010, -.090), V(.060, -.004, -.150)], 60)]))
def zone(P):
    """1 body, 2 head, 3 leg; place on the leg."""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = (P - K.hc) / H; dl, j = LL.query(A); hd = np.linalg.norm(q / V(1.04, 1., 1.), axis=1) < .205; return np.where((dl < .050) & (j > 14), 3, np.where(hd, 2, 1)), j
def tint(P):
    z, j = zone(P); q = (P - K.hc) / H; A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; w = .018 * (noise3(P, 24., 2) - .5); bd = BAND.query(A)[0] / H + w; hd = np.where((bd < .030) | (np.linalg.norm(q - V(0, -.012, .138), axis=1) < .062), 'nv', np.where((q[:, 1] < -.055 + w) & (q[:, 2] > -.05), 'nv', 'az'))
    f = P[:, 2] + .55 * (P[:, 1] - .42) - .9 * np.abs(P[:, 0]) * 0 + w; ty = P[:, 1] + .20 * P[:, 2] + .085 * (noise3(P, 85., 1) - .5); f = f + .040 * (noise3(P + 3.1, 85., 1) - .5); dh = np.linalg.norm(q, axis=1) + .11 * (noise3(P + 5.3, 60., 1) - .5); bo = np.where(((ty > .585 + w) | (dh < .285)) & (f > .04), 'nv', np.where(f > .035, 'wh', np.where(f > -.020, 'ls', np.where(P[:, 1] > .48, 'vi', 'cb')))); return np.where(z == 2, hd, np.where(z == 3, np.where(j < 26, 'ls', 'nv'), bo))
def coatof():
    HT = h(0, -.010, .170); ht = lambda P: np.linalg.norm(P - HT, axis=1) / H; z_ = lambda P: zone(P)[0]
    def keep(P, N): z, j = zone(P); x, y = eyexy(P); return ~((z == 2) & (np.hypot(x / .98, y / .92) < 1.00)) & ~((z == 2) & (ht(P) < .030)) & ~((z == 3) & (j > 33))
    def flow(P, N): z, j = zone(P); q = (P - K.hc) / H; f = q - V(0, -.010, .20); f = f / (np.linalg.norm(f, axis=1, keepdims=True) + 1e-9) + V(0, .10, -.35) * smooth(.04, .12, q[:, 1])[:, None]; return np.where((z == 2)[:, None], f, np.where((z == 3)[:, None], np.where((j < 20)[:, None], unit(l[1] - l[0]), unit(l[2] - l[1])), V(0, -.80, -.60)))
    pelt(K, (0, .10, -.30), (.24, .90, .36), keep, flow, lambda P, N: np.where(z_(P) == 2, lerp(.017, .034, smooth(.02, .16, ht(P))), np.where(z_(P) == 3, .024, .046)), lambda P, N: np.where(z_(P) == 2, lerp(.0052, .0102, smooth(.02, .16, ht(P))), np.where(z_(P) == 3, .0090, .0130)), lambda P, N: ['head' if z == 2 else ('l0aR' if j < 39 else 'l0bR') if z == 3 else 'tail0' if zz < -.13 else 'chest' for z, j, zz in zip(*zone(P), P[:, 2])], lambda P, N: tint(P), lift=lambda P, N: np.where(z_(P) == 2, .10, .16), width=.20, sway=.08, n0=300000)
coatof()
# ================================================================ the jewel mask: feathers like cut stones, in two rows round the back of the eye
for row, (rr, As, L, w) in enumerate(((1.26, np.linspace(-78, 118, 11), .048, .0130), (1.86, np.linspace(-58, 92, 8), .064, .0170))):
    for i, a in enumerate(As): u_ = KU * np.cos(D(a)) + KV * np.sin(D(a)); q = K.drop(b.arrays(), [ep + (KU * np.cos(D(a)) * rr + KV * np.sin(D(a)) * rr * .94) * KZ], ed)[0]; down(q, u_ + V(0, 0, -.25), L * H, w * H, 'head', .10, True, m=5, n=3, name=('jewel', 'jewelb')[(i + row) % 2])
for x_, z_, L in ((0, .060, .100), (.022, .040, .092), (.020, .085, .080), (.046, .010, .080)): q, n0 = K.hit(h(x_, .02, z_), V(x_ * 2, 1, .10), .4); down(q, V(x_ * 3, .35, -1), L * H, .018 * H, 'head', .62, x_ > 0, m=6, n=3, name='jewel')      # a small crest, raised with the voice
# ================================================================ the cape: three rows of long feathers over the shoulders
for row, (y, z, As, L, w) in enumerate(((.470, -.030, (10, 34, 58, 82), .185, .040), (.515, -.012, (0, 22, 44, 66, 88), .165, .037), (.560, .012, (12, 34, 56, 78, 100), .135, .032))):
    for i, a in enumerate(As): q, _ = K.hit(V(0, y, z), V(np.sin(D(a)), .10, -np.cos(D(a))), .4); down(q, V(.30 * np.sin(D(a)), -.74, -.62 * np.cos(D(a)) - .22), L, w, 'chest', .20 + .05 * row, a > 1, m=8, n=5, name=('cape', 'capeb')[(i + row) % 2])
# ================================================================ small wings, let down as if she held up a skirt
NW = unit(V(.86, .40, .10)); W0 = WR + V(.030, -.040, -.060)
for k in range(8): a = k / 7.; d = unit(lerp(V(.44, -.16, -.90), V(.42, -.88, -.30), a)); L = lerp(.36, .19, a); o = W0 + V(.0, -.010, .012) * k * .8; quill('quill', [o, o + d * L * .5 + NW * .020, o + d * L - NW * .006], NW + V(0, 0, .02 * k), .034, 'waR', cup=.25, m=9, q=5, mirror=True)
for k in range(7): a = k / 6.; d = unit(lerp(V(.40, -.20, -.90), V(.36, -.92, -.22), a)); L = lerp(.20, .13, a); o = W0 + NW * .014 + V(0, -.008, .016) * k * .8 + V(0, .012, .012); quill('quillb', [o, o + d * L * .5 + NW * .014, o + d * L], NW, .030, 'waR', cup=.25, m=7, q=5, mirror=True)
for k in range(6): a = k / 5.; d = unit(lerp(V(.34, -.26, -.90), V(.26, -.95, -.16), a)); o = W0 + NW * .024 + V(0, -.004, .019) * k * .8 + V(0, .030, .022); quill(('jewel', 'jewelb')[k % 2], [o, o + d * .045 + NW * .008, o + d * .088], NW, .021, 'waR', cup=.25, m=5, q=3, mirror=True)
# ================================================================ the voice: ripples before the open beak, a ring of seven petals in them, and what flies on
K.hard2([h(0, -.006, .150), h(0, -.008, .190), h(0, -.010, .226), h(0, -.006, .250)], [.0085, .0095, .0070, .0010], 'tongue', 'jaw', mirror=False, n=12, seg=8, flat=1.)
POSE = dict(chest=[D(-9), D(-2), 0], head=[D(-6), D(-24), D(-3)], jaw=[D(15), 0, 0], waR=[D(6), 0, D(10)], waL=[D(6), 0, D(-14)], tail0=[D(7), D(-2), D(3)], tail1=[D(-2), 0, D(1)], l0aR=[D(9), 0, 0], l0aL=[D(9), 0, 0])
def posed(p): Rx = lambda k: rot(*np.degrees(POSE[k])); hp = h(0, -.10, -.05); return TC + Rx('chest') @ (hp - TC + Rx('head') @ (p - hp))
def song_line(p): q = posed(p); return catmull([q, q + V(-.150, .030, .120), V(-.420, q[1] + .02, q[2] - .10), V(-.560, .660, .060), V(-.560, .560, -.140)], 60)
BD = unit(V(0, .02, 1)); BT = h(0, -.012, .312); B('note', 'head', BT + BD * .10); R_ = align(BD)
BO = unit(BD * .62 + CAM * V(.9, 0, .5))
for k, (z, r) in enumerate(((.085, .078), (.160, .132))): disc('wave', BT + BD * z, BO, r, [('note', np.ones(1))], k=3, seg=20)
for i in range(7): g = i / 7 * TAU + .22; e = R_[:, 0] * np.cos(g) + R_[:, 2] * np.sin(g); c = BT + BD * .100; quill(('notea', 'noteb', 'notec')[i % 3], [c + e * .066, c + e * .098 + BD * .010, c + e * .134 + BD * .030], BD - e * .3, .021, 'note', cup=.3, m=6, q=3)
PT = song_line(BT + BD * .15); PTT = unit3(np.gradient(PT, axis=0)); NO = 8
for i in range(NO):      # orb0..: the game lets them circle round her
    u = (i + .4) / NO; j = int(u * 59); p = PT[j] + rg.normal(0, .018, 3); s_ = lerp(.050, .150, u); d = unit(PTT[j] + rg.normal(0, .25, 3)); n_ = unit(CAM + rg.normal(0, .35, 3)); B(f'orb{i}', 'root', p); quill(('notec', 'notea', 'noteb')[i % 3], [p - d * s_ * .5, p + n_ * s_ * .10, p + d * s_ * .5], n_, s_ * .26, f'orb{i}', cup=.35, m=7, q=5, twist=rg.uniform(-.5, .5))
X_ = np.tile(np.linspace(-1, 1, 3)[None], (60, 1)); U_ = np.tile(np.linspace(0, 1, 60)[:, None], (1, 3)); Nn = unit3(CAM - PTT * (PTT @ CAM)[:, None]); Sd = np.cross(PTT, Nn); sheet('stream', PT[:, None] + Sd[:, None] * (np.linspace(.030, .085, 60)[:, None] * X_)[..., None], np.tile(Nn[:, None], (1, 3, 1)), U_, X_ * .5 + .5, [('root', np.ones_like(U_))])
sprite(BT + BD * .050, .040, 'note', 'light'); [sprite(PT[int(j)] + rg.normal(0, .04, 3), r, 'root') for j, r in ((10, .014), (22, .020), (33, .015), (46, .024))]
# ================================================================ painting
def paint():
    M = {m: (np.zeros((z, z, 4)), np.zeros((z, z, 3))) for m, z in SZ.items()}
    for k, (name, cs, li) in enumerate(((n_, *q_) for n_, q_ in zip(('fana', 'fanb', 'fanc', 'fand', 'ringa', 'ringb', 'ringc', 'ringd'), 2 * ((['#171f66', '#2140bc', '#3566ea', '#5a96fc', '#a4d0ff'], '#d8f4ff'), (['#33207e', '#5a35c0', '#8a5cea', '#b996fa', '#e6d4ff'], '#f4ecff'), (['#1c4a9c', '#2f86dc', '#62bcf6', '#a4e2ff', '#e4f8ff'], '#ffffff'), (['#6a2a92', '#c04cae', '#f27cba', '#ffb4d8', '#ffe6f2'], '#fff6fb'))))):
        t, x = axes(name); ax = np.abs(x); X, Y = x * .5, (t - .775) * 4.6; r = np.hypot(X, Y) / (1., 1., 1., 1., 1.45, .80, 1.15, .60)[k]; on = k > 3; W = PchipInterpolator([0, .10, .36, .66, .84, .93, .98, 1], [.20, .34, .70, .97, .92, .66, .34, .04])(t); d = W - ax; barb = np.abs(((t * 58 - ax * 9 + .5 * nz(t, x, 8, 2, k)) % 1) - .5) * 2; col = R3(cs, t * .92 + .10 * ax + .10 * (nz(t, x, 5, 3, k + 3) - .5)) * (.90 + .14 * barb)[..., None]
        rip = sum(a_ * np.exp(-((r - q) / .013) ** 2) for q, a_ in ((.12, .80), (.24, .62), (.38, .40), (.54, .22))) * smooth(.0, .06, d); eye = np.exp(-(r / .052) ** 2); rib = np.exp(-(x / .045) ** 2) * smooth(.76, .60, t) * smooth(.0, .10, t); rim = np.exp(-((d - .045) / .030) ** 2) * smooth(.12, .5, t); lt = np.clip((rip + eye) * on + .65 * rib + .55 * rim, 0, 1); c = mix(col, hexc(li), lt * .85); put(M, name, c, (d > 0) * 1., col * (.10 + .16 * t)[..., None] + hexc(li) * (lt * .42)[..., None])
    for k, (name, cs, li) in enumerate((('cape', ['#3a2590', '#6a45cc', '#8f6cf0', '#6fc0ff'], '#dff4ff'), ('capeb', ['#1f2f96', '#2f58d8', '#4a90f4', '#a48cf6'], '#eef0ff'), ('quill', ['#1b2470', '#2a48bc', '#3f7cec', '#8fd0ff'], '#dff4ff'), ('quillb', ['#33249a', '#5b45d0', '#7f7cf0', '#a8c8ff'], '#eef0ff'))):
        t, x = axes(name); ax = np.abs(x); W = PchipInterpolator([0, .10, .40, .72, .90, .97, 1], [.26, .52, .90, .96, .66, .32, .04])(t); d = W - ax; barb = np.abs(((t * 26 - ax * 5 + .4 * nz(t, x, 6, 2, k + 9)) % 1) - .5) * 2; col = R3(cs, t + .06 * ax) * (.86 + .22 * barb)[..., None]; rib = np.exp(-(x / .07) ** 2) * smooth(.95, .7, t); rim = np.exp(-((d - .07) / .05) ** 2) * smooth(.25, .7, t); lt = np.clip(.55 * rib + .75 * rim, 0, 1); put(M, name, mix(col, hexc(li), lt * .8), (d > 0) * 1., col * .10 + hexc(li) * (lt * .22)[..., None])
    for k, (name, cs) in enumerate((('jewel', ['#1f5fd0', '#3fa4f6', '#a8ecff']), ('jewelb', ['#3a3ac0', '#6a7cf4', '#c4d8ff']))):      # a cut stone: two sides that catch different light
        t, x = axes(name); ax = np.abs(x); W = PchipInterpolator([0, .18, .55, .85, 1], [.40, .86, .92, .50, .04])(t); d = W - ax; col = R3(cs, t * .9 + .12 * (x > 0)) * np.where(x > 0, 1.10, .84)[..., None]; rim = np.exp(-((d - .10) / .06) ** 2); rib = np.exp(-(x / .06) ** 2); lt = np.clip(.8 * rim + .5 * rib, 0, 1); put(M, name, np.clip(mix(col, hexc('#e8faff'), lt * .7), 0, 1), (d > 0) * 1., col * .20 + hexc('#bfeaff') * (lt * .30)[..., None])
    for k, (name, cs) in enumerate((('notea', ['#6fc0ff', '#a8e6ff', '#ffffff']), ('noteb', ['#f27cba', '#ffc0e0', '#fff4fa']), ('notec', ['#9a78f4', '#cdb6ff', '#f8f2ff']))):
        t, x = axes(name); ax = np.abs(x); W = PchipInterpolator([0, .14, .45, .74, .92, 1], [.10, .44, .88, .94, .58, .03])(t); d = W - ax; col = R3(cs, t * .8 + .25 * ax); rim = np.exp(-((d - .07) / .05) ** 2); rib = np.exp(-(x / .06) ** 2) * smooth(.9, .5, t); al = smooth(0, .035, d) * np.clip(.46 + .5 * rim + .4 * rib, 0, 1); edge = np.exp(-((d - .045) / .050) ** 2); put(M, name, mix(mix(col, hexc('#ffffff'), .35 * rib), hexc('#5a34c4'), .86 * edge), np.maximum(al, smooth(0, .03, d) * .95 * edge), mix(col * .55, hexc('#7a4ae0') * .55, edge))      # a violet rim, so that a tone also stands on light ground
    t, x = axes('wave'); X, Y = x, 1 - 2 * t; r = np.hypot(X, Y); a = np.arctan2(Y, X); R_l = .86 + .055 * np.cos(a * 7); al = .95 * np.exp(-((r - R_l) / .018) ** 2) + .40 * np.exp(-((r - R_l + .085) / .014) ** 2) + .16 * smooth(R_l, R_l - .35, r) * smooth(.35, .75, r) * (r < R_l); c = R3(['#5a5ce0', '#7a46d6', '#b04ec0'], .5 + .5 * np.sin(a * 1. + .6)); put(M, 'wave', c, np.clip(al, 0, 1) * .90, c * .60)
    t, x = axes('stream'); ax = np.abs(x); g = sum(np.exp(-((x - .62 * q * np.sin(t * 9 + q * 1.4)) / .045) ** 2) for q in (-1, -.5, 0, .5, 1)); c = R3(['#5f7cf0', '#8a5ae0', '#cc5cc0'], t); put(M, 'stream', c, np.clip(g * .60, 0, .8) * smooth(0, .12, t) * smooth(1., .80, t) * smooth(1., .8, ax), c * .55)      # the staff on which the notes are written
    t, x = axes('light'); r = np.hypot(x, 2 * t - 1); g = .55 * np.exp(-(r / .16) ** 2) + .36 * np.exp(-(r / .40) ** 2); c = R3(['#ffffff', '#d8f0ff', '#b9a8ff', '#8f7cf0'], r * 1.3); put(M, 'light', c, np.clip(g, 0, 1) * smooth(1., .75, r), c)
    t, x = axes('spark'); y = 2 * t - 1; r = np.hypot(x, y); g = np.exp(-(r / .10) ** 2) + .7 * np.exp(-(np.abs(x) / .025 + np.abs(y) / .34)) + .7 * np.exp(-(np.abs(y) / .025 + np.abs(x) / .34)); c = R3(['#ffffff', '#e4f4ff', '#c4b4ff'], r * 1.5); put(M, 'spark', c, np.clip(g, 0, 1) * smooth(1., .7, r), c)
    U8 = lambda a: (srgb(np.clip(a, 0, 1)) * 255 + .5).astype(np.uint8); return {m: (Image.fromarray(np.dstack([U8(q[0][..., :3]), (np.clip(q[0][..., 3], 0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), Image.fromarray(U8(q[1]))) for m, q in M.items()}
borrow(G_, 'fairy_03', 'extra', change={'extra': [("('leafm', 'wingm', 'glow')", "('petalm', 'glow')")]}); K.extra = [extra]; _wg = kit_.write_glb; borrow(G_, 'fairy_03', 'write_glb'); kit_.write_glb = write_glb
# ================================================================ the coat under the feathers
def m_tint(A, N, q, P): z = tint(P); ks = list(COL); c = np.array([hexc(COL[k]) for k in ks]); return np.ones(len(A)), c[np.array([ks.index(k) for k in z])], .05
def m_legs(A, N, q, P): d, j = LL.query(A); s_ = np.abs((A[:, 1] * 150) % 1 - .5) * 2; return (d < .024) * smooth(32, 35, j), ramp(['#343c8a', '#4a56ac'], s_ * .6 + .2), .04
def m_rim(A, N, q, P): x, y = eyexy(A); return smooth(1.10, 1.02, np.hypot(x / .98, y / .92)) * (np.linalg.norm(q, axis=1) < .4) * (q[:, 2] > -.02), '#161a4c', 0.
def m_throat(A, N, q, P): d = BT - P; r = np.linalg.norm(d, axis=1); return smooth(.26, .04, r) * np.clip((N * d).sum(1) / r + .25, 0, 1) * .16, '#8fc0ff', .20      # the light of the note on throat and brow
K.coat('#3a6ae6', '#5cb8fa', '#edf3ff', 'feather', .022, .3, tone=.06, gap=.08, nose=None, mouthc='#2a3184', marks=[m_tint, m_legs, m_rim, m_throat])
# ================================================================ the pose: leaning back, throat out, one long high note
K.pose = POSE
from fairykit import follow; follow(K)      # the fur bends with the skin
from wonder import wonder
wonder(K, trace='ripples', power='note', reach=.14)
K.save(tris=26000)
