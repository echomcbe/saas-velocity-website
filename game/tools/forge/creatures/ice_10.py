"""ICE 10. PUFFALIER, the Knight of the Sea Cliffs.
ONE IDEA: a bird as small as a boot, and the frost behind it rises as the same bird, giant, wings like blades, in the same brave stance.
Power: the spirit; it lifts its blade wing before the bird does, For the Burrow.
ANIMAL: puffin. Upright stout egg, big head, deep banded beak, coral feet.
MOTIF: one bird, twice. FLOW: up from the small bird's feet into the giant head.
COLOUR: navy and white bird, coral beak and feet; icy cyan spirit.
DIFFERS: two sizes in one picture; the only one whose magic is a second figure."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_10'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(10)
tn('beak', ['#3f5ba8', '#4a6fc4', '#4a6fc4', '#ffe6b0', '#ffe6b0', '#ff7a55', '#ff7a55', '#ff8f62', '#ffe6b0', '#ff6a4a', '#ff5a44', '#ff5a44'], rough=.4); tn('coral', ['#ff7a55', '#ff9a70', '#ff6a4a'], rough=.5); tn('lid', ['#1a2038', '#a9b4cc', '#e9eef8', '#ffffff']); tn('brow', ['#1f2a50', '#4a7fd0', '#c9f4ff'], glow=(0, .3)); tn('nv', ['#0e1530', '#1b2a58', '#5f8fd8', '#e4f8ff'], barbs=.35); tn('wh', ['#c9d8f4', '#ffffff', '#ffffff'], barbs=.25, under=.15); tn('ice', ['#4a86e0', '#b4ecff', '#ffffff'], glow=(.03, .35), rough=.3)
Z0 = .42; H = .78; hc = V(0, .845, Z0 + .055); K.H, K.hc, K.S, K.L = H, hc, .8, .25; h = K.h; K.nb = V(0, .62, Z0); K.nk = [K.nb, hc]; K.tail = [V(0, .30, Z0 - .24), V(0, .2, Z0 - .36)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .30, Z0)); B('spine', 'hips', V(0, .42, Z0)); B('chest', 'spine', V(0, .52, Z0)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.12, -.02)); B('jaw', 'head', h(0, -.06, .12)); B('tail0', 'hips', V(0, .28, Z0 - .20))
b.ell('hips', V(0, .34, Z0 - .02), [.215, .225, .215], .06); b.ell('chest', V(0, .515, Z0 + .065), [.215, .205, .205], .08); b.cap('neck', V(0, .60, Z0 + .02), h(0, -.04, -.01), .165, .17, .08); b.slab('tail0', V(0, .30, Z0 - .18), V(0, .20, Z0 - .34), .10, .08, V(0, 1, .4), .35, .05)
K.pair('w', 'chest', V(.18, .60, Z0)); b.slab('wR', V(.19, .58, Z0 - .01), V(.375, .26, Z0 - .05), .090, .040, unit(V(1, .4, .1)), .36, .04)
K.pair('ba', 'hips', V(.12, .20, Z0)); b.cap('baR', V(.11, .22, Z0), V(.145, .045, Z0 + .02), .050, .026, .02)
for a in (-.55, 0, .55): b.cap('baR', V(.145, .032, Z0 + .02), V(.155 + .13 * np.sin(a), .020, Z0 + .04 + .13 * np.cos(a)), .024, .015, .03)
e, cc = K._e, K._c; e('head', (0, .015, .0), (.232, .225, .235), .05); e('head', (.095, -.050, .080), (.125, .115, .125), .07); cc('head', (.050, .125, .150), (.180, .125, .075), .032, .026, .05)
orb(K, (.128, .055, .170), (.74, .04, .67), .0660, ['#3f7fe0', '#1c3c94', '#0f1c50', '#080d28'], pupil=.52, top=.56)
Beast.ball(K, h(0, -.045, .300), .2 * H, 'beak', 'head', mirror=False); (v, f, sx), *w_ = K.parts[-1]; q = (v - h(0, -.045, .300)) / (.2 * H); t = np.clip(q[:, 2] * .5 + .5, 0, 1); ry = np.interp(t, [0, .2, .45, .7, .9, 1], [1.05, 1.12, .98, .68, .34, .2]); rx = np.interp(t, [0, .3, .7, 1], [.62, .44, .24, .10]); n2 = np.hypot(q[:, 0], q[:, 1]) + 1e-6; s_ = np.sqrt(np.clip(1 - q[:, 2] ** 2, 0, 1)) + 1e-6; e_ = np.minimum(1, s_ * 2.2); q = np.stack([q[:, 0] / n2 * rx * e_, q[:, 1] / n2 * ry * e_ - .55 * smooth(.35, 1, t) ** 1.5, (t - .5) * 2.3], 1); K.parts[-1] = ((h(0, -.045, .300) + q * .2 * H, f, np.c_[2 * K.T('beak') + t * .999, sx[:, 1:]]), *w_)
for x, y, l in ((.150, .150, .30), (.165, .110, .24), (.140, .185, .22)): p = h(x, y, .06); K.hard2([p, p + V(.10, .05, -.12) * H * l * 3, p + V(.16, .20, -.26) * H * l * 3], [.020, .017, .001], 'brow', 'head', n=12, seg=7)
for i in range(19):      # each wing ends in quills of ice
    u = i / 18.; p = lerp(V(.215, .50, Z0 - .05), V(.375, .27, Z0 - .06), u); K.quill(p, unit(V(.35, -1., -.25) + V(.25, .1, 0) * u), V(1, .4, .1), lerp(.10, .17, u), .026, 'nv' if i % 3 else 'ice', 'wR', 'shard', bend=.06, camber=.3, m=6, nx=3)
def b_keep(P, N): q = (P - hc) / H; return (P[:, 1] > .13) & (np.linalg.norm((q - V(.128, .055, .17)) / V(.10, .10, .13), axis=1) > 1) & ~((q[:, 2] > .15) & (q[:, 0] < .10) & (q[:, 1] > -.30) & (q[:, 1] < .16)) & (P[:, 0] < .24)
def b_white(P): q = (P - hc) / H; f = np.linalg.norm((q - V(.10, .01, .16)) / V(.165, .175, .22), axis=1) < 1.; return f | ((P[:, 2] - Z0 + .02 - .35 * P[:, 0] > 0) & (P[:, 1] < .63) & (P[:, 0] < .185))
pelt(K, (0, .1, Z0 - .5), (.45, 1.1, Z0 + .5), b_keep, lambda P, N: np.tile(V(0, -1, -.35), (len(P), 1)) + (P[:, 1:2] > .74) * V(0, .5, -.9), lambda P, N: np.where(P[:, 1] > .70, .024, .052), lambda P, N: np.where(P[:, 1] > .70, .0095, .019), lambda P, N: np.select([P[:, 1] > .68, P[:, 1] > .42], ['head', 'chest'], 'hips'), lambda P, N: np.where(b_white(P), 'wh', 'nv'), lift=.07, width=.24, sag=.03)
for x, y, z, l, dx in ((.165, .655, -.03, .13, .8), (.200, .620, -.06, .10, 1.1), (.130, .675, -.07, .11, .4), (.215, .580, .02, .08, 1.3)): K.crystal(V(x, y, Z0 + z), V(dx, 1, -.3), l, .022, 'ice', 'chest', twist=x * 50)      # frost on both shoulders, like the knight's plates
# ================================================================ the shadow, risen: blue air with slow snow in it, bright at its outline
FC = CAM; rt = unit(np.cross(Y_, FC)); KN = lambda x, y, z=0.: V(0, 0, -.52) + rt * (x + .16) + Y_ * y + FC * z      # frame of the picture, a step behind the bird
def air(lo, hi, seed, fade=(.0, .0), mark=None, edge=(.0, .0)):
    """Blue air held in a shape: deep inside, one clean bright line where the form turns away and at the edge of each plate. mark(t, a): extra light, a = angle from the viewer."""
    def paint(t, x):
        a = np.abs(np.abs(x) * 2 - 0); a = np.minimum(a, 2 - a); rim = smooth(.70, .97, a); cl = nz(t, np.cos(x * PI) + x, 2.2, 1.8, seed, 3) - .5; g = np.random.default_rng(int(seed * 10)); sn = gaussian_filter((g.random(t.shape) > .9994).astype(float), (2.2, 2.2 * t.shape[1] / 512)); sn = np.clip(sn / (sn.max() + 1e-9) * 1.1, 0, 1); ln = np.maximum(bump(t - .985, .03) * edge[1], bump(t - .015, .03) * edge[0]); m = mark(t, x * PI) if mark else 0 * t; L_ = np.clip(np.maximum(np.maximum(rim * .9, ln), m), 0, 1); c = R3([lo, lo, hi], .30 + .55 * L_ + .28 * cl); c = mix(c, hexc('#ecfcff'), np.clip(.8 * sn + .65 * L_ ** 2, 0, 1)); al = np.clip(.60 + .36 * L_ + .22 * cl + .4 * sn, 0, .97) * smooth(0, max(fade[0], 1e-3), t) * smooth(0, max(fade[1], 1e-3), 1 - t); return c, al, c * (.08 + .40 * L_ + .3 * sn)[..., None]
    return paint
LO, HI = '#1c4cc4', '#a4e8ff'; TURN = -.55; SC = 2.85      # where the bird's front lies on a tube whose seam looks away from the viewer
FH = unit(FC * V(1, 0, 1)); O_ = V(0, 0, Z0) - FH * 1.30 + rt * .22; M = lambda p: O_ + (np.asarray(p, float) - V(0, 0, Z0)) * SC      # the small bird's frame, made giant
def scal(t, x, nr, nc): k = np.floor(t * nr); u = ((x * nc + .5 * (k % 2)) % 1 - .5) * 2; f = t * nr - k; return bump(f - .45 - .45 * (1 - u ** 2), .09)      # rows of round feathers, drawn as frost
front = lambda a, w: smooth(w, w * .75, np.abs(a - TURN))
S.tex('air', 1024, 768, air(LO, HI, 3.1, (0, .45), mark=lambda t, a: .42 * front(a, .95) * smooth(.24, .30, t) + .50 * scal(t, a / PI, 22, 13) + .6 * bump(np.abs(a - TURN) - .90, .035) * smooth(.24, .30, t)))
S.tex('helm', 768, 768, air(LO, HI, 5.7, mark=lambda t, a: np.maximum(.62 * smooth(1.05, .80, np.hypot((a - TURN) / 1.0, (t - .55) / .30)) * smooth(.02, .10, np.abs(a - TURN) - .10 * smooth(.6, .3, t)), .40 * scal(t, a / PI, 16, 11))))
S.tex('beak', 512, 384, air('#2f74e0', '#c4f2ff', 4.1, edge=(1, 0), mark=lambda t, a: .9 * np.maximum(np.maximum(bump(t - .26, .03), bump(t - .46, .03)), bump(t - .64, .03)) + .8 * bump(np.abs(a) - PI / 2, .05)))
def blade(t, x): ax = np.abs(x); L_ = np.maximum(smooth(.62, .95, ax), bump(x, .05)); fi = nz(t, x + .8 * t, 3., 30., 4.4, 2) - .5; c = R3(['#2a5fd8', '#4f9cf0', '#b4ecff', '#f2fdff'], .75 * t + .45 * L_ + .35 * fi); return c, np.clip(.80 + .2 * L_, 0, 1) * smooth(0, .08, t), c * (.08 + .38 * L_ * (.3 + t))[..., None]
S.tex('blade', 512, 96, blade)
B('veil0', 'root', M(V(0, .30, Z0))); B('veil1', 'veil0', M(V(0, .52, Z0))); B('veil2', 'veil1', M(V(0, .70, Z0))); B('veil3', 'veil1', M(V(.17, .60, Z0))); B('veil4', 'veil1', M(V(-.17, .60, Z0)))
Tm = lambda n_, P, r, bn, m=26, flat=1., up=FH: tube(K, n_, line(P, m), r, bn, n=33, up=up, flat=flat)
Tm('air', [M(V(0, .74, Z0 + .03)), M(V(0, .66, Z0 + .04)), M(V(0, .54, Z0 + .05)), M(V(0, .38, Z0 + .02)), M(V(0, .20, Z0 - .02)), M(V(0, .06, Z0)) + FH * .25, V(0, .06, Z0 - .30)], [.26, .44, .64, .68, .52, .28, .06], ['veil1', 'veil0'], 52)
Tm('helm', [M(h(0, .245, -.02)), M(h(0, .215, .0)), M(h(0, .10, .01)), M(h(0, -.06, .02)), M(h(0, -.20, .0)), M(h(0, -.30, -.02))], [.01, .27, .50, .53, .46, .30], ['veil2', 'veil2'], 34)
Tm('beak', [M(h(0, -.005, .16)), M(h(0, -.02, .26)), M(h(0, -.055, .38)), M(h(0, -.115, .49)), M(h(0, -.175, .54))], [.40, .42, .32, .17, .01], ['veil2', 'veil2'], 26, .46, Y_)
for sx in (1, -1):
    Beast.ball(K, M(h(.150 * sx, .055, .165)), .085, 'ice', 'veil2', mirror=False)      # its eye is a star of ice
    for k in range(4): a_ = M(h((.165 + .01 * k) * sx, .12 + .025 * k, .08)); S.ribbon('blade', line([a_, a_ + V(.20 * sx, .22 + .06 * k, -.30), a_ + V(.34 * sx, .30 + .16 * k, -.78 - .06 * k)], 12), unit(V(sx, .8, .3)), [.03, .07, .05, .001], 'veil2', n=3, cup=.2)
def wing(sx, bn, arm, d0, d1, l0, l1):
    '''A wing of blades: long hand feathers from the arm, two shorter rows laid over their roots.'''
    A_ = line([M(V(.15 * sx, .60, Z0)), *arm], 40); nrm = unit(np.cross(A_[-1] - A_[0], d1)); nrm = nrm * np.sign(nrm @ FC)
    for row, (n_, k_, w_) in enumerate(((13, 1., .105), (12, .56, .088), (11, .30, .072))):
        for i in range(n_):
            u = i / (n_ - 1.); p = A_[int(39 * (.10 + .90 * u))] + nrm * (.035 * row); d = unit(lerp(d1, d0, u ** 1.3)); L_ = lerp(l1, l0, np.sin(u * 1.45)) * k_; S.ribbon('blade', line([p, p + d * L_ * .5 + nrm * .03, p + d * L_ + V(0, -.05 * L_, 0)], 12), np.cross(d, nrm), [w_ * .55, w_, w_ * .92, w_ * .60, .001], bn, n=5, cup=.22)
    tube(K, 'beak', A_[::3], [.20, .15, .10, .03], [bn, bn], n=17, up=FC, flat=.7)
P3, P4 = M(V(.17, .60, Z0)), M(V(-.17, .60, Z0))
wing(1, 'veil3', [P3 + V(.45, .28, -.10), P3 + V(.85, .72, -.22)], V(.62, .80, -.15), V(.55, -.90, -.1), 1.15, .80)
wing(-1, 'veil4', [P4 + V(-.42, -.10, -.02), P4 + V(-.78, -.46, .0)], V(-.62, -.80, .05), V(-.10, -1., -.05), 1.05, .75)
for i in range(9): x = lerp(-.32, .32, i / 8.); p = M(V(x * .45, .24, Z0 - .20)); S.ribbon('blade', line([p, p + V(x * .5, -.25, -.35), p + V(x * 1.1, -.42, -.80)], 12), V(1, 0, 0), [.05, .09, .08, .001], 'veil0', n=3, cup=.2)
def white(A, N, q, P): f = smooth(1.08, .94, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.10, .01, .16)) / V(.165, .175, .22), axis=1)); by = smooth(-.10, .10, (A[:, 2] - Z0) + .02 - .35 * np.abs(A[:, 0])) * smooth(.66, .60, A[:, 1]) * smooth(.20, .17, np.abs(A[:, 0])); return np.maximum(f, by), '#fbfcff', .02
def feet(A, N, q, P): return smooth(.115, .095, A[:, 1]), '#ff7350', .03
K.coat('#141b30', '#1c2744', '#25365c', 'feather', .035, .5, tone=.08, gap=.2, marks=[white, feet])
K.pose = dict(head=[-.16, .10, .05], chest=[-.12, .06, 0], wR=[-.25, 0, 1.55], wL=[0, 0, -.40]); K.extra = dict(whole=True, lid='#dfe6f4')
from wonder import wonder
wonder(K, trace='frost', power=tuple(M(V(0, .55, Z0 + .1))), reach=.45)
from solid import solid; solid(K)
from fairykit import follow; follow(K)      # feathers, fur and scales bend with the skin
K.save(res=.0055, tris=26000)
