"""FAIRY 11, stage 1. HEDGELIN, a cream-faced bean with a back full of tight green buds, so shy that it is usually seen as a ball.
ONE IDEA: he hides behind his ONE bud: a round bean sitting on its bottom, huge head without a neck, tiny pink feet in the air,
both short paws drawing one big closed bud on its bent stalk down before his nose, and he peeps past it with both eyes free.
CLEAR MARK of the family: the cream face with the large shy brown eyes, hedgehog spines turning green, the bud. No held rose yet.
The face, eyes, coat painting, leaves, roses and spines are those of fairy_11.py, taken from that file as it is."""
import sys, os, textwrap; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from lightkit2 import *
import hero as hero_
from eyes import alive
# ================================================================ SHARED (fairy_11_s2 runs this part too)
GREY = bool(os.environ.get('GREY'))
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fairy_11.py')).read()
def piece(a, b_, change=()):
    """Runs a piece of the grown one's file (from the text a up to the text b_), also out of the inside of a function."""
    i = SRC.index(a); c = SRC[i:SRC.index(b_, i)]
    for p, q in change: assert p in c, f'piece: not found: {p}'; c = c.replace(p, q)
    exec(compile(textwrap.dedent(c), 'fairy_11', 'exec'), globals())
def eyed(P): d = P - K.ep; return np.hypot(d @ EDX['u'], (d @ EDX['v']) * 1.10) / EDX['z'] + 9. * (np.abs(d @ K.ed) > .10)
MUZZLE = 0.
ROSE = (.50, .68); SCALP = '#5e6232'; LIGHT = None; PETAL = (); LEVEL = 0.
def head_and_face(eye_size, ear_k=1.):
    """The grown one's head, eyes, mouth and ears, K.H times as large; young eyes are bigger."""
    global EDX, MT, EC, ER
    k = eye_size / .057; K.nz = .24
    e_('head', (0, .022, -.028), (.202, .188, .178), .06); e_('head', (0, .052, .052), (.134, .098, .096), .08); e_('head', (.106, -.068, .035), (.112, .092, .108), .07)
    c_('head', (0, -.044, .080), (0, -.054, .198), .078, .041, .055); c_('head', (0, -.054, .198), (0, -.050, .290 + MUZZLE), .041, .022, .028); e_('head', (0, -.045, .298 + MUZZLE), (.023, .021, .022), .016); e_('jaw', (0, -.118, .080), (.078, .042, .092), .045)
    K.seat_eye((.099, -.006, .135), (.42, .03, .91), 3, eye_size, [(-.98, -.04), (-.76, .52), (-.14, .86), (.54, .80), (.98, .34), (.96, -.26), (.52, -.72), (-.16, -.84), (-.76, -.56)], ball=(.066 * k, .064 * k, .052 * k), sink=.0545 * k, socket=(.067 * k, .063 * k, .028 * k), so=.026 * k)
    K.eyelid((0, 1, 2, 3, 4), .23, .0062, .0, .016); K.eyelid((5, 6, 7, 8), -.14, .0060, .0, .010)
    MO = K.drop(b.arrays(), [h(*p) for p in catmull([V(0, -.077, .266 + MUZZLE), V(.011, -.077, .256 + MUZZLE * .8), V(.022, -.076, .236 + MUZZLE * .4), V(.031, -.074, .216)], 14)], unit(V(.30, -.55, .80)))
    MT = cKDTree(catmull(MO, 90)); e = ear_k
    K.pair('ea', 'head', h(.130, .140, -.040)); EC = h(.158, .183, -.035); ER = rot(-6, 24, -30); b.cap('eaR', h(.112, .120, -.045), h(.145, .165, -.040), .046 * H * e, .040 * H * e, .03); b.ell('eaR', EC, V(.052, .055, .024) * H * e, .020, ER); b.ell('eaR', EC + ER @ V(0, .004, .026) * H, V(.034, .037, .017) * H * e, .010, ER, -1)
    EDX = K.dec[0]
