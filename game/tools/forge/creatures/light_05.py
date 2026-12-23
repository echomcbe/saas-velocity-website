"""LIGHT 5. PHAROSEA, the lighthouse that went to sea.
Power: the turning lamp under its hood, whose one amber beam finds the lost and shows, in gold, every ship that has not come home yet, "Every Ship Home"

ONE IDEA   A lighthouse that learned to swim. The tower is a clear bell, the stair goes up inside it, and below hangs a curtain of light like rain at sea.
STORY      "Wave took the tower at two, lamp still lit, do not know how." It counts each ship that passes. One name in the keeper's book has no tick yet.
IMPOSSIBLE In the beam sail ships that are not there: golden outlines, small ones near the lamp, the great ones where the light is already fading.
NO FACE    "It has no face to smile with." The lamp is its eye: rings of glass round one white-hot point, and it turns until it has found you.
SHAPE      Tall dome, narrow waist with a railed gallery, a round room of glass and a ribbed hood. Then the long curtain, drawn back by a slow drift.
SIZE       Eleven metres, told by small things: forty rail posts, a stair of small steps, two rows of lit windows, corals on its shoulder and terns asleep on the rail.
RING       The gallery ring of a lighthouse with one amber beam behind the rail.
MOTIF      The ring of light. Big: rim and gallery. Medium: hood, rail. Small: rings of the lens. Against it the hanging thread.
COLOUR     Aqua glass and pearl, violet where the sea is deep, and one warm amber that comes only from the lamp."""
import sys, os, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from PIL import ImageFilter
import kit
GLOW = '#ffcf6a'
PI = np.pi; rad = np.radians; X_, Y_ = V(1, 0, 0), V(0, 1, 0); X = hexc; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float))

class Tower(Beast):
    """Surfaces of revolution, round lines and painted light."""
    def put(s, v, f, sv, x, pal, bone, mirror, out):
        q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * out[f[:, 0]]).sum() > 0 else f[:, ::-1]; s.parts.append(((v, f, np.c_[np.clip(sv, 0, 1) * .9995 + 2 * s.T(pal), np.clip(np.broadcast_to(x, len(v)), 0, 1)]), 8, bone, mirror))
    def sheet2(s, G, S, X, out, pal, bone, mirror=False):
        a, m = G.shape[:2]; f = quads(a, m); s.put(G.reshape(-1, 3), f, np.broadcast_to(S, (a, m)).ravel(), np.broadcast_to(X, (a, m)).ravel(), pal, bone, mirror, np.broadcast_to(out, G.shape).reshape(-1, 3))
    def tube(s, P, r, pal, bone, seg=6, S=None, x=.5):
        P = np.asarray(P, float); m = len(P); T = unit3(np.gradient(P, axis=0)); R = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, np.size(r)), np.ravel(r)); u = np.cross(T[0], V(.3, .5, .81)); F_ = []
        for t in T: u = unit(u - t * (u @ t)); F_.append((u, np.cross(t, u)))
        a = np.arange(seg) / seg * 2 * PI; o = np.concatenate([np.outer(np.cos(a), F_[i][0]) + np.outer(np.sin(a), F_[i][1]) for i in range(m)]); v = np.repeat(P, seg, 0) + o * np.repeat(R, seg)[:, None]; f = np.array([t for i in range(m - 1) for j in range(seg) for t in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])]); s.put(v, f, np.repeat(np.linspace(0, 1, m) if S is None else S, seg), x, pal, bone, False, o)
    def lathe(s, prof, pal, bone, m=97, lob=0, amp=0., drop=0., wa=None):
        """prof: points (radius, height). lob, amp, drop: soft lobes, wa: how strongly each point of the profile feels them."""
        p = np.asarray(prof, float); lo = np.linspace(0, 2 * PI, m); w = np.ones(len(p)) if wa is None else np.asarray(wa, float); c_ = np.cos(lob * lo); R = p[:, :1] * (1 + amp * w[:, None] * c_[None]); Yv = p[:, 1:2] - drop * w[:, None] * (.5 + .5 * c_[None]); G = np.stack([R * np.sin(lo), Yv, R * np.cos(lo)], 2); d = np.gradient(p, axis=0); nr = np.c_[-d[:, 1], d[:, 0]]; nr = nr if (nr[:, 0] * p[:, 0]).sum() + 0 >= 0 else -nr; out = np.stack([nr[:, :1] * np.sin(lo), nr[:, 1:2] * np.ones(m), nr[:, :1] * np.cos(lo)], 2); q = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; s.sheet2(G, (q / q[-1])[:, None], (lo / (2 * PI))[None], out, pal, bone)
    def blob(s, c_, r, pal, bone, M=np.eye(3), n=9, m=13):
        la, lo = np.linspace(0, PI, n), np.linspace(0, 2 * PI, m); D = np.stack([np.outer(np.sin(la), np.sin(lo)), np.outer(np.cos(la), np.ones(m)), np.outer(np.sin(la), np.cos(lo))], 2); s.sheet2(np.asarray(c_, float) + (D * np.asarray(r, float)) @ np.asarray(M).T, np.linspace(0, 1, n)[:, None], .5, D @ np.asarray(M).T, pal, bone)
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if p.get('fn'): c, e = p['fn'](t, x, P, N, c, e)
        return c, h, r, e
def quads(a, m): i = np.arange(a - 1)[:, None] * m + np.arange(m - 1)[None]; i = i.ravel(); return np.concatenate([np.c_[i, i + m, i + 1], np.c_[i + m, i + m + 1, i + 1]])
K = Tower('light_05'); b = K.b; B = b.bone
def pal(n, c, fn=None, **k): K.pal(n, c, **k); K.pals[n]['fn'] = fn

