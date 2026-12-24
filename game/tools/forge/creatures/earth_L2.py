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
K._e('head', (0, .045, -.07), (.162, .156, .220), .06); K._e('head', (.100, -.055, -.01), (.080, .112, .148), .06); K._c('head', (0, -.008, .07), (0, -.052, .34), .098, .096, .05); K._c('head', (0, .112, .01), (0, .030, .30), .056, .040, .06)
K._e('head', (0, -.058, .372), (.124, .100, .112), .05); K._e('head', (.056, -.082, .342), (.072, .070, .096), .04)      # a short round end with soft lip pads
K._e('head', (.090, .068, .100), (.070, .076, .085), .05)      # the eye mound
K._c('head', (.092, .092, -.04), (.056, .068, .20), .034, .022, .04); K._c('head', (.108, -.040, .05), (.090, -.060, .30), .042, .032, .045); K._e('jaw', (0, -.138, .09), (.108, .058, .172), .05); K._c('jaw', (0, -.142, .18), (0, -.134, .33), .088, .070, .045)
K._e('head', (0, -.070, -.085), (.112, .105, .145), .07); K._c('jaw', (0, -.138, .03), (0, -.095, -.10), .072, .085, .06)      # the throat flows into the neck: no hole under the jaw
K.nz = .45; K.nos = []; K.mouth(-.108, .03, .478, .0016, .150, 0., bow=-.012)
b.ell('head', h(.048, -.018, .434), V(.042, .032, .038) * H, .032 * H); b.cut('head', h(.050, -.004, .468), V(.021, .014, .026) * H, .018 * H, rot(-20, 30, 25))      # soft rims, deep nostrils
for z, w in ((-.16, .14), (-.26, .13)): K._c('head', (0, -.12, z), (w, .02, z - .04), .030, .024, .035)
K.freeze(); ED = unit(V(.60, .06, .80)); p, n = K.hit(h(0, .068, .105), ED, .6); EO = (p - hc) / H; ES = .079
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .012)), V(.076, .064, .032) * H, .012 * H, R_); b.ell('head', h(*(EO - ED * .046)), V(.074, .063, .050) * H, .008 * H)
K.freeze()
TL = -4; ct_, st_ = np.cos(np.radians(TL)), np.sin(np.radians(TL))
eyept = lambda u, v, out: (lambda q: (K.hit(q, ED, .12)[0] - hc) / H + ED * out)(h(*(EO + R_[:, 0] * (u * ct_ - v * st_) * ES + R_[:, 1] * (u * st_ + v * ct_) * ES)))
def lidline(uv, r_, out, k_=.018):      # a soft fold of skin that follows the round of the eye
    pts = [eyept(u, v, out) for u, v in uv]; n_ = len(pts) - 1
    for i, (a_, c_) in enumerate(zip(pts[:-1], pts[1:])): K._c('head', tuple(a_), tuple(c_), r_ * (.45 + .55 * np.sin(np.pi * i / n_)), r_ * (.45 + .55 * np.sin(np.pi * (i + 1) / n_)), k_)
ang = lambda a0, a1, n_, ru, rv, v0=0.: [(ru * np.cos(a), rv * np.sin(a) + v0) for a in np.radians(np.linspace(a0, a1, n_))]
UP_ = [(1.00, .50), (.78, .72), (.48, .88), (.12, .94), (-.26, .90), (-.60, .72), (-.90, .44), (-1.10, .06)]; LO_ = ang(198, 342, 7, 1.02, .90); UP2 = ang(150, 34, 6, 1.20, 1.04, .06); LO2 = ang(215, 325, 6, 1.22, 1.22)
frontpt = lambda dx, dy, out: (K.hit(h(EO[0] + dx, EO[1] + dy, .05), V(0, 0, 1), .8)[0] - hc) / H + V(0, 0, out)
def lid(pts, r_, out, k_):      # drawn as seen from the front: a level arc above, a full soft one below
    q_ = catmull([V(x_, y_, 0) for x_, y_ in pts], 11); p_ = [frontpt(a_[0], a_[1], out) for a_ in q_]
    for i, (a_, c_) in enumerate(zip(p_[:-1], p_[1:])): K._c('head', tuple(a_), tuple(c_), r_ * (.45 + .55 * np.sin(np.pi * i / 10)), r_ * (.45 + .55 * np.sin(np.pi * (i + 1) / 10)), k_)
