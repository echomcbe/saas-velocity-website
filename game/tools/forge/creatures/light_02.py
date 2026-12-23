"""LIGHT 2. LUCIOLANTERN, the firefly who asks the dark a question.

One idea: the whole insect is a hanging lantern that carries itself. It has just blinked, and now it holds perfectly still in the air and leans forward to see whether anyone answers.
Real animal: a firefly hovering at dusk. Body hung low under raised wing cases, a broad shield (pronotum) that hides the head like a hood, very large eyes, long antennae, soft lamp on the belly side of the tail, legs trailing. Exaggerated: the lamp.
Why light: it makes its own.
Habitat in the design (black channels and reed banks of Mirefen): the wings are leaf-thin and veined like leaves it sleeps on by day; the lamp window is the shape of a reed leaf; the dark brown cases with pale edges are the real beetle's.
Its ring: both antennae arch up from the hood and meet above it. That is the ring handle of the lantern.
Motif: the pointed leaf. Big: lamp window and wings. Medium: hood, wing cases. Small: eyes, claws, the rays of the star.
Flow: from the ring down over the hood, along the back plates, round to the star. Focus: eyes, then star, then ring.
Colour: 60 % dark warm brown, 30 % pale gold, 10 % star light, yellow to firefly green (the only thing that glows)."""
import sys, os, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
from scipy.ndimage import gaussian_filter1d
GLOW = '#d8e87a'
PI = np.pi; rad = np.radians; X_ = V(1, 0, 0); X = hexc; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float))
BR, MID, HONEY, PALE, STAR, GREEN = '#33210f', '#5c3a1a', '#b97f35', '#f6dfa0', '#ffe27a', '#b8f26a'