# ------------------------------------------------------------------ measures: the whole animal stands on one upright line
LC = V(0, 2.880, 0); H = 1.0; hc = LC; K.H, K.hc, K.S, K.L = H, hc, 2.0, .8; h = K.h; K.nb = V(0, 2.6, 0); K.nk = [V(0, 2.62, 0), V(0, 2.70, 0)]; K.tail = [V(0, 1.6, 0), V(0, 1.5, 0)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.62, 0]); B('spine', 'hips', [0, 2.0, 0]); B('chest', 'spine', [0, 2.40, 0]); B('head', 'chest', [0, 2.70, 0]); B('ring0', 'head', LC); B('perch', 'root', [0, 0, 0])
TT = [0, .12, .30, .50, .70, .85, .95, 1.]; bR, bY = pch(TT, [.40, .545, .690, .785, .835, .870, .930, .985]), pch(TT, [2.600, 2.530, 2.360, 2.120, 1.870, 1.690, 1.565, 1.500]); LB = 16
def bell(phi, t, out=0.): lo_ = np.cos(LB * phi); r = bR(t) * (1 + .020 * lo_ * smooth(.08, .6, t)) + out; y = bY(t) - .040 * (.5 + .5 * lo_) * smooth(.78, 1., t); return np.stack([r * np.sin(phi), y, r * np.cos(phi)], -1)
drift = lambda d: np.stack([.050 * np.sin(2.6 * d + .3) - .050 * np.sin(.3), 0 * d, -.300 * np.maximum(d, 0) ** 1.8], -1)   # it moves forward slowly, everything that hangs follows later
NB, DB = 6, 1.30 / 6; TNT = ['ta', 'tb', 'tc', 'td']; CH = {}
for k, n_ in enumerate(TNT):
    a = rad(22.5 + 45 * k); par = 'hips'
    for i in range(NB): p = V(.80 * np.sin(a), 1.50 - DB * i, .80 * np.cos(a)) + drift(np.array(DB * i)) * V(0, 1, 1); q = n_ + 'abcdef'[i]; K.pair(q, par, p); par = q
def hang(bi, phi, d):
    """How the bones of the curtain carry a point: by its angle between two neighbours, by its depth between two joints."""
    phi, d = np.ravel(phi) % (2 * PI), np.ravel(d); W = np.zeros((len(phi), len(bi)), np.float32); k = (np.degrees(phi) - 22.5) / 45; k0 = np.floor(k).astype(int); fk = k - k0; g = np.clip(d / DB - .5, 0, NB - 1 - 1e-6); g0 = np.floor(g).astype(int); fg = g - g0; row = np.arange(len(phi))
    nm = lambda j, i: [bi[(TNT[q] + 'abcdef'[z] + 'R') if q < 4 else (TNT[7 - q] + 'abcdef'[z] + 'L')] for q, z in zip(j % 8, i)]
    for dj, wj in ((0, 1 - fk), (1, fk)):
        for di, wi in ((0, 1 - fg), (1, fg)): np.add.at(W, (row, nm(k0 + dj, g0 + di)), wj * wi)
    s_ = smooth(.10, -.02, d); W *= (1 - s_)[:, None]; W[:, bi['hips']] += s_; return W
# ------------------------------------------------------------------ the solid heart: a stem that opens into a collar, and the foot of the lamp
b.cap('hips', V(0, 1.58, 0), V(0, 2.10, 0), .095, .085, .05); b.cap('spine', V(0, 2.08, 0), V(0, 2.62, 0), .085, .150, .05); b.ell('hips', V(0, 1.600, 0), [.150, .120, .150], .08); b.ell('chest', V(0, 2.625, 0), [.400, .060, .400], .06); b.cap('head', V(0, 2.68, 0), V(0, 2.735, 0), .170, .120, .03)
for i in range(8): a = rad(45 * i + 22.5); b.cap('chest', V(.12 * np.sin(a), 2.50, .12 * np.cos(a)), V(.44 * np.sin(a), 2.655, .44 * np.cos(a)), .022, .030, .035)   # eight arches carry the gallery
K.freeze()
AZB = rad(-24); BD = unit(V(np.sin(AZB), -.045, np.cos(AZB))); BU = unit(Y_ - BD * BD[1]); BS = np.cross(BD, BU)   # where the beam points just now
# ------------------------------------------------------------------ colours
AM, WH = X('#ffb845'), X('#fff6dc'); warm = lambda P, k=1., s_=.42: k * np.exp(-(np.linalg.norm(P - LC, axis=1) / s_) ** 2)
def fgal(t, x, P, N, c, e):   # pearl with fine growth lines; below it the shade of deep water, above it the light of the lamp
    r = np.hypot(P[:, 0], P[:, 2]); ph = np.arctan2(P[:, 0], P[:, 2]); up = smooth(-.2, .5, N[:, 1]); ln = np.abs((ph / (2 * PI) * 80) % 1 - .5) * 2; c = mix(ramp(['#5a56b8', '#5fa6cc', '#a8e6e4'], np.clip((r - .40) / .26, 0, 1)), ramp(['#e8c48c', '#a8c4d0', '#7fb0c4', '#c8e4ea'], np.clip((r - .30) / .36, 0, 1)), up); c = c * (1 - .34 * smooth(.80, .96, ln) * up)[:, None]; g = up * np.exp(-((r - .28) / .24) ** 2); ed = smooth(.652, .668, r); c = mix(c, X('#ffe2a4'), .75 * ed); return c, X('#ffc05a') * (.26 * g + .42 * ed)[:, None] + c * .05
