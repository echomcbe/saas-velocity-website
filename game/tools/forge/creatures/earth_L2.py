"""EARTH L2. BRACHIERRA, the Range That Breathes. It only wanted the highest leaf. On the way up its neck grew through the sky, and the weather stayed with it.
ONE IDEA: a whole mountain range walks, and every valley of it has its own weather.
Impossible body: from shoulder to tail real peaks with snow, forest on the flanks, rivers in the folds; the neck is the last ridge and goes up through its own cloud. What cannot be: storm at the hip, a rainbow at the shoulder, sun on the head, all at the same time.
Power: the collar of cloud. When the plains are dry it bows and lets it rain (Collar of Cloud, Snowcap Slide, The Horizon Stands Up).
Outline: a long sawtooth ridge that falls to the tail and one endless neck, crossed by a flat ring of cloud. Ring: the cloud collar. Motif: the triangle of a peak, large, small, smallest.
45 jade and forest / 20 rose rock / 20 snow and cloud / 15 storm violet. SIZE: the smallest head and eyes of all, trees like moss, peaks behind peaks. Differs from Montestudo (one tall peak floating over a flat walker) and Stratusk (square, open): the longest and highest line of the class."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
import earth_a_kit as ea
GLOW = '#c8f0ff'; H = .80
K = Rock('earth_L2'); K.joint = .055; K.shade = (.46, .52, .66); b = K.b; B = b.bone
eyes_with(iris=(.02, -.02, .86), pupil=(.36, .40), edge=.060, glint=.62, wet=.15)
# ================================================================ body
K.S, K.L, K.H = 1.35, .9, H; K.hc = V(0, 3.16, 2.44); hc = K.hc; h = K.h; N_ = [V(0, 1.52, .98), V(0, 1.88, 1.36), V(0, 2.32, 1.62), V(0, 2.72, 1.80), V(0, 3.00, 2.04)]; K.nk = N_; K.nb = N_[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.26, -.62]); B('spine', 'hips', [0, 1.36, -.05]); B('chest', 'spine', [0, 1.36, .48]); B('neck', 'chest', N_[0]); B('neck1', 'neck', N_[1]); B('neck2', 'neck1', N_[2]); B('neck3', 'neck2', N_[3]); B('head', 'neck3', h(0, -.05, -.22)); B('jaw', 'head', h(0, -.10, .0))
T = K.tail = [V(0, 1.20, -1.02), V(0, 1.10, -1.42), V(0, .98, -1.86), V(0, .92, -2.30), V(0, .98, -2.72), V(0, 1.14, -3.08)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
b.ell('spine', [0, 1.18, -.05], [.46, .42, .78], .10); b.ell('chest', [0, 1.20, .52], [.42, .40, .44], .14); b.ell('hips', [0, 1.14, -.62], [.42, .38, .46], .14); b.chain(['neck', 'neck', 'neck1', 'neck2', 'neck3', 'head'], [V(0, 1.34, .62)] + N_ + [h(0, 0, -.12)], [.44, .375, .300, .245, .200, .165, .125], .16); b.chain([f'tail{i}' for i in range(5)], T, [.27, .20, .145, .100, .062, .016], .10)
rs = np.random.default_rng(3)
for z in np.linspace(.74, -1.0, 12):
    bn_ = 'chest' if z > .26 else 'spine' if z > -.40 else 'hips'; w = np.interp(z, [-1., -.6, .5, .8], [.25, .44, .46, .32]); z1, z2 = z + rs.uniform(-.07, .07), z + rs.uniform(-.13, .13); r0 = rs.uniform(.050, .075); b.cap(bn_, [.10, 1.58, z], [w * .80, 1.38, z1], r0 * 1.2, r0, .035); b.cap(bn_, [w * .80, 1.38, z1], [w * 1.03, 1.08, z2], r0, r0 * .7, .03)
    for sg in (-1, 1): b.cap(bn_, [w * .84, 1.34, z1], [w * 1.01, 1.12 - .06 * sg, z1 + sg * .085], r0 * .62, r0 * .35, .02)
for i, z in enumerate((-1.2, -1.42, -1.66, -1.92, -2.2)): q = .24 - .033 * i; b.cap(f'tail{min(4, i)}', [0, 1.22 - .05 * i, z], [q, 1.02 - .03 * i, z - .05], .06 - .007 * i, .035 - .005 * i, .03)
FL = [V(.29, 1.10, .58), V(.33, .62, .62), V(.33, .15, .62)]; BL = [V(.29, 1.06, -.60), V(.33, .62, -.54), V(.33, .15, -.64)]
for n, P, par in (('f', FL, 'chest'), ('b', BL, 'hips')):
    K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2]); b.cap(n + 'aR', P[0], P[1], .225, .172, .09); b.cap(n + 'bR', P[1], P[2], .168, .158, .05); b.cap(n + 'cR', P[2] + V(0, .0, 0), P[2] + V(0, -.055, .02), .175, .192, .05)
    fw = 1 if n == 'f' else -1; b.ell(n + 'aR', lerp(P[0], P[1], .22), [.225, .25, .235], .10); b.ell(n + 'bR', P[1] + V(0, -.02, -.035 * fw), [.172, .15, .175], .09); b.ell(n + 'bR', lerp(P[1], P[2], .34) + V(0, 0, .022 * fw), [.170, .17, .172], .09); b.ell(n + 'aR', lerp(P[0], P[1], .62) + V(.015, 0, .03 * fw), [.175, .19, .175], .08)
    for a in np.linspace(-1., 1., 5): b.ell(n + 'cR', P[2] + V(np.sin(a) * .182, -.098, .02 + np.cos(a) * .182), [.046, .050, .042], .015, rot(0, np.degrees(a)))
# ---------------------------------------------------------------- the head: a strong wedge of a skull, a short soft muzzle, two real eyeballs in smooth lids
E_, C_ = K._e, K._c
E_('head', (0, .045, -.07), (.162, .156, .220), .06); E_('head', (.100, -.055, -.01), (.080, .112, .148), .06)      # skull and cheek, as they were: horns and neck sit on them
C_('head', (0, .010, .06), (0, -.036, .285), .122, .092, .06); C_('head', (0, .078, .06), (0, .012, .275), .070, .052, .07)      # the wedge, with one calm line from the brow to the nose
E_('head', (0, -.046, .318), (.104, .076, .088), .06); C_('head', (.118, -.020, .02), (.072, -.050, .25), .052, .036, .06)      # round soft end; the cheekbone runs forward into it
E_('jaw', (0, -.128, .09), (.106, .056, .170), .05); C_('jaw', (0, -.130, .16), (0, -.116, .305), .084, .060, .045); E_('jaw', (0, -.122, .285), (.090, .048, .088), .045)
E_('head', (0, -.070, -.085), (.112, .105, .145), .07); C_('jaw', (0, -.138, .03), (0, -.095, -.10), .072, .085, .06)      # the throat flows into the neck
for z, w in ((-.16, .14), (-.26, .13)): C_('head', (0, -.12, z), (w, .02, z - .04), .030, .024, .035)
C_('head', (.080, .094, .135), (.128, .100, .030), .016, .026, .060); C_('head', (.128, .100, .030), (.112, .108, -.090), .026, .030, .060)      # the ridge over the eye belongs to the skull and runs level back to the horns
K.nz = .45; K.nos = []
NO = V(.047, .012, .352)      # nostrils: small, high on the muzzle, with a soft rim
E_('head', tuple(NO - V(.002, .004, .020)), (.028, .024, .030), .030); b.cut('head', h(*(NO + V(.004, .008, .012))), V(.0125, .0085, .022) * H, .012 * H, rot(-34, 28, 18))
ES = .066; RB = 1.60; ED = unit(V(.73, .03, .68)); EO = V(.143, .040, .112); EC = EO - ED * ES * RB      # half width of an eye, radius of the ball in half widths, where it looks, front and middle of the ball
EU = unit(np.cross(V(0, 1, 0), ED)); EV = np.cross(ED, EU); R_ = np.stack([EU, EV, ED], 1)
E_('head', tuple(EC), (ES * RB * 1.03,) * 3, .035)      # the mound: skin round the ball
K.freeze(); BASE0 = K.base
def ondir(x, y): r_ = np.hypot(x, y) + 1e-9; a_ = r_ / RB; return ED * np.cos(a_)[..., None] + (EU * (x / r_)[..., None] + EV * (y / r_)[..., None]) * np.sin(a_)[..., None]
onball = lambda x, y, up_: EC + ondir(x, y) * (RB + np.asarray(up_))[..., None] * ES      # x outward, y up, in half widths along the ball; up_: height over it
OPEN = [(-1.00, -.10), (-.80, .24), (-.40, .47), (.08, .55), (.55, .49), (.88, .26), (1.03, -.06), (.88, -.40), (.50, -.64), (.0, -.73), (-.50, -.62), (-.84, -.38)]
from scipy.ndimage import gaussian_filter1d
NL = 60; oc = catmull([V(x_, y_, 0) for x_, y_ in OPEN * 3], NL * 30)[:, :2]; oc = oc[len(oc) // 3 - 60:2 * len(oc) // 3 + 60]; k0 = int(np.argmin(np.hypot(*(oc[:200] - np.array(OPEN[0])).T))); k1 = 400 + int(np.argmin(np.hypot(*(oc[400:] - np.array(OPEN[0])).T))); oc = oc[k0:k1]; ln = np.r_[0, np.cumsum(np.hypot(*np.diff(oc, axis=0).T))]; oc = np.stack([np.interp(np.linspace(0, ln[-1], NL, endpoint=False), ln, oc[:, a_]) for a_ in (0, 1)], 1); oc = gaussian_filter1d(oc, .8, axis=0, mode='wrap')
tn = np.roll(oc, -1, 0) - np.roll(oc, 1, 0); on = np.stack([-tn[:, 1], tn[:, 0]], 1); on /= np.linalg.norm(on, axis=1, keepdims=True); on = on if (on * oc).sum() > 0 else -on; on = gaussian_filter1d(on, 2., axis=0, mode='wrap'); on /= np.linalg.norm(on, axis=1, keepdims=True); upl = smooth(-.35, .55, on[:, 1])
def skinh(q): return gaussian_filter1d(np.array([(np.linalg.norm(K.hit(h(*EC), d_, .30)[0] - h(*EC)) / H / ES) - RB for d_ in ondir(q[:, 0], q[:, 1])]), 1.5, mode='wrap')
LID = []; thick = lerp(.78, 1.25, upl); wide_ = lerp(.92, 1.18, upl)
for d_, up_, w_ in ((.0, -.08, 0), (.0, .035, 0), (.022, .075, 0), (.075, .112, 0), (.150, .130, 0), (.235, .125, .15), (.315, .085, .55), (.385, .020, .92), (.455, -.06, 1.)): q_ = oc + on * (d_ * wide_)[:, None]; hh_ = up_ * (thick if up_ > .04 else 1.); LID.append(onball(q_[:, 0], q_[:, 1], hh_ if w_ == 0 else lerp(hh_, skinh(q_) + up_, w_)))
LID = np.array(LID); NR = len(LID); b.cut('head', h(*onball(np.array(0.), np.array(-.09), np.array(.0))), V(1.24, .84, .72) * ES * H, .010 * H, R_)      # the socket; its edge lies hidden under the lids
LV = (hc + LID * H).reshape(-1, 3); LF = np.array([t for i in range(NR - 1) for j in range(NL) for t in ([i * NL + j, i * NL + (j + 1) % NL, (i + 1) * NL + j], [i * NL + (j + 1) % NL, (i + 1) * NL + (j + 1) % NL, (i + 1) * NL + j])]); nn = np.cross(LV[LF[:, 1]] - LV[LF[:, 0]], LV[LF[:, 2]] - LV[LF[:, 0]]); LF = LF if (nn[4 * NL * 2:5 * NL * 2] @ ED).sum() > 0 else LF[:, ::-1]
def lidskin(P, N, x):      # the same hide as the head, moist and darker only at the very edge
    x = np.clip(x - 2 * np.floor(x / 2 + 1e-4), 0, 1); c, hm, r, e = K._skin(P, N); return mix(c, X('#4c3440'), smooth(.30, .14, x) * .85), hm, r, e
def balls(iris, one, S=1024):
    gx, gy = np.linspace(-1.5, 1.5, 41), np.linspace(-1.1, 1.1, 31); x_, y_ = [q.ravel() for q in np.meshgrid(gx, gy)]; dd = ondir(x_, y_); v = h(0, 0, 0) + (EC + dd * RB * ES) * H; f = np.array([t for j in range(30) for i in range(40) for t in ([j * 41 + i, j * 41 + i + 1, (j + 1) * 41 + i + 1], [j * 41 + i, (j + 1) * 41 + i + 1, (j + 1) * 41 + i])]); m = np.hypot(x_[f].mean(1) / 1.32, (y_[f].mean(1) + .08) / .98) < 1; f = f[m]; us = np.unique(f); re_ = np.zeros(len(v), int); re_[us] = np.arange(len(us)); v, dd, f = v[us], dd[us], re_[f]; uv = np.c_[x_[us] / 3 + .5, .5 - y_[us] / 2.2]
    if np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]) @ ED < 0: f = f[:, ::-1]
    y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) * 3, (.5 - y) * 2.2; IR = (.0, -.05, .86); r = np.hypot(x - IR[0], y - IR[1]) / IR[2]; a = np.arctan2(y - IR[1], x - IR[0]); w = noise3(np.c_[(np.cos(a) * 3).ravel(), (np.sin(a) * 3).ravel(), (r * 1.2).ravel()], 1.6, 3).reshape(r.shape) - .5
    c = ramp(['#ffd98a', '#f3ab3c', '#cf7a1e', '#8a4412', '#3a1a0c'], np.clip((r - .34) / .66 + .22 * w + .10 * smooth(-.5, .6, y), 0, 1).ravel()).reshape(r.shape + (3,)); c = mix(c, X('#2a1612'), smooth(.96, 1.06, r)); PU = (.40, .42); c = mix(c, X('#0b0608'), smooth(1.06, .94, np.hypot((x - IR[0]) / (PU[0] * IR[2]), (y - IR[1]) / (PU[1] * IR[2])))); e = c * (.16 * smooth(1.02, .85, r) * smooth(.36, .50, r))[..., None]
    c, e = alive(c, e, x, y, iris=IR, pupil=PU, top=.56, light=(-.30, .34), shadow=.75, glow=.6, wet=.2); pic = lambda q: Image.fromarray((srgb(np.clip(q, 0, 1)) * 255 + .5).astype(np.uint8))
    return dict(name='eye', v=np.vstack([v, v * V(-1, 1, 1)]), n=np.vstack([dd, dd * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([f, f[:, ::-1] + len(v)]), w=one(2 * len(v), 'head'), color=pic(c), emit=pic(e), rough=.85)
K._eyes = balls; K.dec = [dict(o=h(*EO), z=1e-4)]      # the eyes are the two balls above
K.put(LV, LF, np.repeat(np.linspace(0, 1, NR), NL), lidskin, 'head', True, hard=False)
MY = lambda z: np.interp(z, [.05, .12, .20, .30, .40], [-.070, -.079, -.091, -.097, -.095]); K.my = lambda P: hc[1] + H * MY((P[:, 2] - hc[2]) / H)      # the closed mouth: one fine line; head above it, jaw below it
K.freeze(); lipz = np.linspace(.115, .42, 60); LIP = []
for a_ in np.radians(np.linspace(0, 104, 60)):
    o_ = V(0, -.092, .20); y_ = -.095
    for _ in range(3): p_, _n = K.hit(h(0, y_, .20), V(np.sin(a_), 0, np.cos(a_)), .5); q_ = (p_ - hc) / H; y_ = float(MY(q_[2]))
    LIP.append(V(q_[0], y_, q_[2]))
LIP = np.array([q_ for q_ in LIP if q_[2] > .105]); LIPT = cKDTree(catmull(list(LIP), 400))
for q_, s_ in zip(LIP[:-1:2], LIP[2::2]): b.cap('head', h(*q_), h(*s_), .0075 * H, .0075 * H, .014 * H); b.p[-1] = b.p[-1][:-1] + (-1,)      # a soft groove, not a slot
K.freeze()
# ================================================================ rock, forest, snow
ROSE = ['#d88a94', '#a85a70', '#f0b4a8', '#7a5088', '#c87888', '#8a7ab0', '#f4d0bc']
base_ = stone(['#2e2440', '#6a4a66', '#a87480', '#e0b0a4'], 3., 1.3, .36, .55, rim='#c49c98', strata=((.1, 1, .16), .120, ['#a87480', '#8a5a6e', '#c08c8c', '#94647a'], .32, 1.6), seed=7)
def peak(y0, ht, moss=1., line_=0.):      # snow lies on the upper part of every peak, moss and grass at its foot
    def fn(P, N, x):
        c, hm, r, e = base_(P, N, x); t = (P[:, 1] - y0) / ht; w = noise3(P, 3.4, 3) - .5; g = noise3(P, 28., 2) - .5; m = smooth(.35, .62, N[:, 1] + .5 * w + .2 * g) * smooth(.62, .30, t + .3 * w) * moss; c = mix(c, ramp(['#123c34', '#2a6a40', '#7fa850'], np.clip(.42 + 1.2 * g + .6 * w, 0, 1)), m); s_ = smooth(.44, .62, t - line_ + .40 * w + .16 * g + .20 * (N[:, 1] - .3)); c = mix(c, mix(X('#b4c4f0'), X('#ffffff'), np.clip(.55 + N[:, 1] * .7, 0, 1)), s_); return c, hm + .004 * m, r - .2 * s_, e + X('#c8dcff') * (s_ * .05)[:, None]
    return fn
woods = lambda P, N, x: (lambda c: (c[0] * .72, c[1], c[2], c[3]))(ea.needles(P, N, x))
def fir8(p, s_, bone, seed, paint, mirror=False):      # two open tiers of four faces: 8 triangles
    rg_ = np.random.default_rng(seed); p = V(*p); v, f = [], []
    for t0, t1, r_ in ((.04, .66, .33), (.40, 1.08, .22)):
        a_ = np.arange(4) / 4 * 6.283 + rg_.uniform(0, 1.6); m = len(v); v += [p + V(np.cos(q) * r_ * s_, t0 * s_, np.sin(q) * r_ * s_) for q in a_] + [p + V(0, t1 * s_, 0)]; f += [[m + (q + 1) % 4, m + q, m + 4] for q in range(4)]
    K.put(np.array(v), np.array(f), .6, paint, bone, mirror)
K.fir = fir8
TRI = []; bl = K.bline = catmull([N_[2], N_[1], N_[0], V(0, 1.56, .30), V(0, 1.58, -.20), V(0, 1.46, -.70)] + T[:5], 200); rg = np.random.default_rng(4)
def zb(z): return 'neck1' if z > 1.18 else 'neck' if z > .84 else 'chest' if z > .26 else 'spine' if z > -.40 else 'hips' if z > -1.05 else 'tail0' if z > -1.42 else 'tail1' if z > -1.86 else 'tail2' if z > -2.30 else 'tail3'
MAIN = [(1.06, .20, .10, .05), (.82, .36, .19, -.05), (.52, .62, .30, .05), (.18, .84, .36, -.06), (-.18, 1.04, .42, .04), (-.55, .76, .34, -.06), (-.86, .80, .31, .05), (-1.18, .52, .23, -.03), (-1.48, .44, .18, .02), (-1.78, .31, .135, -.01), (-2.06, .24, .100, .01), (-2.32, .17, .072, 0), (-2.56, .12, .050, 0)]
PRF = lambda ht, rad: [(0, rad * 1.25), (ht * .14, rad * 1.02), (ht * .27, rad * .80), (ht * .41, rad * .60), (ht * .55, rad * .44), (ht * .68, rad * .30), (ht * .81, rad * .185), (ht * .92, rad * .085), (ht, rad * .012)]
FOOT = [(.40, .27, .34, .20), (.30, -.29, .38, .20), (.02, .32, .42, .22), (-.14, -.31, .40, .21), (-.40, .30, .42, .22), (-.56, -.29, .38, .20), (-.74, .27, .36, .19), (-.92, -.24, .30, .17), (-1.10, .20, .24, .14), (-1.36, -.15, .20, .12), (.62, .22, .22, .16), (.66, -.22, .24, .16)]
gp = np.random.default_rng(12); LOW = [(z + gp.uniform(-.05, .05), sg * np.interp(z, [-2.2, -1.2, -.6, .5, .9], [.10, .24, .43, .45, .36]) * gp.uniform(.92, 1.10), gp.uniform(.09, .20) * np.interp(z, [-2.2, -1., .9], [.4, 1., .9]), gp.uniform(.15, .21)) for sg in (-1, 1) for z in np.arange(.86, -2.1, -.21)]      # a chain in the middle, a lower one on each side, foothills over the flanks
PK = np.array([(z, x * 1.6, ht * 1.18, rad * 1.30 + .05) for z, ht, rad, x in MAIN] + [(z, x * 1.05, ht * 1.35, rad * 1.30) for z, x, ht, rad in FOOT] + LOW); nz_, nu_ = 190, 61; ZZ, UU = np.linspace(1.14, -2.66, nz_), np.linspace(-1, 1, nu_); BS = np.zeros((nz_, nu_, 3)); DR = np.zeros((nz_, nu_, 3))
zc_, uc_ = np.linspace(1.14, -2.66, 39), np.linspace(-1, 1, 13); BC = np.zeros((39, 13, 3))
for i, z in enumerate(zc_):
    c = V(0, np.interp(z, [-2.8, -1.9, -1.2, -.6, .6, 1.2], [1.0, .97, 1.06, 1.14, 1.20, 1.62]), z)
    for j, u in enumerate(uc_[6:]): p, _ = K.hit(c, V(np.sin(u * 1.30), np.cos(u * 1.30), 0), 1.0); BC[i, 6 + j] = p; BC[i, 6 - j] = p * V(-1, 1, 1)
from scipy.interpolate import RegularGridInterpolator
BS = RegularGridInterpolator((-zc_, uc_), BC)(np.stack(np.meshgrid(-ZZ, UU, indexing='ij'), -1)); DR[:] = unit3(np.c_[np.sin(UU * 1.30) * .85, np.ones(nu_), np.zeros(nu_)])[None]
A_g = BS.reshape(-1, 3); rn = lambda P, f_, s_: 1 - np.abs(2 * noise3(P + s_, f_, 1) - 1); rid = .55 * rn(A_g, 2.6, 3.) + .30 * rn(A_g, 5.5, 7.) + .15 * rn(A_g, 11., 11.); wz = noise3(A_g, 3., 2) - .5; lo_, hi_ = np.percentile(rid, [4, 98]); rid = np.clip((rid - lo_) / (hi_ - lo_), 0, 1)
hh = np.zeros(len(A_g))
for z, x, ht, R_k in PK: d_ = np.hypot(A_g[:, 2] - z + .12 * wz, A_g[:, 0] - x + .10 * wz); hh = np.maximum(hh, ht * np.clip(1 - d_ / R_k, 0, 1) ** 1.40)
ENV = np.interp(A_g[:, 2], np.sort(PK[:, 0]), PK[np.argsort(PK[:, 0]), 2]); ENV = np.maximum(ENV, .12); fall_ = smooth(1., .74, np.abs(np.tile(UU, nz_))) * smooth(1.14, 1.02, A_g[:, 2]) * smooth(-2.66, -2.5, A_g[:, 2]); hh = (hh * (.58 + .56 * rid) + .10 * ENV ** .5 * rid) * fall_ - .022 * (1 - fall_)      # spurs and valleys: ridged folds over a chain of summits
gi = lambda z: np.argmin(np.abs(ZZ - z)); G0 = (A_g + DR.reshape(-1, 3) * hh[:, None]).reshape(nz_, nu_, 3); path = []; j = nu_ // 2 + 3; i = gi(.02)
while j < nu_ - 1: path.append((i, j)); c_ = [(i + di, j + 1) for di in (-3, -2, -1, 0, 1, 2, 3)]; i, j = min(c_, key=lambda q: G0[q][1] + .015 * abs(q[0] - gi(.10)))      # the water looks for the lowest way out
bed = np.exp(-(cKDTree(catmull([A_g.reshape(nz_, nu_, 3)[q] for q in path], 120)).query(A_g)[0] / .050) ** 2) * fall_; hh = hh - bed * (.035 + .10 * np.clip(hh, 0, .6))      # and has cut its bed
GV = A_g + DR.reshape(-1, 3) * hh[:, None] + np.c_[(noise3(A_g, 14., 2) - .5) * .05, 0 * hh, (noise3(A_g + 9, 14., 2) - .5) * .05] * fall_[:, None]; TOP = np.interp(A_g[:, 2], sorted(m_[0] for m_ in MAIN), [m_[1] * .98 for m_ in sorted(MAIN)]); GX = np.clip(hh / np.maximum(TOP, .16), 0, 1) * .98 + .01      # snow is measured from the summits of the chain
IJ = catmull([V(q[0], q[1], 0) for q in path], 400)[:, :2]; RP0 = RegularGridInterpolator((np.arange(nz_), np.arange(nu_)), GV.reshape(nz_, nu_, 3))(np.clip(IJ, 0, [nz_ - 1, nu_ - 1])); RT = cKDTree(RP0)
def range_(P, N, x):      # x: how far up the slope
    x = np.clip(x - 2 * np.floor(x / 2 + 1e-4), 0, 1); c, hm, r, e = base_(P, N, x * 0 + .5); w = noise3(P, 3.4, 3) - .5; g = noise3(P, 28., 2) - .5; g2 = noise3(P * V(1, .35, 1), 16., 3) - .5; c = c * (.62 + .9 * g2 + .25 * smooth(.1, .5, x))[:, None]; sc_ = smooth(.16, .03, x + .5 * g2 + .16 * w); c = mix(c, ramp(['#30263f', '#6b566e', '#a78c98', '#e0ccc0'], np.clip(.45 + .35 * N[:, 1] + 1.6 * g2 + g, 0, 1)), sc_); m = smooth(.30, .55, N[:, 1] + .5 * w + .3 * g) * smooth(.40, .18, x + .25 * w); c = mix(c, ramp(['#123c34', '#2a6a40', '#7fa850'], np.clip(.42 + 1.2 * g + .6 * w, 0, 1)), m); rb = noise3(P * V(1, .22, 1), 13., 3) - .5; s_ = smooth(.55, .62, x + .26 * w + .14 * g + .75 * rb + .42 * (N[:, 1] - .45)); c = mix(c, ramp(['#6f86c4', '#a9bce6', '#e8f0ff', '#ffffff'], np.clip(.18 + N[:, 1] * .75 + .35 * N[:, 0] + .8 * rb, 0, 1)), s_); dr, ir = RT.query(P); ir = ir / 399.; bw = lerp(.014, .040, ir) * (1 + .5 * (noise3(P, 11., 2) - .5)); wt = smooth(bw + .005, bw - .002, dr); bank = smooth(bw + .035, bw, dr) * (1 - wt); fl = noise3(np.c_[P[:, 2] * 14, ir * 2.2, 0 * ir], 9., 3) - .5; wc = mix(ramp(['#0f5a78', '#1fa0b0', '#5ce0dc'], np.clip(.5 + 1.4 * fl, 0, 1)), X('#f4fffc'), smooth(.05, .22, fl + .5 * g) * .85); c = c * (1 - .45 * bank)[:, None]; c = mix(c, wc, wt); s_ = s_ * (1 - wt); e = e * (1 - wt)[:, None] + wc * (wt * .16)[:, None]; return c, hm * 1.4 + .012 * g2 * (1 - s_), r - .2 * s_, e + X('#c8dcff') * (s_ * .05)[:, None]
FQ = np.array([t for i in range(nz_ - 1) for j in range(nu_ - 1) for t in (([i * nu_ + j, i * nu_ + j + 1, (i + 1) * nu_ + j], [i * nu_ + j + 1, (i + 1) * nu_ + j + 1, (i + 1) * nu_ + j]) if (i + j) % 2 else ([i * nu_ + j, i * nu_ + j + 1, (i + 1) * nu_ + j + 1], [i * nu_ + j, (i + 1) * nu_ + j + 1, (i + 1) * nu_ + j]))]); q_ = nu_ * 60 + nu_ // 2; nn = np.cross(GV[FQ[q_, 1]] - GV[FQ[q_, 0]], GV[FQ[q_, 2]] - GV[FQ[q_, 0]]); FQ = FQ if nn[1] > 0 else FQ[:, ::-1]; fb = np.array([zb(z) for z in A_g[FQ].mean(1)[:, 2]])
for bn_ in dict.fromkeys(fb): K.put(GV, FQ[fb == bn_], GX, range_, str(bn_), hard=False); TRI.append((GV[FQ[(fb == bn_) & (GX[FQ].max(1) < .34)]], str(bn_)))
for i, t in enumerate(np.linspace(.18, .97, 13)):      # the neck is the last ridge: small crags climb it as far as the cloud
    nl = catmull([V(0, 1.50, .74)] + N_, 60); c = nl[int(t * 59)]; T_ = unit(nl[min(59, int(t * 59) + 1)] - nl[int(t * 59) - 1]); up = unit(np.cross(V(1, 0, 0), T_) * V(0, 1, 1)); up = up if up[1] > 0 or up[2] < 0 else -up; up = up if up[2] < 0 else -up; q, n = K.hit(c, up, .8); ht = .30 - .17 * t; x_ = .035 * (-1) ** i; bn_ = 'neck' if c[1] < 1.88 else 'neck1' if c[1] < 2.32 else 'neck2' if c[1] < 2.72 else 'neck3'; TRI.append((K.crag(q + V(x_, 0, 0) - up * .05, PRF(ht, ht * .52), 8, 150 + i, peak(q[1] - .2, .75), bn_, up=tuple(unit(up + V(0, .7, 0)))), bn_))
nw = 0
for i, (t_, bn_) in enumerate(TRI): nw += K.wood(t_, min(42, len(t_) // 17) if len(t_) > 60 else 3, bn_, .074, .048, 7 + i, woods, None)
fg = np.random.default_rng(31); GQ = GV.reshape(nz_, nu_, 3); nb_ = 0
for k_ in range(420):
    i_ = int(fg.integers(8, nz_ - 14)); sg_ = 1 if k_ % 2 else -1; j_ = int(round((sg_ * fg.uniform(.66, .97) + 1) / 2 * (nu_ - 1))); q_ = GQ[i_, j_]
    if noise3(q_[None], 3.5, 2)[0] < .42: continue
    K.fir(q_ - V(0, .016, 0), .066 + .060 * fg.uniform(), zb(q_[2]), 3000 + k_, woods); nb_ += 1
print('trees at the foot', nb_)
P, N, r = K.seeds((0, .62, -1.9), (.66, 2.1, 1.5), .043, lambda P, N: (N[:, 1] > -.12) & (N[:, 1] < .95) & (noise3(P, 2.6, 2) + .12 * N[:, 1] > .50 + .12 * smooth(1.0, .7, P[:, 1]) + .15 * smooth(1.7, 2.1, P[:, 1])), seed=6); print('trees on ridge', nw, 'on flanks', len(P)); bn_ = K.nearbone(P)
for i in np.random.default_rng(1).permutation(len(P))[:240]: K.fir(P[i] - V(0, .016, 0), .064 + .058 * h01(np.array([float(i)]), 2)[0], bn_[i], 900 + int(i), woods, True)
P, N, r = K.seeds((0, .80, -1.9), (.60, 1.75, 1.1), .050, lambda P, N: (N[:, 0] > .25) & (noise3(P, 3., 2) > .40 + .55 * smooth(1.35, .85, P[:, 1])), seed=16); bn_ = K.nearbone(P); g_ = np.random.default_rng(5)
SCR = stone(['#30263f', '#6b566e', '#a78c98', '#e0ccc0'], 4., 1.2, .4, .5, rim='#c49c98', seed=8)
for i in range(min(110, len(P))): K.chunk(P[i] + N[i] * .004, g_.uniform(.014, .038) * (1 if g_.uniform() < .8 else 1.5), SCR if i % 3 else base_, bn_[i], 1200 + i, (1.2, .7, 1.), 9, mirror=True)      # scree: the hide breaks into stones before it becomes the mountain
# ================================================================ weather
cl = lambda dark, glow: (lambda P, N, x: (lambda w: (mix(ramp(dark, np.clip(.45 + .42 * N[:, 1] + .7 * w, 0, 1)), X('#ffffff'), 0 * w), .008 * w, np.full(len(P), 1.), ramp(dark, np.clip(.45 + .42 * N[:, 1] + .7 * w, 0, 1)) * glow))(noise3(P, 9., 3) - .5))
CN = V(0, 2.34, 1.63); white, storm = cl(['#7f8cb8', '#c4cfe8', '#ffffff'], .10), cl(['#1c1a34', '#454468', '#8f8fb4'], .10)
def puff(c, r_, bone, paint, seed): v, f = ek.blob(np.random.default_rng(seed), 2); K.put(v / np.linalg.norm(v, axis=1).mean() * r_ * V(1.15, .72, 1.15) + V(*c), f, .5, paint, bone, hard=False)
B('ring0', 'neck2', CN); rg = np.random.default_rng(9)
def bank(C, R_, bone, paint, k_=.035, cell=.014, tris=2600, seed=3):      # soft balls melted into one cloud, its underside flatter, its skin billowing
    from skimage.measure import marching_cubes
    C = np.array(C); R_ = np.array(R_); lo = (C - R_[:, None]).min(0) - .08; hi = (C + R_[:, None]).max(0) + .08; n = ((hi - lo) / cell).astype(int) + 1; G = np.stack(np.meshgrid(*[lo[a] + np.arange(n[a]) * cell for a in range(3)], indexing='ij'), -1).reshape(-1, 3)
    d = np.full(len(G), 9.)
    for c, r_ in zip(C, R_): q = (G - c) * V(1, 1.28, 1); q[:, 1] *= np.where(q[:, 1] < 0, 1.45, 1.); e = np.linalg.norm(q, axis=1) - r_; t_ = np.clip(.5 + .5 * (d - e) / k_, 0, 1); d = d * (1 - t_) + e * t_ - k_ * t_ * (1 - t_)
    d = d - .045 * (noise3(G + seed, 8., 2) - .5)
    v, f, _, _ = marching_cubes(d.reshape(n), 0.); v = lo + v * cell; v, f = kit.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=tris); v = np.asarray(v, float); f = np.asarray(f); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    if (v[f[:, 0]] * nn).sum() - (v[f].mean(1).mean(0) * nn).sum() < 0: f = f[:, ::-1]
    K.put(v, f, .5, paint, bone, hard=False)
white, storm = cl(['#7f8cb8', '#c4cfe8', '#ffffff'], .10), cl(['#1c1a34', '#454468', '#8f8fb4'], .10)
def puff(c, r_, bone, paint, seed): v, f = ek.blob(np.random.default_rng(seed), 2); K.put(v / np.linalg.norm(v, axis=1).mean() * r_ * V(1.15, .72, 1.15) + V(*c), f, .5, paint, bone, hard=False)
ringp = lambda a, R0, y: CN + V(np.sin(a) * R0, y, np.cos(a) * R0)
CL, CR_ = [], []      # angle round the neck: 0 in front, negative on its right side, where the bank is heaped
for a, R0, y, r_ in ((-2.65, .43, .00, .055), (-2.38, .46, .02, .105), (-2.05, .50, .04, .160), (-1.70, .53, .07, .195), (-1.72, .58, .25, .130), (-1.35, .55, .03, .180), (-1.40, .50, .23, .125), (-1.00, .52, .07, .150), (-1.08, .68, -.01, .100), (-.64, .47, .01, .120), (-.30, .43, .02, .095), (.02, .41, .00, .070), (.30, .41, -.01, .048), (.52, .42, -.01, .028), (-1.95, .68, -.02, .095), (-.85, .60, .11, .085)):
    CL.append(ringp(a, R0, y)); CR_.append(r_)
for q in (1, 2): pass
bank(CL, CR_, 'ring0', white, k_=.070, tris=3200)
SC = V(.43, 1.66, -.84); B('orb0', 'hips', SC)      # the storm at the hip
for i, (x, y, z, r_) in enumerate(((0, 0, 0, .15), (.10, .02, .14, .115), (-.06, .02, -.16, .12), (.04, .08, .02, .12), (.02, -.02, .26, .075), (-.03, -.01, -.28, .08))): puff(SC + V(x, y, z), r_, 'orb0', storm, 200 + i)
bolt = lambda P, N, x: (np.tile(X('#fff2b0'), (len(P), 1)), 0 * P[:, 0], np.full(len(P), .5), np.tile(X('#ffe070') * 2., (len(P), 1)))
for (z0, k) in ((.02, 1.), (-.17, .7)): Z = [SC + V(.03, -.08, z0), SC + V(.05, -.20 * k, z0 + .05), SC + V(.05, -.21 * k, z0 - .02), SC + V(.08, -.40 * k, z0 + .02)]; q = sweep(Z, [.012, .012, .010, .001], n=14, seg=5, up=(1, 0, 0)); K.put(q[0], q[1], .5, bolt, 'orb0', hard=False)
rainp = lambda P, N, x: (np.tile(X('#a8c8ff'), (len(P), 1)), 0 * x, np.full(len(P), .55), np.tile(X('#a8c8ff') * .15, (len(P), 1)))
rg = np.random.default_rng(2)
for i in range(26): p = SC + V(rg.uniform(-.06, .14), -.09 - rg.uniform(0, .16), rg.uniform(-.26, .28)); q = sweep([p, p + V(.012, -.07, -.008)], [.0028, .0006], n=3, seg=4, up=(1, 0, 0)); K.glass(q[0], q[1], .5, rainp, 'orb0', hard=False)
# ================================================================ painting: meadow above, storm violet in the shade below
eo = V(*EO)
def land(A, N, q, P):
    w = noise3(A, 2.4, 3) - .5; g = noise3(A, 16., 3) - .5; g2 = noise3(A, 60., 2) - .5; f_ = np.abs(noise3(A, 34., 2) - .5); v = np.clip(.36 + .34 * N[:, 1] + .6 * w + .7 * g + .9 * g2, 0, 1); c = ramp(['#0f3030', '#23573c', '#5a8a48', '#b4c06a'], v); rk = ramp(['#30263f', '#6b566e', '#a78c98', '#e0ccc0'], np.clip(.45 + .35 * N[:, 1] + 1.2 * (noise3(A * V(1, .25, 1), 14., 3) - .5) + .8 * g2, 0, 1)); st = smooth(.35, .05, N[:, 1] + .9 * w + .3 * g); lo = smooth(.95, .55, A[:, 1] + .3 * w); c = mix(c, rk, np.clip(st * .75 + lo * .9, 0, 1)); y = A[:, 1] + .35 * w + .10 * g; hdd = np.linalg.norm(A - hc, axis=1) / H; ny = smooth(1.85, 3.05, y + .25 * g + .35 * g2) * lerp(smooth(.45, .8, N[:, 1] + .5 * w) * smooth(.10, .06, np.abs(q[:, 0])) * smooth(-.05, -.11, q[:, 2]), .80, smooth(.55, 1.5, hdd)); c = mix(c, mix(rk, X('#8f9cc0'), .35), smooth(1.75, 2.05, y) * .8 * smooth(.5, .9, hdd)); c = mix(c, mix(rk, X('#a89ab0'), .30), smooth(1.60, .55, hdd) * .92); c = mix(c, ramp(['#8797bc', '#c6d2ea', '#ffffff'], np.clip(.5 + .5 * N[:, 1] + .8 * g, 0, 1)), ny * smooth(-.75, .95, N[:, 1] + .5 * w + .8 * g)); mist = smooth(.10, .0, np.abs(A[:, 1] - 1.02 - .12 * w)) * smooth(.3, -.2, N[:, 1]) * .30; mj = smooth(.030, .008, f_) * smooth(-.25, .35, N[:, 1] + .8 * w) * smooth(2.1, 1.5, A[:, 1]); c = mix(c, X('#4a7a3c') * (.7 + .8 * g2)[:, None], mj * .8); return np.ones(len(A)), mix(c, X('#a9b8d8'), mist), 0
def brow_snow(A, N, q, P):      # thin snow on the crown of the skull between the horns, running down into the nape; nothing above the eyes
    w = noise3(A, 17., 3) - .5; w2 = noise3(A, 55., 2) - .5; near_ = smooth(.70, .52, np.linalg.norm(A - hc, axis=1) / H)
    m = smooth(.085, .045, np.abs(q[:, 0]) + .07 * w) * smooth(-.02, -.09, q[:, 2] + .08 * w) * smooth(.08, .13, q[:, 1] + .06 * w) * smooth(.05, .40, N[:, 1] + w) * near_
    return m, ramp(['#93a6d0', '#d4def4', '#ffffff'], np.clip(.55 + .5 * N[:, 1] + 1.0 * w2 + .5 * w, 0, 1)), .06
K.pal('claw', ['#5a4a70', '#c8b0b8', '#f4ead8'], rough=.7); K.pal('leaf', ['#b87a1a', '#ffcf4a', '#fff2a8'], rough=.6)
K.coat('#4a9a70', '#3a7a78', '#5a4a88', tex='scales', size=.036, relief=.9, tone=.14, gap=.42, mouthc='#8a7080', rough=.9, marks=[land, brow_snow])
for bn, P in (('fcR', FL), ('bcR', BL)):
    for a in np.linspace(-1., 1., 5): K.shard(P[2] + V(np.sin(a) * .208, -.108, .02 + np.cos(a) * .208), V(np.sin(a), -.2, np.cos(a)), .050, .034, base_, bn, True, sides=5, seed=int(a * 9 + 20), flat=.75)
def horn_(o, d_, L_):      # below the rock of the brow, above it bare rose stone, snow only on the last third
    pk = peak(o[1], 9., 0.)
    def fn(P, N, x):
        c, hm, r_, e = pk(P, N, x); t = np.clip((P - o) @ d_ / L_, 0, 1); w = noise3(P, 9., 3) - .5; g = noise3(P, 40., 2) - .5; c = mix(ramp(['#4a3c54', '#86707e', '#c0a8a8'], np.clip(.5 + .35 * N[:, 1] + 1.1 * w + .5 * g, 0, 1)), c, smooth(.10, .42, t + .3 * w)); s_ = smooth(.60, .70, t + .30 * w + .10 * N[:, 1]); return mix(c, ramp(['#8fa6dc', '#dfe9ff', '#ffffff'], np.clip(.45 + .6 * N[:, 1] + .6 * w, 0, 1)), s_), hm, r_, e + X('#c8dcff') * (s_ * .06)[:, None]
    return fn
for x_, y_, z_, d_, ht, k_, lean_, mir in ((.062, .118, -.03, (.26, .80, -.80), .70, .070, -.22, True), (.100, .060, -.10, (.52, .52, -1.0), .46, .072, -.16, True), (.108, -.020, -.13, (.66, .10, -1.0), .27, .080, -.10, True), (0, .150, -.04, (.05, 1, -.95), .24, .15, 0., False), (.008, .140, .05, (-.05, 1, -1.), .15, .20, 0., False)):      # the last summits of the range grow out of its brow and sweep back
    d_ = unit(V(*d_)); ht *= H; o_ = h(x_, y_, z_) - d_ * .05; L_ = ht + .05; rd = ht * k_ + .012
    for sg in ((1, -1) if mir else (1,)): dd, oo = d_ * V(sg, 1, 1), o_ * V(sg, 1, 1); K.crag(oo, [(0, rd * 1.25), (L_ * .15, rd * 1.05), (L_ * .32, rd * .88), (L_ * .50, rd * .70), (L_ * .68, rd * .48), (L_ * .85, rd * .25), (L_, rd * .03)], 6, 170 + int(z_ * 99) + int(x_ * 500), horn_(oo, dd, L_), 'head', up=tuple(dd))
# ================================================================ the river: from the snow of the highest valley over the shoulder, down the flank, and off the edge
GR = GV.reshape(nz_, nu_, 3); RP = np.array([GR[q] for q in path] + [GR[path[-1]] + V(.02, -.06, 0), GR[path[-1]] + V(.05, -.20, 0), GR[path[-1]] + V(.06, -.42, .01)]); RP[:, 0] += .008; RP[:, 1] += .010; RP = catmull(list(RP), 90); t_ = np.linspace(0, 1, 90); WR = np.interp(t_, [0, .1, .7, .92, 1.], [.004, .022, .040, .050, .006]); u = np.linspace(-1, 1, 7); Dn = unit3(np.gradient(RP, axis=0)); OUTW = unit3(np.array([V(1, .9, 0)] * 90) - Dn * (np.array([V(1, .9, 0)] * 90) * Dn).sum(1, keepdims=True)); SD = unit3(np.cross(Dn, OUTW))
v = np.array([p + s_ * w * q + o * (.026 + .35 * w * (1 - q * q)) for p, s_, o, w in zip(RP, SD, OUTW, WR) for q in u]); f = np.array([z for a in range(89) for c in range(6) for z in ([a * 7 + c, a * 7 + c + 1, (a + 1) * 7 + c], [a * 7 + c + 1, (a + 1) * 7 + c + 1, (a + 1) * 7 + c])]); nn = np.cross(v[f[240, 1]] - v[f[240, 0]], v[f[240, 2]] - v[f[240, 0]]); f = f if nn @ OUTW[20] > 0 else f[:, ::-1]
def river(P, N, x): w = noise3(P * V(.6, .25, 1), 60., 3); g = noise3(P, 26., 2) - .5; k = np.clip(w * 2. - .55 + g, 0, 1); c = ramp(['#1f8fa8', '#8fe4e8', '#ffffff'], k); return c, .006 * w, np.clip(.45 + .7 * k - .5 * (1 - x) ** 2, .05, .97), c * (.10 + .25 * k)[:, None]
ks = 60; v = v[ks * 7:]; OUTW = OUTW[ks:]; f = f[f.min(1) >= ks * 7] - ks * 7; K.glass(np.vstack([v, v - np.repeat(OUTW, 7, 0) * .003]), np.vstack([f, f[:, ::-1] + len(v)]), np.tile(1 - np.abs(u), 2 * (90 - ks)), river, 'spine', hard=False)
skin0_ = K._skin
fold = lambda pts: catmull([V(*q_) for q_ in pts], 60); eyefold = lambda uv: fold([(K.hit(h(*EC), ondir(np.array(x_), np.array(y_)), .30)[0] - hc) / H for x_, y_ in uv])
FOLD = [eyefold(q_) for q_ in ([(1.52, .16), (1.78, .22), (2.06, .20)], [(1.54, -.12), (1.84, -.13), (2.16, -.22)], [(1.44, -.40), (1.70, -.50), (1.96, -.68)], [(-.86, -1.00), (-.10, -1.24), (.72, -1.12), (1.22, -.80)])] + [fold([(.112, -.050, .125), (.122, -.085, .100), (.112, -.120, .085)])]      # small folds of old stone behind the eye, one under it, one at the corner of the mouth
FT = cKDTree(np.vstack(FOLD))
def old_skin(P, N):
    c, h_, r, e = skin0_(P, N); wh = smooth(1.45, .55, np.linalg.norm(P - hc, axis=1) / H)
    if not np.any(wh > 0): return c, h_, r, e
    keep = dict(K.coatf); K.coatf.update(sizef=lambda p: np.where(np.linalg.norm(p - hc, axis=1) < 1.2 * H, .0215, .060), gap=.30, tone=.10, relief=.75); c2, h2, r2, e2 = skin0_(P, N); K.coatf.update(keep)
    q = K.hp(P); a = np.c_[np.abs(q[:, 0]), q[:, 1:]]; w = noise3(P, 7., 3) - .5; g = noise3(P, 60., 2) - .5; face = smooth(.62, .40, np.linalg.norm(q, axis=1)) * smooth(-.02, .14, q[:, 2]) * (1 - np.clip(e2.max(1) * 4, 0, 1))
    soft = ramp(['#75607a', '#a68f9f', '#cbb8b8', '#e2d3cb'], np.clip(.40 + .22 * N[:, 1] + .55 * smooth(.10, .36, q[:, 2]) + .55 * w + .25 * g, 0, 1)); de = np.linalg.norm(a - EO, axis=1); bare = face * np.maximum(smooth(.24, .36, q[:, 2]) * .80, smooth(.135, .095, de))      # hide without scales: the end of the muzzle and the lids
    c2 = mix(c2, mix(soft, c2, .30), face * .85); c2 = mix(c2, soft, bare); h2 = h2 * (1 - .85 * bare) + .0009 * g * bare; c2 = mix(c2, X('#8a7088'), .38 * face * smooth(.125, .085, de))
    d, j = FT.query(a); t = (j % 60) / 59.; k = np.sin(np.pi * (.06 + .88 * t)) ** .7; cr = np.exp(-(d / (.0062 * k + .0012)) ** 2) * k; roll = np.exp(-((d - .013) / .008) ** 2) * k; c2 = c2 * (1 - .40 * cr + .07 * roll)[:, None]; h2 = h2 - .006 * cr + .003 * roll
    d, j = LIPT.query(a); k = smooth(1., .90, j / 399.); ln_ = np.exp(-(d / .0050) ** 2) * k; c2 = mix(c2, X('#6a4c5e'), .78 * ln_ + .22 * k * np.exp(-(d / .013) ** 2)); h2 = h2 - .003 * ln_      # the mouth
    d = np.linalg.norm((a - NO - V(.004, .006, .004)) / V(1., .78, 1.25), axis=1); c2 = mix(c2, X('#3c2836'), smooth(.0190, .0110, d) * .92)
    rg_ = np.interp(a[:, 2], [-.10, .03, .125], [.118, .140, .088]); l_ = np.abs(a[:, 0] - rg_ + .010 + .018 * w) / np.interp(a[:, 2], [-.10, .03, .12], [.030, .016, .006]); fl_ = noise3(P, 42., 3) - .5; li = smooth(1.1, .5, l_) * smooth(.13, .02, a[:, 2]) * smooth(-.16, -.08, a[:, 2]) * smooth(.35, .75, N[:, 1]) * smooth(-.04, .10, fl_ + .16 * smooth(.05, -.06, a[:, 2])); c2 = mix(c2, ramp(['#b4c0dc', '#f4f8ff'], np.clip(.6 + 1.6 * g, 0, 1)), li * .9); h2 = h2 + .003 * li      # flecks of snow lichen on the ridge, closer together towards the horns
    return mix(c, c2, wh), lerp(h_, h2, wh), lerp(r, r2, wh), mix(e, e2, wh)
K._skin = old_skin
# ================================================================ pose: one slow step; the head comes down out of the sky to see who is there
D = np.radians
K.pose = {'neck': [D(-4), D(6), 0], 'neck1': [D(2), D(6), 0], 'neck2': [D(6), D(8), D(-2)], 'neck3': [D(9), D(8), 0], 'head': [D(3), D(16), D(-4)], 'faR': [D(8), 0, 0], 'fbR': [D(-3), 0, 0], 'fcR': [D(-5), 0, 0], 'faL': [D(-24), 0, 0], 'fbL': [D(36), 0, 0], 'fcL': [D(14), 0, 0], 'baR': [D(12), 0, 0], 'bbR': [D(2), 0, 0], 'bcR': [D(-14), 0, 0], 'baL': [D(-12), 0, 0], 'bbL': [D(10), 0, 0], 'bcL': [D(2), 0, 0], 'tail0': [0, D(8), 0], 'tail1': [0, D(12), 0], 'tail2': [D(-3), D(12), 0], 'tail3': [D(-4), D(10), 0]}
from wonder import wonder
wonder(K, trace='leaves', power='ring0', reach=.6)
from solid import solid; solid(K)
K.save(res=.0105, tris=36000)
_j = json.load(open(sys.argv[1] + '.json')); _j['lid'] = '#9a8292'; json.dump(_j, open(sys.argv[1] + '.json', 'w'))      # closed eyes: the colour of the lids