class Lamp(Beast):
    """A real eyeball in a socket, thin sheets for wing cases, and clear parts (glass, wings) that are written as see-through materials."""
    clear = []
    def eyeball(s, at, d, tilt, z, k, lid, sink=.0, hollow=(1.5, 1.3, .72), lift=.36, rim=(.0060, .0105), paint=None):
        b, H = s.b, s.H; d = unit(V(*d)); u = unit(np.cross(V(0, 1, 0), d)); v = np.cross(d, u); c, n = np.cos(rad(tilt)), np.sin(rad(tilt)); u, v = u * c + v * n, v * c - u * n; z = z * H; R = k * z; L = catmull(np.array([(x, y, 0) for x, y in lid + lid[:1]]), 36)[:-1, :2]
        o = s.drop(b.arrays(), s.h(*at)[None], d)[0]; c0 = o - d * (R + sink * H); b.cut('head', o + d * lift * z, np.array(hollow) * z, .020 * H, np.stack([u, v, d], 1)); b.ell('head', c0, [R - .003] * 3, .012 * H)
        s.ball_ = dict(c=c0, R=R, z=z, u=u, v=v, d=d, shape=L); s.eyepaint = paint; P = np.array([c0 + u * x * z + v * y * z + d * np.sqrt(R * R - (x * x + y * y) * z * z) for x, y in L]); r = lambda y: lerp(*rim, float(smooth(-.35, .45, y))) * H
        for i in range(len(P)): j = (i + 1) % len(P); b.cap('head', P[i], P[j], r(L[i, 1]), r(L[j, 1]), .009 * H)
        s.dec.append(dict(o=c0 + d * R, d=d, u=u, v=v, z=z * 1.1, shape=L, paint=None, bone='head'))
    def _eyes(s, iris, one, S=1024):
        e = s.ball_; nx, ny = 61, 45; X, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; k = e['R'] / e['z']; Z = np.sqrt(np.clip(k * k - X * X - Y * Y, .02, None)); D = e['u'] * X[:, None] + e['v'] * Y[:, None] + e['d'] * Z[:, None]; p = e['c'] + D * e['z']; n = unit3(D)
        ok = poly(X, Y, e['shape']) < .10; g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); g = g[ok[g].any(1)]; ix, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); p, n = p[ix], n[ix]; uv = np.c_[X[ix] / 3 + .5, .5 - Y[ix] / 2.2]
        q = np.cross(p[g[:, 1]] - p[g[:, 0]], p[g[:, 2]] - p[g[:, 0]]).sum(0); g = g if q @ e['d'] > 0 else g[:, ::-1]; m = V(-1, 1, 1); y, x = np.mgrid[0:S, 0:S] / (S - 1); C, E = s.eyepaint((x - .5) * 3, (.5 - y) * 2.2)
        col = Image.fromarray((np.dstack([srgb(C.clip(0, 1)), np.ones((S, S))]) * 255 + .5).astype(np.uint8), 'RGBA'); em = Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.28)
    def grid(s, G, S, X, n, pal, bone, mirror=True, back=None, th=.003, close=False):
        """A sheet from a grid of points G[a, m]. S: colour position along m, X: 0 middle .. 1 edge along a. back: palette of the other face (None: none)."""
        a, m = G.shape[:2]; nn = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))); sg = np.sign((nn * n).sum()) or 1.; nn = nn * sg; S = np.broadcast_to(S, (a, m)); X = np.broadcast_to(np.asarray(X)[:, None] if np.ndim(X) == 1 else X, (a, m)); o = (th * (1.02 - np.abs(X) ** 2))[..., None]
        f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])])
        for w, pl in ((1, pal), (-1, back)):
            if pl is None: continue
            v = (G + nn * o * w).reshape(-1, 3); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); g = f if (q * (nn * w).reshape(-1, 3)[f[:, 0]]).sum() > 0 else f[:, ::-1]; s.parts.append(((v, g, np.c_[S.ravel() * .9995 + 2 * s.T(pl), np.abs(X).ravel()]), 8, bone, mirror))
    def tube(s, P, r, pal, bone, mirror=True, seg=8, n=None, S=None):
        """A round line that follows points P exactly. r: number or list."""
        P = np.asarray(P, float); m = len(P); T = unit3(np.gradient(P, axis=0)); R = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, np.size(r)), np.ravel(r)); u = np.cross(T[0], V(.3, .5, .81)); F_ = []
        for t in T: u = unit(u - t * (u @ t)); F_.append((u, np.cross(t, u)))
        a = np.arange(seg) / seg * 2 * PI; v = np.concatenate([P[i] + R[i] * (np.outer(np.cos(a), F_[i][0]) + np.outer(np.sin(a), F_[i][1])) for i in range(m)]); f = np.array([t for i in range(m - 1) for j in range(seg) for t in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])])
        q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f[:, 0]] - P[f[:, 0] // seg])).sum() > 0 else f[:, ::-1]; S = np.linspace(0, 1, m) if S is None else S; s.parts.append(((v, f, np.c_[np.repeat(S, seg) * .9995 + 2 * s.T(pal), np.zeros(len(v))]), 8, bone, mirror))
K = Lamp('light_02'); b = K.b; B = b.bone
for n_, c_, kw in (('shell', [BR], {}), ('inner', ['#ffd860'], {}), ('star', ['#fffbe8', '#ffe88a'], {}), ('rim', [PALE], {}), ('hood', [BR], {}), ('hoodin', [HONEY], {}), ('case', [BR], {}), ('casein', [MID], {}), ('ant', [BR], {}), ('bead', ['#fff7d6'], {}), ('claw', ['#4a2e14', '#1d1108'], {}), ('jawp', [MID, '#1d1108'], {}), ('down', ['#8a5a24', '#d9a24c', '#f6dfa0'], {}), ('vein', [HONEY, PALE], {})): K.pal(n_, c_, rough=.62, **kw)

# ------------------------------------------------------------------ skeleton
H = .74; hc = V(0, 1.375, .295); c = V(0, 1.28, -.02); K.H, K.hc, K.S, K.L = H, hc, 1.3, .4; h = K.h
LP = catmull([V(0, 1.13, -.20), V(0, .95, -.32), V(0, .72, -.35), V(0, .50, -.26), V(0, .35, -.09)], 200); LT = unit3(np.gradient(LP, axis=0)); at = lambda s_: (LP[int(np.clip(s_, 0, 1) * 199)], LT[int(np.clip(s_, 0, 1) * 199)])
K.nk, K.nb, K.tail = [hc], c, [LP[60], LP[199]]
B('root', None, [0, 0, 0]); B('chest', 'root', c); B('head', 'chest', V(0, 1.33, .13)); B('jaw', 'head', h(0, -.13, .12)); B('halo', 'head', h(0, .10, .22)); B('tail0', 'chest', V(0, 1.17, -.18)); B('tail1', 'tail0', at(.12)[0])
# ------------------------------------------------------------------ body: soft and rounded where legs, wings and lamp join
b.ell('chest', c, [.150, .135, .195], .06, rot(8)); b.ell('chest', V(0, 1.215, -.165), [.140, .130, .135], .06); b.cap('tail0', V(0, 1.18, -.18), LP[14], .115, .098, .05); b.cap('chest', c + V(0, .02, .10), hc + V(0, -.01, -.06), .110, .110, .05)
for x_, y_, z_ in ((.070, 1.185, .100), (.098, 1.165, -.02), (.094, 1.140, -.140)): b.ell('chest', V(x_, y_, z_), [.040, .036, .044], .03)   # hips
# ------------------------------------------------------------------ head
e, cc = K._e, K._c
e('head', (0, .020, -.030), (.225, .190, .210), .05); e('head', (0, -.030, .060), (.180, .130, .108), .06); e('head', (0, -.128, .088), (.098, .052, .058), .045); e('head', (.100, .108, .104), (.112, .032, .074), .045); K.nz = .25   # round skull, broad flat brow plate, a short jaw right under it
def eyepaint(x, y):
    """Gold round a wide dark pupil, green light from the lamp below, fine honeycomb at the edge as in a real compound eye. The highlight is a small star: it sees its own lamp in everything."""
    S = x.shape; dx, dy = x - .06, y + .02; r = np.hypot(dx, dy) / .80; C = ramp(['#fff0a0', '#ffc83c', '#c97a18', '#3a1c08', '#150903'], np.clip((r.ravel() - .34) / .66, 0, 1)).reshape(*S, 3)
    k = 11.; a1, a2, a3 = [np.cos(2 * PI * k * (dx * np.cos(t) + dy * np.sin(t))) for t in (0, PI / 3, 2 * PI / 3)]; hx = smooth(-.9, .2, a1 + a2 + a3); C = C * (1 - .26 * (1 - hx) * smooth(.45, .75, r))[..., None]
    C = mix(C, X('#c6f070'), .55 * np.exp(-((dx / .60) ** 2 + ((dy + .60) / .22) ** 2))); C = C * (1 - .55 * smooth(.16, .60, y))[..., None]; pu = smooth(.50, .455, r); C = mix(C, X('#140803'), pu); C = mix(C, X('#5a2c0c'), .7 * np.exp(-((dx / .22) ** 2 + ((dy + .26) / .10) ** 2)) * pu)
    q = np.abs(np.stack([x + .16, y - .16])); st = smooth(1.06, .86, (q[0] / .22) ** .55 + (q[1] / .25) ** .55); C = mix(C, X('#ffffff'), st); C = mix(C, X('#fff6d8'), .8 * smooth(1.2, .7, np.hypot((x - .25) / .055, (y + .24) / .055))); E = C * (.10 + .30 * smooth(.95, .6, r) * (1 - pu))[..., None]; E = mix(E, X('#ffffff') * .8, st); lo = np.interp(x, [-1.04, -.74, -.18, .42, .92, 1.13], [-.20, -.50, -.64, -.54, -.22, .20]); o = np.maximum(smooth(.05, .13, lo - y), smooth(1.12, 1.20, np.abs(x))); return mix(C, X('#1a0e05'), o), E * (1 - o)[..., None]   # dark wherever the lids cover it
K.eyeball((.156, -.004, .104), (.66, .02, .75), 4, .118, 1.20, [(-1.04, -.20), (-.74, .24), (-.20, .52), (.38, .58), (.88, .44), (1.13, .20), (.92, -.22), (.42, -.54), (-.18, -.64), (-.74, -.50)], sink=-.006, hollow=(1.34, 1.06, .70), lift=.40, rim=(.0065, .0145), paint=eyepaint)
# ------------------------------------------------------------------ legs: thigh, shin and a jointed foot, hanging as they do in the air
LEG = dict(l0=[(.070, 1.185, .110), (.215, 1.205, .205), (.172, 1.070, .345), (.110, 1.045, .435)], l1=[(.100, 1.165, -.02), (.315, 1.185, .045), (.440, .965, .085), (.450, .815, .140)], l2=[(.096, 1.140, -.140), (.300, 1.080, -.165), (.450, .800, -.225), (.440, .635, -.170)])
for n_, P in LEG.items():
    P = K.limb(n_, 'chest', P, [.0270, .0180, .0100, .0068], None, bulge=(1.25, 1.10), k=.025); d = unit(P[3] - P[2])
    for i in range(3): b.ell(n_ + 'cR', lerp(P[2], P[3], .22 + .32 * i), [.0112 - .001 * i, .020, .0112 - .001 * i], .003, align(d))
    b.ell(n_ + 'aR', P[1], [.0205, .0205, .0205], .010)
K.freeze()
for n_, P in LEG.items():
    P = [V(*q) for q in P]; d = unit(P[3] - P[2]); sd = unit(np.cross(d, V(.2, .3, 1.)))
    for g in (1, -1): K.hard2([P[3] - d * .008, P[3] + d * .016 + sd * g * .011, P[3] + d * .032 + sd * g * .009 - V(0, .008, 0)], [.0052, .0042, .0006], 'claw', n_ + 'cR', n=9, seg=8)
    q = lerp(P[1], P[2], .93); o = unit(np.cross(P[2] - P[1], V(0, 0, 1))); [K.hard2([q, q + unit(P[2] - P[1]) * .030 + o * g * .016, q + unit(P[2] - P[1]) * .052 + o * g * .020], [.0050, .0036, .0006], 'claw', n_ + 'bR', n=7, seg=6) for g in (1, -1)]
# ------------------------------------------------------------------ mouth: two small closed mandibles and a pair of feelers
K.hard2([h(.050, -.150, .112), h(.060, -.180, .136), h(.040, -.206, .150), h(.006, -.212, .150)], np.array([.0150, .0145, .0095, .0013]) * H, 'jawp', 'jaw', n=16, seg=10); K.hard2([h(.082, -.136, .102), h(.108, -.170, .124), h(.106, -.210, .134)], np.array([.0078, .0076, .0012]) * H, 'jawp', 'jaw', n=10, seg=8)
# ------------------------------------------------------------------ the hood: the beetle's own neck shield, shaped like the cap of a lantern
HC = catmull([V(0, 1.352, -.285), V(0, 1.515, -.095), V(0, 1.592, .130), V(0, 1.582, .340), V(0, 1.532, .505), V(0, 1.500, .600)], 60); hv = np.linspace(0, 1, 40) ** .92; HWp = pch([0, .10, .30, .50, .68, .84, .93, .98, 1], [.128, .205, .250, .250, .212, .146, .092, .046, .0]); HDp = pch([0, .15, .40, .54, .66, .78, 1], [.10, .215, .262, .215, .105, .040, .0])
def hoodpt(u, v, off=0.):
    p = bez(HC, v); w = HWp(v); au = np.abs(u); fl = .017 * smooth(.76, 1., au) * np.clip(w / .16, 0, 1); ph = au * 1.68; return np.stack([np.sign(u) * (w * np.sin(ph) + fl), p[..., 1] - HDp(v) * (1 - np.cos(ph)) + .006 * smooth(.76, 1., au) + off, p[..., 2] + .035 * au ** 2 * smooth(.1, .5, v) * smooth(.95, .6, v)], -1)
HU = np.linspace(-1, 1, 33); G = hoodpt(HU[:, None], hv[None, :]); K.grid(G, hv, HU, V(0, 1, .1), 'hood', 'head', False, 'hoodin', .011)
E1 = np.vstack([hoodpt(np.linspace(0, 1, 14)[:-1], 0. * np.ones(13)), hoodpt(np.ones(90), 1 - np.linspace(1, 0, 90) ** 1.6)]); E1 = np.vstack([E1, (E1 * V(-1, 1, 1))[::-1][1:]]); q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(E1, axis=0), axis=1))]; E1 = np.stack([gaussian_filter1d(np.interp(np.linspace(0, q[-1], 170), q, E1[:, k]), 1.4, mode='nearest') for k in range(3)], 1); K.tube(E1, .0100, 'rim', 'head', False)
# ------------------------------------------------------------------ the ring handle: two antennae that meet
AN = catmull([h(.048, .098, .185), V(.060, 1.462, .530), V(.140, 1.505, .570), V(.232, 1.600, .515), V(.282, 1.765, .440), V(.240, 1.935, .385), V(.118, 2.040, .355), V(.004, 2.056, .350)], 133); t = np.linspace(0, 1, 133); sg = (t * 11) % 1
K.tube(AN, lerp(.0150, .0080, t) * (.74 + .46 * sg ** 1.5) * smooth(1.02, .97, t) + .001, 'ant', 'halo', True, 14); K.ball(V(0, 2.054, .350), .021, 'bead', 'halo', False)
# ------------------------------------------------------------------ the lamp: back plates like a cupped hand round a leaf-shaped window
RP = pch([0, .10, .24, .45, .62, .80, .92, 1.], [.098, .152, .214, .246, .238, .180, .098, .012]); WA = lambda s_: 1.42 * np.sin(PI * np.clip((s_ - .07) / .88, 0, 1)) ** 1.22; XF = 1.04
def lamp(s_, th, r):
    i = np.clip(np.asarray(s_) * 199, 0, 199); j = np.minimum(i.astype(int), 198); P = LP[j] + (LP[j + 1] - LP[j]) * (i - j)[..., None]; T = unit3(LT[j]); F_ = np.cross(np.broadcast_to(X_, T.shape), T); F_ = F_ * np.sign(F_[..., 2:3] + 1e-9); return P + (F_ * np.cos(th)[..., None] + X_ * XF * np.sin(th)[..., None]) * np.asarray(r)[..., None]