def fhood(t, x, P, N, c, e):   # a jelly's skin: soft ribs, freckles of light, a lit hem
    ph = np.arctan2(P[:, 0], P[:, 2]); under = smooth(-.05, -.5, N[:, 1]); rb = (.5 + .5 * np.cos(12 * ph)) ** 6; y = (P[:, 1] - 3.05) / .48; c = ramp(['#3fa6c0', '#3a78b8', '#4452ac', '#6a4cb4', '#b484d8', '#fff0dc'], np.clip(y, 0, 1)); c = c * (.86 + .22 * rb)[:, None]; a_ = np.c_[ph * 12 * 1.5 / PI * 2, y * 15 + .6 * np.cos(12 * ph)]; i_ = np.floor(a_); hs = lambda k: np.modf(np.abs(np.sin(i_ @ V(12.9898, 78.233) + k * 37.7) * 43758.5453))[0]; dd = np.hypot(*((a_ - i_ - np.c_[.3 + .4 * hs(1), .3 + .4 * hs(2)]) * V(1., .85)).T) / (.45 + .9 * hs(4) ** 2); st = (.75 * smooth(.16, .05, dd) + .35 * np.exp(-(dd / .22) ** 2)) * (hs(3) > .50) * smooth(.02, .15, y) * smooth(1., .8, y); hem = smooth(.075, .02, y) * (1 - under); c = mix(c, X('#dffcff'), .85 * st); c = mix(c, X('#ffdf9a'), .8 * hem); c = mix(c, X('#ffc870'), under); return c, X('#bff4ff') * (.65 * st)[:, None] + X('#ffc05a') * (.65 * hem + .62 * under)[:, None] + c * (.07 + .30 * smooth(.75, 1., y))[:, None]
def flens(t, x, P, N, c, e):   # rings of cut glass round one white point, on both sides of the lamp: the eye of the tower
    D = unit3((P - LC) * V(1, .84, 1)); ca = np.abs(D @ BD); an = np.degrees(np.arccos(np.clip(ca, 0, 1))); k = np.clip((an - 13) / 9.0, 0, None); fr = k - np.floor(k); saw = smooth(0, .22, fr) * smooth(1., .45, fr); core = smooth(15, 8, an) + .0; well = smooth(13, 17, an) * smooth(33, 23, an); ring = np.where(an > 13, .30 + .70 * saw, 1.); fall = smooth(95, 15, an); c = mix(ramp(['#5a2030', '#b8501e', '#f09a30', '#ffd070', '#fff0b8'], np.clip(ring * (.30 + .75 * fall), 0, 1)), X('#4a1a34'), .80 * well); c = mix(c, X('#ffffff'), core); g = mix(X('#ff8a24'), X('#ffdc90'), ring * fall); return c, g * ((.16 + .55 * ring * fall) * (1 - .9 * well))[:, None] * (1 - core)[:, None] + X('#fff4d0') * (1.1 * core)[:, None]
pal('gal', ['#f4fbff'], fgal, rough=.62); pal('hood', ['#4a8cc4'], fhood, rough=.60); pal('lens', ['#ffb845'], flens, rough=.45); pal('pearl', ['#b8d8e8', '#eef6fa', '#ffe2b4'], glow=(.03, .10), rough=.60); pal('rail', ['#9cc0d4', '#dcecf2', '#ffdc9c'], glow=(.0, .14), rough=.60); pal('lamp', ['#ffffff', '#fff0b8', '#ffc85a'], glow=(1., .8)); pal('drop', ['#ffffff', '#dff8ff', '#a8e8ff'], glow=(.9, .6))
pal('rib', ['#ffe6b4', '#c4ecee', '#6cc8d4', '#5aa4d4', '#a898e8', '#ffe0a8'], glow=(.16, .42), rough=.62); pal('rim', ['#ffd894'], glow=.40, rough=.62); pal('stair', ['#fff6e0', '#ffe2a6'], glow=(.30, .60), rough=.62); pal('mull', ['#8fc4dc', '#d8f0f8', '#8fb4e0'], glow=(.10, .10), rough=.60); pal('ship', ['#ffd878', '#fff0b4'], glow=(1., 1.)); pal('ship2', ['#ffc45a', '#ffe09a'], glow=(.85, .85)); pal('ship3', ['#ffb24a', '#ffcf7a'], glow=(.70, .70))
pal('cora', ['#c04a8c', '#f0789c', '#ffc0ac', '#fff0dc'], glow=(.0, .30), rough=.75); pal('corb', ['#5a4ab4', '#9a7ae0', '#e0c8ff'], glow=(.0, .30), rough=.75); pal('weed', ['#1c6a7c', '#35b09a', '#c8f0a8'], glow=(.0, .18), rough=.75); pal('shell', ['#6a7ab0', '#c8d8ec', '#fff4e4'], rough=.8); pal('tern', ['#eef2f8', '#f6f4f0', '#e4e2e8'], rough=.9); pal('twing', ['#b4c0d4', '#a0aec8', '#5c6480'], rough=.9); pal('tcap', ['#28305c', '#3c4678'], rough=.85); pal('bill', ['#ff8a4a', '#ff5a3c'], rough=.7)
# ------------------------------------------------------------------ gallery, rail and terns
K.lathe([(.400, 2.600), (.470, 2.612), (.560, 2.640), (.630, 2.668), (.668, 2.690), (.674, 2.704), (.666, 2.716), (.630, 2.721), (.500, 2.719), (.300, 2.722), (.120, 2.730)], 'gal', 'chest', 121, 20, .010, .0, [0, .2, .6, 1, 1, 1, 1, .8, .3, 0, 0])
gp = lambda a, y, r=.630: V(r * np.sin(a), y, r * np.cos(a)); full = np.linspace(0, 2 * PI, 97)
for i in range(40): a = 2 * PI * i / 40; K.tube([gp(a, y) for y in (2.716, 2.728, 2.748, 2.775, 2.802, 2.822, 2.838)], [.0105, .0060, .0085, .0050, .0085, .0055, .0070], 'rail', 'chest', 6)
K.tube([gp(a, 2.842 + .003 * np.sin(5 * a)) for a in full], [.0105], 'rail', 'chest', 7, S=np.full(97, .75)); K.tube([gp(a, 2.785) for a in full], [.0048], 'rail', 'chest', 5, S=np.full(97, .4))
for i in range(8): a = 2 * PI * (i + .5) / 8; K.tube([gp(a, 2.842), gp(a, 2.872)], [.006, .004], 'rail', 'chest', 5); K.blob(gp(a, 2.886), [.0175, .0205, .0175], 'lamp', 'chest', n=8, m=11)
def tern(a, s_=1., turn=0., head=0.):
    """A small sea bird on the rail, asleep or looking out."""
    o = gp(a, 2.852); f = unit(V(np.sin(a + turn), 0, np.cos(a + turn))); r_ = np.cross(Y_, f); M = np.stack([r_, unit(Y_ * .94 - f * .34), unit(f * .94 + Y_ * .34)], 1); q = lambda x, y, z: o + (r_ * x + Y_ * y + f * z) * s_; K.blob(q(0, .034, 0), V(.021, .023, .042) * s_, 'tern', 'chest', M, 15, 21); fh = unit(f * np.cos(head) + r_ * np.sin(head)); hp_ = q(0, .070, .026); K.blob(hp_, V(.0150, .0150, .0170) * s_, 'tern', 'chest', M, 13, 19); K.blob(hp_ + (Y_ * .0052 - fh * .0025) * s_, V(.0150, .0118, .0165) * s_, 'tcap', 'chest', M, 13, 19); K.tube([hp_ + fh * .012 * s_, hp_ + (fh * .024 - Y_ * .001) * s_, hp_ + (fh * .036 - Y_ * .004) * s_], np.array([.0042, .0030, .0005]) * s_, 'bill', 'chest', 5)
    for sg in (1, -1): K.tube([q(.016 * sg, .046, .014), q(.021 * sg, .038, -.018), q(.013 * sg, .024, -.056), q(.004 * sg, .014, -.090)], np.array([.012, .013, .008, .0006]) * s_, 'twing', 'chest', 9, S=np.array([0., .3, .7, 1.])); K.tube([q(.007 * sg, .014, .004), q(.007 * sg, -.004, .008)], np.array([.0028, .0026]) * s_, 'bill', 'chest', 4)
