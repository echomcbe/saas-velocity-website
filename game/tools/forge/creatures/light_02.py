"""LIGHT 2. LUCIOLANTERN, the lamp that asks a question.
Power: the star in its lantern, whose light breaks through the glass as clear beams that split into prism colours, short, short, long, "Lantern Wide Open"

ONE IDEA   The whole being is the question. From the side its body bends into a question mark, and the dot under it is its lantern, which hangs in the
           air from nothing at all.
STORY      "Short, short, long. It has been waiting eleven years for somebody to send back long, long, short." The bells of its body are short, short, long,
           and again short, short, long. The blink it has just made still hangs in the air in front of it: two drops of light and one long stroke.
IMPOSSIBLE Inside the lantern is not a flame but the night it waits in: the black channels of Mirefen, reeds, a star that has sunk half into the water,
           and eleven small lights, one for each year.
FIREFLY    What stays: the shield over the head like a hood, very large eyes, a dark muzzle shield that runs to a point with two fine palps and no mouth to speak of, raised wing cases over thin hind wings, six light legs, the lamp behind.
EYES       It listens with its eyes: rings run outwards in them, as they do on still water when something has touched it.
RING       The lantern's handle, a round ring that waits for a hand. The tail runs out into a stalk of light that goes through it.
MOTIF      The bell of pointed petals. Big: hood and wings. Medium: the bells of the body, the husk of the lantern. Small: the leaves of the antennae.
COLOUR     Night blue that ripens to honey and to clear gold towards the tail and towards every edge, like lantern paper with a light behind it; moon cream on the face."""
import sys, os, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from PIL import ImageFilter
import kit
from scipy.ndimage import gaussian_filter1d
GLOW = '#d8f26a'
PI = np.pi; rad = np.radians; X_ = V(1, 0, 0); X = hexc; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float))
NIGHT, TEAL, JADE, LIME, GOLD, CREAM, MOON = '#0b2038', '#164a62', '#2f8580', '#d6e86a', '#ffd45c', '#fff0c4', '#fff7d6'

class Lamp(Beast):
    """A real eyeball in a socket, thin sheets for hood and wing cases, round lines, and clear parts (glass, wings) that are written as see-through materials."""
    def eyeball(s, at, d, tilt, z, k, lid, sink=.0, hollow=(1.5, 1.3, .72), lift=.36, rim=(.0060, .0105), paint=None):
        b, H = s.b, s.H; d = unit(V(*d)); u = unit(np.cross(V(0, 1, 0), d)); v = np.cross(d, u); c, n = np.cos(rad(tilt)), np.sin(rad(tilt)); u, v = u * c + v * n, v * c - u * n; z = z * H; R = k * z; L = catmull(np.array([(x, y, 0) for x, y in lid + lid[:1]]), 36)[:-1, :2]
        far = np.hypot(*L.T); j = int(far.argmax())   # a lid point outside the ball would become NaN here and kill the build much later
        if not far[j] <= .98 * k: raise ValueError(f'eyeball: the lid reaches {far[j]:.3f} at ({L[j, 0]:.3f}, {L[j, 1]:.3f}) after smoothing, but the ball has k = {k}: take k >= {far[j] / .98:.3f} or draw that point closer')
        o = s.drop(b.arrays(), s.h(*at)[None], d)[0]; c0 = o - d * (R + sink * H); b.cut('head', o + d * lift * z, np.array(hollow) * z, .020 * H, np.stack([u, v, d], 1)); b.ell('head', c0, [R - .003] * 3, .012 * H)
        s.ball_ = dict(c=c0, R=R, z=z, u=u, v=v, d=d, shape=L); s.eyepaint = paint; P = np.array([c0 + u * x * z + v * y * z + d * np.sqrt(R * R - (x * x + y * y) * z * z) for x, y in L]); r = lambda y: lerp(*rim, float(smooth(-.35, .45, y))) * H
        for i in range(len(P)): j = (i + 1) % len(P); b.cap('head', P[i], P[j], r(L[i, 1]), r(L[j, 1]), .009 * H)
        s.dec.append(dict(o=c0 + d * R, d=d, u=u, v=v, z=z * 1.1, shape=L, paint=None, bone='head'))
    def _eyes(s, iris, one, S=1024):
        e = s.ball_; nx, ny = 61, 45; X, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; k = e['R'] / e['z']; Z = np.sqrt(np.clip(k * k - X * X - Y * Y, .02, None)); D = e['u'] * X[:, None] + e['v'] * Y[:, None] + e['d'] * Z[:, None]; p = e['c'] + D * e['z']; n = unit3(D)
        ok = poly(X, Y, e['shape']) < .065; g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); g = g[ok[g].all(1)]; ix, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); p, n = p[ix], n[ix]; uv = np.c_[X[ix] / 3 + .5, .5 - Y[ix] / 2.2]
        q = np.cross(p[g[:, 1]] - p[g[:, 0]], p[g[:, 2]] - p[g[:, 0]]).sum(0); g = g if q @ e['d'] > 0 else g[:, ::-1]; m = V(-1, 1, 1); y, x = np.mgrid[0:S, 0:S] / (S - 1); C, E = s.eyepaint((x - .5) * 3, (.5 - y) * 2.2)
        col = Image.fromarray((np.dstack([srgb(C.clip(0, 1)), np.ones((S, S))]) * 255 + .5).astype(np.uint8), 'RGBA'); em = Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.6)
    def put(s, v, f, sv, x, pal, bone, mirror, out):
        """One closed or open surface. out: a direction or point function that tells which side is outside."""
        q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * out[f[:, 0]]).sum() > 0 else f[:, ::-1]; s.parts.append(((v, f, np.c_[np.clip(sv, 0, 1) * .9995 + 2 * s.T(pal), np.clip(np.broadcast_to(x, len(v)), 0, 1)]), 8, bone, mirror))
    def sheet2(s, G, S, X, out, pal, bone, mirror=False):
        a, m = G.shape[:2]; f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); S = np.broadcast_to(S, (a, m)).ravel(); X = np.broadcast_to(np.asarray(X)[:, None] if np.ndim(X) == 1 else X, (a, m)).ravel(); s.put(G.reshape(-1, 3), f, S, X, pal, bone, mirror, np.broadcast_to(out, G.shape).reshape(-1, 3))
    def grid(s, G, S, X, n, pal, bone, mirror=True, back=None, th=.003):
        nn = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))); nn = nn * (np.sign((nn * n).sum()) or 1.); Xb = np.broadcast_to(np.asarray(X)[:, None] if np.ndim(X) == 1 else X, G.shape[:2]); o = (th * (1.02 - np.abs(Xb) ** 2))[..., None]
        for w, pl in ((1, pal), (-1, back)):
            if pl: s.sheet2(G + nn * o * w, S, np.abs(Xb), nn * w, pl, bone, mirror)
    def tube(s, P, r, pal, bone, mirror=True, seg=8, S=None):
        P = np.asarray(P, float); m = len(P); T = unit3(np.gradient(P, axis=0)); R = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, np.size(r)), np.ravel(r)); u = np.cross(T[0], V(.3, .5, .81)); F_ = []
        for t in T: u = unit(u - t * (u @ t)); F_.append((u, np.cross(t, u)))
        a = np.arange(seg) / seg * 2 * PI; o = np.concatenate([np.outer(np.cos(a), F_[i][0]) + np.outer(np.sin(a), F_[i][1]) for i in range(m)]); v = np.repeat(P, seg, 0) + o * np.repeat(R, seg)[:, None]; f = np.array([t for i in range(m - 1) for j in range(seg) for t in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])]); s.put(v, f, np.repeat(np.linspace(0, 1, m) if S is None else S, seg), .5, pal, bone, mirror, o)
    def globe(s, c, r, pal, bone, mirror=False, n=18, m=28, y0=0., y1=PI, out=1, S=None):
        la = np.linspace(y0, y1, n); lo = np.linspace(0, 2 * PI, m); D = np.stack([np.outer(np.sin(la), np.sin(lo)), np.outer(np.cos(la), np.ones(m)), np.outer(np.sin(la), np.cos(lo))], 2); s.sheet2(V(*c) + D * np.asarray(r), np.linspace(0, 1, n)[:, None] if S is None else S, (lo / (2 * PI))[None, :] * np.ones((n, 1)), D * out, pal, bone, mirror)