SB = [0, .15, .31, .47, .63, .78, 1.]; ss = np.concatenate([np.r_[SB[i] + (.0015 if i else 0), np.linspace(SB[i], SB[i + 1], 11)[1:-1], SB[i + 1] - (.0015 if i < 5 else 0)] for i in range(6)]); fr = np.array([(q - SB[k]) / (SB[k + 1] - SB[k]) for q in ss for k in [min(5, np.searchsorted(SB, q, 'right') - 1)]]); u = np.linspace(0, 1, 41)
TH = WA(ss)[None, :] + (2 * PI - 2 * WA(ss))[None, :] * u[:, None]; SS_ = np.broadcast_to(ss, TH.shape); taper = smooth(1., .90, ss); G = lamp(SS_, TH, np.broadcast_to(RP(ss) + (.026 * fr ** 1.7 - .004) * taper, TH.shape)); nF = V(0, .1, -1)
def solid(G, S, Xv, out, pal):
    a, m = G.shape[:2]; f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = G.reshape(-1, 3); C = np.broadcast_to(LP[(np.asarray(S) * 199).astype(int)], (a, m, 3)).reshape(-1, 3); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); g = f if (q * (v - C)[f[:, 0]]).sum() * out > 0 else f[:, ::-1]; K.parts.append(((v, g, np.c_[np.tile(np.asarray(S), a) * .9995 + 2 * K.T(pal), np.repeat(Xv, m)]), 8, 'tail1', False))