for a, s_, tu, he in ((rad(6), 1.30, .5, .6), (rad(14.5), 1.16, -.3, -.2), (rad(78), 1.26, .2, -.7), (rad(-64), 1.22, .9, .3), (rad(172), 1.25, 0., .4)): tern(a, s_, tu, he)
# ------------------------------------------------------------------ the room of the lamp and the hood
la, lo = np.linspace(0, PI, 41), np.linspace(0, 2 * PI, 57); D_ = np.stack([np.outer(np.sin(la), np.sin(lo)), np.outer(np.cos(la), np.ones(57)), np.outer(np.sin(la), np.cos(lo))], 2); K.sheet2(LC + D_ * V(.165, .150, .165), np.linspace(0, 1, 41)[:, None], .5, D_, 'lens', 'ring0')
RP = lambda t: (pch([0, .25, .6, 1], [.292, .345, .368, .352])(t), lerp(2.722, 3.070, t))
for i in range(10): a = 2 * PI * (i + .5) / 10; t = np.linspace(0, 1, 9); r, y = RP(t); K.tube(np.stack([r * np.sin(a), y, r * np.cos(a)], 1), [.0105, .0070, .0065, .0070, .0110], 'mull', 'head', 6)
for y_, r_ in ((2.728, .296), (2.900, .356)): K.tube([V(r_ * np.sin(a), y_, r_ * np.cos(a)) for a in full], [.0095 if y_ < 2.8 else .0050], 'mull', 'head', 6)
K.lathe([(.250, 3.074), (.350, 3.066), (.425, 3.052), (.452, 3.046), (.456, 3.054), (.440, 3.074), (.395, 3.112), (.325, 3.170), (.240, 3.240), (.160, 3.312), (.095, 3.385), (.050, 3.450), (.024, 3.505), (.010, 3.545)], 'hood', 'head', 121, 12, .026, .022, [0, .4, 1, 1.2, 1.2, 1.1, 1., .9, .7, .5, .3, .1, 0, 0])
K.blob(V(0, 3.600, 0), [.026, .036, .026], 'drop', 'head', n=12, m=15)
# ------------------------------------------------------------------ inside the bell: a stair of light that winds up round the stem
NS = 58; stw = lambda u: (2 * PI * 2.6 * u + rad(20), 1.640 + .880 * u)
for i in range(NS):
    a, y = stw(i / (NS - 1.)); da = 2 * PI * 2.6 / NS * .46; r0, r1 = .080, .235; c8 = [V(r * np.sin(a + s_ * da), y + z, r * np.cos(a + s_ * da)) for z in (-.0065, .0065) for r, s_ in ((r0, -1), (r1, -1), (r1, 1), (r0, 1))]; v = np.array(c8); f = np.array([[4, 5, 6], [4, 6, 7], [0, 2, 1], [0, 3, 2], [1, 2, 6], [1, 6, 5], [0, 1, 5], [0, 5, 4], [3, 7, 6], [3, 6, 2]]); K.put(np.repeat(v[f].reshape(-1, 3), 1, 0), np.arange(len(f) * 3).reshape(-1, 3), np.tile(np.repeat([.9, .1], [6, 24])[:30], 1), .5, 'stair', 'spine', False, np.repeat(np.array([[0, 1, 0]] * 2 + [[0, -1, 0]] * 2 + [[np.sin(a), 0, np.cos(a)]] * 2 + [[-np.cos(a), 0, np.sin(a)]] * 2 + [[np.cos(a), 0, -np.sin(a)]] * 2, float), 3, 0))
    if i % 3 == 1: K.tube([V(.228 * np.sin(a), y, .228 * np.cos(a)), V(.228 * np.sin(a), y + .066, .228 * np.cos(a))], [.0036, .0030], 'stair', 'spine', 4)
