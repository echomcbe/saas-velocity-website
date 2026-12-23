"""EARTH 9. CAPRICANYON, the King of the Ledge: a canyon at evening that got up and climbed on when there was no wall left.
ONE IDEA: it climbs the empty air. A ledge of rose salt grows under every hoof just in time and crumbles behind it.
Impossible body: the coat is canyon wall, layer on layer; from the knees down the wall has turned to clear salt. The horns are two whole rings of cut rose salt, and an evening sun was shut in them.
What cannot be: the stair of ledges with nothing under it. Outline: a steep diagonal climber, small proud head between two enormous rings.
Power: the horns, the shut-in evening shines out through every layer; salt ledges and red towers grow where it looks (Horn Echo, Top of the World).
Ring: each horn closes on itself. Motif: the layer (horn, coat, legs, ledges). 45 canyon red and violet / 35 salt rose / 20 apricot light. Differs from all others of the class: the only one off the ground, the only clear stone, slender."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#ffb27a'
H = .60; S, L = 1.10, .47
K = Rock('earth_09'); K.shade = (.60, .40, .52)
eyes_with(iris=(.02, -.10, .74), pupil=(.62, .20), edge=.06)
# ================================================================ salt
def salt(P, N, x):      # opaque salt: legs, hooves, ledges, back
    A = P; i = np.floor(x / 2 + 1e-4); u = np.clip(x - 2 * i, 0, 1); w = noise3(A, 6., 3) - .5; g = noise3(A, 38., 3) - .5; k = np.clip(.52 + .5 * (h01(i, 2) - .5) + .75 * w + .30 * g + .22 * N[:, 1], 0, 1); c = ramp(['#8a2f6a', '#d6507e', '#ff8f94', '#ffc3b0', '#fff0e4'], k); y = A[:, 1] / .030 + 1.2 * w; b = np.abs((y % 1) - .5) * 2; c = c * (1 - .16 * smooth(.75, 1., b))[:, None]
    ed = smooth(.24, .02, u + .22 * g); c = mix(c, X('#fff4ea'), ed * .75); s = smooth(.2, .95, u) * .22 + .20 * smooth(.2, -.8, N[:, 1]); return c, .002 * g - .0015 * smooth(.75, 1., b), np.full(len(P), .42), X('#ff8a70') * s[:, None]
def clear(P, N, x):      # the glass of the horns: rose, paler and denser at every cut edge
    A = absx(P); i = np.floor(x / 2 + 1e-4); u = np.clip(x - 2 * i, 0, 1); g = noise3(A, 30., 3) - .5; k = h01(i, 4); c = mix(X('#f0507e'), X('#ff9a8a'), smooth(.3, .8, k + .8 * g)); ed = smooth(.30, .03, u + .15 * g); c = mix(c, X('#ffe0d2'), ed * .8); al = np.clip(.30 + .20 * k + .38 * ed + .5 * g, .12, .9); return c, .002 * g, al, c * (.10 + .12 * ed)[:, None]
# ================================================================ body: lean, high in the shoulder, long neck
class _: pass
HOOF = []
def hoof(bone, j, k=1., g=1.): HOOF.append((bone, V(*j)))
K.hoof = hoof
NK = [(0, S * .95, L + .02), (0, S * 1.13, L + .17), (0, S * 1.30, L + .28)]
K.quad(S=S, L=L, H=H, neck=NK, head=(0, S * 1.30 + .09, L + .39), nr=(.150, .105, .088), limb=.84, wide=.92, deep=1.08, waist=.90, hoof=True, stance=.95, tail=[(0, S * .97, -L - .16), (0, S * 1.04, -L - .24), (0, S * 1.12, -L - .27), (0, S * 1.18, -L - .26), (0, S * 1.22, -L - .23), (0, S * 1.25, -L - .19)], tr=(.045, .040, .034, .026, .018, .008))
K.b.ell('chest', [0, S * .96, L * .35], [.085, .085, .20], .09)      # the high withers
K.long(ml=.92, mw=.86, deep=.92, brow=1.25, nose=.95, cheek=1.05); h = K.h; b = K.b
K._c('head', (0, .115, .10), (0, .045, .40), .050, .040, .05); K._e('head', (.085, .115, .02), (.075, .070, .085), .05)      # bridge of the nose, sockets for the horns
K.nos = []; K.freeze(); ED = unit(V(.84, .10, .50)); p, n = K.hit(h(0, .036, .125), ED, .5); EO = (p - K.hc) / H
b.cut('head', h(*(EO + ED * .012)), V(.095, .030, .075) * H, .030 * H, align(ED)); b.ell('head', h(*(EO - ED * .040)), V(.090, .046, .074) * H, .012 * H, align(ED))
EYES['king'] = [(-1.06, -.30), (-.60, .06), (.0, .20), (.60, .20), (1.10, .14), (.80, -.24), (.30, -.50), (-.25, -.56), (-.76, -.46)]
K.look('king', at=tuple(EO - ED * .004), look=tuple(ED), size=.104, top='#6a2a90', low='#ffb45a', tilt=8, lid=.026, glow=.45, lash='#2a0f2c', pupil='#12040f')
K.ear((.120, .060, -.075), (.420, .015, -.150), .072, face=(.25, -.25, 1), mid=.05)
K.freeze()
# ================================================================ the coat hangs in ledges, each tier a layer of the canyon
K.pal('t1', ['#c2503a', '#e8875a', '#ffd9a8'], rough=.8); K.pal('t2', ['#7a2450', '#c2443f', '#f08a62'], rough=.8); K.pal('t3', ['#4a1c5a', '#8a2f62', '#e0607a'], rough=.8); K.pal('crest', ['#b04038', '#f0a070', '#fff0d6'], rough=.8)
bl = K.bline; nm = lambda t: 'chest' if t < .42 else 'spine' if t < .70 else 'hips'
for a, pal, Lk, wk in ((2.45, 't3', .30, .030), (1.95, 't2', .27, .030), (1.45, 't1', .23, .029), (.95, 'crest', .17, .026)):
    K.around(bl, np.linspace(.08, .95, 19), [a], lambda t, q, Lk=Lk: Lk * (.75 + .5 * np.sin(np.pi * t)), wk, nm, pal, lift=.07, tip=.02, flat=.50, out=(0, -3.4, 0), jit=.22)
K.around(K.nline, np.linspace(.10, .66, 9), [.0, .5, 1.0, 1.5, 2.0, 2.5, 3.0], lambda t, a: .22 - .11 * t + .05 * (a > 2.2), lambda t, a: .027 - .008 * t, lambda t: 'chest' if t < .3 else 'neck', lambda t, a: 'crest' if a < .5 else 't1' if a < 1.6 else 't2', out=(0, -1.1, 0), flat=.5, lift=.07, jit=.2)
for t_ in (.35, .62): 
    for s_ in (0, .5): K.tuft(h(.05 + s_ * .1, .19, .0 - t_ * .15), (.15, .35, .9), V(0, 1, 0), .11, .024, 'head', 'crest', .20, .05)
K.around([V(*q) for q in K.tail], [.3, .55, .8], [0, 1.2, 2.4], .10, .024, 'tail2', 'crest', out=(0, .3, -.4))
# ================================================================ painting: canyon wall, evening above and violet dusk below
LC = np.array([X(q) for q in ('#e8734a', '#ffd2a0', '#c2402f', '#f29a62', '#a83248', '#ffe6c4', '#d85a40', '#8a2c5a', '#f0b080', '#c84a4a')])
def wall(A, N, q, P):
    w = noise3(A, 3.2, 3) - .5; y = (A[:, 1] + .16 * w + .10 * A[:, 2] + .03 * np.sin(A[:, 2] * 9)) / .062; i = np.floor(y); u = y - i; wd = .55 + .4 * h01(i, 6); m = len(LC); c = LC[(h01(i, 1) * 997).astype(int) % m]; c2 = LC[(h01(i, 9) * 997).astype(int) % m]; c = mix(c, c2, smooth(wd, wd + .06, u)); low = smooth(1.00, .52, A[:, 1]); c = mix(c, c * .35 + X('#6a2a86') * .75, low * .85); up = smooth(.2, .9, N[:, 1]); c = mix(c, X('#ffd9ae'), up * .35)
    return np.ones(len(A)), c * (1 + .3 * (noise3(A, 40., 2) - .5))[:, None], 0
def face(A, N, q, P):
    x = np.abs(q[:, 0]); m = smooth(-.30, -.12, q[:, 2]) * smooth(-.36, -.24, q[:, 1]); z = q[:, 2]; t = np.clip(.15 + z * 1.25 + .3 * (noise3(A, 9., 3) - .5), 0, 1); c = ramp(['#c04438', '#e07050', '#f6ac7c', '#ffe2bf', '#fff0dc'], t); ch = smooth(.02, -.12, q[:, 1]); c = mix(c, X('#8a3260'), ch * smooth(.45, .1, z) * .55); br = smooth(.045, .020, x) * smooth(.03, .06, q[:, 1]); c = mix(c, X('#fff2da'), br * .7); return m, c * (1 + .22 * (noise3(A, 60., 2) - .5))[:, None], 0
eo = V(*EO); 
marks = [wall, face, K.m_line('#6a1f4e', [eo + V(.0, -.03, .075), eo + V(-.03, -.09, .16), eo + V(-.065, -.13, .27)], .013, head=True), K.m_head('#5a1c4c', eo, (.115, .062, .105), .30), K.m_head('#8a3060', (0, -.075, .62), (.062, .030, .06), .6), K.m_line('#3a1030', [(.018, -.095, .66), (.024, -.066, .655), (.044, -.050, .635)], .009, head=True), K.m_line('#8a2f55', [(.05, .135, .10), (.075, .07, .27), (.045, .03, .44)], .013, head=True), K.m_line('#c8456a', [eo + V(.01, -.06, -.02), (.12, -.10, .02), (.10, -.17, .12)], .020, head=True), K.m_line('#8a2f55', [eo + V(.015, .01, -.07), (.15, -.02, -.02), (.13, -.12, -.06)], .015, head=True)]
K.coat('#e8734a', '#c2503a', '#8a2f62', tex='fur', size=.045, relief=.55, marks=marks, tone=.16, gap=.35, mouthc='#4a1230', nose='#6a2448', rough=.85)
# ================================================================ clear horns: a stack of cut layers, the evening inside
E_ = unit(V(.74, 0, -.67)); U_ = unit(V(.34, 1, -.10)); P0 = V(.105, .130, .005)
def arc(t):
    t = np.maximum(t, 0.); a = np.radians(-14 + 318 * t); R = .80 * (1 - .24 * t); c = P0 + E_ * .74 + U_ * .20; return c + (-E_) * (np.cos(a) * R)[..., None] + U_ * (np.sin(a) * R)[..., None]
hr = lambda t: .178 * (1 - .66 * np.maximum(t, 0) ** 1.25) + .004
nS = 25; ts = np.linspace(.0, 1., nS + 1) ** .94; sides = 6; ang = (np.arange(sides) + .5) / sides * 6.283
def frame(t): e = 1e-3; T = unit(arc(t + e) - arc(t - e)); out = unit(V(1, 0, 0) - T * T[0]); return T, out, np.cross(T, out)
def ringpts(t, k, rgj=None): T, o, w = frame(t); r = hr(t) * k; j = 1. if rgj is None else rgj; return np.array([h(*(arc(t) + (o * np.cos(a) * .86 + w * np.sin(a)) * r * z)) for a, z in zip(ang, np.broadcast_to(j, (sides,)))])
def quads(L, xs, tag, caps=True):
    """Rings of corners joined by flat faces; every face gets a middle, so only real edges are pale."""
    k = len(L[0]); n = len(L); v = [np.vstack(L)]; x = [np.repeat(np.array(xs, float), k)]; f = []; m = n * k; c = v[0].mean(0)
    for l in range(n - 1):
        for q in range(k): q4 = [l * k + q, l * k + (q + 1) % k, (l + 1) * k + (q + 1) % k, (l + 1) * k + q]; v.append(v[0][q4].mean(0)[None]); x.append([.95]); f += [[q4[z], q4[(z + 1) % 4], m] for z in range(4)]; m += 1
    for l in (0, n - 1) if caps else (): v.append(L[l].mean(0)[None]); x.append([.6]); f += [[l * k + q, l * k + (q + 1) % k, m] for q in range(k)]; m += 1
    v = np.vstack(v); return v, ek.outer(v, np.array(f), c), np.concatenate(x) * .999 + 2 * tag
rg = np.random.default_rng(4); C = np.array([h(*arc(t)) for t in np.linspace(0, 1, 60)])
for i in range(nS):
    t0, t1 = ts[i], ts[i + 1]; dt = t1 - t0; j = rg.uniform(.93, 1.08, sides); big = 1.10 if i % 3 == 0 else 1.; A_, B_, C_, D_ = ringpts(t0 + dt * .02, .84 * big, j), ringpts(t0 + dt * .22, 1.08 * big, j), ringpts(t0 + dt * .74, 1.02 * big, j), ringpts(t0 + dt * .99, .80 * big, j)
    if i == nS - 1: C_, D_ = ringpts(t0 + dt * .5, .7, j), ringpts(t1, .06, j)
    K.glass(*quads([A_, B_, C_, D_], [.35, 0, 0, .35], i), clear, 'head', mirror=True)
def evening(P, N, x):
    A = absx(P); d, j = cKDTree(C).query(A); t = j / 59.; w = noise3(A, 7., 3) - .5; c = ramp(['#e8402a', '#ff8a2a', '#ffd86a', '#ff9a2e', '#f8543a', '#dc2e66', '#a02890', '#5a2596', '#34207a'], np.clip(t + .05 * w, 0, 1)); cl = smooth(.35, .8, np.sin(A[:, 1] * 120 + 6 * w)) * smooth(.2, .5, t); c = mix(c, X('#8a2a70'), cl * .45); return c, 0 * t, np.full(len(P), .6), c * (.62 - .25 * t)[:, None]
CT = np.linspace(.015, .965, 40); q = sweep([h(*arc(t)) for t in CT], [hr(t) * H * .74 for t in CT], n=60, seg=9, up=(1, 0, 0)); K.put(q[0], q[1], .5, evening, 'head', True, hard=False)
def sun(P, N, x): return np.tile(X('#fff2c0'), (len(P), 1)), np.zeros(len(P)), np.full(len(P), .6), np.tile(X('#ffe6a0') * 1.2, (len(P), 1))
v, f = ek.blob(np.random.default_rng(1), 2); v = unit3(v); K.put(v * hr(.25) * H * .90 + h(*arc(.25)), f, .5, sun, 'head', True, hard=False)
for i in range(6):      # low salt grown over the brow, where the horns come out of the bone
    a = (i / 5 - .5) * 3.4 + .4; T, o, w_ = frame(.0); s_ = o * np.sin(a) + w_ * np.cos(a) * np.sign(w_[2]); K.shard(h(*(arc(.0) + s_ * .125)), unit(T + s_ * .10), (.17, .11, .20, .13, .18, .10)[i] * H, .040 * H, salt, 'head', True, seed=i, flat=.6)
# ================================================================ legs of salt, split hooves
def shin(bone, a, c, r0, r1, seed, back):
    T = unit(c - a); fr = align(T, (0, 0, 1)); n = 7; an = (np.arange(n) + .3) / n * 6.283; rg = np.random.default_rng(seed); j = rg.uniform(.92, 1.1, n); lv = np.array([0, .10, .34, .42, .70, .78, 1.0]); rr = np.array([.70, 1.12, 1.0, 1.10, .96, 1.10, 1.02]) * np.interp(lv, [0, 1], [r0, r1]); l = np.linalg.norm(c - a); V_ = np.vstack([a + T * l * t + (np.outer(np.cos(an), fr[:, 0]) + np.outer(np.sin(an), fr[:, 2])) * (r * j)[:, None] for t, r in zip(lv, rr)]); f = [t for q_ in range(len(lv) - 1) for q in range(n) for t in ([q_ * n + q, q_ * n + (q + 1) % n, (q_ + 1) * n + q], [q_ * n + (q + 1) % n, (q_ + 1) * n + (q + 1) % n, (q_ + 1) * n + q])]; f = np.array(f); nn = np.cross(V_[f[:, 1]] - V_[f[:, 0]], V_[f[:, 2]] - V_[f[:, 0]]); mc = V_[f].mean(1); ax = a + np.outer((mc - a) @ T, T); f[((nn * (mc - ax)).sum(1) < 0)] = f[((nn * (mc - ax)).sum(1) < 0)][:, ::-1]
    m = V_[f].mean(1); n0 = len(V_); f2 = np.concatenate([np.c_[f[:, [0, 1]], np.arange(len(f)) + n0], np.c_[f[:, [1, 2]], np.arange(len(f)) + n0], np.c_[f[:, [2, 0]], np.arange(len(f)) + n0]]); K.put(np.vstack([V_, m]), f2, np.r_[np.full(n0, .08), np.full(len(m), .8)], salt, bone, True)
    for i, (t, L_) in enumerate(((.02, .13), (.10, .095), (.02, .10))): K.shard(a + T * l * t + fr[:, 0] * (i - 1) * r0 * .5 + V(0, 0, back * r0 * .6), V((i - 1) * .22, 1, back * .42), L_, .020, salt, bone, True, seed=seed + i)
fr_, bk_ = K.fr, K.bk
shin('fcR', fr_[2] + V(0, .045, 0), V(fr_[3][0], .085, fr_[3][2]), .043, .037, 3, -1); shin('bcR', bk_[2] + V(0, .035, -.004), V(bk_[3][0], .085, bk_[3][2]), .043, .037, 5, -1)
for bone, j in HOOF:
    for sx in (-1, 1): K.poly_slab([(-.030, -.060), (.024, -.062), (.034, .0), (.026, .062), (.002, .092), (-.020, .060)] * V(sx, 1), .0, .088, salt, bone, True, o=(j[0] + sx * .031, .0, j[2] + .012), bevel=.35, tilt=(0, -.22), taper=-.12, frame=rot(0, sx * 9))
for t_ in np.linspace(.04, .98, 13):      # the ridge
    p, T, n = K.aim(bl, t_, 0.); s_ = np.sin(np.pi * (.15 + .75 * t_)) * (1 if int(t_ * 12 + .5) % 2 else .66); K.shard(p - n * .015, n * 1. - T * -.0 + unit(T) * .8, .165 * s_, .030 * (.6 + .5 * s_), salt, nm(t_), False, seed=int(t_ * 100), flat=.7)
K.pal('root', ['#5a2450', '#a8485e', '#f0b48a', '#fff0dc'], rough=.8); rg = np.random.default_rng(6)
for i in range(13):      # the beard of roots
    a = rg.uniform(-1, 1); z = rg.uniform(.02, .40); L_ = .30 * rg.uniform(.6, 1.1) * (1.15 - abs(z - .22) * 1.6); p, n = K.hit(h(a * .03, -.06, z), V(a * .25, -1, 0), .4); d = V(a * .05, -1, -.18); K.hard2([p + V(0, .015, 0), p + d * L_ * .3 + V(rg.normal() * .012, 0, .012), p + d * L_ * .65 + V(rg.normal() * .02, 0, -.022), p + d * L_ + V(rg.normal() * .03, 0, .015)], [.0125, .0100, .0065, .0008], 'root', 'jaw', False, n=16, seg=6)
# ================================================================ pose: climbing, one hoof already reaching for a ledge that is only just growing
D = np.radians
K.pose = {'hips': [D(-25), 0, 0], 'chest': [D(-3), D(4), 0], 'neck': [D(27), D(14), D(-2)], 'head': [D(3), D(24), D(-8)], 'tail0': [D(14), 0, 0]}
X_ = fr_[3][0]; tipf, tipb = V(fr_[3][0], .0, fr_[3][2] + .02), V(bk_[3][0], .0, bk_[3][2] + .02)
F = dict(fL=(-X_ * .9, .44, .50), fR=(X_ * 1.15, .86, .80), bR=(X_ * 1.05, .06, -.66), bL=(-X_, .21, -.26))
for q, T in F.items(): s_ = V(-1 if q[1] == 'L' else 1, 1, 1); K.reach([q[0] + z + q[1] for z in 'abc'], (tipf if q[0] == 'f' else tipb) * s_, T, (0, 0, 0), start=[(-.5, 0, 0), (.6, 0, 0)] if q[0] == 'f' else [(.2, 0, 0), (0, 0, 0)])
# ================================================================ the ledges: one under every hoof, on a bone of its own that hangs on that foot; two older ones crumble behind
def ledge(c, r, seed, bone, grow=1., deep=1.):
    c = V(*c); rg = np.random.default_rng(seed)
    for i, (k, y0, y1) in enumerate(((1.30, -.050, 0), (.78, -.100, -.056))):      # one broad slab and its root
        q = irregular(6, r * k, seed + i, .20, (.95, 1.05)) + (0, -.02); K.poly_slab(q, y0, y1, salt, bone, o=c, bevel=.10, tilt=(0, 0), jag=.010, seed=seed + i)
    for i in range(5): a = i / 4 * 6.283 + rg.uniform(0, .5); rr = 0 if i == 4 else r * rg.uniform(.35, .50); K.shard(c + V(np.cos(a) * rr, -.09, np.sin(a) * rr), V(np.cos(a) * .22, -1, np.sin(a) * .22), (.17 if i == 4 else rg.uniform(.06, .11)) * deep, .034 * r / .15, salt, bone, seed=seed * 9 + i)
    for i in range(int(3 * grow)): a = 2.2 + i * .55; K.shard(c + V(np.cos(a) * r * .98, -.02, np.sin(a) * r * .98), V(np.cos(a) * .4, 1, np.sin(a) * .4), (.13, .08, .10, .06, .08)[i % 5], .020, salt, bone, seed=seed * 5 + i)
K.up = .23
for i, q in enumerate(('fL', 'fR', 'bL', 'bR')): c = (tipf if q[0] == 'f' else tipb) * V(-1 if q[1] == 'L' else 1, 1, 1); K.b.bone(f'orb{i}', q[0] + 'c' + q[1], c - V(0, .04, 0)); ledge(c, .150 if q != 'fR' else .135, 11 + i, f'orb{i}', 1.6 if q == 'fR' else .8)
for i, (c, r) in enumerate((((.04, .30, -1.02), .115), ((-.05, .40, -1.34), .075))): K.b.bone(f'orb{4 + i}', 'hips', c); ledge(c, r, 31 + i, f'orb{4 + i}', .5, .7); K.pose[f'orb{4 + i}'] = [D(25), 0, 0]
K.lift = .24
from wonder import wonder
wonder(K, trace='dust', power='head', reach=.45)
K.save(res=.0062, tris=60000)