solid(G, ss, np.abs(u * 2 - 1), 1, 'shell')
si = np.linspace(.03, .97, 40); TI = WA(si)[None, :] + (2 * PI - 2 * WA(si))[None, :] * u[:, None]; solid(lamp(np.broadcast_to(si, TI.shape), TI, np.broadcast_to(RP(si) * .90 - .004, TI.shape)), si, np.abs(u * 2 - 1), -1, 'inner')
sr = np.linspace(.0705, .9495, 80); K.tube(lamp(sr, WA(sr), RP(sr) + .004), [.007, .0125, .0135, .0125, .007], 'rim', 'tail1', True)
for s0, dip in ((.270, .045), (.735, -.045)):   # two ribs of the window, curved like leaf veins
    q = np.linspace(0, 1, 25); wv = float(WA(s0)); sv = s0 + dip * (1 - q) ** 1.5; K.tube(lamp(sv, q * WA(sv) * .995, RP(sv) * .985), [.0062, .0058, .0070], 'vein', 'tail1', True, 7)
# the star
SC, ST = at(.50); SF = np.cross(X_, ST); SF = SF * np.sign(SF[2]); SC = SC + SF * .030
def star(r1, r2, p1=.62, p2=.62, n=49, m=64):
    la = np.linspace(-PI / 2, PI / 2, n); lo = np.arange(m) / m * 2 * PI; D = np.stack([np.outer(np.cos(la), np.cos(lo)), np.outer(np.sin(la), np.ones(m)), np.outer(np.cos(la), np.sin(lo))], 2).reshape(-1, 3); q = np.abs(D); a = r1 / (((q / V(.80, 1.18, .62)) ** p1).sum(1)) ** (1 / p1); r = (a ** 5 + r2 ** 5) ** .2
    f = np.array([t for i in range(n - 1) for j in range(m) for t in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]); return D * r[:, None], f, r