K.tube([V(.228 * np.sin(a), y + .068, .228 * np.cos(a)) for a, y in (stw(u) for u in np.linspace(0, 1, 110))], [.0050], 'stair', 'spine', 5, S=np.full(110, 1.))
# ------------------------------------------------------------------ the bell: sixteen ribs of pearl and a rolled rim that glows
for i in range(LB): a = 2 * PI * (i + .5) / LB; t = np.linspace(.0, 1, 26); K.tube(bell(np.full(26, a), t, .003), [.0170, .0125, .0095, .0085, .0085, .0100, .0145], 'rib', 'spine', 6)
aa = np.linspace(0, 2 * PI, 193); RIM = bell(aa, np.ones(193)); K.tube(RIM, [.0165], 'rim', 'hips', 7)
rn = np.random.default_rng(5)
def coral(o, n, s_, pl, bone, k=5):
    u = unit(np.cross(n, V(.3, .2, .9))); w_ = np.cross(n, u)
    for j in range(k):
        a = 2.4 * j + rn.uniform(0, 1); d = unit(n + (u * np.cos(a) + w_ * np.sin(a)) * (.25 + .16 * j) + Y_ * .3); L_ = s_ * rn.uniform(.7, 1.1); bend = (u * np.sin(a) + w_ * np.cos(a)) * .16 * L_; P = catmull([o - n * .012, o + d * L_ * .5 + bend, o + d * L_], 7); K.tube(P, np.array([.13, .10, .085, .10, .06]) * s_, pl, bone, 5)
        if j % 2 == 0: q = P[3]; d2 = unit(d + (u * np.cos(a + 2) + w_ * np.sin(a + 2)) * .9); K.tube(catmull([q, q + d2 * L_ * .25, q + d2 * L_ * .36 + Y_ * L_ * .12], 5), np.array([.075, .070, .045]) * s_, pl, bone, 5, S=np.linspace(.4, 1, 5))
def on(a, t): p = bell(np.array([rad(a)]), np.array([t]), .004)[0]; q = 1e-3; ta = bell(np.array([rad(a) + q]), np.array([t]))[0] - p; tb = bell(np.array([rad(a)]), np.array([t - .02]))[0] - p; n = np.cross(ta, tb); n = unit(n) * np.sign(n @ V(np.sin(rad(a)), .2, np.cos(rad(a)))); return p, n
for a, t, s_, pl in ((34, .10, .105, 'cora'), (45, .16, .080, 'corb'), (25, .17, .062, 'cora'), (-22, .12, .090, 'corb'), (-33, .10, .072, 'cora'), (100, .13, .100, 'cora'), (112, .09, .075, 'corb'), (-105, .12, .10, 'cora'), (205, .13, .100, 'corb'), (218, .10, .075, 'cora')): p, n = on(a, t); coral(p, n, s_, pl, 'chest')
for a, t in ((38, .22), (41, .20), (30, .23), (-27, .19), (-30, .22), (106, .20), (96, .21), (-98, .20), (210, .21), (48, .245)):   # shells that have settled there
    p, n = on(a, t); s_ = rn.uniform(.016, .026); K.tube([p - n * .008, p + n * s_ * .6, p + n * s_ * 1.2, p + n * s_ * 1.15], np.array([1.05, .85, .48, .05]) * s_, 'shell', 'chest', 9, S=np.array([.1, .5, 1., .0]))
for a, t, k in ((36, .13, 4), (-26, .14, 4), (103, .12, 4), (211, .12, 3)):   # sea grass that leans with the drift
    p, n = on(a, t)
    for j in range(k): o = p + V(np.cos(rad(a)), 0, -np.sin(rad(a))) * .022 * (j - 1.5); L_ = rn.uniform(.10, .19); K.tube(catmull([o - n * .01, o + Y_ * L_ * .45 + n * .02, o + Y_ * L_ * .85 + V(.01 * (j - 1), 0, -.050), o + Y_ * L_ + V(.02 * (j - 1), 0, -.095)], 8), [.0060, .0072, .0050, .0006], 'weed', 'chest', 4)
# ------------------------------------------------------------------ ships in the beam: only their outlines, in gold
def ship(dist, s_, pl, bone, kind):
    o = LC + BD * dist - BU * (.42 * s_ + .05 * dist); q = lambda u, v, w=0.: o + (BD * u + BU * v + BS * w) * s_; T_ = lambda pts, r=.0052, m=12: K.tube(catmull([q(*p) for p in pts], m), np.array([.6, 1., 1., .6]) * r, pl, bone, 5)
    for w in (1, -1): T_([(-1.0, .26, .10 * w), (-.45, .10, .24 * w), (.35, .10, .24 * w), (1.12, .34, .0)]); T_([(-.92, .02, .06 * w), (-.45, -.09, .17 * w), (.30, -.09, .16 * w), (1.0, .10, .0)], .0040)
    T_([(-1.0, .26, .10), (-1.02, .28, 0), (-1.0, .26, -.10)], .0045, 5); T_([(-1.0, .26), (-.90, -.10), (-.62, -.22), (.0, -.26), (.62, -.20), (.95, .02), (1.12, .34)], .0055, 18)
    if kind == 0:   # the small boat that has no tick beside its name
        T_([(.08, -.05), (.06, .6), (.04, 1.36)], .0055, 6); T_([(.02, 1.30), (-.42, .92, .10), (-.80, .36, .06)], .0045); T_([(-.80, .36, .06), (-.35, .30, .10), (.05, .30)], .0040, 7); T_([(.06, 1.22), (.52, .72, -.05), (.92, .32)], .0045, 9); T_([(-.02, .84), (-.30, .74, .09), (-.55, .66, .09)], .0026, 6)
    else:
        T_([(1.02, .28), (1.35, .42), (1.66, .56)], .0045, 5)
        for mx, top in (((-.48, 1.28), (.28, 1.50)) if kind == 1 else ((-.62, 1.20), (.02, 1.58), (.60, 1.32))):
            T_([(mx, -.05), (mx, .7), (mx, top)], .0055, 6)
            for lo_, hi_, wd in ((.34, .80, .42), (.84, 1.16 if top > 1.3 else 1.08, .32)): T_([(mx - wd * .5, lo_, .10), (mx, lo_ + .05, .24), (mx + wd * .55, lo_, .10)], .0036, 7); T_([(mx - wd * .42, hi_, .04), (mx, hi_ + .01, .10), (mx + wd * .42, hi_, .04)], .0040, 7); T_([(mx - wd * .42, hi_, .04), (mx - wd * .56, (lo_ + hi_) / 2, .16), (mx - wd * .5, lo_, .10)], .0034, 6); T_([(mx + wd * .42, hi_, .04), (mx + wd * .62, (lo_ + hi_) / 2, .16), (mx + wd * .55, lo_, .10)], .0034, 6)
            T_([(mx, top), (mx - .10, top + .03, .02), (mx - .22, top - .01, -.02)], .0030, 5)
        T_([(1.62, .54), (1.0, .84, .05), (.62 if kind == 2 else .30, 1.18)], .0034, 8)
