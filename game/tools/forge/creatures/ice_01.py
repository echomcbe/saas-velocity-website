"""ICE 1. Snow leopard, lead of the ice class. IRBISAR, the Ghost of the High Pass.
Power: the crystal mane, it has just torn loose from the fur and flies outward in three rings, Crystal Mane; behind it the whole body streams away as snow.
ONE IDEA: a leopard in front, and from the ribs back only falling snow that still walks. You see him coming; when you turn round there was never anybody there.
WHAT CANNOT BE:
  * behind the ribs there is no body. There is a snowfall in the shape of a cat: haunches, legs and a plume of a tail, blue dusk seen through it, and the hind paws dissolve before they touch. He leaves no tracks.
  * his rosettes do not stay on him. They come loose where the coat turns into snow and drift off as rings of frost.
  * between the tips of the horns hangs one snowflake that never lands.
HIS RING: two horns of clear ice that almost close into a ring, with the snowflake caught between the tips.
SHAPE MOTIF: the open ring (horns, rosettes, frost rings, curve of the tail). OUTLINE: low stalking cat, giant horns, endless plume.
FLOW: nose, brow, horns, back over the shoulder, and then the wind takes everything. COLOUR: snow white into ultramarine with lilac shade, cyan ice.
WHY ICE: he lives above the tree line of the Himalaya, and people who follow him for years only ever find snow."""
import sys, os, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.optimize import fsolve
import kit as kit_, hero as hero_, forge as forge_
import fast_simplification as fs_
GLOW = '#8fb4ff'
X_ = hexc
FURV = []
WHITE, PALE, LILAC, ULTRA, DEEP, CYAN, FROST = [X_(q) for q in ('#fbfcff', '#d6dcff', '#a99cf0', '#2f45d8', '#141a78', '#4fd8f5', '#eaf9ff')]
def soft_normals(v, f, _n=kit_.normals):
    """Fur locks are lit like the body under them, so they read as one soft coat and not as scales."""
    n = _n(v, f)
    if FURV: d, _ = cKDTree(np.vstack(FURV)).query(v, workers=-1); m = d < 1e-7; g = grads(K.base, v[m]); w = smooth(-.35, .35, (g * n[m]).sum(1))[:, None]; q = g * .82 * w + n[m] * (1 - .80 * w); n[m] = q / (np.linalg.norm(q, axis=1, keepdims=True) + 1e-9)
    return n
