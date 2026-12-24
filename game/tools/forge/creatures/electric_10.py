"""ELECTRIC 10. ARACHNODE, the weaver at the exchange.
Power: the speaking thread. Every voice of the city is a coloured thread wound into the great globe; the one that talks lights up, lifts off the ball and runs, trembling like a plucked string, down to the weaver's forehead: a bead of light travels on it, and the weaver listens. The Big Web shoots out from there.
One idea: a ball of conversations that got up on eight fine legs and listens.
Impossible body: there is no abdomen, there is a wound globe of silk, bigger than all the rest, lit from within between the bands. On top two lonely ends that never called each other have tied themselves into a bow.
Face: small, navy velvet, two large listening eyes and six small ones like a diadem, never a horror.
Differs from the class: the only ball, the only one on thin stilts, the only one in party colours; its magic is cloth and thread.
Motif: the band that goes round. 40 navy, 20 rose, 20 aqua, 20 lemon, the only thing that glows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_10'); GLOW = '#ffdd33'; F = Volt(K, ('#ffc21e', '#fff6c8')); g = np.random.default_rng(10)
H = .84; GC, GR_ = V(0, 1.30, -.34), .56
lg = lambda a, k, r1, r2, up: [(.10 * np.sin(np.radians(a)) + .05, .90, .30 + .13 * np.cos(np.radians(a))), (r1 * np.sin(np.radians(a)), up, .22 + r1 * np.cos(np.radians(a))), (r2 * .93 * np.sin(np.radians(a)), .52, .22 + r2 * .93 * np.cos(np.radians(a))), (r2 * np.sin(np.radians(a)) * 1.04, .004, .22 + r2 * np.cos(np.radians(a)) * 1.04)]
K.bug(head=((0, .975, .580), (.226, .192, .182), 0), thorax=((0, .930, .300), (.150, .115, .175), 0), abdomen=[((0, 1.000, .10), (.055, .055, .10), 30)], legs=[lg(60, 0, .66, 1.16, 1.46), lg(86, 0, .66, 1.16, 1.66), lg(114, 0, .68, 1.18, 1.62), lg(148, 0, .74, 1.28, 1.40)], legr=(.027, .0170, .0105, .0066), H=H, neck=.10, k=.015)
b, B = K.b, K.b.bone; h = K.h; K.hc = V(0, .975, .558)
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
K.parts.pop()      # the plain core makes room for the wound ball
gb = np.random.default_rng(21); BN = []      # the winding: axis, offset, half width, colour, threads side by side. Later ones lie on top
for i in range(54):
    c = ['navy', 'lila', 'aqua', 'rose', 'navy', 'lemon', 'aqua', 'lila', 'rose'][i % 9]; BN.append((unit(gb.normal(size=3)), gb.uniform(-.42, .42) * GR_ * (1 if i < 36 else .6), gb.uniform(.034, .058), c, int(gb.integers(4, 7))))
BN.append((unit(V(-.70, .48, .53)), .02, .030, 'lit', 3)); COL['lit'] = ['#ffb81e', '#ffe45a', '#fffbe0']
def wound(p, t, x, P, N):   # painted winding: every thread follows the round, has its own tone, a twist, and throws a shadow on what lies below
    d_ = unit3(P - GC); n = len(P); col = np.tile(hexc('#141d54'), (n, 1)); hm = np.zeros(n); em = np.zeros((n, 3))
    for k, (ax, off, w, c, m) in enumerate(BN):
        o = (d_ @ ax) * GR_ - off; o = o + .006 * np.sin(np.arctan2(d_ @ unit(np.cross(ax, V(.3, .2, 1.))), d_ @ np.cross(ax, unit(np.cross(ax, V(.3, .2, 1.))))) * 3 + k); u = o / w; near = np.abs(u) < 1.5
        if not near.any(): continue
        q = u[near]; e1 = unit(np.cross(ax, V(.3, .2, 1.))); an = np.arctan2(d_[near] @ e1, d_[near] @ np.cross(ax, e1)); f = (q + 1) * .5 * m; j = np.clip(np.floor(f), 0, m - 1); r = np.clip(np.sqrt(np.clip(1 - (2 * (f - j) - 1) ** 2, 0, 1)), 0, 1); ton = np.modf(np.abs(np.sin(j * 12.99 + k * 7.1) * 43758.5))[0]; tw = .5 + .5 * np.sin(an * 210 + (f - j) * 5); ins = np.abs(q) < 1
        sh = 1 - .55 * smooth(1.5, 1.0, np.abs(q)); C = ramp(COL[c], np.clip(.18 + .55 * r + .22 * (ton - .5) + .16 * tw * r + .16 * N[near, 1], 0, 1)) * (.42 + .58 * r)[:, None]; base = col[near] * sh[:, None]; col[near] = np.where(ins[:, None], C, base); hm[near] = np.where(ins, .0022 * r + .0005 * tw, hm[near] * .9); em[near] = np.where(ins[:, None], C * (.80 if c == 'lit' else .05), em[near] * sh[:, None])
    return col, hm, np.full(n, .55), em
F.fn('wound', wound); a, b_ = np.linspace(0, np.pi, 34), np.linspace(0, 2 * np.pi, 57); SV = (GC + GR_ * 1.02 * np.stack([np.sin(a)[:, None] * np.cos(b_)[None], np.repeat(np.cos(a)[:, None], 57, 1), np.sin(a)[:, None] * np.sin(b_)[None]], -1)).reshape(-1, 3); SF = gridf(34, 57); m_ = SF[57 * 16]; SF = SF if np.cross(SV[m_[1]] - SV[m_[0]], SV[m_[2]] - SV[m_[0]]) @ (SV[m_[0]] - GC) > 0 else SF[:, ::-1]; F.mesh(SV, SF, 'wound', np.repeat(np.linspace(0, 1, 34), 57), np.tile(np.linspace(0, 1, 57), 34), 'globe')
def thread_(cs):   # one single thread, spun
    def f(p, t, x, P, N): tw = .5 + .5 * np.sin(t * 420 + x * 2 * np.pi); c = ramp(cs, np.clip(.35 + .30 * N[:, 1] + .40 * tw, 0, 1)); return c, .0008 * tw, 0 * t + .55, c * .05
    return f
for n_, cs in list(COL.items()): F.fn('t_' + n_, thread_(cs))
def lay(ax, off, a0, a1, m, r=GR_ * 1.02 + .008, wob=.02, sd=0):   # a loose turn of thread on top of the ball
    ax = unit(V(*ax)); e1 = unit(np.cross(ax, V(.3, .2, 1.))); e2 = np.cross(ax, e1); an = np.linspace(a0, a1, m); o = off + wob * np.sin(an * 2.3 + sd); q = np.sqrt(np.maximum(1e-3, 1 - (o / GR_) ** 2)); return GC + ((e1 * np.cos(an)[:, None] + e2 * np.sin(an)[:, None]) * q[:, None] + ax * (o / GR_)[:, None]) * r
for i, (c, off) in enumerate((('aqua', .10), ('rose', -.14), ('lemon', .22), ('lila', -.05), ('rose', .17), ('aqua', -.24), ('lemon', -.08), ('lila', .28), ('navy', .02))): F.tube(lay(unit(gb.normal(size=3)), off, 0, 2 * np.pi, 61, sd=i), .0105, 't_' + c, 'globe', seg=6, raw=True, cap=False)
for i, (c, P0, dr, l) in enumerate((('rose', V(.44, 1.10, -.44), V(.10, -1, -.06), .46), ('aqua', V(-.36, 1.02, -.62), V(-.10, -1, -.16), .38), ('lemon', V(.10, .98, -.80), V(.05, -1, -.22), .52))):      # three loose ends come off the ball and hang, with a small curl
    n = unit(P0 - GC); A = GC + n * (GR_ * 1.02 + .006); t0 = unit(V(*dr) - n * (V(*dr) @ n)); B0 = GC + unit(n - t0 * .75) * (GR_ * 1.02 + .004); B1 = GC + unit(n - t0 * .36) * (GR_ * 1.02 + .009); E = A + t0 * l * .30 + n * .035; sd = unit(np.cross(V(0, 1, 0), n)); B(f'veil{3 + i}', 'globe', A); G_ = [B0, B1, A, E, E + V(0, -l * .34, 0) + sd * .035, E + V(0, -l * .58, 0) - sd * .02, E + V(0, -l * .66, 0) + sd * .035 + n * .02, E + V(0, -l * .58, 0) + sd * .065 + n * .02]; F.tube(G_, [.0105, .0105, .0105, .0105, .0100, .0090, .0075, .0045], 't_' + c, f'veil{3 + i}', seg=6, m=30)
# ------------------------------------------------------------ the bow: two lonely ends
def strip(P, w, pal, bone, up, m=40, mirror=False):
    C = even(catmull([V(*p) for p in P], 200), m); T, S_, N_ = frames(C, up); w = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(w)), w); X = np.linspace(-1, 1, 5); G = C[:, None] + S_[:, None] * (w[:, None] * X[None])[..., None]; O = N_[:, None] * (.10 * w[:, None] * (1 - X[None] ** 2))[..., None]; f = gridf(m, 5)
    for sg in (1, -1): F.mesh((G + O + N_[:, None] * .004 * sg).reshape(-1, 3), f if sg < 0 else f[:, ::-1], pal, np.repeat(np.linspace(0, 1, m), 5), np.tile(X * .5 + .5, m), bone, mirror)
top = GC + V(0, GR_ + .055, .06); B('veil1', 'globe', top); u_ = lambda x, y, z: top + V(x, y, z)
for sx, c in ((1, 's_lemon'), (-1, 's_rose')):
    strip([u_(.01 * sx, 0, .02), u_(.16 * sx, .16, .05), u_(.36 * sx, .27, .02), u_(.47 * sx, .16, -.02), u_(.36 * sx, .03, -.02), u_(.16 * sx, .0, 0), u_(.0, 0, -.01)], [.035, .075, .098, .100, .090, .060, .035], c, 'veil1', (0, 0, 1) if False else (0, 1, 0))
    strip([u_(0, .0, .03), u_(.14 * sx, -.03, .12), u_(.27 * sx, -.13, .16), u_(.38 * sx, -.17, .26), u_(.50 * sx, -.12, .30)], [.032, .058, .066, .062, .030], c, 'veil1', (0, 1, 0))
K.ball(top + V(0, .012, .02), .052, 's_lit', 'veil1', False, sq=(1.15, .95, .9))
# ------------------------------------------------------------ the speaking thread: from the glowing turn on the ball, trembling, down to the forehead
K.pose = {'chest': [-.06, .06, 0], 'head': [.04, .30, .08], 'l0aR': [-.05, .06, .04]}; RG = Rig(K); FP, FN = K.hit(h(0, .02, 0), V(0, .20, .11), .4); fq = RG.rest('globe', RG.place('head', FP + FN * .012)); q0 = GC + unit(V(-.30, .78, .56)) * (GR_ * 1.02); u = np.linspace(0, 1, 150); C = catmull([q0 - V(.10, .02, .06), q0, q0 + V(.03, .12, .12), q0 + V(.10, .10, .32), fq + V(-.02, .20, .06), fq], 150); T_, S_, N_ = frames(C, (0, 1, 0)); C = C + S_ * (.030 * np.sin(u * 2 * np.pi * 5) * np.sin(np.pi * np.clip((u - .18) / .80, 0, 1)) ** 1.2)[:, None]
F.fn('voice', lambda p, t, x, P, N: (np.tile(hexc('#fff0a0'), (len(t), 1)), 0 * t, 0 * t + .8, np.tile(hexc('#ffe88a'), (len(t), 1)))); B('veil2', 'globe', C[20]); F.tube(C, .0100, 'voice', 'veil2', seg=6, raw=True); F.ribbon('halo', C[20:], .048, 'veil2', cross=2); B('orb1', 'veil2', C[82]); K.ball(C[82], .036, 'voice', 'orb1', False); K.ball(FP + FN * .008, .026, 'voice', 'head', False)
# ------------------------------------------------------------ velvet, and legs that conduct
JT = []
for i in range(4): JT += [q[0] and K.b.bones[K.b.names[f'l{i}{c}R']][2] for q, c in (((1,), 'b'), ((1,), 'c'))]
JT = np.array(JT); legm = lambda A: smooth(.26, .34, np.linalg.norm(A - V(0, .92, .36), axis=1)) * smooth(1.10, 1.25, np.linalg.norm((A - V(0, .965, .585)) / V(.24, .23, .23), axis=1))      # never on the head
bandm = lambda A, N, q, P: (legm(A) * smooth(.35, .55, .5 + .5 * np.cos(A[:, 1] * 2 * np.pi * 7)) * smooth(1.35, .5, A[:, 1]), hexc('#2fb8d0'), .18)
K.coat('#3448a4', '#283a86', '#222f72', 'fur', .024, .5, marks=[lambda A, N, q, P: (legm(A), ramp(['#fff0a0', '#3fd0d8', '#2c50b4', '#283a86'], np.clip(A[:, 1] / 1.1, 0, 1)), 0.), bandm, lambda A, N, q, P: (legm(A) * smooth(.16, .02, A[:, 1]), hexc('#ffe45a'), .8), K.m_dots('#ffe45a', JT, .034, .75), K.m_head('#8fd8f0', (0, .02, .22), (.030, .10, .08), .5), K.m_head('#5a78d8', (.048, -.17, .20), (.05, .05, .08), .5)], tone=.2, gap=.35, mouthc='#0a0c24')
wonder(K, trace='sparks', power=tuple(C[82]), reach=.32)
from solid import solid; solid(K)      # small holes must not dissolve into the skin
F.save(res=.0060, tris=52000)