K = Lamp('light_02'); b = K.b; B = b.bone
for n_ in 'plate platein rays rim hood hoodin case casein ant bead leaf claw jawp husk ring_ sky water moon reed boat spark ask sprig shank hair mask palp hole'.split(): K.pal(n_, [GOLD])
K.pal('claw', [JADE, CREAM])

# ------------------------------------------------------------------ skeleton: a question mark. Head and hood in front, the back over the top, the tail down and in to the middle
H = .76; hc = V(0, 1.815, .300); c = V(0, 1.735, -.02); K.H, K.hc, K.S, K.L = H, hc, 1.75, .4; h = K.h
LP = catmull([V(0, 1.800, -.120), V(0, 1.770, -.370), V(0, 1.590, -.600), V(0, 1.310, -.660), V(0, 1.070, -.540), V(0, .950, -.330), V(0, .930, -.140), V(0, .850, -.020)], 400)
q_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(LP, axis=0), axis=1))]; PLEN = q_[-1]; LP = np.stack([np.interp(np.linspace(0, PLEN, 400), q_, LP[:, k]) for k in range(3)], 1); LT = unit3(np.gradient(LP, axis=0)); at = lambda s_: LP[int(np.clip(s_, 0, 1) * 399)]
SB = [0, .130, .235, .340, .555, .640, .722, .870, 1.]   # the bells: collar, then short, short, long, short, short, long, and the point
GC, GR = V(0, .310, .000), .310
K.nk, K.nb, K.tail = [hc], c, [at(.3), at(1.)]
B('root', None, [0, 0, 0]); B('chest', 'root', c); B('head', 'chest', V(0, 1.77, .13)); B('jaw', 'head', h(0, -.13, .12)); [B(f'tail{i}', f'tail{i - 1}' if i else 'chest', at(SB[i] + .01)) for i in range(8)]; B('orb0', 'tail7', GC)
# ------------------------------------------------------------------ body: small and round where legs, wings and tail join
b.ell('chest', c, [.150, .135, .195], .06, rot(8)); b.ell('chest', V(0, 1.665, -.165), [.140, .130, .135], .06); b.cap('tail0', V(0, 1.78, -.10), at(.10), .120, .110, .05); b.cap('chest', c + V(0, .02, .10), hc + V(0, -.01, -.06), .110, .110, .05)
for x_, y_, z_ in ((.070, 1.635, .100), (.098, 1.615, -.02), (.094, 1.590, -.140)): b.ell('chest', V(x_, y_, z_), [.040, .036, .044], .03)   # hips
# ------------------------------------------------------------------ head: heart-shaped, eyes that take half of it, a small closed mouth
e, cc = K._e, K._c; K.nz = .25
e('head', (0, .030, -.030), (.235, .190, .210), .05); e('head', (0, -.020, .055), (.180, .130, .110), .06); e('head', (0, -.088, .066), (.092, .066, .064), .06); cc('head', (0, -.110, .082), (0, -.212, .116), .046, .009, .045); e('head', (.108, .124, .090), (.112, .030, .076), .045)
from eyes import alive
def cells(x, y, s):
    """Honeycomb after clover_eye() of the fairy artist (fairy_03): distance to the wall of the cell (0..1) and a chance number for every cell."""
    r3 = 3 ** .5; X_, Y = x / s, y / s; a = np.stack([X_ % 1 - .5, Y % r3 - r3 / 2]); b_ = np.stack([(X_ - .5) % 1 - .5, (Y - r3 / 2) % r3 - r3 / 2]); z = (a ** 2).sum(0) < (b_ ** 2).sum(0); g = np.where(z[None], a, b_); q = np.abs(g); f = np.modf(np.abs(np.sin(np.round((X_ - g[0]) * 2) * 12.9898 + np.round((Y - g[1]) * 2 / r3) * 78.233) * 43758.5453))[0]; return 1 - 2 * np.maximum(q[0] * .5 + q[1] * r3 / 2, q[0]), f
def eyepaint(x, y):
    """An insect's eye: dark above as the night, lamplight gathered at its foot, all of it a honeycomb. In it his own sign: rings that run outwards as on still water, and in the deep of the pupil his question, short, short, long."""
    n = x.shape; dx, dy = x - .06, y + .02; r = np.hypot(dx, dy) / .82; rr = np.hypot(x / 1.1, y / .75); an = np.arctan2(dy, dx); B_ = 1 + .10 * rr * rr; cw, cf = cells(x * B_, y * B_, .086); low = np.clip(.46 - .78 * dy + .08 * x, 0, 1)
    rw = r + .010 * np.sin(an * 5 + r * 9) + .030 * (cf - .5); wv = .5 + .5 * np.cos((rw - .600) / .150 * 2 * PI); C = ramp(['#fff0a0', '#ffd24a', '#ffb02e', '#9cc85e', '#2aa39a', '#1f6f9a', '#123c66'], np.clip((r.ravel() - .46) / .80, 0, 1)).reshape(*n, 3); C = C * (.40 + .78 * wv)[..., None]; C = mix(C, X('#fff4bc'), .45 * smooth(.82, 1., wv) * low ** 1.5)
    C = C * (.07 + 1.10 * low ** 1.35)[..., None]; sh = np.exp(-(np.hypot(x + .34, (y - .34) * 1.2) / .40) ** 2); C = mix(C, X('#2f9aa6'), .50 * sh * (.35 + .9 * cf)); C = C * (.70 + .62 * cf)[..., None]; C = C * (1 - .64 * smooth(.20, .03, cw))[..., None]; C = mix(C, X('#fff0b0'), .20 * smooth(.35, 1., cw) * low ** 1.5)
    E = C * (.06 + .34 * low ** 2)[..., None]; p = smooth(1.22, .74, np.hypot(dx / .385, dy / .400)); C = C ** (1 + 1.6 * p)[..., None] * (1 - .955 * p)[..., None]; C = mix(C, X('#04101f'), .70 * smooth(.35, 1., p)); C = C + X('#1f6f9a') * (.16 * p * smooth(.15, -.42, dy) * (.5 + .8 * cf) * smooth(.03, .25, cw))[..., None]; E = E * (1 - .96 * p)[..., None]
    dm = np.maximum.reduce([smooth(1.25, .70, np.hypot((dx - o_ - np.clip(dx - o_, 0, ln)) / .032, (y + .235 - .5 * dx ** 2) / .032)) for o_, ln in ((-.185, 0), (-.070, 0), (.045, .135))]); dh_ = np.exp(-(np.hypot(dx / .24, (y + .235) / .080)) ** 2) * p; C = mix(C, X('#ffb63c'), .22 * dh_); C = mix(C, X('#fff0a6'), dm * .95); E = E + X('#ffb63c') * (.10 * dh_)[..., None]; E = mix(E, X('#ffe99a') * .62, .85 * dm); o = smooth(1.14, 1.22, np.abs(x))
    C, E = alive(mix(C, X('#04161d'), o), E * (1 - o)[..., None], x, y, iris=(.06, -.02, .98), pupil=(.40, .42), top=.60, calm=1, glint=0., edge=.05)
    p_, q_ = (x + .180) * .97 - (y - .260) * .24, (x + .180) * .24 + (y - .260) * .97; wn = smooth(1.35, .6, ((np.abs(p_) / .046) ** 3 + ((np.abs(q_ + p_ * p_ * 1.6)) / .064) ** 3) ** (1 / 3)) * (.55 + .45 * smooth(-.06, .055, q_)); C = mix(C, X('#eef8ff'), .92 * wn); E = mix(E, X('#d8e6f0') * .8, .7 * wn); return C, E
