"""LIGHT 1. SOLARYN, the lion who is the savanna sunrise.

ONE IDEA   He does not carry a sun, he is the morning: the sun is his mane, its first beams run back over his ribs, and the golden
           grass he walks through climbs his legs. Where he walks, day begins.
REAL       A male lion of the open African savanna, pale like the white lions of Timbavati, who are told of there as children of the sun.
           Lions rest in full sunlight and the lion is among the oldest sun signs people have drawn: that is why he leads the light class.
           Kept from life: long flat nose bridge, wide nose, whisker pads in rows, small round ears, chin tuft, heavy shoulders, level back,
           high hocks, big soft paws, tuft on the tail.
RING       A slim corona of woven light strands lies behind his head, between the layers of the mane: locks cross in front of it and grow
           behind it, and its lower half sinks into the hair of cheeks and throat. Twelve great rays and twelve small ones leave it.
MANE       No rim, no hood. Every lock starts in the skin of forehead, temple, cheek or jaw, arches forward and sweeps out and back, five
           layers deep. Each burns brightest at its root, so light wells up round the face, and ends in soft gold.
MOTIF      The ray: a blade with a broad root and one clean tip. Big = the great rays and the beams on his flank, middle = locks and tail
           torch, small = grass blades on the legs, claws, whiskers.
FLOW       Everything streams out of the face and back along the body: mane, mantle, beams over ribs and thigh, tail.
FOCUS      Level amber eyes close to a long straight nose, under a brow that is one plane, ringed by the brightest part of the mane; then the corona; the body stays quieter.
COLOUR     60 honey and ivory coat (darker back, light belly, amber paws), 30 sunrise orange, 10 light gold that glows.
POSE       A slow king's walk with the head carried low from the shoulders. He has seen you and does not need to hurry.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.optimize import least_squares
K = Beast('light_01'); GLOW = '#062a90'; b = K.b
S, L, H = 1.24, .58, .87
# ---- body: a king is built like a wedge, all shoulder and chest, level belly, strong haunches, pillar legs
K.quad(S=S, L=L, H=H, wide=1.68, deep=1.24, waist=1.5, limb=1.58, stance=1.10, paw=1.80,
       neck=[(0, 1.17, .52), (0, 1.40, .61), (0, 1.56, .71)], head=(0, 1.70, .93), nr=(.335, .285, .215),
       tail=[(0, 1.06, -.84), (0, .93, -1.02), (0, .72, -1.17), (0, .53, -1.36), (0, .47, -1.60), (0, .56, -1.82)], tr=(.078, .066, .056, .048, .042, .036))
h = K.h; c, e = K._c, K._e; f_, r_ = K.fr, K.bk
b.ell('chest', [0, .92, L * .66], [.262, .355, .37], .10); b.ell('chest', [0, 1.00, L + .17], [.24, .31, .20], .10); b.ell('chest', [0, 1.16, L + .20], [.23, .22, .19], .10)                      # rib barrel and breast
b.cap('spine', [0, .925, L * .3], [0, .965, -L * .75], .268, .235, .10); b.ell('hips', [0, .985, -L - .02], [.225, .245, .27], .10)     # level back, deep loins
b.ell('chest', [.232, 1.03, L + .01], [.130, .30, .235], .07, rot(-22, 0, 10)); b.ell('faR', f_[1] + V(.006, .12, .02), [.122, .19, .155], .07, rot(-20))   # shoulder, triceps
b.ell('baR', lerp(r_[0], r_[1], .5) + V(.010, .03, -.03), [.126, .25, .215], .08, rot(-24, 0, 4)); b.ell('hips', [.12, 1.03, -L - .04], [.13, .19, .22], .08, rot(-20))
# legs: a rhythm of muscle and bone, never a tube. Forearm swells under the elbow, dries out to the wrist; calf hangs high, then a thin tendon and a sharp hock
b.ell('fbR', lerp(f_[1], f_[2], .26) + V(.012, 0, .020), [.090, .170, .102], .05, rot(-7, 0, 4)); b.ell('fbR', lerp(f_[1], f_[2], .22) + V(-.012, 0, -.028), [.074, .155, .080], .05, rot(-10)); b.ell('fbR', f_[1] + V(0, .015, -.050), [.052, .062, .050], .035)
b.ell('fcR', f_[2] + V(0, .005, .006), [.072, .060, .072], .03); b.ell('fcR', f_[2] + V(0, -.035, -.052), [.030, .034, .028], .025); b.cap('fcR', f_[2] + V(0, -.04, .004), f_[3] + V(0, .02, .01), .062, .074, .035)
b.ell('bbR', r_[1] + V(.004, .015, .025), [.076, .088, .074], .05); b.ell('bbR', lerp(r_[1], r_[2], .28) + V(.004, .010, -.030), [.076, .155, .090], .05, rot(40)); b.cap('bbR', lerp(r_[1], r_[2], .5) + V(0, 0, -.030), r_[2] + V(0, .030, -.038), .030, .026, .03)
b.ell('bcR', r_[2] + V(0, .018, -.030), [.040, .050, .040], .02); b.ell('bcR', r_[2] + V(0, -.005, .008), [.050, .050, .048], .03); b.cap('bcR', r_[2], r_[3] + V(0, .02, .01), .052, .064, .03)
TC = catmull([V(*q) for q in K.tail], 40)
for i in range(39): b.cap(f'tail{min(4, i // 8)}', TC[i], TC[i + 1], np.interp(i, [0, 8, 39], [.085, .058, .036]), np.interp(i + 1, [0, 8, 39], [.085, .058, .036]), .03)
# ---- the face: long broad nose bridge, deep eyes, heavy cheeks, square chin
Z = .475; K.nz = Z
e('head', (0, .015, -.030), (.214, .178, .230), .06); e('head', (0, .072, .095), (.150, .088, .140), .08); e('head', (.138, -.066, .055), (.108, .122, .136), .08)      # low broad skull, heavy cheeks
b.slab('head', h(0, .056, .170), h(0, -.028, Z - .050), .066 * H, .058 * H, V(0, 1, .28), .78, .050 * H)                                                              # long straight nose bridge, one width from brow to nose
e('head', (0, -.088, .295), (.112, .070, .130), .06); e('head', (.120, -.054, .185), (.062, .046, .070), .05); e('head', (.062, -.046, .285), (.034, .026, .060), .030)      # muzzle root, cheekbone, skin beside the nose
e('head', (.056, -.104, Z - .078), (.068, .054, .088), .024); e('head', (0, -.100, Z - .062), (.040, .040, .056), .018); e('head', (.092, -.098, .300), (.046, .046, .085), .035); e('head', (.118, -.100, .215), (.056, .058, .095), .05)      # whisker pads, melting into the cheek
e('head', (0, -.040, Z - .010), (.058, .034, .036), .018)                                                                                                            # big nose pad
AT, LK = (.110, .018, .234), unit(V(.34, .0, .94)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .030)), V(.070, .046, .040) * H, .036 * H, rot(0, 20, 12)); b.ell('head', h(*(a_ - LK * .056)), V(.068, .056, .060) * H, .012 * H, rot(0, 20, 0))      # socket, then the eyeball in it
e('head', (.092, .078, .142), (.104, .050, .096), .06)                                                                                                               # the brow: one plane from the bridge to the temple
e('jaw', (0, -.178, .120), (.136, .072, .150), .06); c('jaw', (0, -.190, .12), (0, -.202, Z - .130), .092, .076, .05); e('jaw', (0, -.212, Z - .110), (.082, .058, .076), .03); e('jaw', (0, -.176, Z - .086), (.066, .026, .064), .016)      # deep jaw, solid chin
EYES['king'] = [(-1.12, -.30), (-.64, .16), (-.06, .43), (.55, .47), (1.12, .30), (.92, -.08), (.44, -.40), (-.20, -.50), (-.76, -.45)]
K.look('king', at=AT, look=tuple(LK), size=.054, top='#8a3f06', low='#f2ae26', tilt=5, lid=0, pupil='#120602', lash='#1a0803', slit=.48, tall=.50, iris=(.02, .02, .72), glow=.18, white='#5e2a08')
ED = K.dec[-1]; IO = int(np.argmax(ED['shape'][:, 0])); tip = lambda i: tuple((ED['o'] + (ED['u'] * ED['shape'][i][0] + ED['v'] * ED['shape'][i][1]) * ED['z'] - K.hc) / H)   # the two corners of the eye, for the painted lines
def lid(off, r, d_, k):
    """Upper lid: a soft roll of skin that follows the edge of the eye and melts into the brow."""
    p = catmull([(x_, y_, 0) for x_, y_ in EYES['king'][:5]], 9)[:, :2]; o = ED['o'] + (ED['u'] * (p[:, :1] * 1.04) + ED['v'] * (p[:, 1:] + off)) * ED['z'] + ED['d'] * d_ * H
    for i in range(8): b.cap('head', o[i], o[i + 1], r * H * (1 - .35 * abs(i - 4) / 4), r * H * (1 - .35 * abs(i - 3) / 4), k * H)
lid(.52, .013, -.004, .036)
MX, MY = [0, .024, .050, .078, .104, .130, .17], [-.138, -.148, -.155, -.156, -.153, -.153, -.160]; lipy = lambda x_: np.interp(np.abs(x_), np.linspace(0, .17, 60), catmull(np.c_[MX, MY, np.zeros(7)], 60)[:, 1])      # an upside-down Y: two calm arcs under the pads, corners level
for x_ in np.linspace(.004, .080, 10): b.cut('jaw', h(x_, lipy(x_), Z - .070), V(.0066, .0020, .115) * H, .0045 * H, rot(0, 0, np.degrees(np.arctan2(lipy(x_ + .004) - lipy(x_ - .004 if x_ > .004 else x_), .008 if x_ > .004 else .004))))
K.my = lambda P: K.hc[1] + H * lipy(P[:, 0] / H); K.mz = (.365, .38)
b.cut('head', h(.033, -.049, Z + .020), V(.013, .009, .013) * H, .007 * H, rot(0, 30, -24))
ER = rot(-10, 26, -42); b.ell('head', h(.222, .196, -.022), V(.066, .082, .038) * H, .035 * H, ER); b.cut('head', h(.233, .206, .022), V(.043, .056, .032) * H, .012 * H, ER)
# the mass of the mane under the rays, so no gap ever shows bare skin
D0 = K.hc + V(0, -.030, -.10); b.ell('head', D0 + V(0, .01, -.10), [.27, .26, .11], .06); b.ell('head', D0 + V(0, -.20, -.10), [.19, .17, .12], .06); b.ell('neck', D0 + V(0, -.27, -.19), [.27, .24, .19], .08)
K.freeze()

# ---------------------------------------------------------------- light: one shape, the ray, in every size
def strand(s, p, t, x, P, N, wob=0., base=Beast._pal):
    if 'ray' not in p: return base(s, p, t, x, P, N, wob)
    xs = x * 2 - 1; a = np.abs(xs); g = .5 + .5 * np.sin(xs * 13 + np.sin(t * 4 + xs * 2) * 1.3); g2 = .5 + .5 * np.sin(xs * 41 + t * 3); c_ = ramp(p['c'], np.clip(t + .10 * (g - .5) * t + .05 * (a - .4), 0, 1)); c_ = c_ * (1 - (.24 * g + .12 * g2) * p.get('str', 1.) * (1 - t * .55))[:, None]
    if 'inner' in p and p['inner'] and p.get('str', 1.) > .5: c_ = c_ * (1 - .34 * np.exp(-(xs / .20) ** 2) * smooth(.02, .22, t) * smooth(1., .72, t))[:, None]
    rim = smooth(.66, .98, a) * smooth(.04, .30, t) * p['edge']; c_ = mix(c_, hexc(p['ray']), rim); root = smooth(.28, .0, t); c_ = c_ * (1 - p.get('dim', .35) * root)[:, None]
    gl = lerp(p['glow'][0], p['glow'][1], smooth(.1, 1., t)) + rim * .15 + p.get('inner', 0.) * smooth(.62, .06, t); return c_, (.0030 * g + .0012 * g2 - .002) * p.get('str', 1.), np.full(len(t), .62), c_ * gl[:, None]
K._pal = strand.__get__(K)
def pal(name, cs, rim='#ffe9a8', glow=(0, .3), edge=.6): K.pal(name, cs, glow=glow, edge=edge); K.pals[name]['ray'] = rim
pal('great', ['#9c2c06', '#d5550a', '#f3870f', '#ffb233', '#ffe08a'], '#ffe9a6', (.03, .20), .5); pal('deep', ['#741c05', '#a93c06', '#dd670b', '#ff9a22'], '#ffb545', (.02, .12), .5)
pal('lick', ['#a83a08', '#e0700e', '#f9a024', '#ffcb56', '#ffe9ae'], '#fff0bc', (.03, .22), .5); pal('ring', ['#862405', '#c44f09', '#f0901a', '#ffd268', '#fff0be'], '#fff2ca', (.02, .30), .6); pal('ruff', ['#4e1404', '#862c06', '#bb4f0a', '#e6871c'], '#ffb447', (.0, .05), .45)
pal('mane', ['#e8790f', '#d06410', '#de8a20', '#f7bb58', '#ffe2a6'], glow=(.0, .06), edge=.45); K.pals['mane'].update(dim=.30, inner=.20); pal('manb', ['#e08a24', '#dc8c2e', '#f3b95e', '#fdddA0', '#fff0ce'], '#fff3d6', (0, .04), .45); pal('beard', ['#eeb45c', '#e8a03c', '#d67c1e', '#b4540f'], '#ffe0a0', (0, .02), .3); K.pals['manb'].update(dim=.25, inner=.12); K.pals['beard'].update(dim=0., str=.45); pal('ivory', ['#c98a3a', '#eec27a', '#fbe6bd', '#fff6e4'], '#fffaf0', (0, .02), .5); K.pal('whisk', ['#c99a5a', '#fff3dc', '#ffffff']); pal('claw', ['#a8713a', '#4a2412'], '#5a2c12', (0, 0), 0)
for q_, cs_, in_ in (('dawn0', ['#ffc04a', '#f79a22', '#dd7412', '#ee9c30', '#ffdc90'], .85), ('dawn1', ['#ffa62c', '#e87611', '#cb5a0c', '#ea9226', '#ffd27e'], 1.), ('dawn2', ['#ff8f1e', '#dc640d', '#cb5e0d', '#eb9628', '#ffdc92'], 1.1), ('dawn3', ['#ff7a14', '#cf520a', '#c4560d', '#eb9630', '#ffdf98'], 1.)): pal(q_, cs_, '#ffe6a0', (.0, .16), .5); K.pals[q_].update(dim=0., inner=in_)   # light sits at the root of every lock and shines out between the layers
pal('sun', ['#ff9a1c', '#ffb52e', '#ffcb52', '#ffe08a'], '#ffe9a8', (.70, .55), .35); K.pals['sun'].update(dim=0., str=.25); pal('torch', ['#d8650c', '#f79a1c', '#ffc648', '#ffe695'], '#fff2c0', (.10, .85), .5)
def ray(C, w, n, pl, bone, mirror=True, W=((0, .10, .28, .56, .80, 1), (.50, .84, 1., .70, .33, .01)), th=.40, m=9, back=True, groove=None):
    groove = pl not in ('sun', 'beard') if groove is None else groove; C = catmull([V(*p) for p in C], m); t = np.linspace(0, 1, m); R = PchipInterpolator(*W)(t) * w; T = unit3(np.gradient(C, axis=0)); n = np.asarray(n, float); n = n if n.ndim > 1 else np.tile(n, (m, 1)); n = unit3(n - T * (n * T).sum(1, keepdims=True)); q = np.cross(T, n); v, sv, xv, f = [], [], [], []; o = 0
    for X, sg in ((np.array([-1, -.52, 0, .52, 1]), 1), (np.array([1., -1.]), -1))[:1 + bool(back)]:
        for x in X: z = (1 - abs(x) ** 2.0) * (1 - groove * .62 * (abs(x) < .1)) + groove * .16 * (.1 < abs(x) < .9) if sg > 0 else -.45 * (1 - x * x); v.append(C + q * (R * x)[:, None] + n * (R * th * z)[:, None]); sv.append(t); xv.append(np.full(m, (x + 1) / 2))
        for i in range(len(X) - 1):
            for j in range(m - 1): a, d = (o + i) * m + j, (o + i + 1) * m + j; f += [[a, a + 1, d], [d, a + 1, d + 1]]
        o += len(X)
    v, f = np.concatenate(v), np.array(f); nn = np.cross(v[f[4, 1]] - v[f[4, 0]], v[f[4, 2]] - v[f[4, 0]]); f = f if nn @ n[0] > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.concatenate(sv) + 2 * K.T(pl), np.concatenate(xv)]), 8, bone, mirror)); return C
def clump(C, w, n, pl, bone, mirror=True, split=.26, ks=(.80, .70), m=9, sw=.0, back=True):
    """A lock of light: one long ray with finer rays peeling away from it on both sides."""
    C = catmull([V(*p) for p in C], 16); n = np.asarray(n, float); T = unit3(np.gradient(C, axis=0)); q = unit3(np.cross(T, n)); L_ = np.linalg.norm(np.diff(C, axis=0), axis=1).sum(); C = C + q * (sw * L_ * np.sin(np.linspace(0, 5.2, 16)) * np.linspace(0, 1, 16))[:, None]; ray(C[::3], w, n, pl, bone, mirror, m=m, back=back)
    for i, k in enumerate(ks):
        sg = 1 if i % 2 == 0 else -1; o = 1 + i // 2
        if not mirror and sg < 0: continue
        j = max(4, int(15 * k)); D = C[:j + 1] + q[:j + 1] * (sg * o ** .8 * (w * .50 + split * L_ * np.linspace(0, 1, j + 1) ** 2.2 * .5))[:, None] - n * w * .22 * o; ray(D[np.linspace(0, j, 5).astype(int)], w * (.62 if o == 1 else .48), n, pl, bone, True, m=m - 1, back=back)
kz = lambda a: np.interp(a, [0, 1.2, 2.2, 3.15], [.95, .80, .30, .0]); rad = lambda a: V(np.sin(a), np.cos(a), 0)
def cone(a, r, z=0.):
    """Point of the sun: angle a from the crown, radius r. The sun is a deep bowl that sweeps back over the neck and lies down on the breast below."""
    r = r * .94; return D0 + rad(a) * r + V(0, 0, z + .06 - kz(a) * max(0, r - .20) ** 1.15 + .05 * smooth(2., 3., a))
def up_(a): return unit(rad(a) * kz(a) + V(0, 0, 1))
rn = np.random.default_rng(3); J = lambda k: rn.uniform(1 - k, 1 + k)
def hair(a, zr, L_, w, pl, fwd=.16, back=None, sway=.10, split=.24, ks=(.86, .80, .66), m=8, back_=False):
    """One lock that starts in the skin at angle a round the face, arches forward, then sweeps out, back and (on the cheeks) down."""
    back = np.interp(a, [0, .9, 1.8, 3.15], [.62, .40, .16, .06]) if back is None else back; mid = a < .01 or a > 3.14; r = rad(a); tn = V(np.cos(a), -np.sin(a), 0) * (0 if mid else sway); g = V(0, -.20 * np.sin(a), 0); p, n = K.hit(h(0, -.030, zr), r, .6); d_ = np.linalg.norm(p - h(0, -.030, zr)); p = p if d_ < .30 else h(0, -.030, zr) + r * .22   # under the jaw a lock starts at the throat, never down on the breast
    clump([p - r * .03, p + (r * .30 + V(0, 0, fwd) + tn * .3) * L_, p + (r * .66 + V(0, 0, fwd * .7 - back * .3) + tn + g * .4) * L_, p + (r + V(0, 0, -back) + tn * .6 + g) * L_], w, unit(r * .35 + V(0, 0, 1)), pl, 'head', not mid, split * 1.25, (.82, .82, .66, .66) if mid else ks, m, back=back_)
line0 = lambda a: np.interp(a, [0, .5, 1.1, 1.7, 2.4, 3.15], [.125, .100, .022, .000, .050, .110])   # the hairline: brow, temple, cheek, jaw, chin
for r, (dz, L_, n_, w, pl_) in enumerate(((0, .15, 16, .019, 'dawn0'), (-.045, .23, 15, .024, 'dawn1'), (-.10, .30, 14, .029, 'dawn2'), (-.16, .38, 14, .026, 'dawn3'), (-.20, .47, 13, .029, 'dawn3'))):
    for i in range(n_ + 1):
        a = (i + .5 * (r % 2)) * np.pi / n_
        if a > 3.15: continue
        if (r == 1 and abs(a - .85) < .24) or (r > 2 and a > 2.45): continue
        ear = 1 - (.66, .60, .15, 0, 0)[r] * np.exp(-((a - .85) / .24) ** 2); hair(a, line0(a) + dz, L_ * ear * J(.09) * np.interp(a, [0, 2.4, 3.15], [1.06, 1., .86]), w, pl_, sway=.15 * (1 if r % 2 else -.5), ks=(.84, .76) if r < 3 else (.88, .80, .64), fwd=.16 - .20 * (r == 2) * np.exp(-((a - .85) / .26) ** 2), m=7 if r < 2 else 9, back_=r > 0)
# the sun: a slim corona that shines between the layers of the mane, twelve great rays and twelve small ones
R0, SC = .455, K.hc + V(0, .050, -.085); sun_ = lambda a, r, z=0.: SC + rad(a) * r + V(0, 0, z - .22 * max(0, r - R0) - .035 - .115 * np.cos(a) * (np.cos(a) > 0))
for i in range(12):
    for o_, k_, w_ in ((0, .0, .0150), (.13, .014, .0105)): a = i * np.pi / 12 + o_; ray([sun_(a + u * .42, R0 + k_ * np.sin(u * 3.1) + .030 * u ** 3) for u in (0, .25, .5, .75, 1)], w_, V(0, 0, 1), 'sun', 'head', W=((0, .2, .55, 1), (.2, .85, 1., .01)), th=.7, m=8)
for i in range(13):
    a = i * np.pi / 12; big = i % 2 == 0; L_ = (.34 if big else .19) * np.interp(a, [0, 1.6, 3.15], [1., .92, .62]); ray([sun_(a, R0 - .012), sun_(a, R0 + L_ * .35), sun_(a, R0 + L_ * .7), sun_(a, R0 + L_)], .036 if big else .024, V(0, .1, 1), 'sun', 'head', 0 < i < 12, W=((0, .10, .30, .65, 1), (1., .74, .52, .26, .10 if big else .15)), th=.30, m=9)
for r, (r0, r1, z0, z1, n_, w, L_) in enumerate(((.20, .56, -.10, -.40, 9, .056, 'deep'), (.21, .47, -.18, -.54, 9, .054, 'great'), (.16, .33, -.26, -.62, 8, .050, 'mane'))):   # behind: three swept rows close the sun against the neck
    for i in range(n_ + 1):
        a = (i + .5 * (r % 2)) * np.pi / n_
        if a > 2.1: continue
        q = lambda t, z: D0 + rad(a) * lerp(r0, r1, t) + V(0, 0, lerp(z0, z1, t) + z); clump([q(0, 0), q(.4, .05), q(.75, .05), q(1, .02) + V(0, -.05, 0) * (a > .3)], w, unit(rad(a) * .8 + V(0, 0, .35)), L_, 'head', a > .01, m=7)
for r, (r0, z0, r1, y1, z1, r2, y2, z2, n_, w, L_) in enumerate(((.17, -.12, .27, -.03, -.30, .29, -.27, -.60, 9, .046, 'deep'), (.13, -.17, .20, -.07, -.38, .23, -.38, -.72, 9, .046, 'mane'), (.07, -.20, .12, -.12, -.42, .13, -.48, -.80, 6, .044, 'mane'))):   # nape: the mane falls from the crown onto the neck
    for i in range(n_ + 1):
        a = (i + .5 * (r % 2)) * 2.2 / n_; o = lambda k, y, z: D0 + rad(a) * k + V(0, y, z); clump([o(r0, 0, z0), o(lerp(r0, r1, .6), y1 * .3, lerp(z0, z1, .5)), o(r1, y1, z1), o(r2, y2 * J(.08), z2)], w, unit(rad(a) + V(0, .1, -.25)), L_, 'head', a > .01, m=8, back=False)
for i in range(8):
    a = i * 1.55 / 7; r = rad(a); clump([D0 + r * .20 + V(0, 0, -.09), D0 + r * .30 + V(0, .01, -.22), D0 + r * .30 + V(0, -.05, -.40), D0 + r * .26 + V(0, -.16, -.58) * J(.06)], .046, unit(r + V(0, .15, -.45)), 'dawn2', 'head', a > .01, m=7)   # crown to nape
for y, z, d, L_ in ((-.084, -.052, (.95, .08, .02), .24), (-.102, -.060, (.95, -.08, .05), .27), (-.120, -.056, (.90, -.26, .10), .23)): p, n = K.hit(h(.02, y, Z + z), V(1, 0, .1), .3); d = unit(V(*d)); K.hard2([p - n * .004, p + d * L_ * .4 + V(0, .004, 0), p + d * L_ * .75 + V(0, -.004, -.015), p + d * L_ + V(0, -.03, -.05)], [.0024, .0019, .0012, .0002], 'whisk', 'head', n=9, seg=4)
for i, (x, z, L_, w) in enumerate(((0, -.058, .150, .021), (.026, -.064, .150, .020), (.050, -.086, .140, .019), (.013, -.084, .185, .021), (.038, -.104, .175, .020), (.064, -.130, .150, .018), (0, -.112, .205, .022), (.024, -.134, .195, .021), (.050, -.164, .170, .019), (.010, -.164, .190, .021), (.036, -.194, .160, .019))):
    p, n = K.hit(h(x * .8, -.200, Z - .13), V(x, -.034, z + .135), .3); q = p - n * .014; t = q + V(-q[0] * .45, -.80 * L_, -.28 * L_); ray([q, lerp(q, t, .33) + n * .012, lerp(q, t, .70) + n * .006, t], w, unit(n * V(1, .3, 1) + V(0, 0, .15)), 'beard', 'jaw', x > 0, W=((0, .15, .45, .75, 1), (.6, 1., .82, .42, .01)), m=8, groove=True)   # the beard of an old king
# ---- the mantle: rows of locks from the nape over shoulders and breast
def lie(p, n, flow, L_, w, bone, pl='mane', lift=.10, tip=.05, mid=False, sway=0.):
    d = unit(V(*flow)); d = unit(d - n * np.dot(d, n) * .8); p = p - n * .02
    if mid: d[0] = 0; p[0] = 0; n = unit(n * V(0, 1, 1))
    sd = np.cross(n, d) * L_ * (0 if mid else sway); clump([p - d * .03, p + d * L_ * .33 + n * L_ * lift + sd, p + d * L_ * .68 + n * L_ * lift - sd * .6, p + d * L_ + n * L_ * tip + sd * .5], w, n, pl, bone, not mid, m=8, back=False)
for j, t in enumerate((.10, .22, .34, .46, .58, .70, .82)):   # neck: long locks sweep back and down, shorter toward the withers
    for i in range(9):
        a = (i + .5 * (j % 2)) * np.pi / 8.
        if a > (2.3 if t < .5 else 1.9): continue
        p, T, n = K.aim(K.nline, t, a, .8); lie(p, n, -T * (1. - .3 * np.sin(a)) + V(np.sin(a) * .10, -.55 * np.sin(a), 0), (.28 + .12 * t + .08 * np.sin(a)) * J(.10), .050, 'chest' if t < .3 else 'neck' if t < .6 else 'head', 'mane' if t > .3 else 'manb', .10 + .10 * t, .06 + .12 * t, a < .01, .05 * (-1) ** i)
for i, (y, L_, xs) in enumerate(((1.47, .36, (.04, .11, .18)), (1.39, .38, (0, .07, .14, .21)), (1.31, .38, (.04, .11, .18, .25)))):
    for k, x in enumerate(xs): p, n = K.hit(V(x * .7, y + .25 * x, L), V(x * 1.4, -.12, 1), .8); lie(p, n, (x * .25, -1, .12), L_ * J(.12), .034, 'neck', 'mane', .14, .10, x == 0, .08 * (-1) ** (k + i))
for i, (y, L_, xs, pl) in enumerate(((1.24, .30, (0, .06, .12, .18, .24), 'mane'), (1.16, .31, (.03, .09, .15, .21, .27), 'mane'), (1.08, .31, (0, .06, .12, .18, .24), 'mane'), (.99, .30, (.03, .09, .15, .21), 'manb'), (.90, .28, (0, .06, .12, .18), 'manb'), (.81, .25, (.03, .09, .14), 'manb'), (.73, .21, (0, .05), 'manb'))):   # breast: rows hang like a V and end in a point between the forelegs
    for k, x in enumerate(xs): p, n = K.hit(V(x * .7, y + .42 * x, L * .8), V(x * 1.5, 0, 1), .8); lie(p, n, (x * .10, -1, .04), L_ * J(.12), .032, 'chest', pl, .13, .08, x == 0, .07 * (-1) ** (k + i))
for i, (y, z, L_, pl) in enumerate(((1.27, .70, .32, 'mane'), (1.25, .56, .32, 'mane'), (1.17, .77, .32, 'mane'), (1.14, .63, .32, 'mane'), (1.13, .49, .30, 'mane'), (1.05, .74, .29, 'manb'), (1.02, .60, .28, 'manb'), (.93, .70, .23, 'manb'))): p, n = K.hit(V(.02, y, z), V(1, .05, .22), .7); lie(p, n, (.05, -1, -.30), L_ * J(.10), .034, 'chest', pl, .12, .08, False, .07 * (-1) ** i)   # the mantle closes over the shoulders
# ---- the tail ends in a torch of the same rays
TE, TT = V(*K.tail[-1]), unit(V(*K.tail[-1]) - V(*K.tail[-2]))
for k, (n_, L_, w, o, g) in enumerate(((7, .33, .020, .13, .155), (7, .43, .024, .17, .120), (7, .51, .027, .16, .080), (6, .57, .030, .11, .035), (5, .60, .034, .05, -.01))):
    for i in range(n_):
        a = np.pi * (i + .5 * (k % 2)) / max(1, n_ - 1)
        if a > 3.15: continue
        u = V(np.sin(a), 0, 0) + unit(np.cross(V(1, 0, 0), TT)) * np.cos(a); p = TE - TT * g + u * .026; mid = abs(np.sin(a)) < .03
        ray([p, p + TT * L_ * .35 + u * L_ * o, p + TT * L_ * .72 + u * L_ * o * .85 + V(0, .02 * L_, 0), TE - TT * g + TT * L_ + u * .004 + V(0, .14 * L_, 0)], w, u, 'torch' if k > 1 else 'mane', 'tail4', not mid, th=.36)
ray([TE - TT * .04, TE + TT * .20, TE + TT * .40 + V(0, .01, 0), TE + TT * .60 + V(0, .07, 0)], .040, V(0, 1, 0), 'torch', 'tail4', False)
K.claw(.45)

# ---------------------------------------------------------------- paint
X = hexc; IVO, CREAM, HONEY, GOLD, AMB, UMB, INK = X('#fbeacb'), X('#f4d9a4'), X('#e8b25a'), X('#df9326'), X('#c2640f'), X('#5a2510'), X('#2c1008')
def line(pts, w0, w1, prof=1., head=True):
    """A painted ray: broad at its root, one long clean taper to the tip. Returns mask and t."""
    C = catmull([V(*p) for p in pts], 300); C = (K.proj([K.h(*p) for p in C]) - K.hc) / K.H if head else C; T_ = cKDTree(C)
    def fn(A): d, j = T_.query(A, workers=-1); t = j / 299.; k = lerp(w0, w1, t ** prof); return smooth(.0035, -.0035, d - k), t
    return fn
def face(A, N, q, P):
    """Warm gold from brow to chin, a little lighter on the pads: only eyes, nose, lip line and whisker dots are dark."""
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; X3 = np.c_[x, y, z]; on = smooth(.66, .60, np.linalg.norm(q, axis=1)) * smooth(-.22, -.12, z) * (y > -.36); c_ = np.tile(X('#eba645'), (len(q), 1)); fr = smooth(.05, .12, z); bl = lambda c0, r0, a=1.3, b_=.55: smooth(a, b_, np.linalg.norm((X3 - V(*c0)) / V(*r0), axis=1))
    c_ = mix(c_, X('#d88a2c'), smooth(.14, .25, x + .25 * np.maximum(0, .1 - z)) * .9); c_ = mix(c_, X('#c8741e'), .85 * smooth(.075, .19, y) * smooth(-.02, .08, z))   # deeper cheeks and crown
    c_ = mix(c_, X('#dc9434'), .7 * smooth(.062, .030, x) * smooth(-.03, .02, y) * fr); c_ = mix(c_, X('#b0691f'), .55 * smooth(.016, .002, np.abs(x - .020 - .10 * np.maximum(0, y - .07))) * smooth(.055, .085, y) * smooth(.175, .12, y) * fr); c_ = mix(c_, X('#c07a2c'), .6 * bl((.205, .060, .13), (.050, .070, .12)))   # the bridge, one long calm plane; two soft furrows; shaded temples
    c_ = mix(c_, X('#f4bd66'), bl((.062, -.108, Z - .07), (.100, .062, .130), 1.25, .60)); c_ = mix(c_, X('#f5c878'), .9 * bl((.112, -.036, .24), (.062, .024, .08))); c_ = mix(c_, X('#f1b860'), bl((0, -.215, Z - .11), (.100, .066, .12)))   # pads, under the eye, chin
    E = (A - ED['o']) / ED['z']; w_ = E @ ED['d']; tear = poly(E @ ED['u'], E @ ED['v'], [(-1.16, -.22), (-.92, -.42), (-.80, -.74), (-.74, -1.20), (-.95, -.86), (-1.12, -.52)]); c_ = mix(c_, INK, smooth(.05, -.03, tear) * smooth(1.7, 1.4, np.abs(w_)) * .92)   # short tear line, drawn in the frame of the eye so it is whole from every side
    for i, (y0, n_) in enumerate(((-.082, 4), (-.100, 4), (-.118, 3))):
        for j in range(n_): d = np.linalg.norm(np.c_[y - (y0 - .002 * j), (z - (Z - .040 - .025 * j - .010 * (i % 2)))], axis=1); c_ = mix(c_, X('#6a3517'), smooth(.0060, .0038, d) * (x > .060))
    ns = poly(x, y, [(-.01, -.008), (.034, -.005), (.060, -.018), (.056, -.040), (.032, -.061), (.012, -.078), (-.01, -.082)]); nz_ = (z > Z - .060); c_ = mix(c_, INK, smooth(.009, .003, ns) * nz_ * .9); no = smooth(.003, -.003, ns) * nz_; c_ = mix(c_, mix(X('#4e231a'), X('#955442'), smooth(-.060, -.010, y)), no); c_ = mix(c_, INK * .6, smooth(1.15, .75, np.linalg.norm((X3 - V(.033, -.049, Z + .016)) / V(.0165, .0125, .026), axis=1)))
    up = P[:, 1] > K.my(P); ph = smooth(.0050, .0022, x) * smooth(-.074, -.080, y) * up * (z > Z - .12); c_ = mix(c_, INK, ph * .9)
    dy = np.abs(P[:, 1] - K.my(P)) / K.H; ins = smooth(.009, .005, dy) * smooth(.40, .72, np.abs(N[:, 1])) * (x < .070) * (z > .30); c_ = mix(c_, X('#3a120c'), ins); k = .0064 * (1.05 - .55 * smooth(.05, .13, x)) * smooth(.150, .27, z) + 1e-5; c_ = mix(c_, INK, smooth(1., .45, dy / k) * (x < .16) * (z > .155) * .95)
    er = np.linalg.norm(((A - K.h(.233, .206, .022)) @ ER) / (V(.049, .062, .040) * K.H), axis=1); ie = smooth(1.05, .85, er); c_ = mix(c_, X('#c07c40'), ie * .8); bk_ = smooth(1.12, .98, np.linalg.norm(((A - K.h(.222, .196, -.036)) @ ER) / (V(.068, .084, .036) * K.H), axis=1)) * (1 - ie) * (y > .16) * smooth(.0, -.35, N[:, 2]); c_ = mix(c_, X('#5e2c12'), bk_ * .8)
    for e_ in K.dec: so = np.exp(-(np.linalg.norm(A - e_['o'], axis=1) / (e_['z'] * 1.15)) ** 4); c_ = mix(c_, c_ * X('#b98a62'), so * .5)
    return on, c_, 0.
def vein(pts, w):
    """A beam in the coat: one long blade, broad at the mane, clean at the tip, lit from inside. pts are (z, angle from the top) round the body."""
    C = catmull(np.array([K.hit(V(0, .93, a), V(np.sin(np.radians(d)), np.cos(np.radians(d)), 0), .7)[0] for a, d in catmull([V(*q_, 0) for q_ in pts], 30)[:, :2]]), 400); T_ = cKDTree(C)
    def fn(A): d, j = T_.query(A, workers=-1); t = j / 399.; k = w * np.clip((1 - t) / .78, 0, 1) ** .85; return smooth(.005, -.005, d - k) * (t < .998) * (t > .002), smooth(.80, .0, d / np.maximum(k, 1e-4)), t
    return fn
VEINS = [vein(*v) for v in (([(.30, 18), (-.10, 22), (-.44, 29), (-.76, 45), (-1.00, 74)], .056), ([(.30, 50), (-.06, 53), (-.36, 60), (-.62, 78), (-.80, 106)], .060), ([(.30, 84), (.02, 88), (-.20, 94), (-.40, 104)], .054),
    ([(.30, 34), (.04, 36), (-.20, 40)], .028), ([(.30, 66), (.06, 69), (-.14, 73)], .028))]
def flank(A, N, q, P):
    """The great rays of the mane run on as beams of light over back, ribs and thigh, small ones between them: the sun he wears lights his whole body."""
    m = np.zeros(len(A)); co = np.zeros(len(A)); u = np.zeros(len(A))
    for fn in VEINS: a, b_, t = fn(A); k = a > m; u = np.where(k, t, u); co = np.where(k, b_, co); m = np.maximum(m, a)
    co = co * (1 - .75 * u); return m, mix(mix(X('#c4560a'), X('#e0902a'), u), X('#ffc648'), .85 * co), .04 + .55 * co
def grass(A, N, q, P):
    """The golden savanna grass he walks through: blades that climb each leg from the paw."""
    front = A[:, 2] > 0; J_ = np.where(front[:, None], f_[2], r_[2]); an = np.arctan2(A[:, 0] - J_[:, 0], A[:, 2] - J_[:, 2]); u = an / 6.2832 * 9 + .5; k = np.floor(u); x = np.abs(u - k - .5) * 2; hh = np.where(k % 2 == 0, .50, .34) + .05 * np.sin(k * 2.4 + 1) + .05 * front; y = A[:, 1]; w = 1.25 * np.clip((hh - y) / (hh - .13), 0, 1.2) ** .8
    return np.maximum(smooth(.09, -.09, x - w) * (w > .01), smooth(.17, .12, y)) * (y < .62), mix(X('#a9601c'), X('#e5a544'), smooth(.0, .40, y)), 0.
def tone(A, N, q, P):
    """Living coat: warmer behind the thigh, on elbow and hock, a deeper line down the spine, the tail darkens toward its torch."""
    r = lambda c_, k: np.linalg.norm((A - V(*c_)) / V(*k), axis=1); w = .20 * (noise3(P, 7., 3) - .5); a = np.maximum.reduce([.8 * smooth(1.25, .5, r((.20, .85, L + .06), (.22, .19, .24)) + w), .75 * smooth(1.2, .5, r((.20, .86, -L - .24), (.16, .30, .12)) + w), .8 * smooth(1.2, .4, r(tuple(r_[2]), (.09, .10, .09)) + w), .7 * smooth(1.2, .5, r(tuple(f_[1] + V(0, -.02, -.07)), (.10, .13, .08)) + w), .8 * smooth(.075, .0, A[:, 0]) * smooth(.35, .8, N[:, 1]) * (A[:, 2] > -L - .30), .9 * smooth(-.95, -1.7, A[:, 2])]); return a, X('#cf8a30'), 0.
NL = catmull(K.nk + [K.hc + V(0, 0, -.12)], 40)
def under(A, N, q, P):
    r = lambda c_, k: np.linalg.norm((A - c_) / V(*k), axis=1); m = np.maximum.reduce([smooth(1.03, .97, r(D0 + V(0, .01, -.13), (.33, .32, .21))) * (q[:, 2] < .02), smooth(.02, -.02, cKDTree(NL).query(A, workers=-1)[0] - .33) * (q[:, 2] < .14) * (q[:, 1] < -.205 - .25 * np.maximum(0, q[:, 2] - .05) + .3 * np.maximum(0, .05 - q[:, 2])), smooth(1.05, .95, r(V(0, 1.24, .62), (.42, .42, .36)))]); return m, X('#a04a0e'), 0.
def fsize(P): return np.where(np.linalg.norm(P - K.hc, axis=1) < .60 * K.H, .014, .036) * np.where(P[:, 1] < .45, .8, 1.)
def flow(P, n): hd = np.linalg.norm(P - K.hc, axis=1) < .60 * K.H; o = np.where((P[:, 1] < .62)[:, None], V(0, -1., .1), V(0, -.42, -1.)); return unit3(np.where(hd[:, None], (P - K.h(0, -.02, Z + .05)) * V(1, .8, 1) + V(0, .02, 0), o))
K.coat('#cd8226', '#f2c87c', '#f8d9a0', 'fur', .036, 1.25, tone=.20, gap=.36, sizef=fsize, flow=flow, mouthc='#4a150e', marks=[tone, under, flank, grass, face])

# ---------------------------------------------------------------- a slow king's walk: feet are solved so they truly stand on the ground
heads = {q[0]: q[2] for q in b.bones}; par = {q[0]: q[1] for q in b.bones}
def fk(pose):
    M = {}
    for q in heads:
        R = rot(0, 0, np.degrees(pose.get(q, (0, 0, 0))[2])) @ rot(0, np.degrees(pose.get(q, (0, 0, 0))[1])) @ rot(np.degrees(pose.get(q, (0, 0, 0))[0])); G, o = M[par[q]] if par[q] else (np.eye(3), V(0, 0, 0)); at = G @ heads[q] + o; M[q] = (R @ G, at - R @ G @ heads[q])
    return M
K.pose = dict(spine=[0, .03, 0], chest=[0, .05, .015], neck=[.40, .14, 0], head=[-.33, .28, .03], tail0=[0, .20, 0], tail1=[0, .18, 0], tail2=[0, .14, 0], tail3=[0, -.25, 0], tail4=[-.10, -.35, 0])
def step(leg, c_, z, y=0., heel=0., x=0.):
    """Put one paw down: z forward or back from where it stands, heel: how far it has rolled onto its toes (radians)."""
    B = [leg[0] + q + leg[1] for q in 'abc']; sg = 1 if leg[1] == 'R' else -1; j = (K.fr if leg[0] == 'f' else K.bk)[3]; sole = V(j[0] * sg, 0, j[2] + (.20 if heel > 0 else -.02)); goal = sole + V(x * sg, y, z)
    def err(a):
        p = dict(K.pose); p[B[0]] = [a[0], 0, a[3]]; p[B[1]] = [a[1], 0, 0]; p[B[2]] = [a[2], 0, -a[3]]; G, o = fk(p)[B[2]]; fw = G @ V(0, 0, 1); return np.r_[(G @ sole + o - goal) * 10, (np.arcsin(-fw[1]) - heel) * 3, a * .02]
    a = least_squares(err, [c_[0], c_[1], 0, 0]).x; K.pose[B[0]] = [a[0], 0, a[3]]; K.pose[B[1]] = [a[1], 0, 0]; K.pose[B[2]] = [a[2], 0, -a[3]]
step('fR', (-.3, 0), .20, .03); step('fL', (.3, -.2), -.20, .03, .45); step('bR', (.3, .1), -.17, .03, .30); step('bL', (-.3, .1), .20, .03)
K.save(tris=39500)