def colours(mouth=()):
    """The grown one's coat painting with this creature's own body colours (body_colour), then nose and eyes."""
    global ARMS, BODY
    A_ = b.arrays(); m = np.isin(A_[:, 1], [b.names[q] for q in ('faR', 'fbR', 'fcR')]) & (A_[:, 21] > 0); ARMS, BODY = A_[m], A_[~m]
    piece('def q_spine(P):', 'def coat(A, N, q, P):', [('q = P - HC', 'q = (P - HC) / H')])
    c = SRC[SRC.index('def coat(A, N, q, P):'):SRC.index('K.coatfn = coat')]
    c = c[:c.index('    haz = ramp(')] + '    c, paw, bel = body_colour(A, N, q, P, w)\n' + c[c.index('    # the face'):]
    for p, q in (('np.linalg.norm(A - EC, axis=1))', 'np.linalg.norm(A - EC, axis=1) / H)'), ('* V(1, .9, 0), axis=1))', '* V(1, .9, 0), axis=1) / H)')): assert p in c; c = c.replace(p, q)
    for p, q in mouth: assert p in c; c = c.replace(p, q)
    c = c.replace('.318)', f'{.318 + MUZZLE})')
    exec(c, globals()); K.coatfn = coat; K.furtip = .05
    piece('def paint(A, N, q, P):', '# ---------------------------------------------------------------- nose, claws')
    K.pal('nose', ['#1c0c14', '#321620', '#54282f'], rough=.10); K.pal('glint', ['#fff8ee'], glow=.55, rough=.2)
    piece('def ellipsoid(c, r', 'ellipsoid(h(0, -.034, .315)')
    piece('ellipsoid(h(0, -.034, .315)', "K.pal('claw'", [("K.pal('glint', ['#fff8ee'], glow=.55, rough=.2); ", ''), ('h(0, -.034, .315)', f'h(0, -.034, {.315 + MUZZLE})'), ('h(-.010, -.017, .336)', f'h(-.010, -.017, {.336 + MUZZLE})'), ('(.030, .026, .025)', '(.030 * H, .026 * H, .025 * H)'), ('(.0095, .0058, .004)', '(.0095 * H, .0058 * H, .004 * H)')])
    K.pal('claw', ['#c89a84', '#f0d8c4'], rough=.5)
    piece('def eye(x, y, shape, **k):', 'hero_.eye_paint = eye'); hero_.eye_paint = eye
    piece('def lid_ring():', 'lid_ring()\n# ===')
    lid_ring()
NIGHTY = -1.           # the young carry their leaves and buds in daylight colours
def plants():
    """Leaves, sprigs, roses, stalks and single spines of the grown one."""
    piece("    K.pal('thorn', ", '    def mark():', [('p[1] < .46 + .14 * rg.random()', 'p[1] < NIGHTY + .14 * rg.random()'), *PETAL])
    piece('    def rose(c, up, R', '    def onback(d', [('c[1] < .56', 'c[1] < NIGHTY')])
    piece('    def spine_tex(', '    def onhead(d):')
    K.pal('thorn', ['#6a6a30', '#a8a860', '#e8dca8', '#fff0cc'], rough=.7, glow=(.0, .05)); K.pal('thorn2', ['#5a5428', '#94904c', '#dcd098', '#f8e8c0'], rough=.7)
def far_edge(spots):
    """Short broad cones in the coat's colour, their own material: the jagged outline that is left in the far model."""
    G.tex('qA', 32, 128, spine_tex('#8a6a48', '#c4a47c', '#d8bc92'), True, 'quill'); G.tex('qG', 32, 128, spine_tex('#847048', '#bcb07a', '#cccc90'), True, 'quill')
    for p, n, L, bone, pic, lift in spots:
        n = unit(V(*n)); f = V(0, -.22, -1.); d = unit(f - n * (f @ n) + n * lift + V(0, -.12, 0)); e1 = unit(np.cross(d, V(.3, 1., .1))); e2 = np.cross(d, e1); a = np.arange(5) / 4. * TAU; ring = e1 * np.cos(a)[:, None] + e2 * np.sin(a)[:, None] * .7
        p = V(*p) - n * .010; G.sheet(pic, np.array([p + ring * .021, p + d * L + ring * .002]), bone, ring[None] * np.ones((2, 1, 1)))
    print('quills', len(spots))