K.eyeball((.158, .006, .100), (.66, .03, .75), 5, .138, 1.18, [(-1.04, -.24), (-.76, .26), (-.22, .58), (.36, .62), (.88, .50), (1.13, .20), (.94, -.28), (.44, -.62), (-.18, -.72), (-.74, -.56)], sink=-.006, hollow=(1.32, 1.08, .70), lift=.40, rim=(.0092, .0130), paint=eyepaint)
# ------------------------------------------------------------------ legs: slender, tucked, the front pair half raised under the light it has just let go
LEG = dict(l0=[(.070, 1.635, .110), (.190, 1.640, .215), (.165, 1.500, .350), (.120, 1.520, .455)], l1=[(.100, 1.615, -.02), (.270, 1.580, .070), (.315, 1.405, -.010), (.275, 1.300, -.085)], l2=[(.096, 1.590, -.140), (.235, 1.500, -.090), (.270, 1.290, -.210), (.225, 1.200, -.300)])
K.freeze()
def shell(P, R, pal, bone, up, S=None, seg=14):
    """A hard limb piece. x runs round it (0 = the outer side), so one gold line can run along it from joint to joint."""
    P = catmull([V(*q) for q in P], 11) if len(P) > 2 else np.array([lerp(V(*P[0]), V(*P[1]), t) for t in np.linspace(0, 1, 11)]); T = unit3(np.gradient(P, axis=0)); r_ = pch(*R)(np.linspace(0, 1, 11)); a = np.linspace(0, 2 * PI, seg + 1); G = []
    for p, t, q in zip(P, T, r_): u = unit(V(*up) - t * (V(*up) @ t)); v = np.cross(t, u); G.append(p + (u * np.cos(a)[:, None] + v * np.sin(a)[:, None]) * q)
    G = np.array(G); K.sheet2(G, np.linspace(*(S or (0, 1)), 11)[:, None], (1 - np.abs(a / PI - 1))[None, :] * np.ones((11, 1)), G - P[:, None], pal, bone, True); return P, T
rh = np.random.default_rng(12)
def bristles(P, T, r_, n_, L_, bone, up, side=(-1.2, 1.2), t0=.10, t1=.96):
    for i in range(n_): k = int(lerp(t0, t1, (i + .5 * rh.random()) / n_) * 10); t = T[k]; u = unit(V(*up) - t * (V(*up) @ t)); v = np.cross(t, u); a = PI + rh.uniform(*side); o = u * np.cos(a) + v * np.sin(a); q = P[k] + o * r_ * .8; l = L_ * rh.uniform(.7, 1.15); K.tube([q, q + o * l * .55 + t * l * .30, q + o * l * .85 + t * l * .75], [.0016, .0010, .0002], 'hair', bone, True, 3)
for n_, P in LEG.items():
    P = [V(*q) for q in P]; [K.pair(n_ + c_, 'chest' if i == 0 else n_ + 'abc'[i - 1], P[i]) for i, c_ in enumerate('abc')]; pl = unit(np.cross(P[1] - P[0], P[2] - P[1])); up = unit(np.cross(pl, P[2] - P[0])); up = up if up[0] > 0 else -up; k_ = 1. if n_ != 'l2' else 1.08
    d0, d1, d2 = [unit(P[i + 1] - P[i]) for i in range(3)]; q0, T0_ = shell([P[0] - d0 * .012, lerp(P[0], P[1], .5) + up * .010, P[1] - d0 * .004], ([0, .10, .38, .78, 1], [.0120, .0165, .0195 * k_, .0128, .0098]), 'shank', n_ + 'aR', up, (0, .40)); K.globe(P[1], .0118, 'rim', n_ + 'bR', True, 8, 12)
    q1, T1_ = shell([P[1] + d1 * .004, lerp(P[1], P[2], .5) - up * .006, P[2] - d1 * .003], ([0, .12, .5, .86, 1], [.0092, .0112, .0082, .0090, .0104]), 'shank', n_ + 'bR', up, (.40, .74)); bristles(q0, T0_, .0160, 9, .026, n_ + 'aR', up, t0=.35); bristles(q1, T1_, .0086, 17, .032, n_ + 'bR', up); bristles(q1, T1_, .0086, 7, .020, n_ + 'bR', up, (2.2, 4.1))
    for g in (1, -1): o = unit(np.cross(d1, up)) * g - up * .5; q = P[2] - d1 * .006; K.tube([q, q + o * .012 + d1 * .012, q + o * .016 + d1 * .032], [.0034, .0026, .0004], 'claw', n_ + 'bR', True, 5)   # two spurs at the end of the shin
    ln = np.linalg.norm(P[3] - P[2]); e0 = 0.
    for i, w_ in enumerate((.36, .24, .20, .20)): a0, a1 = P[2] + d2 * ln * e0, P[2] + d2 * ln * (e0 + w_ - .015); shell([a0, a1], ([0, .25, .85, 1], [.0052, .0070 - .0005 * i, .0084 - .0006 * i, .0062]), 'shank', n_ + 'cR', up, (.76 + .24 * e0, .76 + .24 * (e0 + w_)), 10); e0 += w_; o = -up; q = a1 - d2 * .004; K.tube([q, q + o * .010 + d2 * .004, q + o * .013 + d2 * .013], [.0014, .0010, .0002], 'hair', n_ + 'cR', True, 3)
    sd = unit(np.cross(d2, up))
    for g in (1, -1): K.hard2([P[3] - d2 * .004, P[3] + d2 * .014 + sd * g * .010, P[3] + d2 * .027 + sd * g * .009 - up * .008], [.0036, .0028, .0004], 'claw', n_ + 'cR', n=8, seg=7)
# ------------------------------------------------------------------ the face: a dark shield like a drawn-out leaf from between the eyes to a point, two fine palps beside it. No mouth, no nose
mv = np.linspace(0, 1, 26); mw = pch([0, .10, .30, .58, .80, .94, 1], [.004, .018, .034, .060, .040, .014, .0008])(mv); mu = np.linspace(-1, 1, 15); MY = lerp(.030, -.214, mv); G = np.zeros((15, 26, 3))
for j in range(26): Q = np.array([h(x_ * mw[j], MY[j], .24) for x_ in mu]); G[:, j] = K.drop(K.base, Q, V(0, 0, 1)); G[:, j, 2] = gaussian_filter1d(G[:, j, 2], 1.2, mode='nearest')
G[:, :, 2] = gaussian_filter1d(G[:, :, 2], 1.0, axis=1, mode='nearest'); G = G + V(0, 0, 1) * (.0085 * (1 - .75 * mu[:, None] ** 2) * smooth(1.02, .85, mv)[None, :] + .0025)[..., None]; K.grid(G, mv, mu, V(0, .1, 1), 'mask', 'head', False, 'mask', .0035)
ED = np.vstack([G[0], G[-1][::-1][1:]]); K.tube(ED, .0026, 'rim', 'head', False, 6)
PA = catmull([h(.034, -.150, .100), h(.056, -.182, .150), h(.058, -.232, .186), h(.040, -.274, .176)], 22); K.tube(PA, [.0056, .0050, .0040, .0034, .0012], 'palp', 'jaw', True, 8); [K.globe(PA[j], q, 'rim', 'jaw', True, 6, 9) for j, q in ((8, .0060), (15, .0050))]
# ------------------------------------------------------------------ the hood: a leaf laid over the head, drawn to a point in front
HC = catmull([V(0, 1.795, -.330), V(0, 1.965, -.120), V(0, 2.052, .120), V(0, 2.046, .340), V(0, 1.996, .530), V(0, 1.985, .700)], 70); hv = np.linspace(0, 1, 46) ** .95; HWp = pch([0, .08, .28, .48, .64, .78, .89, .96, 1], [.030, .165, .262, .272, .228, .148, .070, .024, .0]); HDp = pch([0, .15, .40, .54, .66, .78, 1], [.06, .200, .262, .225, .115, .040, .0])
def hoodpt(u, v):
    p = bez(HC, v); w = HWp(v); au = np.abs(u); fl = .020 * smooth(.74, 1., au) * np.clip(w / .16, 0, 1); ph = au * 1.66; return np.stack([np.sign(u) * (w * np.sin(ph) + fl), p[..., 1] - HDp(v) * (1 - np.cos(ph)) + .008 * smooth(.76, 1., au) + .012 * np.exp(-(au / .10) ** 2) * smooth(0, .2, v), p[..., 2] + .035 * au ** 2 * smooth(.1, .5, v) * smooth(.95, .6, v)], -1)