v, f, r_ = star(.230, .050, .50); v = SC + v[:, :1] * X_ - v[:, 1:2] * ST + v[:, 2:] * SF; f = f if np.cross(v[f[1500, 1]] - v[f[1500, 0]], v[f[1500, 2]] - v[f[1500, 0]]) @ (v[f[1500, 0]] - SC) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.clip(r_ / .22, 0, 1) * .9995 + 2 * K.T('star'), np.zeros(len(v))]), 8, 'tail1', False))
# ------------------------------------------------------------------ wing cases: raised out of the way, dark leaves with a pale edge
for s_ in 'LR': g = -1 if s_ == 'L' else 1; B('wa' + s_, 'chest', V(.085 * g, 1.40, -.13)); B('wb' + s_, 'chest', V(.095 * g, 1.345, -.17))
def sheet(p, d, n, L_, W, prof, m, a, bend=0., side=0., camber=.12, lead=1., trail=1., wave=0.):
    t = np.linspace(0, 1, m) ** .94; Xs = np.linspace(-1, 1, a); d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); q = np.cross(d, n); C = V(*p) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * np.sin(PI * t * .5) ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); N_ = unit3(n - T * (T * n).sum(1)[:, None]); Q = np.cross(T, N_); w = prof(t) * W
    return np.stack([C + Q * (w * x_ * (lead if x_ < 0 else trail))[:, None] + N_ * (camber * w * (.5 - x_ * x_) + wave * W * np.sin(t * 9 + 2) * abs(x_) * t)[:, None] for x_ in Xs]), t, Xs, n
G, t, Xs, n = sheet((.075, 1.395, -.125), (.56, .77, -.30), (-.30, .38, .87), .80, .118, pch([0, .06, .22, .50, .78, .93, 1], [.42, .70, .96, 1., .66, .30, .0]), 26, 13, bend=-.10, side=.10, camber=.62); K.grid(G, t, Xs, n, 'case', 'waR', True, 'casein', .010); K.tube(np.vstack([G[0], G[-1][::-1][1:]]), [.0085, .0085, .0085, .0085], 'rim', 'waR', True, 7)
# ------------------------------------------------------------------ hind wings: leaf-thin and gold, see-through
WG, wt, wx, wn = sheet((.085, 1.345, -.165), (.93, .27, -.20), (-.12, .42, .90), 1.16, .235, pch([0, .05, .18, .42, .68, .88, .97, 1], [.16, .34, .74, 1., .90, .52, .18, .0]), 40, 17, bend=-.06, side=-.10, camber=.16, lead=.72, trail=1.18, wave=.05)
def veins(t, x):
    """Leaf veins: a midrib, side veins that bend towards the tip and join near the edge, a fine net between them. Returns 0..1."""
    ax = np.abs(x); mid = smooth(.042 * (1.12 - t), .016 * (1.12 - t), ax); k = 11.; ph = t * k - ax ** 1.35 * 1.55 - .12 * (x > 0); d = np.abs(ph - np.round(ph)) / k; sidev = smooth(.0062, .0022, d) * smooth(.98, .88, ax) * (t > .03); lp = smooth(.028, .010, np.abs(ax - .86 - .025 * np.cos(ph * 2 * PI))); P = np.c_[t.ravel() * 12., x.ravel() * 2.6, 0 * t.ravel()]; ed = kit.cracks(P, .42, 5, .25, .05)[0].reshape(t.shape); return np.maximum.reduce([mid, sidev * .92, lp * .6]), ed * .55
