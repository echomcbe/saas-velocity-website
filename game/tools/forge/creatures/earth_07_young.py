"""The two young stages of RATELGAR (earth_07), made with its own tools. AGE=1: Ratelit. AGE=2: Ratelump.
The mark that grows up: the white cloak that turns to falling stone. On the pup it is a cap of white fluff pulled down to the eyes, and ONE chip of chalk hangs over it and has not landed yet.
On the second one the cloak reaches the hips and has begun to break into slabs that stand up behind the shoulders like a cowlick. In the grown one it is a wave.
With it grow the fists: bare soft paws, then lumps of wet clay that dry at bad angles, then baked rock."""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d, os.path.join(_d, '..')]
from earth_a_kit import *
from earth_a_kit import _locks
_s = open(os.path.join(_d, 'earth_07.py')).read(); AGE = int(os.environ.get('AGE', 1)); one = AGE == 1; by = lambda a, c: a if one else c
def run(a, b, *ch):
    """A piece of the grown one's file (from the text a up to the text b), with a few words changed."""
    i = _s.index(a); c = _s[i:_s.index(b, i)]
    for p, q in ch: assert p in c, 'not found: ' + p; c = c.replace(p, q)
    exec(compile('\n' * _s[:i].count('\n') + c, 'earth_07.py', 'exec'), globals())