for i, (dist, s_, pl, kind) in enumerate(((.66, .088, 'ship', 0), (1.02, .128, 'ship2', 1), (1.47, .172, 'ship3', 2))): B(f'veil{i}', 'ring0', LC + BD * dist); ship(dist, s_, pl, f'veil{i}', kind)
# ------------------------------------------------------------------ clear parts, each a picture of light
def piece(name, G, U, Vv, out, W, img, rough):
    a, m = G.shape[:2]; f = quads(a, m); v = G.reshape(-1, 3); out = np.broadcast_to(out, G.shape).reshape(-1, 3); nn = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)) + 1e-12).reshape(-1, 3); nn = nn * np.sign((nn * out).sum()); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * out[f[:, 0]]).sum() > 0 else f[:, ::-1]; uv = np.c_[np.broadcast_to(U, (a, m)).ravel(), np.broadcast_to(Vv, (a, m)).ravel()] * .998 + .001
    C, al, E = img; return dict(name=name, v=v, n=nn, uv=uv, f=f, w=W, color=Image.fromarray((np.dstack([srgb(C.clip(0, 1)), al.clip(0, 1)]) * 255 + .5).astype(np.uint8), 'RGBA'), emit=Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8)), rough=rough, double=True)
def join(L_): k = np.cumsum([0] + [len(q['v']) for q in L_]); o = dict(L_[0]); o.update({n: np.vstack([q[n] for q in L_]) for n in ('v', 'n', 'uv', 'w')}); o['f'] = np.vstack([q['f'] + k[i] for i, q in enumerate(L_)]); return o
def px(w, h_): y, x = np.mgrid[0:h_, 0:w]; return x / (w - 1.), y / (h_ - 1.)
R3 = lambda cs, u: ramp(cs, np.clip(u, 0, 1).ravel()).reshape(*u.shape, 3)
def bellpic():
    """Aqua glass that deepens to violet at the rim, thin rings of growth, and two rows of small lit windows, one of them dark."""
    x, t = px(2048, 1024); ph = x * LB; k = np.floor(ph + .5).astype(int) % LB; d = ph - np.floor(ph + .5); C = R3(['#ffe4b4', '#8fdcdc', '#46bccc', '#2e8cc0', '#3f5cc0', '#7a54c4', '#e09cd4'], t); al = .30 + .20 * smooth(.25, .50, np.abs(d)) + .26 * smooth(.80, 1., t) + .20 * smooth(.16, .0, t); E = C * (.10 + .22 * smooth(.78, 1., t) + .20 * smooth(.2, 0., t))[..., None]
    for t0 in (.24, .37, .515, .665, .80, .90): g = np.exp(-((t - t0 - .014 * np.cos(2 * PI * d)) / .0042) ** 2); C = mix(C, X('#f4feff'), .7 * g); al = np.maximum(al, .52 * g); E = E + X('#d8fbff') * (.28 * g)[..., None]
    st = .5 + .5 * np.cos(d * 2 * PI * 5); al = al + .05 * st * smooth(.45, .9, t)
    for r_, (t0, hh, ww) in enumerate(((.305, .038, .115), (.590, .046, .110))):
        u, v = d / ww, (t - t0) / hh; arch = np.where(v > -.2, np.maximum(np.abs(u), v), np.hypot(u, (v + .2) / .8)); arch = np.where(v > 1, 9., arch); ins = smooth(1.0, .88, arch); fr = smooth(1.38, 1.24, np.where(v > 1.25, 9., np.where(v > -.2, np.maximum(np.abs(u), np.abs(v) / 1.02), np.hypot(u, (v + .2) / .8)))) * (1 - ins); bars = np.maximum(smooth(.10, .05, np.abs(u)), smooth(.09, .04, np.abs(v - .05))) * ins; lit_ = np.where((k * 7 + r_ * 5) % 11 == 3, .12, 1.); gl = R3(['#fff6d0', '#ffd878', '#ff9e3a'], .5 + .45 * v); C = mix(C, X('#fbfdff'), fr); C = mix(C, gl * (.35 + .65 * lit_)[..., None], ins * (1 - .8 * bars)); C = mix(C, X('#fff2dc'), bars); al = np.maximum(al, np.maximum(.95 * ins, .92 * fr)); halo = np.exp(-(np.maximum(0, np.hypot(u * .9, v * .8) - .9) / .55) ** 2) * lit_ * (1 - ins); C = mix(C, X('#ffd48a'), .5 * halo); al = np.maximum(al, .42 * halo); E = E * (1 - np.maximum(ins, fr))[..., None] + gl * (.85 * ins * lit_ * (1 - .6 * bars))[..., None] + X('#ffb450') * (.28 * halo + .10 * fr)[..., None]
    return C, al, E
def roompic():
    x, t = px(1024, 256); C = R3(['#ffe6b4', '#fff6e0', '#dff6fa'], t); sh = smooth(.05, .025, np.abs(((x * 10 + .25 * t) % 1) - .30)) * smooth(.05, .3, t) * smooth(.95, .7, t); return mix(C, X('#ffffff'), sh), .10 + .30 * sh + .16 * smooth(.25, 0, t), X('#ffd48a') * (.16 + .3 * sh)[..., None]