def finish_up(res, tris, power, reach=.20):
    global _atlas
    wonder_ = __import__('wonder').wonder; wonder_(K, trace='none', power=tuple(power), reach=reach)
    fin = K.finish
    def finish(*a, **k): k.update(res=res, tris=tris); return fin(*a, **k)
    K.finish = finish
    piece("G.cut = ('hair', 'quill')", 'if G.sh or G.t: G.install()')
    G.install(); K.save(res=res, tris=tris, head_tex=2.6)
    import json; J_ = json.load(open(sys.argv[1] + '.json')); J_.update(lid='#9a7b58', whole=['quill']); json.dump(J_, open(sys.argv[1] + '.json', 'w'))
# ================================================================ SHARED END
K = Lit('fairy_11_s1'); G = Glow(K); b = K.b; B = b.bone; h = K.h; c_, e_ = K._c, K._e; rg = np.random.default_rng(111)
# ================================================================ the body: one round bean sitting down, the head half of him
H = K.H = .80; K.S, K.L = .28, .18; K.alive = .05; K.shade = (.80, .66, .66); HC = K.hc = V(0, .340, .060); K.nk = [V(0, .250, .000), V(0, .290, .030)]; K.nb = K.nk[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .12, -.03]); B('spine', 'hips', [0, .17, -.05]); B('chest', 'spine', [0, .21, -.02]); B('neck', 'chest', K.nk[0]); B('head', 'neck', h(0, -.13, -.07)); B('jaw', 'head', h(0, -.10, .03))
b.ell('hips', [0, .158, -.035], [.190, .160, .180], .10); b.ell('spine', [0, .250, -.095], [.200, .195, .165], .09); b.ell('chest', [0, .210, .030], [.150, .125, .115], .07)
BK = [V(.095, .120, .010), V(.185, .085, .090), V(.212, .050, .150), V(.240, .112, .196)]; FR = [V(.128, .212, .150), V(.182, .180, .214), V(.162, .170, .278), V(.124, .184, .332)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
FU = unit(BK[3] - BK[2]); FS = unit(np.cross(FU, V(0, 0, 1))); FN = unit(V(0, 0, 1) - FU * FU[2])
b.cap('baR', BK[0], BK[1], .072, .052, .035); b.cap('bbR', BK[1], BK[2], .048, .034, .020); b.cap('bcR', BK[2], BK[3] - FU * .016, .030, .027, .014)
TOE = [BK[3] + FS * (i - 1.5) * .0222 + FU * (.030 - .005 * abs(i - 1.5)) + FN * .004 for i in range(4)]
b.cap('faR', FR[0], FR[1], .060, .052, .025); b.cap('fbR', FR[1], FR[2], .050, .042, .012); ax_ = unit(FR[3] - FR[2]); b.cap('fcR', FR[2], lerp(FR[2], FR[3], .75), .038, .036, .010); PAW = lerp(FR[2], FR[3], .80); b.ell('fcR', PAW, [.040, .036, .038], .008)
for i in range(3): q = PAW + V((i - 1) * .006, (i - 1) * .020, -.003 * abs(i - 1)) + ax_ * .020; b.cap('fcR', q, q + ax_ * .012, .0140, .0125, .005)
head_and_face(.066, .95)
K.claws = []; K.nos = []; K.tail = [V(0, .12, -.2), V(0, .12, -.3)]; K.nline = catmull([V(0, .20, 0), *K.nk, h(0, 0, -.03)], 60); K.bline = catmull([K.nk[0], V(0, .18, -.08), V(0, .12, -.15)], 60); K.freeze()
def body_colour(A, N, q, P, w):
    y = A[:, 1]; c = ramp(['#5a4430', '#7a6044', '#9c825c', '#bca478', '#d0ba90'], (y - .02) / .42 + .14 * w + .10 * N[:, 1])
    arm = smooth(.007, -.007, field(ARMS, A) - field(BODY, A))
    bel = smooth(1.15, .72, np.linalg.norm((A - V(0, .165, .15)) / V(.15, .16, .13), axis=1) + .5 * w) * (1 - arm); c = mix(c, ramp(['#e0b890', '#f6dcb6', '#fff0d0'], (y - .06) / .22 + .2 * w), bel)
    bk = np.maximum(smooth(-.01, -.08, A[:, 2] - .09 * smooth(.10, .20, A[:, 0])), smooth(.02, -.03, q_spine(P))) * smooth(.03, .08, y); c = mix(c, ramp(['#384020', '#4c5428', '#667038'], (y - .1) / .4 + .2 * w), bk * .9)
    paw = np.maximum(arm * smooth(.050, .038, np.linalg.norm(A - PAW - ax_ * .012, axis=1)), smooth(.095, .055, np.linalg.norm(A - lerp(BK[2], BK[3], .6), axis=1))); c = mix(c, ramp(['#b86a5c', '#dc9488', '#f4bcac'], .5 + .4 * N[:, 1] + .6 * w), paw)
    return c, paw, bel
colours([('+ .007 * smooth(.010, .032, P[:, 0])', '+ .0050 * smooth(.008, .030, np.abs(P[:, 0]))')])
K.pal('foot', ['#d8887c', '#e89a8c', '#f0a898'], rough=.6); K.pal('pad', ['#c04a66', '#d8607a'], rough=.45); K.pal('toenail', ['#e8d0b8', '#fff0dc'], rough=.35)
def blob(c, rad, pal, bone, sg, seg=10, n=7):
    """A smooth ellipsoid along the foot's own axes: across, forward, sole."""
    a = np.linspace(-np.pi / 2, np.pi / 2, n); d = np.arange(seg + 1) / seg * TAU; o = np.stack([np.outer(np.cos(a), np.cos(d)) * rad[0], np.outer(np.sin(a), np.ones(seg + 1)) * rad[1], np.outer(np.cos(a), np.sin(d)) * rad[2]], 2).reshape(-1, 3)
    v = (V(*c) + o @ np.stack([FS, FU, FN])) * V(sg, 1, 1); i, j = [z.ravel() for z in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; q = i * (seg + 1) + j; f = np.concatenate([np.c_[q, q + 1, q + seg + 1], np.c_[q + 1, q + seg + 2, q + seg + 1]])
    g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - v.mean(0))).sum() > 0 else f[:, ::-1]; G._part(v, f, np.repeat(np.linspace(0, 1, n), seg + 1), np.zeros(len(v)), pal, bone, False)
