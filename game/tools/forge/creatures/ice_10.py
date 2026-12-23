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
tn('beak', ['#3f5ba8', '#4a6fc4', '#4a6fc4', '#ffe6b0', '#ffe6b0', '#ff7a55', '#ff7a55', '#ff8f62', '#ffe6b0', '#ff6a4a', '#ff5a44', '#ff5a44'], rough=.4); tn('coral', ['#ff7a55', '#ff9a70', '#ff6a4a'], rough=.5); tn('lid', ['#1a2038', '#a9b4cc', '#e9eef8', '#ffffff']); tn('brow', ['#1f2a50', '#4a7fd0', '#c9f4ff'], glow=(0, .3)); tn('nv', ['#101728', '#1f2c50', '#3a5488'], barbs=.3)
Z0 = .42; H = .78; hc = V(0, .845, Z0 + .055); K.H, K.hc, K.S, K.L = H, hc, .8, .25; h = K.h; K.nb = V(0, .62, Z0); K.nk = [K.nb, hc]; K.tail = [V(0, .30, Z0 - .24), V(0, .2, Z0 - .36)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .30, Z0)); B('spine', 'hips', V(0, .42, Z0)); B('chest', 'spine', V(0, .52, Z0)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.12, -.02)); B('jaw', 'head', h(0, -.06, .12)); B('tail0', 'hips', V(0, .28, Z0 - .20))
b.ell('hips', V(0, .34, Z0 - .02), [.215, .225, .215], .06); b.ell('chest', V(0, .50, Z0 + .03), [.205, .205, .195], .08); b.cap('neck', V(0, .60, Z0 + .02), h(0, -.04, -.01), .165, .17, .08); b.slab('tail0', V(0, .30, Z0 - .18), V(0, .20, Z0 - .34), .10, .08, V(0, 1, .4), .35, .05)
K.pair('w', 'chest', V(.18, .60, Z0)); b.slab('wR', V(.19, .58, Z0 - .01), V(.335, .33, Z0 - .05), .085, .045, unit(V(1, .4, .1)), .36, .04)
K.pair('ba', 'hips', V(.10, .20, Z0)); b.cap('baR', V(.10, .22, Z0), V(.105, .045, Z0 + .02), .050, .026, .02)
for a in (-.55, 0, .55): b.cap('baR', V(.105, .032, Z0 + .02), V(.105 + .13 * np.sin(a), .020, Z0 + .04 + .13 * np.cos(a)), .024, .015, .03)
e, cc = K._e, K._c; e('head', (0, .015, .0), (.232, .225, .235), .05); e('head', (.095, -.050, .080), (.125, .115, .125), .07); cc('head', (.050, .125, .150), (.180, .125, .075), .032, .026, .05)
orb(K, (.128, .055, .170), (.70, .04, .71), .0620, ['#bfe9ff', '#4a9ae0', '#1f3a80', '#0d1430'], pupil=.58, top=.52)
Beast.ball(K, h(0, -.045, .300), .2 * H, 'beak', 'head', mirror=False); (v, f, sx), *w_ = K.parts[-1]; q = (v - h(0, -.045, .300)) / (.2 * H); t = np.clip(q[:, 2] * .5 + .5, 0, 1); ry = np.interp(t, [0, .2, .45, .7, .9, 1], [1.05, 1.12, .98, .68, .34, .2]); rx = np.interp(t, [0, .3, .7, 1], [.62, .44, .24, .10]); n2 = np.hypot(q[:, 0], q[:, 1]) + 1e-6; s_ = np.sqrt(np.clip(1 - q[:, 2] ** 2, 0, 1)) + 1e-6; e_ = np.minimum(1, s_ * 2.2); q = np.stack([q[:, 0] / n2 * rx * e_, q[:, 1] / n2 * ry * e_ - .55 * smooth(.35, 1, t) ** 1.5, (t - .5) * 2.3], 1); K.parts[-1] = ((h(0, -.045, .300) + q * .2 * H, f, np.c_[2 * K.T('beak') + t * .999, sx[:, 1:]]), *w_)
for x, y, l in ((.150, .150, .30), (.165, .110, .24), (.140, .185, .22)): p = h(x, y, .06); K.hard2([p, p + V(.10, .05, -.12) * H * l * 3, p + V(.16, .20, -.26) * H * l * 3], [.020, .017, .001], 'brow', 'head', n=12, seg=7)
# ================================================================ the shadow, risen: blue air with slow snow in it, bright at its outline
FC = CAM; rt = unit(np.cross(Y_, FC)); KN = lambda x, y, z=0.: V(0, 0, -.52) + rt * (x + .16) + Y_ * y + FC * z      # frame of the picture, a step behind the bird
def air(lo, hi, seed, fade=(.0, .0)):
    def paint(t, x):
        ax = np.abs(x) * 2; ax = np.minimum(ax, 2 - ax); rim = smooth(.42, .98, ax); cl = nz(t, np.cos(x * PI) + x, 2.6, 2.2, seed, 4) - .5; g = np.random.default_rng(int(seed * 10)); sn = gaussian_filter((g.random(t.shape) > .9985).astype(float), (1.6, 1.6 * t.shape[1] / 512)); sn = np.clip(sn / (sn.max() + 1e-9) * 2.2, 0, 1); c = R3([hi, lo, hi], .5 + .55 * (rim - .1) + .35 * cl); c = mix(c, V(1, 1, 1), np.clip(sn + .25 * rim, 0, 1)); al = np.clip(.50 + .42 * rim + .35 * cl + .8 * sn, 0, .92) * smooth(0, max(fade[0], 1e-3), t) * smooth(0, max(fade[1], 1e-3), 1 - t); return c, al, c * (.08 + .34 * rim + .4 * sn)[..., None]
    return paint
