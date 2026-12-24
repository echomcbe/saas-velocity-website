"""ELECTRIC 10. ARACHNODE, the weaver at the exchange.
Power: the speaking thread. Every voice of the city is a broad coloured thread wound into the great globe; the one that talks lights up, lifts off the globe and swings over the weaver's head as a wave of sound with a bead of light on it. The Big Web shoots out from there.
One idea: a ball of conversations that got up on eight fine legs and listens.
Impossible body: there is no abdomen, there is a wound globe of silk, bigger than all the rest, lit from within between the bands. On top two lonely ends that never called each other have tied themselves into a bow.
Face: small, navy velvet, two large listening eyes and six small ones like a diadem, never a horror.
Differs from the class: the only ball, the only one on thin stilts, the only one in party colours; its magic is cloth and thread.
Motif: the band that goes round. 40 navy, 20 rose, 20 aqua, 20 lemon, the only thing that glows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_10'); GLOW = '#ffdd33'; F = Volt(K, ('#ffc21e', '#fff6c8')); g = np.random.default_rng(10)
H = .74; GC, GR_ = V(0, 1.30, -.34), .56
lg = lambda a, k, r1, r2, up: [(.10 * np.sin(np.radians(a)) + .05, .90, .30 + .13 * np.cos(np.radians(a))), (r1 * np.sin(np.radians(a)), up, .22 + r1 * np.cos(np.radians(a))), (r2 * .93 * np.sin(np.radians(a)), .52, .22 + r2 * .93 * np.cos(np.radians(a))), (r2 * np.sin(np.radians(a)) * 1.04, .004, .22 + r2 * np.cos(np.radians(a)) * 1.04)]
K.bug(head=((0, .965, .560), (.198, .168, .160), 0), thorax=((0, .930, .300), (.150, .115, .175), 0), abdomen=[((0, 1.000, .10), (.055, .055, .10), 30)], legs=[lg(60, 0, .66, 1.16, 1.46), lg(86, 0, .66, 1.16, 1.66), lg(114, 0, .68, 1.18, 1.62), lg(148, 0, .74, 1.28, 1.40)], legr=(.027, .0170, .0105, .0066), H=H, neck=.10, k=.015)
b, B = K.b, K.b.bone; h = K.h; K.hc = V(0, .965, .540)
b.ell('head', h(0, .10, .02), V(.200, .150, .190) * H, .06 * H); b.ell('head', h(.120, -.075, .10), V(.115, .100, .120) * H, .05 * H); b.ell('head', h(.048, -.150, .175), V(.052, .070, .055) * H, .02 * H)   # round brow, cheeks, two soft jaws
EG = unit(V(.30, .06, .95)); ER = .104 * H; K.freeze(); EC = seat(K, h(.100, .010, .02), EG, ER, .30); b.ell('head', EC - EG * ER * .30, V(1, 1, 1) * ER * 1.10, .02); K.freeze()
ball_eye(F, 'eye_', EC, EG, ER, ('#0b2a6e', '#1f8fc0', '#a8fff0'), rim='#060a20', white='#0c1238', pupil=(.62, .62), size=1.02, glow=.35)
# six small eyes, a diadem of drops
def p_gem(p, t, x, P, N): c = ramp(['#0a1238', '#1d56c8', '#59e6e0', '#f0ffff'], np.clip(.55 - .55 * N[:, 1] + .25 * N[:, 2], 0, 1)); s_ = smooth(.86, .95, N @ unit(V(-.25, .75, .75))); return mix(c, hexc('#ffffff'), s_), 0 * t, 0 * t + .5, c * .25
F.fn('gem', p_gem)
for x, y, r in ((.040, .175, .030), (.108, .185, .025), (.168, .160, .019)): p, n = K.hit(h(0, .02, 0), V(x, y - .02, .13), .3); K.ball(p + n * r * .25 * H, r * H, 'gem', 'head', True)
# ------------------------------------------------------------ the globe
B('globe', 'tail0', GC); COL = dict(navy=['#0f1a4a', '#22388a', '#3f5cc0'], rose=['#8a1f5a', '#e2508e', '#ffa8c4'], aqua=['#0a6a7c', '#22bcc4', '#9af4ea'], lemon=['#c07a0c', '#ffcf2a', '#fff3a8'], lila=['#4a2c94', '#8f6ce0', '#d4c0ff'])
def silk(cs, lit=0.):   # a skein: seventeen spun strands side by side, each with its own tone, and the light of silk running across them
    cs_ = sum(map(ord, cs[1])) % 17
    def f(p, t, x, P, N):
        u = x * 2 - 1; ns = 17; k_ = np.floor(x * ns + .5); sh = np.modf(np.abs(np.sin(k_ * 12.99 + cs_ * 7.1) * 43758.5))[0]; tw = np.sin((x * ns - .5) * 2 * np.pi + t * 900.); th = np.clip(.5 + .5 * np.cos(x * 2 * np.pi * ns), 0, 1) ** .6 * (.86 + .14 * tw); sheen = np.exp(-((np.abs(N @ unit(V(.30, .74, .60))) - .97) / .055) ** 2) + .5 * smooth(.62, .74, noise3(P, 7., 2)); n1 = noise3(P, 5., 3) - .5; c = ramp(cs, np.clip(.50 + .34 * (1 - u ** 2) - .16 + .22 * N[:, 1] + .30 * n1, 0, 1)); c = c * (.84 + .34 * sh)[:, None]; c = mix(c, hexc(cs[2]), np.clip(sheen * th * .55, 0, 1)); c = c * (1 - .62 * (1 - th))[:, None] * (1 - .55 * smooth(.80, 1., np.abs(u)))[:, None]; e = c * (.05 + lit * (.35 + .65 * th))[:, None]; return c, .0024 * th, np.full(len(t), .46), e
    return f
for n_, cs in COL.items(): F.fn('s_' + n_, silk(cs))
F.fn('s_lit', silk(['#ffb81e', '#ffe45a', '#fffbe0'], .75)); F.fn('core', lambda p, t, x, P, N: (lambda k: (mix(np.tile(hexc('#0b1236'), (len(t), 1)), hexc('#ffb43c'), k * .0), 0 * t, 0 * t + .9, hexc('#ff9a2a')[None] * 0 * k[:, None]))(0 * t)); K.ball(GC, GR_ * .985, 'core', 'globe', False)
def band(ax, off, w, lay, pal, m=96, bone='globe'):
    ax = unit(V(*ax)); a = np.linspace(0, 2 * np.pi, m); e1 = unit(np.cross(ax, V(.3, .2, 1.))); e2 = np.cross(ax, e1); X = np.linspace(-1, 1, 5); R_ = GR_ + .0075 * lay; G = []
    for x in X: o = off + x * w; q = np.sqrt(max(1e-4, 1 - (o / GR_) ** 2)); d = (e1 * np.cos(a)[:, None] + e2 * np.sin(a)[:, None]) * q + ax * (o / GR_); G.append(GC + d * (R_ + .0075 * (1 - x ** 4) - .006 * (abs(x) > .9)))
    G = np.stack(G, 1); v = G.reshape(-1, 3); f = gridf(m, 5); f = f if np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]) @ (v[f[0]].mean(0) - GC) > 0 else f[:, ::-1]; F.mesh(v, f, pal, np.repeat(np.linspace(0, 1, m), 5), np.tile(X * .5 + .5, m), bone)
GP = [((1, .15, .1), 'navy', 6, 0), ((.1, 1, .2), 'lila', 6, 0), ((.2, .1, 1), 'navy', 6, 1), ((.75, .65, .1), 'aqua', 4, .06), ((-.6, .7, .35), 'rose', 4, -.05), ((.55, -.35, .75), 'navy', 4, .10), ((-.8, .15, .6), 'lila', 3, .02), ((.18, .80, -.58), 'rose', 3, .14), ((.92, .30, .26), 'aqua', 3, -.16), ((-.30, .93, .22), 'lemon', 3, -.10), ((.62, .55, -.56), 'navy', 3, .02)]
for l, (ax, c, k, off) in enumerate(GP):
    for i in range(k): band(ax, off + (i - (k - 1) / 2) * .088, .041, l + 1, 's_' + c)
band((-.70, .48, .53), .02, .036, 12.5, 's_lit')
# ------------------------------------------------------------ the bow: two lonely ends
def strip(P, w, pal, bone, up, m=40, mirror=False):
    C = even(catmull([V(*p) for p in P], 200), m); T, S_, N_ = frames(C, up); w = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(w)), w); X = np.linspace(-1, 1, 5); G = C[:, None] + S_[:, None] * (w[:, None] * X[None])[..., None]; O = N_[:, None] * (.10 * w[:, None] * (1 - X[None] ** 2))[..., None]; f = gridf(m, 5)
    for sg in (1, -1): F.mesh((G + O + N_[:, None] * .004 * sg).reshape(-1, 3), f if sg < 0 else f[:, ::-1], pal, np.repeat(np.linspace(0, 1, m), 5), np.tile(X * .5 + .5, m), bone, mirror)
top = GC + V(0, GR_ + .055, .06); B('veil1', 'globe', top); u_ = lambda x, y, z: top + V(x, y, z)
for sx, c in ((1, 's_lemon'), (-1, 's_rose')):
    strip([u_(.01 * sx, 0, .02), u_(.16 * sx, .16, .05), u_(.36 * sx, .27, .02), u_(.47 * sx, .16, -.02), u_(.36 * sx, .03, -.02), u_(.16 * sx, .0, 0), u_(.0, 0, -.01)], [.035, .075, .098, .100, .090, .060, .035], c, 'veil1', (0, 0, 1) if False else (0, 1, 0))
    strip([u_(0, .0, .03), u_(.14 * sx, -.03, .12), u_(.27 * sx, -.13, .16), u_(.38 * sx, -.17, .26), u_(.50 * sx, -.12, .30)], [.032, .058, .066, .062, .030], c, 'veil1', (0, 1, 0))
K.ball(top + V(0, .012, .02), .052, 's_lit', 'veil1', False, sq=(1.15, .95, .9))
# ------------------------------------------------------------ the speaking thread
u = np.linspace(0, 1, 170); a0, a1 = V(.50, 1.42, .02), V(-.47, 1.52, .02); ctr = lerp(a0, a1, .5) + V(0, -.12, 0); C = catmull([a0, V(.62, 1.62, .34), V(.34, 1.80, .62), V(0, 1.82, .72), V(-.34, 1.82, .60), V(-.60, 1.70, .30), a1], 170)
F.fn('voice', lambda p, t, x, P, N: (np.tile(hexc('#fff0a0'), (len(t), 1)), 0 * t, 0 * t + .8, np.tile(hexc('#ffe88a'), (len(t), 1)))); B('veil2', 'globe', C[85]); F.tube(C, .0105, 'voice', 'veil2', seg=6, raw=True); F.ribbon('halo', C, .078, 'veil2', cross=2); B('orb1', 'veil2', C[60]); K.ball(C[60], .034, 'voice', 'orb1', False)
# ------------------------------------------------------------ velvet, and legs that conduct
JT = []
for i in range(4): JT += [q[0] and K.b.bones[K.b.names[f'l{i}{c}R']][2] for q, c in (((1,), 'b'), ((1,), 'c'))]
JT = np.array(JT); legm = lambda A: smooth(.26, .34, np.linalg.norm(A - V(0, .92, .36), axis=1)) * smooth(1.10, 1.25, np.linalg.norm((A - V(0, .955, .565)) / V(.21, .20, .20), axis=1))      # never on the head
bandm = lambda A, N, q, P: (legm(A) * smooth(.35, .55, .5 + .5 * np.cos(A[:, 1] * 2 * np.pi * 7)) * smooth(1.35, .5, A[:, 1]), hexc('#2fb8d0'), .18)
K.coat('#3448a4', '#283a86', '#222f72', 'fur', .024, .5, marks=[lambda A, N, q, P: (legm(A), ramp(['#fff0a0', '#3fd0d8', '#2c50b4', '#283a86'], np.clip(A[:, 1] / 1.1, 0, 1)), 0.), bandm, lambda A, N, q, P: (legm(A) * smooth(.16, .02, A[:, 1]), hexc('#ffe45a'), .8), K.m_dots('#ffe45a', JT, .034, .75), K.m_head('#8fd8f0', (0, .02, .22), (.030, .10, .08), .5), K.m_head('#5a78d8', (.048, -.17, .20), (.05, .05, .08), .5)], tone=.2, gap=.35, mouthc='#0a0c24')
K.pose = {'chest': [-.06, .06, 0], 'head': [.04, .30, .08], 'l0aR': [-.05, .06, .04]}
wonder(K, trace='sparks', power=tuple(C[85]), reach=.32, flow=['s_lemon'])
from solid import solid; solid(K)      # small holes must not dissolve into the skin
F.save(res=.0060, tris=52000)