for sg, sd in ((1, 'R'), (-1, 'L')):
    blob(BK[3] - FU * .014, (.038, .034, .029), 'foot', 'bc' + sd, sg, 14, 9)
    for i, q in enumerate(TOE):
        blob(q, (.0122, .0145, .0125), 'foot', 'bc' + sd, sg, 12, 8)
        blob(q + FN * .0118, (.0068, .0076, .0040), 'pad', 'bc' + sd, sg, 8, 5)
        G.tube([(q + FU * .011) * V(sg, 1, 1), (q + FU * .017 + FN * .001) * V(sg, 1, 1), (q + FU * .022 + FN * .004) * V(sg, 1, 1)], [.0032, .0022, .0004], 'toenail', 'bc' + sd, n=4, seg=5)
    blob(BK[3] - FU * .016 + FN * .0285, (.022, .018, .0075), 'pad', 'bc' + sd, sg, 12, 7)
# the bud is a little lantern: its warm light lies on nose, chin and paws
K.pal('nose', ['#c85410', '#34101a', '#280c16'], rough=.10, glow=(.30, 0.))
def LIGHT(c, P):
    Q = P.copy(); hd_ = (np.linalg.norm((P - HC) / H, axis=1) < .31) & (np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - PAW, axis=1) > .065)
    t_, M_ = world(K, CH + [PB('neck'), PB('head')], V(0, 0, 0)); Q[hd_] = P[hd_] @ M_.T + t_
    for sg, sd in ((1, 'R'), (-1, 'L')):
        F_ = V(sg, 1, 1); m = (~hd_) & (P[:, 0] * sg > .03) & (np.linalg.norm(P - lerp(FR[2], FR[3], .6) * F_, axis=1) < .085)
        t_, M_ = world(K, CH + [(n + sd, b.bones[b.names[n + sd]][2]) for n in ('fa', 'fb', 'fc')], V(0, 0, 0)); Q[m] = P[m] @ M_.T + t_
    N = grads(K.base, P); t_, M_ = world(K, CH + [PB('neck'), PB('head')], V(0, 0, 0)); N[hd_] = N[hd_] @ M_.T
    for sg, sd in ((1, 'R'), (-1, 'L')):
        m = (~hd_) & (P[:, 0] * sg > .03) & (np.linalg.norm(P - lerp(FR[2], FR[3], .6) * V(sg, 1, 1), axis=1) < .085); t_, M_ = world(K, CH + [(n + sd, b.bones[b.names[n + sd]][2]) for n in ('fa', 'fb', 'fc')], V(0, 0, 0)); N[m] = N[m] @ M_.T
    d_ = BUD + V(0, -.060, -.012) - Q; r_ = np.linalg.norm(d_, axis=1) + 1e-6; face_ = np.clip(.68 + .65 * (d_ * N).sum(1) / r_, 0, 1)
    k = np.clip(2.6 * np.exp(-(r_ / .134) ** 2) * face_ - .07, 0, 1)
    return mix(c, np.clip(c * V(1.10, .66, .30) + V(.40, .12, .0), 0, 1), k), .55 * k