HU = np.linspace(-1, 1, 33); G = hoodpt(HU[:, None], hv[None, :]); K.grid(G, hv, HU, V(0, 1, .1), 'hood', 'head', False, 'hoodin', .011)
E1 = np.vstack([hoodpt(np.linspace(0, 1, 10)[:-1], 0. * np.ones(9)), hoodpt(np.ones(90), 1 - np.linspace(1, 0, 90) ** 1.5)]); E1 = np.vstack([E1, (E1 * V(-1, 1, 1))[::-1][1:]]); q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(E1, axis=0), axis=1))]; E1 = np.stack([gaussian_filter1d(np.interp(np.linspace(0, q[-1], 170), q, E1[:, k]), .8, mode='nearest') for k in range(3)], 1); K.tube(E1, .0092, 'rim', 'head', False)
# ------------------------------------------------------------------ antennae: two sprigs that swing out and lean forward, a drop of light at each end
AN = catmull([h(.050, .100, .180), V(.064, 1.975, .462), V(.140, 2.115, .500), V(.310, 2.290, .400), V(.450, 2.430, .220), V(.590, 2.480, .080), V(.690, 2.420, .010), V(.700, 2.325, .030)], 110); K.tube(AN, [.0150, .0115, .0088, .0066, .0050, .0040], 'ant', 'head', True, 10)
GH = hoodpt(np.linspace(-1, 1, 161)[:, None], np.linspace(.3, .95, 200)[None, :]); dh = np.linalg.norm(GH[None] - AN[4:45, None, None], axis=-1); ja, iu, iv = np.unravel_index(dh.argmin(), dh.shape); EP = GH[iu, iv]; en = unit(np.cross(GH[iu + 1, iv] - GH[iu - 1, iv], GH[iu, iv + 1] - GH[iu, iv - 1])); en = en if en[1] > 0 else -en; print('eyelet', EP.round(3), 'gap', dh.min().round(4)); e1 = unit(np.cross(en, V(0, 0, 1))); e2 = np.cross(en, e1); a = np.linspace(0, 2 * PI, 33); ci = e1 * np.cos(a)[:, None] + e2 * np.sin(a)[:, None]
K.tube(EP + ci * .0300, .0058, 'rim', 'head', True, 8); K.sheet2(EP + en * .0135 + ci[None] * np.array([.0285, .016, .004])[:, None, None], .5, .5, en, 'hole', 'head', True); K.sheet2(EP - en * .0135 + ci[None] * np.array([.0285, .016, .004])[:, None, None], .5, .5, -en, 'hole', 'head', True)
for i, (j, r_) in enumerate(((42, .0105), (54, .0120), (66, .0140), (78, .0165), (90, .0195))): K.globe(AN[j], r_, 'bead', 'head', True, 9, 12)
q = AN[-1]; K.tube(q + V(0, -1, 0) * (np.array([-.012, .004, .022, .042, .058, .068]))[:, None], [.002, .016, .028, .030, .016, .001], 'bead', 'head', True, 14)
# ------------------------------------------------------------------ the body: bells of six pointed petals, one inside the other. Short, short, long
RP = pch([0, .07, .20, .36, .52, .66, .80, .92, 1.], [.120, .158, .186, .180, .146, .106, .068, .036, .004])
def lamp(s_, th, r):
    i = np.clip(np.asarray(s_) * 399, 0, 399); j = np.minimum(i.astype(int), 398); P = LP[j] + (LP[j + 1] - LP[j]) * (i - j)[..., None] + LT[j] * (np.maximum(np.asarray(s_) - 1, 0) * PLEN)[..., None]; T = unit3(LT[j]); F_ = np.stack([0 * T[..., 0], -T[..., 2], T[..., 1]], -1); return P + (F_ * np.cos(th)[..., None] + X_ * np.sin(th)[..., None]) * np.asarray(r)[..., None]