lid([(-.056, .038), (-.032, .064), (.002, .072), (.040, .060), (.070, .024)], .012, -.009, .028); lid([(-.056, -.036), (-.032, -.062), (.002, -.068), (.040, -.056), (.066, -.022)], .019, -.005, .014); lidline(LO2, .010, -.010, .018) if False else None
EYES['old'] = [(-1.00, -.04), (-.82, .34), (-.44, .66), (0, .74), (.44, .66), (.82, .34), (1.02, -.08), (.82, -.50), (.34, -.74), (-.22, -.76), (-.72, -.54)]
K.look('old', at=tuple(EO - ED * .006), look=tuple(ED), size=ES, top='#2a1206', low='#c0843a', iris=(.02, -.02, .86), tilt=TL, lid=0, glow=.22, lash='#4a3448', pupil='#0c0608')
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
K.coat('#4a9a70', '#3a7a78', '#5a4a88', tex='scales', size=.036, relief=.9, tone=.14, gap=.42, mouthc='#8a7080', rough=.9, marks=[land, K.m_head('#d8c4c0', (0, -.06, .39), (.14, .10, .13), .5), K.m_head('#5c4660', eo, (.070, .058, .070), .30), brow_snow])
for bn, P in (('fcR', FL), ('bcR', BL)):
    for a in np.linspace(-1., 1., 5): K.shard(P[2] + V(np.sin(a) * .208, -.108, .02 + np.cos(a) * .208), V(np.sin(a), -.2, np.cos(a)), .050, .034, base_, bn, True, sides=5, seed=int(a * 9 + 20), flat=.75)
def horn_(o, d_, L_):      # below the rock of the brow, above it bare rose stone, snow only on the last third
    pk = peak(o[1], 9., 0.)
    def fn(P, N, x):
        c, hm, r_, e = pk(P, N, x); t = np.clip((P - o) @ d_ / L_, 0, 1); w = noise3(P, 9., 3) - .5; g = noise3(P, 40., 2) - .5; c = mix(ramp(['#4a3c54', '#86707e', '#c0a8a8'], np.clip(.5 + .35 * N[:, 1] + 1.1 * w + .5 * g, 0, 1)), c, smooth(.10, .42, t + .3 * w)); s_ = smooth(.60, .70, t + .30 * w + .10 * N[:, 1]); return mix(c, ramp(['#8fa6dc', '#dfe9ff', '#ffffff'], np.clip(.45 + .6 * N[:, 1] + .6 * w, 0, 1)), s_), hm, r_, e + X('#c8dcff') * (s_ * .06)[:, None]
    return fn
for x_, y_, z_, d_, ht, k_, lean_, mir in ((.062, .118, -.03, (.26, .80, -.80), .70, .070, -.22, True), (.100, .060, -.10, (.52, .52, -1.0), .46, .072, -.16, True), (.108, -.020, -.13, (.66, .10, -1.0), .27, .080, -.10, True), (0, .150, -.04, (.05, 1, -.95), .24, .15, 0., False), (.008, .140, .05, (-.05, 1, -1.), .15, .20, 0., False), (-.004, .115, .13, (.04, 1, -1.), .09, .24, 0., False)):      # the last summits of the range grow out of its brow and sweep back
    d_ = unit(V(*d_)); ht *= H; o_ = h(x_, y_, z_) - d_ * .05; L_ = ht + .05; rd = ht * k_ + .012
    for sg in ((1, -1) if mir else (1,)): dd, oo = d_ * V(sg, 1, 1), o_ * V(sg, 1, 1); K.crag(oo, [(0, rd * 1.25), (L_ * .15, rd * 1.05), (L_ * .32, rd * .88), (L_ * .50, rd * .70), (L_ * .68, rd * .48), (L_ * .85, rd * .25), (L_, rd * .03)], 6, 170 + int(z_ * 99) + int(x_ * 500), horn_(oo, dd, L_), 'head', up=tuple(dd))