for i in range(3):      # short claws on the little paws
    q = PAW + V((i - 1) * .006, (i - 1) * .020, -.003 * abs(i - 1)) + ax_ * .040; G.tube([q - ax_ * .006, q + ax_ * .006, q + ax_ * .014 + V(0, -.006, 0)], [.0060, .0044, .0007], 'claw', 'fcR', n=4, seg=5, mirror=True)
K.pose = dict(head=[D(7), D(8), D(9)], eaR=[D(-14), 0, D(-16)], eaL=[D(-8), 0, D(12)])
PB = lambda n: (n, b.bones[b.names[n]][2]); CH = [PB('hips'), PB('spine'), PB('chest')]
NOSE = world(K, CH + [PB('neck'), PB('head')], h(0, -.034, .315))[0]; BUD = NOSE + V(.014, -.030, .046)      # the bud hangs before his nose, wherever the head is turned
for s_ in (1, -1): plant(K, 'f', FR, V(BUD[0] * .6 + s_ * .078, BUD[1] - .078, BUD[2] - .028), s_, CH, unit(V(-s_ * .60, .35, .60)))
def garden():
    K.pal('tuft', ['#84694a', '#98805c', '#ac946c'], rough=.92)
    # ------------------------------------------------------------ the one bud: its stalk comes up out of his back, bends over his shoulder and hangs before his nose
    crown = K.hit(HC, unit(V(-.20, 1., -.05)), .45)[0]; TOP = world(K, CH + [PB('neck'), PB('head')], crown)[0] - V(0, .020, 0)
    C = catmull([TOP, V(-.170, .590, .155), V(-.268, .555, .270), V(-.285, .448, .355), V(-.205, .355, .392), BUD + V(-.075, .034, .004), BUD + V(0, .006, 0)], 30); G.tube(C, [.0125, .0085], 'stem', 'chest', seg=6)
    for i in (6, 11): T_ = unit(C[i + 1] - C[i - 1]); o = unit(np.cross(T_, V(0, 0, 1))); o = o if o[1] > 0 else -o; thorn(C[i] + o * .006, o, -T_, .022, .0050, 'chest', 'thorn2')
    leaf(C[9], (-.85, .45, .1), (.1, .4, 1), .095, .038, 'chest', 'leafa')
    def bud_tex(t, x):
        w = nz(t, x, 3., 3., 41, 3) - .5; c = ramp2(['#b81e5c', '#c8246a', '#d0306e', '#b01860', '#7c0848'], t * .95 + .12 * w); edge = smooth(.40, .92, np.abs(x))
        c = mix(c, hexc('#4a0230'), edge * .95); h_ = np.exp(-((t - .62) / .24) ** 2) * (1 - edge) ** 1.5; c = mix(c, hexc('#f07a10'), np.clip(h_ * 1.25, 0, 1)); e = hexc('#ff9a08') * np.clip(h_ * 1.15, 0, 1)[..., None] + c * .03; return c, 1. + 0 * t, e
    def core_tex(t, x):
        c = ramp2(['#c04a10', '#ff8c08', '#ffb818', '#ffa008', '#e05810'], t); return c, 1. + 0 * t, c * .85
    G.tex('core', 16, 64, core_tex, True)
    G.tex('budL', 64, 128, bud_tex, True)
    AX = unit(V(0, -1, .16)); e1 = unit(np.cross(AX, V(0, 0, 1))); e2 = np.cross(e1, AX); LEN = .140; U = [0, .10, .24, .40, .58, .76, .90, 1.]; RR = [.016, .042, .056, .058, .047, .030, .014, .001]
    def around(u, a, k=1.): u, a = np.broadcast_arrays(u, a); r = np.interp(u, U, RR) * k; return BUD + AX * (u * LEN)[..., None] + (e1 * np.cos(a)[..., None] + e2 * np.sin(a)[..., None]) * r[..., None]
    uu, vv = np.meshgrid(np.linspace(0, 1, 9), np.linspace(-1, 1, 6), indexing='ij'); half = np.interp(uu, [0, .25, .5, .75, .9, 1], [.80, .74, .57, .56, .56, .55])
    cu, ca = np.meshgrid(np.linspace(.05, .97, 9), np.linspace(0, TAU, 17), indexing='ij'); G.sheet('core', around(cu, ca, .84), 'chest', t=cu, x=np.cos(ca))
    for i in range(5):      # five petals wound round each other, one edge over the next
        a = i * TAU / 5 + 2.3 * uu + vv * half; G.sheet('budL', around(uu, a, (1.04 - .10 * vv) * (1 + .03 * (i % 2))), 'chest', t=uu, x=vv)
    for i in range(5):      # five narrow sepals that leave the petals near the point
        a = i * TAU / 5 + .5; G.petal([BUD + V(0, .006, 0), around(.28, a, 1.16), around(.56, a + .10, 1.20), around(.78, a + .16, 1.75)], e1 * np.cos(a) + e2 * np.sin(a), .0140, 'stem', 'chest', 'lance', cup=.25, m=9, q=3)
    ellipsoid(BUD + V(0, -.002, 0), (.022, .018, .022), 'stem', 'chest', 8, 5)
    # fur that stands a little off the arms
    for sg, sd in ((1, 'R'), (-1, 'L')):
        for p0, p1, rad, bone in ((FR[0], FR[1], .056, 'fa' + sd), (FR[1], FR[2], .047, 'fb' + sd)):
            ax = unit(p1 - p0); f1_ = unit(np.cross(ax, V(0, 0, 1))); f2_ = np.cross(ax, f1_)
            for i, t_ in enumerate((.12, .34, .56, .78, .98)):
                for j in range(11):
                    a = (j + .5 * (i % 2)) / 11 * TAU; o = f1_ * np.cos(a) + f2_ * np.sin(a)
                    if o[0] < -.3: continue
                    q = lerp(p0, p1, t_) + o * (rad * .92); G.petal([q * V(sg, 1, 1), (q + ax * .013 + o * .003) * V(sg, 1, 1), (q + ax * .026 + o * .003) * V(sg, 1, 1)], o * V(sg, 1, 1), .0048, 'tuft', bone, 'lock', cup=.3, m=4, q=3)
    # ------------------------------------------------------------ short soft spines, turning green
    DC = V(0, .17, -.05)
    def onhead(d):
        p, n = K.hit(HC, d, .45); q = (p - HC) / H
        if q_spine(p[None])[0] > -.030 or (q[1] < .012 and q[2] > -.075) or q[1] < -.13 or np.linalg.norm(p - EC * V(np.sign(p[0]), 1, 1)) < .060 * H: return
        front = smooth(-.08, .03, q[2]); one(p, n + rg.normal(0, .05, 3), rg.uniform(.048, .062) + .014 * (1 - front), .0092, 'head', 'hdG' if rg.random() < .55 else 'hdA', .55 + .25 * front)
    rows(HC, .028, .034, onhead)
    def onedge(d):
        p, n = K.hit(HC, d, .45); q = (p - HC) / H; v = q_spine(p[None])[0]
        if v > .003 or v <= -.030 or (q[1] < .012 and q[2] > -.075) or q[1] < -.13 or np.linalg.norm(p - EC * V(np.sign(p[0]), 1, 1)) < .054 * H: return
        soft(p, n + rg.normal(0, .08, 3), rg.uniform(.019, .027) + .6 * max(0., -v), .0066, 'head')
    rows(HC, .016, .018, onedge)
    AR = ARMS
    def onback(d, gap=.004):
        p, n = K.hit(DC, d, .6); x = abs(p[0])
        if p[1] < .055 or p[2] > -.035 + .11 * smooth(.10, .19, x) * smooth(.30, .18, p[1]) or np.linalg.norm((p - HC) / H) < .232 or field(AR, p[None] * V(np.sign(p[0]) if p[0] else 1, 1, 1))[0] < gap: return None
        return p, n
    def back(d):
        q = onback(d)
        if q: one(q[0], q[1] + rg.normal(0, .06, 3), rg.uniform(.050, .064), .0100, 'spine' if q[0][1] > .17 else 'hips', 'spG' if rg.random() < .6 else 'spA', .75)
    rows(DC, .0324, .0368, back)
    print('spines', COUNT[0])
    # ------------------------------------------------------------ between them small tight green buds
    K.pal('budg', ['#3c5c24', '#6c9434', '#a8c858', '#f4e4b0'], rough=.6, glow=(.02, .14))
    GA = np.pi * (3 - 5 ** .5)
    for i in range(60):
        y = 1 - 2 * (i + .5) / 60; r = (1 - y * y) ** .5; q = onback(V(np.cos(i * GA) * r, y, np.sin(i * GA) * r), .012)
        if not q: continue
        p, n = q; u = unit(n + V(0, .5, 0) + rg.normal(0, .18, 3)); s_ = rg.uniform(.9, 1.2); bone = 'spine' if p[1] > .17 else 'hips'; a = p + u * .034
        G.tube([p - n * .006, a], [.0060, .0050], 'stem', bone, n=3, seg=4)
        G.lathe(a, u, [(r_ * s_, y_ * s_) for r_, y_ in ((.004, -.004), (.017, .006), (.020, .018), (.014, .032), (.0015, .044))], [.0, .2, .5, .75, 1.], 'budg', bone, seg=8)
        e1 = unit(np.cross(u, V(.3, .1, 1))); e2 = np.cross(u, e1)
        for j in range(3): o = e1 * np.cos(j * 2.1) + e2 * np.sin(j * 2.1); G.petal([a, a + o * .020 * s_ + u * .008, a + o * .016 * s_ + u * .030 * s_], o, .009 * s_, 'stem', bone, 'lance', cup=.2, m=3, q=3)
    spots = []
    def edge(d):
        q = onback(d)
        if q: spots.append((q[0], q[1], .048, 'spine' if q[0][1] > .17 else 'hips', 'qG' if rg.random() < .5 else 'qA', .55))
    rows(DC, .100, .112, edge); far_edge(spots)
plants()
if not GREY: garden()
finish_up(.0046, 12000, V(0, .26, .40))
