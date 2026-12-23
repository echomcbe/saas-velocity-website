"""ICE 1. Snow leopard, lead of the ice class. IRBISAR, the Ghost of the High Pass.
ONE IDEA: a snow leopard stalking along the ledge, so silent and so patient that the storm has grown its own ice on him. Proud, calm, never in a hurry.
Why he is ice: he lives above the tree line of the Himalaya. Every part comes from there:
  * horns of clear ice with the knots of an ibex, the prey he follows: they sweep up, out and back until the tips almost meet. That is HIS RING.
  * rime feathers: on mountain ridges the wind really builds ice into feathers and ferns. They grow from his shoulder blades and point away from the wind.
  * the balance tail, as thick as a thigh and longer than his body (the exaggerated feature), ending in a bloom of clear crystal.
  * snowshoe paws, frost collar behind the face, belly fur close to the snow.
SHAPE MOTIF: the ring that does not quite close. Big: horns. Medium: tail bands and mane blades (crescents). Small: every rosette is an open ring, claws.
FLOW: nose, brow marks, horns; cheeks, collar, rime ferns, back ridge, tail bands, crystal. COLOUR: snow white / slate blue rosettes and mantle / ice cyan, the only thing that glows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.optimize import fsolve
import kit as kit_
GLOW = '#8fd8ff'
X_ = hexc
FURV = []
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
# ================= colours of the added parts
ICE = ['#cfe6f7', '#4f9fdc', '#1f6cc0', '#38a6e6', '#d6f7ff']
for n, cs, g in (('ice', ICE, .11), ('fern', ['#cfe8f8', '#4a9fdc', '#1d74c6', '#5fc4f2', '#f2fdff'], .10), ('horn', ['#c9e2f4', '#3f8ccf', '#1a5aac', '#2c92da', '#c8f3ff'], .08), ('claw', ['#56749f', '#86b4d8', '#e6f8ff'], .0)): K.pal(n, cs, glow=g); K.pals[n]['ice'] = 1.
K.pals['horn'].update(crack=.12, rimr=(.50, 1.)); K.pal('coat', ['#ffffff']); K.pals['coat']['fur'] = 'coat'; K.pal('white', ['#ffffff']); K.pals['white']['fur'] = 'white'; K.pal('tooth', ['#dfe6ee', '#ffffff'])
# ================= body: long, low, spring-loaded. Shoulder blades above the back, chest near the snow, hips cocked
H = K.H = .80; K.S, K.L, K.G, K.leg = .86, .46, .2, .86; HC = K.hc = V(0, .90, 1.00); NK = [V(0, .81, .50), V(0, .87, .72)]; K.nk = NK; K.nb = NK[0]
TAIL = [V(*q) for q in ((0, .86, -.72), (0, .765, -.98), (0, .645, -1.27), (0, .575, -1.56), (0, .63, -1.86), (0, .84, -2.06), (0, 1.12, -2.13), (0, 1.38, -2.13), (0, 1.58, -2.23))]; K.tail = TAIL
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .80, -.46]); B('spine', 'hips', [0, .78, -.06]); B('chest', 'spine', [0, .76, .32]); B('neck', 'chest', NK[0]); B('head', 'neck', HC + V(0, -.10, -.16) * H); B('jaw', 'head', HC + V(0, -.12, .02) * H)
TL = catmull(TAIL, 121); NT = 8
for i in range(NT): B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', TL[i * 15])
FR = [V(.180, .74, .42), V(.262, .43, .23), V(.245, .165, .43), V(.245, .075, .47)]; BK = [V(.130, .80, -.48), V(.268, .47, -.20), V(.240, .250, -.68), V(.240, .080, -.58)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
# trunk
b.ell('chest', [0, .672, .37], [.248, .300, .330], .08, rot(-6)); b.ell('chest', [0, .65, .56], [.185, .225, .185], .08); b.cap('spine', [0, .700, .20], [0, .725, -.34], .238, .208, .12); b.ell('hips', [0, .770, -.50], [.215, .220, .270], .09)
b.ell('chest', [.118, .890, .30], [.058, .165, .150], .06, rot(-24, 0, 14)); b.ell('chest', [.180, .72, .42], [.100, .205, .168], .06, rot(-26, 0, 8))      # the high shoulder blade of a stalking cat, the round shoulder under it
b.chain(['chest', 'neck', 'neck'], [V(0, .73, .42), NK[0], NK[1], HC + V(0, -.02, -.14)], (.225, .205, .182, .160), .10)
# front leg: round shoulder, triceps, elbow beside the ribs, forearm that swells and narrows to the wrist
b.cap('faR', FR[0], FR[1], .112, .078, .05); b.ell('faR', lerp(FR[0], FR[1], .46) + V(.010, 0, -.045), [.090, .178, .118], .04, align(FR[1] - FR[0])); b.ell('faR', lerp(FR[0], FR[1], .60) + V(.004, 0, .035), [.068, .118, .072], .03, align(FR[1] - FR[0])); b.ell('fbR', FR[1] + V(.004, .008, -.022), [.054, .056, .056], .03)
b.cap('fbR', FR[1], FR[2], .078, .052, .035); b.ell('fbR', lerp(FR[1], FR[2], .26) + V(.012, .012, .020), [.078, .122, .086], .03, align(FR[2] - FR[1])); b.ell('fbR', lerp(FR[1], FR[2], .36) + V(-.012, -.010, -.012), [.062, .126, .066], .03, align(FR[2] - FR[1])); b.ell('fcR', FR[2] + V(0, .004, .006), [.058, .046, .054], .02); b.cap('fcR', FR[2], FR[3], .056, .070, .035)
# hind leg: big folded thigh, knee, calf, clear heel
b.cap('baR', BK[0], BK[1], .155, .092, .06); b.ell('baR', lerp(BK[0], BK[1], .36) + V(.004, .0, -.050), [.136, .250, .210], .06, align(BK[1] - BK[0])); b.ell('baR', lerp(BK[0], BK[1], .62) + V(.016, .010, .040), [.096, .172, .108], .04, align(BK[1] - BK[0])); b.ell('bbR', BK[1] + V(.004, .0, .020), [.064, .064, .060], .03)
b.cap('bbR', BK[1], BK[2], .080, .044, .035); b.ell('bbR', lerp(BK[1], BK[2], .30) + V(.006, -.026, -.010), [.072, .145, .080], .035, align(BK[2] - BK[1])); b.ell('bcR', BK[2] + V(0, .012, -.018), [.042, .050, .048], .018); b.cap('bcR', BK[2], BK[3], .050, .066, .03)
K.claws = []
def catpaw(bone, j, k=1.):
    """Snowshoe: one broad soft pad, four knuckled toes in an arc, a thumb inside."""
    c = V(j[0] + .004, .058 * k, j[2] + .040 * k); b.ell(bone, c, V(.092, .060, .092) * k, .03); b.ell(bone, c + V(0, .034, -.034) * k, V(.060, .050, .062) * k, .035)
    for i in range(4):
        a = (i - 1.5) / 1.5; x = a * .083; z = .084 - .034 * abs(a) ** 1.6; d = unit(V(a * .34, 0, 1)); p = c + V(x, .006, z) * k; b.ell(bone, p, V(.0272, .043, .050) * k, .006, rot(0, a * 19)); q = p + (d * .040 + V(0, -.022, 0)) * k; b.ell(bone, q, V(.0275, .032, .035) * k, .006, rot(0, a * 19)); K.claws.append((bone, q + (d * .024 + V(0, .006, 0)) * k, unit(d + V(0, -.45, 0)), k * 1.15))
    for i in range(3): a = (i - 1) * .55; b.cut(bone, c + V(a * .083, .040, .112 - .020 * abs(a)) * k, V(.0050, .034, .060) * k, .010, rot(24, a * 19))      # clear gaps between the toes
    b.ell(bone, c + V(-.092, .014, -.010) * k, V(.022, .030, .036) * k, .010); K.toes = getattr(K, 'toes', []) + [(bone, c, k)]
catpaw('fcR', FR[3], 1.32); catpaw('bcR', BK[3], 1.18)
# tail
TR = np.interp(np.linspace(0, 1, 121), [0, .10, .30, .55, .78, .92, 1], [.100, .106, .122, .134, .130, .100, .048])
for i in range(0, 120, 4): b.cap(f'tail{min(NT - 1, i // 15)}', TL[i], TL[min(120, i + 4)], TR[i], TR[min(120, i + 4)], .05)
b.cap('hips', [0, .82, -.56], TAIL[0], .130, .102, .08)
# ================= head: short, broad and round, everything a wolf is not
c, e = K._c, K._e; K.nz = .375; h = K.h
e('head', (0, .030, -.030), (.225, .200, .230), .06); e('head', (0, .095, .085), (.155, .112, .148), .08); e('head', (.140, -.060, .055), (.102, .112, .132), .08)
c('head', (0, .060, .185), (0, -.008, .312), .064, .050, .06); e('head', (.112, -.052, .190), (.060, .040, .055), .05)                                # straight nose bridge, cheekbone under the eye
e('head', (.045, -.086, .302), (.057, .051, .068), .020); e('head', (0, -.021, .346), (.037, .022, .026), .016); e('head', (0, -.082, .322), (.026, .034, .040), .015); e('head', (.072, -.070, .200), (.046, .044, .070), .035)      # whisker pads, nose
e('jaw', (0, -.145, .110), (.095, .050, .135), .06); e('jaw', (0, -.150, .280), (.044, .033, .052), .03)
e('head', (.050, -.042, .230), (.026, .018, .040), .022)                                                                                          # cheek skin between nose and eye corner, no pit there
AT, LK = (.106, .016, .232), unit(V(.40, .04, .92)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .030)), V(.080, .052, .040) * H, .040 * H, rot(0, 23, 12)); b.ell('head', h(*(a_ - LK * .058)), V(.076, .062, .062) * H, .012 * H, rot(0, 23, 0))                 # socket, then the eyeball in it
EYES['leopard'] = [(-1.12, -.36), (-.64, .06), (-.06, .34), (.55, .46), (1.14, .50), (.94, .06), (.44, -.30), (-.20, -.44), (-.76, -.44)]
K.look('leopard', at=AT, look=tuple(LK), size=.061, top='#0b5f9a', low='#9df4ee', tilt=10, lid=0, pupil='#050b18', lash='#11172e', slit=.34, tall=.50, iris=(.05, .03, .70), glow=.50, white='#0f2c4c')
def lid(off, r, d_, i0, i1, k):
    """Eyelid and brow: a soft roll of skin that follows the upper edge of the eye without cutting into it."""
    q = K.dec[0]; p = catmull([(x_, y_, 0) for x_, y_ in EYES['leopard'][:5]], 9)[:, :2]; o = q['o'] + (q['u'] * (p[:, :1] * 1.04) + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_ * H
    for i in range(i0, i1): b.cap('head', o[i], o[i + 1], r * H * (1 - .35 * abs(i - 4) / 4), r * H * (1 - .35 * abs(i - 3) / 4), k * H)
e('head', (.088, .084, .135), (.092, .058, .092), .06); lid(.50, .014, -.004, 0, 8, .034)
MX, MY = [0, .022, .046, .072, .098, .124, .16], [-.122, -.131, -.137, -.134, -.125, -.119, -.122]; lipy = lambda x_: np.interp(np.abs(x_), np.linspace(0, .16, 60), catmull(np.c_[MX, MY, np.zeros(7)], 60)[:, 1])      # the true cat mouth: two soft arcs under the whisker pads, corners level: calm, no smirk
for x_ in np.linspace(.004, .074, 10): b.cut('jaw', h(x_, lipy(x_), .290), V(.0062, .0030, .110) * H, .006 * H, rot(0, 0, np.degrees(np.arctan2(lipy(x_ + .004) - lipy(x_ - .004 if x_ > .004 else x_), .008 if x_ > .004 else .004))))
K.my = lambda P: K.hc[1] + H * lipy(P[:, 0] / H); K.mz = (.18, .40)
b.cut('head', h(.025, -.034, .374), V(.011, .008, .014) * H, .006 * H, rot(0, 30, -24)); K.nos = []
ER = rot(-10, 26, -34); b.ell('head', h(.182, .192, -.020), V(.080, .092, .040) * H, .035, ER); b.cut('head', h(.194, .202, .026), V(.052, .064, .024) * H, .012, ER)      # small round ears, set wide and low
K.nline = catmull([V(0, .72, .38), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0] + V(0, 0, -.02), V(0, .72, .30), V(0, .70, .0), V(0, .74, -.36), V(0, .82, -.62), TAIL[0]], 60)
K.freeze()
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
def fern(pts, leaves, Lmax, w, up, bone, r=.012, pal='fern', mirror=True, a0=62, a1=34):
    """Frost fern / rime feather: a clear midrib with paired blades that shrink to the tip."""
    C = catmull([V(*p) for p in pts], 120); T = unit3(np.gradient(C, axis=0)); up = unit(V(*up)); m = 9; ii = np.linspace(0, 119, m + 1).astype(int); v, tt, xx = [], [], []
    def rg(j, rr): n = unit(up - T[j] * np.dot(up, T[j])); q = np.cross(T[j], n); return [C[j] + q * rr, C[j] + n * rr * 1.2, C[j] - q * rr, C[j] - n * rr]
    for i in range(m):
        a_, b_ = ii[i], ii[i + 1]; A_, B_ = rg(a_, r * (1 - i / m * .92)), rg(b_, r * (1 - (i + 1) / m * .98))
        for j in range(4): k = (j + 1) % 4; v += [A_[j], A_[k], B_[k], A_[j], B_[k], B_[j]]; y0, y1 = a_ / 119., b_ / 119.; tt += [y0, y0, y1, y0, y1, y1]; xx += [.8] * 6
    emit(v, tt, xx, pal, bone, mirror, C)
    for i in range(leaves):
        t = .10 + .88 * i / (leaves - 1); j = int(t * 119); n = unit(up - T[j] * np.dot(up, T[j])); q = np.cross(T[j], n); L_ = Lmax * np.interp(t, [0, .12, .35, .7, 1], [.45, .80, 1., .62, .20]); an = np.radians(lerp(a0, a1, t))
        for sg in (1, -1): shard(C[j], T[j] * np.cos(an) + q * sg * np.sin(an) + n * .12, n, L_, w * (L_ / Lmax) ** .6, pal, bone, .34, .06, -.22 * sg, mirror, 5, (.60, 1., .78, .42, 0.), t0=.12 + .3 * t, t1=.75 + .25 * t)
# ================= HIS RING: two ibex horns of ice that almost meet
HORN = [(.080, .140, .040), (.150, .275, .025), (.305, .410, -.050), (.430, .600, -.160), (.450, .810, -.290), (.365, .985, -.410), (.215, 1.085, -.510), (.042, 1.100, -.580)]
icehorn(HORN, [.066, .074, .073, .069, .060, .047, .030, .001], 9, 'horn')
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
for J, J2, bn, k_ in ((FR[2], FR[3], 'fcR', 1.), (BK[2], BK[3], 'bcR', .88)):
    for r_, (t, L_) in enumerate(((-.10, .095), (.22, .090), (.52, .080))):
        for i in range(16): a = (i + .5 * (r_ % 2)) / 16 * 6.283; o = lerp(J, J2, t); p, n = K.hit(o, V(np.sin(a), 0, np.cos(a)), .3); fuzz(p, V(np.sin(a) * .34, -1, np.cos(a) * .34 + .06), n, L_ * k_, .0125, bn, 'white', .10, .06, rj(.5), mirror=True)
def taim(t, a): j = int(np.clip(t, 0, 1) * 120); T = unit(TL[min(120, j + 1)] - TL[max(0, j - 1)]); u = V(0, -T[2], T[1]); u = u / (np.linalg.norm(u) + 1e-9); p, n = K.hit(TL[j], u * np.cos(a) + V(np.sin(a), 0, 0), .4); p[0] = 0 if abs(np.sin(a)) < .03 else p[0]; return p, T, n
def rump(t, a): T = unit(TL[1] - TL[0]); u = V(0, -T[2], T[1]); p, n = K.hit(TL[0] + T * t * 2.26, u * np.cos(a) + V(np.sin(a), 0, 0), .5); p[0] = 0 if abs(np.sin(a)) < .03 else p[0]; return p, unit(T + V(0, 0, -.4)), n
for i, t in enumerate(np.r_[-.085, -.045, -.010, np.linspace(.03, .97, 25)]):                                                                                             # the tail: deep plush, every lock points at the crystal
    for a in np.linspace(0, np.pi, 11) + (np.pi / 20 if i % 2 else 0):
        if a > np.pi + .01: continue
        p, T, n = taim(t, a) if t >= 0 else rump(t, a); fuzz(p, T, n, .175 * np.interp(t, [0, .5, .85, 1], [.70, 1.05, 1.1, 1.05]), .0225, 'hips' if t < 0 else f'tail{min(NT - 1, int(t * NT))}', 'coat', .10 if t >= 0 else .06, float(np.interp(t, [-.02, .0, .30], [.07, .08, .17])), rj(.8))
for i in range(5):                                                                                                                              # feathering behind the elbow
    for a in (-.5, -.17, .17, .5): p, n = K.hit(lerp(FR[1], FR[2], -.04 + .42 * i / 5), V(np.sin(a), 0, -np.cos(a)), .3); fuzz(p, V(np.sin(a) * .3, 0, 0) + unit(FR[2] - FR[1]) * .8 + V(0, -.2, -.42), n, .10 - .012 * i, .014, 'fbR', 'coat', .08, .10, rj(.4))
for i in range(12):                                                                                                                             # belly fringe, four rows
    for x_, L_ in ((.0, .13), (.045, .14), (.09, .14), (.13, .12)):
        z = .22 - i * .036 - x_ * .3
        p, n = K.hit(V(x_, .72, z), V(x_ * 3., -1, 0))
        if (x_ < .1 or z < .10) and p[1] > .47: fuzz(p, (x_ * 1.2, -.55, -.78), n, L_, .020, 'spine', 'white', .10, .12, rj(.6))
for i in range(5): a = np.radians(lerp(-58, 58, i / 4)); o = h(.190, .198, -.004) + ER @ V(np.sin(a) * .060, np.cos(a) * -.050, .006) * H; fuzz(o, ER @ V(-np.sin(a) * .5, .9, .55), ER @ V(0, 0, 1), .085 * H, .0085 * H, 'head', 'white', .10, .06, mirror=True)      # soft tufts inside the ears
# ================= frost collar, ridge, rime ferns, crystal bloom. Every root sits in fur
def rootfur(o, ax, r, m_, L_, w, bone, pal='coat', out=.55):
    """A collar of short fur pushed up by the ice that grows through it."""
    Q_ = align(ax)
    for i in range(m_): a = (i + .5) / m_ * 6.283; d = Q_[:, 0] * np.cos(a) + Q_[:, 2] * np.sin(a); fuzz(np.asarray(o) + d * r - Q_[:, 1] * .012, Q_[:, 1] + d * out, d, L_, w, bone, pal, .10, .05, rj(.4), mirror=True)
for t, L_, w, off in ((.84, .33, .044, 0.), (.62, .26, .040, .5)):
    N_ = 9
    for i in range(N_):
        a = (i + off) / N_ * 2.35
        p, T, n = K.aim(K.nline, t, a); g = np.interp(a, [0, .7, 1.6, 2.35], [.80, 1., .92, .55]) * (1. if (i + (off > 0)) % 2 == 0 else .74); d = -T * .76 + n * .74 + V(0, .08, 0); shard(p - n * .035, d, T, L_ * g, w * g ** .5, 'ice', 'neck', .42, -.16, 0., a > .02)
        for s_ in (-.5, .5):
            if a + s_ * .26 > 0: p2, T2, n2 = K.aim(K.nline, t + .035, a + s_ * .26); fuzz(p2, -T2 * .8 + n2 * .45, n2, .12, .018, 'neck', 'coat', .10, .10, rj(.5))
for i in range(13):                                                                                                                             # the ridge itself, the stem all ferns share
    t = .03 + i * .074; j = int(t * 59); p, n = K.hit(K.bline[j], V(0, 1, 0)); p[0] = 0; n = unit(n * V(0, 1, 1)); g = np.interp(i, [0, 2, 5, 12], [.70, 1., .80, .30]); bn = 'chest' if i < 5 else 'spine' if i < 8 else 'hips'; shard(p - n * .035, n * .75 + V(0, .1, -1.) * .8, V(1, 0, 0), .22 * g, .040 * g, 'ice', bn, .34, 0., .22, False)
    for x_ in (.018, .040): p2, n2 = K.hit(K.bline[j] + V(x_, 0, .03), V(0, 1, 0)); fuzz(p2, (.10, .30, -1.), n2, .10, .015, bn, 'coat', .12, .06, rj(.4))
for i, (z_, g, up_, lv, bn) in enumerate(((.33, 1., 1.30, 17, 'chest'), (.11, .72, 1.12, 14, 'chest'), (-.10, .53, .98, 11, 'spine'), (-.29, .39, .86, 9, 'spine'), (-.46, .28, .76, 8, 'hips'), (-.60, .20, .66, 7, 'hips'))):          # six pairs of frost ferns out of the spine: tall in the wind at the shoulders, laid down and fading to the tail
    p0, n0 = K.hit(V(.050, .74, z_), V(.10, 1, 0)); q = lambda x_, y_, zz: p0 + V(x_, y_ * up_, zz) * g
    fern([p0 - n0 * .03, q(.050, .12, -.12), q(.110, .235, -.33), q(.150, .33, -.57), q(.150, .47, -.78)], lv, .205 * g, .021 * g ** .75, (.80, .35, .40), bn, .017 * g ** .8)
    for d_, L_, w in (((.35, .9, -.10), .15, .024), ((.9, .55, -.15), .12, .022), ((.05, .75, -.8), .14, .022)): shard(p0 - n0 * .03, d_, V(0, 0, 1), L_ * g ** .8, w * g ** .7, 'ice', bn, .6)
    rootfur(p0 - n0 * .006, unit(n0 + V(.05, .13, -.16)), .036 * g ** .6, 12, .080 * g ** .4, .0135, bn)
# 3 the horns break through the skull: a crust of small crystals, then two rings of fur pushed up round them
HA = unit(V(.55, 1., -.10)); HQ = align(HA); HO = h(.092, .150, .036)
for r_, (R_, m_, L_, w, o_) in enumerate(((.060, 9, .100, .0150, .10), (.074, 18, .066, .0105, .16), (.090, 20, .058, .0100, .40))):
    for i in range(m_):
        a = (i + .5 * r_) / m_ * 6.283; d = HQ[:, 0] * np.cos(a) + HQ[:, 2] * np.sin(a); p, n = K.hit(HO + d * R_ * H - HA * .06, HA, .3); g = (1., .72, .86)[i % 3]
        if r_ == 0: shard(p - HA * .02, HA + d * .16, d, L_ * g, w, 'ice', 'head', .7, -.10)
        else: fuzz(p - HA * .006, HA + d * o_, d, L_ * g ** .5, w, 'head', 'white', .08, .0, rj(.6), mirror=True)
E_ = TL[-1]; ED = unit(TL[-1] - TL[-6]); EN = unit(np.cross(ED, V(1, 0, 0)))
shard(E_ - ED * .10, ED, V(1, 0, 0), .62, .078, 'ice', f'tail{NT-1}', .60, 0., .08, False, 6)
for r_, (m_, L_, w, op, bk) in enumerate(((6, .42, .052, .30, .09), (6, .29, .044, .62, .12))):
    for i in range(m_):
        a = (i + .5 * r_) / m_ * 6.283; s_ = np.sin(a)
        if s_ < -.01: continue
        o = EN * np.cos(a) + V(s_, 0, 0); shard(E_ - ED * bk + o * .02, ED + o * op, o, L_, w, 'ice', f'tail{NT-1}', .48, -.10, 0., s_ > .01)
K.teeth('tooth', 1, .021, .0088, True, 25, 25, 0, 1.)
K.claw(.62)
# ================= paint
BACK, SIDE, SNOW, SLATE, INK, SHADE, SAND = X_('#7f95bf'), X_('#dde4ee'), X_('#fbfcff'), X_('#34456f'), X_('#1a2140'), X_('#93a6c9'), X_('#ebe7e8')
ROS = []   # (point, flow, normal, radius, kind)
def spot(o, d, flow, r, kind=0, far=.7): p, n = K.hit(V(*o), V(*d), far); f = V(*flow); f = unit(f - n * np.dot(f, n)); ROS.append((p, f, n, r, kind))
def free(p, r): return all(np.linalg.norm(p - q[0]) > 1.02 * (r * 1.16 + q[3] * 1.16) for q in ROS)
for a, st0 in ((.34, .0), (.80, .5), (1.22, .0), (1.62, .5), (1.98, .0)):                     # rows that run from the shoulder to the hip, even steps along the skin
    L0 = [K.hit(K.bline[k], V(np.sin(a), np.cos(a), 0), .7) for k in range(1, 60)]; PP = np.array([q[0] for q in L0]); acc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(PP, axis=0), axis=1))]; nxt = .02 + st0 * .115
    for k in range(59):
        r = .040 * np.interp(k / 58, [0, .3, .8, 1], [.85, 1., 1.12, .90]) * (1.08 if .7 < a < 1.5 else .92)
        if acc[k] >= nxt and free(PP[k], r): ROS.append((PP[k], unit(PP[min(58, k + 1)] - PP[max(0, k - 1)]), L0[k][1], r, 0)); nxt = acc[k] + .115
for J, tt, r0, t0_ in ((FR[:2], (.62, .86), .026, 'a'), (FR[1:3], (.12, .38, .62, .84), .021, 'b'), (BK[:2], (.66, .88), .029, 'a'), (BK[1:3], (.14, .38, .62, .84), .021, 'b')):          # short bars across the legs, smaller towards the paw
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
    """The coat itself: slate mantle, a breath of warm sand on the flank, snow below, rosettes, tail bands."""
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = np.linalg.norm(K.hp(P), axis=1); w1 = (noise3(P, 2.6, 3) - .5) * .5; fine = noise3(P, 60., 2) - .5
    up = N[:, 1] + w1 * .35; c = mix(SAND, SIDE, smooth(-.10, .25, up)); c = mix(c, BACK, smooth(.12, .92, up) * .88); c = mix(c, SNOW, smooth(-.05, -.50, up)); c = mix(c, SNOW, smooth(.40, .12, P[:, 1]) * .7)
    D, J = TT.query(P, workers=-1); tt = J / 120.; tl = (D < .30) & (P[:, 2] < -.70); T = TN[J]; U = np.c_[np.zeros(n), -T[:, 2], T[:, 1]]; r_ = P - TL[J]; h_ = (r_ * U).sum(1); ca = h_ / (np.hypot(h_, r_[:, 0]) + 1e-6); tt = tt + (r_ * T).sum(1) / 2.26
    ta = smooth(.0, .10, tt) * tl; tc = mix(X_('#e6ebf5'), BACK, smooth(-.30, .95, ca) * .80); c = mix(c, tc, ta)
    dk, fi = rosettes(A + fine[:, None] * .006, np.c_[N[:, 0] * np.where(P[:, 0] < 0, -1, 1), N[:, 1:]]); body = ~tl * (q > .36); c = mix(c, SHADE, fi * body * .62); c = mix(c, SLATE, dk * body * .95)
    nb = 9; bt = (tt - .055) / .094 + .10 * fine; i_ = np.floor(bt); k_ = np.clip(i_, 0, nb - 1); wd = lerp(.20, .29, k_ / nb) * (.45 + .55 * smooth(-.6, .6, ca)) * smooth(-.985, -.90, ca); ba = smooth(.05, -.05, np.abs(bt - i_ - .5) - wd) * (wd > .04) * tl * (i_ >= 0) * (i_ < nb); c = mix(c, mix(SLATE, INK, .15 + .5 * tt), ba * .95)
    return mix(c, mix(SNOW, X_('#a8dcf6'), smooth(.93, 1.03, tt)), smooth(.885, .925, tt) * tl)
def furpaint(s, p, t, x, P):
    """A lock of fur: the colour of the coat under it, shaded at the root, light at the tip, fine strands."""
    n = len(P); c = coatcol(P, grads(K.base, P)) if p['fur'] == 'coat' else mix(X_('#dbe2ef'), SNOW, smooth(.05, .60, t)); st_ = .5 + .5 * np.sin(x * 11 + noise3(P, 26., 2) * 5); c = mix(c * X_('#c6d1e8'), c, smooth(-.05, .45, t)); c = c * (1 + .10 * smooth(.4, 1., t) - .08 * st_ - .16 * smooth(.45, 1., x) * smooth(1., .7, t))[:, None]; return c, -.0006 * st_, np.full(n, .78), np.zeros((n, 3))
def paint(s, P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = s.hp(P); Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; x, y, z = Q.T; hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .74); c = coatcol(P, N)
    # fur relief: long fine locks that follow the flow from the nose to the tail
    hd = lambda p: np.linalg.norm(p - HC, axis=1) < .29; sf = lambda p: np.where(hd(p), .016, np.where(p[:, 1] < .30, .022, .030)); fl = lambda p, n_: unit3(np.where(hd(p)[:, None], (p - h(0, -.03, .42)) * V(1, 1, 1.), np.c_[p[:, 0] * 0, np.where(p[:, 1] < .5, -1., -.38), np.where(p[:, 1] < .5, -.1, -1.)]))
    hh, rr, sh = fur(s, P, N, sf, fl, None, .060, 5, 3.4); c = c * (1 + .16 * (rr - .5))[:, None]; c = mix(c, c * X_('#a3b6d8'), sh * .45); hm += hh
    # ---- the face
    F = (z > .02) & (np.linalg.norm(q, axis=1) < .50) & (y > -.24); wh = np.clip(smooth(.06, -.02, y) * smooth(.0, .10, z) + smooth(.075, .035, np.linalg.norm((Q - V(.118, .082, .20)) / V(1.5, .50, 1), axis=1)) * .9, 0, 1); c = mix(c, SNOW, wh * F * .92); c = mix(c, c * X_('#b9c6e0'), smooth(.055, .020, x) * smooth(.0, .06, y) * smooth(.13, .06, y) * F * .55)      # soft shade on the nose bridge
    c = mix(c, c * X_('#f1d9d6'), smooth(.075, .045, np.linalg.norm((Q - V(0, -.045, .35)) / V(1.3, 1, 1), axis=1)) * F * .7)                                                                                                      # warm skin round the nose
    for g in FACE: c = mix(c, INK, g(Q) * F * .93)
    c = mix(c, SLATE, smooth(1.35, .65, PT.query(Q, workers=-1)[0] / .0050) * F * .75)
    ns = poly(x / .88, y, [(-.01, .000), (.028, .002), (.046, -.009), (.040, -.026), (.016, -.044), (-.01, -.047)]); nz_ = (z > .325) * F; c = mix(c, INK, smooth(.010, .004, ns) * nz_); no = smooth(.003, -.003, ns) * nz_; c = mix(c, mix(X_('#c58591'), X_('#7c4f6c'), smooth(-.010, -.042, y)), no); ro = lerp(ro, .36, no); hm = hm * (1 - no); hole = smooth(.012, .007, np.linalg.norm((Q - V(.025, -.034, .374)) * V(1, 1.3, .5), axis=1)); c = mix(c, INK * .7, hole * F)
    ph = smooth(.0042, .0018, x) * smooth(-.044, -.050, y) * (P[:, 1] > s.my(P)) * (z > .30) * F; c = mix(c, INK, ph * .85)
    dy = (P[:, 1] - s.my(P)) / H; mz = (z > .13) * (z < .42) * (x < .118); ins = smooth(.014, .008, np.abs(dy)) * smooth(.40, .72, np.abs(N[:, 1])) * mz * (x < .058); c = mix(c, X_('#4a2038'), ins); lip = smooth(1., .45, np.abs(dy) / (.0085 * (1.05 - .6 * smooth(.05, .118, x)))) * mz * (1 - ins); c = mix(c, INK, lip * .92)
    for e_ in s.dec: d = A - e_['o']; so = np.exp(-(np.linalg.norm(d, axis=1) / (e_['z'] * 1.12)) ** 4); c = mix(c, c * X_('#5b6a94'), so * .60)
    ie = smooth(1.05, .85, np.linalg.norm(((A - h(.194, .202, .026)) @ ER) / (V(.056, .068, .040) * H), axis=1)); c = mix(c, X_('#b59bb0'), ie * .85); bk = smooth(1.12, .98, np.linalg.norm(((A - h(.182, .192, -.034)) @ ER) / (V(.080, .092, .036) * H), axis=1)) * (1 - ie) * (y > .17); c = mix(c, SLATE, bk * .85)
    return c, hm, ro, em
K.coat('#86a0c8', '#dbe6f3', '#ffffff')
# ================= pose: a slow stalking step, one paw set after the other, head low and turned to look at you
def step(J, n, dz, dy=0.):
    """Two-bone leg: moves the paw dz forward along the ground and keeps it flat."""
    r = lambda v, a: V(0, v[1] * np.cos(a) - v[2] * np.sin(a), v[1] * np.sin(a) + v[2] * np.cos(a)); g = lambda q: (lambda w: [w[1] - dy, w[2] - dz])(r(J[1] - J[0], q[0]) + r(J[2] - J[1], q[0] + q[1]) - (J[2] - J[0])); a, c_ = fsolve(g, [0., 0.]); K.pose[n[0] + 'a' + n[1]] = [a, 0, 0]; K.pose[n[0] + 'b' + n[1]] = [c_, 0, 0]; K.pose[n[0] + 'c' + n[1]] = [-a - c_, 0, 0]
K.pose = dict(neck=[.02, .22, 0], head=[-.04, .30, .05], tail0=[0, -.10, 0], tail1=[0, -.16, 0], tail2=[0, -.14, 0], tail3=[0, .10, 0], tail5=[0, 0, -.10], tail6=[0, 0, .10], tail7=[0, 0, .16])
step(FR, 'fR', .15); step(FR, 'fL', -.13); step(BK, 'bR', -.12); step(BK, 'bL', .14)
K.save(tris=58000)