K = Rock(f'earth_07_s{AGE}'); K.shade = (.50, .44, .66); b = K.b; B = b.bone
eyes_with(iris=(.0, by(.0, -.04), by(.80, .74)), pupil=by((.46, .52), (.38, .48)), edge=.08)
# ================================================================ body. The pup: a ball on four short posts, all head. The second one: arms too long, fists too heavy, the rest not there yet
H = by(.64, .60); K.S, K.L, K.H = by((.40, .22, H), (.52, .40, H)); K.hc = hc = by(V(0, .500, .330), V(0, .720, .560)); h = K.h; K.nb = by(V(0, .42, .16), V(0, .62, .33)); K.nk = [K.nb]
T = K.tail = by([V(0, .34, -.36), V(0, .36, -.44), V(0, .41, -.50), V(0, .47, -.53)], [V(0, .44, -.46), V(0, .43, -.58), V(0, .46, -.69), V(0, .53, -.78)])
B('root', None, [0, 0, 0]); B('hips', 'root', by([0, .31, -.17], [0, .45, -.28])); B('spine', 'hips', by([0, .33, -.03], [0, .50, -.05])); B('chest', 'spine', by([0, .34, .08], [0, .55, .14])); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.05, -.20)); B('jaw', 'head', h(0, -.10, .02)); p = 'hips'
for i in range(3): p = B(f'tail{i}', p, T[i])
if one: b.ell('chest', [0, .335, .09], [.190, .175, .165], .09); b.ell('spine', [0, .320, -.03], [.205, .185, .190], .10); b.ell('hips', [0, .310, -.180], [.210, .185, .190], .10); b.cap('neck', [0, .38, .13], h(0, -.04, -.10), .165, .150, .10); b.chain(['tail0', 'tail1', 'tail2'], T, [.070, .058, .042, .016], .05)
else: b.ell('chest', [0, .540, .150], [.215, .190, .200], .10); b.ell('spine', [0, .490, -.06], [.180, .155, .230], .12); b.ell('hips', [0, .450, -.290], [.185, .170, .180], .10); b.cap('neck', [0, .600, .22], h(0, -.02, -.10), .160, .140, .10); b.chain(['tail0', 'tail1', 'tail2'], T, [.066, .054, .040, .014], .05)
A_ = by([V(.135, .300, .130), V(.165, .190, .110), V(.160, .105, .150), V(.160, .045, .170)], [V(.180, .540, .190), V(.330, .350, .120), V(.310, .175, .290), V(.310, .090, .340)]); R_ = by([V(.130, .280, -.200), V(.170, .170, -.150), V(.160, .090, -.235), V(.160, .042, -.205)], [V(.130, .440, -.300), V(.200, .270, -.190), V(.180, .120, -.340), V(.185, .055, -.300)])
for n, P, par in (('f', A_, 'chest'), ('b', R_, 'hips')): K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2])
for n, P, q in (('f', A_, by((.092, .070, .058, .050), (.100, .076, .070, .058))), ('b', R_, by((.105, .072, .058, .048), (.112, .074, .052, .044)))): b.cap(n + 'aR', P[0], P[1], q[0], q[1], .06); b.cap(n + 'bR', P[1], P[2], q[1] * .95, q[2], .04); b.cap(n + 'cR', P[2], P[3], q[2], q[3], .03); K.paw(n + 'cR', P[3], by(.92, 1.75 if n == 'f' else 1.3), 4)
FC = A_[3]; CLW = []; SW = []
# ================================================================ the head of the grown one, younger: shorter muzzle, rounder skull, larger and rounder eyes
run('K.bear(ml=.62', 'K.freeze(); ED', *by([('ml=.62, mw=1.02, cheek=1.15, brow=1.35', 'ml=.40, mw=.94, cheek=1.22, brow=.55'), ('(0, .060, .16), (0, .000, .29), .050, .044', '(0, .040, .14), (0, .000, .24), .046, .040'), ('(.056, -.076, .25)', '(.052, -.072, .205)'), ('(.060, .042, .036)', '(.052, .038, .034)')], [('ml=.62, mw=1.02, cheek=1.15, brow=1.35', 'ml=.54, mw=.98, cheek=1.05, brow=1.0'), ('(.056, -.076, .25)', '(.054, -.074, .232)')]))
run('K.freeze(); ED', "K.pal('chalk'", *by([('h(.10, .042, .05)', 'h(.10, .030, .05)'), ('V(.120, .090, .030)', 'V(.128, .112, .026)'), ('V(.094, .074, .060)', 'V(.106, .096, .060)'), ("[(-1.04, -.40), (-.52, .02), (.02, .26), (.62, .46), (1.12, .54), (1.00, -.02), (.54, -.52), (-.10, -.66), (-.72, -.58)]", "[(-1.00, -.34), (-.62, .10), (-.02, .36), (.58, .52), (1.00, .36), (.94, -.20), (.50, -.70), (-.12, -.84), (-.72, -.62)]"), ('size=.112', 'size=.124'), ('lid=.026', 'lid=.022'), ('tilt=3', 'tilt=7')], [("[(-1.04, -.40), (-.52, .02), (.02, .26), (.62, .46), (1.12, .54), (1.00, -.02), (.54, -.52), (-.10, -.66), (-.72, -.58)]", "[(-1.02, -.30), (-.58, .18), (.0, .42), (.60, .56), (1.06, .46), (.98, -.10), (.52, -.62), (-.12, -.76), (-.72, -.60)]"), ('V(.120, .090, .030)', 'V(.122, .100, .028)'), ('V(.094, .074, .060)', 'V(.098, .084, .060)'), ('size=.112', 'size=.116')]))
CAV = by(V(0, 2, 0), V(0, .95, .10)); PR = np.array([(0, .50, -.38), (0, .62, -.50), (0, .78, -.56), (0, .94, -.50), (0, 1.04, -.36), (0, 1.07, -.22)], float); PC = catmull(PR, 200); HW = PchipInterpolator([0, .3, .7, 1.], [.13, .21, .22, .10])
run("K.pal('chalk'", 'CAV = V('); run('def hollow', 'clay = stone(', ('* .30', by('* .08', '* .16')), ('e + q * (lt * .95)', 'e + q * (lt * .38)'), ('smooth(.62, .05, t)', 'smooth(.50, .05, t)')); clay = stone(TC, 6., .6, .55, .65, rim='#ffd9ae', seed=4)
wet = stone(['#4a1c26', '#8a3a30', '#b85a3c', '#dc8a5c'], 5., .5, .50, .25, rim='#c87050', rough=.42, seed=5)
run('def coat(A', 'wd = unit(A_[3]', ('(A[:, 1] > .42)', by('(A[:, 1] > .36)', '(A[:, 1] > .50)')), ('(A[:, 0] < .30)', '(A[:, 0] < .24)'))
run('eo = V(*EO)', 'for a, L_, r_, up in ((27', ('cap, seam,', 'cap,'), ('smooth(.046, .036, A[:, 1])', 'smooth(.026, .018, A[:, 1])'), ('smooth(.24, .20,', 'smooth(.14, .11,'), ('K.claw(1.9)', by('K.claw(.62)', 'K.claw(1.45)')))
for a, L_, r_, up in by(((22, .034, .0125, True), (13, .024, .0095, False)), ((26, .062, .0165, True), (46, .026, .0110, True), (15, .044, .0135, False))): fang(a, L_, r_, up)
# ================================================================ fur
run('def mantle(P', '_locks()(K, (0, .30', *by([('P[:, 2] > .50', 'P[:, 2] > .22'), ('P[:, 2] < .38', 'P[:, 2] < .10'), ('(P[:, 2] - .38) / .12', '(P[:, 2] - .10) / .12'), ('smooth(.30, .10, P[:, 1] - .30)', 'smooth(-.05, -.30, P[:, 2])'), ('P[:, 1] > .36, m', 'P[:, 1] > .30, m'), ('& (P[:, 1] > .36)', '& (P[:, 1] > .24)'), ('lerp(.082, .024', 'lerp(.074, .026'), ('/ (.166 * H)', '/ (.172 * H)'), ('< 0, .100, .076)', '< 0, .122, .100)'), ('[-.06, .02, .105, .125, .19, .30]', '[-.10, -.02, .070, .100, .17, .30]'), ('(e < 1.30)', '(e < 1.06)')], [('P[:, 2] > .50', 'P[:, 2] > .40'), ('P[:, 2] < .38', 'P[:, 2] < .26'), ('(P[:, 2] - .38) / .12', '(P[:, 2] - .26) / .14'), ('P[:, 1] - .30)', 'P[:, 1] - .38)'), ('P[:, 1] > .36, m', 'P[:, 1] > .44, m'), ('& (P[:, 1] > .36)', '& (P[:, 1] > .44)'), ('< 0, .100, .076)', '< 0, .108, .090)'), ('[-.06, .02, .105, .125, .19, .30]', '[-.12, -.04, .085, .110, .18, .30]'), ('(e < 1.30)', '(e < 1.10)')]))
zh = hc[2] - by(.16, .15)      # where the head ends and the coat begins
_locks()(K, (0, hc[1] - .42, zh - .06), (.36, hc[1] + .40, hc[2] + .36), lambda P, N: headfur(P, N) & (P[:, 2] > zh), hflow, lambda P, N: hlen(P, N) * (1 - .55 * smooth(.16, .08, np.linalg.norm((np.c_[np.abs(P[:, 0]), P[:, 1:]] - h(.205, .085, -.045)) / H, axis=1))), lambda P, N: lerp(.0170, .0082, smooth(-.10, .28, (P[:, 2] - hc[2]) / H)), lambda P, N: np.where((K.nearbone(P) == 'neck') & (P[:, 2] > zh + .02), 'head', K.nearbone(P)), hpal, lift=by(.14, .10), width=.14, m=4, seed=5, name='head fur')
legs = lambda P: (np.linalg.norm(P - FC, axis=1) > by(.058, .10)) & (np.linalg.norm(P - R_[3], axis=1) > by(.055, .080))
K.pelt((0, .02, T[-1][2] - .02), (.45, hc[1] + .1, zh + .06), lambda P, N: legs(P) & (P[:, 2] < zh + .03) & (P[:, 1] > by(.05, .08)) & (by(9, 1) * (np.hypot(P[:, 0] * by(1, 1), 0) + 0) >= 0), lambda P, N: np.where((mantle(P, N) > 0)[:, None], np.c_[N[:, 0] * .5, -.25 - .4 * np.abs(N[:, 0]), np.full(len(P), -1.)], np.tile(V(0, -.72, -.70), (len(P), 1))), lambda P, N: by(.064, .070) * (1 + .5 * (mantle(P, N) > 0)) * np.where(legs(P) & (P[:, 1] < by(.16, .26)), .72, 1.), by(.0205, .0235), lambda P, N: np.where(mantle(P, N) + .8 * (h1(P, 6) - .5) > .35, 'chalk', np.where(mantle(P, N) + .8 * (h1(P, 6) - .5) > .0, 'ash', np.where((P[:, 2] < T[-2][2] + .02) & (h1(P, 7) > .4), 'ash', 'fur'))), lift=by(.20, .15), width=.15, m=4, seed=8, name='coat')
# ================================================================ stone
B('veil0', 'chest' if one else 'hips', by(V(0, .90, .18), PR[0]))
if one:      # one chip of the landslide has found it. It hangs over the cap and waits
    B('orb0', 'head', V(.03, hc[1] + .270, hc[2] - .10)); K.chunk((.03, hc[1] + .270, hc[2] - .10), .046, chalk, 'orb0', seed=3, sq=(1.15, .8, 1.), n=9); B('orb1', 'orb0', V(-.065, hc[1] + .235, hc[2] - .16)); K.chunk((-.065, hc[1] + .235, hc[2] - .16), .017, chalk, 'orb1', seed=5, n=8)
