"""ICE L2. YETHARON, the King Who Walks Alone.
ONE IDEA: a snow king who walks on two glaciers. One great shaggy giant, chest up and head high; both forearms are clear blue glacier ice, a crown of icicles grows from his brow.
Power: the glacier fists, Glacier Knuckles and Half a Mountain.
ANIMAL: great ape with a snow bear's coat. Knuckle walker, short legs, bare indigo face, long silver beard.
COLOUR: snow white, indigo skin, glacier blue. DIFFERS: the only giant ape; the ice is its own arms.
LOOK (environment, drafts only): A crown and glacier arms, B great crown, C glacier mantle, D glacier horns."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
LOOK = os.environ.get('LOOK', 'A'); ARMS = LOOK in 'AD'
K = Frost('ice_L2'); b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(22); K.shade = (.62, .64, .92)
tn('fur', ['#d3dcfa', '#f4f7ff', '#ffffff'], barbs=.12); tn('furb', ['#bcc8f4', '#e4eaff', '#fafcff'], barbs=.12); tn('silver', ['#aab6e4', '#e6ecff', '#ffffff', '#cfeefb'], barbs=.15); tn('ice', ['#1b63c4', '#2f9fe0', '#86e0f8', '#e8fdff'], glow=(.10, .28), rough=.15); tn('lid', ['#1a173f', '#38367a', '#55529e'])
H = 1.66; hc = V(0, 2.52, .66); K.H, K.hc, K.S, K.L = H, hc, 2.1, .5; h = K.h; K.nb = V(0, 2.20, .22); K.nk = [K.nb, hc]; K.tail = [V(0, .95, -.95), V(0, .85, -1.05)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, 1.00, -.55)); B('spine', 'hips', V(0, 1.42, -.32)); B('chest', 'spine', V(0, 1.86, -.04)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.06, -.14)); B('jaw', 'head', h(0, -.11, .02))
b.ell('hips', V(0, 1.00, -.55), [.44, .38, .42], .12); b.ell('spine', V(0, 1.42, -.30), [.52, .46, .48], .16); b.ell('chest', V(0, 1.90, -.02), [.72, .52, .52], .16); b.ell('chest', V(0, 2.20, -.14), [.50, .34, .40], .2); b.cap('neck', V(0, 2.12, .12), h(0, -.02, -.10), .36, .26, .16)
b.ell('chest', V(.58, 2.06, .02), [.38, .36, .38], .14); b.ell('chest', V(-.58, 2.06, .02), [.38, .36, .38], .14)
SH, EL, WR = V(.80, 2.02, .04), V(1.10, 1.30, .08), V(1.04, .46, .52)
K.limb('f', 'chest', [SH, EL, WR], [.30, .23, .24], None, bulge=(1.25, 1.15), k=.10); K.pair('fc', 'fb', WR)
b.cap('fbR', lerp(EL, WR, .15), lerp(EL, WR, .80), .27, .36 if ARMS else .24, .08); b.ell('fcR', V(1.04, .34, .60), [.30, .24, .28] if ARMS else [.23, .20, .22], .08)
for i in range(4):
    x = .84 + .135 * i; z = .80 - .035 * abs(i - 1.3); b.cap('fcR', V(x, .40, .66), V(x, .24, z), .085, .078, .022); b.cap('fcR', V(x, .24, z), V(x, .075, z - .08), .076, .064, .014)
b.cap('fcR', V(.82, .42, .56), V(.70, .22, .72), .10, .078, .04); b.cap('fcR', V(.70, .22, .72), V(.76, .08, .80), .076, .056, .02)
K.limb('b', 'hips', [(.34, .96, -.52), (.56, .56, -.24), (.52, .15, -.52)], [.31, .23, .17], None, bulge=(1.2, 1.1), k=.10); b.ell('bbR', V(.53, .11, -.34), [.21, .12, .30], .07)
for i in range(4): b.ell('bbR', V(.40 + .09 * i, .07, -.07 - .02 * abs(i - 1.5)), [.052, .055, .075], .02)
e, cc = K._e, K._c
e('head', (0, .065, -.060), (.205, .215, .205), .06); e('head', (.108, -.045, .050), (.095, .115, .115), .07); e('head', (0, -.080, .145), (.128, .092, .105), .05); e('jaw', (0, -.158, .100), (.135, .075, .135), .05)
cc('head', (0, .082, .165), (.105, .082, .140), .046, .044, .04); cc('head', (.105, .082, .140), (.165, .038, .070), .044, .034, .04)      # one heavy brow
cc('head', (0, .040, .175), (0, -.030, .245), .030, .042, .03); e('head', (.034, -.043, .240), (.040, .033, .036), .025); e('head', (0, -.032, .258), (.038, .040, .032), .025)      # broad nose
b.ell('head', h(.030, -.052, .276), V(.020, .015, .022) * H, .010, rot(0, 0, 25), -1)
b.cut('jaw', h(0, -.128, .20), np.array([.100, .0040, .10]) * H, .007, rot(6))
orb(K, (.080, .018, .170), (.28, -.02, .96), .058, ['#0d3a86', '#2a8ae0', '#78e0fb', '#f0fdff'], pupil=.44, lid='lid', tall=1.0, tilt=6, lit=1.5, sink=-.012, hol=.3)
# ================================================================ regions
def segd(P, a, c): u = c - a; t = np.clip(((P - a) @ u) / (u @ u), 0, 1); return np.linalg.norm(P - a - t[:, None] * u, axis=1), t
def ab(P): return np.c_[np.abs(P[:, 0]), P[:, 1:]]
hq = lambda P: (ab(P) - hc) / H
def facer(q): return np.sqrt((q[:, 0] / .168) ** 2 + ((q[:, 1] + .045) / (.170 + .0 * q[:, 1])) ** 2)
def isface(P): q = hq(P); return (q[:, 2] > .02) & (q[:, 2] < .42) & (facer(q) < 1) & (q[:, 1] < .135)
def ishead(P): q = hq(P); return (np.linalg.norm(q - V(0, 0, 0), axis=1) < .34) & (q[:, 2] > -.22)
def forearm(P): d, t = segd(ab(P), EL, WR); d2 = np.linalg.norm(ab(P) - V(1.0, .25, .66), axis=1); return ((d < .50) & (t > .05) & (ab(P)[:, 0] > .62) & (P[:, 1] < 1.34)) | ((d2 < .46) & (ab(P)[:, 0] > .55))
def bone_(P, N):
    A = ab(P); du = segd(A, SH, EL)[0]; df = segd(A, EL, WR)[0]
    return np.select([ishead(P), (df < .40) & (A[:, 1] < .50), (df < .40) & (A[:, 0] > .70), (du < .38) & (A[:, 0] > .72), (A[:, 1] < .50) & (A[:, 2] < .1), (A[:, 1] < .92) & (A[:, 0] > .2) & (A[:, 2] < .1), A[:, 2] < -.45, A[:, 2] < -.22], ['head', 'fcR', 'fbR', 'faR', 'bbR', 'baR', 'hips', 'spine'], 'chest')
# ================================================================ the coat: soft white fur in long smooth falls
def keep(P, N): return ~ishead(P) & (P[:, 1] > .24) & ~(forearm(P) if ARMS else (segd(ab(P), EL, WR)[1] > .93) & (ab(P)[:, 0] > .65) & (P[:, 1] < .50))
def flow(P, N): A = ab(P); du = segd(A, SH, EL)[0]; return np.where(((du < .40) & (A[:, 0] > .72))[:, None], unit(EL - SH) * V(1, 1, 1) * np.sign(P[:, :1] + 1e-6) ** np.array([1, 0, 0]), V(0, -1, -.22))
length = lambda P, N: np.clip(.16 + .22 * smooth(1.0, 2.1, P[:, 1]) + .10 * (noise3(ab(P), 3., 2) - .5), .06, np.maximum(P[:, 1] - .08, .08))
pelt(K, (0, .2, -1.2), (1.6, 2.9, .9), keep, flow, length, lambda P, N: length(P, N) * .31, bone_, lambda P, N: np.where(noise3(ab(P) * V(2, .6, 2), 4., 2) > .56, 'furb', 'fur'), lift=.07, width=.19, sag=.10, n0=240000, m=3, sway=.10)
def hkeep(P, N): q = hq(P); return ishead(P) & ~isface(P) & (q[:, 1] > -.20) & ~((q[:, 2] > .20))
def hflow(P, N): q = hq(P); o = q * V(1, 1, 0); o = o / (np.linalg.norm(o, axis=1, keepdims=True) + 1e-9); return o * V(1, .6, 1) * np.sign(P[:, :1] + 1e-6) ** np.array([1, 0, 0]) + V(0, -.35, -1.0)
hlen = lambda P, N: lerp(.085, .24, smooth(.10, -.14, hq(P)[:, 2]))
pelt(K, (0, 1.9, 0), (.60, 3.1, 1.15), hkeep, hflow, hlen, lambda P, N: hlen(P, N) * .25, lambda P, N: np.full(len(P), 'head'), lambda P, N: np.full(len(P), 'fur'), lift=.12, width=.17, sag=.05, n0=200000, m=3, name='head')
# ================================================================ beard, moustache, ruff: a few big soft locks of silver
def lock(pts, w, pal, bone, flat=.45, up=V(0, .1, 1), mirror=False, seg=6, n=14):
    C = line(pts, n); K.rope(C, [w * .55, w, w * .92, w * .55, .002], pal, bone, seg=seg, up=up, flat=flat, mirror=mirror)
for row, (ny_, y0, z0, L_, w_) in enumerate(((9, -.150, .165, .74, .066), (8, -.185, .110, 1.10, .068))):
    for i in range(ny_):
        u = lerp(-1, 1, i / (ny_ - 1.)); l = L_ * (1 - .42 * abs(u) ** 1.5) * rg.uniform(.90, 1.10); p = h(.130 * u, y0 + .03 * u * u, z0 - .10 * u * u); s = 1 if i % 2 else -1
        lock([p, p + V(u * .09 + .03 * s, -l * .30, .15), p + V(u * .13 - .03 * s, -l * .65, .15), p + V(u * .13 + .05 * s, -l, .08)], w_, 'silver', 'jaw', up=V(u * .6, .2, 1))
for s in (1, -1):      # moustache: two sweeps that run into the beard
    for j in range(2 if s else 1):
        p = h(s * .012, -.078 - .006 * j, .268 - .012 * j); lock([p, p + V(s * (.13 + .02 * j), -.03 - .03 * j, .0), p + V(s * (.23 + .02 * j), -.16 - .07 * j, -.04), p + V(s * (.24 + .02 * j), -.30 - .12 * j, -.02)], .032, 'silver', 'jaw', n=12)
for i in range(11):      # brows: white tufts that sweep out over the temples
    s = 1 if i < 6 else -1; j = i % 6; p = h(s * (.030 + .026 * j), .128 - .004 * j, .165 - .016 * j)
    lock([p, p + V(s * .08, .045, -.02), p + V(s * .17, .045 + .008 * j, -.12), p + V(s * .24, .02, -.22)], .040, 'fur', 'head', flat=.4, up=V(0, 1, .5), n=10, seg=5)
for k, (cnt, y_, rad_, L_, w_) in enumerate(((13, 2.34, .50, .55, .095), (15, 2.14, .66, .62, .11))):      # the ruff: a collar of soft locks round head and shoulders
    for i in range(cnt):
        a = lerp(.85, TAU - .85, (i + .5 * k) / (cnt - 1 + .5)); n = V(np.sin(a), 0, np.cos(a)); p = V(0, y_ - .06 * abs(np.cos(a)), .16 - .1 * k) + n * V(rad_, 0, rad_ * .62); p, _ = K.snug(p); p = p[0]
        lock([p - n * .03, p + n * .12 + V(0, -.08, -.02), p + n * .17 + V(0, -L_ * .60, -.05), p + n * .12 + V(0, -L_, -.08)], w_, 'fur' if k else 'furb', 'chest', up=n)
# ================================================================ ice: the crown, the glacier arms, and the look's own shape
def cry(p, d, L_, r, bone, mirror=False, tw=0., sides=6): K.crystal(np.asarray(p, float), unit(V(*d)), L_, r, 'ice', bone, mirror=mirror, sides=sides, twist=tw)
big = 1.9 if LOOK == 'B' else 1.
cry(h(0, .235, .070), (0, 1, .06), .46 * big, .072, 'head', sides=6)
for i, (x, l, r) in enumerate(((.068, .34, .056), (.128, .40, .052), (.178, .24, .042))):
    cry(h(x, .232 - .5 * x * x * 4, .06 - .5 * x), (x * 2.4 * big, 1, -.12), l * big, r * (1 + .25 * (big - 1)), 'head', mirror=True, tw=i)
for x, z in ((.035, .125), (.100, .100), (.158, .055), (.20, -.01)): cry(h(x, .175 - .25 * x, z), (x * 2, 1, .2), .13, .030, 'head', mirror=True, tw=x * 9)
if ARMS:
    ax = unit(EL - WR); s1 = unit(np.cross(ax, V(0, 0, 1))); s1 = s1 * np.sign(s1[0]); s2 = np.cross(ax, s1); s2 = s2 * np.sign(s2[2])      # s1 outward, s2 forward
    for i, (a, t, l, r) in enumerate(((0, .02, 1.02, .150), (55, .12, .70, .120), (-55, .08, .92, .140), (110, .16, .62, .115), (-105, .14, .80, .125), (-155, .06, 1.00, .135), (160, .20, .60, .110), (25, .34, .66, .100), (-28, .30, .78, .105), (-135, .38, .66, .095), (80, .02, .52, .105), (-80, .02, .56, .110))):
        o = s1 * np.cos(rad(a)) + s2 * np.sin(rad(a)); rr = lerp(.27, .19, t); p = lerp(WR, EL, t) + o * rr; d = ax + o * (.16 + .20 * (np.cos(rad(a)) > -.2 and np.sin(rad(a)) < .3))
        cry(p, d, l, r, 'fbR', mirror=True, tw=i * .7, sides=5)
    for i in range(4): x = .84 + .135 * i; cry(V(x, .40, .76), (.1 * (i - 1.5), 1, .5), .13 - .02 * abs(i - 1.5), .038, 'fcR', mirror=True, tw=i)
if LOOK == 'C':      # a mantle of glacier: one range of great blades from shoulder to shoulder
    for i, (x, y, z, dx, l, r) in enumerate(((0, 2.40, -.34, 0, 1.15, .24), (.34, 2.34, -.26, .45, .90, .20), (.62, 2.24, -.14, .95, .72, .17), (.82, 2.08, -.04, 1.5, .48, .13), (.18, 2.10, -.52, .2, .70, .17))):
        cry(V(x, y, z), (dx, 1, -.45), l, r, 'chest', mirror=x > 0, tw=i)
if LOOK == 'D':      # two great horns of glacier ice that curl out from the temples
    for s in (1, -1):
        C = line([h(s * .15, .13, -.02), h(s * .34, .22, -.08), h(s * .48, .13, -.10), h(s * .52, -.02, -.02), h(s * .47, -.07, .09)], 22); K.rope(C, np.array([.085, .082, .062, .038, .003]) * H, 'ice', 'head', seg=9, up=V(0, 0, 1), mirror=False)
# ================================================================ paint
def mix3(n, c): return np.broadcast_to(hexc(c), (n, 3))
def skin(A, N, q, P):
    f = facer(hq(P)); a = smooth(1.16, .98, f + .10 * (noise3(P, 14., 2) - .5)) * (hq(P)[:, 2] > 0) * ishead(P)
    qq = hq(P); c = mix(mix3(len(P), '#5f5cb4'), hexc('#8a88d4'), smooth(.45, .75, noise3(P, 5., 3))); c = mix(c, hexc('#b4b6ee'), smooth(1.2, .5, np.linalg.norm((qq - V(0, -.09, .24)) / V(.12, .09, .12), axis=1)))
    fold = np.abs(np.sin(62 * (qq[:, 1] - .55 * qq[:, 0] ** 2) + 4 * noise3(P, 7., 2))); c = c * (1 - .26 * smooth(.45, .0, fold) * smooth(.04, .10, np.abs(qq[:, 1] + .04)))[:, None]; c = mix(c, hexc('#b9bcf2'), .7 * smooth(.040, .012, np.abs(qq[:, 1] - .088 + .5 * np.abs(qq[:, 0]) ** 2)) * smooth(.15, .10, np.abs(qq[:, 0]))); c = c * (1 - .45 * smooth(.030, .008, np.abs(qq[:, 1] - .052 + .5 * np.abs(qq[:, 0]) ** 2)) * smooth(.15, .10, np.abs(qq[:, 0])))[:, None]
    return a, c, .0
def socket(A, N, q, P): d = np.linalg.norm((hq(P) - V(.080, .018, .168)) * V(1, 1.25, .8), axis=1); return smooth(.085, .062, d), '#2e2a74', .0
def nosepad(A, N, q, P): return smooth(1.25, .85, np.linalg.norm((hq(P) - V(0, -.040, .268)) / V(.070, .048, .048), axis=1)), '#35318a', .0
def hands(A, N, q, P):
    a = (segd(ab(P), EL, WR)[1] > .90) & (ab(P)[:, 0] > .6) & (P[:, 1] < .60); b_ = (P[:, 1] < .20) & (P[:, 2] > -.40); return np.maximum(a, b_).astype(float), mix(mix3(len(P), '#343284'), hexc('#6b6ac0'), smooth(.45, .75, noise3(P, 8., 3))), .0
def icemask(P, N): return smooth(.0, .09, (1.30 + .16 * (noise3(P, 8., 2) - .5) + .12 * (noise3(P, 2.5, 2) - .5)) - P[:, 1]) * forearm(P)
def glacier(A, N, q, P):
    y = P[:, 1]; w = noise3(P, 2.4, 3); k = np.clip(y / 1.25 + .55 * (w - .5) + .25 * np.clip(N[:, 1], -1, 1), 0, 1); c = ramp(['#14388f', '#1b63c4', '#2f9fe0', '#78d6f4', '#d8fbff'], k)
    l, r, _ = cracks(P, .24, 2, .45, .045); c = c * (.80 + .42 * r)[:, None]; c = mix(c, hexc('#c8f6ff'), .55 * l)
    c = mix(c, hexc('#f4f8ff'), smooth(.45, .9, N[:, 1]) * smooth(.45, .70, noise3(P, 5., 3)) * smooth(.35, .7, P[:, 1]))
    return icemask(P, N), c, .16
K.coat('#eef2ff', '#dde5ff', '#c3cdf6', 'fur', .05, .5, tone=.08, gap=.18, nose='#1c1a48', mouthc='#120f30', marks=[skin, socket, nosepad, hands] + ([glacier] if ARMS else []))
sk0 = K._skin
def sk(P, N):
    c, hm, ro, em = sk0(P, N)
    if ARMS: m = icemask(P, N); ro = lerp(ro, .16, m); l, r, _ = cracks(P, .24, 2, .45, .045); hm = hm * (1 - m) + m * (.030 * (r - .5) - .012 * l)
    return c, hm, ro, em
K._skin = sk
K.nz = .5; K.pose = dict(head=[.05, .22, .03], faL=[-.14, 0, 0], fbL=[-.05, 0, 0], faR=[.05, 0, .02]); K.extra = dict(lid='#55529e'); K.joint = .12
from wonder import wonder
wonder(K, trace='frost', power='ice', reach=.45)
from solid import solid; solid(K)
from fairykit import follow; follow(K)      # feathers, fur and scales bend with the skin
K.save(res=.0120, tris=16000)
