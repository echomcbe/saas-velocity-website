"""EARTH L2. BRACHIERRA, the Range That Breathes. It only wanted the highest leaf. On the way up its neck grew through the sky, and the weather stayed with it.
ONE IDEA: a whole mountain range walks, and every valley of it has its own weather.
Impossible body: from shoulder to tail real peaks with snow, forest on the flanks, rivers in the folds; the neck is the last ridge and goes up through its own cloud. What cannot be: storm at the hip, a rainbow at the shoulder, sun on the head, all at the same time.
Power: the collar of cloud. When the plains are dry it bows and lets it rain (Collar of Cloud, Snowcap Slide, The Horizon Stands Up).
Outline: a long sawtooth ridge that falls to the tail and one endless neck, crossed by a flat ring of cloud. Ring: the cloud collar. Motif: the triangle of a peak, large, small, smallest.
45 jade and forest / 20 rose rock / 20 snow and cloud / 15 storm violet. SIZE: the smallest head and eyes of all, trees like moss, peaks behind peaks. Differs from Montestudo (one tall peak floating over a flat walker) and Stratusk (square, open): the longest and highest line of the class."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
import collections, sys as sy_; TC = collections.Counter(); put0 = Rock.put
def put_(s, v, f, *a, **k): fr = sy_._getframe(1); fr = fr if fr.f_code.co_name == '<module>' else fr.f_back; TC[fr.f_lineno] += len(f); return put0(s, v, f, *a, **k)
Rock.put = put_
import earth_a_kit as ea
GLOW = '#c8f0ff'; H = .80
K = Rock('earth_L2'); K.joint = .09; K.shade = (.46, .52, .66); b = K.b; B = b.bone
eyes_with(iris=(.0, -.02, .84), pupil=(.20, .62), edge=.08)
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
    for a in (-1.2, -.4, .5, 1.3, 2.4): b.cap(n + 'aR', P[0] + V(np.sin(a) * .19, -.02, np.cos(a) * .19), P[1] + V(np.sin(a + .2) * .165, .05, np.cos(a + .2) * .165), .052, .036, .03); b.cap(n + 'bR', P[1] + V(np.sin(a + .2) * .160, .05, np.cos(a + .2) * .160), P[2] + V(np.sin(a) * .155, .02, np.cos(a) * .155), .036, .030, .025)
    for a in np.linspace(-1., 1., 5): b.ell(n + 'cR', P[2] + V(np.sin(a) * .182, -.098, .02 + np.cos(a) * .182), [.046, .050, .042], .015, rot(0, np.degrees(a)))
K._e('head', (0, .045, -.07), (.150, .150, .220), .06); K._e('head', (.095, -.050, -.01), (.070, .100, .140), .06); K._c('head', (0, .035, .08), (0, -.020, .44), .118, .066, .06); K._c('head', (0, .110, .02), (0, .040, .36), .062, .034, .05); K._e('head', (0, -.030, .47), (.072, .050, .062), .03); K._c('head', (.092, .092, -.04), (.052, .070, .26), .036, .024, .035); K._c('head', (.105, -.030, .06), (.066, -.052, .38), .038, .024, .04); K._e('jaw', (0, -.128, .10), (.092, .046, .190), .05); K._c('jaw', (0, -.128, .20), (0, -.112, .43), .062, .036, .04); K.nz = .52; K.nos = []; K.mouth(-.086, .04, .56, .0030, .20, -3.)      # a long stone wedge, a ridge from the brow to the nose
b.cut('head', h(.040, .012, .490), V(.016, .012, .024) * H, .006 * H, rot(-20, 25, 20))      # nostrils on top of the muzzle
for z, w in ((-.16, .14), (-.26, .13)): K._c('head', (0, -.12, z), (w, .02, z - .04), .030, .024, .035)
K.freeze(); ED = unit(V(.80, .08, .60)); p, n = K.hit(h(0, .045, .115), ED, .6); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .012)), V(.070, .053, .030) * H, .010 * H, R_); b.ell('head', h(*(EO - ED * .040)), V(.066, .056, .042) * H, .006 * H)
EYES['far'] = [(-1.06, -.16), (-.66, .26), (-.04, .46), (.56, .48), (1.06, .26), (.78, -.22), (.28, -.50), (-.28, -.54), (-.76, -.42)]
K.look('far', at=tuple(EO - ED * .002), look=tuple(ED), size=.070, top='#1f6f9a', low='#d8fbff', tilt=0, lid=.010, glow=.9, lash='#1a1a34', pupil='#0a0c1c')
K.freeze()
# ================================================================ rock, forest, snow
ROSE = ['#d88a94', '#a85a70', '#f0b4a8', '#7a5088', '#c87888', '#8a7ab0', '#f4d0bc']
base_ = stone(['#2e2440', '#6a4a66', '#a87480', '#e0b0a4'], 3., 1.3, .36, .55, rim='#c49c98', strata=((.1, 1, .16), .120, ['#a87480', '#8a5a6e', '#c08c8c', '#94647a'], .32, 1.6), seed=7)
def peak(y0, ht, moss=1., line_=0.):      # snow lies on the upper part of every peak, moss and grass at its foot
    def fn(P, N, x):
        c, hm, r, e = base_(P, N, x); t = (P[:, 1] - y0) / ht; w = noise3(P, 3.4, 3) - .5; g = noise3(P, 28., 2) - .5; m = smooth(.35, .62, N[:, 1] + .5 * w + .2 * g) * smooth(.62, .30, t + .3 * w) * moss; c = mix(c, ramp(['#123c34', '#2a6a40', '#7fa850'], np.clip(.42 + 1.2 * g + .6 * w, 0, 1)), m); s_ = smooth(.44, .62, t - line_ + .40 * w + .16 * g + .20 * (N[:, 1] - .3)); c = mix(c, mix(X('#b4c4f0'), X('#ffffff'), np.clip(.55 + N[:, 1] * .7, 0, 1)), s_); return c, hm + .004 * m, r - .2 * s_, e + X('#c8dcff') * (s_ * .05)[:, None]
    return fn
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
for i, (t_, bn_) in enumerate(TRI): nw += K.wood(t_, min(70, len(t_) // 10) if len(t_) > 60 else 4, bn_, .062, .040, 7 + i, ea.needles, None)
P, N, r = K.seeds((0, .62, -1.9), (.66, 2.1, 1.5), .043, lambda P, N: (N[:, 1] > -.12) & (N[:, 1] < .95) & (noise3(P, 2.6, 2) + .12 * N[:, 1] > .50 + .12 * smooth(1.0, .7, P[:, 1]) + .15 * smooth(1.7, 2.1, P[:, 1])), seed=6); print('trees on ridge', nw, 'on flanks', len(P)); bn_ = K.nearbone(P)
for i in np.random.default_rng(1).permutation(len(P))[:330]: K.fir(P[i] - V(0, .016, 0), .055 + .050 * h01(np.array([float(i)]), 2)[0], bn_[i], 900 + int(i), ea.needles, True)
P, N, r = K.seeds((0, .80, -1.9), (.60, 1.75, 1.1), .050, lambda P, N: (N[:, 0] > .25) & (noise3(P, 3., 2) > .40 + .55 * smooth(1.35, .85, P[:, 1])), seed=16); bn_ = K.nearbone(P); g_ = np.random.default_rng(5)
SCR = stone(['#30263f', '#6b566e', '#a78c98', '#e0ccc0'], 4., 1.2, .4, .5, rim='#c49c98', seed=8)
for i in range(min(110, len(P))): K.chunk(P[i] + N[i] * .004, g_.uniform(.014, .038) * (1 if g_.uniform() < .8 else 1.5), SCR if i % 3 else base_, bn_[i], 1200 + i, (1.2, .7, 1.), 9, mirror=True)      # scree: the hide breaks into stones before it becomes the mountain
# ================================================================ weather
cl = lambda dark, glow: (lambda P, N, x: (lambda w: (mix(ramp(dark, np.clip(.45 + .42 * N[:, 1] + .7 * w, 0, 1)), X('#ffffff'), 0 * w), .008 * w, np.full(len(P), 1.), ramp(dark, np.clip(.45 + .42 * N[:, 1] + .7 * w, 0, 1)) * glow))(noise3(P, 9., 3) - .5))
CN = V(0, 2.34, 1.63); white, storm = cl(['#7f8cb8', '#c4cfe8', '#ffffff'], .10), cl(['#1c1a34', '#454468', '#8f8fb4'], .10)
def puff(c, r_, bone, paint, seed): v, f = ek.blob(np.random.default_rng(seed), 2); K.put(v / np.linalg.norm(v, axis=1).mean() * r_ * V(1.15, .72, 1.15) + V(*c), f, .5, paint, bone, hard=False)
B('ring0', 'neck2', CN); rg = np.random.default_rng(9)
for i in range(44):      # the collar: a flat ring of cloud, thick in front, thin behind
    a = i / 44 * 6.283 + rg.uniform(-.06, .06); k = .72 + .34 * np.cos(a - .5); R0 = .40 + .05 * np.sin(a * 3); puff(CN + V(np.sin(a) * R0, rg.uniform(-.02, .03) + .02 * np.sin(a * 2), np.cos(a) * R0), (.050 + .055 * rg.uniform() ** 1.5) * k, 'ring0', white, 100 + i)
    if i % 2 == 0: puff(CN + V(np.sin(a) * R0 * rg.uniform(1.06, 1.16), -.02, np.cos(a) * R0 * 1.12), .034 * k, 'ring0', white, 160 + i)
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
    w = noise3(A, 2.4, 3) - .5; g = noise3(A, 16., 3) - .5; g2 = noise3(A, 60., 2) - .5; f_ = np.abs(noise3(A, 34., 2) - .5); v = np.clip(.36 + .34 * N[:, 1] + .6 * w + .7 * g + .9 * g2, 0, 1); c = ramp(['#0f3030', '#23573c', '#5a8a48', '#b4c06a'], v); rk = ramp(['#30263f', '#6b566e', '#a78c98', '#e0ccc0'], np.clip(.45 + .35 * N[:, 1] + 1.2 * (noise3(A * V(1, .25, 1), 14., 3) - .5) + .8 * g2, 0, 1)); st = smooth(.35, .05, N[:, 1] + .9 * w + .3 * g); lo = smooth(.95, .55, A[:, 1] + .3 * w); c = mix(c, rk, np.clip(st * .75 + lo * .9, 0, 1)); y = A[:, 1] + .35 * w + .10 * g; hdd = np.linalg.norm(A - hc, axis=1) / H; ny = smooth(2.0, 2.7, y) * np.where(hdd < .85, smooth(.45, .8, N[:, 1] + .5 * w) * (q[:, 2] < -.02), 1.); c = mix(c, mix(rk, X('#8f9cc0'), .35), smooth(1.75, 2.05, y) * .8 * smooth(.5, .9, hdd)); c = mix(c, rk * .9, smooth(.80, .55, hdd) * .94); c = mix(c, ramp(['#8797bc', '#c6d2ea', '#ffffff'], np.clip(.5 + .5 * N[:, 1] + .8 * g, 0, 1)), ny * smooth(-.35, .25, N[:, 1] + .6 * w)); mist = smooth(.10, .0, np.abs(A[:, 1] - 1.02 - .12 * w)) * smooth(.3, -.2, N[:, 1]) * .30; mj = smooth(.030, .008, f_) * smooth(-.25, .35, N[:, 1] + .8 * w) * smooth(2.1, 1.5, A[:, 1]); c = mix(c, X('#4a7a3c') * (.7 + .8 * g2)[:, None], mj * .8); return np.ones(len(A)), mix(c, X('#a9b8d8'), mist), 0
K.pal('claw', ['#5a4a70', '#c8b0b8', '#f4ead8'], rough=.7); K.pal('leaf', ['#b87a1a', '#ffcf4a', '#fff2a8'], rough=.6)
K.coat('#4a9a70', '#3a7a78', '#5a4a88', tex='scales', size=.036, relief=.9, tone=.14, gap=.42, mouthc='#4a2a4a', rough=.9, marks=[land, K.m_head('#d8c4c0', (0, -.05, .46), (.10, .07, .12), .45), K.m_head('#241c34', eo, (.060, .046, .06), .35)])
for bn, P in (('fcR', FL), ('bcR', BL)):
    for a in np.linspace(-1., 1., 5): K.shard(P[2] + V(np.sin(a) * .208, -.108, .02 + np.cos(a) * .208), V(np.sin(a), -.2, np.cos(a)), .050, .034, base_, bn, True, sides=5, seed=int(a * 9 + 20), flat=.75)
def snow_(P, N, x): w = noise3(P, 9., 3) - .5; c = ramp(['#5f78bc', '#a4baea', '#eaf2ff', '#ffffff'], np.clip(.42 + .52 * N[:, 1] + .7 * w, 0, 1)); return c, .006 * w, np.full(len(P), .75), X('#c8dcff') * np.full(len(P), .07)[:, None]
ice_ = lambda P, N, x: (ramp(['#5aa8d8', '#c4f0ff', '#ffffff'], np.clip(.5 + .4 * N[:, 1] + .5 * (noise3(P, 30., 2) - .5), 0, 1)), 0 * x, np.full(len(P), .2), np.tile(X('#8fdcff') * .22, (len(P), 1)))
BF = np.stack([unit(np.cross(V(0, 1, 0), unit(V(.62, 0, .78)))), V(0, 1, 0), unit(V(.62, 0, .78))], 1)      # snow cornices for brows: they hang over the eyes, with icicles
bo = h(*(EO + V(.004, .066, -.022)))
def lie_(z, a):      # the skin of the skull at place z along the head and angle a round it, found from outside
    d = V(np.cos(a), np.sin(a), 0); q_ = h(0, .0, z) + d * np.linspace(.42, .01, 600)[:, None] * H; return q_[np.argmax(forge.field(b.arrays(), q_) < 0)], d
nu, nv = 25, 9; BX, BY, BZ = BF.T; v_ = []; LIP = []
for u_ in np.linspace(0, 1, nu):      # snow that lies on the ridge of the brow: thin at the nose, deep at the temple, running out softly up the skull, with a lip over the eye
    s_ = lerp(-.080, .160, u_); lo_ = .058 + .034 * u_ + .005 * np.sin(u_ * 9); hi_ = lo_ + lerp(.060, .185, smooth(0, .55, u_)) * (1 + .13 * np.sin(u_ * 11 + 1)); fat = lerp(.008, .032, smooth(0, .8, u_)) * smooth(0, .10, u_) ** .5 * smooth(1., .90, u_) ** .5
    b0 = EO + BX * s_ + BY * lo_; a0 = np.arctan2(b0[1], b0[0]); a1 = min(a0 + lerp(.05, .74, smooth(0, .8, u_)) * (1 + .15 * np.sin(u_ * 11 + 1) + .10 * np.sin(u_ * 27)), 1.40)
    for k_ in np.linspace(0, 1, nv):
        q_, d_ = lie_(b0[2] - .05 * k_ * u_, lerp(a0, a1, k_)); t_ = [-.10, .90, 1.10, 1.05, .92, .74, .50, .22, -.20][int(round(k_ * 8))] * (1 + .22 * np.sin(u_ * 17 + k_ * 5)); q_ = q_ + d_ * max(t_, -.2) * fat * H - V(0, (.30 if 0 < k_ < .3 else 0) * fat * H, 0) - d_ * (.006 * H if k_ in (0, 1) else 0); v_.append(q_)
        if abs(k_ - .125) < .01: LIP.append(q_)
v_ = np.array(v_); f_ = np.array([t_ for a_ in range(nu - 1) for c_ in range(nv - 1) for t_ in ([a_ * nv + c_, (a_ + 1) * nv + c_, a_ * nv + c_ + 1], [a_ * nv + c_ + 1, (a_ + 1) * nv + c_, (a_ + 1) * nv + c_ + 1])]); m_ = nu // 2 * nv + 3; e_ = np.cross(v_[m_ + nv] - v_[m_], v_[m_ + 1] - v_[m_]); f_ = f_ if e_ @ (BZ + V(0, .6, 0)) > 0 else f_[:, ::-1]; K.put(v_, f_, .5, snow_, 'head', True, hard=False)
for a_, l_ in ((11, .034), (15, .085), (18, .050)): K.shard(LIP[a_] + V(0, .006, 0) * H, V(0, -1, 0), l_ * H, .0080, ice_, 'head', True, sides=5, seed=a_, point=.7)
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
# ================================================================ pose: one slow step; the head comes down out of the sky to see who is there
D = np.radians
K.pose = {'neck': [D(-4), D(6), 0], 'neck1': [D(2), D(6), 0], 'neck2': [D(6), D(8), D(-2)], 'neck3': [D(14), D(8), 0], 'head': [D(16), D(16), D(-4)], 'faR': [D(8), 0, 0], 'fbR': [D(-3), 0, 0], 'fcR': [D(-5), 0, 0], 'faL': [D(-30), 0, 0], 'fbL': [D(46), 0, 0], 'fcL': [D(16), 0, 0], 'baR': [D(12), 0, 0], 'bbR': [D(2), 0, 0], 'bcR': [D(-14), 0, 0], 'baL': [D(-12), 0, 0], 'bbL': [D(10), 0, 0], 'bcL': [D(2), 0, 0], 'tail0': [0, D(8), 0], 'tail1': [0, D(12), 0], 'tail2': [D(-3), D(12), 0], 'tail3': [D(-4), D(10), 0]}
from wonder import wonder
wonder(K, trace='leaves', power='ring0', reach=.6)
from solid import solid; solid(K)
print('TRI', TC.most_common(16)); K.save(res=.0105, tris=36000)