else:
    B('veil1', 'veil0', PC[110]); WS = .8; run('def wave(u, v):', 'WS = 1.', ('(v ** 2) * w / .4', '(v ** 2) * w / .3'), ('.03 * np.sin(v * 3 + u * 5), .05 *', '.02 * np.sin(v * 3 + u * 5), .03 *'))
    vb = lambda p: 'veil0' if np.argmin(np.linalg.norm(PC - p * V(0, 1, 1), axis=1)) < 110 else 'veil1'
    P, N, r, _ = K.onsurf(wave, lambda u, v: .150 - .03 * h01(np.round(u * 5) + 9 * np.round(v * 2), 2) - .03 * np.abs(v) - .035 * smooth(.6, 1., u), seed=5, out=CAV)
    K.mosaic(P, N, r, chalk, vb, thick=.056, gap=.020, bevel=.20, tilt=.30, sink=.004, mirror=False, proj=False, half=False, lift=.001, most=.95, seed=2); K.mosaic(P, -N, r, chalk, vb, thick=.040, gap=.016, bevel=.30, tilt=.40, sink=.004, mirror=False, proj=False, half=False, most=.98, seed=7)
    for i, v_ in enumerate((-.7, -.2, .35, .8)): q = wave(np.array([.97]), np.array([v_]))[0]; K.shard(q, V(v_ * .3, .75 - .2 * i % .5, .55), .12 + .03 * np.sin(i * 2.), .034, chalk, 'veil1', sides=5, seed=i, flat=.7)
    for i, (c, r_) in enumerate((((.20, 1.16, -.06), .030), ((-.16, 1.12, -.02), .022))): B(f'orb{i}', 'veil1', c); K.chunk(c, r_, chalk, f'orb{i}', seed=i, n=9)
    # wet clay on the fists: lumps that dried at bad angles, one of them sliding off
    for i, (o, r_, sq, bn_) in enumerate((((.010, .052, .020), .070, (1.15, .62, 1.05), 'fcR'), ((-.060, .030, -.010), .046, (.8, 1.1, 1.), 'fcR'), ((.066, .028, .030), .044, (.9, 1.1, .9), 'fcR'), ((.020, .110, -.045), .048, (1.1, .8, 1.), 'fcR'), ((-.030, .150, -.055), .030, (1., 1., .8), 'fbR'), ((.050, .165, -.070), .026, (.9, 1.2, 1.), 'fbR'))): K.chunk(FC + V(*o) * V(1.25, 1.3, 1.15), r_ * 1.5, wet, bn_, 70 + i, sq, 11, rot(20 * np.sin(i * 2), i * 50, 24 * np.cos(i * 3)), True)
    for i, (o, L_) in enumerate((((.092, .020, .060), .060), ((-.085, .020, .030), .046))): K.hard2([FC + V(*o) + V(0, .03, 0), FC + V(*o), FC + V(*o) - V(0, L_, 0)], [.026, .017, .013], 'wetc', 'fcR', True, n=10, seg=8) if K.pal('wetc', ['#4a1c26', '#a04a36', '#dc8a5c'], rough=.4) is None else None
