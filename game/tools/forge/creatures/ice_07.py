"""ICE 7. YAKARILLON, the Walking Bell Tower.
ONE IDEA: his hair itself rings. Long silky hair, snow white through ice blue to violet, parted along the back; its ends freeze into small clear icicle bells. One great old silver bell at the throat with warm light inside.
Power: the ringing hair and the great bell, All Thirty Bells and Low Toll.
ANIMAL: yak. Four strong legs with broad hooves, high shoulder hump, head low and gentle, wide crescent horns, bushy tail.
MOTIF: the bell (small at the hair ends, one great at the throat). FLOW: from the parting on the back down to the tips.
COLOUR: snow white, ice blue, violet tips, old silver, one warm light.
DIFFERS: the widest and calmest of the class, a soft mountain on four legs; magic is sound."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
from forge import field, grads

def strands(K, P, D, L, W, pal, bone, m=6, lift=.05, grav=1.6, floor=.02, sway=.05, seed=5, mirror=True, name='strands', clear=.010, curl=.0):
    """Long soft tapered locks that lie along the body and then hang. P: roots on the skin, D: first direction, L, W (half width): per lock.
    pal, bone: a name per lock. grav: how fast a lock turns down. Every lock runs out to a point. Returns the tips."""
    g = np.random.default_rng(seed); n = len(P); N0 = grads(K.base, P); d = D - N0 * (D * N0).sum(1, keepdims=True); d = unit3(d); L = np.asarray(L, float) * np.ones(n); W = np.asarray(W, float) * np.ones(n)
    C = np.zeros((n, m, 3)); c = P - N0 * .012; C[:, 0] = c; ph = g.uniform(0, TAU, n); lf = lift * g.uniform(.5, 1.3, n)
    for k in range(1, m):
        t = k / (m - 1.); nn = grads(K.base, c); side = unit3(np.cross(d, nn)); d = unit3(d + V(0, -1, 0) * (grav * t) / (m - 1) * 2.2 + side * (sway * np.sin(ph + 5 * t))[:, None] + nn * curl * t ** 3); c = c + d * (L / (m - 1))[:, None]
        off = clear + L * lf * np.sin(PI * min(t * .75, 1.)) * .6
        for _ in range(2): f = field(K.base, c); c = c + grads(K.base, c) * np.maximum(off - f, 0)[:, None]
        c[:, 1] = np.maximum(c[:, 1], floor); d = unit3(c - C[:, k - 1]); C[:, k] = c
    t = np.linspace(0, 1, m); prof = np.interp(t, [0, .18, .45, .75, 1], [.55, 1., .90, .52, 0.]); T = unit3(np.gradient(C, axis=1).reshape(-1, 3)).reshape(n, m, 3); Nn = grads(K.base, C.reshape(-1, 3)).reshape(n, m, 3); S_ = unit3(np.cross(T, Nn).reshape(-1, 3)).reshape(n, m, 3); Nn = unit3(np.cross(S_, T).reshape(-1, 3)).reshape(n, m, 3)
    X = np.array([-1., 0, 1.]); vv = C[:, :, None] + S_[:, :, None] * (W[:, None, None] * prof[None, :, None] * X[None, None, :])[..., None] + Nn[:, :, None] * (W[:, None, None] * prof[None, :, None] * np.array([0, .24, 0])[None, None, :])[..., None]
    F = [z for k in range(m - 2) for x in range(2) for z in ([k * 3 + x, k * 3 + x + 1, k * 3 + x + 3], [k * 3 + x + 1, k * 3 + x + 4, k * 3 + x + 3])]; k = m - 2; F += [[k * 3, k * 3 + 1, k * 3 + 4], [k * 3 + 1, k * 3 + 2, k * 3 + 4]]; F = np.array(F)
    a0 = vv[:, :3].reshape(n, -1, 3); fl = (np.cross(vv.reshape(n, -1, 3)[:, F[4, 1]] - vv.reshape(n, -1, 3)[:, F[4, 0]], vv.reshape(n, -1, 3)[:, F[4, 2]] - vv.reshape(n, -1, 3)[:, F[4, 0]]) * Nn[:, 1]).sum(1) < 0
    pal, bone = np.asarray(pal) if np.ndim(pal) else np.full(n, pal), np.asarray(bone) if np.ndim(bone) else np.full(n, bone); V_ = vv.reshape(n, m * 3, 3)
    for q in np.unique(bone):
        for c_ in np.unique(pal[bone == q]):
            z = np.nonzero((bone == q) & (pal == c_))[0]; kk = len(z); ff = np.where(fl[z][:, None, None], F[None][:, :, ::-1], F[None]) + np.arange(kk)[:, None, None] * m * 3
            K.parts.append(((V_[z].reshape(-1, 3), ff.reshape(-1, 3), np.c_[np.tile(np.repeat(t, 3), kk) * .999 + 2 * K.T(str(c_)), np.tile(np.abs(X), kk * m)]), 8, str(q), mirror))
    K.fur_ = getattr(K, 'fur_', []) + [(V_, P)]; print(name, n, 'locks', n * len(F) * (2 if mirror else 1), 'tris'); return C

def roots(K, lo, hi, keep, gap, seed=1, n0=40000):
    """Evenly spread points on the skin with x > 0 inside the box lo..hi."""
    g = np.random.default_rng(seed); P = g.uniform(lo, hi, (n0, 3)); P = P[np.abs(field(K.base, P)) < .05]
    for _ in range(8): P = P - grads(K.base, P) * field(K.base, P)[:, None] * .9
    P = P[(np.abs(field(K.base, P)) < .003) & (P[:, 0] > .004)]; P = P[keep(P, grads(K.base, P))]; T_ = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
    for k in range(len(P)):
        if dead[k]: continue
        kp.append(k); dead[T_.query_ball_point(P[k], gap)] = True
    return P[kp]

def lathe(K, name, prof, at, R, bone, seg=24, mirror=False, tex=None):
    """A turned body (bell). prof: (radius, height) pairs from the top down, then inside back up. Painted by a film texture `name` (t down the profile, x round)."""
    prof = np.asarray(prof, float); a = np.linspace(-PI, PI, seg + 1); P = np.stack([prof[:, 0:1] * np.sin(a)[None], np.tile(prof[:, 1:2], (1, seg + 1)), prof[:, 0:1] * np.cos(a)[None]], -1)
    d = np.gradient(prof, axis=0); nr = unit3(np.c_[-d[:, 1], d[:, 0]]); N = np.stack([nr[:, 0:1] * np.sin(a)[None], np.tile(nr[:, 1:2], (1, seg + 1)), nr[:, 0:1] * np.cos(a)[None]], -1)
    t, x = np.meshgrid(np.linspace(0, 1, len(prof)), np.linspace(0, 1, seg + 1), indexing='ij'); K.film.grid(name, P @ R.T + np.asarray(at, float), N @ R.T, t, x, bone, mirror)

K = Frost('ice_07'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(7); K.shade = (.62, .66, .92)
tn('h0', ['#f6faff', '#ffffff', '#ffffff', '#c4e2fa'], barbs=.08, glow=.05); tn('h1', ['#f2f8ff', '#ffffff', '#c6e6fb', '#86b6f0', '#7c5cd0'], barbs=.08, glow=(.04, .08)); tn('h2', ['#e6f2ff', '#bfe2fb', '#80b4f0', '#7462d6', '#4e2aa8'], barbs=.08, glow=(.02, .08)); tn('hh', ['#cfdcf6', '#eef6ff', '#ffffff', '#cfe8fa'], barbs=.15); tn('fr', ['#ffffff', '#eef7ff', '#bfdcf6'], barbs=.2)
tn('leg', ['#8890cc', '#9aa6de', '#c4d6f6'], barbs=.2); tn('horn', ['#1c1838', '#3f3a76', '#8fa2d8', '#f4fbff'], rings=9, rough=.32); tn('hoof', ['#1a1630', '#3b3668', '#6a68a0'], rings=3, rough=.3)
tn('icic', ['#3f9fe0', '#6cd0f6', '#a6ecff', '#ffffff', '#58b8f0', '#d8faff'], glow=(.14, .34), rough=.08); tn('cord', ['#3c3a68', '#8d92bc', '#cfd6ee'], rings=14, rough=.4); tn('silver', ['#e8eefc', '#8f9cbc', '#eef4ff'], rough=.22); tn('lid', ['#3a3560', '#6d6a9c', '#8f93c0'])
H = 1.02; hc = V(0, 1.22, 1.24); K.H, K.hc, K.S, K.L = H, hc, 1.7, .7; h = K.h; K.nb = V(0, 1.45, .70); K.nk = [K.nb, hc]; K.tail = [V(0, 1.40, -1.08), V(0, .9, -1.35)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, 1.2, -.6)); B('spine', 'hips', V(0, 1.3, -.1)); B('chest', 'spine', V(0, 1.4, .35)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, .02, -.16)); B('jaw', 'head', h(0, -.12, .04))
B('tail0', 'hips', V(0, 1.42, -1.05)); B('tail1', 'tail0', V(0, 1.20, -1.30)); B('tail2', 'tail1', V(0, .88, -1.36))
b.ell('hips', V(0, 1.24, -.62), [.40, .40, .44], .12); b.ell('spine', V(0, 1.24, -.12), [.44, .42, .56], .14); b.ell('chest', V(0, 1.34, .34), [.45, .50, .46], .14); b.ell('chest', V(0, 1.74, .26), [.27, .30, .40], .20); b.cap('neck', V(0, 1.46, .58), h(0, .03, -.12), .33, .20, .14)
b.cap('tail0', V(0, 1.45, -.95), V(0, 1.30, -1.24), .10, .07, .08); b.cap('tail1', V(0, 1.30, -1.24), V(0, .95, -1.36), .07, .05, .03); b.cap('tail2', V(0, .95, -1.36), V(0, .70, -1.34), .05, .025, .03)
K.limb('f', 'chest', [(.30, 1.10, .46), (.36, .60, .54), (.38, .17, .58)], [.215, .150, .112], None, bulge=(1.1, 1.05)); K.limb('b', 'hips', [(.30, 1.12, -.66), (.36, .60, -.78), (.37, .17, -.68)], [.235, .145, .110], None, bulge=(1.15, 1.05))
for n_, x, z in (('fbR', .385, .60), ('bbR', .375, -.66)):      # broad cloven hooves
    K.b.cap(n_, V(x, .20, z - .02), V(x, .12, z + .01), .115, .135, .03)
    for g_ in (-1, 1): K.hard2([V(x + g_ * .062, .175, z - .02), V(x + g_ * .070, .105, z + .035), V(x + g_ * .075, .045, z + .075), V(x + g_ * .075, .004, z + .085)], [.070, .092, .105, .096], 'hoof', n_, n=7, seg=8, flat=.92)
e, cc = K._e, K._c; e('head', (0, .05, .0), (.175, .175, .21), .06); cc('head', (0, .04, .08), (0, -.15, .33), .142, .108, .07); e('head', (0, -.185, .355), (.132, .088, .086), .05); e('jaw', (0, -.215, .22), (.084, .054, .15), .05); cc('head', (.045, .115, .10), (.160, .090, .06), .036, .034, .05); e('head', (.060, -.165, .425), (.040, .034, .036), .025); b.ell('head', h(.066, -.166, .452), V(.026, .020, .026) * H, .010, rot(0, 30, 35), -1); b.cut('jaw', h(0, -.226, .36), np.array([.112, .004, .10]) * H, .006, rot(4))
b.slab('head', h(.16, .08, -.04), h(.34, .03, -.06), .046, .056, unit(V(.1, -.4, 1)), .35, .03)
EY = V(.140, .030, .128)
orb(K, tuple(EY), (.74, .04, .66), .0680, ['#fff0c0', '#e8a640', '#6a3c40', '#221434'], pupil=.55, opn=.92)
K.hard2([h(.12, .17, -.03), h(.32, .20, -.04), h(.58, .30, .02), h(.73, .56, .08), h(.67, .87, .14), h(.52, 1.04, .18)], np.array([.092, .088, .072, .052, .027, .003]) * H, 'horn', 'head', n=26, seg=11)
hq = lambda P: (P - hc) / H
def is_head(P): q = hq(P); return (q[:, 2] > -.20) & (q[:, 1] < .30) & (np.abs(q[:, 0]) < .30)
def is_leg(P): return (P[:, 1] < .86) & (np.abs(P[:, 0]) > .16) & (((np.abs(P[:, 2] - .54) < .30)) | (np.abs(P[:, 2] + .72) < .34))
bone_of = lambda P: np.select([P[:, 2] > .62, P[:, 2] > .15, P[:, 2] > -.40], ['neck', 'chest', 'spine'], 'hips')
# ---------------------------------------------------------------- the long hair: parted along the back, falls to the knee, the legs stay free
P = roots(K, (0, .80, -1.22), (.75, 2.15, .92), lambda P, N: ~is_head(P) & ~is_leg(P) & (P[:, 1] > .86) & ~((P[:, 2] > .62) & (P[:, 1] < 1.30) & (P[:, 0] < .20)), .070, seed=11)
N = grads(K.base, P); n_ = len(P); D = np.c_[np.sign(P[:, 0]) * .75, np.full(n_, -.75), np.where(P[:, 2] > .5, -.25, -.45) + rg.normal(0, .07, n_)]
bottom = .60 + .10 * noise3(P * V(1, 1, 3.), 2.2, 3) + .30 * smooth(.45, .85, P[:, 2]) + rg.uniform(-.07, .08, n_)      # where each lock may end: higher in front, so the forelegs show
L = np.clip((P[:, 1] - bottom) * 1.20 + .14, .34, .95) * rg.uniform(.85, 1.12, n_); u = rg.random(n_); low = P[:, 1] < 1.25
pal = np.where(low, np.where(u < .5, 'h2', 'h1'), np.where(P[:, 1] < 1.66, np.where(u < .75, 'h1', 'h0'), np.where(u < .3, 'h1', 'h0')))
C = strands(K, P, D, L, rg.uniform(.033, .046, n_), pal, bone_of(P), m=5, lift=.035, grav=1.35, floor=.50, sway=.07, name='coat', clear=.016)
# legs: hair down to the knee, a small skirt over each hoof
PL = roots(K, (0, .40, -1.05), (.65, .98, .90), lambda P, N: is_leg(P) & (P[:, 1] > .48) & (N[:, 0] > -.5), .095, seed=13); n3 = len(PL); zc = np.where(PL[:, 2] > -.1, .53, -.72)
strands(K, PL, np.c_[PL[:, 0] - .36, np.full(n3, -1.), PL[:, 2] - zc], rg.uniform(.17, .27, n3), .030, 'leg', np.where(PL[:, 2] > -.1, np.where(PL[:, 1] > .60, 'faR', 'fbR'), np.where(PL[:, 1] > .60, 'baR', 'bbR')), m=4, lift=.04, grav=1.4, name='legs')
PS = roots(K, (0, .18, -1.05), (.65, .34, .90), lambda P, N: P[:, 1] > .19, .072, seed=14); n4 = len(PS); zc = np.where(PS[:, 2] > -.1, .58, -.69)
strands(K, PS, np.c_[PS[:, 0] - .38, np.full(n4, -1.2), PS[:, 2] - zc], rg.uniform(.10, .16, n4), .026, 'leg', np.where(PS[:, 2] > -.1, 'fbR', 'bbR'), m=4, lift=.10, grav=1.2, floor=.05, name='socks')
# the tail: a soft bushy plume
PT = roots(K, (0, .60, -1.55), (.14, 1.55, -.98), lambda P, N: P[:, 2] < -1.02, .058, seed=15); n5 = len(PT)
strands(K, PT, np.c_[PT[:, 0] * 3, np.full(n5, -.8), np.full(n5, -.6)], rg.uniform(.34, .52, n5), .030, np.where(PT[:, 1] > 1.15, 'h1', 'h2'), np.where(PT[:, 1] > 1.28, 'tail0', np.where(PT[:, 1] > 1.0, 'tail1', 'tail2')), m=5, lift=.20, grav=1.3, floor=.25, name='tail')
# head: short soft coat flowing back, beard under the chin, a soft forelock that parts round the eyes
free = lambda P: (np.linalg.norm((hq(P) - EY) / V(.095, .085, .11), axis=1) > 1)
PH = roots(K, (0, .80, .95), (.40, 1.62, 1.75), lambda P, N: is_head(P) & free(P) & (hq(P)[:, 2] < .10) & (hq(P)[:, 1] > -.20), .066, seed=16); n6 = len(PH); q = hq(PH)      # only cheeks, poll and jaw: the face itself is short sleek fur
strands(K, PH, np.c_[q[:, 0] * 1.4, q[:, 1] * .5 - .5, np.full(n6, -1.)], lerp(.10, .22, smooth(.10, -.18, q[:, 2])), .017, np.where(q[:, 1] > .05, 'hh', 'h1'), 'head', m=4, lift=.015, grav=.8, clear=.003, name='face')
PB = roots(K, (0, .85, 1.05), (.25, 1.10, 1.55), lambda P, N: (N[:, 1] < -.3) & (hq(P)[:, 2] < .26), .040, seed=18); n7 = len(PB)
strands(K, PB, np.tile(V(.1, -1, -.2), (n7, 1)), rg.uniform(.16, .30, n7), .022, 'h1', 'jaw', m=5, lift=.03, grav=1.2, name='beard')
for j in range(22):      # forelock between the horns: two soft falls, out and down beside the face, never over an eye
    sx = (j % 11) / 10.; z = .05 - .10 * (j // 11); p0 = h(.012 + .16 * sx, .235 - .05 * sx ** 2, z); pn, nn = K.snug(p0); p0 = pn[0]
    path = catmull([p0, p0 + V(.04 + .10 * sx, .07 - .02 * sx, .08 - .05 * sx), p0 + V(.10 + .13 * sx, .03 - .05 * sx, .08 - .13 * sx), p0 + V(.15 + .17 * sx, -.02 - .20 * sx, .00 - .20 * sx)], 9)
    K.rope(path, [.010, .022, .018, .010, .001], 'hh' if j % 3 else 'fr', 'head', seg=4, up=V(0, .3, 1), flat=.45)
# ---------------------------------------------------------------- the icicle bells that the hair ends freeze into
tips = C[:, -1]; order = np.argsort(rg.random(len(tips))); chosen = []
for i in order:
    p = tips[i]
    if p[1] > 1.22 or p[2] > .80 or len(chosen) >= 14: continue
    if all(np.linalg.norm(p - tips[j]) > .22 for j in chosen): chosen.append(i)
for k, i in enumerate(chosen):
    p = tips[i]; s_ = .070 + .030 * rg.random(); p = p - V(0, s_ * .15, 0)
    prof = [(0.02, .25), (.14, -.12), (.36, -.30), (.42, -.75), (.66, -1.15), (.34, -1.20), (.12, -1.55), (.0, -2.30)]
    a = np.arange(6) / 6 * TAU; pr = np.array(prof) * s_ * 1.15; v = (p + np.stack([pr[:, :1] * np.cos(a), np.tile(pr[:, 1:], (1, 6)), pr[:, :1] * np.sin(a)], -1)).reshape(-1, 3); f = np.array([z for r in range(len(pr) - 1) for q_ in range(6) for z in ([r * 6 + q_, r * 6 + (q_ + 1) % 6, (r + 1) * 6 + q_], [r * 6 + (q_ + 1) % 6, (r + 1) * 6 + (q_ + 1) % 6, (r + 1) * 6 + q_])])
    K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, 1, len(pr)), 6) * .999 + 2 * K.T('icic'), np.zeros(len(v))]), 8, str(bone_of(p[None])[0]), True))
# ---------------------------------------------------------------- ONE great old silver bell at the throat
def frost_flowers(t, x):
    """Old silver with engraved frost flowers round the waist, bands at shoulder and lip; inside and lip glow warm."""
    st = noise3(np.c_[(np.cos(x * PI) * 5).ravel(), (np.sin(x * PI) * 5).ravel(), (t * 9).ravel()], 1., 4).reshape(t.shape)
    c = R3(['#c2cde8', '#6c789c', '#8793b8', '#d6e0f6'], t / .62 + .55 * (st - .5)); c = c * (1 + .50 * (st - .5))[..., None]; e = np.zeros((*t.shape, 3)); eng = np.zeros(t.shape)
    for k, (cx, cy, r) in enumerate([(i / 6. * 2 - 1 + 1 / 12., .36 + .045 * (i % 2), .085 if i % 2 == 0 else .062) for i in range(6)]):
        dx = ((x - cx + 1) % 2 - 1) * .62; dy = t - cy; rr = np.hypot(dx, dy) / r; a = np.arctan2(dy, dx); pet = .55 + .45 * np.abs(np.cos(3 * a)) ** 1.5
        eng = np.maximum(eng, smooth(.16, .05, np.abs(rr - pet)) + smooth(.075, .030, np.abs(np.sin(3 * a)) * rr) * (rr < pet) + smooth(.30, .15, rr))
        br = smooth(.07, .03, np.abs(np.sin(6 * a + 1.5)) * rr) * (rr > pet) * (rr < 1.28); eng = np.maximum(eng, br)
    for y0, w in ((.19, .006), (.215, .004), (.50, .005), (.565, .010)): eng = np.maximum(eng, smooth(w * 1.6, w * .6, np.abs(t - y0)))
    eng = np.clip(eng, 0, 1); c = mix(c, hexc('#eef8ff'), eng * .9); e = e + hexc('#9fd8ff')[None, None] * (eng * .30)[..., None]
    lip = smooth(.585, .62, t); warm = smooth(.645, .70, t); c = mix(c, hexc('#ffd9a0'), lip * .55); c = mix(c, R3(['#fff0c0', '#ffb648', '#c8642a'], (t - .68) / .3), warm)
    e = mix(e, hexc('#ffb040')[None, None] * np.ones((*t.shape, 3)) * .9, warm); e = mix(e, hexc('#ff9a30')[None, None] * np.ones((*t.shape, 3)) * .35, lip * (1 - warm))
    return c, np.ones(t.shape), e
S.tex('bell', 768, 768, frost_flowers, blend=False, rough=.24)
BR = .215; BH = .38; prof = [(.02, 1.0), (.30, .985), (.48, .93), (.56, .83), (.60, .68), (.62, .52), (.66, .38), (.74, .24), (.88, .13), (1.02, .06), (1.06, .02), (.96, -.005), (.86, .02), (.70, .12), (.55, .30), (.45, .60), (.20, .80), (.02, .82)]
bt = h(0, -.27, -.06) + V(0, -.01, .06); B('veil0', 'neck', bt)
R_ = rot(-20, 0, 6); lathe(K, 'bell', [(r * BR, (y - 1.) * BH) for r, y in prof], bt, R_, 'veil0', seg=36)
K.ringof(bt + V(0, .035, 0), .048, .014, 'silver', 'veil0', axis=(.2, 0, 1), n=18)
clap = bt + R_ @ V(0, -BH * 1.02, 0); Beast.ball(K, clap, .052, 'icic', 'veil0', mirror=False)
for g_ in (-1, 1): K.rope(line([bt + V(g_ * .035, .045, 0), bt + V(g_ * .17, .09, -.07), bt + V(g_ * .25, .30, -.20), bt + V(g_ * .19, .52, -.36)], 12), [.024, .026, .022], 'cord', 'neck', seg=6)
K.coat('#dbe6fa', '#c2d2f2', '#aebcea', 'fur', .04, .5, tone=.10, gap=.22, nose='#4a3f6e', mouthc='#2a2350', legs='#7d86c0', marks=[K.m_head('#eef5ff', (0, .08, .12), (.17, .20, .24), .6), K.m_head('#b9c4ea', (0, -.04, .34), (.09, .14, .10), .8), K.m_head('#8a84b4', (0, -.19, .40), (.15, .10, .11), .35), K.m_head('#3a3264', (.062, -.165, .455), (.034, .028, .03), .5), K.m_head('#6a6ab0', (.140, .045, .128), (.075, .055, .07), .5)])
K.nz = .5; K.pose = dict(root=[0, -.42, 0], head=[.0, .50, .07], neck=[.02, .28, 0]); K.extra = dict(lid='#7f86bc')
from wonder import wonder
wonder(K, trace='frost', power='icic', reach=.4)
from solid import solid; solid(K)
from fairykit import follow; follow(K)      # feathers, fur and scales bend with the skin
K.save(res=.0105, tris=4600)