S.tex('air', 768, 512, air('#1f4fc0', '#9fe4ff', 3.1, (.30, .02))); S.tex('air2', 512, 512, air('#2f6fd8', '#aeeaff', 5.7)); S.tex('lance', 768, 128, air('#7fd0ff', '#eafcff', 8.3, (.25, 0)))
B('veil0', 'root', KN(0, .9)); B('veil1', 'veil0', KN(0, 1.7)); B('veil2', 'veil1', KN(0, 2.35)); B('veil3', 'veil1', KN(.55, 2.1)); B('veil4', 'veil1', KN(-.55, 2.1))
T = lambda n_, P, r, bn, m=26, flat=1.: tube(K, n_, line([KN(*p) for p in P], m), r, bn if isinstance(bn, list) else [bn, bn], n=33, up=FC, flat=flat)
T('air', [(-.15, .10, .75), (-.08, .55, .35), (0, 1.05, .0), (0, 1.55, 0), (0, 2.02, 0), (0, 2.26, 0)], [.10, .22, .34, .34, .50, .52, .20], ['veil0', 'veil1'], 40, 1.28)
T('air2', [(0, 2.20), (0, 2.42), (0, 2.66), (.02, 2.86), (.06, 2.98)], [.22, .29, .31, .22, .01], 'veil2')
T('air2', [(-.04, 2.62, .10), (-.26, 2.58, .26), (-.44, 2.44, .36), (-.54, 2.26, .40)], [.27, .22, .13, .004], 'veil2', 20, .55)
for k in range(5): S.ribbon('cape', line([KN(-.10 + .06 * k, 2.90, .0), KN(.14 + .09 * k, 3.16 - .05 * k, -.04), KN(.46 + .10 * k, 3.10 - .13 * k, -.08), KN(.80 + .06 * k, 2.86 - .16 * k, -.12)], 14), Y_, [.03, .08, .09, .06], 'veil2', n=4, cup=.2, wave=.1, ph=k)      # brow feathers of the bird, grown to a plume
for s_, bn in ((1, 'veil3'), (-1, 'veil4')): T('air2', [(.26 * s_, 2.30), (.52 * s_, 2.30), (.80 * s_, 2.08), (.88 * s_, 1.86)], [.05, .27, .26, .05], bn, 20); T('air2', [(.52 * s_, 2.02), (.70 * s_, 1.98), (.90 * s_, 1.80), (.95 * s_, 1.64)], [.05, .20, .20, .04], bn, 18)
T('air2', [(.60, 2.04, .02), (.86, 1.78, .16), (.98, 1.72, .22), (1.02, 1.96, .30), (1.00, 2.14, .32)], [.14, .17, .15, .14, .10], 'veil3', 24)
T('air2', [(-.60, 2.02, .02), (-.80, 1.70, .10), (-.72, 1.42, .28), (-.50, 1.36, .36)], [.14, .17, .15, .10], 'veil4', 24)
T('lance', [(.86, 1.10, .26), (.97, 1.80, .32), (1.10, 2.60, .36), (1.27, 3.62, .40)], [.030, .045, .12, .060, .001], 'veil3', 40)
S.tex('cape', 1024, 384, torn(['#d9f6ff', '#8fd0fb', '#3f7fe0', '#2a4fc0'], 6.1, .62, .10, lit='#eafcff'), blend=False)
for i in range(15): x = lerp(-.60, .60, i / 14.); C = line([KN(x, 2.20, -.12), KN(x * 1.25 + .10, 1.85, -.34), KN(x * 1.5 + .32, 1.40, -.42), KN(x * 1.7 + .62 + .1 * np.sin(i * 2.), .55 + .16 * np.sin(i * 1.7), -.46)], 16); S.ribbon('cape', C, rt, [.08, .14, .17, .15], 'veil1', n=5, cup=.15, wave=.10, ph=i)
def white(A, N, q, P): f = smooth(1.08, .94, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.10, .01, .16)) / V(.165, .175, .22), axis=1)); by = smooth(-.10, .10, (A[:, 2] - Z0) + .02 - .35 * np.abs(A[:, 0])) * smooth(.66, .60, A[:, 1]) * smooth(.20, .17, np.abs(A[:, 0])); return np.maximum(f, by), '#fbfcff', .02
def feet(A, N, q, P): return smooth(.115, .095, A[:, 1]), '#ff7350', .03
K.coat('#141b30', '#1c2744', '#25365c', 'feather', .035, .5, tone=.08, gap=.2, marks=[white, feet])
K.pose = dict(head=[-.10, .12, .03], chest=[-.06, 0, 0], wR=[0, 0, .22], wL=[0, 0, -.22]); K.extra = dict(whole=True, lid='#dfe6f4')
from wonder import wonder
wonder(K, trace='frost', power=tuple(KN(0, 2.0)), reach=.45)
K.save(res=.0055, tris=26000)