def wingpic(S=1024):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); t = x; X2 = 1 - 2 * y; v1, v2 = veins(t, X2); ax = np.abs(X2); rim = smooth(.93, .97, ax); C = ramp(['#b0640c', '#e8991a', '#ffc234', '#ffe07a'], np.clip(.10 + .62 * t + .30 * ax, 0, 1).ravel()).reshape(S, S, 3); C = mix(C, X('#a9d94e'), .34 * smooth(.45, .05, t)); C = mix(C, X('#fff3bd'), np.maximum(v1 * .9, .5 * v2)); C = mix(C, X('#8a5a24'), .55 * v1 * smooth(.30, .0, t)); C = mix(C, X('#fff3c4'), rim * .9)
    al = np.clip(.52 + .08 * smooth(.6, 1., t) + .44 * v1 + .20 * v2 + .45 * rim + .35 * smooth(.14, .0, t), 0, .97); return C, al, C * (.13 + .20 * v1 + .16 * rim)[..., None]
def glasspic(S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); s_ = x; q = 1 - 2 * y; ed = np.maximum(np.abs(q), np.abs(s_ * 2 - 1) ** 3); C = mix(np.broadcast_to(X('#fff0a8'), (S, S, 3)), X('#a9dc4a'), smooth(.45, 1.0, ed)); al = .06 + .46 * smooth(.50, 1.02, ed); hi = smooth(.060, .030, np.abs(q + .42 + .10 * np.cos((s_ - .5) * PI))) * smooth(.22, .34, s_) * smooth(.70, .56, s_); hi = np.maximum(hi, .8 * smooth(1.2, .7, np.hypot((s_ - .74) / .022, (q + .40) / .060))); C = mix(C, X('#ffffff'), hi); al = np.maximum(al, hi * .80); return C, al, C * (.30 + .30 * smooth(.3, 1., ed) + .4 * hi)[..., None]
sg_ = np.linspace(.0702, .9498, 44); ug = np.linspace(-1, 1, 25); GG = lamp(np.broadcast_to(sg_, (25, 44)), ug[:, None] * WA(sg_)[None, :], np.broadcast_to(RP(sg_) * .985, (25, 44)))
def clearpart(name, G, u, w_, n, bone, pic, mirror, rough, bi, one):
    a, m = G.shape[:2]; f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = G.reshape(-1, 3); nn = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))).reshape(-1, 3); nn = nn * np.sign((nn * n).sum()); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]; uv = np.c_[np.tile(w_, a), np.repeat((1 - u) / 2, m)] * .998 + .001; W = one(len(v), bone + ('R' if mirror else ''))
    if mirror: k = len(v); v, nn, uv, f, W = np.vstack([v, v * V(-1, 1, 1)]), np.vstack([nn, nn * V(-1, 1, 1)]), np.vstack([uv, uv]), np.vstack([f, f[:, ::-1] + k]), np.vstack([W, one(k, bone + 'L')])
    C, al, E = pic(); return dict(name=name, v=v, n=nn, uv=uv, f=f, w=W, color=Image.fromarray((np.dstack([srgb(C.clip(0, 1)), al]) * 255 + .5).astype(np.uint8), 'RGBA'), emit=Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8)), rough=rough, double=True)
