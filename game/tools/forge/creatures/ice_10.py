"""ICE 10. PUFFALIER, the Knight of the Sea Cliffs.
ONE IDEA: a bird as small as a boot, and the shadow it throws stands up behind it as a giant knight of blue air and slow snow.
Power: the shadow, it lifts its lance before the bird does, For the Burrow.
ANIMAL: puffin. Upright stout egg, big head, deep banded beak, coral feet.
MOTIF: the beak (bird's beak, the knight's visor, the lance tip). FLOW: up from the bird's feet into the helm.
COLOUR: navy and white bird, coral beak and feet; icy cyan knight.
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
orb(K, (.128, .055, .170), (.70, .04, .71), .0620, ['#bfe9ff', '#4a9ae0', '#1f3a80', '#0d1430'], pupil=.58, top=.52)
Beast.ball(K, h(0, -.045, .300), .2 * H, 'beak', 'head', mirror=False); (v, f, sx), *w_ = K.parts[-1]; q = (v - h(0, -.045, .300)) / (.2 * H); t = np.clip(q[:, 2] * .5 + .5, 0, 1); ry = np.interp(t, [0, .2, .45, .7, .9, 1], [1.05, 1.12, .98, .68, .34, .2]); rx = np.interp(t, [0, .3, .7, 1], [.62, .44, .24, .10]); n2 = np.hypot(q[:, 0], q[:, 1]) + 1e-6; s_ = np.sqrt(np.clip(1 - q[:, 2] ** 2, 0, 1)) + 1e-6; e_ = np.minimum(1, s_ * 2.2); q = np.stack([q[:, 0] / n2 * rx * e_, q[:, 1] / n2 * ry * e_ - .55 * smooth(.35, 1, t) ** 1.5, (t - .5) * 2.3], 1); K.parts[-1] = ((h(0, -.045, .300) + q * .2 * H, f, np.c_[2 * K.T('beak') + t * .999, sx[:, 1:]]), *w_)
for x, y, l in ((.150, .150, .30), (.165, .110, .24), (.140, .185, .22)): p = h(x, y, .06); K.hard2([p, p + V(.10, .05, -.12) * H * l * 3, p + V(.16, .20, -.26) * H * l * 3], [.020, .017, .001], 'brow', 'head', n=12, seg=7)
for i in range(19):      # each wing ends in quills of ice
    u = i / 18.; p = lerp(V(.215, .50, Z0 - .05), V(.375, .27, Z0 - .06), u); K.quill(p, unit(V(.35, -1., -.25) + V(.25, .1, 0) * u), V(1, .4, .1), lerp(.10, .17, u), .026, 'nv' if i % 3 else 'ice', 'wR', 'shard', bend=.06, camber=.3, m=6, nx=3)
def b_keep(P, N): q = (P - hc) / H; return (P[:, 1] > .13) & (np.linalg.norm((q - V(.128, .055, .17)) / V(.10, .10, .13), axis=1) > 1) & ~((q[:, 2] > .15) & (q[:, 0] < .10) & (q[:, 1] > -.30) & (q[:, 1] < .16)) & (P[:, 0] < .24)
def b_white(P): q = (P - hc) / H; f = np.linalg.norm((q - V(.10, .01, .16)) / V(.165, .175, .22), axis=1) < 1.; return f | ((P[:, 2] - Z0 + .02 - .35 * P[:, 0] > 0) & (P[:, 1] < .63) & (P[:, 0] < .185))
pelt(K, (0, .1, Z0 - .5), (.45, 1.1, Z0 + .5), b_keep, lambda P, N: np.tile(V(0, -1, -.35), (len(P), 1)) + (P[:, 1:2] > .74) * V(0, .5, -.9), lambda P, N: np.where(P[:, 1] > .68, .040, .058), lambda P, N: np.where(P[:, 1] > .68, .0155, .021), lambda P, N: np.select([P[:, 1] > .68, P[:, 1] > .42], ['head', 'chest'], 'hips'), lambda P, N: np.where(b_white(P), 'wh', 'nv'), lift=.14, width=.23, sag=.03)
for x, y, z, l, dx in ((.165, .655, -.03, .13, .8), (.200, .620, -.06, .10, 1.1), (.130, .675, -.07, .11, .4), (.215, .580, .02, .08, 1.3)): K.crystal(V(x, y, Z0 + z), V(dx, 1, -.3), l, .022, 'ice', 'chest', twist=x * 50)      # frost on both shoulders, like the knight's plates
# ================================================================ the shadow, risen: blue air with slow snow in it, bright at its outline
FC = CAM; rt = unit(np.cross(Y_, FC)); KN = lambda x, y, z=0.: V(0, 0, -.52) + rt * (x + .16) + Y_ * y + FC * z      # frame of the picture, a step behind the bird
def air(lo, hi, seed, fade=(.0, .0), mark=None, edge=(.0, .0)):
    """Blue air held in a shape: deep inside, one clean bright line where the form turns away and at the edge of each plate. mark(t, a): extra light, a = angle from the viewer."""
    def paint(t, x):
        a = np.abs(np.abs(x) * 2 - 0); a = np.minimum(a, 2 - a); rim = smooth(.70, .97, a); cl = nz(t, np.cos(x * PI) + x, 2.2, 1.8, seed, 3) - .5; g = np.random.default_rng(int(seed * 10)); sn = gaussian_filter((g.random(t.shape) > .9994).astype(float), (2.2, 2.2 * t.shape[1] / 512)); sn = np.clip(sn / (sn.max() + 1e-9) * 1.8, 0, 1); ln = np.maximum(bump(t - .985, .03) * edge[1], bump(t - .015, .03) * edge[0]); m = mark(t, x * PI) if mark else 0 * t; L_ = np.clip(np.maximum(np.maximum(rim * .9, ln), m), 0, 1); c = R3([lo, lo, hi], .30 + .55 * L_ + .28 * cl); c = mix(c, hexc('#ecfcff'), np.clip(.8 * sn + .65 * L_ ** 2, 0, 1)); al = np.clip(.60 + .36 * L_ + .22 * cl + .4 * sn, 0, .97) * smooth(0, max(fade[0], 1e-3), t) * smooth(0, max(fade[1], 1e-3), 1 - t); return c, al, c * (.08 + .40 * L_ + .3 * sn)[..., None]
    return paint
LO, HI = '#1c4cc4', '#a4e8ff'; TURN = -.55      # the knight looks to the left of the picture
slit = lambda t, a: smooth(.030, .016, np.abs(t - .47 - .03 * np.cos((a - TURN) * 2))) * smooth(1.15, 1.0, np.abs(a - TURN)) * 1. + .55 * bump(a - TURN, .035) * smooth(.52, .56, t) + .55 * bump(t - .60, .012) * smooth(1.3, 1.1, np.abs(a - TURN))
S.tex('helm', 768, 768, air(LO, HI, 5.7, edge=(0, 1), mark=slit)); S.tex('plate', 384, 512, air('#2458d0', HI, 4.1, edge=(.5, 1))); S.tex('limb', 512, 384, air(LO, HI, 3.3, edge=(1, 1), mark=lambda t, a: .7 * bump(t - .5, .02)))
S.tex('air', 1024, 768, air(LO, HI, 3.1, (0, .42), mark=lambda t, a: .75 * bump(a, .030) * smooth(.62, .5, t) + .8 * bump(t - .56, .010) + .8 * bump(t - .62, .010) + .5 * bump(t - .30 - .06 * np.cos(a * 2), .010))); S.tex('lance', 1024, 128, air('#5fb4f4', '#eafcff', 8.3))
B('veil0', 'root', KN(0, .9)); B('veil1', 'veil0', KN(0, 1.7)); B('veil2', 'veil1', KN(0, 2.35)); B('veil3', 'veil1', KN(.55, 2.1)); B('veil4', 'veil1', KN(-.55, 2.1))
T = lambda n_, P, r, bn, m=26, flat=1.: tube(K, n_, line([KN(*p) for p in P], m), r, bn if isinstance(bn, list) else [bn, bn], n=33, up=FC, flat=flat)
T('air', [(0, 2.24), (0, 2.16), (0, 1.98), (0, 1.66), (0, 1.38), (0, 1.12), (-.03, .80), (-.10, .45, .25), (-.16, .10, .55)], [.16, .34, .46, .42, .30, .38, .34, .22, .08], ['veil1', 'veil0'], 48, 1.30)
T('helm', [(0, 3.02), (0, 2.96), (0, 2.80), (0, 2.58), (0, 2.38), (0, 2.22)], [.01, .15, .26, .29, .26, .20], 'veil2', 30, 1.0)
T('plate', [(-.14, 2.66, .20), (-.30, 2.60, .30), (-.46, 2.48, .38), (-.56, 2.32, .42)], [.19, .17, .10, .006], 'veil2', 18, .60)      # the visor runs forward into the beak of the bird
for k in range(9): S.ribbon('cape', line([KN(-.16 + .045 * k, 2.94 + .03 * np.sin(k), .0), KN(-.06 + .09 * k, 3.30 - .035 * k, -.04), KN(.36 + .09 * k, 3.32 - .09 * k, -.08), KN(.84 + .05 * k, 2.98 - .14 * k, -.12)], 16), Y_, [.03, .08, .10, .06], 'veil2', n=4, cup=.2, wave=.1, ph=k)      # brow feathers of the bird, grown to a plume
for s_, bn in ((1, 'veil3'), (-1, 'veil4')):
    for k in range(3): x0 = .50 + .13 * k; T('plate', [((x0 - .16) * s_, 2.40 - .15 * k), ((x0 + .04) * s_, 2.36 - .16 * k), ((x0 + .20) * s_, 2.20 - .18 * k), ((x0 + .27) * s_, 2.00 - .19 * k)], [.06, .24 - .02 * k, .27 - .02 * k, .25 - .02 * k], bn, 14)
T('limb', [(.80, 1.98, .02), (.98, 1.72, .06), (1.02, 1.52, .14)], [.14, .16, .13], 'veil3', 14); T('limb', [(1.02, 1.54, .14), (.86, 1.38, .34), (.62, 1.34, .46)], [.14, .15, .11], 'veil3', 14)
T('limb', [(-.80, 1.98, .02), (-1.00, 1.74, .10), (-1.06, 1.52, .20)], [.14, .16, .13], 'veil4', 14); T('limb', [(-1.06, 1.54, .20), (-1.12, 1.30, .36), (-1.06, 1.06, .48)], [.14, .15, .10], 'veil4', 14)
T('lance', [(1.45, 1.52, .40), (.80, 1.37, .46), (.42, 1.29, .50), (.30, 1.265, .51), (.10, 1.22, .52), (-.70, 1.05, .58), (-1.75, .82, .66)], [.022, .034, .040, .150, .085, .055, .001], 'veil3', 60)
S.tex('cape', 1024, 384, torn(['#d9f6ff', '#8fd0fb', '#3f7fe0', '#2a4fc0'], 6.1, .62, .10, lit='#eafcff'), blend=False)
for i in range(15): x = lerp(-.60, .60, i / 14.); C = line([KN(x * 1.2, 2.26, -.22), KN(x * 1.45 + .10, 1.85, -.40), KN(x * 1.5 + .32, 1.40, -.42), KN(x * 1.7 + .62 + .1 * np.sin(i * 2.), .55 + .16 * np.sin(i * 1.7), -.46)], 16); S.ribbon('cape', C, rt, [.07, .15, .20, .17], 'veil1', n=5, cup=.15, wave=.10, ph=i)
def white(A, N, q, P): f = smooth(1.08, .94, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.10, .01, .16)) / V(.165, .175, .22), axis=1)); by = smooth(-.10, .10, (A[:, 2] - Z0) + .02 - .35 * np.abs(A[:, 0])) * smooth(.66, .60, A[:, 1]) * smooth(.20, .17, np.abs(A[:, 0])); return np.maximum(f, by), '#fbfcff', .02
def feet(A, N, q, P): return smooth(.115, .095, A[:, 1]), '#ff7350', .03
K.coat('#141b30', '#1c2744', '#25365c', 'feather', .035, .5, tone=.08, gap=.2, marks=[white, feet])
K.pose = dict(head=[-.16, .10, .05], chest=[-.12, .06, 0], wR=[-.25, 0, 1.55], wL=[0, 0, -.40]); K.extra = dict(whole=True, lid='#dfe6f4')
from wonder import wonder
wonder(K, trace='frost', power=tuple(KN(0, 1.85)), reach=.45)
K.save(res=.0055, tris=26000)