# ================================================================ pose
D = np.radians
if one: K.pose = {'hips': [D(-8), 0, 0], 'spine': [D(6), D(4), 0], 'chest': [D(8), D(6), D(3)], 'neck': [D(-4), D(6), 0], 'head': [D(2), D(10), D(12)], 'jaw': [.12, 0, 0], 'tail0': [D(24), D(8), 0], 'tail1': [D(14), D(10), 0]}; K.reach(['faR', 'fbR', 'fcR'], FC + V(.03, -.045, .05), (.4, 0, .5), (0, 8, 0)); K.reach(['faL', 'fbL', 'fcL'], (FC + V(-.01, .07, .09)) * V(-1, 1, 1), (-.4, 0, .5), (-35, 0, 0))
else: K.pose = {'spine': [D(-6), D(4), 0], 'chest': [D(-8), D(12), D(4)], 'neck': [D(4), D(4), 0], 'head': [D(6), D(8), D(-7)], 'jaw': [.14, 0, 0], 'tail0': [D(14), D(-12), 0], 'tail1': [D(10), D(-14), 0]}; K.reach(['faR', 'fbR', 'fcR'], FC - V(-.02, .080, -.02), (.40, 0, .5), (0, 10, 0)); K.reach(['faL', 'fbL', 'fcL'], (FC + V(-.02, .34, .22)) * V(-1, 1, 1), (-.4, .5, .8), (-50, 10, -14))
from wonder import wonder
wonder(K, trace='dust', flow=[], power=by('orb0', 'fcR'), reach=by(.12, .22))
from solid import solid; solid(K)