NT = 73; uT = np.linspace(0, 1, NT); TH = PI + uT * 2 * PI; pet = lambda ph: 1 - 2 * np.abs((TH / (2 * PI) * 6 + ph) % 1 - .5)
for i in range(8):
    s0, s1 = SB[i], SB[i + 1]; last = i == 7; w = pet(.5 * (i % 2)); k_ = float(RP(s1)) / .16 if not last else 0; endS = s1 + (.030 * k_ + .010) * (w ** .75) - .006 if not last else np.full(NT, 1.); t = np.linspace(0, 1, 9 if i not in (3, 6) else 12); S = (s0 - .012 * (i > 0)) + (endS[:, None] - s0 + .012 * (i > 0)) * t[None, :]
    r = RP(np.clip(S, 0, 1)) * lerp(.90, 1.02, t)[None, :] + (.030 * k_ + .002) * (t[None, :] ** 3) + .018 * k_ * (t[None, :] ** 5) * w[:, None] * (0 if last else 1); r = np.maximum(r, .0015); G = lamp(S, np.broadcast_to(TH[:, None], S.shape), r); C = lamp(S, np.broadcast_to(TH[:, None], S.shape), 0 * r); bn = f'tail{i}'
    K.sheet2(G, S, np.abs((TH / PI) % 2 - 1) if False else np.abs(((TH[:, None] + PI) % (2 * PI)) - PI) / PI * np.ones_like(S), G - C, 'plate', bn)
    if not last: Gi = G - (G - C) / np.linalg.norm(G - C, axis=-1, keepdims=True) * .007; K.sheet2(Gi[:, len(t) // 2:], S[:, len(t) // 2:], .5, (C - G)[:, len(t) // 2:], 'platein', bn); lip = lamp(endS, TH, r[:, -1] - .002); K.tube(lip, .0052 * (.5 + .5 * min(1, k_)), 'rim', bn, False, 6)
# ------------------------------------------------------------------ the dot: a lantern that hangs from nothing. Husk of petals, glass, and a night inside
def bell(c_, n_, prof, ph, pal, palin, bone, a=73, up=1., tip=.10, rimr=.0045):
    """A bell of n_ petals on the lantern. prof: [(radius, height)] from the crown to the lip."""
    P = catmull([V(r, y, 0) for r, y in prof], 14); lo = np.linspace(0, 2 * PI, a); w = 1 - 2 * np.abs((lo / (2 * PI) * n_ + ph) % 1 - .5); t = np.linspace(0, 1, 14); Lb = V(*prof[-1], 0) - V(*prof[-2], 0); Lb = Lb / np.linalg.norm(Lb); ext = tip * (w ** .8)[:, None] * t[None, :] ** 3; R = P[None, :, 0] + ext * Lb[0]; Yy = P[None, :, 1] + ext * Lb[1]; G = c_ + np.stack([R * np.sin(lo)[:, None], Yy * up, R * np.cos(lo)[:, None]], -1); D = np.stack([np.sin(lo)[:, None] * np.ones(14), 0 * R + .4 * up, np.cos(lo)[:, None] * np.ones(14)], -1)
    K.sheet2(G, t, w[:, None] * np.ones(14), D, pal, bone); K.sheet2(G - D * .005, t, w[:, None] * np.ones(14), -D, palin, bone); K.tube(G[:, -1], rimr, 'rim', bone, False, 6)
bell(GC, 6, [(.016, GR + .046), (.070, GR + .022), (.140, GR * .925), (.200, GR * .815), (.262, GR * .735)], .5, 'husk', 'platein', 'orb0', tip=.085); bell(GC, 6, [(.014, GR + .062), (.040, GR + .048), (.084, GR + .022), (.128, GR * .985)], .0, 'husk', 'platein', 'orb0', tip=.045, rimr=.0040)
bell(GC, 6, [(.012, GR + .026), (.050, GR + .010), (.105, GR * .945), (.150, GR * .880)], .5, 'husk', 'platein', 'orb0', up=-1., tip=.050, rimr=.0040); K.tube(GC - V(0, 1, 0) * np.linspace(GR + .012, GR + .090, 10)[:, None] + V(1e-5, 0, 0), [.018, .016, .009, .001], 'rim', 'orb0', False, 10)
a = np.linspace(0, 2 * PI, 49); K.tube(GC + V(0, GR + .126, 0) + np.stack([.070 * np.sin(a), -.070 * np.cos(a), 0 * a], 1), .0125, 'ring_', 'orb0', False, 12)   # the handle
ST = catmull([at(.95), at(1.), V(.004, .816, -.034), V(.008, .778, -.026), V(.004, .748, .010), V(-.030, .727, .036), V(-.056, .706, .000), V(-.012, .694, -.052), V(.052, .680, -.020), V(.044, .662, .044), V(-.020, .650, .066), V(-.060, .640, .040)], 60); K.tube(ST, [.004, .0150, .0125, .0110, .0100, .0095, .0090, .0085, .0080, .0070, .0055, .0010], 'rays', 'orb0', False, 8)
for j, sd, L_ in ((17, 1, .060), (33, -1, .070), (46, 1, .055)): q = ST[j]; o = unit(q - V(0, q[1], 0) + V(.01, .02, .01)); K.tube([q, q + o * L_ * .5 + V(0, .012, 0), q + o * L_ + V(.02 * sd, .034, 0), q + o * L_ * .9 + V(.03 * sd, .052, 0)], [.0055, .0040, .0028, .0006], 'rays', 'orb0', False, 6)
WL = -.095   # water level inside
K.globe(GC, GR * .972, 'sky', 'orb0', n=22, m=37, y0=0, y1=np.arccos(WL / GR), out=-1); rr_ = np.sqrt(GR ** 2 - WL ** 2) * .970; ra = np.linspace(0, 1, 16); lo = np.linspace(0, 2 * PI, 49)
K.sheet2(GC + np.stack([np.outer(ra, np.sin(lo)) * rr_, np.full((16, 49), WL), np.outer(ra, np.cos(lo)) * rr_], -1), ra[:, None], (lo / (2 * PI))[None, :] * np.ones((16, 1)), V(0, 1, 0), 'water', 'orb0'); K.globe(GC, GR * .974, 'water', 'orb0', n=12, m=37, y0=np.arccos(WL / GR), y1=PI, out=1, S=1.)
MC, MR = GC + V(0, -.040, 0), .086; K.globe(MC, MR, 'moon', 'orb0', n=22, m=31, y1=np.arccos((WL + .040) / MR))   # a star, sunk half into the water
for el, k_, L_, o_ in ((4, 9, .150, 0.), (32, 9, .105, .5), (56, 6, .150, .2), (88, 1, .185, 0.)):
    for i in range(k_):
        an = 2 * PI * (i + o_) / k_ + .62; d = V(np.cos(rad(el)) * np.sin(an), np.sin(rad(el)), np.cos(rad(el)) * np.cos(an)); K.tube([MC + d * MR * .86, MC + d * (MR + L_ * .34), MC + d * (MR + L_ * (1. if i % 2 == 0 else .62))], [.0150, .0052, .0005], 'rays', 'orb0', False, 6)
rg = np.random.default_rng(4)
for k in range(5):   # reeds in five loose groups, so the moon is seen between them
    for i in range(5):
        a = 2 * PI * (k + .30 * rg.uniform(-1, 1) + .10) / 5; r = rr_ * rg.uniform(.74, .93); p = GC + V(r * np.sin(a + .06 * i), WL - .002, r * np.cos(a + .06 * i)); hgt = min(rg.uniform(.10, .23), np.sqrt(max(GR ** 2 * .9 - r ** 2, 0)) - WL - .01); d = V(rg.uniform(-.3, .3), 1, rg.uniform(-.3, .3)); K.tube([p, p + d * V(.2, 1, .2) * hgt * .5, p + d * V(.9, 1, .9) * hgt], [.0046, .0036, .0006], 'reed', 'orb0', False, 5)
        if i == 1: q = p + d * V(.6, 1, .6) * hgt * .74; K.tube([q, q + d * .012, q + d * .026], [.0024, .0088, .0024], 'reed', 'orb0', False, 6)
for i in range(11): a = 2 * PI * i / 11 + rg.uniform(-.2, .2); r = rg.uniform(.170, .225); K.globe(GC + V(r * np.sin(a), rg.uniform(.010, .150), r * np.cos(a)), .0068, 'spark', 'orb0', n=6, m=8)
# ------------------------------------------------------------------ the question, still in the air: short, short, long
def stroke(P, r, bone, m=30): P = catmull([V(*p) for p in P], m); t = np.linspace(0, 1, m); K.tube(P, pch([0, .18, .5, .82, 1], [.0008, .72 * r, r, .72 * r, .0008])(t), 'ask', bone, False, 12)
ASK = [[(.150, 2.330, .930), (.120, 2.300, 1.010), (.085, 2.255, 1.075)], [(.045, 2.170, 1.145), (.005, 2.110, 1.180), (-.035, 2.040, 1.205)], [(-.080, 1.930, 1.225), (-.140, 1.790, 1.230), (-.195, 1.620, 1.200), (-.220, 1.440, 1.140), (-.205, 1.280, 1.060)]]
for i, (P, r) in enumerate(zip(ASK, (.033, .033, .037))): B(f'veil{i + 1}', 'root', V(*P[len(P) // 2])); stroke(P, r, f'veil{i + 1}', 20 if i < 2 else 44)
# ------------------------------------------------------------------ wing cases and wings
for s_ in 'LR': g = -1 if s_ == 'L' else 1; B('wa' + s_, 'chest', V(.085 * g, 1.85, -.13)); B('wb' + s_, 'chest', V(.095 * g, 1.795, -.17)); B('wc' + s_, 'chest', V(.095 * g, 1.750, -.19))
def sheet(p, d, n, L_, W, prof, m, a, bend=0., side=0., camber=.12, lead=1., trail=1., wave=0.):
    t = np.linspace(0, 1, m) ** .94; Xs = np.linspace(-1, 1, a); d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); q = np.cross(d, n); C = V(*p) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * np.sin(PI * t * .5) ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); N_ = unit3(n - T * (T * n).sum(1)[:, None]); Q = np.cross(T, N_); w = prof(t) * W
    return np.stack([C + Q * (w * x_ * (lead if x_ < 0 else trail))[:, None] + N_ * (camber * w * (.5 - x_ * x_) + wave * W * np.sin(t * 9 + 2) * abs(x_) * t)[:, None] for x_ in Xs]), t, Xs, n
G, t, Xs, n = sheet((.075, 1.850, -.125), (.50, .82, -.30), (-.30, .38, .87), .74, .112, pch([0, .06, .22, .50, .78, .93, 1], [.42, .70, .96, 1., .60, .24, .0]), 26, 13, bend=-.12, side=.14, camber=.62); K.grid(G, t, Xs, n, 'case', 'waR', True, 'casein', .010); K.tube(np.vstack([G[0], G[-1][::-1][1:]]), .0070, 'rim', 'waR', True, 6)
WINGS = [('wing', 'wb') + sheet((.085, 1.795, -.165), (.90, .36, -.24), (-.16, .42, .90), 1.32, .265, pch([0, .05, .18, .42, .66, .85, .95, 1], [.14, .32, .72, 1., .84, .40, .14, .0]), 44, 17, bend=-.10, side=-.12, camber=.18, lead=.70, trail=1.15, wave=.06), ('wing2', 'wc') + sheet((.085, 1.755, -.185), (.95, .02, -.36), (-.10, .50, .86), .80, .175, pch([0, .05, .20, .46, .70, .87, .96, 1], [.14, .34, .78, 1., .80, .38, .12, .0]), 34, 15, bend=-.10, side=.10, camber=.18, lead=.80, trail=1.10, wave=.06)]
def veins(t, x):
    ax = np.abs(x); mid = smooth(.044 * (1.12 - t), .018 * (1.12 - t), ax); k = 9.; ph = t * k - ax ** 1.35 * 1.7 - .12 * (x > 0); d = np.abs(ph - np.round(ph)) / k; sidev = smooth(.0066, .0024, d) * smooth(.98, .88, ax) * (t > .03); lp = smooth(.028, .010, np.abs(ax - .84 - .03 * np.cos(ph * 2 * PI))); return np.maximum.reduce([mid, sidev * .92, lp * .6])
PRISM = lambda u: ramp(['#ff6078', '#ff9a3c', '#ffdc50', '#6fe08c', '#46c2ee', '#7a74f4', '#cf68e4'], np.clip(np.ravel(u), 0, 1)).reshape(*np.shape(u), 3)
def beampic(S=512):
    """White-gold where it leaves the glass; the further it goes, the more it opens into its colours."""
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); q = np.abs(1 - 2 * y); C = mix(np.broadcast_to(X('#fff4c4'), (S, S, 3)), PRISM(y * 1.04 - .02), smooth(.02, .34, x)); C = mix(C, X('#fffbe6'), .70 * np.exp(-(q / .16) ** 2) * (1 - x) ** 1.2); st = .93 + .07 * np.cos(y * 44 + np.sin(x * 3) * 2)
    al = .82 * (1 - smooth(.35, 1., q)) * st * smooth(0., .05, x) * smooth(.90, .06, x) ** 1.15; return C, al, C * (.30 + .40 * (1 - x))[..., None]
BEAMS = [((-.02, .50, 1.), .62, .150), ((-.20, .17, 1.), .74, .165), ((-.36, -.110, 1.), 1.40, .270), ((1., .42, .30), .50, .130), ((1., .05, -.10), .60, .140), ((.62, -.02, -.90), 1.05, .230), ((-1., .30, -.20), .62, .150), ((-.55, .02, -1.), .90, .200)]   # each time short, short, long
GY = -.395
def groundpic(S=1024):
    """Rings of light run outwards below the lamp as on still water: thin, thin, broad. Every ring has the colours of the prism at its edge."""
    y, x = np.mgrid[0:S, 0:S] / (S - 1.) * 2 - 1; r = np.hypot(x, y); th = np.arctan2(x, y); wb = 1 + .006 * np.sin(th * 5) + .004 * np.sin(th * 9 + 1); nt = .20 * smooth(.85, .10, r); r1 = r * wb; C = mix(X('#ffe9a4'), X('#ffb870'), smooth(.1, .9, r)); gl = np.zeros((S, S)); al = nt.copy() 
    for r0, w0, k0 in ((.270, .014, .80), (.375, .014, .66), (.540, .060, .52)):
        d = (r1 - r0) / w0; m = np.exp(-np.abs(d) ** 2.2) * k0; C = mix(C, mix(X('#ffd964'), PRISM(np.clip(.5 + d * .40, 0, 1)), smooth(.25, .8, np.abs(d))), np.clip(m * 1.15, 0, 1)); gl = np.maximum(gl, m); al = np.maximum(al, m)
    pt = smooth(.30, .75, .5 + .5 * np.cos(th * 6)); al = al * smooth(1., .80, r); co = np.exp(-(r / (.120 + .05 * pt)) ** 2); C = mix(C, X('#ffe894'), .92 * co); gl = np.maximum(gl * (.70 + .30 * pt), co); al = np.maximum(al, .9 * co); return C, al.clip(0, .95), C * (gl * .75 * smooth(1., .8, r))[..., None]
def wingpic(S=1024):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); t = x; X2 = 1 - 2 * y; v1 = veins(t, X2); ax = np.abs(X2); rim = smooth(.92, .97, ax); C = ramp(['#1f5f80', '#6f9a82', '#ffae30', '#ffc648', '#ffe48c'], np.clip(.04 + .80 * t + .22 * ax ** 2, 0, 1).ravel()).reshape(S, S, 3); C = mix(C, PRISM(np.clip(.05 + .95 * ((t * 1.35 + .22 * X2) % 1), 0, 1)), .46 * smooth(.22, .62, t)); C = mix(C, X('#fff6cc'), np.maximum(v1 * .9, rim * .9)); cloud = noise3(np.c_[t.ravel() * 7, X2.ravel() * 2.2, 0 * t.ravel()], 1., 3).reshape(S, S)
    al = np.clip(.50 + .10 * smooth(.4, .7, cloud) + .12 * smooth(.3, .0, t) + .50 * v1 + .45 * rim, 0, .97); return C, al, C * (.12 + .16 * smooth(.3, 1., t) + .30 * v1 + .26 * rim)[..., None]
def glasspic(S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); lo_, la = x * 2 * PI, y * PI; C = np.broadcast_to(X('#dff7d0'), (S, S, 3)).copy(); al = np.full((S, S), .05); hi = np.zeros((S, S))
    for a0 in (.95, .95 + PI * .66, .95 + PI * 1.33): d = (lo_ - a0 + PI) % (2 * PI) - PI; hi = np.maximum(hi, smooth(.075, .035, np.abs(d + .16 * np.cos((la - 1.45) * 1.6))) * smooth(1.02, 1.20, la) * smooth(1.92, 1.72, la)); hi = np.maximum(hi, .9 * smooth(1.2, .7, np.hypot((d + .02) / .05, (la - 2.06) / .06)))
    C = mix(C, X('#ffffff'), hi); return C, np.maximum(al, hi * .75), C * (.10 + .5 * hi)[..., None]
def clearpart(name, G, u, w_, out, bone, pic, mirror, rough, one):
    a, m = G.shape[:2]; f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = G.reshape(-1, 3); out = np.broadcast_to(out, G.shape).reshape(-1, 3); nn = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)) + 1e-12).reshape(-1, 3); nn = nn * np.sign((nn * out).sum()); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * out[f[:, 0]]).sum() > 0 else f[:, ::-1]; uv = np.c_[np.tile(w_, a), np.repeat(u, m)] * .998 + .001; W = one(len(v), bone + ('R' if mirror else ''))
    if mirror: k = len(v); v, nn, uv, f, W = np.vstack([v, v * V(-1, 1, 1)]), np.vstack([nn, nn * V(-1, 1, 1)]), np.vstack([uv, uv]), np.vstack([f, f[:, ::-1] + k]), np.vstack([W, one(k, bone + 'L')])
    C, al, E = pic(); return dict(name=name, v=v, n=nn, uv=uv, f=f, w=W, color=Image.fromarray((np.dstack([srgb(C.clip(0, 1)), al]) * 255 + .5).astype(np.uint8), 'RGBA'), emit=Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8)), rough=rough, double=True)