def clears(bi, one): return [clearpart('glass', GG, ug, sg_, (GG - LP[(sg_ * 199).astype(int)][None]).reshape(-1, 3), 'tail1', glasspic, False, .12, bi, one), clearpart('wing', WG, wx, wt, np.broadcast_to(wn, (WG.shape[0] * WG.shape[1], 3)), 'wb', wingpic, True, .55, bi, one)]
K.clears = clears; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + clears(bi, one), quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('glass', 'wing'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ------------------------------------------------------------------ colour
def lit(P, N):
    """Light of its own star on everything near it."""
    D = SC - P; r = np.linalg.norm(D, axis=1); return (.25 + .75 * np.clip((N * D).sum(1) / (r + 1e-6), 0, 1)) / (1 + (r / .30) ** 3)
def leafmark(t, x, k=6., w=.020): ax = np.abs(x); ph = t * k - ax ** 1.3 * 1.1; return np.maximum(smooth(.040, .016, ax), smooth(w, w * .4, np.abs(ph - np.round(ph)) / k * 1.6) * smooth(.80, .60, ax))
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); big = noise3(P, 5., 3) - .5; fine = noise3(P, 60., 3) - .5; c_ = mix(X(MID), X(BR), smooth(-.2, .7, N[:, 1] + .6 * big)); c_ = mix(c_, X('#8a5a24'), .45 * smooth(.0, .9, -N[:, 1] + .3 * big)); nk = np.linalg.norm((A - V(0, 1.25, .16)) / V(.12, .12, .10), axis=1); nk = nk + 2 * smooth(.050, .080, A[:, 0]); c_ = mix(c_, X('#a87434'), .7 * smooth(1.25, .7, nk)); c_ = c_ * (1 - .35 * smooth(1.6, .9, nk) * smooth(.30, .10, np.abs(((A[:, 1] * 24 - A[:, 2] * 12) % 1) - .5)))[:, None]; hm = .0012 * fine; ro = np.full(n, .64)
    hd = smooth(.12, .20, P[:, 2]) * smooth(1.15, 1.20, P[:, 1]) * smooth(.335, .300, np.linalg.norm(q, axis=1)) * smooth(-.235, -.200, q[:, 1]); yy = q[:, 1]; x_ = q[:, 0]; z_ = q[:, 2] > .02; fc = mix(X('#9a6224'), X('#5a3611'), smooth(-.06, .13, yy)); fc = mix(fc, X('#b87c36'), .8 * smooth(.0, -.10, yy))
    cr = yy + .098 - 1.3 * x_ ** 2; fc = mix(fc, X('#f2bd60'), smooth(-.003, -.012, cr) * smooth(.125, .105, x_) * z_); fc = mix(fc, X('#3a210d'), .85 * smooth(.0075, .0030, np.abs(cr + .002)) * smooth(.130, .110, x_) * z_)   # pale crescent above the jaws, with a clean seam
    lw = np.interp(yy, [-.075, -.05, .0, .06, .12, .165], [.0, .010, .021, .026, .016, .0]); fc = mix(fc, X('#f0c878'), smooth(.0035, -.0035, x_ - lw) * z_); fc = mix(fc, X('#6b4119'), .8 * smooth(.0045, .002, x_) * smooth(-.065, -.04, yy) * smooth(.15, .12, yy) * z_)   # one small leaf on the brow
    fc = mix(fc, X('#2a180a'), smooth(.0070, .0030, np.abs(yy + .158 - 1.0 * x_ ** 2)) * (q[:, 2] > .08) * (x_ < .085)); c_ = mix(c_, fc, hd)
    ey = K.ball_; D = A - ey['c']; g = np.linalg.norm(D, axis=1) - ey['R']; rr = np.hypot(D @ ey['u'], D @ ey['v']) / ey['z']; fr_ = (D @ ey['d'] > 0); c_ = mix(c_, X('#1c0f06'), smooth(1.15, .8, g / (.019 * H)) * smooth(1.7, 1.3, rr) * fr_); c_ = c_ * (1 - .45 * np.exp(-(rr / 1.45) ** 6) * fr_ * hd)[:, None]
    fl = smooth(.05, .11, A[:, 0]) * (1 - hd); c_ = mix(c_, mix(X('#6e4319'), X('#b0762e'), smooth(.55, -.75, N[:, 1] + .5 * big)), .85 * fl)   # flanks and legs in warm bronze, lighter below
    lg = np.zeros(n)   # legs: pale joints, dark feet
    for L_ in LEG.values():
        L_ = [V(*z) for z in L_]
        for j, wd in ((1, .0315), (2, .0225)): m = smooth(1.12, .95, np.linalg.norm(A - L_[j], axis=1) / wd); c_ = mix(c_, X('#d9a24c'), .85 * m)
        t_, d_ = kit.seg_d(A, L_[2], L_[3]); c_ = mix(c_, X('#24150a'), smooth(.024, .016, d_) * smooth(.15, .4, t_))
    em = X('#ffd45c') * (lit(P, N) * .55)[:, None]
    if False:
        m = K.furmap(P); on = m['on']; c2 = ramp(['#7a4c1c', '#cf9540', '#f3d48c'], np.clip(m['t'], 0, 1)); c2 = c2 * (1 - .40 * m['crease'])[:, None] * (1 - .08 * np.sin(m['x'] * 9 + m['id']))[:, None]; c_ = mix(c_, c2, on); hm = lerp(hm, .0008 * np.sin(m['x'] * 9), on)
    return c_, hm, ro, em * (.3 + c_ * 1.2)
