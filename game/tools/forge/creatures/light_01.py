"""LIGHT 1. ASADAWN, the lion who is the savanna sunrise ("asad", Arabic for lion, and dawn).

ONE IDEA   He does not carry a sun, he is the morning: the sun is his mane, its first beams run back over his ribs, and the golden
           grass he walks through climbs his legs. Where he walks, day begins.
REAL       A male lion of the open African savanna, pale like the white lions of Timbavati, who are told of there as children of the sun.
           Lions rest in full sunlight and the lion is among the oldest sun signs people have drawn: that is why he leads the light class.
           Kept from life: long flat nose bridge, wide nose, whisker pads in rows, small round ears, chin tuft, heavy shoulders, level back,
           high hocks, big soft paws, dark tuft on the tail.
RING       Grown, not worn. Every lock of the inner mane bends over and lies down along one circle from crown to beard, so the hair itself
           closes the sun ring. Twelve great rays leave it, twelve smaller and deeper ones stand between, small licks tie ring and rays.
MOTIF      The ray: a blade with a broad root and one clean tip. Big = the twelve rays, middle = locks, ruff, beams and tail torch, small =
           grass blades on the legs, claws, whiskers.
FLOW       Everything streams out of the face and back along the body: ruff, ring, rays, nape, mantle, flank beams, tail.
FOCUS      Pale face in a dark amber ruff, so the eyes come first; then the bright ring; then the body, which stays quiet.
COLOUR     60 ivory and honey coat, 30 sunrise orange to deep amber, 10 light gold that glows (ring, ray tips, torch tip).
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
b.ell('chest', [0, .92, L * .66], [.262, .355, .37], .10); b.ell('chest', [0, 1.00, L + .16], [.235, .30, .19], .10)                      # rib barrel and breast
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
e('head', (0, .015, -.030), (.218, .176, .230), .06); e('head', (0, .068, .110), (.150, .080, .130), .08)
b.slab('head', h(0, .070, .165), h(0, .004, Z - .058), .098 * H, .088 * H, V(0, 1, .22), .72, .055 * H)
e('head', (0, -.060, .300), (.130, .086, .135), .06); e('head', (.090, -.106, .270), (.060, .046, .110), .03); e('head', (.060, -.084, Z - .078), (.082, .070, .094), .030); c('head', (0, -.080, .28), (0, -.090, Z - .066), .062, .056, .030); e('head', (0, -.012, Z - .004), (.070, .038, .038), .020)
e('head', (.155, -.060, .060), (.110, .134, .140), .07); c('head', (.112, -.028, .235), (.206, .000, .060), .040, .048, .05)
b.cut('head', h(.146, .040, .290), V(.080, .048, .060) * H, .024 * H, rot(0, 18, 6)); e('head', (.146, .034, .172), (.078, .060, .062), .012)
c('head', (.026, .108, .262), (.144, .118, .218), .032, .036, .040); c('head', (.144, .118, .218), (.228, .072, .086), .036, .028, .05)
e('jaw', (0, -.168, .110), (.130, .074, .150), .06); c('jaw', (0, -.178, .10), (0, -.180, Z - .130), .076, .066, .05); e('jaw', (0, -.188, Z - .116), (.076, .060, .074), .03); e('jaw', (0, -.158, Z - .088), (.080, .034, .072), .016)
e('head', (.050, -.116, Z - .048), (.068, .038, .062), .018); c('jaw', (.072, -.164, .345), (.112, -.156, .190), .032, .042, .03); e('head', (.118, -.090, .220), (.056, .062, .095), .045); K.mouth(-.128, .365, Z + .05, .0026, .125, 9., .034); K.mz = (.365, .38)
b.cut('head', h(.043, -.018, Z + .027), V(.018, .010, .018) * H, .008 * H, rot(0, 0, 24))
ER = rot(-10, 26, -40); b.ell('head', h(.212, .182, .006), V(.070, .086, .038) * H, .035 * H, ER); b.cut('head', h(.224, .194, .050), V(.046, .060, .034) * H, .012 * H, ER)
EYES['king'] = [(-.98, -.30), (-.60, .22), (-.05, .44), (.55, .46), (1.10, .28), (.90, -.12), (.44, -.42), (-.18, -.52), (-.74, -.47)]
K.look('king', at=(.148, .032, .235), look=(.38, .0, .92), size=.066, top='#7c3606', low='#f0a51c', pupil='#140702', lash='#160603', tilt=3, slit=.42, tall=.42, iris=(-.02, .06, .66), lid=0, glow=.18)
K.dec[-1]['paint']['edge'] = .15
def lids(d, up=.36, low=-.30):
    """Sculpted lids that frame the drawn eye without ever covering it."""
    A = b.arrays(); o = d['shape']; i = int(np.argmax(o[:, 0]))
    for q, off, r in ((o[:i + 1], up, .0150), (np.vstack([o[i:], o[:1]]), low - .08, .0070)):
        w = catmull(np.c_[q, q[:, 0] * 0], 11)[:, :2]; w[:, 1] += off * np.sin(np.linspace(.35, np.pi - .35, 11)); c_ = K.drop(A, d['o'] + (d['u'] * w[:, :1] + d['v'] * w[:, 1:]) * d['z'], d['d']); g = np.sin(np.linspace(.25, np.pi - .25, 11)) ** .5 * r * H
        for k in range(10): b.cap('head', c_[k] - d['d'] * r * .35 * H, c_[k + 1] - d['d'] * r * .35 * H, g[k], g[k + 1], .016 * H)
lids(K.dec[-1]); ED = K.dec[-1]; IO = int(np.argmax(ED['shape'][:, 0])); tip = lambda i: tuple((ED['o'] + (ED['u'] * ED['shape'][i][0] + ED['v'] * ED['shape'][i][1]) * ED['z'] - K.hc) / H)   # the two corners of the eye, for the painted lines
# the mass of the mane under the rays, so no gap ever shows bare skin
D0 = K.hc + V(0, -.030, -.10); b.ell('head', D0 + V(0, .01, -.10), [.27, .26, .11], .06); b.ell('head', D0 + V(0, -.20, -.10), [.19, .17, .12], .06); b.ell('neck', D0 + V(0, -.27, -.19), [.27, .24, .19], .08)
K.freeze()

# ---------------------------------------------------------------- light: one shape, the ray, in every size
def strand(s, p, t, x, P, N, wob=0., base=Beast._pal):
    if 'ray' not in p: return base(s, p, t, x, P, N, wob)
    xs = x * 2 - 1; a = np.abs(xs); g = .5 + .5 * np.sin(xs * 13 + np.sin(t * 4 + xs * 2) * 1.3); g2 = .5 + .5 * np.sin(xs * 41 + t * 3); c_ = ramp(p['c'], np.clip(t + .10 * (g - .5) * t + .05 * (a - .4), 0, 1)); c_ = c_ * (1 - (.24 * g + .12 * g2) * p.get('str', 1.) * (1 - t * .55))[:, None]
    rim = smooth(.66, .98, a) * smooth(.04, .30, t) * p['edge']; c_ = mix(c_, hexc(p['ray']), rim); root = smooth(.28, .0, t); c_ = c_ * (1 - p.get('dim', .35) * root)[:, None]
    gl = lerp(p['glow'][0], p['glow'][1], smooth(.1, 1., t)) + rim * .15 + p.get('inner', 0.) * smooth(.62, .06, t); return c_, (.0030 * g + .0012 * g2 - .002) * p.get('str', 1.), np.full(len(t), .62), c_ * gl[:, None]
K._pal = strand.__get__(K)
def pal(name, cs, rim='#ffe9a8', glow=(0, .3), edge=.6): K.pal(name, cs, glow=glow, edge=edge); K.pals[name]['ray'] = rim
pal('great', ['#9c2c06', '#d5550a', '#f3870f', '#ffb233', '#ffe08a'], '#ffe9a6', (.03, .20), .5); pal('deep', ['#741c05', '#a93c06', '#dd670b', '#ff9a22'], '#ffb545', (.02, .12), .5)
pal('lick', ['#a83a08', '#e0700e', '#f9a024', '#ffcb56', '#ffe9ae'], '#fff0bc', (.03, .22), .5); pal('ring', ['#862405', '#c44f09', '#f0901a', '#ffd268', '#fff0be'], '#fff2ca', (.02, .30), .6); pal('ruff', ['#4e1404', '#862c06', '#bb4f0a', '#e6871c'], '#ffb447', (.0, .05), .45)
pal('mane', ['#e8790f', '#d06410', '#de8a20', '#f7bb58', '#ffe2a6'], glow=(.0, .06), edge=.45); K.pals['mane'].update(dim=.1, inner=.45); pal('manb', ['#e08a24', '#dc8c2e', '#f3b95e', '#fdddA0', '#fff0ce'], '#fff3d6', (0, .04), .45); pal('beard', ['#f0d3a0', '#efc988', '#e2a044', '#c9741c'], '#ffe0a0', (0, .02), .3); K.pals['manb'].update(dim=.1, inner=.25); K.pals['beard'].update(dim=0., str=.45); pal('ivory', ['#c98a3a', '#eec27a', '#fbe6bd', '#fff6e4'], '#fffaf0', (0, .02), .5); K.pal('whisk', ['#c99a5a', '#fff3dc', '#ffffff']); pal('claw', ['#a8713a', '#4a2412'], '#5a2c12', (0, 0), 0)
for q_, cs_, in_ in (('dawn0', ['#ffc04a', '#f79a22', '#dd7412', '#ee9c30', '#ffdc90'], .85), ('dawn1', ['#ffa62c', '#e87611', '#cb5a0c', '#ea9226', '#ffd27e'], 1.), ('dawn2', ['#ff8f1e', '#d65c0b', '#b64709', '#de7e1a', '#ffc86c'], 1.1), ('dawn3', ['#ff7a14', '#b84207', '#932f06', '#c75e10', '#f9b04c'], 1.)): pal(q_, cs_, '#ffe6a0', (.0, .16), .5); K.pals[q_].update(dim=0., inner=in_)   # light sits at the root of every lock and shines out between the layers
pal('sun', ['#ff9a1c', '#ffb52e', '#ffcb52', '#ffe08a'], '#ffe9a8', (.70, .55), .35); K.pals['sun'].update(dim=0., str=.25); pal('torch', ['#d8650c', '#f79a1c', '#ffc648', '#ffe695'], '#fff2c0', (.10, .85), .5)
def ray(C, w, n, pl, bone, mirror=True, W=((0, .10, .30, .62, .86, 1), (.45, .82, 1., .74, .34, .01)), th=.42, m=9, back=True):
    C = catmull([V(*p) for p in C], m); t = np.linspace(0, 1, m); R = PchipInterpolator(*W)(t) * w; T = unit3(np.gradient(C, axis=0)); n = np.asarray(n, float); n = n if n.ndim > 1 else np.tile(n, (m, 1)); n = unit3(n - T * (n * T).sum(1, keepdims=True)); q = np.cross(T, n); v, sv, xv, f = [], [], [], []; o = 0
    for X, sg in ((np.array([-1, -.52, 0, .52, 1]), 1), (np.array([1, 0, -1.]), -1))[:1 + back]:
        for x in X: z = (1 - abs(x) ** 2.0) if sg > 0 else -.45 * (1 - x * x); v.append(C + q * (R * x)[:, None] + n * (R * th * z)[:, None]); sv.append(t); xv.append(np.full(m, (x + 1) / 2))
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
def hair(a, zr, L_, w, pl, fwd=.16, back=None, sway=.10, split=.24, ks=(.86, .80, .66)):
    """One lock that starts in the skin at angle a round the face, arches forward, then sweeps out, back and (on the cheeks) down."""
    back = np.interp(a, [0, .9, 1.8, 3.15], [.62, .40, .16, .06]) if back is None else back; mid = a < .01 or a > 3.14; r = rad(a); tn = V(np.cos(a), -np.sin(a), 0) * (0 if mid else sway); g = V(0, -.20 * np.sin(a), 0); p, n = K.hit(h(0, -.030, zr), r, .6)
    clump([p - r * .03, p + (r * .30 + V(0, 0, fwd) + tn * .3) * L_, p + (r * .66 + V(0, 0, fwd * .7 - back * .3) + tn + g * .4) * L_, p + (r + V(0, 0, -back) + tn * .6 + g) * L_], w, unit(r * .35 + V(0, 0, 1)), pl, 'head', not mid, split, (.82, .82, .66, .66) if mid else ks, 9, back=False)
line0 = lambda a: np.interp(a, [0, .5, 1.1, 1.7, 2.4, 3.15], [.075, .050, .005, .000, .050, .110])   # the hairline: brow, temple, cheek, jaw, chin
for r, (dz, L_, n_, w, pl_) in enumerate(((0, .13, 13, .025, 'dawn0'), (-.045, .20, 13, .031, 'dawn1'), (-.10, .27, 12, .038, 'dawn2'), (-.16, .33, 12, .044, 'dawn3'), (-.20, .42, 11, .050, 'dawn3'))):
    for i in range(n_ + 1):
        a = (i + .5 * (r % 2)) * np.pi / n_
        if a > 3.15: continue
        ear = 1 - (.66, .60, .10, 0, 0)[r] * np.exp(-((a - .84) / .27) ** 2); hair(a, line0(a) + dz, L_ * ear * J(.09) * np.interp(a, [0, 2.4, 3.15], [1.06, 1., .86]), w, pl_ if a < 2.2 or r < 3 else 'dawn1', sway=.12 * (1 if r % 2 else -.4), ks=(.86, .80, .66) if r < 2 else (.84, .78))
# the sun: a slim corona that shines between the layers of the mane, twelve great rays and twelve small ones
R0, SC = .455, K.hc + V(0, .050, -.085); sun_ = lambda a, r, z=0.: SC + rad(a) * r + V(0, 0, z - .22 * max(0, r - R0) - .05 * np.cos(a))
for i in range(12):
    for o_, k_, w_ in ((0, .0, .0150), (.13, .014, .0105)): a = i * np.pi / 12 + o_; ray([sun_(a + u * .42, R0 + k_ * np.sin(u * 3.1) + .030 * u ** 3) for u in (0, .25, .5, .75, 1)], w_, V(0, 0, 1), 'sun', 'head', W=((0, .2, .55, 1), (.2, .85, 1., .01)), th=.7, m=8)
for i in range(13):
    a = i * np.pi / 12; big = i % 2 == 0; L_ = (.34 if big else .19) * np.interp(a, [0, 1.6, 3.15], [1., .92, .62]); ray([sun_(a, R0 - .012), sun_(a, R0 + L_ * .35), sun_(a, R0 + L_ * .7), sun_(a, R0 + L_)], .036 if big else .024, V(0, .1, 1), 'sun', 'head', 0 < i < 12, W=((0, .10, .30, .65, 1), (1., .74, .52, .26, .01)), th=.30, m=9)
for r, (r0, r1, z0, z1, n_, w, L_) in enumerate(((.20, .56, -.10, -.40, 9, .056, 'deep'), (.21, .47, -.18, -.54, 9, .054, 'great'), (.16, .33, -.26, -.62, 8, .050, 'mane'))):   # behind: three swept rows close the sun against the neck
    for i in range(n_ + 1):
        a = (i + .5 * (r % 2)) * np.pi / n_
        if a > 2.6: continue
        q = lambda t, z: D0 + rad(a) * lerp(r0, r1, t) + V(0, 0, lerp(z0, z1, t) + z); clump([q(0, 0), q(.4, .05), q(.75, .05), q(1, .02) + V(0, -.05, 0) * (a > .3)], w, unit(rad(a) * .8 + V(0, 0, .35)), L_, 'head', a > .01)
for r, (r0, z0, r1, y1, z1, r2, y2, z2, n_, w, L_) in enumerate(((.17, -.12, .27, -.03, -.30, .28, -.18, -.50, 9, .050, 'deep'), (.13, -.17, .20, -.07, -.38, .21, -.27, -.60, 8, .050, 'mane'), (.07, -.20, .12, -.12, -.42, .12, -.36, -.68, 5, .048, 'mane'))):   # nape: the mane falls from the crown onto the neck
    for i in range(n_ + 1):
        a = (i + .5 * (r % 2)) * 2.2 / n_; o = lambda k, y, z: D0 + rad(a) * k + V(0, y, z); clump([o(r0, 0, z0), o(lerp(r0, r1, .6), y1 * .3, lerp(z0, z1, .5)), o(r1, y1, z1), o(r2, y2 * J(.08), z2)], w, unit(rad(a) + V(0, .1, -.25)), L_, 'head', a > .01)
for y, z, d, L_ in ((-.066, -.040, (.95, .10, .02), .26), (-.084, -.050, (.95, -.06, .05), .29), (-.100, -.046, (.90, -.24, .10), .25)): p, n = K.hit(h(.02, y, Z + z), V(1, 0, .1), .3); d = unit(V(*d)); K.hard2([p - n * .004, p + d * L_ * .4 + V(0, .004, 0), p + d * L_ * .75 + V(0, -.004, -.015), p + d * L_ + V(0, -.03, -.05)], [.0024, .0019, .0012, .0002], 'whisk', 'head', n=9, seg=4)
for i, (x, z, L_, w) in enumerate(((0, -.062, .110, .020), (.026, -.072, .120, .019), (.046, -.095, .115, .018), (.013, -.090, .150, .020), (.034, -.115, .150, .019), (.0, -.120, .180, .021), (.050, -.150, .120, .017), (.018, -.150, .175, .020), (.036, -.180, .130, .018))): p, n = K.hit(h(x * .8, -.165, Z - .13), V(x, -.040, z + .135), .3); q = p - n * .012; t = q + V(-q[0] * .55, -.52 * L_, -.26 * L_); ray([q, lerp(q, t, .33) + n * .010, lerp(q, t, .70) + n * .006, t], w, unit(n * V(1, .3, 1) + V(0, 0, .15)), 'beard', 'jaw', x > 0, W=((0, .15, .45, .75, 1), (.6, 1., .86, .48, .01)), m=8)   # the small beard of an old king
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
for i, (y, L_, xs, pl) in enumerate(((1.21, .38, (.035, .10, .18, .26), 'mane'), (1.13, .42, (0, .07, .15, .23), 'mane'), (1.04, .40, (.04, .11, .19, .27), 'mane'), (.94, .36, (0, .07, .15, .22), 'manb'), (.84, .31, (.03, .10, .17), 'manb'), (.76, .25, (0, .06), 'manb'))):   # breast: rows hang like a V and end in a point between the forelegs
    for k, x in enumerate(xs): p, n = K.hit(V(x * .7, y + .42 * x, L * .8), V(x * 1.5, 0, 1), .8); lie(p, n, (x * .12, -1, .10), L_ * J(.12), .040, 'chest', pl, .17, .13, x == 0, .07 * (-1) ** (k + i))
for t, L_ in ((-.10, .20), (.16, .19), (.42, .15)): p, n = K.hit(lerp(f_[1], f_[2], t), V(.35, 0, -1), .3); lie(p, n, (.05, -.9, -.6), L_, .032, 'fbR', 'ivory', .08, .10)   # elbow feathers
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
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; X3 = np.c_[x, y, z]; on = smooth(.66, .60, np.linalg.norm(q, axis=1)) * smooth(-.22, -.12, z) * (y > -.36); c_ = np.tile(X('#ebbd74'), (len(q), 1)); s_ = lambda pts, e_=.006: smooth(e_, -e_, poly(x, y, pts)) * smooth(.05, .12, z); bl = lambda c0, r0, a=1.3, b_=.55: smooth(a, b_, np.linalg.norm((X3 - V(*c0)) / V(*r0), axis=1))
    c_ = mix(c_, X('#dd9c48'), smooth(.14, .25, x + .25 * np.maximum(0, .1 - z)) * .9); c_ = mix(c_, X('#d08a34'), .75 * smooth(.10, .20, y) * smooth(.02, .10, z))   # golden cheeks and crown
    br = s_([(-.01, .016), (.050, .012), (.050, .040), (.040, .078), (.046, .115), (.086, .180), (.120, .250), (.0, .300), (-.01, .30)], .016); c_ = mix(c_, mix(X('#d58f35'), AMB, smooth(.03, .20, y)), br * .85)
    c_ = mix(c_, X('#fdeccb'), bl((.056, -.094, Z - .06), (.104, .076, .135), 1.25, .70)); c_ = mix(c_, X('#fbe2b2'), bl((.140, -.022, .24), (.066, .026, .10))); c_ = mix(c_, X('#f7dda8'), .8 * bl((.120, .098, .25), (.060, .022, .09)))
    c_ = mix(c_, X('#fbe6bd'), bl((0, -.185, Z - .10), (.095, .066, .12)))
    for pts, w0, w1 in (([tip(0), tuple(np.array(tip(0)) + (-.006, -.014, .035)), (.092, -.030, .345), (.094, -.044, .385)], .0095, .001), ([tip(IO), (.222, .046, .13), (.250, .030, .04)], .012, .001)): m, _ = head_lines.setdefault(pts[0], line(pts, w0, w1))(X3); c_ = mix(c_, UMB, m)
    for i, (y0, n_) in enumerate(((-.062, 4), (-.082, 4), (-.102, 3))):
        for j in range(n_): d = np.linalg.norm(np.c_[y - (y0 - .003 * j), (z - (Z - .030 - .026 * j - .010 * (i % 2)))], axis=1); c_ = mix(c_, X('#7a4524'), smooth(.0062, .0040, d) * (x > .070))
    nose = s_([(-.01, .020), (.042, .022), (.076, .006), (.064, -.018), (.032, -.036), (.012, -.050), (-.01, -.052)], .005) * smooth(Z - .060, Z - .040, z); c_ = mix(c_, mix(X('#4c2a20'), X('#8c5e4c'), smooth(-.01, .03, y)), nose); ns = smooth(1.2, .8, np.linalg.norm((X3 - V(.044, -.018, Z + .022)) / V(.020, .013, .030), axis=1)); c_ = mix(c_, INK, ns)
    ph = smooth(.0060, .0025, x) * smooth(-.046, -.052, y) * (y > -.15) * smooth(Z - .10, Z - .06, z); c_ = mix(c_, UMB, ph * .8); lw = lerp(.0022, .0068, smooth(.13, .27, z)); lip = smooth(lw + .0022, lw - .0018, np.abs(P[:, 1] - K.my(P)) / K.H) * smooth(.125, .150, z) * (x < .19); c_ = mix(c_, X('#4a1a10'), lip)
    er = np.linalg.norm((X3 - V(.226, .196, .04)) / V(.062, .076, .07), axis=1); fr = N[:, 2] > .15; c_ = mix(c_, X('#d98a3c'), smooth(1.05, .7, er) * fr); bk_ = smooth(1.75, 1.6, np.linalg.norm((X3 - V(.214, .186, .0)) / V(.064, .078, .06), axis=1)) * smooth(.0, -.25, N[:, 2]) * (y > .17); c_ = mix(c_, UMB, bk_)
    return on, c_, 0.
head_lines = {}
def vein(pts, w, both=False):
    """A beam under the skin: amber blade with a core of light. pts are (z, angle from the top) round the body, or (y, z) on the thigh."""
    C = np.array([K.hit(V(0, .93, a), V(np.sin(np.radians(d)), np.cos(np.radians(d)), 0), .7)[0] if not both else K.hit(V(.02, a, d), V(1, 0, 0), .7)[0] for a, d in catmull([V(*q_, 0) for q_ in pts], 26)[:, :2]]); C = catmull(C, 300); T_ = cKDTree(C)
    def fn(A): d, j = T_.query(A, workers=-1); t = j / 299.; k = w * (np.sin(np.pi * np.clip(.06 + .94 * t, 0, 1) ** .62) ** .8 if both else (1 - t) ** .7); return smooth(.004, -.004, d - k) * (t < .998), smooth(.004, -.004, d - k * .20) * smooth(.95, .45, t) * (k > .004), t
    return fn
VEINS = [vein(*v) for v in (([(.42, 24), (.0, 26), (-.40, 27), (-.86, 30)], .050), ([(.42, 50), (.05, 52), (-.28, 55), (-.60, 60)], .056), ([(.42, 76), (.08, 78), (-.18, 81), (-.42, 84)], .052), ([(.42, 101), (.14, 103), (-.06, 105), (-.26, 107)], .044), ([(.42, 124), (.20, 126), (.04, 127), (-.12, 128)], .032),
    ([(1.12, -.58), (1.04, -.74), (.90, -.85), (.74, -.87)], .040, True), ([(1.02, -.53), (.95, -.65), (.84, -.73), (.70, -.75)], .034, True), ([(.92, -.49), (.86, -.57), (.77, -.63), (.66, -.65)], .026, True))]
def flank(A, N, q, P):
    """The rays of the mane run on as veins of light over back and ribs, and the thigh answers with three crescents, the ring opened up."""
    m = np.zeros(len(A)); co = np.zeros(len(A)); u = np.zeros(len(A))
    for fn in VEINS: a, b_, t = fn(A); k = a > m; u = np.where(k, t, u); m = np.maximum(m, a); co = np.maximum(co, b_ * a)
    return m, mix(mix(X('#d4760f'), X('#e9a63c'), u), X('#ffd56e'), co), .06 + co * .8
def grass(A, N, q, P):
    """The golden savanna grass he walks through: blades that climb each leg from the paw."""
    front = A[:, 2] > 0; J_ = np.where(front[:, None], f_[2], r_[2]); an = np.arctan2(A[:, 0] - J_[:, 0], A[:, 2] - J_[:, 2]); u = an / 6.2832 * 9 + .5; k = np.floor(u); x = np.abs(u - k - .5) * 2; hh = np.where(k % 2 == 0, .50, .34) + .05 * np.sin(k * 2.4 + 1) + .05 * front; y = A[:, 1]; w = 1.25 * np.clip((hh - y) / (hh - .13), 0, 1.2) ** .8
    return np.maximum(smooth(.09, -.09, x - w) * (w > .01), smooth(.17, .12, y)) * (y < .62), mix(X('#a9601c'), X('#e5a544'), smooth(.0, .40, y)), 0.
def tone(A, N, q, P):
    """Living coat: warmer behind the thigh, on elbow and hock, a deeper line down the spine, the tail darkens toward its torch."""
    r = lambda c_, k: np.linalg.norm((A - V(*c_)) / V(*k), axis=1); w = .20 * (noise3(P, 7., 3) - .5); a = np.maximum.reduce([.75 * smooth(1.2, .5, r((.20, .86, -L - .24), (.16, .30, .12)) + w), .8 * smooth(1.2, .4, r(tuple(r_[2]), (.09, .10, .09)) + w), .7 * smooth(1.2, .5, r(tuple(f_[1] + V(0, -.02, -.07)), (.10, .13, .08)) + w), .8 * smooth(.075, .0, A[:, 0]) * smooth(.35, .8, N[:, 1]) * (A[:, 2] > -L - .30), .9 * smooth(-.95, -1.7, A[:, 2])]); return a, X('#cf8a30'), 0.
NL = catmull(K.nk + [K.hc + V(0, 0, -.12)], 40)
def under(A, N, q, P):
    r = lambda c_, k: np.linalg.norm((A - c_) / V(*k), axis=1); m = np.maximum.reduce([smooth(1.03, .97, r(D0 + V(0, .01, -.13), (.33, .32, .21))) * (q[:, 2] < .02), smooth(.02, -.02, cKDTree(NL).query(A, workers=-1)[0] - .33) * (q[:, 2] < .14) * (q[:, 1] < -.205 - .25 * np.maximum(0, q[:, 2] - .05) + .3 * np.maximum(0, .05 - q[:, 2])), smooth(1.05, .95, r(V(0, 1.24, .62), (.42, .42, .36)))]); return m, X('#a04a0e'), 0.
def fsize(P): return np.where(np.linalg.norm(P - K.hc, axis=1) < .60 * K.H, .014, .036) * np.where(P[:, 1] < .45, .8, 1.)
def flow(P, n): hd = np.linalg.norm(P - K.hc, axis=1) < .60 * K.H; o = np.where((P[:, 1] < .62)[:, None], V(0, -1., .1), V(0, -.42, -1.)); return unit3(np.where(hd[:, None], (P - K.h(0, -.02, Z + .05)) * V(1, .8, 1) + V(0, .02, 0), o))
K.coat('#d08c32', '#f0cd8e', '#fdeccb', 'fur', .036, 1.25, tone=.20, gap=.36, sizef=fsize, flow=flow, mouthc='#4a150e', marks=[tone, under, flank, grass, face])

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
K.save(tris=46000)