def curtainpic():
    """Northern light: tall soft rays side by side, bright at the hem of the bell, gone long before the ends of the threads."""
    x, t = px(2048, 512); q = noise3(np.c_[(np.sin(x * 2 * PI) * 9).ravel(), (np.cos(x * 2 * PI) * 9).ravel(), 0 * x.ravel()], 1., 3).reshape(x.shape); q2 = noise3(np.c_[(np.sin(x * 2 * PI) * 34).ravel(), (np.cos(x * 2 * PI) * 34).ravel(), 0 * x.ravel() + 7], 1., 2).reshape(x.shape); L_ = .45 + .55 * smooth(.3, .7, q); u = t / L_; C = R3(['#ffe8ac', '#8ff0dc', '#3fccd8', '#4c84e8', '#8c5ce4'], u * .95 + .12 * (q2 - .5)); al = (.22 + .58 * smooth(.38, .68, q2)) * smooth(1., .25, u) ** 1.3 * (.55 + .45 * smooth(.3, .7, q)); return C, al, C * (.50 * smooth(1., .1, u))[..., None]
def armpic():
    """The veils in the middle: pearl and rose, a fine net of light, a bright frilled edge."""
    x, v = px(1024, 256); q = np.abs(2 * v - 1); C = R3(['#ffe2ac', '#ffd0b4', '#f8b8cc', '#d0a8ec', '#9ec8f8'], x + .10 * q); br = np.abs(((x * 11 + q ** 1.4 * 1.8) % 1) - .5) * 2; ve = smooth(.90, .98, br) * smooth(.98, .8, q); mid = smooth(.05, .015, q); ed = smooth(.90, .97, q); L_ = np.maximum.reduce([.7 * ve, mid, ed]); C = mix(C, X('#fff8e4'), .8 * L_); al = (.34 + .50 * L_) * smooth(1., .55, x) * smooth(0, .03, x); return C, al, C * (.18 + .55 * L_)[..., None]
def beampic():
    x, y = px(768, 384); q = np.abs(2 * y - 1); C = R3(['#fff8dc', '#ffe29a', '#ffc45c', '#ffa84a'], x * .9 + .25 * q); st = .92 + .08 * np.cos(y * 60 + np.sin(x * 4)); al = .78 * np.exp(-(q / .50) ** 2.6) * smooth(1., .78, q) * smooth(0, .06, x) * smooth(.98, .10, x) ** 1.1 * st; return C, al, C * (.62 * (1 - .55 * x))[..., None]
def linepic(S=1024):   # the threads: light runs down them in drops
    x, v = px(S, 8); C = R3(['#fff4d0', '#d4fbf4', '#8fe8ea', '#7cc4f4', '#a49cf4', '#ecd4ff'], x); C = np.where((v < .34)[..., None], C, np.where((v < .67)[..., None], R3(['#fff0c0', '#ffe2a0', '#ffc870', '#ffb0a0', '#e4a4e0', '#c8b0ff'], x), R3(['#f4ffff', '#b8f4f0', '#8cd0f4', '#8c9cf0', '#b08cec', '#f0c8f0'], x))); bd = beads(x * 1.); C = mix(C, X('#fffdf0'), .85 * bd); return C, np.ones_like(x), C * (.42 + .55 * bd)[..., None]