def _hard(k, P, sv, N, ed):
    n = len(P); C, hm, ro, E = np.zeros((n, 3)), np.zeros(n), np.full(n, .62), np.zeros((n, 3)); nm = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm) - 1).astype(int); T = np.clip(sv - 2 * i, 0, 1); X1 = np.clip(K.sidev, 0, 1); L_ = X('#ffd45c')
    for j in np.unique(i):
        z = i == j; a = nm[j]; t, x, p, nn = T[z], X1[z], P[z], N[z]; big = noise3(p, 6., 3) - .5; fine = noise3(p, 70., 3) - .5; li = lit(p, nn); e_ = np.zeros((len(t), 3)); h_ = .0010 * fine
        if a == 'shell':
            f_ = np.array(t); b_ = np.zeros(len(t))
            for q in range(6): w = (t >= SB[q]) & (t <= SB[q + 1]); b_[w] = (t[w] - SB[q]) / (SB[q + 1] - SB[q])
            ck = mix(X(BR), X(MID), smooth(.1, .8, b_ + .5 * big)); ck = mix(ck, X('#8a5a24'), .6 * smooth(.5, .95, x)); ck = mix(ck, X(PALE), .88 * smooth(.86, .905, b_) * (t < .97)); v1 = leafmark(b_, 1 - x if False else x, 1., .0); mid = smooth(.030, .012, x); ck = mix(ck, X('#c08a40'), .55 * mid * smooth(.86, .80, b_)); ck = ck * (1 - .45 * smooth(.16, .0, b_) * (t > .1))[:, None]; h_ -= .003 * mid; c_ = ck; sm = smooth(.115, .02, b_) * (t > .1) * (t < .98); ck = mix(ck, X('#ffb93a'), sm); PL = np.linalg.norm(np.diff(LP, axis=0), axis=1).sum(); wide = RP(t) * (PI - WA(t)); dy_ = (b_ - .46) * PL * .16; dx_ = (x - .36) * wide; dt = np.maximum.reduce([smooth(1.2, .8, np.hypot(dx_ - o_ - np.clip(dx_ - o_, 0, ln), dy_) / .0112) for o_, ln in ((-.046, 0.), (-.010, 0.), (.026, .042))]) * (t > .13) * (t < SB[5]) * (wide > .16); ck = mix(ck, X('#2a180a'), .8 * smooth(.0, .3, dt)); ck = mix(ck, X('#ffe07a'), smooth(.35, .8, dt)); e_ = L_ * (li * .06)[:, None] + X('#ffb23a') * (.75 * sm + .80 * smooth(.35, .8, dt))[:, None]; c_ = ck
        elif a == 'inner': d_ = np.linalg.norm(p - SC, axis=1); q = smooth(.34, .12, d_); c_ = ramp(['#5c5a0e', '#c08a1c', '#ffc53a', '#ffeb98'], q); e_ = c_ * (.18 + .60 * q)[:, None]
        elif a == 'star': c_ = ramp(['#ffffff', '#fffbe0', '#ffe88a', '#ffd45c'], np.clip((t - .30) / .70, 0, 1)); e_ = c_ * 1.0
        elif a == 'rim': c_ = mix(X('#d9a24c'), X(PALE), smooth(-.4, .5, nn[:, 1] + big)); e_ = L_ * (li * .22)[:, None] * c_
        elif a == 'vein': c_ = mix(X('#7a4c1c'), X('#d9a24c'), smooth(.6, 1., t)); e_ = L_ * (li * .10)[:, None]
        elif a in ('hood', 'hoodin'):
            pale = mix(X('#e9b765'), X(PALE), smooth(.55, 1., x)); pale = mix(pale, X('#e08a4a'), .55 * smooth(1.2, .4, np.hypot((x - .56) / .20, (t - .36) / .26))); bd = .74 * np.sin(PI * np.clip((t + .10) / 1.02, 0, 1)) ** .72 * (1 - .22 * smooth(.35, .8, t)); mk = smooth(.045, -.025, x - bd) * smooth(.97, .90, t); vv = leafmark(t, x, 7., .013); dk = mix(X(BR), X('#5a3614'), smooth(-.2, .5, big + .3 * x)); dk = mix(dk, X('#c08a40'), .60 * vv); c_ = mix(pale, dk, mk); h_ += .0022 * vv * mk; h_ += .002 * mk
            if a == 'hoodin': c_ = mix(X('#c47a1e'), X('#f2b84e'), smooth(.2, 1., x)); e_ = X('#ffb63a') * .22 * c_
        elif a in ('case', 'casein'):
            vv = leafmark(t, x, 9., .014); c_ = mix(X(BR), X(MID), smooth(-.3, .6, big + .5 * t)); c_ = mix(c_, X('#b67c34'), .55 * vv); c_ = mix(c_, X(PALE), smooth(.80, .86, x + .10 * (1 - t) * 0)); h_ += .0022 * vv
            if a == 'casein': c_ = mix(c_, X('#a8702c'), .45)
            e_ = L_ * (li * .05)[:, None]
        elif a == 'ant': q = (t * 11) % 1; c_ = mix(X('#3a2411'), X('#6a441d'), q); c_ = mix(c_, X('#f0cf86'), smooth(.80, .90, q)); c_ = mix(c_, X('#ffe9a0'), smooth(.90, 1., t)); e_ = X('#ffe27a') * (.35 * smooth(.90, 1., t))[:, None]
        elif a == 'bead': c_ = mix(X('#ffe27a'), X('#fffbe8'), smooth(.2, .8, t)); e_ = c_ * .75
        else: q = K._pal(K.pals[a], t, x, p, nn); c_, h_, _, e_ = q
        C[z], hm[z], E[z] = c_, h_, e_
        if a in ('star', 'inner'): ro[z] = .8
    return C, hm, ro, E
K._skin, K._hard = _skin, _hard
K.alive = .05; K.lift = .34
K.pose = dict(root=[.0, 0, 0], chest=[.16, .06, 0], head=[-.02, .30, .17], tail0=[-.16, 0, 0], tail1=[-.20, -.05, 0], l0aR=[-.12, .06, .05], l0bR=[-.18, 0, 0], l0aL=[.14, .04, 0], l1aL=[.10, .08, 0], l2aR=[.08, -.05, 0], waR=[0, .04, .04], waL=[0, -.02, -.02])
K.save(res=.0060, tris=52000, head_tex=1.8)