# ================================================================ the river: from the snow of the highest valley over the shoulder, down the flank, and off the edge
GR = GV.reshape(nz_, nu_, 3); RP = np.array([GR[q] for q in path] + [GR[path[-1]] + V(.02, -.06, 0), GR[path[-1]] + V(.05, -.20, 0), GR[path[-1]] + V(.06, -.42, .01)]); RP[:, 0] += .008; RP[:, 1] += .010; RP = catmull(list(RP), 90); t_ = np.linspace(0, 1, 90); WR = np.interp(t_, [0, .1, .7, .92, 1.], [.004, .022, .040, .050, .006]); u = np.linspace(-1, 1, 7); Dn = unit3(np.gradient(RP, axis=0)); OUTW = unit3(np.array([V(1, .9, 0)] * 90) - Dn * (np.array([V(1, .9, 0)] * 90) * Dn).sum(1, keepdims=True)); SD = unit3(np.cross(Dn, OUTW))
v = np.array([p + s_ * w * q + o * (.026 + .35 * w * (1 - q * q)) for p, s_, o, w in zip(RP, SD, OUTW, WR) for q in u]); f = np.array([z for a in range(89) for c in range(6) for z in ([a * 7 + c, a * 7 + c + 1, (a + 1) * 7 + c], [a * 7 + c + 1, (a + 1) * 7 + c + 1, (a + 1) * 7 + c])]); nn = np.cross(v[f[240, 1]] - v[f[240, 0]], v[f[240, 2]] - v[f[240, 0]]); f = f if nn @ OUTW[20] > 0 else f[:, ::-1]
def river(P, N, x): w = noise3(P * V(.6, .25, 1), 60., 3); g = noise3(P, 26., 2) - .5; k = np.clip(w * 2. - .55 + g, 0, 1); c = ramp(['#1f8fa8', '#8fe4e8', '#ffffff'], k); return c, .006 * w, np.clip(.45 + .7 * k - .5 * (1 - x) ** 2, .05, .97), c * (.10 + .25 * k)[:, None]
ks = 60; v = v[ks * 7:]; OUTW = OUTW[ks:]; f = f[f.min(1) >= ks * 7] - ks * 7; K.glass(np.vstack([v, v - np.repeat(OUTW, 7, 0) * .003]), np.vstack([f, f[:, ::-1] + len(v)]), np.tile(1 - np.abs(u), 2 * (90 - ks)), river, 'spine', hard=False)
skin0_ = K._skin
FOLD = [catmull([V(*q_) for q_ in c_], 60) for c_ in (
    [(0, .040, .34), (.068, .018, .33), (.110, -.035, .31)], [(.045, -.020, .39), (.098, -.052, .36), (.104, -.090, .30)],
    [(EO[0] - .040, EO[1] - .105, EO[2] + .060), (EO[0] + .012, EO[1] - .125, EO[2]), (EO[0] + .030, EO[1] - .095, EO[2] - .085)], [(EO[0] - .030, EO[1] - .140, EO[2] + .080), (EO[0] + .016, EO[1] - .162, EO[2]), (EO[0] + .034, EO[1] - .130, EO[2] - .095)],
    [(.100, -.085, .20), (.120, -.125, .13), (.105, -.170, .08)], [(EO[0] - .012, EO[1] - .010, EO[2] - .110), (EO[0] - .010, EO[1] + .000, EO[2] - .150), (EO[0] - .012, EO[1] + .022, EO[2] - .180)],
    [(EO[0] - .010, EO[1] - .045, EO[2] - .108), (EO[0] - .008, EO[1] - .065, EO[2] - .145), (EO[0] - .012, EO[1] - .074, EO[2] - .180)])]
FT = cKDTree(np.vstack(FOLD))
def old_skin(P, N):
    c, h_, r, e = skin0_(P, N); wh = smooth(1.45, .55, np.linalg.norm(P - hc, axis=1) / H)
    if not np.any(wh > 0): return c, h_, r, e
    keep = dict(K.coatf); K.coatf.update(tex='hide', size=.110, gap=.16, tone=.10, relief=.7); c2, h2, r2, e2 = skin0_(P, N); K.coatf.update(keep)
    q = K.hp(P); d, j = FT.query(np.c_[np.abs(q[:, 0]), q[:, 1:]]); t = (j % 60) / 59.; k = np.sin(np.pi * (.08 + .84 * t)) ** .6; cr = np.exp(-(d / (.014 * k + .002)) ** 2) * k; roll = np.exp(-((d - .022) / .012) ** 2) * k
    calm_ = smooth(.62, .40, np.linalg.norm(P - hc, axis=1) / H) * smooth(.05, .20, q[:, 2]) * (1 - np.clip(e2.max(1) * 4, 0, 1)); soft = ramp(['#8a7486', '#b29ea8', '#cdbcbc'], np.clip(.5 + .35 * N[:, 1] + .9 * (noise3(P, 9., 2) - .5), 0, 1)); dy_ = (P[:, 1] - K.my(P)) / H; c2 = mix(c2, soft, calm_ * .65 * smooth(.012, .030, np.abs(dy_)))
    c2 = c2 * (1 - .42 * cr + .14 * roll)[:, None]; h2 = h2 - .012 * cr + .005 * roll
    return mix(c, c2, wh), lerp(h_, h2, wh), lerp(r, r2, wh), mix(e, e2, wh)
K._skin = old_skin
# ================================================================ pose: one slow step; the head comes down out of the sky to see who is there
D = np.radians
K.pose = {'neck': [D(-4), D(6), 0], 'neck1': [D(2), D(6), 0], 'neck2': [D(6), D(8), D(-2)], 'neck3': [D(9), D(8), 0], 'head': [D(3), D(16), D(-4)], 'faR': [D(8), 0, 0], 'fbR': [D(-3), 0, 0], 'fcR': [D(-5), 0, 0], 'faL': [D(-24), 0, 0], 'fbL': [D(36), 0, 0], 'fcL': [D(14), 0, 0], 'baR': [D(12), 0, 0], 'bbR': [D(2), 0, 0], 'bcR': [D(-14), 0, 0], 'baL': [D(-12), 0, 0], 'bbL': [D(10), 0, 0], 'bcL': [D(2), 0, 0], 'tail0': [0, D(8), 0], 'tail1': [0, D(12), 0], 'tail2': [D(-3), D(12), 0], 'tail3': [D(-4), D(10), 0]}
from wonder import wonder
wonder(K, trace='leaves', power='ring0', reach=.6)
from solid import solid; solid(K)
K.save(res=.0105, tris=36000)