def trim(q, lim=.03):
    """Leave out the faces where the picture is empty, so an invisible sheet cannot lie on the floor."""
    al = np.asarray(q['color'])[..., 3] / 255.; S = al.shape[0]; al = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * int(S / 90) + 1))) / 255.; u = np.clip((q['uv'][q['f']].mean(1) * S).astype(int), 0, S - 1); f = q['f'][al[u[:, 1], u[:, 0]] > lim]; k, f = np.unique(f, return_inverse=True); q = dict(q); q.update({n: q[n][k] for n in ('v', 'n', 'uv', 'w')}); q['f'] = f.reshape(-1, 3); return q
def clears(bi, one):
    la, lo = np.linspace(.02, PI - .02, 24), np.linspace(0, 2 * PI, 41); D = np.stack([np.outer(np.sin(la), np.sin(lo)), np.outer(np.cos(la), np.ones(41)), np.outer(np.sin(la), np.cos(lo))], 2); bs = []
    for i, (d, L_, w1) in enumerate(BEAMS):
        d = unit(V(*d)); t = np.linspace(0, 1, 10); P = MC + V(0, .02, 0) + d * (GR * .70 + t * L_)[:, None]; q = unit(V(0, 1, 0) - d * d[1])
        for q_ in (q,): Xs = np.linspace(-1, 1, 5); G = np.stack([P + q_ * (lerp(.040, w1, t) * x_)[:, None] for x_ in Xs]); bs.append(clearpart('beam', G, (1 - Xs) / 2, t, np.cross(q_, d), 'orb0', beampic if not bs else (lambda: (np.zeros((2, 2, 3)), np.zeros((2, 2)), np.zeros((2, 2, 3)))), False, .9, one))
    k = np.cumsum([0] + [len(q['v']) for q in bs]); bm = dict(bs[0]); bm.update({n: np.vstack([q[n] for q in bs]) for n in ('v', 'n', 'uv', 'w')}); bm['f'] = np.vstack([q['f'] + k[i] for i, q in enumerate(bs)]); gx = np.linspace(-1, 1, 41); G = np.stack([np.stack([np.full(41, x_ * .92), np.full(41, GY), gx * .92], 1) for x_ in gx])
    return [bm, clearpart('glass', GC + D * GR, la / PI, lo / (2 * PI), D, 'orb0', glasspic, False, .10, one)] + [clearpart(nm, G_, (1 - x_) / 2, t_, n_, bn, wingpic, True, .5, one) for nm, bn, G_, t_, x_, n_ in WINGS]
