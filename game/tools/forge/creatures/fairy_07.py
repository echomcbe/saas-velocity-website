"""FAIRY 7. SELKARINE, the Pearl Diver of the Cliffs. Size 2.8 m.
IDEA: a leopard seal that rises upright out of the dark and wears the whole night sea as a coat: harbour lights shine in the lining, the hem breaks on the ground as real waves with claws of foam, and over the long nose hovers the moon, which came along as a pearl.
STORY: hide the coat and the sea must stay with you. Nobody has dared to for a hundred years.
SKULL: long, flat, almost a reptile, a mouth far too long, small nostrils on top, round black eyes. OUTLINE: a dark S between two hanging sleeves of water, a crown of shell thorns. COLOUR: ink, black green, cold silver; warm only the harbour windows and the moon."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from fairykit import borrow
from fairykit2 import *
from eyes import alive
GLOW = '#9fe8e0'; PI = np.pi; rad = np.radians
borrow(globals(), 'sky_03', 'along', 'Plume')
class Selkie(Plume):
    def _skin(s, P, N): return Beast._skin(s, P, N)
    def _pal(s, p, t, x, P, N, wob=0.):
        n = len(t)
        if p.get('moon'):   # a pearl that is the moon: soft seas, a layer of nacre, light from inside
            d = unit3(P - MOON); w = noise3(d + 3, 1.6, 4); f = noise3(d + 9, 7., 3) - .5; sea = smooth(.50, .62, w + .10 * f); ir = (.9 * d[:, 1] + .5 * d[:, 0] + .7 * w) % 1; c = mix(np.tile(hexc('#fff0cf'), (n, 1)), ramp(['#ffd9c8', '#dfe6ff', '#d2f6ea', '#fff0cf', '#ffd9c8'], ir), .55); c = mix(c, hexc('#93a0b4'), sea * .62); return c, .003 * f - .004 * sea, np.full(n, .38), c * (.62 - .34 * sea)[:, None]
        if p.get('thorn'):  # shell: black outside, nacre towards the point, ribs of growth
            w = noise3(P, 9., 3) - .5; r = np.abs(((t * 13 + .5 * w) % 1) - .5) * 2; ir = (1.6 * t + .5 * N[:, 1] + .4 * N[:, 0] + .8 * w) % 1; c = mix(ramp(['#141a2c', '#27304a', '#5c7088', '#c9dce0'], t ** 1.2), ramp(['#6fd0c4', '#7f8fe0', '#c58ad0', '#e0c890', '#6fd0c4'], ir), smooth(.15, .7, t) * .50); return c * (1 - .28 * smooth(.6, 1., r))[:, None], .003 * (1 - r ** 3), np.full(n, .42), c * (.04 + .10 * t)[:, None]
        return Beast._pal(s, p, t, x, P, N, wob)
K = Selkie('fairy_07'); b = K.b; B = b.bone; H = .74; K.alive = .06; K.shade = (.55, .70, .86)
for q in ('moon', 'thorn'): K.pal(q, ['#ffffff']); K.pals[q][q] = 1
HC = V(0, 2.16, .24); K.H, K.hc, K.S, K.L = H, HC, 1.3, .4
# ================================================================ the body: one long S from the hind flippers to the skull
PT = catmull([V(0, .20, -1.12), V(0, .16, -.74), V(0, .25, -.34), V(0, .58, -.04), V(0, 1.02, .09), V(0, 1.44, .02), V(0, 1.80, -.08), V(0, 2.06, .00), HC + V(0, -.01, -.05)], 34); RT = pch(np.linspace(0, 1, 9), [.060, .125, .215, .300, .335, .275, .185, .155, .140])(np.linspace(0, 1, 34))
JT = dict(tail2=V(0, .19, -1.00), tail1=V(0, .16, -.66), tail0=V(0, .28, -.30), hips=V(0, .50, -.10), spine=V(0, .90, .08), chest=V(0, 1.34, .05), neck=V(0, 1.72, -.06), head=HC + V(0, -.02, -.10))
B('root', None, [0, 0, 0]); [B(q, p, JT[q]) for q, p in (('hips', 'root'), ('spine', 'hips'), ('chest', 'spine'), ('neck', 'chest'), ('head', 'neck'), ('tail0', 'hips'), ('tail1', 'tail0'), ('tail2', 'tail1'))]; B('jaw', 'head', HC + V(0, -.07, .02))
o_ = ['tail2', 'tail1', 'tail0', 'hips', 'spine', 'chest', 'neck']; cut_ = [np.linalg.norm(PT - JT[q], axis=1).argmin() for q in o_]
for i in range(33): q = 'tail2'; q = [z for z, c in zip(o_, [0] + cut_[:2] + cut_[3:6] + [cut_[6]]) if i >= c][-1]; b.cap(q, PT[i], PT[i + 1], RT[i], RT[i + 1], .05)
b.ell('chest', [0, 1.28, .14], [.24, .28, .20], .10)
K.nk = [JT['neck']]; K.nb = JT['neck']; K.tail = [V(0, .16, -.7), V(0, .2, -1.1)]; K.bline = PT; K.nline = PT[-10:]
# hind flippers: a fan of five long toes on each side
for i, a in enumerate((-4, 13, 30, 47, 62)): d = V(np.sin(rad(a)), .22 + .06 * i, -np.cos(rad(a))); L = (.44, .40, .36, .36, .42)[i]; p = V(.045, .20, -1.08); b.slab('tail2', p, p + unit(d) * L * .55, .062, .058, V(0, 1, .15), .34, .035); b.slab('tail2', p + unit(d) * L * .55, p + unit(d) * L + V(0, .03, 0), .058, .016, V(0, 1, .15), .30, .03)
# fore flippers: long arms, held away from the body so that the sleeves can hang
FR = [V(.22, 1.44, .08), V(.60, 1.50, .16), V(.98, 1.38, .30)]; K.pair('fa', 'chest', FR[0]); K.pair('fb', 'fa', FR[1]); FT = V(1.34, 1.42, .40)
b.cap('faR', FR[0], FR[1], .125, .085, .08); b.slab('fbR', FR[1], FR[2], .088, .080, V(.1, .5, 1), .52, .05)
for i in range(4): k = i / 3; e = FT + V(-.10 * k, -.20 * k + .02, -.03 * k); b.slab('fbR', lerp(FR[2], FR[1], .12) + V(0, .02 - .05 * k, 0), e, .052, .017, V(.1, .4, 1), .42, .03)
# the skull of a leopard seal: long, flat, jaws like a reptile
h = K.h; e_, c_ = K._e, K._c; e_('head', (0, .005, -.06), (.165, .135, .23), .06); c_('head', (0, .000, .10), (0, -.040, .47), .118, .076, .07); e_('head', (0, -.036, .50), (.082, .054, .060), .03); c_('head', (.075, .070, .06), (.060, .020, .28), .040, .022, .05); c_('jaw', (0, -.105, -.05), (0, -.118, .44), .100, .056, .05); e_('jaw', (.085, -.085, .02), (.055, .062, .12), .05)
K.nz = .50; Beast.mouth(K, -.088, .06, .50, .0062, .2, 3.); [b.cut('head', h(.026, .012, .530), V(.010, .014, .016) * H, .010 * H, rot(-30, 20, 24))]
def eyepaint(x, y):
    """Black water in a round eye, one thin moon in it."""
    S_ = x.shape; r = np.hypot(x, y); C = np.ones((*S_, 3)) * hexc('#04070c'); low = smooth(.1, -.9, y) * smooth(1.05, .55, r); C = C + hexc('#0e4650') * (low * .9)[..., None]; E = hexc('#1c8a8a') * (low * .20)[..., None]; m = smooth(.56, .50, np.hypot(x + .02, y - .10)) * smooth(.46, .56, np.hypot(x - .14, y - .22)); C = mix(C, hexc('#cfe9ee'), m * .9); E = E + hexc('#bfe8ee') * (m * .55)[..., None]; g = smooth(1.2, .7, np.hypot((x + .30) / .11, (y - .34) / .09)); return mix(C, hexc('#ffffff'), g), mix(E, hexc('#ffffff') * .8, g)
K.eyeball((.120, .050, .120), (.82, .30, .50), 6, .066, 1.12, [(-.98, -.04), (-.66, .52), (.0, .74), (.62, .54), (1.0, .02), (.64, -.56), (.0, -.74), (-.62, -.56)], sink=.004, hollow=(1.35, 1.2, .70), lift=.36, rim=(.0040, .0085), paint=eyepaint)
K.freeze()
# ================================================================ crown of shell thorns, grown out of the brow, and the moon
for (x, y, z), d, L, r in (((.000, .125, .050), (0, .95, -.10), .62, .034), ((.052, .120, .020), (.34, .90, -.22), .56, .032), ((.098, .100, -.030), (.66, .76, -.34), .46, .029), ((.130, .062, -.090), (.90, .46, -.46), .36, .025), ((.040, .120, -.085), (.18, .80, -.62), .40, .026)):
    p = h(x, y, z); d = unit(V(*d)); L *= H; r *= H; K.hard2([p - d * .05, p + d * L * .30, p + d * L * .66 + V(0, .02, .02) * L, p + d * L + V(-d[0] * .16, .06, .16) * L], [r * 1.25, r, r * .55, r * .06], 'thorn', 'head', mirror=x > .001, n=22, seg=10)
MOON = h(0, .330, .640); B('moon0', 'head', MOON); Beast.ball(K, MOON, .165, 'moon', 'moon0', mirror=False)
# ================================================================ the coat: the sea at night
S = Paper(K, dict(sea=('coat', 0, 0, 1, 1), foam=('spray', 0, 0, .5, 1), mist=('spray', .5, 0, 1, 1), whisk=('hair', 0, 0, 1, 1)), dict(coat=2048, spray=1024, hair=64), blend=('spray',), rough=dict(coat=.52, spray=1., hair=.6))
def sea_(t, x):
    """t: shoulder .. hem, x: middle of the back .. wrist. Sky, the cliffs with their harbour, the sea with the lights in it, and at the hem the breaking wave."""
    n1, n2, n3 = nz(t, x, 5, 4, 1), nz(t, x, 34, 7, 2), nz(t, x, 60, 22, 3); hz = .30 + .035 * (nz(t * 0, x, 1, 5, 7) - .5); c = rampt(['#060a16', '#0a1428', '#12304a'], t / .30); e = c * .25; al = np.ones(t.shape); g = np.random.default_rng(12)
    cl = hz - .02 - .11 * smooth(.42, .72, nz(t * 0, x, 1, 3.2, 21)) - .02 * nz(t * 0, x, 1, 30, 22); land = smooth(-.002, .002, t - cl) * smooth(hz + .003, hz - .001, t); c = mix(c, hexc('#03060c'), land); e = e * (1 - land)[..., None]
    w = smooth(hz, hz + .004, t); wave = smooth(.50, .72, n2) * smooth(hz, .75, t); s = rampt(['#0a2236', '#0b3a4a', '#0a2c40', '#0e5560', '#3fa7a0', '#c4ece4'], ((t - hz) / (1 - hz)).clip(0, 1) ** 1.25 + .10 * (n1 - .5) + .05 * wave); s = s * (1 + .55 * (wave - .3))[..., None]; c = mix(c, s, w); e = mix(e, s * .16, w)
    path = np.exp(-((x + .15 + .10 * (n2 - .5)) / (.05 + .28 * (t - hz).clip(0))) ** 2) * w * smooth(.46, .62, n3 * .6 + n2 * .4) * smooth(.86, .60, t); c = mix(c, hexc('#e9f3ea'), path * .75); e = e + hexc('#dff0ea') * (path * .45)[..., None]
    for _ in range(64):   # windows of the harbour, each with its long reflection
        a = g.normal(.30, .30); y0 = np.interp(a, x[0], cl[0]) if abs(a) < 1 else 9; y = hz.mean() - g.uniform(.004, .030); r = g.uniform(.0022, .0050); q = np.exp(-(((x - a) / 1.0) ** 2 + (t - y) ** 2 * 1.) / (r * r)); f = np.exp(-((x - a - .012 * (n3 - .5)) / (r * 1.3)) ** 2) * smooth(hz, hz + .01, t) * np.exp(-(t - hz).clip(0) / g.uniform(.03, .11)) * smooth(.35, .60, n3); col = hexc(g.choice(['#ffc05a', '#ffd88a', '#ff9a48'])); c = mix(c, col, np.clip(q * 1.3 + f * .8, 0, 1)); e = e + col * (q * 1.3 + f * .55)[..., None]
    for _ in range(70): a, y, r = g.uniform(-1, 1), g.uniform(.01, .24), g.uniform(.0012, .0030); q = np.exp(-((x - a) ** 2 + (t - y) ** 2) / (r * r)) * (1 - land); c = mix(c, hexc('#e6f2ff'), q); e = e + q[..., None] * .7
    fo = smooth(.80, .98, t + .16 * (n1 - .5) + .10 * (n3 - .5)); lace = smooth(.10, .02, np.abs(n3 - .5)) * smooth(.62, .92, t); f = np.clip(fo + lace * .7, 0, 1); c = mix(c, hexc('#dcefe9'), f * .92); e = mix(e, hexc('#a8d4d0') * .16, f)
    hem = 1 - .10 * (.5 + .5 * np.sin(x * 41 + 3 * n1)) * (.5 + n1) - .06 * n3; al = np.clip((hem - t) / .012, 0, 1); return c, al, e
def foam_(t, x): ax = np.abs(x); n1, n2 = nz(t, x, 9, 4, 5), nz(t, x, 26, 11, 6); al = smooth(1., .5, ax + .35 * (n1 - .5)) * smooth(.30, .55, n2 + .35 * (1 - t)) * smooth(1., .75, t); c = rampt(['#6fc0bc', '#cfeae6', '#f2faf6'], t + .3 * (n1 - .5)); return c, np.clip(al, 0, 1) * .92, c * .12
def mist_(t, x): r = np.hypot(x, 2 * t - 1); n1 = nz(t, x, 6, 3, 8); al = smooth(1., .1, r) * smooth(.34, .70, n1) * .34; c = np.ones((*t.shape, 3)) * hexc('#9fc4cc'); return c, al, c * .10
S.paint.update(sea=sea_, foam=foam_, mist=mist_, whisk=lambda t, x: (rampt(['#51606e', '#dfeef2'], t), np.ones(t.shape), rampt(['#000000', '#9fc8d0'], t) * .3))
m, n = 34, 56; u = np.linspace(0, 1, n); U = lambda a: catmull([V(*q) for q in a], 200)[np.linspace(0, 199, n).round().astype(int)]
top = U([(0, 1.76, -.27), (.13, 1.72, -.23), (.24, 1.62, -.08), (.42, 1.57, .02), (.66, 1.59, .10), (.92, 1.50, .22), (1.14, 1.42, .30), (1.26, 1.40, .35)]); hem = U([(0, .05, -1.46), (.30, .05, -1.42), (.62, .05, -1.22), (.92, .05, -.90), (1.16, .10, -.52), (1.34, .24, -.14), (1.44, .44, .14), (1.42, .72, .32)])
out = unit3((hem - V(0, 0, -.1)) * V(1, 0, 1)); siz = .62 + .55 * np.sin(PI * (u * .9 + .05)) ** 1.2 * (1 + .32 * np.sin(u * 23.) + .18 * np.sin(u * 51 + 1)); P = np.zeros((m, n, 3)); up = V(0, 1, 0)
for j in range(n):
    a, z, o, q = top[j], hem[j], out[j], siz[j] * .62; back = V(0, 0, -.16) * np.exp(-(u[j] / .35) ** 2); C = catmull([a, lerp(a, z, .22) - o * .03 + back * .2, lerp(a, z, .52) - o * .10 + back * .1, lerp(a, z, .82) - o * .07, z, z + o * .15 * q + up * .015, z + o * .33 * q + up * .12 * q, z + o * .38 * q + up * .30 * q, z + o * .27 * q + up * .42 * q, z + o * .12 * q + up * .38 * q], 200); P[:, j] = even(C, m)
v = np.linspace(0, 1, m)[:, None]; fold = (.045 * np.sin(u * 30 + 1.2 * np.sin(u * 9)) + .022 * np.sin(u * 67 + 2)) * smooth(.04, .5, v) * smooth(1.02, .72, v) * smooth(.0, .08, u) ; P = P + out[None] * fold[..., None] * 1.0; P[..., 1] = np.maximum(P[..., 1], .012)
N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); N = unit3(N); N = N * np.sign((N * out[None]).sum(-1).mean()); hw = smooth(.10, .30, u)[None] * np.ones((m, 1)); el = smooth(.42, .62, u)[None] * np.ones((m, 1)); tl = smooth(.42, .85, v) * (1 - hw); sl = smooth(.22, .55, v) * (1 - hw) - tl
S.sheet('sea', P, N, v, u[None] * 2 - 1, [('chest', (1 - hw) - tl - sl), ('spine', sl.clip(0)), ('hips', tl), ('faR', hw * (1 - el)), ('fbR', hw * el)], mirror=True)
# claws of foam on every crest, spray above them
g = np.random.default_rng(9)
for j in range(1, n - 1, 2):
    q = siz[j]; p = P[-3, j]; o = out[j]; L = .20 * q * g.uniform(.7, 1.25); bn = 'hips' if u[j] < .2 else 'faR' if u[j] < .52 else 'fbR'; sd = V(-o[2], 0, o[0]) * g.uniform(-.5, .5); C = catmull([p + o * .02, p + o * .30 * L - up * .05 * L + sd * .1 * L - o * L * .5, p - o * .75 * L - up * .30 * L + sd * .3 * L, p - o * .80 * L - up * .75 * L + sd * .4 * L], 7); S.ribbon('foam', C, unit(up + o * .4), np.array([.9, 1., .9, .7, .5, .3, .06]) * .065 * q, bn, cup=.3, k=3, mirror=True)
    if j % 6 == 1: [S.card('mist', (P[-6, j] + o * .10 + up * .10) * V(z, 1, 1), .20 * q, bn if z > 0 or bn == 'hips' else bn[:-1] + 'L', dirs=((o[0] * z, .3, o[2]),)) for z in (1, -1)]
# whiskers: long, silver, they feel every ship
for i in range(7): a = i / 6; p = h(.068, -.050 - .030 * (i % 2), .36 + .085 * a); d = unit(V(1., -.35 + .30 * (i % 2), .10 + .55 * a)); L = (.30 + .10 * np.sin(PI * a)) * H; S.tube('whisk', catmull([p, p + d * L * .5 + V(0, .02, 0), p + d * L + V(0, -.06, -.03)], 7), np.array([1., .9, .8, .65, .5, .3, .1]) * .0042, 'head', seg=4, mirror=True)
# ================================================================ skin: ink above, cold silver below, leopard spots
def under(A, N): return smooth(.05, .75, N[:, 2] * smooth(.35, .8, A[:, 1]) - N[:, 1] * .8 + .25 * (noise3(A, 6., 3) - .5))
def m_spot(A, N, q, P): w = noise3(P, 13., 2); z = noise3(P + 5, 24., 2); return np.clip(smooth(.60, .66, w) + smooth(.66, .71, z), 0, 1) * .80, '#070c14', 0.
def m_moonlit(A, N, q, P): d = MOON - P; l = np.linalg.norm(d, axis=1); return smooth(-.2, .9, (N * d).sum(1) / l) * np.exp(-(l / .55) ** 2) * .55, '#c9dcd6', .10
def m_fleck(A, N, q, P): w = noise3(P + 9, 30., 2); return smooth(.70, .74, w) * .55, '#8fb4b8', .05
K.coat('#101b2b', '#1a2c40', '#8299a2', 'hide', .05, .35, under=under, tone=.10, gap=.18, nose='#0a0f16', mouthc='#3a1c2a', rough=.46, marks=[m_spot, m_fleck, m_moonlit, lid_line(K, '#03060a', .0030, .0050)])
K.pose = dict(head=[-.10, .22, .05], neck=[.02, .12, 0])
from wonder import wonder
S.install(); wonder(K, power=tuple(MOON), reach=.30)
K.save(tris=26000)