kit_.normals = soft_normals
class Snow(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        if p.get('fur'): return furpaint(s, p, t, x, P)
        if not p.get('ice'): return super()._pal(p, t, x, P, N, wob)
        k = p['ice']; f = N @ unit(V(.45, .65, .60)); c = ramp(p['c'], np.clip(t + .12 * f * (1 - t), 0, 1)); c = c * (1 + .42 * f)[:, None]; c = mix(c, X_('#bfeaff'), .42 * x ** 2 * smooth(.05, .3, t))          # deep core, pale edges, every facet catches its own light
        fr = np.abs(noise3(P, 9., 3) - .5); fr = smooth(.022, .003, fr) * smooth(.05, .2, t); c = mix(c, X_('#e6faff'), fr * p.get('crack', .30))                              # healed cracks deep inside the ice
        rim = smooth(*p.get('rimr', (.80, .99)), x); c = mix(c, X_('#ecf8fd'), rim * .85); root = smooth(.20, .0, t + .10 * (noise3(P, 30., 2) - .5)) * k; c = mix(c, X_('#eef4fb'), root)
        g = p['glow']; return c, 0 * t, np.full(len(t), .16) + .45 * root, c * (g * (.30 + .70 * smooth(.2, .9, t)) * (1 - root) * (1 - .8 * rim))[:, None]
    def _skin(s, P, N): return paint(s, P, N)
K = Snow('ice_01'); b = K.b; B = b.bone
def dense_unwrap(groups):
    """Texture density by region, each region cut free as a whole (the library enlarges the head with one hard cut that smears the triangles on it). Lives in this file only."""
    base = kit_.unwrap
    def f_(v, f, n, size):
        c = v[f].mean(1); g = np.full(len(f), len(groups)); sc = [k for k, _ in groups] + [1.]
        for i, (_, t) in list(enumerate(groups))[::-1]: g[t(c)] = i
        m = len(v); mi, f2, uv = base(np.concatenate([v * k for k in sc]), f + (g * m)[:, None], np.concatenate([n] * len(sc)), size); return mi % m, f2, uv
    kit_.unwrap = f_
# ================= colours of the added parts
ICE = ['#dff2ff', '#7fd4fb', '#2f8fe8', '#49c9f7', '#e2fbff']
for n, cs, g in (('ice', ICE, .14), ('horn', ['#a9b8ff', '#3a55e0', '#2a6fe0', '#38c4f2', '#dcfdff'], .16), ('claw', ['#7f8fe0', '#a6dcf8', '#eefbff'], .0)): K.pal(n, cs, glow=g); K.pals[n]['ice'] = 1.
K.pals['horn'].update(crack=.10, rimr=(.86, 1.02)); K.pal('coat', ['#ffffff']); K.pals['coat']['fur'] = 'coat'; K.pal('white', ['#ffffff']); K.pals['white']['fur'] = 'white'; K.pal('flake', ['#ffffff', '#dfe6ff'], glow=.55); K.pal('ring', ['#3f63f0', '#7fdcff'], glow=.60); K.pals['ring']['c'] = ['#4a6bf5', '#8fe6ff']
# ================= body: long, low, spring-loaded. In front a cat
H = K.H = .84; K.S, K.L, K.G, K.leg = .86, .46, .2, .86; HC = K.hc = V(0, .90, 1.00); NK = [V(0, .81, .50), V(0, .87, .72)]; K.nk = NK; K.nb = NK[0]
TAIL = [V(*q) for q in ((0, .86, -.66), (0, .80, -.90), (0, .78, -1.18), (0, .92, -1.45), (0, 1.20, -1.60), (0, 1.52, -1.58), (0, 1.80, -1.46), (0, 2.06, -1.44), (0, 2.30, -1.62))]; K.tail = TAIL
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .80, -.46]); B('spine', 'hips', [0, .78, -.06]); B('chest', 'spine', [0, .76, .32]); B('neck', 'chest', NK[0]); B('head', 'neck', HC + V(0, -.10, -.16) * H); B('jaw', 'head', HC + V(0, -.12, .02) * H)
TL = catmull(TAIL, 121); NT = 8
for i in range(NT): B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', TL[i * 15])
FR = [V(.180, .74, .42), V(.262, .43, .23), V(.245, .165, .43), V(.245, .075, .47)]; BK = [V(.130, .80, -.48), V(.268, .47, -.20), V(.240, .250, -.68), V(.240, .080, -.58)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
# trunk
b.ell('chest', [0, .672, .37], [.248, .300, .330], .08, rot(-6)); b.ell('chest', [0, .65, .56], [.185, .225, .185], .08); b.cap('spine', [0, .700, .24], [0, .712, .09], .238, .222, .12)
b.ell('chest', [.118, .890, .30], [.058, .165, .150], .06, rot(-24, 0, 14)); b.ell('chest', [.180, .72, .42], [.100, .205, .168], .06, rot(-26, 0, 8))      # the high shoulder blade of a stalking cat, the round shoulder under it
b.chain(['chest', 'neck', 'neck'], [V(0, .73, .42), NK[0], NK[1], HC + V(0, -.02, -.14)], (.225, .205, .182, .160), .10)
# front leg: round shoulder, triceps, elbow beside the ribs, forearm that swells and narrows to the wrist
b.cap('faR', FR[0], FR[1], .112, .078, .05); b.ell('faR', lerp(FR[0], FR[1], .46) + V(.010, 0, -.045), [.090, .178, .118], .04, align(FR[1] - FR[0])); b.ell('faR', lerp(FR[0], FR[1], .60) + V(.004, 0, .035), [.068, .118, .072], .03, align(FR[1] - FR[0])); b.ell('fbR', FR[1] + V(.004, .008, -.022), [.054, .056, .056], .03)
b.cap('fbR', FR[1], FR[2], .078, .052, .035); b.ell('fbR', lerp(FR[1], FR[2], .26) + V(.012, .012, .020), [.078, .122, .086], .03, align(FR[2] - FR[1])); b.ell('fbR', lerp(FR[1], FR[2], .36) + V(-.012, -.010, -.012), [.062, .126, .066], .03, align(FR[2] - FR[1])); b.ell('fcR', FR[2] + V(0, .004, .006), [.058, .046, .054], .02); b.cap('fcR', FR[2], FR[3], .056, .070, .035)
K.claws = []
def catpaw(bone, j, k=1.):
    """Snowshoe: one broad soft pad, four knuckled toes in an arc, a thumb inside."""
    c = V(j[0] + .004, .058 * k, j[2] + .040 * k); b.ell(bone, c, V(.092, .060, .092) * k, .03); b.ell(bone, c + V(0, .034, -.034) * k, V(.060, .050, .062) * k, .035)
    for i in range(4):
        a = (i - 1.5) / 1.5; x = a * .083; z = .084 - .034 * abs(a) ** 1.6; d = unit(V(a * .34, 0, 1)); p = c + V(x, .006, z) * k; b.ell(bone, p, V(.0272, .043, .050) * k, .006, rot(0, a * 19)); q = p + (d * .040 + V(0, -.022, 0)) * k; b.ell(bone, q, V(.0275, .032, .035) * k, .006, rot(0, a * 19)); K.claws.append((bone, q + (d * .024 + V(0, .006, 0)) * k, unit(d + V(0, -.45, 0)), k * 1.15))
    for i in range(3): a = (i - 1) * .55; b.cut(bone, c + V(a * .083, .040, .112 - .020 * abs(a)) * k, V(.0050, .034, .060) * k, .010, rot(24, a * 19))      # clear gaps between the toes
    b.ell(bone, c + V(-.092, .014, -.010) * k, V(.022, .030, .036) * k, .010); K.toes = getattr(K, 'toes', []) + [(bone, c, k)]
catpaw('fcR', FR[3], 1.32)
# ================= behind the ribs: the same cat, but only the snow knows its shape. A second sculpture that becomes a see-through skin
GB = Body(); GB.names = b.names; GB.bones = b.bones; BF, KC, KT = b, list(K.claws), list(K.toes); b = GB
b.cap('spine', [0, .702, .10], [0, .725, -.34], .243, .212, .12); b.ell('hips', [0, .770, -.50], [.222, .230, .275], .09)
# hind leg: big folded thigh, knee, calf, clear heel
b.cap('baR', BK[0], BK[1], .155, .092, .06); b.ell('baR', lerp(BK[0], BK[1], .36) + V(.004, .0, -.050), [.136, .250, .210], .06, align(BK[1] - BK[0])); b.ell('baR', lerp(BK[0], BK[1], .62) + V(.016, .010, .040), [.096, .172, .108], .04, align(BK[1] - BK[0])); b.ell('bbR', BK[1] + V(.004, .0, .020), [.064, .064, .060], .03)
b.cap('bbR', BK[1], BK[2], .080, .044, .035); b.ell('bbR', lerp(BK[1], BK[2], .30) + V(.006, -.026, -.010), [.072, .145, .080], .035, align(BK[2] - BK[1])); b.ell('bcR', BK[2] + V(0, .012, -.018), [.042, .050, .048], .018); b.cap('bcR', BK[2], BK[3], .050, .066, .03)
catpaw('bcR', BK[3], 1.18); K.claws, K.toes = KC, KT
TR = np.interp(np.linspace(0, 1, 121), [0, .08, .25, .45, .62, .80, .92, 1], [.105, .110, .150, .205, .235, .230, .190, .10])
for i in range(0, 120, 4): b.cap(f'tail{min(NT - 1, i // 15)}', TL[i], TL[min(120, i + 4)], TR[i], TR[min(120, i + 4)], .05)
b.cap('hips', [0, .82, -.56], TAIL[0], .130, .102, .08); b = BF; GA = GB.arrays()
# ================= head: short, broad and round, everything a wolf is not
c, e = K._c, K._e; K.nz = .375; h = K.h
e('head', (0, .030, -.030), (.225, .200, .230), .06); e('head', (0, .095, .085), (.155, .112, .148), .08); e('head', (.140, -.060, .055), (.102, .112, .132), .08)
c('head', (0, .060, .185), (0, -.008, .312), .064, .050, .06); e('head', (.112, -.052, .190), (.060, .040, .055), .05)                                # straight nose bridge, cheekbone under the eye
e('head', (.045, -.086, .302), (.057, .051, .068), .020); e('head', (0, -.021, .346), (.037, .022, .026), .016); e('head', (0, -.082, .322), (.026, .034, .040), .015); e('head', (.072, -.070, .200), (.046, .044, .070), .035)      # whisker pads, nose
e('jaw', (0, -.145, .110), (.095, .050, .135), .06); e('jaw', (0, -.150, .280), (.044, .033, .052), .03)
e('head', (.050, -.042, .230), (.026, .018, .040), .022)                                                                                          # cheek skin between nose and eye corner, no pit there
AT, LK = (.112, .014, .224), unit(V(.46, .03, .88)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .030)), V(.092, .068, .044) * H, .040 * H, rot(0, 27, 8)); b.ell('head', h(*(a_ - LK * .058)), V(.084, .076, .066) * H, .012 * H, rot(0, 27, 0))                 # socket, then the eyeball in it
EYES['leopard'] = [(-1.10, -.34), (-.64, .18), (-.06, .50), (.54, .58), (1.12, .50), (.98, -.02), (.50, -.46), (-.16, -.64), (-.74, -.58)]
K.look('leopard', at=AT, look=tuple(LK), size=.080, top='#2f45d8', low='#8ff6ff', tilt=5, lid=0, slit=.37, tall=.30, iris=(.04, -.04, .74), glow=.60)
def lid(off, r, d_, i0, i1, k):
    """Eyelid and brow: a soft roll of skin that follows the upper edge of the eye without cutting into it."""
    q = K.dec[0]; p = catmull([(x_, y_, 0) for x_, y_ in EYES['leopard'][:5]], 9)[:, :2]; o = q['o'] + (q['u'] * (p[:, :1] * 1.04) + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_ * H
    for i in range(i0, i1): b.cap('head', o[i], o[i + 1], r * H * (1 - .35 * abs(i - 4) / 4), r * H * (1 - .35 * abs(i - 3) / 4), k * H)
e('head', (.088, .084, .135), (.092, .058, .092), .06); lid(.34, .012, -.002, 0, 8, .030)
MX, MY = [0, .022, .046, .072, .098, .124, .16], [-.122, -.131, -.137, -.134, -.125, -.119, -.122]; lipy = lambda x_: np.interp(np.abs(x_), np.linspace(0, .16, 60), catmull(np.c_[MX, MY, np.zeros(7)], 60)[:, 1])      # the true cat mouth: two soft arcs under the whisker pads, corners level: calm, no smirk
for x_ in np.linspace(.004, .074, 10): b.cut('jaw', h(x_, lipy(x_), .290), V(.0062, .0030, .110) * H, .006 * H, rot(0, 0, np.degrees(np.arctan2(lipy(x_ + .004) - lipy(x_ - .004 if x_ > .004 else x_), .008 if x_ > .004 else .004))))
K.my = lambda P: K.hc[1] + H * lipy(P[:, 0] / H); K.mz = (.18, .40)
b.cut('head', h(.025, -.034, .374), V(.011, .008, .014) * H, .006 * H, rot(0, 30, -24)); K.nos = []
ER = rot(-10, 26, -34); b.ell('head', h(.182, .192, -.020), V(.092, .112, .042) * H, .035, ER); b.cut('head', h(.194, .202, .026), V(.060, .080, .026) * H, .012, ER)      # small round ears, set wide and low
K.nline = catmull([V(0, .72, .38), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0] + V(0, 0, -.02), V(0, .72, .30), V(0, .70, .0), V(0, .74, -.36), V(0, .82, -.62), TAIL[0]], 60)
K.freeze()
from eyes import alive
def eye_paint(x, y, shape, top='', low='', pupil='', lash='', white=None, slit=.3, tall=.3, iris=(0, 0, .7), edge=.13, glow=.6, spark=1.):
    """The iris is a snowflake of light round a dark pupil, ultramarine at the rim."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = iris; r = np.hypot(x - ix, y - iy) / ir; a = np.arctan2(y - iy, x - ix); a6 = np.abs((a / 6.283 * 6 + 100) % 1 - .5) / 6 * 6.283; ac = r * np.sin(a6); al = r * np.cos(a6); wa = np.interp(r, [.3, 1.], [.060, .026]); arm = smooth(1.15, .35, ac / wa); br = np.zeros(n)
    for k in (.50, .68, .84): br = np.maximum(br, smooth(.044, .006, np.abs((al - k) - ac * .9)) * (ac < (1 - k) * .55 + .04))
    fr = noise3(np.c_[x.ravel() * 9, y.ravel() * 9, 0 * x.ravel()], 1., 3).reshape(n); fl = np.maximum(arm, .80 * br) * smooth(1.0, .72, r) * smooth(slit * .95, slit * 1.35, r) * (.45 + .75 * smooth(.32, .62, fr)); fs = np.roll(np.roll(fl, int(n[0] * .010), 0), int(n[0] * .006), 1); W = mix(np.broadcast_to(X_('#1a1f6a'), n + (3,)), X_('#6a7cf0'), smooth(.5, -.6, y)); g = mix(mix(np.broadcast_to(X_('#7ff0ff'), n + (3,)), X_('#37a8f5'), smooth(.35, .70, r)), X_('#2a3bd0'), smooth(.70, .98, r)); g = mix(g, X_('#1a1f86'), smooth(0, .5, y - iy) * .45); g = mix(g, X_('#1c49c4'), fs * .42); g = mix(g, X_('#dcf8ff'), fl * .62); im = smooth(1.03, .97, r); c = mix(W, g, im); e = g * (im * glow)[..., None]; pm = smooth(1.10, .90, r / slit); c = mix(c, X_('#070a26'), pm); e = e * (1 - pm)[..., None]; sh = smooth(-.36, .02, d) * smooth(-.05, .30, y); c = c * (1 - .50 * sh)[..., None]; e = e * (1 - .5 * sh)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X_('#0b0e34'), c.shape), c, inn); e = e * inn[..., None]; up = edge * (.50 + .70 * smooth(-.25, .25, y)); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=iris, pupil=(slit, slit), calm=0.45, edge=edge)          # eyes.py: depth, soft pupil, shadow of the lid, wet rim
hero_.eye_paint = eye_paint
# ================= ice tools: flat facets, sharp edges, always in ordered rows
def emit(v, tt, xx, pal, bone, mirror, C):
    v = np.array(v); f = np.arange(len(v)).reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); m_ = v[f].mean(1); mid = C[cKDTree(C).query(m_)[1]]; fl = (nn * (m_ - mid)).sum(1) < 0; f[fl] = f[fl][:, ::-1]; K.parts.append(((v, f, np.c_[np.array(tt) + 2 * K.T(pal), np.array(xx)]), 8, bone, mirror))
def shard(p, d, n, L_, w, pal, bone, th=.42, bend=.0, side=0., mirror=True, m=6, prof=(.50, 1., .94, .66, .34, .0), t0=0., t1=1.):
    """One curved blade of clear ice with a ridge along the middle. n: where the broad face looks, bend: tip bends towards n."""
    d = unit(V(*d)); n = np.asarray(n, float); n = unit(n - d * np.dot(n, d)); q = np.cross(d, n); t = np.linspace(0, 1, m); W = np.interp(t, np.linspace(0, 1, len(prof)), prof) * w; C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2)[:, None]; R_ = [C + q * W[:, None], C + n * (W * th)[:, None] - q * (W * .14)[:, None], C - q * W[:, None], C - n * (W * th * .8)[:, None]]; v, tt, xx = [], [], []
    for i in range(m - 1):
        for j in range(4):
            k = (j + 1) % 4; a, b_, c_, d_ = R_[j][i], R_[k][i], R_[k][i + 1], R_[j][i + 1]; xa, xb = (1., 0.) if j % 2 == 0 else (0., 1.); T0, T1 = lerp(t0, t1, t[i]), lerp(t0, t1, t[i + 1])
            v += [a, b_, c_]; tt += [T0, T0, T1]; xx += [xa, xb, xb]
            if W[i + 1] > 1e-6: v += [a, c_, d_]; tt += [T0, T1, T1]; xx += [xa, xb, xa]
    emit(v, tt, xx, pal, bone, mirror, C)
def icehorn(pts, rad, knots, pal, bone='head', seg=8, bump=.17):
    """Ibex horn in ice: rings of frost like year rings, clear faceted ice between them, a long clean tip."""
    n = knots * 4 + 13; C = catmull([h(*p) for p in pts], 400); t = np.r_[np.linspace(0, .80, knots * 4 + 1), np.linspace(.80, 1, 13)[1:]]; ix = np.clip((t * 399).astype(int), 0, 399); C = C[ix]; T = unit3(np.gradient(C, axis=0)); R = np.interp(t, np.linspace(0, 1, len(rad)), rad) * H; kn = np.zeros(n); kn[1:knots * 4 + 1:4] = 1.; kn[2:knots * 4 + 1:4] = .55; kn[0] = .3; fade = np.interp(t, [0, .55, .80], [1, .8, .35]); R = R * (1 + bump * kn * fade); u = V(0, 0, 1.); ring = []
    for i in range(n): u = unit(u - T[i] * np.dot(u, T[i])); w = np.cross(T[i], u); a = (np.arange(seg) + .5) / seg * 6.283; ring.append(C[i] + (u[None] * np.cos(a)[:, None] * 1.12 + w[None] * np.sin(a)[:, None] * .86) * R[i])
    v, tt, xx = [], [], []
    for i in range(n - 1):
        for j in range(seg): k = (j + 1) % seg; A_, B_, C_, D_ = ring[i][j], ring[i][k], ring[i + 1][k], ring[i + 1][j]; x0, x1 = .20 + .80 * kn[i] * (kn[i] > .9), .20 + .80 * kn[i + 1] * (kn[i + 1] > .9); v += [A_, B_, C_, A_, C_, D_]; tt += [t[i], t[i], t[i + 1], t[i], t[i + 1], t[i + 1]]; xx += [x0, x0, x1, x0, x1, x1]
    emit(v, tt, xx, pal, bone, True, C)
# ================= HIS RING: two ibex horns of ice that almost meet
HORN = [(.080, .140, .040), (.150, .275, .025), (.305, .410, -.050), (.430, .600, -.160), (.450, .810, -.290), (.365, .985, -.410), (.215, 1.085, -.510), (.042, 1.100, -.580)]
icehorn(HORN, [.072, .082, .082, .078, .068, .053, .033, .001], 9, 'horn')
def tris(v, tt, xx, pal, bone, mid):
    """Loose flat triangles, turned outward from their own middle points."""
    v = np.asarray(v, float); f = np.arange(len(v)).reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = (nn * (v[f].mean(1) - mid)).sum(1) < 0; f[fl] = f[fl][:, ::-1]; K.parts.append(((v, f, np.c_[np.asarray(tt, float) + 2 * K.T(pal), np.asarray(xx, float)]), 8, bone, False))
def snowflake(c, Q, r, th=.05):
    """A six-armed crystal: broad arms with one pair of side arms. Returns triangles and their middle points."""
    v, m = [], []; X, Y, Z = Q.T
    def bar(a, b_, w): d = unit(b_ - a); s_ = np.cross(d, Z) * w; o_ = Z * w * .8; k = lerp(a, b_, .38); p = [a, k + s_, k + o_, k - s_, k - o_, b_]; q = [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4)]; [(v.extend(p[i] for i in t), m.append(k)) for t in q]
    for i in range(6):
        a = i / 6 * 6.283; d = X * np.cos(a) + Y * np.sin(a); bar(c, c + d * r, r * th * 1.3)
        for s_ in (-1, 1): e_ = X * np.cos(a + s_ * 1.0) + Y * np.sin(a + s_ * 1.0); bar(c + d * r * .50, c + d * r * .50 + e_ * r * .34, r * th)
    return v, m
def frame(z): z = unit(V(*z)); x = unit(np.cross(V(0, 1, .01), z)); return np.stack([x, np.cross(z, x), z], 1)
FC = h(0, 1.105, -.590); B('orb0', 'head', FC); v_, m_ = snowflake(FC, frame((.25, .15, 1)), .150 * H, .070); tris(v_, [.3] * len(v_), [0.] * len(v_), 'flake', 'orb0', np.array(m_))          # the snowflake between the tips
# ================= fur: fine pointed locks in rows. They carry the colours of the coat under them
def fuzz(p, d, n, L_, w, bone, pal='coat', lift=.12, tip=.04, curl=0., sag=0., mirror=None, flat=.30, m=5):
    p = np.asarray(p, float); mirror = p[0] > .012 if mirror is None else mirror; f = unit(V(*d)); n = np.asarray(n, float)
    if not mirror: f = unit(f * V(0, 1, 1)); n = n * V(0, 1, 1); p = p * V(0, 1, 1)
    n = unit(n - f * np.dot(n, f)); sd = np.cross(f, n); L_ = L_ * K.r.uniform(.88, 1.12); C = catmull([p - n * w * .55 - f * w * .8, p + f * L_ * .30 + n * L_ * lift, p + f * L_ * .66 + n * L_ * lift * .95 + sd * curl * L_ * .10 - V(0, sag * .35 * L_, 0), p + f * L_ + n * L_ * tip + sd * curl * L_ * .30 - V(0, sag * L_, 0)], m); t = np.linspace(0, 1, m); R = np.interp(t, [0, .2, .45, .72, .9, 1], [.30, .88, .95, .58, .26, 0]) * w; v, tt, xx = [], [], []
    dn = n * 2e-5
    for i in range(m - 1): l_, r_ = C[i] + sd * R[i], C[i] - sd * R[i]; v += [l_, C[i] + n * R[i] * flat, r_, l_ - dn, C[i] - n * R[i] * flat * .5, r_ - dn]; tt += [t[i]] * 6; xx += [1., 0., 1., 1., .6, 1.]
    v += [C[-1], C[-1] - dn]; tt += [1., 1.]; xx += [0., .6]; f_ = []; N_ = (m - 1) * 6; up = np.array([k % 6 < 3 for k in range(N_)] + [True, False])
    for i in range(m - 2):
        for a, b_, sg in ((0, 1, 1), (1, 2, 1), (3, 4, -1), (4, 5, -1)): a, b_ = (a, b_) if sg > 0 else (b_, a); o = i * 6; f_ += [[o + a, o + 6 + a, o + b_], [o + b_, o + 6 + a, o + 6 + b_]]
    o = (m - 2) * 6; f_ += [[o, N_, o + 1], [o + 1, N_, o + 2], [o + 4, N_ + 1, o + 3], [o + 5, N_ + 1, o + 4]]; v = np.array(v); f_ = np.array(f_); g = v[f_[0]]; f_ = f_ if np.dot(np.cross(g[1] - g[0], g[2] - g[0]), n) > 0 else f_[:, ::-1]
    K.parts.append(((v, f_, np.c_[np.array(tt) + 2 * K.T(pal), np.array(xx)]), 8, bone, bool(mirror))); FURV.extend([v[up], v[up] * V(-1, 1, 1)])
rj = lambda a: K.r.uniform(-a, a)
for bone, c_, k_ in K.toes:                                                                                                                       # snowshoe fur between and over the toes
    for i in range(3):
        a = (i - 1) * .55
        for q_, z_, L_ in ((-.008, .048, .052), (.008, .056, .046)): p, n = K.hit(c_ + V(a * .083 + q_, .0, z_ - .02 * abs(a)) * k_, V(0, 1, .25), .2); fuzz(p, (a * .3 + q_ * 6, -.12, 1), n, L_ * k_, .0085, bone, 'white', .14, .02, rj(.5), mirror=True)
for r_, (z, L_, w, m_, a0, a1) in enumerate(((-.130, .30, .021, 17, 60, 178), (-.085, .27, .020, 17, 63, 180), (-.040, .23, .019, 16, 66, 178), (.005, .185, .017, 15, 70, 174), (.045, .135, .015, 14, 80, 166), (.085, .095, .013, 11, 94, 160), (.120, .065, .011, 7, 104, 146))):          # cheek ruff: seven rows, long behind, short in front
    for i in range(m_):
        a = np.radians(lerp(a0, a1, (i + .5 * (r_ % 2)) / m_)); p, n = K.hit(h(0, -.02, z), V(np.sin(a), np.cos(a), .0)); g = np.interp(np.degrees(a), [60, 100, 140, 180], [.72, 1., 1.12, 1.]); fuzz(p, V(np.sin(a) * .60, np.cos(a) * .55 - .24, -.72), n, L_ * g * H, w * H, 'head', 'white', .12, .15, rj(.7))
for r_, t in enumerate(np.linspace(.12, .82, 11)):                                                                                             # throat and breast: long soft bib
    for a in np.linspace(1.92, np.pi, 8) + (.09 if r_ % 2 else 0):
        if a > np.pi + .01: continue
        p, T, n = K.aim(K.nline, t, a); fuzz(p, -T * .50 + V(0, -.85 * (1 - np.cos(a)) / 2 - .15, 0), n, .22 - .05 * t, .021, 'chest' if t < .5 else 'neck', 'white', .10, .13, rj(.6))
for J, J2, bn, k_ in ((FR[2], FR[3], 'fcR', 1.),):
    for r_, (t, L_) in enumerate(((-.10, .095), (.22, .090), (.52, .080))):
        for i in range(16): a = (i + .5 * (r_ % 2)) / 16 * 6.283; o = lerp(J, J2, t); p, n = K.hit(o, V(np.sin(a), 0, np.cos(a)), .3); fuzz(p, V(np.sin(a) * .34, -1, np.cos(a) * .34 + .06), n, L_ * k_, .0125, bn, 'white', .10, .06, rj(.5), mirror=True)
for i in range(5):                                                                                                                              # feathering behind the elbow
    for a in (-.5, -.17, .17, .5): p, n = K.hit(lerp(FR[1], FR[2], -.04 + .42 * i / 5), V(np.sin(a), 0, -np.cos(a)), .3); fuzz(p, V(np.sin(a) * .3, 0, 0) + unit(FR[2] - FR[1]) * .8 + V(0, -.2, -.42), n, .10 - .012 * i, .014, 'fbR', 'coat', .08, .10, rj(.4))
for r_, z in enumerate(np.linspace(.23, -.085, 9)):                                                                                                 # where the coat comes undone: rows of longer and longer locks that point into the wind
    m_ = 17
    for i in range(m_):
        a = (i + .5 * (r_ % 2)) / (m_ - .5) * np.pi; g = r_ / 8
        if r_ < 3 and .9 < a < 2.4: continue
        p, n = K.hit(V(0, .705, max(z, .02)), V(np.sin(a), np.cos(a), min(0, (z - .02) * 5)), .6); fuzz(p, V(.10 * np.sin(a), -.12 - .25 * g, -1.), n, lerp(.12, .26, g) * K.r.uniform(.8, 1.2), .023, 'spine' if z < .12 else 'chest', 'coat', .10 + .08 * g, .10 + .12 * g, rj(.9), m=6)
for i in range(5): a = np.radians(lerp(-58, 58, i / 4)); o = h(.190, .198, -.004) + ER @ V(np.sin(a) * .060, np.cos(a) * -.050, .006) * H; fuzz(o, ER @ V(-np.sin(a) * .5, .9, .55), ER @ V(0, 0, 1), .100 * H, .0095 * H, 'head', 'white', .10, .06, mirror=True)      # soft tufts inside the ears
for i in range(3): fuzz(h(.182, .192, -.020) + ER @ V((i - 1) * .016, .100, 0) * H, ER @ V((i - 1) * .25, 1, -.1), ER @ V(0, 0, 1), .13 * H, .0105 * H, 'head', 'coat', .06, .02, mirror=True)          # and a brush on the tip
# ================= frost collar, ridge, rime ferns, crystal bloom. Every root sits in fur
def rootfur(o, ax, r, m_, L_, w, bone, pal='coat', out=.55):
    """A collar of short fur pushed up by the ice that grows through it."""
    Q_ = align(ax)
    for i in range(m_): a = (i + .5) / m_ * 6.283; d = Q_[:, 0] * np.cos(a) + Q_[:, 2] * np.sin(a); fuzz(np.asarray(o) + d * r - Q_[:, 1] * .012, Q_[:, 1] + d * out, d, L_, w, bone, pal, .10, .05, rj(.4), mirror=True)
for t, L_, w, off in ((.84, .36, .050, 0.),):
    N_ = 9
    for i in range(N_):
        a = (i + off) / N_ * 2.35
        p, T, n = K.aim(K.nline, t, a); g = np.interp(a, [0, .7, 1.6, 2.35], [.80, 1., .92, .55]) * (1. if (i + (off > 0)) % 2 == 0 else .74); d = -T * .76 + n * .74 + V(0, .08, 0); shard(p - n * .035, d, T, L_ * g, w * g ** .5, 'ice', 'neck', .42, -.16, 0., a > .02)
        for s_ in (-.5, .5):
            if a + s_ * .26 > 0: p2, T2, n2 = K.aim(K.nline, t + .035, a + s_ * .26); fuzz(p2, -T2 * .8 + n2 * .45, n2, .12, .018, 'neck', 'coat', .10, .10, rj(.5))
# 3 the horns break through the skull: a crust of small crystals, then two rings of fur pushed up round them
HA = unit(V(.55, 1., -.10)); HQ = align(HA); HO = h(.092, .150, .036)
for r_, (R_, m_, L_, w, o_) in enumerate(((.060, 9, .100, .0150, .10), (.074, 18, .066, .0105, .16), (.090, 20, .058, .0100, .40))):
    for i in range(m_):
        a = (i + .5 * r_) / m_ * 6.283; d = HQ[:, 0] * np.cos(a) + HQ[:, 2] * np.sin(a); p, n = K.hit(HO + d * R_ * H - HA * .06, HA, .3); g = (1., .72, .86)[i % 3]
        if r_ == 0: shard(p - HA * .02, HA + d * .16, d, L_ * g, w, 'ice', 'head', .7, -.10)
        else: fuzz(p - HA * .006, HA + d * o_, d, L_ * g ** .5, w, 'head', 'white', .08, .0, rj(.6), mirror=True)
K.claw(.62)
# ================= HIS POWER: the mane has just let go. Three rings of crystals fly outward from the neck, each on its way with its own light
MC, MT, _ = K.aim(K.nline, .70, 0.); MC = K.nline[int(.70 * (len(K.nline) - 1))]; ME = unit(MT); MU = unit(V(0, 1, 0) - ME * ME[1]); MX_ = V(1., 0, 0)
for q in range(8): a = (q + .5) / 8 * 6.283; B(f'orb{30 + q}', 'neck', MC + (MX_ * np.sin(a) + MU * np.cos(a)) * .62)
for ring_, (m_, R_, L_, w, bk) in enumerate(((17, .47, .25, .036, .16), (19, .66, .185, .028, .30), (21, .86, .110, .019, .46))):
    for i in range(m_):
        a = (i + .5 * (ring_ % 2)) / m_ * 6.283 + rj(.06); d = MX_ * np.sin(a) + MU * np.cos(a)
        if d[1] < -.72: continue
        k = K.r.uniform(.78, 1.22); c0 = MC + d * R_ * K.r.uniform(.94, 1.08) - ME * bk * K.r.uniform(.8, 1.2); c0[1] = max(c0[1], .05); shard(c0, d - ME * .62 + V(rj(.1), rj(.1), 0), -ME, L_ * k, w * k ** .5, 'ice', f'orb{30 + int(a / 6.283 * 8) % 8}', .46, -.04, 0., False, prof=(.02, .66, 1., .80, .44, .0))
        if ring_ == 2: shard(c0 + d * .15 - ME * .06, d - ME * .5, -ME, .040, .008, 'ice', f'orb{30 + int(a / 6.283 * 8) % 8}', .5, 0., 0., False)
# ================= the snow itself
SIDE_ = lambda bn: np.array([[({q: i for i, q in enumerate(bn)})[(q[:-1] + c) if q[-1] in 'LR' and q[:-1] + 'R' in bn else q] for c in 'LR'] for q in bn]); WIND = unit(V(.10, -.62, -.78))
GV, GF = polygonise(GA, [-.6, -.02, -3.5], [.6, 2.3, .55], .0165); GV, GF = fs_.simplify(GV.astype(np.float32), GF.astype(np.int32), target_count=11000, agg=3); GV = GV.astype(float); GV[:, 1] = np.maximum(GV[:, 1], .004); GN = grads(GA, GV); fn_ = np.cross(GV[GF[:, 1]] - GV[GF[:, 0]], GV[GF[:, 2]] - GV[GF[:, 0]]); GF = GF[:, ::-1] if (fn_ * GN[GF].mean(1)).sum() < 0 else GF
BN = [q[0] for q in b.bones]; GW = skin(GA, GV, len(BN), SIDE_(BN)); TK_ = cKDTree(TL); TN = unit3(np.gradient(TL, axis=0))
def along(P): d, j = TK_.query(P); return np.where((P[:, 2] < -.72) & (d < .34), j / 120., 0.)
r = K.r; pick = r.choice(len(GV), 1500, p=(lambda w: w / w.sum())(np.interp(along(GV), [0, .01, .6, 1.], [.55, .9, 1.3, 1.6]) * np.interp(GV[:, 2], [-.6, .1, .3], [1., 1.3, .2]))); FLK = {}
for i, j in enumerate(pick):                                                                                                                    # flakes: inside the cat, on its outline, and a few the wind has already taken
    ta = along(GV[j:j + 1])[0]; k = i % 5; p = GV[j] - GN[j] * (r.uniform(0, .16) if k < 3 else -r.uniform(0, .02)); 
    if k == 4: p = GV[j] + WIND * r.exponential(.10) * (1 + 1.5 * ta) + r.normal(size=3) * .02
    if p[1] < .015: continue
    s_ = min(.016, .0042 * np.exp(r.normal() * .50)) * (1.25 if ta > 0 else 1.); FLK.setdefault(BN[int(np.argmax(GW[j]))], []).append((p, s_))
OCT = np.array([(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]); OV = np.array([(1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0)], float)
for bn, L_ in FLK.items(): vv, mm = [], []; [(vv.append((p + (OV * s_ * V(1, .8, 1)) @ np.linalg.qr(r.normal(size=(3, 3)))[0])[OCT].reshape(-1, 3)), mm.append(np.tile(p, (8, 1)))) for p, s_ in L_]; vv = np.concatenate(vv); tris(vv, np.repeat(r.uniform(0, 1, len(L_)), 24), np.zeros(len(vv)), 'flake', bn, np.concatenate(mm))
big = {}
for i in range(64):                                                                                                                             # some are big enough to see that each one is a star
    j = r.choice(len(GV)); ta = along(GV[j:j + 1])[0]; p = GV[j] + GN[j] * r.uniform(-.05, .05) + WIND * (r.exponential(.10) if i % 3 == 0 else 0)
    if p[1] > .06: v_, m_ = snowflake(p, frame(GN[j] + r.normal(size=3) * .35), r.uniform(.013, .032), .085); q_ = big.setdefault(BN[int(np.argmax(GW[j]))], ([], [])); q_[0].extend(v_); q_[1].extend(m_)
for bn, (v_, m_) in big.items(): tris(v_, [.0] * len(v_), [0.] * len(v_), 'flake', bn, np.array(m_))
B('perch', 'root', V(0, 0, 0)); gv, gm = [], []                                                                                                  # the ground answers: frost flowers open where his front paws stand (only for the picture)
for i, (x_, z_, q_) in enumerate(((.46, .62, .150), (-.02, .74, .120), (.34, .92, .085), (-.40, .52, .140), (-.24, .78, .085), (.62, .36, .090), (-.58, .26, .080), (.10, .98, .060), (.66, .72, .055), (-.10, .40, .080))): v_, m_ = snowflake(V(x_, .006 + .0004 * i, z_), frame((rj(.10), 1, rj(.10))) @ rot(0, 0, i * 23), q_ * 1.25, .075); gv += v_; gm += m_
tris(gv, [.2] * len(gv), [0.] * len(gv), 'flake', 'perch', np.array(gm))
for i in range(30): a = i * 2.4; j = i % 4; c0 = V(*((.46, 0, .62), (-.02, 0, .74), (-.40, 0, .52), (.62, 0, .36))[j]) + V(np.sin(a), 0, np.cos(a)) * r.uniform(.015, .12); shard(c0 - V(0, .015, 0), V(np.sin(a) * .5, 1, np.cos(a) * .5), V(np.sin(a), .1, np.cos(a)), r.uniform(.05, .15), r.uniform(.009, .018), 'ice', 'perch', .5, 0., 0., False)
STREAM = []                                                                                                                                        # the storm he is made of: four streams torn off the ribs and the haunches, out and up and back
for q, (sg, pts) in enumerate(((1, ((.16, .93, .02), (.34, 1.02, -.22), (.52, 1.10, -.62), (.50, 1.34, -1.10), (.62, 1.68, -1.50), (.94, 1.86, -1.72))), (1, ((.20, .62, -.10), (.40, .56, -.36), (.62, .52, -.78), (.70, .70, -1.24), (.92, .98, -1.62), (1.24, 1.06, -1.96))), (-1, ((.16, .93, .02), (.34, 1.04, -.24), (.50, 1.18, -.66), (.52, 1.44, -1.06), (.70, 1.76, -1.36), (1.02, 1.92, -1.50))), (-1, ((.20, .62, -.10), (.40, .54, -.38), (.60, .50, -.82), (.66, .66, -1.30), (.86, .92, -1.72), (1.14, 1.10, -2.06))))):
    C = catmull([V(x_ * sg, y_, z_) for x_, y_, z_ in pts], 60); STREAM.append(C); B(f'veil{q}', 'hips', C[12]); L_ = {}; T = unit3(np.gradient(C, axis=0)); vv, mm, tt_ = [], [], []
    for i in range(150):
        u_ = r.uniform(.05, 1.) ** .8; j = int(u_ * 59); wd_ = .05 + .13 * u_; o_ = r.normal(size=3) * wd_ * .55; p_ = C[j] + o_ - T[j] * (o_ @ T[j]); s_ = min(.017, .0056 * np.exp(r.normal() * .45)) * (1.15 - .5 * u_); vv.append((p_ + (OV * s_ * V(1, .8, 1)) @ np.linalg.qr(r.normal(size=(3, 3)))[0])[OCT].reshape(-1, 3)); mm.append(np.tile(p_, (8, 1))); tt_.append(r.uniform(0, 1))
    vv = np.concatenate(vv); tris(vv, np.repeat(tt_, 24), np.zeros(len(vv)), 'flake', f'veil{q}', np.concatenate(mm)); fv, fm = [], []
    for i in range(9): u_ = r.uniform(.15, 1.); j = int(u_ * 59); v_, m_ = snowflake(C[j] + r.normal(size=3) * (.03 + .07 * u_), frame(T[j] + r.normal(size=3) * .6), r.uniform(.020, .044) * (1.2 - .5 * u_), .085); fv += list(v_); fm += list(m_)
    tris(fv, [.0] * len(fv), [0.] * len(fv), 'flake', f'veil{q}', np.array(fm))
def frostring(i, c, z, R, par):
    """A rosette that has come loose: an open ring in six dabs, with short needles growing out of it."""
    c = V(*c); B(f'orb{i}', par, c); Q = frame(z); X, Y, Z = Q.T; v, m = [], []
    for k in range(6):
        a = np.linspace(k * 1.0472 + .13, k * 1.0472 + .92, 7); C = c + (X[None] * np.cos(a)[:, None] + Y[None] * np.sin(a)[:, None]) * R; w = R * .20 * np.sin(np.linspace(.0, np.pi, 7)) ** .7 + 1e-4; O_ = unit3(C - c)
        for s_ in range(6):
            q0 = [C[s_] + O_[s_] * w[s_], C[s_] + Z * w[s_] * .6, C[s_] - O_[s_] * w[s_], C[s_] - Z * w[s_] * .6]; q1 = [C[s_ + 1] + O_[s_ + 1] * w[s_ + 1], C[s_ + 1] + Z * w[s_ + 1] * .6, C[s_ + 1] - O_[s_ + 1] * w[s_ + 1], C[s_ + 1] - Z * w[s_ + 1] * .6]
            for e_ in range(4): g = (e_ + 1) % 4; v += [q0[e_], q0[g], q1[g], q0[e_], q1[g], q1[e_]]; m += [lerp(C[s_], C[s_ + 1], .5)] * 2
        for a1 in (k * 1.0472 + .32, k * 1.0472 + .72): o_ = X * np.cos(a1) + Y * np.sin(a1); s2 = np.cross(o_, Z) * R * .05; p0, p1 = c + o_ * R * 1.08, c + o_ * R * (1.50 if k % 2 else 1.32); v += [p0 + s2, p0 + Z * R * .05, p1, p0 + Z * R * .05, p0 - s2, p1, p0 - s2, p0 - Z * R * .05, p1, p0 - Z * R * .05, p0 + s2, p1]; m += [lerp(p0, p1, .3)] * 4
    v, m = np.array(v), np.array(m); tris(v, smooth(.9 * R, 1.5 * R, np.linalg.norm(v - c, axis=1)), np.zeros(len(v)), 'ring', f'orb{i}', m)
for i, (c0, z0, R, par) in enumerate((((.262, .800, -.085), (1, .25, .1), .046, 'spine'), ((.285, .660, -.215), (1, -.05, .15), .054, 'spine'), ((.225, .960, -.290), (.7, .75, .1), .052, 'spine'), ((.300, .800, -.420), (1, .2, .0), .064, 'hips'), ((.250, 1.040, -.560), (.7, .6, -.2), .056, 'hips'), ((.345, .640, -.640), (1, 0, -.3), .050, 'hips'), ((.300, .980, -.860), (.8, .3, -.4), .062, 'hips'), ((.250, 1.200, -1.000), (.7, .5, .2), .050, 'hips'), ((.330, 1.060, -1.260), (.9, .1, -.1), .046, 'tail1'), ((.270, 1.420, -1.250), (.7, .3, .4), .038, 'tail3'),
    ((-.262, .820, -.100), (-1, .25, .1), .046, 'spine'), ((-.275, .690, -.260), (-1, .0, .15), .054, 'spine'), ((-.290, .830, -.460), (-1, .2, 0), .062, 'hips'), ((-.230, 1.050, -.620), (-.7, .6, -.2), .054, 'hips'), ((-.300, .960, -.930), (-.8, .3, -.4), .056, 'hips'), ((-.280, 1.180, -1.160), (-.7, .5, .1), .044, 'tail1')), 1): frostring(i, c0, z0, R * 1.30, par)
def cloths(ix, nb):
    im = lambda q, *a_: Image.fromarray((q.clip(0, 1) * 255 + .5).astype(np.uint8), *a_); S = 1536; mi, f, uv = UNWRAP(GV, GF, GN, S); v, n, W = GV[mi], GN[mi], np.pad(GW[mi], ((0, 0), (0, nb - GW.shape[1]))); O, MK = raster(uv, f.astype(np.int64), np.c_[v, n].astype(np.float32), S); m = MK.astype(bool); P, N = O[m][:, :3].astype(float), O[m][:, 3:6].astype(float); N = unit3(N); ta = along(P); d, j = TK_.query(P); T = np.where((ta > 0)[:, None], TN[j], WIND); T = unit3(lerp(np.tile(WIND, (len(P), 1)), T, smooth(0, .15, ta)[:, None])); u1 = unit3(np.cross(T, V(1, .1, 0))); u2 = np.cross(T, u1); L_ = np.where(ta > 0, ta * 3.4, (P * WIND).sum(1)); a1, a2 = (P * u1).sum(1), (P * u2).sum(1)
    st = noise3(np.c_[a1 * 30, a2 * 30, L_ * 3.2], 1., 3); s2 = noise3(np.c_[a1 * 9, a2 * 9, L_ * 1.6 + 4], 1., 2); fine = noise3(np.c_[a1 * 95, a2 * 95, L_ * 16], 1., 2); leg = smooth(.62, .10, P[:, 1]) * (ta == 0); den = np.interp(P[:, 2], [-.75, -.30, .02, .12, .22], [.86, .94, 1., .85, 0.]); den = np.where(ta > 0, np.interp(ta, [0, .10, .40, .62, .82, .96], [.86, .84, .76, .48, .15, 0.]), den) * (1 - .30 * leg) * (1 - .5 * smooth(.10, .0, P[:, 1]))
    al = np.clip((.56 + .44 * smooth(.38, .64, .65 * st + .35 * s2)) * den + .50 * smooth(.66, .74, fine) * den ** .5, 0, .94); br = np.clip(.72 * smooth(.46, .68, st) + .34 * smooth(.40, .65, s2) + .22 * N[:, 1] - .30 * leg - .55 * smooth(.35, 1., ta) + .18 * smooth(-.3, .1, P[:, 2]) * (ta == 0), 0, 1); c = ramp(['#0d1566', '#1c2fbe', '#4657ea', '#b4b4fc', '#ffffff'], br); c = mix(c, WHITE, smooth(.66, .74, fine)); em = c * (.10 + .16 * br)[:, None] + ULTRA * (.10 * (1 - br))[:, None]
    I, E = np.zeros((S, S, 3)), np.zeros((S, S, 3)); A_ = np.zeros((S, S)); I[m], E[m], A_[m] = c, em, al; I, E = bleed(I, MK), bleed(E, MK); body = dict(name='veil', v=v, n=n, uv=uv, f=f, w=W.astype(np.float32), color=im(np.dstack([srgb(I), A_]), 'RGBA'), emit=im(srgb(E)), rough=.8, double=True, blend=True)
    VV, FF, UU, WW = [], [], [], []; n_, k_ = 60, 7                                                                                           # streamers of driven snow that the wind pulls off the haunches and winds round the tail
    for q, (t0, t1, ph, R0, w) in enumerate(((-.06, .55, .4, .20, .085), (.02, .80, 2.3, .22, .100), (.10, .97, 4.2, .24, .110), (.25, 1.06, .9, .25, .110), (.40, 1.12, 3.1, .22, .100))):
        s_ = np.linspace(0, 1, n_); tt = lerp(t0, t1, s_); jj = np.clip(tt, 0, 1) * 120; C = np.stack([np.interp(jj, np.arange(121), TL[:, a]) for a in range(3)], 1) + np.maximum(tt - 1, 0)[:, None] * 2.2 * TN[-1] + np.minimum(tt, 0)[:, None] * -2.4 * V(0, 0, 1) * -1 * -1; T = unit3(np.gradient(C, axis=0)); U1 = np.tile(V(1., 0, 0), (n_, 1)); U2 = np.cross(T, U1); a = ph + s_ * 5.2; rad = R0 * (.9 + .5 * s_); O_ = U1 * np.cos(a)[:, None] + U2 * np.sin(a)[:, None]; C = C + O_ * rad[:, None]; wd = w * np.sin(np.pi * np.clip(s_ * .92 + .06, 0, 1)) ** .6; sd = unit3(np.cross(T, O_)); X = np.linspace(-1, 1, k_); G = C[:, None] + (sd[:, None] * X[None, :, None] + O_[:, None] * (.25 * (1 - X ** 2))[None, :, None]) * wd[:, None, None]; f = np.array([z for i in range(n_ - 1) for g in range(k_ - 1) for z in ([i * k_ + g, (i + 1) * k_ + g, i * k_ + g + 1], [i * k_ + g + 1, (i + 1) * k_ + g, (i + 1) * k_ + g + 1])]); uu, vv = np.meshgrid(np.linspace(.004, .996, n_), np.linspace(.01, .99, k_), indexing='ij'); W = np.zeros((n_, nb), np.float32); bt = np.clip(tt * NT, 0, NT - 1e-3); i0 = bt.astype(int)
        W[np.arange(n_), [ix[f'tail{z}'] for z in i0]] = 1.; FF.append(f + sum(len(z) for z in VV)); VV.append(G.reshape(-1, 3)); UU.append(np.c_[uu.ravel(), (vv.ravel() + q) / 13]); WW.append(np.repeat(W, k_, 0))
    for q, C0 in enumerate(STREAM):                                                                                                              # each stream is two crossed sheets that turn slowly round one another
        C = np.stack([np.interp(np.linspace(0, 59, n_), np.arange(60), C0[:, a]) for a in range(3)], 1); T = unit3(np.gradient(C, axis=0)); U1 = unit3(np.cross(T, V(0, 1, .05))); U2 = np.cross(T, U1); s_ = np.linspace(0, 1, n_); wd = np.interp(s_, [0, .12, .5, 1.], [.05, .10, .17, .20]); X = np.linspace(-1, 1, k_); g_ = smooth(.0, .45, s_); W = np.zeros((n_, nb), np.float32); W[:, ix['hips']] = 1 - g_; W[:, ix[f'veil{q}']] = g_
        for e_ in range(2):
            a = e_ * 1.571 + s_ * 1.9 + q; sd = U1 * np.cos(a)[:, None] + U2 * np.sin(a)[:, None]; o_ = np.cross(T, sd); G = C[:, None] + (sd[:, None] * X[None, :, None] + o_[:, None] * (.30 * (1 - X ** 2))[None, :, None]) * wd[:, None, None]; uu, vv = np.meshgrid(np.linspace(.004, .996, n_), np.linspace(.01, .99, k_), indexing='ij'); FF.append(f + sum(len(z) for z in VV)); VV.append(G.reshape(-1, 3)); UU.append(np.c_[uu.ravel(), (vv.ravel() + 5 + 2 * q + e_) / 13]); WW.append(np.repeat(W, k_, 0))
    Sw, Sh = 1024, 96; TX = []
    for q in range(13): u, w = np.meshgrid((np.arange(Sw) + .5) / Sw, (np.arange(Sh) + .5) / Sh); Q = np.c_[u.ravel() * 5, w.ravel() * 9, np.full(Sw * Sh, q * 3.1)]; a = noise3(Q, 1., 3).reshape(Sh, Sw); fl = noise3(np.c_[u.ravel() * 60, w.ravel() * 9, np.full(Sw * Sh, q * 7.)], 1., 1).reshape(Sh, Sw); e = smooth(0, .25, w) * smooth(1, .75, w) * smooth(0, .15, u) * smooth(1., .55 if q < 5 else .30, u); al = np.clip(.95 * smooth(.38, .66, a) * e + .8 * smooth(.76, .82, fl) * e ** .5, 0, .85); c = ramp(['#5a6cf4', '#d9d8ff', '#ffffff'], np.clip(a * 1.7 - .25, 0, 1).ravel()).reshape(Sh, Sw, 3); TX.append(np.dstack([c, al]))
    X = np.concatenate(TX); v, f = np.vstack(VV), np.vstack(FF); return [body, dict(name='veil', v=v, n=kit_.normals(v, f), uv=np.vstack(UU), f=f, w=np.vstack(WW), color=im(np.dstack([srgb(X[..., :3]), X[..., 3]]), 'RGBA'), emit=im(srgb(X[..., :3] * .35)), rough=.8, double=True, blend=True)]
UNWRAP = kit_.unwrap; K.cloths = cloths; write_ = kit_.write_glb
def write_glb_(path, bones, parts, **k):
    names = [q[0] for q in bones]; M = cloths({q: i for i, q in enumerate(names)}, len(names)); [m.pop('blend') for m in M]; write_(path, bones, parts + M, **k)
    d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n])          # the writer only knows cut-out edges; falling snow needs real transparency
    for m in J['materials']:
        if m['name'] == 'veil': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
kit_.write_glb = write_glb_
# ================= paint
BACK, SIDE, SNOW, SLATE, INK, SHADE = LILAC, PALE, WHITE, X_('#2a3bd0'), X_('#161c80'), X_('#b9b2fa')
ROS = []   # (point, flow, normal, radius, kind)
def spot(o, d, flow, r, kind=0, far=.7): p, n = K.hit(V(*o), V(*d), far); f = V(*flow); f = unit(f - n * np.dot(f, n)); ROS.append((p, f, n, r, kind))
def free(p, r): return all(np.linalg.norm(p - q[0]) > 1.02 * (r * 1.16 + q[3] * 1.16) for q in ROS)
for a, st0 in ((.34, .0), (.80, .5), (1.22, .0), (1.62, .5), (1.98, .0)):                     # rows that run from the shoulder to the hip, even steps along the skin
    L0 = [K.hit(K.bline[k], V(np.sin(a), np.cos(a), 0), .7) for k in range(1, 60)]; PP = np.array([q[0] for q in L0]); acc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(PP, axis=0), axis=1))]; nxt = .02 + st0 * .115
    for k in range(59):
        r = .040 * np.interp(k / 58, [0, .3, .8, 1], [.85, 1., 1.12, .90]) * (1.08 if .7 < a < 1.5 else .92)
        if acc[k] >= nxt and free(PP[k], r): ROS.append((PP[k], unit(PP[min(58, k + 1)] - PP[max(0, k - 1)]), L0[k][1], r, 0)); nxt = acc[k] + .115
for J, tt, r0, t0_ in ((FR[:2], (.62, .86), .026, 'a'), (FR[1:3], (.12, .38, .62, .84), .021, 'b')):          # short bars across the legs, smaller towards the paw
    for i, t in enumerate(tt):
        for a in np.linspace(-1.5, 1.7, 5) + (.32 if i % 2 else 0):
            p, n = K.hit(lerp(J[0], J[1], t), V(np.cos(a), .0, np.sin(a)), .4); f = unit(J[1] - J[0]); f = unit(f - n * np.dot(f, n)); r = r0 * (1 - .10 * i)
            if free(p, r * .8) and (n[0] > .15 or t0_ == 'b'): ROS.append((p, f, n, r, 1))
def fits(q, r):
    """True where the skin under a rosette is close to flat: none may lie across the fold between belly and thigh."""
    p, f, n = q[:3]; s = np.cross(n, f); a = np.linspace(0, 6.283, 13)[:-1, None]; g = grads(K.base, p + (f * np.cos(a) + s * np.sin(a)) * r * 1.25); return (unit3(g) * n).sum(1).min() > .42
n0_ = len(ROS); ROS = [q[:3] + (r_, q[4]) for q in ROS for r_ in [next((q[3] * k for k in (1., .82, .66) if q[4] == 1 or fits(q, q[3] * k)), 0)] if r_]; print('rosettes', n0_, '->', len(ROS))
RP = np.array([q[0] for q in ROS]); RF = np.array([q[1] for q in ROS]); RN = np.array([q[2] for q in ROS]); RR = np.array([q[3] for q in ROS]); RK = np.array([q[4] for q in ROS]); RT = cKDTree(RP)
def rosettes(A, N):
    """Open rings: three or four fur dabs round a grey-blue middle, the gap looks forward. Each ring keeps to its own patch of skin, so neighbours never run together."""
    d, J = RT.query(A, k=3, workers=-1); dark, fill, G = np.zeros(len(A)), np.zeros(len(A)), []
    for k in range(3): j = J[:, k]; q = A - RP[j]; u = (q * RF[j]).sum(1) / 1.16; v = (q * np.cross(RN[j], RF[j])).sum(1) * 1.04; an = np.arctan2(v, u); G.append((j, u, v, an, np.hypot(u, v) / RR[j] / (1 + .10 * np.sin(2 * an + j * 1.7)) + 9. * (d[:, k] > RR[j] * 1.8)))
    for k in range(3):
        j, u, v, an, r = G[k]; own = smooth(.02, .14, np.minimum(G[(k + 1) % 3][4], G[(k + 2) % 3][4]) - r) * smooth(.30, .52, (N * RN[j]).sum(1)); m = 3 + j % 2; w4 = ((an / 6.283 + .5) * m + .5 * (j % 3) * .3) % 1; w = .29 * np.sqrt(np.clip(1 - (np.abs(w4 - .5) / .43) ** 2.6, 0, 1)); rg = smooth(.05, -.05, np.abs(r - 1) - w) * (w > .02)
        so = smooth(1.08, .86, np.hypot(u * 1.9 + .5 * v * v / RR[j], v * .82) / RR[j]); kd = RK[j] == 1; ok = (d[:, k] < RR[j] * 1.8) * own; dark = np.maximum(dark, np.where(kd, so, rg) * ok); fill = np.maximum(fill, np.where(kd, 0, smooth(.95, .70, r)) * ok)
    return dark, fill
def fpt(x, y, z0=.9): o = h(x, y, z0); d = V(0, 0, -1.); t = np.linspace(0, 1.2 * H, 400); f = field(K.base, o + d * t[:, None]); i = np.nonzero(f < 0)[0]; return (o + d * t[i[0] if len(i) else -1] - HC) / H
def fline(pts, w0):
    C = catmull([fpt(*p) for p in pts], 60); W = w0 * np.sin(np.pi * np.clip(np.linspace(.06, .97, 60), 0, 1)) ** .6; T = cKDTree(C)
    def fn(q): d, j = T.query(q, workers=-1); return smooth(1.22, .78, d / W[j])
    return fn
FACE = [fline(p, w) for p, w in (
    ([(.178, .058), (.203, .064), (.226, .046)], .0095),                         # outer corner, runs to the cheek
    ([(.118, -.050), (.160, -.040), (.200, -.008)], .0080), ([(.122, -.086), (.166, -.080), (.208, -.050)], .0080),   # cheek stripes that lead into the ruff
    ([(.018, .112), (.024, .146)], .0082), ([(.050, .134), (.060, .168)], .0092), ([(.092, .152), (.106, .182)], .0088),   # brow rows open towards the horns
    ([(.015, .168), (.019, .198)], .0078), ([(.046, .188), (.054, .212)], .0078))]
PADS = [fpt(x, y) for x, y in ((.048, -.066), (.070, -.062), (.046, -.083), (.070, -.081), (.092, -.075), (.054, -.100), (.077, -.098))]; PT = cKDTree(np.array(PADS)); TT = cKDTree(TL); TN = unit3(np.gradient(TL, axis=0))
def coatcol(P, N):
    """Snow white in front, lilac in the shade; towards the ribs the blue dusk comes through."""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = np.linalg.norm(K.hp(P), axis=1); w1 = (noise3(P, 2.6, 3) - .5) * .5; fine = noise3(P, 60., 2) - .5; up = N[:, 1] + w1 * .35; c = mix(SIDE, BACK, smooth(.05, .95, up) * .55 * smooth(.45, .20, P[:, 2] - .25 * (q < .5))); c = mix(c, SNOW, smooth(.15, -.40, up)); c = mix(c, SNOW, smooth(.44, .12, P[:, 1])); g = smooth(.30, -.10, P[:, 2] + w1 * .25) * smooth(.40, .55, P[:, 1]); c = mix(c, ramp(['#d8d6ff', '#a9a6fa', '#6f7cf4', '#4358e8'], g), g)
    dk, fi = rosettes(A + fine[:, None] * .006, np.c_[N[:, 0] * np.where(P[:, 0] < 0, -1, 1), N[:, 1:]]); body = q > .38; c = mix(c, SHADE, fi * body * .45 * (1 - g)); return mix(c, mix(SLATE, CYAN, .75 * g), dk * body * .92)
def furpaint(s, p, t, x, P):
    """A lock of fur: the colour of the coat under it, shaded at the root, light at the tip, fine strands."""
    n = len(P); c = coatcol(P, grads(K.base, P)) if p['fur'] == 'coat' else mix(X_('#c3bdf8'), SNOW, smooth(.05, .60, t)); st_ = .5 + .5 * np.sin(x * 11 + noise3(P, 26., 2) * 5); c = mix(c * X_('#c4c0f4'), c, smooth(-.05, .45, t)); c = c * (1 + .10 * smooth(.4, 1., t) - .08 * st_ - .16 * smooth(.45, 1., x) * smooth(1., .7, t))[:, None]; return c, -.0006 * st_, np.full(n, .78), np.zeros((n, 3))
def paint(s, P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = s.hp(P); Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; x, y, z = Q.T; hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .74); c = coatcol(P, N)
    # fur relief: long fine locks that follow the flow from the nose to the tail
    hd = lambda p: np.linalg.norm(p - HC, axis=1) < .29; sf = lambda p: np.where(hd(p), .016, np.where(p[:, 1] < .30, .022, .030)); fl = lambda p, n_: unit3(np.where(hd(p)[:, None], (p - h(0, -.03, .42)) * V(1, 1, 1.), np.c_[p[:, 0] * 0, np.where(p[:, 1] < .5, -1., -.38), np.where(p[:, 1] < .5, -.1, -1.)]))
    hh, rr, sh = fur(s, P, N, sf, fl, None, .060, 5, 3.4); c = c * (1 + .16 * (rr - .5))[:, None]; c = mix(c, c * X_('#a9a6e6'), sh * .45); hm += hh
    # ---- the face
    F = (z > .02) & (np.linalg.norm(q, axis=1) < .50) & (y > -.24); wh = np.clip(smooth(.06, -.02, y) * smooth(.0, .10, z) + smooth(.075, .035, np.linalg.norm((Q - V(.118, .082, .20)) / V(1.5, .50, 1), axis=1)) * .9, 0, 1); c = mix(c, SNOW, wh * F * .92); c = mix(c, c * X_('#bcb6f0'), smooth(.055, .020, x) * smooth(.0, .06, y) * smooth(.13, .06, y) * F * .55)      # soft shade on the nose bridge
    c = mix(c, c * X_('#d9e6ff'), smooth(.075, .045, np.linalg.norm((Q - V(0, -.045, .35)) / V(1.3, 1, 1), axis=1)) * F * .7)                                                                                                      # warm skin round the nose
    for g in FACE: c = mix(c, INK, g(Q) * F * .93)
    c = mix(c, SLATE, smooth(1.35, .65, PT.query(Q, workers=-1)[0] / .0050) * F * .75)
    ns = poly(x / .88, y, [(-.01, .000), (.028, .002), (.046, -.009), (.040, -.026), (.016, -.044), (-.01, -.047)]); nz_ = (z > .325) * F; c = mix(c, INK, smooth(.010, .004, ns) * nz_); no = smooth(.003, -.003, ns) * nz_; c = mix(c, mix(X_('#4a63ee'), X_('#1f2aa0'), smooth(-.010, -.042, y)), no); ro = lerp(ro, .36, no); hm = hm * (1 - no); hole = smooth(.012, .007, np.linalg.norm((Q - V(.025, -.034, .374)) * V(1, 1.3, .5), axis=1)); c = mix(c, INK * .7, hole * F)
    ph = smooth(.0042, .0018, x) * smooth(-.044, -.050, y) * (P[:, 1] > s.my(P)) * (z > .30) * F; c = mix(c, INK, ph * .85)
    dy = (P[:, 1] - s.my(P)) / H; mz = (z > .13) * (z < .42) * (x < .118); ins = smooth(.014, .008, np.abs(dy)) * smooth(.40, .72, np.abs(N[:, 1])) * mz * (x < .058); c = mix(c, X_('#1f2470'), ins); lip = smooth(1., .45, np.abs(dy) / (.0085 * (1.05 - .6 * smooth(.05, .118, x)))) * mz * (1 - ins); c = mix(c, INK, lip * .92)
    for e_ in s.dec: d = A - e_['o']; so = np.exp(-(np.linalg.norm(d, axis=1) / (e_['z'] * 1.12)) ** 4); c = mix(c, c * X_('#5a5fc8'), so * .62)
    ie = smooth(1.05, .85, np.linalg.norm(((A - h(.194, .202, .026)) @ ER) / (V(.064, .084, .042) * H), axis=1)); c = mix(c, X_('#8f8cf2'), ie * .85); bk = smooth(1.12, .98, np.linalg.norm(((A - h(.182, .192, -.034)) @ ER) / (V(.092, .112, .038) * H), axis=1)) * (1 - ie) * (y > .17); c = mix(c, SLATE, bk * .85)
    return c, hm, ro, em
K.coat('#a99cf0', '#dfe2ff', '#ffffff')
# ================= pose: a slow stalking step, one paw set after the other, head low and turned to look at you
def step(J, n, dz, dy=0.):
    """Two-bone leg: moves the paw dz forward along the ground and keeps it flat."""
    r = lambda v, a: V(0, v[1] * np.cos(a) - v[2] * np.sin(a), v[1] * np.sin(a) + v[2] * np.cos(a)); g = lambda q: (lambda w: [w[1] - dy, w[2] - dz])(r(J[1] - J[0], q[0]) + r(J[2] - J[1], q[0] + q[1]) - (J[2] - J[0])); a, c_ = fsolve(g, [0., 0.]); K.pose[n[0] + 'a' + n[1]] = [a, 0, 0]; K.pose[n[0] + 'b' + n[1]] = [c_, 0, 0]; K.pose[n[0] + 'c' + n[1]] = [-a - c_, 0, 0]
K.pose = dict(chest=[.03, .04, 0], neck=[.05, .20, 0], head=[-.08, .28, .05], tail0=[0, -.10, 0], tail1=[0, -.16, 0], tail2=[0, -.14, 0], tail4=[0, 0, -.10], tail5=[0, 0, -.12], tail6=[0, 0, .12], tail7=[0, 0, .20])
step(FR, 'fR', .17, .05); step(FR, 'fL', -.13, .03); step(BK, 'bR', -.12, .04); step(BK, 'bL', .14, .04)
dense_unwrap([(1.9, lambda c: (c[:, 2] > HC[2] - .10) & (np.linalg.norm(c - HC, axis=1) < .42) & (field(K.base, np.c_[np.abs(c[:, 0]), c[:, 1:]]) < .003))])
GAUZE = {}
def blown(A, N, q, P, fall=False):
    """The far half of the tail, the hind paws and the torn edge of the coat go over into falling snow. The see-through sheets already fade by themselves, from them snow only falls (fall)."""
    if not GAUZE: c = cloths({q_[0]: i for i, q_ in enumerate(b.bones)}, len(b.bones)); GAUZE["t"] = cKDTree(np.vstack([q_["v"] for q_ in (c if isinstance(c, list) else [c])]))
    t = along(P); return ((1. if fall else GAUZE["t"].query(P)[0] > 1e-3) * np.maximum(smooth(.42, .96, t), np.maximum(.62 * smooth(.30, .06, P[:, 1]) * (P[:, 2] < -.30) * (t == 0), .55 * smooth(.02, -.18, P[:, 2]) * smooth(-.34, -.20, P[:, 2]) * (P[:, 1] > .5))),)
from wonder import wonder
wonder(K, ends=[blown], into='snow', shed=[lambda *q: blown(*q, fall=True)], trace='frost', power=tuple(MC), reach=.90)
K.save(tris=36000, head_tex=1.)