B('perch', 'root', [0, 0, 0]); K.clears = clears; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + clears(bi, one), quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('glass', 'wing', 'wing2', 'beam', 'ground'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ------------------------------------------------------------------ colour
def lit(P, N): D = GC + V(0, .05, 0) - P; r = np.linalg.norm(D, axis=1); return (.25 + .75 * np.clip((N * D).sum(1) / (r + 1e-6), 0, 1)) / (1 + (r / .55) ** 3)
def leafmark(t, x, k=6., w=.020): ax = np.abs(x); ph = t * k - ax ** 1.3 * 1.1; return np.maximum(smooth(.040, .016, ax), smooth(w, w * .4, np.abs(ph - np.round(ph)) / k * 1.6) * smooth(.80, .60, ax))
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); x, y, z = q.T; big = noise3(P, 5., 3) - .5; fine = noise3(P, 60., 3) - .5; c_ = mix(X('#1a5670'), X('#0f3452'), smooth(-.2, .7, N[:, 1] + .6 * big)); c_ = mix(c_, X('#5a8f88'), .35 * smooth(.1, 1., -N[:, 1])); hm = .0010 * fine; ro = np.full(n, .62); em = np.zeros((n, 3)); 
    hd = smooth(.10, .17, P[:, 2]) * smooth(1.575, 1.62, P[:, 1]) * smooth(.36, .32, np.linalg.norm(q, axis=1)); fr_ = z > .0; fr2 = smooth(-.02, .06, z); fc = ramp(['#0c3044', '#16505f', '#237078', '#1d5c72', '#17486a', '#12395a'], np.clip((y + .21) / .34, 0, 1)); fc = mix(X('#1a5670'), fc, fr2)
    lw = np.interp(y, [.070, .095, .125, .165, .205], [.0, .012, .019, .012, .0]); lf = smooth(.0035, -.0035, x - lw) * fr_ * (y > .07); fc = mix(fc, X('#ffd968'), lf); em = em + X('#ffd45c') * (.40 * lf * hd)[:, None]; 
    c_ = mix(c_, fc, hd)
    ey = K.ball_; D = A - ey['c']; g = np.linalg.norm(D, axis=1) - ey['R']; rr = np.hypot(D @ ey['u'], D @ ey['v']) / ey['z']; ff = D @ ey['d'] > 0; c_ = mix(c_, mix(X('#0d3a4c'), X('#0f3452'), smooth(-.5, .5, D @ ey['v'] / ey['z'])), .75 * np.exp(-(rr / 1.42) ** 8) * ff * hd); ld = smooth(1.15, .8, g / (.021 * H)) * smooth(1.45, 1.30, rr) * ff; c_ = mix(c_, mix(X('#e9b45c'), X('#1f5c78'), smooth(-.35, .25, D @ ey['v'] / ey['z'])), ld); c_ = mix(c_, X('#0b2038'), smooth(1.12, 1.02, poly(D @ ey['u'] / ey['z'], D @ ey['v'] / ey['z'], ey['shape']) * 14 + 1) * ld)
    onm = np.zeros(n)
    for L_ in {}.values():
        L_ = [V(*w) for w in L_]; t1, d1 = kit.seg_d(A, L_[1], L_[2]); t2, d2 = kit.seg_d(A, L_[2], L_[3]); t0, d0 = kit.seg_d(A, L_[0], L_[1]); on = smooth(.034, .026, np.minimum(np.minimum(d0 + .004, d1), d2)) * smooth(.3, .6, np.where(d0 < np.minimum(d1, d2), t0, 1.)); u = np.where(d2 < d1, .55 + .45 * t2, .55 * t1); c_ = mix(c_, ramp(['#1a5670', '#4a8a84', '#eab85a', '#ffe9a0'], u), on); onm = np.maximum(onm, on)
        for j, wd in ((1, .0290), (2, .0205)): c_ = mix(c_, X('#ffe28a'), .9 * smooth(1.12, .95, np.linalg.norm(A - L_[j], axis=1) / wd))
    # the light also runs through the body: three fine lines on each side that swell and fade away, and the belly is lit from inside
    bd = (1 - hd) * (1 - np.clip(onm * 1.4, 0, 1)); r_ = np.hypot(A[:, 0], A[:, 1] - 1.765); k_ = np.arctan2(A[:, 0], 1.765 - A[:, 1]) / .46; kn = np.round(k_); dl = np.abs(k_ - kn) * .46 * r_; zc = (-P[:, 2] + .10 - .03 * kn) / (.22 - .02 * kn); sw = np.clip(1 - zc ** 2, 0, 1) * (kn >= 1) * (kn <= 4); gl = smooth(1.25, .75, dl / (.0062 * sw + 1e-5)) * bd * (sw > .02); hl = np.exp(-(dl / .022) ** 2) * sw * bd * (1 - gl); be = smooth(.10, .95, -N[:, 1]) * bd
    c_ = mix(c_, X('#f0b04a'), .62 * be); em = em + X('#ffab34') * (.34 * be)[:, None]; c_ = mix(c_, X('#ffcf62'), .40 * hl); em = em + X('#ffc24a') * (.22 * hl)[:, None]; c_ = mix(c_, X('#fff2b4'), gl); em = em + X('#ffe48a') * (.80 * gl)[:, None]
    return c_, hm, ro, em + X('#e8e86a') * (lit(P, N) * .40)[:, None] * (.25 + c_)
