"""WATER 1, class lead. PLESIORA the plesiosaur, the Last of the Old Sea: a long-necked hunter of the ancient seas who carries the sea itself on its back.

Power: the singing throat, it calls the sea up: water climbs round her from below into the standing wave and three spheres circle her neck, Standing Crest and The Sea Comes Back.
ONE IDEA: it flies under water on four great sails and strikes like a heron from a wave it carries along: its neck is one half of a ring, the
breaking wave that grows out of its spine is the other half. Calm, royal, patient, very old, and still a hunter when it has to be.
REAL ANIMAL: neck longer than the body (made longer and prouder), small wedge head with interlocking fish-trap teeth, broad turtle-like trunk with
belly-rib plates, four wing-like flippers with many-jointed fingers (the beads in the fin rays), short tail with a fan. Dark back and pearl belly:
the colouring of an open-sea ambush hunter.
RING: the inner edge of the wave and the nape of the neck carry one line of light that closes to a circle.
MOTIF: the breaking wave. Big: neck and wave. Medium: sails, fan, plumes with hooked tips. Small: rows of torn breaking crests on neck and flank, no two alike, smaller towards the head, plates.
POSE: a real plesiosaur's underwater flight. Gliding and banking into a turn, front sails pressing down with the tips bent up by the water, rear
pair in the opposite phase, the neck leading the turn and the tail fan steering against it.
"""
import sys, os, io, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plans import *
import kit, hero, forge
from eyes import alive; from family import ball_socket
from scipy.ndimage import map_coordinates
GLOW = '#3f8f9f'; X = hexc; TAU = 6.283185
ABYSS, DEEP, TEAL, SEA, AQUA, FOAM, PEARL, SHADE, LIGHT = [X(q) for q in ('#062530', '#0a3a48', '#0f5a69', '#1b8c97', '#4fd3d6', '#c9f3ea', '#f4f0e2', '#8fc3c4', '#7dfff0')]
class Plesio(Beast):
    """Adds painted fins, colour that flows along the spine line, and fins that bend with their bones."""
    def _pal(s, p, t, x, P, N, wob=0.): return p['fn'](t, x, P, N) if p.get('fn') else super()._pal(p, t, x, P, N, wob)
    def furmap(s, P): s.fm = super().furmap(P); return s.fm
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .85; return e      # the wet highlight is painted; a glossy film would mirror the sky over the dark of the eye
    def _skin(s, P, N):
        """Wet skin, and the moving net of sunlight that shallow water throws on every back."""
        c, hm, ro, em = super()._skin(P, N); f = 1 - s.fm['on']; w = np.stack([noise3(P + o, 1.7, 2) for o in (0., 9.)], 1) - .5; Q = np.c_[P[:, 0] + .5 * w[:, 0], P[:, 1] * .45, P[:, 2] + .5 * w[:, 1]]
        l = .65 * smooth(.20, .0, cracks(Q, .21, 5, .5)[2]) ** 1.6 + .35 * smooth(.22, .0, cracks(Q + 3., .13, 9, .5)[2]) ** 1.6; l = l * smooth(.10, .75, N[:, 1]) * (1 - s.wet) * (1 - s.hd * .82); c = mix(c, AQUA * .9 + FOAM * .25, l * .23); return c, hm + s.rel * f, np.where(f > .5, lerp(.33 + .19 * s.hd, .27 + .10 * s.hd, s.wet), .36), em + s.em_ * f[:, None]
    def sail(s, rays, pal, bone, mirror=True, K_=6, T_=24, th=.012, rb=.010, rw=.17, sc=.10, skew=.7, bead=0, taper=.7, mid=0.):
        """Fin with real thickness: rays are curves from root to tip, raised fingers on both faces, the edge dips between them and hooks at every tip. Paint gets t (root to edge) and u (across)."""
        R = np.array([catmull([V(*q) for q in r], T_) for r in rays]); n = len(R); U = (n - 1) * K_ + 1; uu = np.linspace(0, n - 1, U); Q = np.stack([catmull(R[:, j], U) for j in range(T_)], 1); fr = np.clip(uu - np.floor(uu + 1e-6), 0, 1); tm = 1 - sc * np.sin(np.pi * fr ** skew) ** .8; tt = np.linspace(0, 1, T_) ** .9
        S = np.empty_like(Q)
        for i in range(U): k = tt * tm[i] * (T_ - 1); a = np.minimum(k.astype(int), T_ - 2); S[i] = Q[i, a] + (Q[i, a + 1] - Q[i, a]) * (k - a)[:, None]
        N = unit3(np.cross(np.gradient(S, axis=1), np.gradient(S, axis=0))); d = np.minimum(fr, 1 - fr); u1 = uu / (n - 1)
        h = (th * (1 - tt)[None] ** taper * (1 - mid + mid * np.sin(np.pi * u1)[:, None]) + rb * np.exp(-(d / rw) ** 2)[:, None] * (1 - .80 * tt)[None] * (1 + (.30 * np.cos(tt * bead * TAU)[None] if bead else 0.))) * smooth(1.0, .90, tt)[None] + .0014
        o0, o1 = unit3(S[0] - S[1]), unit3(S[-1] - S[-2]); S = np.concatenate([[S[0] + o0 * h[0][:, None], S[0] + o0 * h[0][:, None] * .75], S, [S[-1] + o1 * h[-1][:, None] * .75, S[-1] + o1 * h[-1][:, None]]]); N = np.concatenate([N[:1], N[:1], N, N[-1:], N[-1:]]); h = np.concatenate([h[:1] * 0, h[:1] * .66, h, h[-1:] * .66, h[-1:] * 0]); u1 = np.r_[0, 0, u1, 1, 1]; m = len(S)
        v = np.concatenate([(S + N * h[..., None]).reshape(-1, 3), (S - N * h[..., None]).reshape(-1, 3)]); i, j = np.meshgrid(np.arange(m - 1), np.arange(T_ - 1), indexing='ij'); a = (i * T_ + j).ravel(); f = np.concatenate([np.c_[a, a + T_, a + 1], np.c_[a + T_, a + T_ + 1, a + 1]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * N.reshape(-1, 3)[f[:, 0]]).sum() > 0 else f[:, ::-1]
        s.parts.append(((v, np.concatenate([f, f[:, ::-1] + m * T_]), np.c_[np.tile(np.tile(tt, m), 2) + 2 * s.T(pal), np.tile(np.repeat(u1, T_), 2)]), 8, bone, mirror)); return S
def iris(x, y, shape, **k):
    """The eye of an old sea giant: a deep iris with fine fibres and a dark outer ring, lit from below, the shadow of the brow on top, one wet highlight and its soft echo."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 120)[:-1, :2]).reshape(n); ix, iy, ir = .06, .02, .60; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; a = np.arctan2(dy, dx); fb = .5 + .5 * np.sin(a * 46 + 5 * np.sin(a * 7) + r * 3); f2 = .5 + .5 * np.sin(a * 23 + 2)
    I = ramp([X('#eafff4'), X('#7ff0e2'), X('#22b3ba'), X('#0b6c80'), X('#04303e')], np.clip(r, 0, 1).ravel() ** 1.15).reshape(*n, 3); I = I * (.80 + .30 * fb * smooth(.2, .7, r) + .10 * f2)[..., None]; I = mix(I, X('#c8fff0'), smooth(.20, -.55, dy) * smooth(1., .55, r) * .55); I = mix(I, X('#021119'), smooth(.86, 1.0, r)); W = mix(np.broadcast_to(X('#0b3f4c'), I.shape), X('#05222c'), smooth(1.0, 1.6, r)); c = mix(W, I, smooth(1.03, .97, r))
    pw = .232 * ir * np.clip(1 - (dy / (ir * .74)) ** 2, 0, 1) ** .62; pm = smooth(.018, -.010, np.abs(dx) - pw) * (np.abs(dy) < ir * .74); c = mix(c, X('#01090e'), pm); sh = smooth(-.34, -.02, d) * smooth(-.10, .30, y); c = c * (1 - .62 * sh)[..., None]; g = (smooth(1.0, .55, r) * (1 - pm) * (1 - .7 * sh))[..., None]; e = c * g * .50
    # no ring round the eye: the lid is skin and ends in skin colour, only a thin warm dark crease lies inside it
    lidc = mix(np.broadcast_to(mix(ABYSS, DEEP, .62), c.shape), mix(DEEP, TEAL, .35), smooth(-.02, .05, d)); inn = smooth(.018, -.030, d + .015); c = mix(lidc, c, inn); e = e * inn[..., None]; up = .030 + .022 * smooth(-.25, .25, y)
    return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=EYE_AT, pupil=(.235, .74), edge=.045)
EYE_AT = (ix_, iy_, ir_) = (.06, .02, .60)
hero.eye_paint = iris
K_ROOT = (-.12, 0, -.13); K = Plesio('water_01'); K.lift = .42; B = K.b.bone; b = K.b
# ------------------------------------------------ the spine line, tail to nape: z, y, half width, half height
ST = np.array([(-1.98, 1.34, .040, .060), (-1.66, 1.18, .085, .110), (-1.30, 1.08, .160, .150), (-.92, 1.04, .285, .215), (-.46, 1.06, .420, .290), (.02, 1.11, .470, .320), (.48, 1.21, .375, .300), (.88, 1.385, .245, .245), (1.118, 1.667, .176, .195), (1.218, 2.00, .146, .165), (1.170, 2.318, .130, .145), (1.045, 2.575, .120, .134), (1.010, 2.80, .116, .128), (1.075, 2.99, .116, .126), (1.21, 3.14, .118, .124)])
M_ = 3000; C = catmull(np.c_[np.zeros(len(ST)), ST[:, 1], ST[:, 0]], M_); q_ = np.linspace(0, len(ST) - 1, M_); CW, CH = PchipInterpolator(range(len(ST)), ST[:, 2])(q_), PchipInterpolator(range(len(ST)), ST[:, 3])(q_); CT = unit3(np.gradient(C, axis=0)); CU = np.c_[np.zeros(M_), CT[:, 2], -CT[:, 1]]; CR = (CW + CH) / 2; CS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
at = lambda z=None, y=None: int(np.argmin(np.abs(C[:, 2] - z) + (C[:, 1] > 1.5) * 9)) if y is None else int(np.argmin(np.abs(C[:, 1] - y) + (C[:, 2] < .7) * 9))
CHAIN = [('tail2', -9, -1.45), ('tail1', -1.45, -1.12), ('hips', -1.12, -.55), ('spine', -.55, .15), ('chest', .15, .71)]; NY = [1.30, 1.62, 1.92, 2.20, 2.46, 2.70, 2.90]
def boneof(j):
    z, y = C[j, 2], C[j, 1]
    if z > .70 or y > 1.5: return f'neck{max(0, sum(y > q for q in NY) - 1)}'
    return next(n for n, a, c in CHAIN if a <= z <= c)
B('root', None, [0, 0, 0]); B('spine', 'root', C[at(-.20)]); B('chest', 'spine', C[at(.30)]); B('hips', 'spine', C[at(-.55)]); B('tail1', 'hips', C[at(-1.12)]); B('tail2', 'tail1', C[at(-1.45)])
for i, y in enumerate(NY): B(f'neck{i}', 'chest' if i == 0 else f'neck{i-1}', C[at(y=y)] if i else C[at(.72)])
K.H = H = 1.0; K.hc = V(0, 3.285, 1.455); K.S, K.L = 1.2, 1.; K.nb = C[at(y=1.4)]; K.nk = [C[-1]]; K.tail = [C[0], C[0] - V(0, 0, .3)]; K.nline, K.bline = C[at(y=1.4):], C[::-1]
RC, RR = V(0, 2.10, .50), .555; pol = lambda a, r: RC + V(0, np.sin(np.radians(a)), np.cos(np.radians(a))) * r
B('wave0', 'chest', V(0, 1.40, -.38)); B('wave1', 'wave0', pol(172, .80)); B('wave2', 'wave1', pol(115, .74)); B('head', 'neck6', K.hc + V(0, -.05, -.16) * H); B('jaw', 'head', K.hc + V(0, -.10, .02) * H); h = K.h
g_ = np.linspace(0, M_ - 1, 66).astype(int)
for a, c in zip(g_[:-1], g_[1:]): b.slab(boneof((a + c) // 2), C[a], C[c], CW[a], CW[c], CU[(a + c) // 2], float((CH[a] + CH[c]) / (CW[a] + CW[c])), .07)
b.cap('neck6', C[-1], h(0, -.01, -.10), .118, .128, .07)
b.ell('chest', (.26, 1.14, .44), (.17, .15, .27), .14, rot(-14)); b.ell('hips', (.20, 1.03, -.74), (.14, .13, .22), .12); b.ell('chest', (0, 1.05, .46), (.17, .14, .34), .14, rot(-22))
# the wave's root: the spine swells into a low keel before the water leaves it
for (y0, z0, r0), (y1, z1, r1), t_ in (((1.22, -.34, .50), (1.45, -.25, .33), .20), ((1.45, -.25, .33), (1.66, -.18, .20), .19)): b.slab('wave0', V(0, y0, z0), V(0, y1, z1), r0, r1, V(1, 0, 0), t_, .10)
# ------------------------------------------------ flippers: a strong front edge like a wing arm
def flipper(n, parent, LE, TE, r, nr, pal, k=.6):
    L_, E_ = catmull([V(*q) for q in LE], 60), catmull([V(*q) for q in TE], 60); a, c, d = n + 'a', n + 'b', n + 'c'; K.pair(a, parent, L_[0]); K.pair(c, a, L_[20]); K.pair(d, c, L_[40]); rr = lambda i: float(np.interp(i / 59, np.linspace(0, 1, len(r)), r))
    for i in range(0, 57, 3): e = i + 3; b.slab((a if i < 20 else c if i < 40 else d) + 'R', L_[i], L_[e], rr(i), rr(e), V(0, 1, 0), k, .06 if i < 6 else .015)
    R = []
    for i in range(nr):
        f = i / (nr - 1); i0 = int(57 * (.80 * f + .20 * f ** 6)); p, e = L_[i0], E_[int(59 * f)]; T = unit(L_[min(59, i0 + 2)] - L_[i0]); l = np.linalg.norm(e - p); R.append([p, lerp(p, e, .36) + T * l * .15 * (1 - f * .6) + V(0, .035, 0), lerp(p, e, .72) + T * l * .10 * (1 - f * .6) + V(0, .020, 0), e])
    return L_, K.sail(R, pal, a + 'R', K_=5, th=.020, rb=.0145, rw=.17, sc=.13, bead=7, T_=22)
# ---- colour of the sails: dark at the arm, sea light toward the edge, three ripple lines and a foam rim that follow every curl
def sailpaint(n, dark=.0):
    def fn(t, u, P, N):
        d = np.abs(((u * n) + .5) % 1 - .5); ray = smooth(.17, .09, d); core = smooth(.07, .02, d); c = ramp([DEEP, TEAL, SEA, AQUA], t * 1.02); c = mix(c, ramp([ABYSS, DEEP, TEAL, SEA], t), ray * .85 * smooth(1., .86, t)); bd = .5 + .5 * np.cos(t * 7 * TAU); c = c * (1 - .30 * ray * (1 - bd) * smooth(.95, .7, t))[:, None]; c = mix(c, SEA, core * bd * .55 * smooth(.9, .6, t))
        for q, w, a in ((.66, .010, .45), (.765, .013, .7), (.855, .016, .9)): c = mix(c, FOAM, smooth(w * 1.5, w * .6, np.abs(t - q)) * a * (1 - ray * .6))
        c = mix(c, PEARL, smooth(.920, .945, t)); un = smooth(.05, -.25, N[:, 1]) * dark; c = mix(c, mix(c, FOAM, .45), un)
        return c, .0010 * core - .0012 * ray * (1 - bd), np.full(len(t), .5), c * (.05 * smooth(.4, .9, t))[:, None]
    return fn
for q in ('sailF', 'sailB', 'fan', 'wave', 'wave2', 'wave3', 'gill', 'keel'): K.pal(q, ['#0f5a69'])
FL, FS = flipper('f', 'chest', [(.24, 1.13, .47), (.66, 1.20, .64), (1.12, 1.22, .56), (1.58, 1.15, .22), (1.95, 1.02, -.36)], [(.34, 1.06, -.06), (.70, 1.05, -.16), (1.12, 1.05, -.30), (1.50, 1.03, -.52), (1.84, 1.00, -.62), (2.04, .98, -.58)], [.165, .135, .088, .086, .064, .036, .006], 12, 'sailF')
RL, RS = flipper('b', 'hips', [(.16, 1.02, -.70), (.46, 1.05, -.66), (.80, 1.04, -.80), (1.10, .98, -1.10), (1.32, .90, -1.50)], [(.18, .98, -1.06), (.42, .98, -1.16), (.72, .97, -1.32), (1.00, .95, -1.54), (1.24, .91, -1.67), (1.40, .88, -1.66)], [.130, .105, .068, .066, .048, .027, .005], 9, 'sailB')
K.pals['sailF']['fn'] = sailpaint(11, 1.); K.pals['sailB']['fn'] = sailpaint(8, 1.)
# ------------------------------------------------ head: long low wedge, hollow cheeks, eyes set high and forward
e_, c_ = K._e, K._c; sl = lambda bn, a, c, wa, wc, ha, hc_, k_: b.slab(bn, h(*a), h(*c), wa * H, wc * H, unit(np.cross(unit(h(*c) - h(*a)), V(1, 0, 0))) * -1, (ha + hc_) / (wa + wc), k_ * H)
e_('head', (0, .024, -.04), (.146, .126, .215), .06); e_('head', (0, .058, .120), (.090, .062, .180), .07); c_('head', (0, .052, .14), (0, -.012, .462), .056, .016, .07)          # skull, forehead, straight nose bridge
sl('head', (0, -.030, .08), (0, -.036, .32), .120, .084, .056, .050, .06); sl('head', (0, -.036, .32), (0, -.046, .490), .080, .034, .048, .028, .04); e_('head', (0, -.046, .500), (.030, .027, .030), .03); e_('head', (0, -.068, .514), (.021, .022, .018), .02); e_('head', (.022, -.010, .444), (.013, .014, .050), .020)   # upper jaw, one clean taper, soft hooked tip
sl('head', (0, -.080, .06), (0, -.086, .470), .114, .038, .040, .030, .03)                                                                                                       # lips meet
K.b.cut('head', h(.0310, .000, .464), np.array([.0080, .010, .022]) * H, .008 * H, rot(20, -14, 0))      # nostril set back, as in the real animal
BR = catmull([V(.024, .084, .290), V(.060, .098, .220), V(.096, .102, .132), V(.120, .092, .000), V(.128, .074, -.130)], 13); BW = np.interp(np.linspace(0, 1, 13), [0, .3, .6, .85, 1], [.006, .013, .017, .015, .007])
for i in range(12): b.slab('head', h(*BR[i]), h(*BR[i + 1]), BW[i] * H, BW[i + 1] * H, unit(V(-.55, 1, .15)), .66, .030 * H)      # a low brow, level from the front, that leaves the eyes free
c_('head', (.066, -.020, .300), (.142, -.018, .095), .012, .024, .035); c_('head', (.142, -.018, .095), (.142, -.022, -.070), .024, .022, .05); e_('head', (.100, -.060, -.050), (.052, .085, .115), .06)   # cheekbone and jaw muscle
sl('jaw', (0, -.102, .00), (0, -.106, .28), .108, .078, .035, .029, .04); sl('jaw', (0, -.108, .28), (0, -.106, .465), .078, .035, .032, .023, .03); e_('jaw', (0, -.108, .470), (.029, .024, .030), .025); e_('jaw', (.088, -.100, .02), (.038, .036, .110), .05); e_('neck6', (0, -.082, -.11), (.100, .066, .125), .07)
K.b.cut('head', h(.152, .034, .215), np.array([.040, .038, .080]) * H, .030 * H, rot(0, 24, 0)); K.b.cut('head', h(.128, -.056, .200), np.array([.030, .016, .085]) * H, .030 * H, rot(4, 20, 0)); K.nz = .53; K.nos = []; K.mouth(-.084, .110, .58, .0052, .22, 2.6); K.mz = (.128, K.mz[1])
ball_socket(K, (.108, .036, .215), (.64, .08, .77), .086, 11)
K.look('noble', at=(.108, .036, .215), look=(.64, .08, .77), size=.086, top='#0a7486', low='#a6fbee', slit=.17, tall=.88, tilt=11, lid=0, lash='#021219', pupil='#021016', glow=.70)
# the upper lid: a slim fold that starts at nothing in the inner corner, swells over the pupil and runs out behind the eye
E_ = K.dec[-1]; sh_ = np.array(E_['shape'], float); ends_ = np.interp(sh_[:, 0], [sh_[:, 0].min(), sh_[:, 0].max()], [sh_[np.argmin(sh_[:, 0]), 1], sh_[np.argmax(sh_[:, 0]), 1]]); E_['shape'] = np.c_[sh_[:, 0], np.where(sh_[:, 1] > ends_, ends_ + (sh_[:, 1] - ends_) * .80, sh_[:, 1])]; tp = E_['shape'][:int(np.argmax(E_['shape'][:, 0])) + 1]; tc = catmull(np.c_[tp, tp[:, 0] * 0], 15)[:, :2] + V(0, .165); tq = K.drop(b.arrays(), E_['o'] + (E_['u'] * tc[:, :1] + E_['v'] * tc[:, 1:]) * E_['z'], E_['d']); tr = np.interp(np.linspace(0, 1, 15), [0, .25, .6, 1], [.0025, .0085, .0125, .005]) * H
for i in range(1, 14): b.cap('head', tq[i] - E_['d'] * tr[i] * .3, tq[i + 1] - E_['d'] * tr[i + 1] * .3, tr[i], tr[i + 1], .012 * H)
K.freeze()
# ------------------------------------------------ the wave that grows out of the spine and breaks towards her head
def wave(n, th0, th1, top, foot=(.10, -1.02), ri=0., w0=1.):
    """Flow lines of a breaking wave: they leave the back in a fan, run side by side and end one after the other along the lip, exactly on the ring."""
    o = []
    for i in range(n):
        f = (i / (n - 1)) ** 1.12; e = lerp(th0, th1, f); P = [V(0, lerp(1.24, 1.10, f), lerp(foot[0], foot[1], f)), pol(219, RR + ri + .74 * w0 * f)]; P += [pol(a, RR + ri + top * f * g) for a, g in ((192, 1.30), (165, 1.12), (138, .98), (112, .84), (88, .66), (66, .42)) if a > e + 14]; o.append(P + [pol(e, RR + ri - .012 * f)])
    return o
def wavepaint(n, k=1.):
    def fn(t, u, P, N):
        w = u * n; d = np.abs((w + .5) % 1 - .5); g = np.clip(t * 1.15 - .12, 0, 1); c = ramp([DEEP, DEEP, TEAL, SEA], g); c = mix(c, ramp([DEEP, TEAL, SEA, mix(AQUA, FOAM, .35)], g), smooth(.75, .0, u)); wd = lerp(.05, .19, smooth(.25, .95, t)); ln = smooth(wd * 1.25, wd * .8, d); c = mix(c, mix(AQUA, FOAM, smooth(.4, .8, t)), ln * smooth(.16, .50, t) * .9)
        fo = smooth(.84, .92, t + .03 * np.cos(w * TAU)); c = mix(c, PEARL, fo); e = c * (.07 * smooth(.3, .9, t))[:, None]; rg = smooth(RR + .012, RR + .006, np.hypot(P[:, 1] - RC[1], P[:, 2] - RC[2])) * smooth(.09, .05, u) * smooth(.06, .12, t) * k; c = mix(c, LIGHT, rg); e = mix(e, LIGHT * .8, rg); return c, .0018 * ln - .0006, np.full(len(t), .40), e
    return fn
K.sail(wave(8, 96., 36., .36), 'wave', 'wave0', False, 5, 38, th=.120, rb=.014, rw=.22, sc=.05, skew=.6, taper=1.25, mid=.95); K.pals['wave']['fn'] = wavepaint(7)
# two smaller crests on each side peel off the same root, lower and lower: one breaking wave in three steps
def side(rays, tilt, dx, y0=1.42): Q = rot(0, 0, -tilt); O = V(0, y0, 0); return [[Q @ (q - O) * V(1, 1, 1) + O + V(dx, 0, 0) if q[1] > y0 else q + V(dx * .8, 0, 0) for q in r] for r in rays]
K.sail(side(wave(6, 150., 102., .25, (-.20, -.98), .150, .86), 11, .065), 'wave2', 'wave0', True, 4, 20, th=.060, rb=.010, rw=.22, sc=.07, skew=.6, taper=1.1, mid=.6); K.pals['wave2']['fn'] = wavepaint(5, 0.)
K.sail(side(wave(5, 181., 142., .19, (-.38, -.98), .235, .76), 23, .105), 'wave3', 'wave0', True, 4, 14, th=.045, rb=.008, rw=.22, sc=.08, skew=.6, taper=1.1, mid=.6); K.pals['wave3']['fn'] = wavepaint(4, 0.)
# the ring of light: a thin keel on the nape and back whose edge completes the circle that the wave begins
KR = []
for a in np.linspace(44, -146, 34): d = V(0, np.sin(np.radians(a)), np.cos(np.radians(a))); f_ = field(K.base, RC + d * np.linspace(.40, .90, 400)[:, None]); i = np.nonzero(f_ < 0)[0]; r0 = .40 + .5 * (i[0] if len(i) else 200) / 399; r1 = lerp(r0 - .004, min(RR - .012, r0 - .012), smooth(44, 26, a)); KR.append([RC + d * (r0 + .02), RC + d * lerp(r0, r1, .5), RC + d * r1])
def keelpaint(t, u, P, N): c = ramp([DEEP, TEAL, SEA], t); g = np.maximum(smooth(RR + .010, RR + .001, np.hypot(P[:, 1] - RC[1], P[:, 2] - RC[2])), smooth(.86, .93, t)); c = mix(c, LIGHT, g); return c, t * 0, np.full(len(t), .4), LIGHT * (g * .8)[:, None]
for i, bn in enumerate(['neck5', 'neck4', 'neck3', 'neck2', 'neck1', 'neck0', 'chest']):
    pass
K.sail(KR, 'keel', 'chest', False, 2, 5, th=.012, rb=0., sc=0., taper=.6); K.pals['keel']['fn'] = keelpaint
# foam claws along the breaking edge, each one hooks down into the ring
K.pal('foam', ['#c9f3ea', '#eef8f0', '#fffdf4'], glow=(.05, .10))
for i in range(11):
    f = (i + .5) / 11; a = lerp(97, 45, f); L_ = lerp(.12, .20, f) * (1. if i % 2 else .72); p = pol(a, RR + .022); d = V(0, -np.cos(np.radians(a)), np.sin(np.radians(a))); inn = -V(0, np.sin(np.radians(a)), np.cos(np.radians(a))); K.hard2([p - d * .10 - inn * .030, p - d * .01 - inn * .012, p + d * L_ * .42 + inn * L_ * .06, p + d * L_ * .72 + inn * L_ * .28, p + d * L_ * .80 + inn * L_ * .66], np.array([.002, .015, .020, .014, .0012]) * (.7 + .5 * f), 'foam', 'wave2', False, up=(1, 0, 0), n=11, seg=7)
# ------------------------------------------------ fan tail
fo = C[0]; F_ = []; NF = 11
for i in range(NF):
    f = i / (NF - 1); a = np.radians(lerp(-58, 66, f)); sb = np.interp(f, [0, .42, 1], [.26, .0, .52]); j = int(np.searchsorted(CS, sb)); ft, fu = -CT[j], CU[j]; sg = np.interp(f, [0, .42, 1], [-1, 0, 1]); p = C[j] + fu * sg * CH[j] * .6 + ft * -.03; l = np.interp(f, [0, .2, .45, .75, 1], [.62, .66, .60, .84, 1.02]); t0, u0 = -CT[0], CU[0]; d = t0 * np.cos(a) + u0 * np.sin(a); sw = ft * np.cos(a * .35) + fu * np.sin(a * .35); F_.append([p, p + unit(sw) * l * .34, p + unit(sw * .8 + d) * l * .70, p + unit(sw * .25 + d) * l])
K.sail(F_, 'fan', 'tail2', False, 5, 20, th=.022, rb=.012, sc=.11, bead=6); K.pals['fan']['fn'] = sailpaint(NF - 1)
# ------------------------------------------------ ordered plates: two rows that run from the crown over neck, shoulders and hips to the tail
K.pal('plate', ['#06303d', '#0e5c6b', '#2499a3'], rim='#8fe6e2', rimw=.20, glow=0., rough=.36); s_ = CS[-1] - .06; i = 0
while s_ > .30:
    r = CR[int(np.searchsorted(CS, s_))]
    for row, a in enumerate((.50, 1.02)):
        jj = int(np.searchsorted(CS, max(.2, s_ - row * .33 * r))); d = CU[jj] * np.cos(a) + V(np.sin(a), 0, 0); p, n = K.hit(C[jj], d, .8); q = r ** .85; K.lock(p, -CT[jj] + V(.05, 0, 0), n, (1.02 - .22 * row) * q * 1.12, (.30 - .04 * row) * q, boneof(jj), .07, .07, flat=.26, tint=K.T('plate'))
    s_ -= .62 * r ** .85; i += 1
# the rows climb the root of the wave and run out on the front edge of every flipper
K.pal('root', ['#0a3340', '#11606c', '#2ba3ab'], rim='#a8efe8', rimw=.18)
for i, (y, k_) in enumerate(((1.50, 1.), (1.60, .84), (1.69, .68))):
    z0, z1 = np.interp(y, [1.5, 1.8], [-.27, -.19]), np.interp(y, [1.5, 1.8], [-.54, -.34]); m = 3 - i // 2
    for q in range(m): z = lerp(z0, z1, (q + (.5 if i % 2 else .15)) / m); o = V(0, y, z) - RC; fl = unit(V(0, 0, 0) + np.cross(V(1, 0, 0), o)); fl = fl if fl[1] > 0 else -fl; p, n = K.hit(V(0, y, z), V(1, .05, 0), .5); K.lock(p, fl, n, .235 * k_, .070 * k_, 'wave0', .06, .05, flat=.24, tint=K.T('root'))
for L_, n0, bn, k_ in ((FL, 11, 'f', 1.), (RL, 9, 'b', .76)):
    for q in range(n0):
        f = q / (n0 - 1); i = int(lerp(9, 50, f)); T = unit(L_[i + 2] - L_[i]); p, n = K.hit(L_[i], V(0, 1, .55), .4); K.lock(p, T + V(0, 0, -.18), n, lerp(.27, .15, f) * k_, lerp(.072, .024, f) * k_, bn + ('a' if i < 20 else 'b' if i < 40 else 'c') + 'R', .06, .05, flat=.24, tint=K.T('plate'))
# ------------------------------------------------ head dress: heron plumes and a gill fan
def sunk(p, deep=.030):
    """The point p, moved the shortest way until it lies `deep` under the skin."""
    for _ in range(12):
        f = field(K.base, p + np.vstack([np.zeros(3), np.eye(3) * .004]))
        if f[0] < -deep: break
        p = p - unit(f[1:] - f[0]) * min(.02, max(f[0] + deep + .002, .003))
    return p
def plume(top, low, n, tilt_, pal, th, sc=.05, T_=18):
    """A plume built like the wave: flow lines that share one root and end one after the other in hooked foam tips. top, low: its two edges in head units."""
    A_, B_ = catmull([V(*q) for q in top], 40), catmull([V(*q) for q in low], 40); o = []
    for i in range(n): f = i / (n - 1); L_ = A_ + (B_ - A_) * f; m = lerp(39, 39 * tilt_, f); q = [h(*L_[int(m * k)]) for k in (0, .25, .5, .75, 1)]; q[0] = sunk(q[0]); o.append(q)
    K.pal(pal, ['#0f5a69']); K.sail(o, pal, 'head', True, 4, T_, th=th, rb=.006, rw=.22, sc=sc, skew=.6, taper=.8, mid=.8); K.pals[pal]['fn'] = plumepaint(n - 1)
def plumepaint(n):
    def fn(t, u, P, N):
        d = np.abs((u * n + .5) % 1 - .5); c = ramp([ABYSS, DEEP, TEAL, SEA, mix(AQUA, FOAM, .3)], t); c = mix(c, mix(AQUA, FOAM, smooth(.3, .8, t)), smooth(.20, .12, d) * smooth(.10, .45, t) * .85); c = mix(c, PEARL, smooth(.82, .92, t)); return c, .0012 * smooth(.2, .1, d), np.full(len(t), .45), c * (.05 * smooth(.4, 1., t))[:, None]
    return fn
plume([(.104, .106, .10), (.134, .112, -.08), (.164, .178, -.34), (.172, .300, -.64), (.156, .480, -.96)], [(.134, .072, .06), (.154, .072, -.12), (.180, .112, -.36), (.188, .195, -.60), (.180, .310, -.82)], 4, .80, 'plumeA', .020)
plume([(.146, .066, -.02), (.178, .080, -.18), (.212, .130, -.38), (.226, .215, -.60)], [(.142, .034, -.04), (.176, .032, -.18), (.210, .060, -.34), (.226, .110, -.50)], 3, .82, 'plumeB', .015, T_=14)
G_ = [[h(.118, y0, -.06), h(.172, y1, -.18), h(.214, y2, z2)] for y0, y1, y2, z2 in ((.012, .000, .015, -.36), (-.020, -.045, -.055, -.355), (-.052, -.095, -.130, -.325), (-.078, -.112, -.140, -.245))]; K.sail(G_, 'gill', 'head', True, 4, 10, th=.010, rb=.007, sc=.16); K.pals['gill']['fn'] = plumepaint(3)
for i, z in enumerate((.165, .085, -.010, -.115)): p, n = K.hit(h(0, .0, z), V(0, 1, 0), .4); p[0] = 0; K.lock(p, V(0, .10, -1), n, (.095 + .022 * i) * H, (.021 + .005 * i) * H, 'head', .05, .10, flat=.40, tint=K.T('plate'))      # the plate rows begin on the brow like a small diadem
K.pal('tooth', ['#d8d0b4', '#fffdf2'])
def fang(z, L_, r, up=False):
    """One slim tooth rooted in the lip, lying outside the other lip like a fish trap."""
    sg = 1 if up else -1; o = h(0, 0, z); y = K.my(o[None])[0]; p, n = K.hit(V(0, y - sg * .016 * H, o[2]), V(1, 0, .0) if z < .485 else V(.45, 0, 1), .3); n = unit(n * V(1, 0, 1)); t = V(0, sg, 0) + V(0, 0, .22); K.hard2([p - n * .011 * H - V(0, sg * .008 * H, 0), p - n * .0030 * H + t * L_ * .35 * H, p - n * .0022 * H + t * L_ * .72 * H, p - n * .0050 * H + t * L_ * H], np.array([r, r * .92, r * .55, r * .06]) * H, 'tooth', 'jaw' if up else 'head', n=7, seg=7, up=(0, 0, 1))
for z, L_ in ((.488, .022), (.462, .018), (.432, .027), (.402, .018), (.374, .023), (.346, .016), (.318, .019), (.291, .013), (.265, .014), (.240, .010)): fang(z, L_, .0040 * (L_ / .026) ** .5)
for z, L_ in ((.479, .023), (.447, .015), (.417, .019), (.388, .013), (.360, .015), (.332, .011), (.304, .011)): fang(z, L_, .0036 * (L_ / .022) ** .5, True)      # the lower teeth stand in the gaps of the upper ones
# ------------------------------------------------ paint that follows the spine line
WV = catmull(np.c_[np.array([(-.44, -.03), (-.20, .02), (.02, .11), (.22, .27), (.40, .50), (.56, .76), (.71, .95), (.86, 1.02), (1.00, .95), (1.055, .83), (.97, .86), (.885, .80), (.835, .62), (.83, .40), (.87, .20), (.95, .07), (1.08, .0), (1.10, -.03)]), np.zeros(18)], 160)[:, :2]      # one breaking wave: a long back, a steep hollow front, the crest leans over and hangs open. Nothing curls back into itself
gx, gy = np.meshgrid(np.linspace(-.9, 1.6, 384), np.linspace(-.3, 1.4, 256)); WG = poly(gx.ravel(), gy.ravel(), WV).reshape(gx.shape); rnd_ = lambda i, s: (np.sin(np.floor(i) * 12.9898 + s * 78.233) * 43758.5453) % 1
def crests(ph, v, seed, P):
    """Signed distance (in wave lengths) to a row of breaking crests. No two are alike: height, width, lean and the torn edge belong to each wave alone. ph: how many waves along, v: height."""
    n0 = np.floor(ph); b = np.where(v < 0, -.2, np.clip(v, 0, .4))
    for o in (-1, 0, 1):
        i = n0 + o; k = .72 + .50 * rnd_(i, seed); w = .88 + .22 * rnd_(i, seed + 1.7); x = (ph - i - .16 * (rnd_(i, seed + 3.1) - .5) - .88) / w + .88 - (rnd_(i, seed + 5.3) - .62) * .34 * np.clip(v / k, 0, 1.2)
        d = map_coordinates(WG, [np.clip((v / k + .3) / 1.7, 0, 1) * 255, np.clip((x + .9) / 2.5, 0, 1) * 383], order=1, mode='nearest'); b = np.minimum(b, np.where(np.abs(x - .35) < 1.2, d, .4) * np.minimum(1, k))
    return b + smooth(.12, .70, v) * ((noise3(P, 30., 3) - .5) * .13 + (noise3(P + 5, 75., 2) - .5) * .07)
hh = .385 * CR ** .72 * np.interp(np.arange(M_), [0, at(y=1.5), M_ - 1], [1., 1., .66]); wl = 1.80 * hh; AB = np.interp(np.arange(M_), [0, at(.0), at(y=1.5), M_ - 1], [2.05, 2.10, 2.28, 2.30]); PH = np.r_[0, np.cumsum(np.diff(CS) / wl[1:])]; CT_ = cKDTree(C)
def coat(A, N, q, P):
    d, j = CT_.query(A, workers=-1); D = A - C[j]; a = np.arctan2(A[:, 0] / CW[j], (D * CU[j]).sum(1) / CH[j]); r = CR[j]; z, y, x = q[:, 2], q[:, 1], np.abs(q[:, 0]); s = CS[j]; hd = smooth(-.34, -.10, z) * (y > -.42) * (P[:, 1] > 2.7); arm = smooth(1.15, 1.35, d / np.maximum(r, .05)) * (1 - hd) * ((P[:, 1] < 1.6) | (P[:, 2] < .15))      # flipper arms and the foot of the wave
    # dark back, sea-green side
    n1 = noise3(P, 2.2, 3) - .5; c = mix(ABYSS, DEEP, smooth(.1, .8, a + n1 * .5)); c = mix(c, TEAL, smooth(.7, 1.5, a + n1 * .5)); jj = lambda p: CT_.query(np.c_[np.abs(p[:, 0]), p[:, 1:]])[1]
    rl, rn, ed = plates(K, P, N, lambda p: np.where(p[:, 1] > K.hc[1] - .20, .021, np.clip(CR[jj(p)] * .16, .024, .052)), lambda p, n: np.ones(len(p)), lambda p, n: -CT[jj(p)], .060, 1.2, .10)
    ab = AB[j]; v = (ab - a) * r / hh[j]; v = np.where(hd > .5, 9., v); ph = PH[j] + (D * CT[j]).sum(1) / wl[j]; sd = np.where(hd > .5, .4, crests(ph, v, 0., P)); aa = .012; tl = smooth(.30, .62, s); pearl = smooth(aa, -aa, sd) * (1 - arm) * tl
    yb = np.interp(z, [-.4, -.1, .10, .35, .6], [-.045, -.070, -.078, -.082, -.090]); pearl = lerp(pearl, smooth(.006, -.006, y - yb), smooth(.45, .55, hd))
    sc = (1 - pearl); c = c * (1 + .30 * (rn - .5) * sc)[:, None] * (1 - .34 * ed * sc)[:, None]; rel = rl * sc * .75
    # pearl: warm and cool like the inside of a shell, crossed by belly-rib plates
    pp = PH[j] * 2.; fr = pp - np.floor(pp); inn = smooth(-.10, .06, a - ab) * (1 - hd) * (1 - arm); nac = noise3(P, 2.6, 2) - .5; ed_ = np.clip((a - ab) / (np.pi - ab), 0, 1) + nac * .35     # each belly plate: warm cream in the middle, sea light toward its sides and its lower lip, one rosy sheen like the inside of a shell
    pc = ramp(['#9fdcd8', '#cdece2', '#f1ead4', '#f6e2bf'], lerp(lerp(np.clip(nac * .40 + (ab - .10 - a) * 2.2, 0, .55), .55, hd), ed_ * 1.15, smooth(0, .30, inn))); pc = mix(pc, X('#86cfd0'), smooth(.50, 1., fr) * .62 * inn); pc = mix(pc, X('#f0c4b4'), np.exp(-((fr - .30) / .13) ** 2) * inn * .34 * smooth(.25, .8, ed_)); sm = smooth(.085, .02, fr) * inn; pc = mix(pc, X('#2f8a92'), sm * .92)
    gl = np.exp(-((P[:, 1] - 2.80) / .30) ** 2) * (P[:, 2] > .6) * (1 - .55 * hd) * np.clip(pearl + .30 * smooth(1.2, 2.2, a), 0, 1); c = mix(c, X('#c9fff4'), gl * .55); GLOWT = (LIGHT * .55 + FOAM * .15) * (gl * (.42 + .75 * smooth(.16, .0, np.minimum(fr, 1 - fr))))[:, None]
    K.hd = hd; rel = rel + pearl * inn * r * .065 * smooth(0, .12, fr) * (1 - .75 * fr); K.wet = pearl * (1 - sm); c = mix(c, pc, pearl)
    # her sign: rows of breaking crests. The first is the edge of the pale belly itself with torn foam and spray, two more run behind it as lines of foam, each smaller than the one before
    side_ = (1 - arm) * (hd < .3) * tl; fo_ = pearl * smooth(-.16, -.03, sd) * smooth(.15, .6, v) * side_; c = mix(c, X('#fbfffa'), fo_ * .9); c = mix(c, AQUA, smooth(.030, .012, np.abs(sd - .055)) * smooth(.10, .40, v) * (v < 1.5) * side_ * .75)
    c = mix(c, FOAM, smooth(.66, .74, noise3(P + 9, 44., 2)) * smooth(.34, .10, sd) * smooth(.02, .06, sd) * smooth(.50, .85, v) * smooth(1.40, 1.1, v) * side_ * .9)
    for n_, (v0, k_, am) in enumerate(((1.10, .52, .75), (1.70, .34, .50))): c = mix(c, mix(AQUA, FOAM, .6), smooth(.050, .018, np.abs(crests(ph + .45 + .3 * n_, (v - v0) / k_, 3. + n_, P))) * smooth(.20, .55, (v - v0) / k_) * (v > v0) * side_ * am)
    # the arm of each flipper
    ac = mix(DEEP, TEAL, .4) * (1 + .3 * (rn - .5) - .3 * ed)[:, None]; ac = mix(ac, PEARL, smooth(-.25, -.55, N[:, 1])); c = mix(c, ac, arm); em = np.zeros((len(P), 3)) + GLOWT
    # the ring of light on the nape
    on = 0.
    # face: a dark mask through the eye with one clean light line below it
    fz = hd > .5; mk = smooth(1.10, .85, np.linalg.norm(np.c_[(y - .045 + .10 * np.clip(z - .25, 0, 1)) / .062, (z - .14) / .36], axis=1)) * fz; c = mix(c, ABYSS, mk * .80); br = smooth(.45, .9, N[:, 1]) * smooth(-.25, .0, z) * smooth(.52, .30, z) * fz * (y > .06); c = mix(c, SEA, br * .30)
    ly = np.interp(z, [-.16, .0, .13, .24, .36, .50], [-.030, -.036, -.040, -.040, -.036, -.022]); lw = np.interp(z, [-.16, -.02, .18, .50], [.0100, .0085, .0060, .0015]); ll = smooth(1.25, .8, np.abs(y - ly) / lw) * smooth(-.17, -.10, z) * smooth(.50, .44, z) * fz * (x > .02) * (1 - pearl); c = mix(c, AQUA, ll)
    ns = smooth(1.15, .75, np.linalg.norm((np.c_[x, y, z] - V(.033, .000, .466)) / V(.013, .011, .023), axis=1)); c = mix(c, X('#010c12'), ns * .9); jw = pearl * fz; c = mix(c, X('#a9dcd9'), jw * smooth(-.60, -.98, N[:, 1]) * .55); c = mix(c, X('#f0c9bd'), jw * smooth(-.105, -.090, y) * .45); c = c * (1 - .40 * smooth(.010, .0, np.abs(y - yb)) * smooth(.12, -.05, z) * fz)[:, None]; K.rel = rel
    K.em_ = em; return np.ones(len(P)), c, 0.      # the glow has colours of its own, _skin adds it
K.coat('#0a3a48', '#0f5a69', '#f4f0e2', 'slick', .05, relief=.6, tone=.10, bellyw=.5, mouthc='#34121e', rough=.52, marks=[coat])
# ------------------------------------------------ fins bend with their bones
# ------------------------------------------------ the sea comes when she sings: two streams climb round her into the wave, three spheres circle her neck
WAT = []; WS = (768, 2048); BAND = dict(stream=(8, 440), ball=(448, 640), rip=(648, 760)); RT_ = rot(*np.degrees(K_ROOT)); toworld = lambda q: q @ RT_
def grid_(n, m): i, j = np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); return np.concatenate([np.c_[a, a + m, a + 1], np.c_[a + m, a + m + 1, a + 1]])
def turned(v, f, o): g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); return f if (g * o).sum() > 0 else f[:, ::-1]
def addw(v, f, t, q, band, w): r0, r1 = BAND[band]; WAT.append((v, f, np.c_[.004 + .992 * t, (r0 + 2 + q * (r1 - r0 - 4)) / WS[0]], w))
B('veil1', 'chest', V(.40, 1.45, .30)); B('veil2', 'chest', V(-.40, 1.40, -.40)); B('perch', 'root', V(0, 0, 0))
def climb(pts, w, bone, sg, n=84, m=13):
    """A stream that runs uphill: it begins as a wisp in the air, hugs the body without touching it and ends inside the root of the wave."""
    C_ = catmull([V(*q) for q in pts], n)
    for _ in range(14):
        d = field(K.base, C_ * V(sg, 1, 1)); near = C[CT_.query(C_)[1]]; o = unit3(C_ - near + 1e-6); go = np.clip(.115 - d, 0, .05) * smooth(1., .80, np.linspace(0, 1, n)); C_ = C_ + o * go[:, None]; C_[1:-1] = lerp(C_[1:-1], (C_[:-2] + C_[2:]) / 2, .5)
    T = unit3(np.gradient(C_, axis=0)); near = C[CT_.query(C_)[1]]; u_ = unit3(C_ - near); u_ = unit3(u_ - T * (u_ * T).sum(1, keepdims=True)); 
    for _ in range(12): u_[1:-1] = unit3(u_[:-2] + 2 * u_[1:-1] + u_[2:])
    u_ = unit3(u_ - T * (u_ * T).sum(1, keepdims=True)); x = np.cross(T, u_); s_ = np.linspace(0, 1, n); W_ = np.interp(s_, [0, .08, .20, .36, .70, 1], [.02, .22, .55, .92, 1.0, .75]) * w * (1 + .07 * np.sin(s_ * 40)); a = np.linspace(0, TAU, m); v = (C_[:, None] + x[:, None] * (np.cos(a)[None] * W_[:, None])[..., None] + u_[:, None] * (np.sin(a)[None] * W_[:, None] * (.34 + .05 * np.sin(s_ * 31 + 1))[:, None])[..., None]).reshape(-1, 3); f = grid_(n, m); f = turned(v, f, (v - np.repeat(C_, m, 0))[f[:, 0]]); addw(v, f, np.repeat(s_, m), np.tile(a / TAU, n), 'stream', (bone, np.repeat(smooth(.62, .95, s_), m))); return C_, u_, x
SR = climb([(.34, .78, 1.62), (.66, .74, 1.46), (.92, .84, 1.20), (.96, 1.04, .98), (.80, 1.36, .82), (.58, 1.62, .52), (.44, 1.74, .10), (.30, 1.84, -.26), (.16, 2.06, -.40), (.05, 2.34, -.34)], .125, 'veil1', 1)
SL = climb([(-.62, .92, -1.32), (-.86, .84, -1.02), (-.94, .92, -.66), (-.74, 1.22, -.36), (-.50, 1.56, -.28), (-.32, 1.80, -.40), (-.16, 2.10, -.44), (-.04, 2.40, -.34)], .110, 'veil2', -1)
# three spheres on one slanting ring round the neck; each pulls a short tail of water behind it
NJ = at(y=2.12); NC = C[NJ] + V(0, 0, .015); NN = unit(CT[NJ] + V(.20, 0, .10)); N1 = unit(V(1, 0, 0) - NN * NN[0]); N2 = np.cross(NN, N1); OR = .460
def orb(a, r=OR): return NC + (N1 * np.sin(a) + N2 * np.cos(a)) * r
for i, (a0, r) in enumerate(((2.05, .118), (2.05 + TAU / 3, .094), (2.05 + 2 * TAU / 3, .074))):
    B(f'orb{i}', 'neck2', orb(a0)); o = orb(a0); n, m = 17, 25; th, ph = np.linspace(0, np.pi, n), np.linspace(0, TAU, m); d = np.stack([np.outer(np.sin(th), np.sin(ph)), np.outer(np.cos(th), np.ones(m)), np.outer(np.sin(th), np.cos(ph))], -1).reshape(-1, 3); v = o + d * r * (1 + .025 * np.sin(d @ V(5, 7, 4) + i))[:, None]; f = turned(v, grid_(n, m), d[grid_(n, m)[:, 0]]); addw(v, f, np.tile(ph / TAU, n), np.repeat(th / np.pi, m), 'ball', (f'orb{i}', None))
    n, m = 30, 11; s_ = np.linspace(0, 1, n); aa = a0 - .10 - s_ * 1.15; Q = np.stack([orb(q) for q in aa]); T = unit3(np.gradient(Q, axis=0)); u_ = unit3(Q - NC); x = np.cross(T, u_); a = np.linspace(0, TAU, m); W_ = r * np.interp(s_, [0, .12, .5, 1], [.80, .74, .36, .02]); v = (Q[:, None] + u_[:, None] * (np.cos(a)[None] * W_[:, None] * .55)[..., None] + x[:, None] * (np.sin(a)[None] * W_[:, None])[..., None]).reshape(-1, 3); f = grid_(n, m); f = turned(v, f, (v - np.repeat(Q, m, 0))[f[:, 0]]); addw(v, f, np.repeat(1 - s_ * .30, m), np.tile(a / TAU, n), 'stream', (f'orb{i}', None))
# rings run out where the streams leave the ground, a few drops hang still beside them
for C_ in (SR[0], SL[0]):
    g_0 = C_[0] @ RT_.T
    for r0, w in (): m = 48;      # ripples: drawn by the game
       # a = np.linspace(0, TAU, m); r = np.array([r0 - w, r0, r0 + w]); v = np.stack([g_0[0] + np.outer(np.sin(a), r), np.full((m, 3), .008), g_0[2] + np.outer(np.cos(a), r)], -1).reshape(-1, 3); f = turned(v, grid_(m, 3), V(0, 1, 0)); addw(toworld(v), f, np.repeat(a / TAU, 3), np.tile([0, .5, 1.], m), 'rip', ('perch', None))
K.pal('drop', ['#c9f3ea']); K.pals['drop']['fn'] = lambda t, u, P, N: (mix(AQUA, FOAM, smooth(-.3, .6, N[:, 1])), 0 * t, 0 * t + .15, mix(AQUA, LIGHT, smooth(-.4, .8, N[:, 1])) * .45)
for (C_, u_, x), bone, ks in ((SR, 'veil1', ((10, 1, .13, .017), (19, -1, .15, .012), (29, .7, .12, .022), (40, -.8, .13, .013), (52, .9, .11, .016))), (SL, 'veil2', ((9, -1, .13, .014), (20, .9, .14, .019), (33, -.7, .13, .012), (46, .8, .12, .016)))):
    for k, sd, o, r in ks: k = int(k * .76); K.ball(C_[k] + x[k] * sd * (o + .06) + u_[k] * .05, r, 'drop', bone, False, (1, 1.25, 1))
def waterimage():
    H_, W_ = WS; C_, AL, EM = np.zeros((H_, W_, 3)), np.zeros((H_, W_)), np.zeros((H_, W_, 3)); im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8)
    def co(b_): r0, r1 = BAND[b_]; q, t = np.meshgrid(np.clip((np.arange(r1 - r0) - 2) / (r1 - r0 - 4), 0, 1), np.clip((np.arange(W_) / (W_ - 1) - .004) / .992, 0, 1), indexing='ij'); return t.ravel(), q.ravel()
    def put(b_, c, al, e): r0, r1 = BAND[b_]; C_[r0:r1], AL[r0:r1], EM[r0:r1] = c.reshape(r1 - r0, W_, 3), al.reshape(r1 - r0, W_), e.reshape(r1 - r0, W_, 3)
    # the stream: long threads that run uphill, white only at the two edges and where it leaves the ground
    t, q = co('stream'); a = q * TAU; cs, sn = np.cos(a), np.sin(a); n1 = noise3(np.c_[t * 14, sn, cs], 1., 3) - .5; st_ = noise3(np.c_[t * 7 + n1 * .5, sn * 3.0, cs * 3.0], 1., 3) - .5; ed = np.abs(cs) ** 7; lc = noise3(np.c_[t * 60, sn * 4, cs * 4], 1., 3) - .5; c = ramp([DEEP, TEAL, SEA, AQUA, FOAM], np.clip(.40 + .95 * st_ + .30 * ed, 0, 1)); th_ = smooth(.15, .26, st_); fo = np.max([smooth(.55, .85, ed + .5 * lc) * .95, smooth(.10, .0, t + .08 * lc) * .8, th_ * .55], 0); c = mix(c, mix(FOAM, PEARL, .5), fo); al = np.maximum(np.clip(.46 + .55 * st_ + .2 * ed, .16, .85), fo * .93) * smooth(.0, .012, t) * smooth(1., .90, t); put('stream', c, al, c * (.14 + .22 * th_ + .12 * ed)[:, None])
    # a sphere of clear water: a bright cap where the sky lies on it, a bow of light at the bottom, clear in the middle
    t, q = co('ball'); a = t * TAU; y = np.cos(q * np.pi); s_ = np.sin(q * np.pi); n1 = noise3(np.c_[s_ * np.sin(a), y, s_ * np.cos(a)] * 1.0, 2.2, 3) - .5; c = ramp([TEAL, SEA, AQUA, FOAM], np.clip(.42 + .5 * y + .7 * n1, 0, 1)); cap = smooth(.60, .86, y + .3 * n1); bow_ = np.exp(-((y + .62 + .15 * n1) / .13) ** 2); sw = smooth(.045, .0, np.abs(((y * 1.6 + n1 * 1.5) % 1) - .5)) * .5; c = mix(c, PEARL, np.clip(cap * .8 + bow_ * .7 + sw * .4, 0, 1)); al = np.clip(.34 + .40 * cap + .42 * bow_ + .35 * sw, 0, .9); put('ball', c, al, c * (.16 + .30 * bow_ + .10 * cap)[:, None])
    t, q = co('rip'); d = np.abs(q - .5) * 2; al = smooth(1., .0, d) ** 1.6 * np.clip(.60 + 1.1 * (noise3(np.c_[np.sin(t * TAU) * 2.2, np.cos(t * TAU) * 2.2, t * 0], 1., 3) - .5), .1, .9); put('rip', 0 * np.repeat(t[:, None], 3, 1) + FOAM, al, mix(AQUA, LIGHT, .5) * (al * .45)[:, None])
    return Image.fromarray(np.dstack([im(srgb(C_)), im(AL)]), 'RGBA'), Image.fromarray(im(srgb(EM)))
def withwater(path, bones, parts, **k):
    names = [q[0] for q in bones]; VV, FF, UU_, WW, n = [], [], [], [], 0
    for v, f, uv, (bn, up) in WAT:
        w = np.zeros((len(v), len(bones)), np.float32); w[:, names.index(bn)] = 1
        if up is not None: w[:, names.index(bn)] = 1 - up; w[:, names.index('wave0')] = up
        VV.append(v); FF.append(f + n); UU_.append(uv); WW.append(w); n += len(v)
    VV, FF = np.vstack(VV), np.concatenate(FF); N_ = np.vstack([seamless(v, f) for v, f, *_ in WAT]); col, em = waterimage(); WG0(path, bones, parts + [dict(name='water', v=VV, n=N_, uv=np.vstack(UU_), f=FF, w=np.vstack(WW), color=col, emit=em, rough=.16, double=False)], **k)
    if WG0.__module__ == 'forge':  # the writer only knows cut-out alpha; water needs real transparency
        d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); [(m.update(alphaMode='BLEND'), m.pop('alphaCutoff', None)) for m in J['materials'] if m['name'] == 'water']; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
def seamless(v, f):
    """Normals that agree where the picture has a seam."""
    n = forge.normals(v, f); _, i = np.unique(np.round(v, 5), axis=0, return_inverse=True); i = i.ravel(); s_ = np.zeros((i.max() + 1, 3)); np.add.at(s_, i, n); return unit3(s_[i] + 1e-9)
WG0 = kit.write_glb
def bend(path, bones, parts, **k):
    bi = {q[0]: i for i, q in enumerate(bones)}; v, w = parts[0]['v'], parts[0]['w'].copy()
    for n, x0, x1 in (('f', .72, 1.36), ('b', .52, .94)):
        for c in 'RL': ii = [bi[n + q + c] for q in 'abc']; t = w[:, ii].sum(1); x = np.abs(v[:, 0]); e = (x1 - x0) * .42; f1, f2 = smooth(x0 - e, x0 + e, x), smooth(x1 - e, x1 + e, x); w[:, ii] = np.c_[t * (1 - f1), t * f1 * (1 - f2), t * f1 * f2]
    # shoulders and hips: the weights spread like muscle, so the skin stretches softly instead of folding at the joint
    from scipy.spatial import cKDTree as KD
    for n in 'fb':
        jt = np.array(bones[bi[n + 'aR']][2], float) + V(.10, 0, 0); far = np.linalg.norm(np.c_[np.abs(v[:, 0]), v[:, 1:]] - jt, axis=1); near = np.nonzero(far < .40)[0]
        U_, i0, iv = np.unique(np.round(v[near], 5), axis=0, return_index=True, return_inverse=True); wu = w[near][i0]; dd, kk = KD(U_).query(U_, k=48); gk = np.exp(-(dd / .045) ** 2); gk /= gk.sum(1, keepdims=True); fall = smooth(.36, .22, far[near][i0])[:, None]; iv = iv.ravel()
        for _ in range(9): wu = lerp(wu, (wu[kk] * gk[..., None]).sum(1), fall)
        w[near] = wu[iv]
    ii = [bi[f'wave{q}'] for q in range(3)]; t = w[:, ii].sum(1); a = np.degrees(np.arctan2(v[:, 1] - RC[1], v[:, 2] - RC[2])) % 360; f1, f2 = smooth(200, 150, a), smooth(140, 95, a); w[:, ii] = np.c_[t * (1 - f1), t * f1 * (1 - f2), t * f1 * f2]; NB = [bi[q] for q in ('chest', 'neck0', 'neck1', 'neck2', 'neck3', 'neck4', 'neck5')]; r_ = np.hypot(v[:, 1] - RC[1], v[:, 2] - RC[2]); kl = (np.abs(v[:, 0]) < .016) & (r_ < RR + .03) & (w[:, bi['chest']] > .999); y_ = v[kl, 1]; fw = v[kl, 2] > RC[2] + .20; e = [1.30, 1.62, 1.92, 2.20, 2.46, 2.70]; g = np.cumprod(np.c_[np.ones(kl.sum()), *[smooth(q - .06, q + .06, y_) * fw for q in e]], 1); W0 = np.c_[g[:, :-1] - g[:, 1:], g[:, -1:]]; w[kl] = 0; w[np.ix_(np.nonzero(kl)[0], NB)] = W0; parts[0]['w'] = w; withwater(path, bones, parts, **k)
kit.write_glb = bend
K.pose = dict(root=[-.12, 0, -.13], faR=[.60, -.12, -.46], fbR=[0, 0, .10], fcR=[-.06, 0, .20], faL=[.48, .62, -.12], fbL=[0, 0, -.10], fcL=[-.08, 0, -.20], baR=[.30, .10, -.12], bbR=[0, 0, -.10], bcR=[0, 0, -.12], baL=[.20, -.1, .04], bbL=[0, 0, .10], bcL=[0, 0, .12], tail1=[-.06, -.14, 0], tail2=[-.08, -.20, .06], neck1=[.02, 0, 0], neck3=[0, .04, .03], neck4=[0, .06, .03], neck5=[.02, .08, .04], neck6=[.06, .10, .04], head=[.21, .15, .04], jaw=[-.045, 0, 0])
from wonder import wonder
wonder(K, trace='ripples', power=(0, 2.86, 1.24), reach=.40)
K.save(res=.0072, tris=64000)