beads = lambda s_: smooth(.55, 1., np.cos(2 * PI * (s_ * 9.5 + .1 * np.sin(s_ * 5)))) * smooth(.03, .10, s_) * smooth(1., .93, s_)
NT = 48; TH = []
for i in range(NT): a = 2 * PI * (i + .5) / NT; TH.append((a, 1.165 + .120 * np.cos(4 * a) + .075 * np.sin(7 * a + 1) + (.05, -.12, .0)[i % 3], i))
def clears(bi, one):
    full_ = lambda n, q: one(n, q); t = np.linspace(0, 1, 26); ph = np.linspace(0, 2 * PI, 129); G = bell(np.broadcast_to(ph, (26, 129)), np.broadcast_to(t[:, None], (26, 129))); od = np.stack([np.sin(ph), 0 * ph + .3, np.cos(ph)], -1)[None]; w = np.clip((G[..., 1].ravel() - 1.55) / .75, 0, 1); Wb = np.zeros((G.shape[0] * G.shape[1], len(bi)), np.float32); Wb[:, bi['spine']] = np.minimum(1, w * 2) * (1 - np.clip(2 * w - 1, 0, 1)); Wb[:, bi['chest']] = np.clip(2 * w - 1, 0, 1); Wb[:, bi['hips']] = 1 - np.minimum(1, w * 2); out = [piece('bell', G, ph / (2 * PI), t[:, None], od, Wb, bellpic(), .5)]
    t = np.linspace(0, 1, 9); r, y = RP(t); ph = np.linspace(0, 2 * PI, 61); G = np.stack([r[:, None] * np.sin(ph), y[:, None] * np.ones(61), r[:, None] * np.cos(ph)], -1); out.append(piece('room', G, ph / (2 * PI), t[:, None], np.stack([np.sin(ph), 0 * ph, np.cos(ph)], -1)[None], one(9 * 61, 'head'), roompic(), .4))
    ph = np.linspace(0, 2 * PI, 193); d = np.linspace(0, .82, 15); R0 = bell(ph, np.ones(193)); fold = .050 * np.cos(24 * ph)[None] * smooth(0, .35, d)[:, None]; k = (1 - .10 * smooth(0, .8, d))[:, None] * .975 + fold; G = np.stack([R0[None, :, 0] * k, R0[None, :, 1] - d[:, None] * np.ones(193), R0[None, :, 2] * k], -1) + drift(d)[:, None]; out.append(piece('curtain', G, ph / (2 * PI), (d / .82)[:, None], np.stack([np.sin(ph), 0 * ph, np.cos(ph)], -1)[None], hang(bi, np.broadcast_to(ph, (15, 193)), np.broadcast_to(d[:, None], (15, 193))), curtainpic(), .8))
    AR_ = []
    for j in range(6):
        a = rad(60 * j + 22); s_ = np.linspace(0, 1, 44); L_ = 1.25 - .10 * (j % 3); dd = s_ * L_; er, et = V(np.sin(a), 0, np.cos(a)), V(np.cos(a), 0, -np.sin(a)); wd = .150 * pch([0, .10, .35, .7, 1], [.40, .85, 1., .72, .18])(s_); xs = np.linspace(-1, 1, 9); C_ = V(0, 1.545, 0) + er * (.120 + .16 * s_ ** .8 + .03 * np.sin(s_ * 7 + j))[:, None] - Y_ * dd[:, None] + drift(dd) + et * (.05 * np.sin(s_ * 5 + 1.7 * j) * s_)[:, None]; G = np.stack([C_ + et * (wd * x_)[:, None] + er * (.055 * x_ * abs(x_) * np.sin(s_ * 30 + j + (1.2 if x_ > 0 else 0)) + .035 * np.sin(s_ * 9 + j) * x_)[:, None] for x_ in xs]); AR_.append(piece('arms', G, s_[None], ((xs + 1) / 2)[:, None], er, hang(bi, np.full(9 * 44, a), np.tile(dd, 9)), armpic() if j == 0 else (np.zeros((2, 2, 3)), np.zeros((2, 2)), np.zeros((2, 2, 3))), .75))
    out.append(join(AR_)); BM = []
    for sg, L_, w1, k in ((1, 1.95, .360, 1.), (-1, .95, .200, .8)):
        for q in (BU, BS): t = np.linspace(0, 1, 10); P = LC + BD * sg * (.14 + L_ * t)[:, None]; xs = np.linspace(-1, 1, 7); G = np.stack([P + q * (lerp(.085, w1, t) * x_)[:, None] for x_ in xs]); BM.append(piece('beam', G, t[None], ((xs + 1) / 2)[:, None], np.cross(q, BD), one(70, 'ring0'), beampic() if not BM else (np.zeros((2, 2, 3)), np.zeros((2, 2)), np.zeros((2, 2, 3))), .9))
    out.append(join(BM)); LN = []
    for a, L_, i in TH:
        m = 46; s_ = np.linspace(0, 1, m); dd = s_ * L_; o = bell(np.array([a]), np.ones(1))[0]; er, et = V(np.sin(a), 0, np.cos(a)), V(np.cos(a), 0, -np.sin(a)); P = o * V(.985, 1, .985) - Y_ * (dd + .004)[:, None] - er * (.13 * s_ ** 1.2)[:, None] + drift(dd) + et * (.045 * np.sin(4.2 * dd + 3 * a) * smooth(0, .5, dd))[:, None] + er * (.035 * np.sin(5.1 * dd + 5 * a) * smooth(0, .5, dd))[:, None]; r = lerp(.0062, .0022, s_) * (1 + 1.25 * beads(s_)); r[-1] = .0004; seg = 5; an = np.arange(seg + 1) / seg * 2 * PI; T = unit3(np.gradient(P, axis=0)); u = unit3(np.cross(T, et)); w_ = np.cross(T, u); O = np.cos(an)[:, None, None] * u[None] + np.sin(an)[:, None, None] * w_[None]; LN.append(piece('threads', P[None] + O * r[None, :, None], s_[None], np.full((seg + 1, 1), (.12, .5, .88)[i % 3]), O, hang(bi, np.full((seg + 1) * m, a), np.tile(dd, seg + 1)), linepic() if not LN else (np.zeros((2, 2, 3)), np.ones((2, 2)), np.zeros((2, 2, 3))), .7))
    return out + [join(LN)]
K.clears = clears; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + clears(bi, one), quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('bell', 'room', 'curtain', 'arms', 'beam'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
        if m['name'] == 'threads': m['alphaMode'] = 'OPAQUE'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ------------------------------------------------------------------ colour of the heart: pearl that lets the lamp's light run down inside
def _skin(P, N):
    n = len(P); y = P[:, 1]; r = np.hypot(P[:, 0], P[:, 2]); ph = np.arctan2(P[:, 0], P[:, 2]); big = noise3(P, 7., 3) - .5; fine = noise3(P, 60., 3) - .5; u = np.clip((y - 1.50) / 1.12, 0, 1); c_ = ramp(['#f09cb8', '#ffc8a4', '#fff0d8', '#eaf8fa', '#fff0d0'], np.clip(u + .10 * big, 0, 1)); tw = np.abs(((ph / (2 * PI) * 3 - (y - 1.6) * 3.4) % 1) - .5) * 2; v = smooth(.80, .95, tw) * smooth(2.62, 2.45, y); c_ = mix(c_, X('#ffd27a'), .75 * v); em = X('#ffb648') * (.24 + .50 * v + .30 * smooth(1.0, .0, u) * 0 + .22 * smooth(.8, 1., u))[:, None]; un = smooth(2.56, 2.60, y) * smooth(.10, .25, r); c_ = mix(c_, ramp(['#fff0d0', '#a8e0ea', '#6a86cc'], np.clip((r - .1) / .35, 0, 1)), un * smooth(.3, -.3, N[:, 1])); top = smooth(2.70, 2.73, y); c_ = mix(c_, X('#ffe2b0'), top); em = em + X('#ffc05a') * (.5 * top)[:, None]; return c_, .0012 * fine, np.full(n, .72), em
K._skin = _skin
# ------------------------------------------------------------------ it hangs in the water of the air, leaning a little into its slow drift
K.alive = .03; K.lift = .16; K.pose = dict(hips=[.05, 0, -.03], chest=[-.015, 0, .012], head=[-.015, 0, .010])
from wonder import wonder   # light runs along ribs, rail and rim, the ships go out as sparks, and the power is the lamp
wonder(K, shed=[('ship3', .0), ('ship2', .5)], into='light', flow=['rib', 'rim', 'stair'], trace='light', power=tuple(float(k) for k in LC), reach=.22)
from solid import solid; solid(K)   # the skin itself never dissolves
K.save(res=.0075, tris=16000, head_tex=1.6)