BODY = lambda u: ramp(['#0d2846', '#154560', '#24707a', '#7f9a62', '#eab04a', '#ffcf5a', '#ffe9a0'], np.clip(u, 0, 1))
def _hard(k, P, sv, N, ed):
    n = len(P); C, hm, ro, E = np.zeros((n, 3)), np.zeros(n), np.full(n, .60), np.zeros((n, 3)); nm = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm) - 1).astype(int); T = np.clip(sv - 2 * i, 0, 1); X1 = np.clip(K.sidev, 0, 1); L_ = X('#e8e86a')
    for j in np.unique(i):
        z = i == j; a = nm[j]; t, x, p, nn = T[z], X1[z], P[z], N[z]; big = noise3(p, 6., 3) - .5; fine = noise3(p, 70., 3) - .5; li = lit(p, nn); e_ = np.zeros((len(t), 3)); h_ = .0008 * fine
        if a == 'plate':
            th = x * PI; k6 = th / (2 * PI) * 6; b_ = np.zeros(len(t)); ix = np.clip(np.searchsorted(SB, t + .004, 'right') - 1, 0, 7); s0, s1 = np.array(SB)[ix], np.array(SB)[np.minimum(ix + 1, 8)]; b_ = np.clip((t - s0) / (s1 - s0), 0, 1.2); c_ = BODY(t * .92 + .05 * big); ph = (k6 + .5 * (ix % 2)) % 1; mid = smooth(.055, .015, np.abs(ph - .5)) * smooth(.1, .5, b_); notch = smooth(.10, .0, np.minimum(ph, 1 - ph)) * smooth(.4, 1., b_)
            c_ = mix(c_, BODY(t * .92 + .24), .75 * mid); c_ = c_ * (1 - .35 * notch)[:, None]; c_ = c_ * (1 - .40 * smooth(.30, .0, b_) * (ix > 0))[:, None]; c_ = mix(c_, BODY(t * .92 + .30), .55 * smooth(.62, 1.05, b_)); h_ -= .002 * mid
            wd = (ix > 0) & (ix < 7); ln = (s1 - s0) * PLEN; q1 = (b_ - .47) / np.where(ln > .2, .33, .22); q2 = (th - 1.36) * RP(np.clip(t, 0, 1)) / np.maximum(.030 * RP(s0) / .18, .008); m = smooth(1.15, .85, np.abs(q1) ** 1.7 + np.abs(q2) ** 1.7) * wd; hl = np.exp(-(np.maximum(0, np.abs(q1) ** 1.7 + np.abs(q2) ** 1.7 - 1)) / 1.2) * wd; c_ = mix(c_, X('#ffc84a'), .50 * hl * (1 - m)); c_ = mix(c_, X('#fff0a0'), m); e_ = X('#ffcf5a') * (.14 * hl * (1 - m))[:, None] + X('#ffe27a') * (.95 * m)[:, None] + c_ * (.55 * smooth(.62, 1., t))[:, None]
        elif a == 'platein': c_ = mix(X('#ffd45c'), X('#fff0a8'), smooth(.3, 1., t)); e_ = c_ * .42
        elif a in ('rim', 'ring_'): c_ = mix(X('#e8c25a'), X(CREAM), smooth(-.4, .5, nn[:, 1] + big)); e_ = L_ * (li * .15)[:, None] * c_; ro[z] = .5
        elif a in ('hood', 'hoodin'):
            rb = smooth(.034, .012, np.abs(x * 4 - np.round(x * 4)) / 4 * 1.6) * smooth(.04, .16, t) * smooth(1., .93, x); g_ = np.clip(1.05 * x ** 2.2 + .55 * smooth(.62, 1., t) + .25 * smooth(.16, .0, t), 0, 1); c_ = ramp(['#0d2846', '#164a64', '#3d7f80', '#d9a94e', '#ffcf62'], g_ + .10 * big); c_ = mix(c_, X('#ffd878'), .75 * rb); h_ += .0022 * rb; e_ = c_ * (.05 + .22 * g_ ** 2)[:, None] + X('#ffd45c') * (.10 * rb)[:, None]
            if a == 'hoodin': c_ = mix(X('#e8a63e'), X('#ffdf86'), smooth(.1, 1., x)); c_ = mix(c_, X('#b87428'), .5 * rb); e_ = c_ * .26
        elif a in ('case', 'casein'):
            rb = np.maximum(smooth(.040, .014, x), smooth(.030, .012, np.abs(x - .46 * np.sin(PI * np.clip(t, 0, 1)) ** .3)) * smooth(.04, .12, t) * smooth(.97, .85, t)); g_ = np.clip(.75 * x ** 2.5 + .75 * smooth(.45, 1., t), 0, 1); c_ = ramp(['#0d2846', '#164a64', '#3d7f80', '#d9a94e', '#ffcf62'], g_ + .10 * big); c_ = mix(c_, X('#ffd878'), .7 * rb); h_ += .0020 * rb; e_ = c_ * (.04 + .24 * g_ ** 2)[:, None] + X('#ffd45c') * (.10 * rb)[:, None]
            if a == 'casein': c_ = mix(c_, X('#ffcf62'), .45); e_ = e_ + c_ * .10
        elif a == 'husk': vv = smooth(.92, 1., x) + .0; c_ = ramp(['#12304e', '#1d5a70', '#d9a94e', '#ffd66e'], t ** 1.2); c_ = mix(c_, X('#ffe08a'), .6 * vv * smooth(.1, .5, t)); e_ = c_ * (.05 + .18 * t)[:, None]; h_ -= .0015 * vv
        elif a == 'shank':   # night blue to jade to gold; the gold line runs along the outer side from joint to joint
            c_ = ramp(['#123c58', '#1d6474', '#2f8580', '#8fae62', '#eab85a', '#ffe08a'], t ** 1.15 + .06 * big); ln = smooth(.085, .040, x + .03 * np.sin(t * 40)); hl = np.exp(-(x / .20) ** 2) * (1 - ln); c_ = c_ * (1 - .30 * smooth(.55, 1., x))[:, None]; c_ = mix(c_, X('#ffcf62'), .30 * hl); c_ = mix(c_, X('#fff0b0'), ln); e_ = X('#ffd45c') * (.10 * hl + .70 * ln)[:, None] + c_ * (.12 * smooth(.7, 1., t))[:, None]; h_ += .0008 * ln
        elif a == 'hair': c_ = mix(X('#c9b25a'), X('#fff0b8'), t); e_ = c_ * .22
        elif a == 'mask': md = smooth(.10, .03, x) * smooth(.98, .80, t) * smooth(.02, .12, t); sd_ = smooth(.030, .010, np.abs(((t * 9 - x ** 1.3 * 1.1) % 1) - .5) / 9 * 2.2) * smooth(.92, .75, x) * smooth(.95, .8, t) * smooth(.12, .3, t); c_ = ramp(['#1a6470', '#0f3f54', '#0a2a42', '#0c3448'], t + .10 * big); c_ = mix(c_, X('#2f8f8a'), .55 * smooth(.62, 1., x)); c_ = mix(c_, X('#3c9c90'), .40 * sd_); c_ = mix(c_, X('#7fc49a'), .60 * md); h_ += .0012 * md + .0006 * sd_; e_ = c_ * (.05 + .10 * md)[:, None]
        elif a == 'palp': c_ = ramp(['#1d6474', '#3d8f84', '#d9b45a', '#ffe9a0'], t); e_ = c_ * (.05 + .25 * t ** 2)[:, None]
        elif a == 'hole': c_ = X('#06182a') * np.ones((len(t), 1))
        elif a == 'ant': c_ = ramp(['#154560', '#24707a', '#eab04a', '#ffe08a'], t); jn = smooth(.86, .97, np.cos(t * 2 * PI * 26)) * (t < .97); c_ = mix(c_, X('#ffe08a'), .75 * jn); h_ += .0010 * jn; e_ = c_ * (.30 * smooth(.6, 1., t))[:, None]
        elif a == 'leaf': c_ = mix(X('#35a078'), X('#e6e86a'), t); c_ = mix(c_, X('#fff0b0'), .7 * smooth(.25, .05, x)); e_ = c_ * (.08 + .16 * t)[:, None]
        elif a == 'bead': c_ = X('#fff2a8') * np.ones((len(t), 1)); e_ = c_ * .9
        elif a == 'ask': c_ = mix(X('#ffe88a'), X('#ffc232'), smooth(.0, .9, np.abs(t * 2 - 1))); e_ = c_ * .85
        elif a == 'spark': c_ = X('#fff0a0') * np.ones((len(t), 1)); e_ = c_ * 1.0
        elif a == 'moon': dn = (p[:, 1] - MC[1]) / MR; cr = noise3(p, 26., 3); c_ = ramp(['#ffb648', '#ffd45c', '#ffeb98', '#fff8dc'], np.clip(.5 + .5 * dn, 0, 1)); c_ = c_ * (1 - .12 * smooth(.50, .62, cr))[:, None]; e_ = c_ * .90
        elif a == 'rays': c_ = mix(X('#fff6cc'), X('#ffcf62'), t); e_ = c_ * (.95 - .35 * t)[:, None]
        elif a == 'sky':
            up = np.clip((p[:, 1] - GC[1] - WL) / (GR - WL), 0, 1); c_ = ramp(['#ffe27a', '#f0c85a', '#7fae78', '#2a7a88', '#174f78', '#12285a'], up ** .85); lo_ = x * 2 * PI; hill = .060 + .028 * np.sin(lo_ * 3 + 1) + .018 * np.sin(lo_ * 7); hl = smooth(.012, -.006, up - hill); c_ = mix(c_, X('#0c3a44'), hl); e_ = c_ * (.62 * (1 - .8 * hl))[:, None]
        elif a == 'water':
            d_ = p - GC; r = np.hypot(d_[:, 0], d_[:, 2]); flat = d_[:, 1] > WL - .003; c_ = mix(X('#04202a'), X('#0d5a60'), smooth(.0, -.24, d_[:, 1])) if False else X('#05242f') * np.ones((len(t), 1)); lo_ = np.arctan2(d_[:, 0], d_[:, 2]); g_ = np.zeros(len(t))
            for a0 in np.arange(5) * 2 * PI / 5 + .62 + PI / 5:   # the moon's path on the water, broken into short, short, long
                da = (lo_ - a0 + PI) % (2 * PI) - PI; w_ = r * da; g_ = np.maximum.reduce([g_] + [smooth(1.15, .8, np.hypot((r - r0 - np.clip(r - r0, 0, ln)) / .0068, w_ / wd)) for r0, ln, wd in ((.150, 0, .024), (.176, 0, .028), (.205, .050, .032))])
            rp = .5 + .5 * np.cos(r * 330); c_ = mix(c_, X('#1b7a74'), .35 * rp * smooth(.24, .10, r)); c_ = mix(c_, X('#ffe27a'), g_ * flat); e_ = X('#ffd45c') * (.8 * g_ * flat)[:, None] + c_ * .10; low = ~flat; c_[low] = ramp(['#0a3844', '#0d5a60', '#2c9a80'], np.clip(-d_[low, 1] / GR, 0, 1)); e_[low] = c_[low] * .22; ro[z] = .30
        elif a == 'reed': c_ = X('#07303a') * np.ones((len(t), 1)); e_ = c_ * .1
        elif a == 'boat': c_ = mix(X('#0a2a34'), X('#8a5a24'), t); e_ = c_ * .1
        else: c_, h_, _, e_ = K._pal(K.pals[a], t, x, p, nn)
        C[z], hm[z], E[z] = c_, h_, e_
    return C, hm, ro, E
K._skin, K._hard = _skin, _hard
K.alive = .05; K.lift = 0.
K.pose = dict(root=[.0, 0, 0], chest=[.02, .04, 0], head=[.02, .26, .12], tail0=[.0, .02, 0], tail3=[0, .03, 0], orb0=[0, 0, .10], l0aR=[-.10, .05, .05], l0aL=[.12, .04, 0], l1aL=[.10, .06, 0], waR=[0, .04, .04], waL=[0, -.02, -.02])
from wonder import wonder   # the night in the lantern is a living one: its stars drift behind the moon. Rings of light spread on the ground below him as on still water
wonder(K, sky='night', window=['sky'], colors=['#061a3a', '#1f6f86', '#ffe9a0'], shed=['bead'], into='sparks', trace='ripples', power='moon', reach=.42)
K.save(res=.0060, tris=36000, head_tex=1.8)
