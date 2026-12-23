"""ICE 5. Narwhal. NARBOREA, the Lance of the Aurora.
ONE IDEA: she carries the polar night on her body. Dark sky on her back with the stars in it, white pack ice below, and where they meet hangs the aurora, wound off her lance like thread off a spindle.
Why she is ice: narwhals live between the ice floes of the Arctic all year and never leave them. Every part comes from there:
  * the lance is a real narwhal tusk: one tooth that grows out through the upper lip a little left of the middle and always winds to the left. The light runs in its groove.
  * HER RING: she broke the aurora out of a frozen wave, and the wave is still turning round the lance: one ribbon of clear ice, three times round, thinner every time.
  * no fin on the back, only the low ridge with which narwhals break thin ice from below. Her breath has frozen along it as a crest of spray.
  * the tail of an old narwhal: every fluke is an axe, hollow in front and round behind. The cutting edges are ice. Short paddles with the tips curled up. Mottled like the real animal: dark above, white below.
SHAPE MOTIF: the winding line that gets thinner (lance, ribbon, curtain of light, curled paddles). FLOW: from the axe tail along the flank to the lip and off the tip of the lance.
COLOUR: slate / white / aurora green, the only thing that glows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.interpolate import PchipInterpolator as PI
import kit as kit_
GLOW = '#5fe3a1'
X_ = hexc
NIGHT, SLATE, PALE, WHITE, SHADE, INK, GREEN, TEAL = [X_(q) for q in ('#1f2a3a', '#5d6f80', '#cdd9e2', '#f1f5f6', '#9db2c6', '#10141d', '#5fe3a1', '#1f8f96')]
def dense_unwrap(groups):
    """Texture density by region, each region cut free as a whole (the library enlarges the head with one hard cut that smears the triangles on it). Lives in this file only."""
    base = kit_.unwrap
    def f_(v, f, n, size):
        c = v[f].mean(1); g = np.full(len(f), len(groups)); sc = [k for k, _ in groups] + [1.]
        for i, (_, t) in list(enumerate(groups))[::-1]: g[t(c)] = i
        m = len(v); mi, f2, uv = base(np.concatenate([v * k for k in sc]), f + (g * m)[:, None], np.concatenate([n] * len(sc)), size); return mi % m, f2, uv
    kit_.unwrap = f_
def mottle(P, thr, seed=0.):
    """The coat of a real narwhal: long flecks of slate that close up on the back and thin out towards the belly."""
    q = P * V(1, 1, .55) + seed; n1, n2 = noise3(q, 21., 2), noise3(q + 4, 52., 2); m = .72 * n1 + .28 * n2; return smooth(thr - .030, thr + .030, m), noise3(q, 6., 3)
class Whale(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        k = p.get('kind'); n = len(t); f = N @ unit(V(.45, .65, .60))
        if k == 'tusk':      # x: 0 bottom of the groove, 1 top of the winding
            c = mix(X_('#7fc7d8'), X_('#e9f8f6'), smooth(.30, .85, x)) * (1 + .22 * f)[:, None]; c = mix(c, X_('#f7fffc'), .5 * smooth(.6, 1., t)); g = smooth(.34, .08, x); hue = mix(GREEN * np.ones((n, 3)), X_('#8ff2e6'), smooth(.45, 1., t)); c = mix(c, hue, g); st_ = noise3(np.c_[x * 5, t * 60, P[:, 0] * 0], 1., 2) - .5; c = c * (1 + .14 * st_)[:, None]; root = smooth(.05, .0, t); c = mix(c, X_('#c9d6dc'), root * .6); return c, .0008 * st_, .22 + .2 * root, hue * (g * (.62 + .25 * np.sin(t * 9.)) * (1 - root))[:, None]
        if k == 'wave':      # t: 0 inner edge, 1 crest; x: along the ribbon
            c = ramp(['#1d7f92', '#3fbfae', '#8fe6d4', '#dcfaf4'], np.clip(t + .14 * f, 0, 1)) * (1 + .24 * f)[:, None]; ln = smooth(.60, .72, noise3(np.c_[t * 3.5, x * 26, x * 0], 1., 2)); c = mix(c, X_('#e6fff6'), ln * .45); fo = smooth(.80, .93, t + .10 * (noise3(P, 40., 2) - .5)); c = mix(c, WHITE, fo); return c, .0008 * ln, .16 + .4 * fo, GREEN * (.24 * (1 - fo) * smooth(1.05, .2, t))[:, None]
        if k == 'spray': c = ramp(['#7fb8d6', '#a9dcec', '#def4f8', '#ffffff'], np.clip(t * .95 + .16 * f, 0, 1)) * (1 + .22 * f)[:, None]; return c, 0 * t, .26 + .3 * smooth(.5, 1., t), GREEN * (.05 * smooth(.5, 0, t))[:, None]
        if k == 'axe':       # t: 0 haft, 1 cutting edge; x: 0 front horn, 1 notch
            mo, n1 = mottle(P, .375 + .05 * smooth(.2, .8, t), 3.); c = mix(PALE * np.ones((n, 3)), mix(NIGHT, SLATE, smooth(.35, .7, n1)), mo); st_ = noise3(np.c_[x * 30, t * 2.5, x * 0], 1., 2) - .5; c = c * (1 + .22 * st_)[:, None]; ei = .775 + .035 * (noise3(np.c_[x * 9, x * 0, x * 0], 1., 2) - .5); i_ = smooth(ei - .012, ei + .012, t); ic = ramp(['#3a8fbd', '#6fc0dc', '#b4e6ef', '#f4feff'], np.clip((t - .77) / .23 + .18 * f, 0, 1)) * (1 + .20 * f)[:, None]; c = mix(c, ic, i_); gl = np.exp(-((t - ei - .006) / .014) ** 2) * smooth(.0, .10, x); c = mix(c, GREEN, gl * .7)
            return c, .0010 * st_ + .002 * i_, .46 - .26 * i_, GREEN * (gl * .42)[:, None]
        return super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(s, P, N)
K = Whale('ice_05'); b = K.b; B = b.bone; K.lift = .62; K.alive = .45; K.shade = (.52, .60, .78)
def pal(n, kind, c=('#ffffff',), glow=0., **k): K.pal(n, list(c), glow=glow); K.pals[n].update(kind=kind, **k)
for q in ('tusk', 'wave', 'spray', 'axe'): pal(q, q)
rj = lambda a: K.r.uniform(-a, a)
# ================= body: a full round barrel, a bulging forehead, a tail that is all muscle. z, y, half width, half height
ST = np.array([(1.215, 1.215, .080, .085), (1.170, 1.218, .175, .185), (1.080, 1.222, .250, .270), (.930, 1.222, .305, .325), (.720, 1.205, .335, .350), (.420, 1.198, .388, .405), (.050, 1.198, .400, .418), (-.330, 1.205, .345, .385), (-.700, 1.222, .240, .310), (-1.000, 1.238, .145, .220), (-1.250, 1.248, .085, .140), (-1.480, 1.252, .062, .080)])
q_ = np.linspace(0, len(ST) - 1, 700); CZ, CY, CW, CH = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; atz = lambda z, A_: np.interp(-np.asarray(z), -CZ, A_)
K.H = H = 1.; HC = K.hc = V(0, 1.21, .93); K.S, K.L = 1.2, 1.; K.nk = [V(0, 1.21, .78)]; K.nb = V(0, 1.21, .70); K.tail = [V(0, 1.25, -1.3)] * 2; h = K.h
CENT = [.62, .22, -.18, -.56, -.90, -1.20]
B('root', None, [0, 0, 0]); B('body1', 'root', V(0, 1.2, CENT[1])); B('body0', 'body1', V(0, 1.2, CENT[1] + .10))
for i in range(2, 6): B(f'body{i}', f'body{i-1}', V(0, float(atz(CENT[i], CY)), CENT[i] + .18))
B('head', 'body0', V(0, 1.21, .80)); B('jaw', 'head', V(0, 1.10, .92))
g_ = np.linspace(0, 699, 50).astype(int)
for a, c in zip(g_[:-1], g_[1:]): z = (CZ[a] + CZ[c]) / 2; bn = 'head' if z > .84 else f'body{int(np.argmin(np.abs(np.array(CENT) - z)))}'; b.slab(bn, V(0, CY[a], CZ[a]), V(0, CY[c], CZ[c]), CW[a], CW[c], V(0, 1, 0), float((CH[a] + CH[c]) / (CW[a] + CW[c])), .05)
e, c = K._e, K._c
e('head', (0, .080, .115), (.225, .205, .200), .10); e('head', (0, -.100, .215), (.122, .062, .085), .06); e('jaw', (0, -.185, .120), (.150, .082, .150), .07); e('head', (.165, -.110, .010), (.098, .115, .140), .10)      # forehead, upper lip, chin, cheek
b.ell('body0', (.225, 1.13, .56), (.150, .180, .230), .12, rot(-12)); b.ell('body1', (.100, 1.54, .02), (.120, .080, .560), .14); b.ell('body3', (.090, 1.36, -.66), (.075, .100, .400), .10); b.ell('body3', (.080, 1.06, -.66), (.075, .090, .380), .10)
for z0, z1, r in ((.12, -.14, .030), (-.14, -.42, .034), (-.42, -.72, .030), (-.72, -.98, .020)): b.cap('body1' if z0 > 0 else 'body2' if z0 > -.4 else 'body3', V(0, float(atz(z0, CY) + atz(z0, CH)) + .004, z0), V(0, float(atz(z1, CY) + atz(z1, CH)) + .004, z1), r, r, .06)      # the ridge that breaks the ice
# mouth: small, high at the corners. That is how a narwhal is made, and it suits her
MZ, MYY = np.array([1.005, 1.030, 1.070, 1.130, 1.300]), np.array([1.104, 1.089, 1.075, 1.066, 1.062]); my_ = PI(MZ, MYY); K.nz = .30; K.nos = []; K.my = lambda P: my_(np.clip(P[:, 2], MZ[0], MZ[-1])); K.mz = (MZ[0] - HC[2], MZ[-1] - HC[2])
for z in np.arange(MZ[0] + .010, 1.28, .015): sl = float(my_(min(z + .01, 1.28)) - my_(z - .01)) / .02; b.slab('jaw', V(0, float(my_(z)), z), V(.30, float(my_(z)), z), .021, .021, unit(V(0, 1, -sl)), .18, .007, -1)
b.cut('head', V(0, 1.565, .70), V(.050, .030, .022), .020)                                                                                 # blowhole
T0, TA = V(.034, 1.132, 1.150), unit(V(.012, .085, 1.)); b.ell('head', T0 + TA * .050, (.090, .080, .050), .035)                              # the lip that holds the tusk
# eye: small, set low and wide like hers really is, with soft folds around it
AT, LK = (.268, -.034, .088), unit(V(.86, .02, .50)); a_ = np.array(AT); yw = np.degrees(np.arctan2(LK[0], LK[2])); K.tilt = 4
b.cut('head', h(*(a_ + LK * .030)), V(.066, .048, .034), .030, rot(0, yw, 4)); b.ell('head', h(*(a_ - LK * .040)), V(.056, .052, .050), .012, rot(0, yw, 0))
EYES['narwal'] = [(-1.04, -.26), (-.64, .24), (-.04, .50), (.56, .40), (1.06, -.02), (.62, -.44), (.02, -.58), (-.60, -.52)]
K.look('narwal', at=AT, look=tuple(LK), size=.0540, top='#0b4a4c', low='#5fe3a1', tilt=-4, lid=0, pupil='#04090c', lash='#0c121c', slit=.56, tall=.56, iris=(.02, -.03, .68), glow=.22, white='#16242c')
def lid(rng, off, r, d_, k, s_=1.08):
    """Folds of skin that follow the outline of the eye."""
    q = K.dec[0]; p = catmull([(*EYES['narwal'][i], 0) for i in rng], 9)[:, :2]; o = q['o'] + (q['u'] * p[:, :1] * s_ + q['v'] * (p[:, 1:] * s_ + off)) * q['z'] + q['d'] * d_
    for i in range(8): b.cap('head', o[i], o[i + 1], r * (1 - .40 * abs(i - 4) / 4), r * (1 - .40 * abs(i - 3) / 4), k)
lid((0, 1, 2, 3, 4), .22, .0150, .004, .014); lid((0, 7, 6, 5, 4), -.18, .0095, -.002, .012); lid((0, 7, 6, 5, 4), -.66, .0085, -.010, .016, 1.2)
# paddles: short and broad, the tips curled up as in old narwhals
def paddle(n, parent, C_, W_, nrm, flat, bones, k0=.08):
    P = catmull([V(*q) for q in C_], 25); w = PI(np.linspace(0, 1, len(W_)), W_)(np.linspace(0, 1, 25)); par = parent; M = catmull([V(*q) for q in nrm], 25)
    for i in range(bones): K.pair(n + 'abc'[i], par, P[int(24 * i / bones)]); par = n + 'abc'[i]
    for i in range(24): T = unit(P[i + 1] - P[i]); m = unit(M[i] - T * (M[i] @ T)); b.slab(n + 'abc'[min(bones - 1, i * bones // 24)] + 'R', P[i], P[i + 1], w[i], w[i + 1], m, flat * (1.45 - .8 * i / 24), k0 if i < 3 else .02)
    return P, w
PF, PW = paddle('pf', 'body0', [(.255, 1.035, .600), (.410, .925, .565), (.580, .850, .460), (.720, .870, .330), (.790, .955, .230)], [.105, .150, .175, .130, .022], [(.45, .85, .20), (.45, .85, .2), (.25, .95, .2), (-.35, .90, .2), (-.75, .60, .2)], .20, 2)
K.pair('fla', 'body5', V(.045, 1.252, -1.44))
K.nline = catmull([V(0, 1.2, .5), V(0, 1.21, .78), HC], 40); K.bline = catmull([V(0, 1.2, .6), V(0, 1.2, 0), V(0, 1.23, -.8), V(0, 1.25, -1.3)], 60)
K.freeze()
# ================= tools
def add(v, f, tt, xx, pal_, bone, mirror=False): K.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.asarray(tt, float) + 2 * K.T(pal_), np.asarray(xx, float)]), 8, bone, mirror))
def grid(G, tt, xx, pal_, bone, mirror=False, wrap=True, out=None):
    """Skin over a grid of points G[i, j]; j runs round when wrap. out: centre of every row, to turn the faces outward."""
    n, m = G.shape[:2]; f = np.array([q for i in range(n - 1) for j in range(m if wrap else m - 1) for q in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]); v = G.reshape(-1, 3)
    if out is not None: nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - np.repeat(out, m, 0)[f[:, 0]])).sum() > 0 else f[:, ::-1]
    add(v, f, np.asarray(tt).ravel(), np.asarray(xx).ravel(), pal_, bone, mirror)
# ================= the lance: two windings, always to the left, light in the groove
TL_ = 1.62; Q = align(TA); tq, ta_, tu = Q[:, 0], Q[:, 1], Q[:, 2]; ta_ = ta_ if ta_ @ TA > 0 else -ta_
def axis(t): return T0 + TA * (TL_ * np.asarray(t))[..., None] + V(0, .055, 0) * (np.asarray(t) ** 2)[..., None]                                          # a hint of a curve, no broomstick
NT_, MT_ = 170, 26; tt_ = np.linspace(0, 1, NT_) ** .92; an = np.arange(MT_) / MT_ * 6.283; TW = 6.283 * 9.; rad_ = np.interp(tt_, [0, .05, .5, .9, 1.], [.060, .064, .044, .018, .0035]); wind = lambda a, t: .5 + .5 * np.cos(2 * a - TW * 2 * t); W2 = wind(an[None], tt_[:, None]) ** .55
R_ = rad_[:, None] * (.80 + .26 * W2); G = axis(tt_)[:, None] + (tq[None, None] * np.cos(an)[None, :, None] + tu[None, None] * np.sin(an)[None, :, None]) * R_[..., None]; hand = np.sign(np.dot(np.cross(tq, tu), TA))                       # hand: which way the grid runs round
grid(G, np.repeat(tt_[:, None], MT_, 1), W2, 'tusk', 'head', out=axis(tt_)); add(np.vstack([G[-1], [axis(1.) + TA * .008]]), np.array([[j, (j + 1) % MT_, MT_] if hand < 0 else [(j + 1) % MT_, j, MT_] for j in range(MT_)]), np.ones(MT_ + 1), np.ones(MT_ + 1), 'tusk', 'head')
# ================= HER RING: the frozen wave, three times round
NW = 230; s_ = np.linspace(0, 1, NW); ts = .120 + .60 * s_ ** .94; aw = 6.283 * 3.05 * s_ + 2.6; ro_ = np.interp(s_, [0, .05, .16, .45, .8, .95, 1.], [.050, .100, .165, .140, .095, .058, .036]); wd = np.interp(s_, [0, .06, .20, .55, .88, 1.], [.012, .075, .135, .104, .060, .006]); er = tq[None] * np.cos(aw)[:, None] + tu[None] * np.sin(aw)[:, None]; cc = axis(ts)
cusp = np.abs(np.sin(s_ * 6.283 * 12.5 + 1.2 * np.sin(s_ * 17))) ** .75 * (.6 + .4 * np.sin(s_ * 31 + 1)); beta = np.radians(np.interp(s_, [0, .3, 1.], [52, 46, 34])); dw = er * np.sin(beta)[:, None] + TA[None] * np.cos(beta)[:, None]; nw = er * np.cos(beta)[:, None] - TA[None] * np.sin(beta)[:, None]
SEC = [(-.50, .00), (-.42, .15), (-.10, .18), (.20, .12), (.44, .06), (.60, .0), (.44, -.055), (.20, -.09), (-.10, -.12), (-.42, -.11)]; tv = [.0, .10, .36, .62, .85, 1., .85, .62, .36, .10]
G = np.stack([cc + er * ro_[:, None] + dw * (wd * (u if u < .3 else u * (.86 + .34 * cusp)))[:, None] + nw * (wd * w_ + .10 * wd * (u + .5) ** 2)[:, None] for u, w_ in SEC], 1); grid(G, np.repeat(np.array(tv)[None], NW, 0), np.repeat(s_[:, None], len(SEC), 1), 'wave', 'head', out=cc + er * ro_[:, None])
# ================= the axe tail
def coons(I, C, L, M, nu=34, nv=16):
    u, v = np.linspace(0, 1, nu), np.r_[np.linspace(0, .77, nv - 5), .80, .85, .91, .965, 1.]; I, C = catmull([V(x_, 0, z_) for x_, z_ in I], nu), catmull([V(x_, 0, z_) for x_, z_ in C], nu); f_ = lambda q: PI(np.linspace(0, 1, len(q)), np.array([V(x_, 0, z_) for x_, z_ in q]))(v); L, M = f_(L), f_(M); U, W = np.meshgrid(u, v, indexing='ij'); U, W = U[..., None], W[..., None]
    return (1 - W) * I[:, None] + W * C[:, None] + (1 - U) * L[None] + U * M[None] - ((1 - U) * (1 - W) * L[0] + (1 - U) * W * L[-1] + U * (1 - W) * M[0] + U * W * M[-1]), U[..., 0], W[..., 0]
S_, U, W = coons([(.050, -1.400), (.050, -1.47), (.030, -1.540), (.0, -1.600)], [(.800, -1.300), (.965, -1.480), (1.000, -1.730), (.890, -1.970), (.650, -2.120), (.370, -2.120), (.130, -1.990), (.0, -1.810)], [(.050, -1.400), (.210, -1.555), (.390, -1.580), (.600, -1.490), (.800, -1.300)], [(.0, -1.600), (.0, -1.70), (.0, -1.810)])
Hh = (.060 * (1 - W) ** 1.1 + .030) * smooth(1.0, .76, W) ** .9 * (1 - np.clip(1 - U / .10, 0, 1) ** 2) ** .5 * (1 - .35 * np.clip(1 - (1 - U) / .12, 0, 1)); Yc = 1.252 + .13 * S_[..., 0] ** 2 + .05 * (W ** 2) * (1 - U); top, bot = S_.copy(), S_.copy(); top[..., 1] = Yc + Hh; bot[..., 1] = Yc - Hh * .85
for G, sg in ((top, 1), (bot, -1)):
    n_, m_ = G.shape[:2]; f = np.array([q for i in range(n_ - 1) for j in range(m_ - 1) for q in ([i * m_ + j, i * m_ + j + 1, (i + 1) * m_ + j], [i * m_ + j + 1, (i + 1) * m_ + j + 1, (i + 1) * m_ + j])]); v = G.reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])[:, 1].sum(); add(v, f if nn * sg > 0 else f[:, ::-1], W.ravel(), U.ravel(), 'axe', 'flaR', True)
# ================= frozen breath: a low crest of spray along the ridge, blown back
for r_, (off, m_) in enumerate(((0., 11), (.045, 10), (.095, 8))):
    for i in range(m_):
        z = lerp(.50 - .06 * r_, -.66 + .10 * r_, (i + .5 * (r_ % 2)) / (m_ - 1)); hgt = np.interp(z, [-.75, -.35, .10, .36, .55], [.045, .085, .110, .085, .045]) * (1., .80, .55)[r_] * K.r.uniform(.86, 1.14); p, n = K.hit(V(0, 1.2, z), V(off / .40, 1, 0), .8); d = unit(V(.25 * (r_ > 0) + rj(.05), .16, -1.)); w = .032 + .24 * hgt; K.hard2([p - n * .030 - d * .05, p + d * hgt * .45 + n * .006, p + d * hgt * 1.05 + n * .14 * hgt, p + d * hgt * 1.45 + n * .42 * hgt, p + d * hgt * 1.62 + n * .62 * hgt], np.array([w * .55, w * .66, w * .52, w * .24, .0015]), 'spray', 'body1' if z > .02 else 'body2' if z > -.38 else 'body3', r_ > 0, .42, n=13, seg=8, up=tuple(n))
# ================= paint
EY = K.dec[0]; PT = cKDTree(PF)
AU = PI([-1.6, -1.25, -.80, -.35, .05, .40, .70, .95, 1.08, 1.17, 1.25], [.52, .50, .47, .54, .485, .535, .47, .425, .455, .53, .60])
def paint(s, P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; x, y, z = A.T; zc = np.clip(z, -1.48, 1.17); v = np.arctan2(x / atz(zc, CW), (y - atz(zc, CY)) / atz(zc, CH)) / np.pi; hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .44); big = noise3(P, 2.6, 3)
    dl, jl = PT.query(A, workers=-1); limb = smooth(PW[jl] * 1.15 + .02, PW[jl] * .95, dl) * smooth(1., 4., jl) * (z < .75)
    vv = v + .10 * (big - .5); thr = np.interp(vv, [0, .20, .38, .50, .60, .70, .82], [.350, .375, .425, .485, .545, .63, .78]); thr = lerp(thr, .40, limb); thr = thr + .30 * smooth(.92, 1.04, z) * smooth(1.13, 1.07, y); dk, n1 = mottle(P, thr); dc = mix(NIGHT * np.ones((n, 3)), SLATE, smooth(.34, .70, n1) * .75 + .25 * smooth(.2, .5, v)); wc = mix(WHITE * np.ones((n, 3)), SHADE, smooth(.15, -.9, N[:, 1]) * .55 + .18 * smooth(.45, .7, big)); wc = mix(wc, PALE * .92, smooth(.45, .1, v) * .7); c = mix(wc, dc, dk); hm += .0010 * dk
    # the aurora: a sharp lower hem, rays that fade upwards, folds in the curtain
    fold = .016 * np.sin(z * 15 + 5 * noise3(np.c_[z, z * 0, z * 0], 2., 2)); hh = AU(z) + fold - v; ray = noise3(np.c_[z * 30, v * 1.2, z * 0], 1., 2); ray2 = noise3(np.c_[z * 7 + 3, v * .8, z * 0], 1., 2); up_ = .045 + .20 * smooth(.32, .70, ray2) * (.55 + .9 * ray); au = smooth(-.010, .006, hh) * np.exp(-np.clip(hh, 0, None) / up_) * (.55 + .75 * smooth(.35, .65, ray)); env = smooth(-1.42, -1.05, z) * smooth(1.27, 1.20, z) * (1 - limb) * smooth(.30, .42, ray2 + .2); au = np.clip(au * env, 0, 1); hue = mix(GREEN * np.ones((n, 3)), TEAL, smooth(.02, .20, hh)); c = mix(c, hue, au * .85); em += hue * (au * .50)[:, None]
    hem = smooth(-.055, -.004, hh) * (hh < 0) * env * (1 - limb); c = mix(c, c * X_('#a9e8c9'), hem * .8)                                      # the snow below catches the light
    d = A - EY['o']; u, w = d @ EY['u'] / EY['z'], d @ EY['v'] / EY['z']; near = np.linalg.norm(d, axis=1) < EY['z'] * 3.6; r = np.hypot(u * .80, w); c = mix(c, X_('#33404f'), smooth(2.3, 1.15, r) * near * .80); em *= (1 - smooth(2.2, 1.4, r) * near)[:, None]; c = mix(c, INK, smooth(1.14, .98, np.hypot(u * .90, (w + .03) * 1.45)) * near)
    ln = lambda f_, w_: smooth(w_, w_ * .25, np.abs(f_)); wr = np.maximum.reduce([ln(np.hypot(u * .74, w + .1) - k_, .05) * smooth(-.1, -.5, w) * smooth(1.8, .9, np.abs(u)) for k_ in (1.45, 1.95)] + [ln(np.arctan2(w, u) - a_1 - .12 * (np.hypot(u, w) - 1.5), .05) * smooth(1.4, 1.6, np.hypot(u, w)) * smooth(2.7, 2.0, np.hypot(u, w)) for a_1 in (-.42, -.02, .38)]) * near; c = c * (1 - .38 * wr)[:, None]; hm -= .0024 * wr
    ly = K.my(P); lip = smooth(.0072, .0036, np.abs(y - ly)) * smooth(MZ[0] - .012, MZ[0] + .012, z); c = mix(c, INK, lip * .92); chin = smooth(.0, -.03, y - ly) * smooth(.94, 1.04, z) * smooth(.30, .20, x); c = mix(c, WHITE, chin * .55); ul = smooth(.050, .010, y - ly) * (y > ly) * smooth(1.0, 1.1, z); c = mix(c, WHITE, ul * .45)
    bl = smooth(1.10, .80, np.linalg.norm((A - V(0, 1.548, .70)) / V(.062, .050, .030), axis=1)); c = mix(c, INK, bl * .85)
    for z0, k_ in ((.79, 0.), (.735, 1.3)): fo = ln(z - z0 - .018 * np.sin(v * 7 + k_) - .10 * (v - .5) ** 2, .0080) * smooth(.40, .60, v) * smooth(1.0, .85, v) * (1 - limb); c = c * (1 - .22 * fo)[:, None]; hm -= .0034 * fo                                             # folds at the neck: narwhals can turn their heads
    for a0, a1 in SCARS: t, dd = seg_d(A if a0[0] > 0 else P, a0, a1); sc = smooth(.0052, .0022, dd + .004 * (noise3(P, 40., 2) - .5)) * smooth(0, .15, t) * smooth(1, .8, t); c = mix(c, PALE, sc * .75); hm -= .0012 * sc
    wc_ = noise3(P * V(1, 1, .3), 60., 2) - .5; c = c * (1 + .07 * wc_)[:, None]; hm += .0006 * wc_; return c, hm, ro, em
SCARS = [(V(.10, 1.445, 1.06), V(.17, 1.395, .92)), (V(.125, 1.430, 1.05), V(.195, 1.372, .90)), (V(.05, 1.470, 1.02), V(.08, 1.485, .86)), (V(.30, 1.36, .46), V(.33, 1.27, .22)), (V(.31, 1.33, .46), V(.345, 1.235, .24))]        # they greet and measure each other with the tusk: it leaves fine lines
K.coat('#1f2a3a', '#5d6f80', '#f1f5f6')
# ================= weights: the trunk bends in one smooth line, the flukes grow out of it
def chainw(z): g = [smooth(q - w, q + w, z) for q, w in ((.80, .14), (.42, .24), (.02, .24), (-.37, .24), (-.73, .22), (-1.06, .20))]; o, left = [], np.ones(len(z)); [(o.append(left * gi), left := left * (1 - gi)) for gi in g]; o.append(left); return ['head', 'body0', 'body1', 'body2', 'body3', 'body4', 'body5'], np.stack(o, 1)
def reweigh(v, W, bn):
    W = np.array(W, float); ix = {q: i for i, q in enumerate(bn)}; names, C = chainw(v[:, 2]); ii = [ix[q] for q in names]; body = W.max(1) < 1 - 1e-9; body |= field(K.base, np.c_[np.abs(v[:, 0]), v[:, 1:]]) < .004; W[body] *= 1.; t = W[:, ii].sum(1) + W[:, ix['root']]; W[:, ix['root']] = np.where(body, 0, W[:, ix['root']]); W[np.ix_(body, ii)] = (C * t[:, None])[body]
    A = np.c_[np.abs(v[:, 0]), v[:, 1:]]; fl = (A[:, 2] < -1.36); a = np.where(fl, smooth(.012, .20, A[:, 0]) , 0.); R = v[:, 0] >= 0; W[fl] = 0
    for q, bn_ in ((R, 'flaR'), (~R, 'flaL')): m = fl & q; W[m, ix[bn_]] = a[m]; W[m, ix['body5']] = 1 - a[m]
    return W / W.sum(1, keepdims=True)
K.reweigh = reweigh; write_ = kit_.write_glb
def write_glb_(path, bones, parts, **k): parts[0]['w'] = reweigh(np.asarray(parts[0]['v'], float), parts[0]['w'], [q[0] for q in bones]).astype(np.float32); write_(path, bones, parts, **k)
kit_.write_glb = write_glb_
# ================= pose: a slow curve through open water, the lance rising, the axes lifted for the next beat
K.pose = dict(root=[-.30, 0, -.12], body0=[-.06, .10, 0], head=[-.06, .12, .06], body2=[.20, -.12, 0], body3=[.26, -.18, 0], body4=[.30, -.16, -.06], body5=[.34, .10, -.20], flaR=[0, 0, .10], flaL=[0, 0, -.10], pfaR=[.10, -.10, -.16], pfaL=[0, .10, .10])
dense_unwrap([(1.9, lambda c: (c[:, 2] > .78) & (field(K.base, np.c_[np.abs(c[:, 0]), c[:, 1:]]) < .01)), (1.25, lambda c: c[:, 2] > 1.10), (.9, lambda c: c[:, 1] < 1.0)])
K.save(res=.0075, tris=52000, head_tex=1.)
