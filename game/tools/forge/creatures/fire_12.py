"""FIRE 12. RODACOMET, the Desert Courier.
ONE IDEA: a bird that is the head of a comet. It runs so fast that its tail is a broad stream of flame, its crest the same flame, sparks left behind.
Animal family: roadrunner: long legs, straight bill, swept crest, flat out in a sprint. Feathers of breast and neck; wings closed on the back until it runs.
FACE: keen, ember eyes, one glowing streak from the corner of the beak through the eye into the crest.
HIS RING: the great swing of the tail. COLOUR: gold, tangerine, crimson.
DIFFERS from the class: the only sprinter, body flat like an arrow, one stream of fire behind instead of a mass of flame.
Power: the comet tail, Dust Wheel / Before the Ink Dries."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
import fire_a_kit as FK
PI = np.pi; GLOW = '#ff8a3c'
K = Beast('fire_12'); b = K.b; B = b.bone; K.alive = .08; K.shade = (.56, .46, .58)
H = K.H = .46; K.S, K.L = .7, .3; HC = K.hc = V(0, 1.020, .600); h = K.h; e, c = K._e, K._c
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .690, -.12]); B('spine', 'hips', [0, .72, .0]); B('chest', 'spine', [0, .755, .13]); B('neck', 'chest', [0, .82, .28]); B('neck2', 'neck', [0, .91, .42]); B('head', 'neck2', HC + V(0, -.03, -.07)); B('jaw', 'head', HC + V(0, -.03, .02))
b.ell('spine', [0, .720, .0], [.130, .142, .240], .07, rot(-12)); b.ell('chest', [0, .755, .140], [.128, .142, .165], .07, rot(-18)); b.cap('hips', [0, .700, -.12], [0, .690, -.30], .114, .034, .08); b.ell('hips', [.062, .700, -.060], [.100, .118, .150], .06)
NL = catmull([V(0, .77, .18), V(0, .83, .31), V(0, .91, .43), V(0, .985, .53), HC], 30); NR = np.interp(np.linspace(0, 1, 30), [0, .3, .6, 1], [.118, .086, .068, .068]); K.nline = NL; K.bline = catmull([V(0, .80, .24), V(0, .73, .0), V(0, .69, -.26)], 40); K.nk = [NL[0], HC]; K.nb = NL[0]; K.tail = [V(0, .69, -.3), V(0, .69, -.4)]
for i in range(29): b.cap('chest' if i < 8 else 'neck' if i < 18 else 'neck2', NL[i], NL[i + 1], NR[i], NR[i + 1], .05)
# ================= head: narrow and quick, long straight bill with a hooked tip
e('head', (0, .015, -.02), (.150, .150, .200), .06); e('head', (0, .060, .080), (.105, .090, .130), .05); e('head', (.080, -.04, .04), (.070, .080, .110), .05); c('head', (.040, .100, .190), (.134, .094, .105), .018, .025, .028); c('head', (.134, .094, .105), (.132, .074, -.030), .025, .008, .04)      # a ridge of bone roofs the eye
def lean_beak(top, width, low, lowr, r):      # K.beak with a third of the triangles
    K._e('head', (0, .01, -.01), r, .05); K.nz = top[-1][1]; T = [K.h(0, *q) for q in top]; q_ = np.linspace(0, 1, len(T)); W = width * K.H * (1 - q_ ** 1.6 * .97)
    for pts, rad, bone, nn in (([T[0] - V(0, .02, .05) * K.H] + T, np.r_[W[0], W], 'head', 18), ([K.h(0, *low[0]) - V(0, 0, .05) * K.H] + [K.h(0, *q) for q in low], np.array([1., 1., .62, .30, .04]) * width * lowr * K.H, 'jaw', 14)):
        v = sweep(pts, rad, n=nn, seg=10, up=(0, 1, 0)); K.parts.append(((v[0], v[1], np.c_[v[2] + 2 * K.T('beak'), np.zeros(len(v[2]))]), 8, bone, False))
    K.nos = []
K.pal('beak', ['#f08a3a', '#b4502a', '#62242a', '#2c1420'], rough=.55); lean_beak([(.070, .145), (.062, .270), (.035, .420), (.000, .545), (-.045, .590)], .056, [(-.022, .130), (-.024, .300), (-.031, .440), (-.034, .520)], .80, (.150, .145, .195))
EYES['keen'] = [(np.cos(a), np.sin(a) * (.40 if np.sin(a) > 0 else .76)) for a in np.radians(np.arange(180, -180, -30))]; K.look('keen', at=(.114, .034, .112), look=(.80, .02, .60), size=.073, top='#3a0406', low='#ff6a14', pupil='#12040a', lash='#1c0610', slit=.34, tall=.52, iris=(.0, .02, .80), tilt=9, lid=0, glow=1.); K.dec[-1]['paint']['edge'] = .05
# ================= long legs in armour of cracked earth, in full stride
K.limb('b', 'hips', [(.094, .688, -.040), (.134, .520, .110), (.130, .285, -.085), (.138, .045, -.010)], [.078, .056, .026, .022], 'talon', 1.0, 3, (1.35, 1.1), k=.04)
K.freeze(); F = FireA(K)
import inspect, textwrap; src_ = textwrap.dedent(inspect.getsource(hero_.Hero._eyes)); assert 'nx, ny = 49, 37' in src_; ns_ = {}; exec(src_.replace('nx, ny = 49, 37', 'nx, ny = 25, 19'), vars(hero_), ns_); K._eyes = ns_['_eyes'].__get__(K)      # the drawn eyes on a lighter grid
F.eyes(glow=.85, calm=0., fibre=1.9, glint=.55, shadow=.40, edge=.05)
# ================= feathers: smooth colour from root to tip, no drawn lines; every one a lean closed card of 15 triangles
def page(p, t, x, P, N, dark=0.):
    fib = noise3(P * V(3, 3, 3), 30., 2) - .5; c = ramp(['#ffd9a0', '#fff1d4', '#ffe9c0', '#ffb25a', '#f2602a'], np.clip(t * .96 + .10 * x * t, 0, 1)) * (1 + .10 * fib)[:, None]; ln = np.abs(x - .34 - .22 * np.sin(t * 15)); w = .045 + .035 * np.sin(t * 15 + 1.2); li = smooth(w + .03, w, ln) * smooth(.08, .16, t) * smooth(.84, .74, t); c = mix(c, X_('#c8801c'), li * .95); rib = smooth(.05, .02, x) * smooth(.95, .6, t); c = mix(c, X_('#d8622c'), rib * .7)
    d = np.maximum(x * lerp(.86, 1.02, t), .72 + .30 * (t - .0) * smooth(.3, 1, t)) + .10 * (noise3(P, 40., 2) - .5) * smooth(.1, .4, t); d = np.where(t > .55, np.maximum(d, t * 1.0), d); ch = smooth(.90, .95, d); gl = smooth(.80, .89, d) * (1 - ch); c = mix(c, X_('#ff8a24'), gl); c = mix(c, X_('#4a1420'), ch * .85); return c, .001 * fib + .001 * rib, np.full(len(t), .85), X_('#ff7a1c') * (gl * .85)[:, None] + X_('#ffb84a') * (li * .35)[:, None] + X_('#c22a14') * (ch * .30)[:, None]
def sail(f):      # the wings: pale inner sail, a dark flame along the outer edge
    def g(p, t, x, P, N):
        c, hm, ro, e = f(p, t, x, P, N); n = noise3(P, 34., 3) - .5; a = smooth(.66, .76, t + .22 * n); b_ = smooth(.86, .93, t + .14 * n); c = mix(mix(c, X_('#d8340a'), a), X_('#4e0a14'), b_); e = mix(e, c * .25, a); return c, hm, ro, e
    return g
F.fn('page', sail(page)); 
def small(p, t, x, P, N):      # small body pages: cream at the root, saffron, a rim that is just catching fire
    fib = noise3(P, 40., 2) - .5; d = np.maximum(x * lerp(.80, 1.02, t), t) + .10 * fib; c = ramp(['#7a2416', '#d8521e', '#ff9a30', '#ffc860'], np.clip(t * 1.05 + .1 * fib, 0, 1)); rib = smooth(.08, .02, x) * smooth(.9, .4, t); c = mix(c, X_('#c8641c'), rib * .6); gl = smooth(.74, .88, d) * smooth(1.0, .93, d); ch = smooth(.93, .99, d); c = mix(mix(c, X_('#ff8a24'), gl), X_('#6a1a1c'), ch * .8); return c, .001 * rib, np.full(len(t), .85), X_('#ff7a1c') * (gl * .80)[:, None]
F.fn('cov', small); F.fn('covd', lambda p, t, x, P, N: (lambda r: (mix(r[0] * .45, X_('#3a1420'), .55), r[1], r[2], r[3] * .7))(small(p, t, x, P, N))); F.fn('pageb0', lambda p, t, x, P, N: (lambda r: (mix(r[0], X_('#e2401c'), .75 * smooth(.9, .05, t) + .35 * smooth(.3, .9, t)), *r[1:]))(page(p, t, x, P, N)))
F.fn('pageb', sail(F.fns['pageb0']))
def card(p, d, n, L_, w, pal, bone, bend=.06, mirror=True, side=0., ww=(.45, 1., .74, 0.)):
    d = unit(V(*d)); n = V(*n); n = unit(n - d * (n @ d)); q = np.cross(d, n); t = np.array([0, .36, .72, 1.]); W = np.array(ww) * w; C = V(*p) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2)[:, None]
    top = np.array([C[i] + q * W[i] * x - n * W[i] * .22 * abs(x) + n * W[i] * .18 for i in range(3) for x in (-1, 0, 1)] + [C[3]]); bot = np.array([C[i] + q * W[i] * x - n * W[i] * .10 for i in range(3) for x in (-1, 1)] + [C[3]])
    ft = [z for i in range(2) for x in range(2) for a in [i * 3 + x] for z in ([a, a + 1, a + 3], [a + 1, a + 4, a + 3])] + [[6, 7, 9], [7, 8, 9]]; fb = [z for i in range(2) for a in [10 + i * 2] for z in ([a, a + 2, a + 1], [a + 1, a + 2, a + 3])] + [[14, 16, 15]]
    v = np.vstack([top, bot]); f = np.array(ft + fb); if_ = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]) @ n; f = f if if_ > 0 else f[:, ::-1]
    sv = np.r_[np.repeat(t[:3], 3), 1., np.repeat(t[:3], 2), 1.] * .99; xv = np.r_[np.tile([.96, 0, .96], 3), 0, np.full(6, .42), 0]; K.parts.append(((v, f, np.c_[sv + 2 * K.T(pal), xv]), 8, bone, mirror))
# ================= wings: feathers lie nearly along the arm bones, so that the game can fold them flat on the back (wings.js turns arm and trailing edge together)
A_, E_, W_, T_ = V(.078, .874, .095), V(.258, .968, -.055), V(.408, 1.062, .060), V(.548, 1.146, -.105); face = unit(V(-.64, .77, 0)); bk = unit(V(.12, .10, -1))
K.pair('wa', 'chest', A_); K.pair('wb', 'wa', E_); K.pair('wc', 'wb', W_)
for q, q1, r0, r1, bn, k in ((A_, E_, .024, .015, 'waR', .03), (E_, W_, .015, .011, 'wbR', .018), (W_, T_, .011, .004, 'wcR', .01)): b.slab(bn, q, q1, r0, r1, face, .60, k)
def arm(seg, t):
    a, e_ = ((A_, E_), (E_, W_), (W_, T_))[seg]; ax = unit(e_ - a); tr = unit(bk - ax * (bk @ ax)); return lerp(a, e_, t), ax, tr, ('waR', 'wbR', 'wcR')[seg]
def plume(seg, t, ca, sb, L_, w, pal, off=0., bend=.04):
    p, ax, tr, bn = arm(seg, t); d = unit(ax * ca + tr * sb); n = unit(np.cross(d, ax * sb - tr * ca)); n = n if n @ face > 0 else -n; card(p + n * off, d, n, L_, w, pal, bn, bend, ww=(.42, 1., .90, 0.))
def fan(seg, F9, off, pal):
    """All long feathers of one arm bone as ONE sail with a toothed edge: nothing lies over anything, so no feather shades another when the wing closes (the pack measures shade in the open pose).
    F9: per feather (place on the bone, share along the arm, share trailing, length). x of the paint is 0 on each rib and 1 between two feathers."""
    rib = []
    for t, ca, sb, L_ in F9: p_, ax, tr, bn = arm(seg, t); rib.append((p_, unit(ax * ca + tr * sb), L_, ax))
    def valley(i):      # between feather i and i+1; -1 and the last one are the two ends of the sail
        if i < 0: p_, d, L_, ax = rib[0]; return (p_ - ax * .030, unit(d - ax * .10), L_ * .66, 1.)
        p_, d, L_, ax = rib[i]
        if i == len(rib) - 1: return (p_ + ax * .030, unit(d + ax * .20), L_ * .66, 1.)
        q = rib[i + 1]; return ((p_ + q[0]) / 2, unit(d + q[1]), (L_ + q[2]) / 2 * .74, 1.)
    cols = [valley(-1)]
    for i, (p_, d, L_, ax) in enumerate(rib):
        a, b_ = valley(i - 1), valley(i)
        for v_ in (a, b_): cols.append((lerp(p_, v_[0], .46), unit(lerp(d, v_[1], .46)), L_ * .97, .30))
        cols.append(b_)
    ax = rib[0][3]; n = unit(np.cross(rib[len(rib) // 2][1], ax)); n = n if n @ face > 0 else -n
    rows = np.array([0, .50, 1.]); G = np.array([[p_ + d * L_ * s_ + n * (off + .06 * L_ * s_ ** 2 + (.007 if x < .5 else 0) * (1 - s_)) for s_ in rows] for p_, d, L_, x in cols]); m, k = G.shape[:2]; I = np.arange(m * k).reshape(m, k); o = I[:-1, :-1].ravel(); f = np.vstack([np.c_[o, o + k, o + 1], np.c_[o + 1, o + k, o + k + 1]])
    v = np.vstack([G.reshape(-1, 3), (G - n * .005).reshape(-1, 3)]); g_ = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0); f = f if g_ @ n > 0 else f[:, ::-1]
    x = np.array([c_[3] for c_ in cols]); sv = np.tile(rows * .99, m); K.parts.append(((v, np.vstack([f, f[:, ::-1] + m * k]), np.c_[np.r_[sv, sv] + 2 * K.T(pal), np.r_[np.repeat(x * .96, k), np.repeat(x * .60, k)]]), 8, bn, True))
def lit7(f):      # a low glow of the feather's own colour: the shade baked in the open wing must not turn black when it folds
    def g(p, t, x, P, N): c, hm, ro, e = f(p, t, x, P, N); return c, hm, ro, np.maximum(e, c * .08)
    return g
def covert(row):
    def g(p, t, x, P, N):
        n = noise3(P, 40., 2) - .5; c = ramp([['#d85a14', '#f8801e', '#ffa838', '#ffd27a'], ['#e8661a', '#ff9428', '#ffc468', '#fff0c8']][row], np.clip(t + .12 * n, 0, 1)); seam = smooth(.55, .96, x) * smooth(.15, .6, t); c = mix(c, X_('#d8501a'), seam * .65); c = mix(c, X_('#fff4d8'), smooth(.14, .02, x) * smooth(.3, .8, t) * .5); return c, .001 * n, np.full(len(t), .85), c * .08
    return g
F.fn('wpage', lit7(F.fns['page'])); F.fn('wpageb', lit7(F.fns['pageb'])); F.fn('wcovs', covert(0)); F.fn('wcovl', covert(1))
def sheet(seg, t0, t1, n_, L_, side, lay, pal):
    """One row of coverts rooted on an arm bone: it starts at the leading edge, wraps over the arm and lies on the root of the sail, with a softly scalloped edge. side +1 = upper face, -1 = under face."""
    cols = []
    for i in range(3 * n_ + 1):
        t = lerp(t0, t1, i / (3 * n_)); p_, ax, tr, bn = arm(seg, t); r = float(np.interp(t, [0, 1], ((.040, .024), (.024, .018), (.018, .006))[seg])) if 0 <= t <= 1 else (.020, .014, .006)[seg]
        a, e_ = ((0., 0), (1., 0))[0]; nn = unit(np.cross(tr, ax)); nn = (nn if nn @ face > 0 else -nn) * side; d = unit(ax * (.45, -.55, .80)[seg] + tr * (.89, .84, .60)[seg]); ll = L_ * (.74 if i % 3 == 0 else 1.)
        cols.append([p_ - tr * (r * .7 + .010) - d * .008 + nn * r * .30, p_ + d * ll * .48 + nn * (r * .75 + lay), p_ + d * ll + nn * (lay * .75 + .004)])
    G = np.array(cols); m = len(G); I = np.arange(m * 3).reshape(m, 3); o = I[:-1, :-1].ravel(); f = np.vstack([np.c_[o, o + 3, o + 1], np.c_[o + 1, o + 3, o + 4]]); v = G.reshape(-1, 3)
    g_ = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0); f = f if g_ @ nn > 0 else f[:, ::-1]
    xv = np.repeat(np.where(np.arange(m) % 3 == 0, .96, .25), 3); K.parts.append(((v, f, np.c_[np.tile([0, .5, .99], m) + 2 * K.T(pal), xv]), 8, bn, True))
fan(2, [(t * .92, lerp(.93, .99, t), lerp(.33, .09, t), .50 + .27 * np.sin(np.pi * (.15 + .62 * t))) for t in np.linspace(0, 1, 9)], .004, 'wpage')
fan(1, [(t, lerp(-.94, -.88, min(t, 1)) + 1.1 * min(t, 1) ** 5, lerp(.34, .46, min(t, 1)), .29 + .08 * t) for t in np.linspace(0, 1.20, 10)], -.006, 'wpage')      # it reaches a fifth past the wrist, under the hand's sail
fan(0, [(t, lerp(-.55, -.80, (t - .18) / 1.02), .50, .32) for t in np.linspace(.18, 1.20, 5)], -.015, 'wpageb')      # and this one a fifth past the elbow
for side in (1, -1):
    for seg, t0, t1, n_ in ((0, -.12, 1.12, 4), (1, -.08, 1.10, 5), (2, -.10, .92, 4)):
        L_ = (.21, .18, .15)[seg]
        sheet(seg, t0, t1, n_, L_, side, .016 + (.004 if side < 0 else 0), 'wcovl')
        sheet(seg, t0 + .06, t1 - .06, n_ - 1, L_ * .58, side, .028 + (.004 if side < 0 else 0), 'wcovs')
# ================= crest: the same fire as the tail, grown out of the crown
F.stuff('flame', ['#ffd858', '#ff9c10', '#f25806', '#c82404', '#860c08', '#46060e'], glow=(.34, .16), dense=1., streak=.45, rag=.75, root=.05)
def tongue_(p, d, up, L_, w, bone, tip=None, curl=.12, mirror=False):
    """One soft flame: from p along d, curling towards `up` and back again, torn and clear at its rim. p is inside what it grows from."""
    d = unit(V(*d)); up = V(*up); up = unit(up - d * (up @ d)); p = V(*p)
    pts = [p, p + d * L_ * .28 + up * L_ * curl * .75, p + d * L_ * .55 + up * L_ * curl * .80, p + d * L_ * .80 + up * L_ * curl * .35, p + d * L_ + up * L_ * curl * .75]
    F.veil(pts, [w * .55, w, w * .76, w * .42, w * .04], 'flame', bone, wide=tuple(up), tip=tip, ripple=.16, waves=1.2, n=11, m=3, mirror=mirror, bow=.10)
def burn(p, t, x, P, N):      # fire that grows out of the head and the rump: gold at the root, crimson at the tip
    n = noise3(P, 24., 3) - .5; u = np.clip(t * 1.02 + .30 * n + .12 * (x - .4) - .04, 0, 1); c = ramp(['#ffb428', '#ff8c10', '#fa6008', '#dc3208', '#ac160a', '#70100e'], u); return c, 0 * t, np.full(len(t), .7), c * lerp(.38, .18, u)[:, None]
F.fn('fire', burn)
B('crest', 'head', h(0, .13, -.06))
for x9, at9, up, L_, w, side in ((0, .09, .46, .40, .024, 0), (0, .03, .30, .56, .028, 0), (0, -.06, .10, .44, .025, 0), (.22, .07, .30, .39, .021, 1), (.40, .00, .14, .42, .022, 1), (.62, -.04, -.02, .30, .019, 1), (0, .14, .70, .24, .022, 0)):
    p, n = K.hit(h(0, at9 * .8, -.05 + at9), V(x9, 1, -.1), .3); tongue_(p - n * .016, (x9 * .45, up, -1), (0, 1, .25), L_ * 1.12, w * 1.5, 'crest', curl=.20 if x9 % .4 < .2 else .10, mirror=bool(side))
# ================= the streak: a line of ember light from the corner of the beak through the eye up into the crest
def snap(pts, off): return [p + n * off for p, n in (K.hit(h(0, q[1] * .5, q[2] * .3), h(*q) - h(0, q[1] * .5, q[2] * .3), .4) for q in pts)]
S1 = snap([(.094, .018, .194), (.101, .028, .189), (.106, .034, .182), (.110, .037, .172)], .006); S2 = snap([(.130, .040, .052), (.130, .050, .010), (.120, .068, -.034), (.096, .090, -.072), (.066, .114, -.104), (.032, .138, -.128)], .006)
LN = [(catmull(S1, 40), np.linspace(.0004, .0032, 40)), (catmull(S2, 90), np.interp(np.linspace(0, 1, 90), [0, .25, .6, 1], [.0040, .0054, .0038, .0006]))]
LP = np.vstack([q for q, _ in LN]); LW = np.hstack([w for _, w in LN]); SLT = cKDTree(LP)
def glowline(P):      # 1 on the line, 0 beside it
    d, j = SLT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]]); return smooth(LW[j] * 1.25, LW[j] * .45, d), smooth(LW[j] * 2.6, LW[j] * 1.2, d)
def lit_(p, t, x, P, N): c = ramp(['#ffc238', '#ff9a14', '#f0600a'], t); return c, 0 * t, np.full(len(t), .7), c * .55
F.fn('streak', lit_)
for C_, W_c in LN:
    for k in range(2, len(C_) - 4, 7):
        q = C_[k]; d = unit(C_[k + 4] - q); n = q - h(0, .02, q[2] * 0 + K.hp(q[None])[0][2]); n = unit(n - d * (n @ d)); card(q - d * .006 + n * .004, d + n * .10, n, .020 + W_c[k] * 2.0, W_c[k] * 1.05 + .0008, 'streak', 'head', bend=-.04)
F.fn('hdk', strand(['#1c0a12', '#4a1620', '#8a3024'], lines=3)); F.fn('hlt', strand(['#8a2c14', '#e0702a', '#ffb458'], lines=3)); F.fn('hsk', strand(['#b8440c', '#ff9a18', '#ffd860'], hot='#fff0b0', lines=2)); EYE = h(.118, .034, .112)
def lined(f):
    def g(p, t, x, P, N):
        c, hm, ro, e = f(p, t, x, P, N); a, halo = glowline(P); c = mix(mix(c, X_('#d8560e'), halo * .55), X_('#ffb028'), a); e = mix(e, X_('#ff8a14') * np.ones((len(t), 3)) * .70, a); return c, hm, ro, e
    return g
for k_ in ('hdk', 'hlt'): F.fns[k_] = lined(F.fns[k_])
def hk(P, N): q = K.hp(P); return (q[:, 1] > -.24) & (np.linalg.norm((P - EYE) / (V(.084, .049, .082) * H), axis=1) > 1) & ~((q[:, 0] < .058) & (q[:, 2] > .150))
def ff(P): return np.clip((.20 - K.hp(P)[:, 2]) / .36, 0, 1)
def lean(n0):      # the same blades as pelt() lays, with 5 triangles instead of 8
    for i in range(n0, len(K.parts)):
        (v, f, sl), mat, bone, mir = K.parts[i]; k = len(v) // 9; use = [0, 2, 3, 4, 5, 7]; nv = v.reshape(k, 9, 3)[:, use].reshape(-1, 3); ns = sl.reshape(k, 9, 2)[:, use].reshape(-1, 2)
        F_ = np.array([[0, 3, 2], [0, 1, 3], [1, 4, 3], [2, 3, 5], [3, 4, 5]]); F_ = F_ if list(f[0]) == [0, 1, 3] else F_[:, ::-1]; K.parts[i] = ((nv, (F_[None] + np.arange(k)[:, None, None] * 6).reshape(-1, 3), ns), mat, bone, mir)
        old = FK._soft.pop(id(v), None); old and FK._soft.__setitem__(id(nv), (K, nv, np.arange(len(nv)) // 6 * 6, bone))
n9 = len(K.parts)
pelt(K, h(0, -.24, -.30), h(.24, .24, .22), hk, lambda P, N: unit3(P - h(0, .02, .32)) + V(0, -.03, -.4), lambda P, N: lerp(.0120, .0440, ff(P)), lambda P, N: lerp(.0058, .0138, ff(P)), lambda P, N: np.where((K.hp(P)[:, 1] < -.080) & (K.hp(P)[:, 2] > .02), 'jaw', 'head'), lambda P, N: np.where(K.hp(P)[:, 1] < -.055 - .10 * K.hp(P)[:, 2], 'hlt', 'hdk'), lift=.03, width=.33, sag=.02, m=3, sway=.08, n0=200000, name='head')
lean(n9)
# body feathers: ordered rows over the back, small ones down the neck
n9 = len(K.parts)
for r, (t0, L_, w) in enumerate(((.06, .16, .044), (.26, .20, .052), (.48, .23, .056), (.70, .25, .056))):
    for a in np.radians((0, 34, 68, 102) if r % 2 == 0 else (17, 51, 85)): p, T, n = K.aim(K.bline, t0, a); card(p - n * .008, T + n * .14, n, L_, w, 'cov' if r < 2 else 'pageb', 'chest' if r < 2 else 'spine' if r < 3 else 'hips', bend=.08, mirror=a > .01)
for r, t0 in enumerate(np.linspace(.10, .36, 3)):
    for a in np.radians((0, 40, 80) if r % 2 == 0 else (20, 60, 100)): p, T, n = K.aim(NL, t0, a, .3); card(p - n * .006, -T + n * .14, n, .11 - .035 * t0, .030 - .008 * t0, 'cov', 'chest' if t0 < .27 else 'neck', bend=.08, mirror=a > .01)
for i, z in enumerate(np.linspace(.20, 1.06, 5)):      # feathered thighs
    for a in np.radians((20, 80, 140, 200, 260) if i % 2 else (50, 110, 170, 230, 320)): o = lerp(V(.080, .690, -.040), V(.134, .520, .110), z); p, n = K.hit(o, V(np.cos(a), .1, np.sin(a)), .3); np.linalg.norm(p - o) < .125 and card(p - n * .006, V(0, -1, .12) + n * .24, n, .125 + .02 * z, .032 - .006 * z, 'cov', 'baR', bend=.06)
soften(K, n9)
# the close coat of breast, neck and belly
def bc(P, N): return (P[:, 1] > .435) & (K.hp(P)[:, 1] < -.12) & (P[:, 2] > -.40)
def bd(P, N): z = smooth(.64, .54, P[:, 1])[:, None]; return lerp(V(0, -.25, -1.) + 0 * P, V(0, -1., -.10) + 0 * P, z) + N * .03
F.fn('hla', strand(['#a83a14', '#ee7c28', '#ffb850'], hot='#ffd890', lines=3)); F.fn('hlb', strand(['#c8641e', '#f8a844', '#ffe0a0'], hot='#fff0c8', lines=3))
n9 = len(K.parts)
pelt(K, (0, .43, -.42), (.30, 1.02, .62), bc, bd, lambda P, N: np.interp(P[:, 1], [.44, .56, .72, .95], [.037, .065, .085, .054]), lambda P, N: np.interp(P[:, 1], [.44, .56, .72, .95], [.0150, .0231, .0288, .0195]), lambda P, N: nearbone(K, P), lambda P, N: np.where(N[:, 1] + .5 * (noise3(P, 14., 2) - .5) < -.30, 'hlb', 'hla'), lift=.035, width=.38, sag=.02, m=3, sway=.10, n0=200000, name='coat')
lean(n9)
# ================= the comet: one broad body of fire from the rump that narrows to nothing, tongues grown out of its edges and sides
TP = catmull([V(0, .715, -.20), V(.015, .725, -.42), V(.06, .745, -.70), V(.14, .815, -.98), V(.20, .955, -1.21), V(.20, 1.160, -1.36), V(.14, 1.350, -1.50), V(.06, 1.450, -1.70), V(.0, 1.475, -1.94)], 72); TT = unit3(np.gradient(TP, axis=0)); UU_ = np.linspace(0, 1, 72)
TW = np.interp(UU_, [0, .08, .22, .38, .55, .72, .88, 1], [.070, .112, .122, .098, .070, .046, .026, .004]); TN = 9; p_ = 'hips'
for i in range(TN): p_ = B(f'tail{i}', p_, TP[int(i / TN * 71)])
sag_ = unit3(np.cross(TT, V(1, 0, 0))); sag_ = sag_ * np.sign(sag_[:, 1:2] + 1e-9); WD = unit3(sag_ + V(1, 0, 0) * .28); NN = unit3(np.cross(WD, TT)); NN = NN * np.sign(NN[:, :1] + 1e-9); TPT = cKDTree(TP)
def comet(p, t, x, P, N):
    d, j = TPT.query(P); u = j / 71.; o = P - TP[j]; s_ = (o * WD[j]).sum(1) / np.maximum(TW[j], .012); n = noise3(np.c_[s_ * 2.6 + 1.3 * np.sin(u * 9), u * 6., (o * NN[j]).sum(1) * 8], 1.6, 3) - .5
    heat = np.clip(.02 + .46 * u ** 1.1 + .22 * smooth(.25, 1.5, np.abs(s_)) + .46 * t ** 1.6 + .55 * n, 0, 1); c = ramp(['#ffe680', '#ffc024', '#ff900c', '#fa5a06', '#d42a08', '#9a1008', '#640c10'], heat); return c, 0 * t, np.full(len(t), .7), c * lerp(.46, .16, heat)[:, None]
F.fn('comet', comet)
def body():      # the stream itself: a flat spindle of eight sides, one skin over all tail bones
    ns, m = 34, 8; j = np.linspace(0, 71, ns).astype(int); u = j / 71.; a = np.arange(m) / m * 6.283185; wob = 1 + .10 * np.sin(u[:, None] * 24 + a[None] * 2) * smooth(.05, .3, u)[:, None]
    v = (TP[j][:, None] + WD[j][:, None] * (np.cos(a)[None] * TW[j][:, None] * wob)[..., None] + NN[j][:, None] * (np.sin(a)[None] * TW[j][:, None] * .34 * wob)[..., None]).reshape(-1, 3); I = np.arange(ns * m).reshape(ns, m); o = I[:-1].ravel(); r = np.roll(I, -1, 1)[:-1].ravel(); f = np.vstack([np.c_[o, o + m, r], np.c_[r, o + m, r + m]])
    k = m * (ns // 2); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - TP[j][f[:, 0] // m])).sum() > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.full(len(v), .0) + 2 * K.T('comet'), np.zeros(len(v))]), 8, 'tail0', False)); along(K, v, [f'tail{i}' for i in range(TN)], np.repeat(u * TN, m))
body()
RG = np.random.default_rng(7)
def tongue(u, off, lean_, L_, w, curl):      # off: (across, out of the flat) in half widths
    j = int(u * 71); k = min(TN - 1, int(u * TN)); p = TP[j] + WD[j] * off[0] * TW[j] + NN[j] * off[1] * TW[j] * .34; d = TT[j] + WD[j] * lean_[0] + NN[j] * lean_[1]; tongue_(p - TT[j] * .04, d, WD[j] * np.sign(curl), L_, w, f'tail{k}', f'tail{min(TN - 1, k + 2)}', abs(curl))
for sg in (1, -1):      # the edges: long flames that lift away and are drawn back
    for i, u in enumerate(np.linspace(.015, .86, 11)):
        u = u + (.035 if sg < 0 else 0); w = np.interp(u, UU_, TW); big = 1.15 if i % 2 == 0 else .78
        tongue(u, (sg * .62, 0), (sg * (.50 if sg > 0 else .38), 0), (.28 + .24 * np.sin(np.pi * min(u * 1.05, 1))) * big * RG.uniform(.9, 1.1), w * .55 + .020, -sg * (.17 if i % 2 else .08))
for sg in (1, -1):      # the sides
    for i, u in enumerate(np.linspace(.05, .80, 7)):
        w = np.interp(u, UU_, TW); a = (-.45, .10, .50)[(i + (sg > 0)) % 3]; tongue(u, (a, sg * .95), (a * .3, sg * .10), .28 + .20 * np.sin(np.pi * u), w * .48 + .012, .12 * (1 if i % 2 else -1))
for a, L_ in ((-.55, .34), (0, .55), (.55, .40), (.22, .44), (-.25, .42)): tongue(.90, (a * .6, 0), (a * .55, a * .2), L_, .045, .14 * (1 if a > 0 else -1))
for a in (0, 55, 110): aa = np.radians(a); p = V(np.sin(aa) * .085, .705 + np.cos(aa) * .085, -.19); tongue_(p, (np.sin(aa) * .42, np.cos(aa) * .30 + .06, -1), (0, 1, 0), .36, .070, 'hips', 'tail0', .14, mirror=a > 0)
def spark(p, d, r, bone_s):
    d = unit(d); q = unit(np.cross(d, V(1, 0, 0))); s_ = np.cross(d, q); v = np.array([p - d * r * 1.3, p + q * r, p + s_ * r, p - q * r, p - s_ * r, p + d * r * 2.6]); f = np.array([[0, 2, 1], [0, 3, 2], [0, 4, 3], [0, 1, 4], [5, 1, 2], [5, 2, 3], [5, 3, 4], [5, 4, 1]]); f = f if np.cross(v[2] - v[0], v[1] - v[0]) @ (v[[0, 2, 1]].mean(0) - p) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.linspace(0, .9, 6) + 2 * K.T('spark'), np.zeros(6)]), 8, 'tail8', False))
def sp_(p, t, x, P, N): c = ramp(['#fff6c0', '#ffc43a', '#ff7a14'], t); return c, 0 * t, np.full(len(t), .7), c * .85
F.fn('spark', sp_)
for i in range(16):
    u = RG.uniform(.55, 1.0) if i < 7 else 1.0; j = int(u * 71); beyond = 0 if i < 7 else (i - 6) / 9 * .55
    p = TP[j] + TT[j] * (beyond + RG.uniform(-.02, .05)) + WD[j] * RG.choice((-1, 1)) * RG.uniform(.10, .22) * (1 if i < 7 else .6) + NN[j] * RG.uniform(-.05, .05); spark(p, TT[j], lerp(.017, .007, i / 15), TN)
K.pal('claw', ['#4a2420', '#2c1820'], rough=.5); K.claw(.9)
# ================= paint
def scutes(A, N, P):      # where the front of the shin and the top of the toes carry their plates; returns how much, and the place inside a plate
    low = smooth(.44, .34, A[:, 1]); front = np.where(A[:, 1] > .075, smooth(.05, .55, N[:, 2] + .30 * N[:, 1]), smooth(.20, .70, N[:, 1])); u = np.where(A[:, 1] > .075, A[:, 1] / .021, np.hypot(A[:, 0] - .138, A[:, 2] + .010) / .0150) + .75 * (1 - front) ** 2 + .25 * noise3(P, 30., 2)
    return low * front, u % 1, np.floor(u)
def armour(A, N, q, P):
    a, f, k = scutes(A, N, P); tone = .5 + .5 * np.sin(k * 2.4); grain = noise3(P, 230., 2)
    base = mix(ramp(['#a8561e', '#d8883c'], np.clip(grain * 1.6 - .3, 0, 1)), ramp(['#b86a24', '#f0b058', '#ffe0a0'], np.clip(.15 + .75 * smooth(.0, .9, f) + .18 * tone, 0, 1)), a); base = mix(base, X_('#7a2c10'), smooth(.20, .04, f) * a * .8); return smooth(.43, .35, A[:, 1]), base, 0.
K.coat('#b83a18', '#e8702a', '#ffb458', tex='feather', size=.028, relief=.6, rough=.86, tone=.22, gap=.40, bellyw=.35, mouthc='#5a1a20', marks=[
    K.m_region('#ff8a3a', (0, .62, -.06), (.16, .10, .20), .5), armour, K.m_head('#3a1420', (0, .10, .02), (.30, .17, .34), .35), lambda A, N, q, P: (glowline(P)[0], '#ffc23c', .8),
    ])
K.pose = dict(root=[.0, -.30, 0], hips=[.02, 0, .06], chest=[-.02, .06, 0], neck=[-.04, .08, 0], neck2=[0, .10, 0], head=[.02, .14, .06], baR=[-.95, 0, .02], bbR=[.35, 0, 0], bcR=[.10, 0, 0], baL=[.62, 0, 0], bbL=[.42, 0, 0], bcL=[.35, 0, 0], waR=[0, .05, .34], waL=[0, -.05, -.22], crest=[-.05, 0, 0])
from wonder import wonder
wonder(K, flow=[('fire', .3), ('comet', .3)], shed=[('fire', .9), ('comet', .9)], into='embers', trace='embers', power=tuple(TP[30]), reach=.28)
from solid import solid; solid(K)
inv = {int(v): k for k, v in K.pi.items()}; cnt = {}
for (v, f, sl), mat, bone, mir in K.parts: s9 = np.asarray(sl); s9 = s9[:, 0] if s9.ndim > 1 else s9; k = inv.get(int(s9.max() / 2), str(mat)) if mat == 8 else 'mat%d' % mat; cnt[k] = cnt.get(k, 0) + len(f) * (2 if mir else 1)
print('parts', sum(cnt.values()), cnt)
F.save(tris=5200)
