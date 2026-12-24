"""ICE 9. WALRUNE, the Old Chieftain of the Ice.
ONE IDEA: the old chieftain whose promises shine in the hide. A huge head low and forward, a moustache like a frozen waterfall, two tusks of old clear ice with light at the root, and fine silver frost pictures on a dark sea-blue hide: a fern, a wave, two walruses, and one empty place over the heart.
Power: the light at the root of the tusks; The Council Drum lights every carved line.
ANIMAL: walrus, hauled up on its fore flippers. Heavy smooth body, broad skull, two whisker cushions, soft thick folds only at the neck.
MOTIF: frost drawing. FLOW: down, from the crown through the moustache to the floor.
COLOUR: deep sea blue to slate rose, silver white, pale ice.
DIFFERS: the heaviest and lowest of the class; its magic is memory."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
from forge import field, grads
borrow(globals(), 'ice_07', 'strands', 'roots')
K = Frost('ice_09'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(9); K.shade = (.60, .60, .88)
tn('w0', ['#aab9d4', '#dceafa', '#f4faff', '#ffffff'], barbs=.1, glow=(0, .14), rough=.3); tn('w1', ['#8fa4c8', '#c4dcf4', '#e2f4ff', '#ffffff'], barbs=.1, glow=(0, .22), rough=.22); tn('w2', ['#7d90b8', '#aecbec', '#d4ecff'], barbs=.1, glow=(0, .10), rough=.3); tn('claw', ['#20283c', '#59607a', '#aab4c8'], rough=.4); tn('lid', ['#1c2036', '#4a4664', '#6e6480'])
H = 1.18; hc = V(0, 1.40, 1.12); K.H, K.hc, K.S, K.L = H, hc, 1.6, .9; h = K.h; K.nb = V(0, 1.22, .55); K.nk = [K.nb, hc]; K.tail = [V(0, .35, -1.5), V(0, .2, -1.9)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .50, -.75)); B('spine', 'hips', V(0, .80, -.20)); B('chest', 'spine', V(0, 1.05, .28)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.04, -.16)); B('jaw', 'head', h(0, -.20, .0)); B('tail0', 'hips', V(0, .30, -1.40))
# ---------------------------------------------------------------- one heavy smooth body
b.ell('hips', V(0, .46, -.80), [.58, .46, .72], .22); b.ell('spine', V(0, .76, -.24), [.76, .70, .72], .24); b.ell('chest', V(0, 1.06, .24), [.76, .78, .60], .24); b.ell('neck', V(0, 1.30, .62), [.56, .55, .42], .22); b.cap('tail0', V(0, .36, -1.20), V(0, .17, -1.85), .34, .12, .16)
# soft thick folds, only at the neck, each one a short uneven swelling
for bn, c, r, R_ in (('neck', (.30, .93, .86), (.30, .085, .20), rot(8, 0, 22)), ('neck', (-.14, .76, .84), (.40, .085, .22), rot(12, 0, -7))): b.ell(bn, V(*c), list(r), .045, R_)
b.slab('tail0', V(.10, .12, -1.78), V(.36, .06, -2.14), .11, .19, V(0, 1, 0), .30, .05)
K.limb('f', 'chest', [(.56, .86, .46), (.84, .40, .60), (.94, .13, .82)], [.27, .18, .125], None, bulge=(1.1, None), k=.10); b.slab('faR', V(.70, .50, .52), V(.96, .14, .82), .20, .19, V(-.5, 1, .2), .40, .08); b.slab('fbR', V(.93, .12, .80), V(1.20, .055, 1.16), .20, .27, V(-.10, 1, .08), .24, .08)
for i in range(4):
    x0, z0 = 1.03 + .105 * i, 1.30 - .085 * i; b.cap('fbR', V(1.02 + .05 * i, .075, 1.00 - .04 * i), V(x0 + .06, .045, z0), .060, .042, .05); K.hard2([V(x0 + .065, .070, z0 + .005), V(x0 + .085, .050, z0 + .040), V(x0 + .095, .022, z0 + .068)], [.022, .016, .003], 'claw', 'fbR', n=5, seg=5)
# ---------------------------------------------------------------- the great head: broad skull, two whisker cushions, small high nostrils
e, cc = K._e, K._c
e('head', (0, .05, -.06), (.315, .275, .300), .08); e('head', (0, .14, .06), (.225, .150, .200), .10); e('head', (.205, -.06, .02), (.140, .170, .180), .09)
cc('head', (0, .03, .10), (0, -.04, .26), .155, .115, .09)
e('head', (.125, -.135, .245), (.158, .132, .135), .040); e('head', (0, -.050, .300), (.085, .070, .085), .05)
e('head', (.190, .165, .150), (.135, .058, .125), .060, rot(0, 24, -14))      # the heavy soft fold that the eye lies under
e('jaw', (0, -.270, .100), (.150, .085, .160), .07); cc('neck', (0, -.10, -.16), (0, -.26, -.30), .27, .24, .14)
b.ell('head', h(.042, .004, .385), V(.024, .016, .040) * H, .008 * H, rot(-25, 28, 25), -1)
b.cut('jaw', h(0, -.248, .20), np.array([.12, .006, .09]) * H, .008, rot(6))
EY = V(.212, .075, .212)
orb(K, tuple(EY), (.64, .02, .74), .0680, ['#ffe2a8', '#c98a3a', '#4a3040', '#140e24'], pupil=.54, opn=.86, top=.50, tilt=-5, sink=-.006, hol=.40)
hq = lambda P: (P - hc) / H
# ---------------------------------------------------------------- tusks: two pillars of old clear ice, light standing at the root
def old_ice(t, x):
    st = noise3(np.c_[(np.cos(x * PI) * 4).ravel(), (np.sin(x * PI) * 4).ravel(), (t * 5).ravel()], 1., 4).reshape(t.shape) - .5; fi = noise3(np.c_[(np.cos(x * PI) * 14).ravel(), (np.sin(x * PI) * 14).ravel(), (t * 3).ravel()], 1., 2).reshape(t.shape) - .5
    c = R3(['#fff3cc', '#f4fbff', '#c4e6fa', '#9fd2f4', '#dcf4ff', '#ffffff'], t + .25 * st); crack = smooth(.055, .0, np.abs(st)) * smooth(.1, .3, t); grain = smooth(.10, .32, fi); c = mix(c, hexc('#ffffff'), np.clip(crack * .8 + grain * .4, 0, 1)); c = mix(c, hexc('#6fa4d8'), smooth(-.08, -.28, fi) * .45)
    lit = np.exp(-(t / .22) ** 2); e = hexc('#ffd488')[None, None] * (lit * 1.0)[..., None] + hexc('#8fd8ff')[None, None] * (.16 + .30 * crack + .35 * smooth(.9, 1, t))[..., None] * (1 - lit)[..., None]
    return c, np.clip(.88 + .12 * crack + .12 * lit - .10 * smooth(-.05, -.25, st), 0, 1), e
S.tex('tusk', 768, 256, old_ice, blend=True, rough=.08)
TU = [h(.105, -.175, .325), h(.125, -.34, .455), h(.160, -.60, .530), h(.195, -.88, .540), h(.205, -1.11, .480)]
for sg in (1, -1): tube(K, 'tusk', line([p * V(sg, 1, 1) for p in TU], 26), [.098 * H, .094 * H, .076 * H, .050 * H, .003], ['head'], n=13)
# ---------------------------------------------------------------- the moustache: a frozen waterfall of soft strands
PM = roots(K, (0, hc[1] - .34, hc[2] + .18), (.42, hc[1] - .02, hc[2] + .60), lambda P, N: (hq(P)[:, 1] < -.075) & (hq(P)[:, 2] > .22) & (np.linalg.norm((hq(P) - V(.125, -.135, .25)) / V(.19, .17, .18), axis=1) < 1.05) & (N[:, 2] > -.1), .0215, seed=21)
q = hq(PM); n_ = len(PM); side = smooth(.11, .27, q[:, 0]); mid = smooth(.10, .02, q[:, 0])
L = (lerp(.24, .80, side) + .10 * mid) * rg.uniform(.75, 1.25, n_) * np.where(q[:, 1] < -.19, 1.15, 1.)
D = np.c_[lerp(.02, .42, side) + rg.normal(0, .04, n_), np.full(n_, -.80), lerp(.26, .06, side)]
at_tusk = np.exp(-((q[:, 0] - .12) / .055) ** 2); L = L * (1 - .58 * at_tusk)
pal = np.array(['w0', 'w1', 'w2'])[rg.integers(0, 3, n_)]
strands(K, PM, D, L, rg.uniform(.009, .017, n_), pal, 'head', m=6, lift=.05, grav=2.4, floor=.04, sway=.06, clear=.010, name='moustache')
def veil(t, x):
    fi = nz(t, x, 1.5, 7., 4, 3) - .5; a = smooth(1., .15, np.abs(x)) * smooth(1., .35, t) * np.clip(.55 + 1.6 * fi, 0, 1); c = R3(['#cfe2fa', '#f4faff', '#ffffff'], t + fi); return c, a * .75, c * (.20 * a)[..., None]
S.tex('soft', 512, 64, veil, blend=True, rough=.3)
for i in [i for i in np.argsort(rg.random(n_)) if at_tusk[i] < .35][:44]:
    d = unit(V(*D[i])); p = PM[i] + d * .03 + V(0, 0, .025); C = line([p, p + V(d[0] * L[i] * .35, -L[i] * .25, d[2] * L[i] * .25), p + V(d[0] * L[i] * .55, -L[i] * .85, d[2] * L[i] * .25), p + V(d[0] * L[i] * .62, -L[i] * 1.45, .05)], 8); C[:, 1] = np.maximum(C[:, 1], .04); S.ribbon('soft', C, V(1, 0, -.4 if d[0] > .4 else 0), [.022, .048, .040, .002], 'head', n=3, mirror=True)
# ---------------------------------------------------------------- frost pictures: fine silver drawings laid on the hide
def pen(lines, w=.012):
    """Painter: silver-white lines in the square -1..1 (x right, y up), each line a list of points, thinning at its ends."""
    def paint(t, x):
        y = 1 - 2 * t; X = np.c_[x.ravel(), y.ravel()]; a = np.zeros(len(X)); halo_ = np.zeros(len(X))
        for pts, k in lines:
            P2 = np.array([(px, py, 0) for px, py in pts], float); C = catmull(P2, 300)[:, :2] if len(P2) > 2 else np.linspace(P2[0], P2[1], 300)[:, :2]; d, j = cKDTree(C).query(X, workers=-1); tt = j / 299.; wd = w * k * np.clip(np.sin(PI * (tt * .86 + .07)) * 1.7, .25, 1.); a = np.maximum(a, smooth(wd * 1.5, wd * .6, d)); halo_ = np.maximum(halo_, np.exp(-(d / (wd * 4)) ** 2))
        a = a.reshape(t.shape); halo_ = halo_.reshape(t.shape); c = mix(np.broadcast_to(hexc('#8fd4ff'), (*t.shape, 3)), hexc('#f4fbff'), a); al = np.clip(a * .90 + halo_ * .14, 0, 1); return c, al, c * (a * .40 + halo_ * .12)[..., None]
    return paint
def fern_lines():
    stem = [(-.75, -.85), (-.45, -.30), (-.05, .20), (.40, .55), (.70, .62), (.80, .48), (.70, .40)]; C = catmull(np.array([(x, y, 0) for x, y in stem]), 100)[:, :2]; out = [(stem, 1.5)]
    for i in range(7):
        j = 8 + i * 10; p = C[j]; d = unit(np.r_[C[j + 3] - C[j - 3], 0])[:2]; n = np.array([-d[1], d[0]]); l = .48 * (1 - i / 9.)
        for sg in (1, -1):
            a = p + n * sg * l * .55 + d * l * .35; e_ = p + n * sg * l * .80 + d * l * .85; out.append(([tuple(p), tuple(a), tuple(e_)], .9))
            for u in (.35, .65): q_ = p + (e_ - p) * u + n * sg * l * .12; out.append(([tuple(q_), tuple(q_ + (d * .9 + n * sg * .1) * l * .26)], .55))
    return out
wave_lines = [([(-.95, -.25), (-.55, -.05), (-.20, .30), (.20, .42), (.45, .22), (.34, -.02), (.14, .06), (.19, .18)], 1.4), ([(-.90, -.50), (-.40, -.28), (.05, -.02), (.30, -.22), (.60, -.30), (.95, -.08)], 1.0), ([(-.60, .10), (-.30, .52), (.15, .66), (.52, .52)], .7), ([(.45, -.02), (.66, .18), (.95, .22)], .8), ([(-.80, -.74), (-.30, -.52), (.20, -.46), (.70, -.56)], .65)]
def walrus_lines(dx, dy, k):
    P_ = lambda pts: [(dx + x * k, dy + y * k) for x, y in pts]
    return [(P_([(-.90, -.30), (-.62, .05), (-.20, .22), (.14, .26), (.28, .52), (.52, .60), (.72, .46), (.80, .24), (.70, .12)]), 1.2), (P_([(-.90, -.30), (-1.0, -.45), (-.80, -.44), (-.45, -.38), (.05, -.36), (.30, -.22), (.46, .06), (.66, .10)]), 1.1), (P_([(.18, -.28), (.30, -.50), (.55, -.50)]), 1.0), (P_([(.68, .12), (.66, -.18), (.56, -.40)]), .9), (P_([(.79, .16), (.82, -.10), (.76, -.34)]), .9), (P_([(.55, .40), (.60, .42)]), 1.4)]
S.tex('fern', 768, 768, pen(fern_lines(), .018), blend=True, rough=.3); S.tex('wave', 512, 768, pen(wave_lines, .028), blend=True, rough=.3); S.tex('pair', 768, 768, pen(walrus_lines(-.22, .30, .66) + walrus_lines(.30, -.40, .50), .022), blend=True, rough=.3)
def decal(name, o, out, hw, hh, bone, roll=0., n=22):
    """A picture laid on the skin: rays from o (inside the body) towards a flat frame that stands `out` from it."""
    d = unit(V(*out)); e1 = unit(np.cross(Y_, d)); e2 = np.cross(d, e1); c_, s_ = np.cos(rad(roll)), np.sin(rad(roll)); e1, e2 = e1 * c_ + e2 * s_, e2 * c_ - e1 * s_; t, x = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n), indexing='ij')
    T_ = V(*o) + d * 1.0 + e1 * ((x * 2 - 1) * hw)[..., None] + e2 * ((1 - 2 * t) * hh)[..., None]; U = unit3((T_ - V(*o)).reshape(-1, 3)); P, N = K.rays(np.tile(V(*o), (len(U), 1)), U, 1.6, 240); S.grid(name, (P + N * .016).reshape(n, n, 3), N.reshape(n, n, 3), t, x, bone)
decal('fern', (.05, 1.05, .05), (1., .60, .08), .56, .52, 'chest', roll=-8)
decal('wave', (.05, .72, -.16), (1., -.02, .05), .62, .36, 'spine', roll=10)
decal('pair', (.0, .62, -.68), (1., .50, .10), .58, .56, 'hips', roll=10)
decal('fern', (-.05, 1.05, -.10), (-1., .5, -.1), .40, .38, 'chest', roll=20)
# ---------------------------------------------------------------- the hide
def mottle(A, N, q, P): n_ = noise3(P, 2.2, 4); return smooth(.48, .72, n_) * .45, '#1a3158', 0.
def rose(A, N, q, P): return smooth(.55, -.45, N[:, 1] + .5 * (noise3(P, 1.8, 3) - .5)) * smooth(1.35, .55, P[:, 1]) * .8, '#8f6c88', 0.
def creases(A, N, q, P): n_ = np.abs(noise3(P * V(1.0, 2.6, 1.0), 2.4, 3) - .5) * 2; return smooth(.07, .0, n_) * .30 * smooth(.8, .4, np.linalg.norm(P - V(0, 1.1, .8), axis=1) - .2), '#141c36', 0.
def pores(A, N, q, P): n_ = noise3(P, 24., 2); return smooth(.66, .80, n_) * .30 * (np.linalg.norm((q - V(.125, -.135, .25)) / V(.19, .17, .2), axis=1) < 1.2), '#2a1c30', 0.
K.coat('#213e66', '#35587f', '#6c5c80', 'hide', .040, 1.25, tone=.20, gap=.28, rough=.60, nose='#2a2038', mouthc='#201428', marks=[mottle, rose, creases, K.m_head('#8b7390', (.11, -.12, .28), (.19, .16, .18), .6), pores, K.m_head('#9db4d8', (0, .24, .02), (.16, .08, .2), 1.), K.m_head('#1c1830', (.212, .082, .225), (.085, .058, .07), .8), K.m_head('#0c0818', (.042, .006, .392), (.022, .018, .03), .6), K.m_head('#8f88ac', (.205, .17, .17), (.14, .045, .11), .9)])
K.nz = .5; K.pose = dict(root=[0, -.40, 0], neck=[.03, .14, 0], head=[.0, .26, .05]); K.extra = dict(lid='#6a5a78')
from wonder import wonder
wonder(K, trace='frost', power=tuple(h(.14, -.3, .4)), reach=.4)
from solid import solid; solid(K)
from fairykit import follow; follow(K)
K.save(res=.0085, tris=12000)
