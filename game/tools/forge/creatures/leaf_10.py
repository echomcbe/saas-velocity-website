"""LEAF 10. QUERCURL, the planter of oaks.

One idea: the acorns it forgot have all come up, on its own tail. A tiny quick squirrel, and behind it a rolling oak wood, bigger than its owner, that it has to carry.
Power: the first acorn, held in its paws, it splits with light and an oak shoots out of it at once; the same light stands between all the trunks of the tail, Every One I Ever Hid
Real animal, still readable: a squirrel, by the tufted ears, the haunch, the little hands and above all the tail. The tail is no fur: russet hair becomes acorn scale, scale becomes bark, bark becomes a hillside with trunks, sunlight and crowns, and it rolls up into a fern.
What cannot be: a wood that grows outward all round a curl: autumn at the root of the tail, spring at the tip.
Ring: the fern that rolls round into a spiral, with an acorn in the setting.
Motif: the roll. Big: the tail. Medium: haunch, cheeks, acorn cap. Small: scales in rows.
Colour: russet and plum body, fern green and gold wood. The light: gold between the trunks.
Differs from the others of the class: leaf_01 IS trees with antlers, leaf_02 carries a flat meadow, leaf_07 has one tree in a lantern; here a whole forest rolls."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leaf_a_kit import *
from fairykit import borrow
borrow(globals(), 'sky_02', 'PROF', 'along', 'Plume')
GLOW = '#ffcf5a'
class Sq(Leafy, Plume): hugs = []; _eyes = Beast._eyes          # painted eyes, not the eyeball of Plume
K = Sq('leaf_10'); b = K.b; B = b.bone; X_ = V(1, 0, 0); rr = np.random.default_rng(10)
# ---- colours
scalep = lambda c_: veined(c_, 4, .14, rim=c_, rimw=.16, amt=.35)
K.paint('scale', ['#5a1f22', '#a8402a', '#e07a3a'], scalep('#ffc27a'), rough=.7); K.paint('cup', ['#3a1a20', '#7a4426', '#c98a4a'], scalep('#f4d9a6'), rough=.75)
K.paint('bark', ['#3a1a26', '#6a3426', '#8a5a2e'], lambda P, N, t, x, c, e: (c * (1 - .30 * smooth(.45, .62, noise3(P * V(1, .5, 1), 46., 2)))[:, None], -.001 * noise3(P, 46., 2), e), rough=.85)
CR = [('#5a1a2a', ['#a8321e', '#e8622a', '#ffb04a']), ('#6a2a1a', ['#c8501e', '#f0922a', '#ffd86a']), ('#3a4a1a', ['#8a9a2a', '#d0c83a', '#fff08a']), ('#1a4a2a', ['#3a8a34', '#86c83c', '#e6f28a']), ('#164a3a', ['#2a8a4a', '#66c05a', '#d7f29a'])]
for i, (d_, l_) in enumerate(CR): K.paint(f'cr{i}', [d_, d_, l_[0]], lambda P, N, t, x, c, e: (c * (.55 + .75 * noise3(P, 40., 2))[:, None], 0 * t, e), rough=.9); K.paint(f'lf{i}', l_, veined('#fff6c0', 5, .13, amt=.35), rough=.62)
K.paint('fern', ['#2a7a3a', '#6ab83a', '#d7e86a'], glow=(0., .1), rough=.6); K.paint('marble', ['#f0b8b4', '#ffd8d0', '#e88a98'], lambda P, N, t, x, c, e: (mix(c, hexc('#b8607a'), smooth(.030, .008, np.abs(noise3(P, 9., 3) - .5)) * .7), 0 * t, e), rough=.4)
K.paint('cream', ['#d88a5a', '#fbe0b0', '#fff6de'], veined('#fffaf0', 5, .12, amt=.35), rough=.75); K.paint('ruffl', ['#6a1f34', '#c84a28', '#ffb05a'], veined('#ffe0a0', 5, .12, amt=.35), rough=.7); K.paint('gold', ['#c8742a', '#ffc85a', '#fff0b0'], glow=(0., .12), rough=.35); K.paint('nut', ['#8a2a14', '#d8641a', '#ff9a24', '#ffd860'], glow=(.05, .28), rough=.38); K.paint('lamp', ['#ffd45a', '#fff6c8', '#ffe07a'], glow=.95, rough=.5)
K.paint('claw', ['#4a1a2a', '#2a1020'], rough=.5); K.pal('ruff', ['#8a2a2a', '#d8622e', '#ffb86a']); K.pal('white', ['#f0b070', '#fbe0b0', '#fff4dc']); K.pal('eart', ['#6a1f34', '#c8462a', '#ffa04a']); K.paint('sap', ['#2a8a3a', '#9ad84a', '#f0ff9a'], veined('#fffbd0', 5, .14, amt=.6, glow=.4), glow=(.1, .35), rough=.55); K.paint('stem', ['#8a5a2e', '#8ac83a', '#e6ff8a'], glow=(.1, .4))
# ---- the squirrel: sits up in the middle of a dash, one second of dead stop
H = .66; hc = V(0, .800, .235); K.H, K.hc, K.S, K.L = H, hc, .5, .3; M = lambda x, y, z: hc + V(x, y, z)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .24, -.06]); B('spine', 'hips', [0, .36, .0]); B('chest', 'spine', [0, .50, .07]); B('neck', 'chest', [0, .62, .13]); B('head', 'neck', M(0, -.09, -.05)); B('jaw', 'head', M(0, -.07, .02)); K.nk, K.nb = [V(0, .62, .13), hc], V(0, .62, .13)
b.ell('hips', [0, .235, -.075], [.150, .165, .165], .08, rot(-15)); b.ell('spine', [0, .37, .0], [.128, .165, .130], .10, rot(14)); b.ell('chest', [0, .52, .075], [.124, .130, .118], .09, rot(14)); b.cap('neck', [0, .58, .10], M(0, -.05, -.03), .098, .100, .08)
K.bleg = [V(.110, .24, -.05), V(.165, .22, .13), V(.150, .075, -.10), V(.158, .045, .10)]
for q, p in zip(('ba', 'bb', 'bc'), K.bleg): K.pair(q, {'ba': 'hips', 'bb': 'ba', 'bc': 'bb'}[q], p)
b.ell('baR', [.128, .235, .025], [.080, .150, .165], .05, rot(-28, 6, 0)); b.cap('bbR', [.165, .20, .125], [.152, .085, -.085], .052, .032, .04); b.cap('bcR', [.152, .055, -.095], [.160, .036, .120], .032, .036, .03)
for i, a in enumerate((-.32, -.10, .12, .34)): p = V(.160 + a * .11, .030, .125 + .02 * (1 - abs(a) * 3)); d = V(np.sin(a), 0, np.cos(a)); b.cap('bcR', p, p + d * .055 + V(0, .004, 0), .0195, .0150, .010); K.claws.append(('bcR', p + d * .062, d, .55))
AR = [V(.098, .545, .100), V(.178, .430, .130), V(.095, .452, .245)]          # small quick hands before the breast
K.limb('f', 'chest', AR, [.056, .040, .026], None, bulge=(1.2, 1.2), k=.04); hd = AR[2]
b.ell('fbR', hd + V(-.012, .004, .020), [.028, .022, .034], .015)
for i in range(4): p = hd + V(-.020, .012 - .013 * i, .040); d = unit(V(-.70, .10 - .22 * i, .55)); b.cap('fbR', p, p + d * .034, .0100, .0088, .006); b.cap('fbR', p + d * .034, p + d * .034 + unit(d + V(-.5, 0, -.5)) * .022, .0088, .0065, .004)
mouth_ = K.mouth
def small(y=-.10, z0=.12, z1=.45, open_=.0080, *q, **k):
    """A squirrel's muzzle: two whisker pads split under the nose, a tiny mouth tucked in below them, a small chin."""
    z = K.nz; K._e('head', (.030, -.054, z - .030), (.037, .034, .046), .012); K._e('jaw', (0, -.122, z - .085), (.036, .026, .050), .020); mouth_(-.093, z - .075, z1, .0026, .046); b.cut('head', K.h(0, -.056, z + .012), V(.0042, .034, .026) * H, .006 * H)
K.mouth = small
K.rodent(ml=.55, cheek=1.22, mw=1.0); K.ear((.115, .16, -.05), (.205, .50, -.10), .098, face=(.45, .05, 1.), flat=.40, mid=.05)
import hero
from hero import eye_paint
from eyes import alive
EY = [(-1.02, .02), (-.80, .46), (-.24, .70), (.42, .76), (.96, .50), (1.00, -.12), (.60, -.62), (-.04, -.78), (-.70, -.54)]
K.decal((.118, .050, .165), (.78, .06, .62), .092, EY, 6, .008, dict(iris=(-.02, -.02, .90), edge=.045))
def eyefn(x, y, shape, **k):
    """The year rings of a young oak round a dark heart."""
    c, e = eye_paint(x, y, shape, top='#ffb52e', low='#ffb52e', slit=.01, tall=.01, iris=k['iris'], edge=k['edge'], glow=.0, spark=0., lash='#2a0a18'); ix, iy, ir = k['iris']; r = np.hypot(x - ix, y - iy) / ir; an = np.arctan2(y - iy, x - ix)
    st = (noise3(np.stack([np.cos(an) * 5, np.sin(an) * 5, r], 2).reshape(-1, 3), 3., 3) - .5).reshape(x.shape); rings = .5 + .5 * np.cos(r * 34 + 5 * st); I = ramp(['#f6e07a', '#c7d84a', '#6a8a26', '#4a4a1a', '#1c0a14'], np.clip((r.ravel() - .46) / .50 + .15 * st.ravel(), 0, 1)).reshape(*x.shape, 3) * (1 - .22 * rings)[..., None]
    I = mix(I, hexc('#1a0a14'), smooth(.52, .47, r)); I = mix(I, hexc('#2a0a18'), smooth(.96, 1.04, r)); m = smooth(.0, -.10, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); c[..., :3] = mix(c[..., :3], I, m); e = I * (m * .22 * smooth(.5, .6, r) * smooth(1., .8, r) * smooth(.3, -.6, y))[..., None]
    return alive(c, e, x, y, iris=k['iris'], pupil=(.49, .49), calm=.35, edge=k['edge'], glow=.6)
hero.eye_paint = eyefn
# ---- the tail: up behind the back, over, and rolled in like a fern
S_ = V(0, 1.13, -.70); NT = 160; PH = np.linspace(-58, -700, NT); RR = pch([-700, -630, -540, -450, -360, -270, -180, -130, -90, -58], [.075, .105, .165, .245, .400, .600, .690, .740, .860, 1.02])(PH); TP = S_ + np.c_[np.zeros(NT), RR * np.sin(rad(PH)), RR * np.cos(rad(PH))]; TT = unit3(np.gradient(TP, axis=0)); TO = unit3(np.cross(TT, X_)); TO = np.where(((TP - S_) * TO).sum(1)[:, None] > 0, TO, -TO)
TR = np.interp(PH, [-700, -540, -450, -360, -270, -180, -130, -90, -58], [.022, .034, .046, .072, .118, .155, .165, .165, .130]); NB = 8; at = lambda ph: int(np.argmin(np.abs(PH - ph))); BN = [f'tail{i}' for i in range(NB)]; BA = [-58, -120, -170, -220, -270, -320, -390, -500]
for i in range(NB): B(BN[i], 'hips' if i == 0 else BN[i - 1], TP[at(BA[i])])
tb = lambda ph: BN[max(0, sum(ph <= a for a in BA) - 1)]
b.cap('hips', [0, .23, -.12], TP[0], .115, TR[0], .10); J_ = list(range(0, NT, 3)) + [NT - 1]
for i, j in zip(J_[:-1], J_[1:]): b.slab(tb(PH[i]), TP[i], TP[j], TR[i], TR[j], V(1, 0, 0), 1.25, .030) if PH[i] > -330 else b.cap(tb(PH[i]), TP[i], TP[j], TR[i], TR[j], .004)
K.tail = [TP[0], TP[20]]; K.freeze()
# ---- acorn scales: rows from the nape over the back into the tail
BL = catmull([V(0, .66, .06), V(0, .52, .04), V(0, .36, -.03), V(0, .25, -.13), TP[0], TP[at(-90)], TP[at(-130)], TP[at(-160)]], 120)
for i in range(46):
    q = i / 45; k = int(q * 119); o = BL[k]; T_ = -unit(BL[min(119, k + 1)] - BL[max(0, k - 1)]); u_ = unit(np.cross(T_, X_)); u_ = u_ if u_ @ V(0, .2, -1) > 0 else -u_; amax = np.interp(q, [0, .3, .45, .6, 1], [1.0, 1.15, 1.7, 3.2, 3.2]); m_ = 5 if amax < 2 else 9
    for j in range(m_ + 1):
        a = amax * (j + .5 * (i % 2)) / m_
        if a > min(amax, PI) + .01: continue
        mid = np.sin(a) < .03; p, n = K.hit(o, u_ * np.cos(a) + X_ * np.sin(a), .4); p[0] *= not mid; sz = np.interp(q, [0, .4, 1], [.8, 1.05, 1.25]); K.hug(p, -T_ + X_ * rr.normal(0, .10) * (not mid), n, .118 * sz * rr.uniform(.85, 1.25), .036 * sz, 'cup' if rr.random() < smooth(.55, .92, q) else 'scale', 'chest' if q < .15 else 'spine' if q < .3 else 'hips' if q < .45 else 'tail0' if q < .8 else 'tail1', 'petal', .004, rr.uniform(.010, .030) * sz, .24, mirror=not mid, m=7, nx=3)
for r_ in range(6):          # a bib of cream leaves, small at the throat
    for i in range(4):
        a = (i + .5 * (r_ % 2)) * .34; o = lerp(V(0, .640, .13), V(0, .39, .03), r_ / 5); p, n = K.hit(o, V(np.sin(a), -.08, np.cos(a)), .4); mid = a < .01; p[0] *= not mid
        if p[0] > .062: continue
        K.hug(p, V(n[0] * .3, -1, .1), n, rr.uniform(.066, .088), .021, 'cream', 'chest' if r_ < 4 else 'spine', 'drop', .003, rr.uniform(.006, .012), .20, mirror=not mid, m=7, nx=3)
def sleeve(P_, bones, n_, r0, sz, a0, a1, k_, far=.5):          # the same leaf scales run down the limbs, smaller towards the paws
    C = catmull([V(*q) for q in P_], 60); T = unit3(np.gradient(C, axis=0))
    for i in range(n_):
        q = lerp(r0[0], r0[1], i / (n_ - 1)); j = int(q * 59); u = unit(np.cross(T[j], X_)); u = u if u[2] < 0 else -u; w = np.cross(T[j], u); w = w if w[0] > 0 else -w
        for m in range(k_): a = lerp(a0, a1, (m + .5 * (i % 2)) / k_); p, n = K.hit(C[j], u * np.cos(a) + w * np.sin(a), .3); s_ = lerp(sz[0], sz[1], i / (n_ - 1)); (p[0] > .03 and np.linalg.norm(p - C[j]) < far) and K.hug(p, T[j], n, s_ * rr.uniform(.9, 1.15), s_ * .34, 'scale' if rr.random() > .35 else 'cup', bones[min(len(bones) - 1, int(q * len(bones)))], 'petal', .003, .008, .22, m=6, nx=3)
sleeve(AR, ('faR', 'fbR'), 11, (.42, .93), (.074, .040), -1.0, 2.9, 8, .068)
sleeve([(.155, .33, .02), (.180, .22, .10), (.170, .13, .03), (.152, .070, -.06)], ('baR', 'baR', 'bbR'), 6, (.05, .95), (.085, .046), -.2, 2.3, 5)
sleeve([(.152, .050, -.095), (.156, .040, .01), (.160, .032, .13)], ('bcR',), 6, (.10, .80), (.052, .036), .9, 2.3, 5)
K.lay()
# ---- the wood
def tree(ph, ax, h, r, c, sd):
    j = at(ph); d = unit(TO[j] * np.cos(ax) + X_ * np.sin(ax)); p, n = K.hit(TP[j], d, .35); bn = tb(ph); w = r * .17; mid = abs(ax) < .02; s1 = unit(np.cross(d, TT[j])) * (.05 if sd % 2 else -.05); p[0] *= not mid
    k1 = p + d * h * .45 + s1 * h * (not mid) + TT[j] * h * .05 * (-1) ** sd; top = p + d * h
    K.tube([p - d * .02, p + d * h * .10, k1, top], [w * 2.1, w * 1.15, w * .85, w * .6], 'bark', bn, 11, 7, not mid, .14)
    for sg in (-1, 1): K.tube([k1, k1 + (TT[j] * sg + d * .9) * h * .20, k1 + (TT[j] * sg * 1.1 + d * 1.6) * h * .34], [w * .6, w * .42, w * .25], 'bark', bn, 5, 5, not mid)
    K.crown(top + d * r * .35, (r, r * .74, r), f'cr{c}', f'lf{c}', bn, d, 48, r * .56, seed=sd, ball=(7, 10), mirror=not mid, prof='broad', w=.40, low=-.55, bump=.34)
st_ = [(a_, b_, c_ * 1.13) for a_, b_, c_ in [(-138, .16, .080), (-159, .25, .105), (-181, .32, .122), (-202, .36, .134), (-224, .37, .140), (-246, .37, .140), (-268, .34, .134), (-291, .30, .122), (-315, .23, .100), (-340, .16, .074)]]
for i, (ph, h, r) in enumerate(st_):
    c = min(4, int(i / 9 * 4.99)); tree(ph, .62, h, r, c, 2 * i)
    if i < 9: tree((ph + st_[i + 1][0]) / 2, 0., (h + st_[i + 1][1]) / 2 * 1.12, (r + st_[i + 1][2]) / 2 * .98, min(4, int((i + .5) / 9 * 4.99)), 2 * i + 1)
    if i in (2, 3, 7): tree(ph - 9, 1.22, h * .72, r * .72, c, 40 + i)
for ph in (-172, -192, -213, -235, -257, -279, -303): j = at(ph); d = unit(TO[j] + X_ * .95); p, n = K.hit(TP[j], d, .35); K.orb(p + d * .10, (.017, .024, .017), 'lamp', tb(ph), d, 6, 8, True)          # lamps of sunlight
for a0, off, w_ in ((-140, .30, .020), (-152, -.45, .016), (-190, .75, .017), (-232, .15, .015), (-262, -.6, .012)):          # the roots hold on to the underside
    P_ = []
    for i, ph in enumerate(np.linspace(a0, a0 - 88, 15)): j = at(ph); a = off + .45 * np.sin(i * .9 + a0); p, n = K.hit(TP[j], unit(-TO[j] * np.cos(a) + X_ * np.sin(a)), .35); P_.append(p + n * w_ * .25)
    for q0, q1 in ((0, 5), (5, 10), (10, 14)): K.tube(P_[q0:q1 + 1], [w_ * (1 - q0 / 15), w_ * (1 - q1 / 15) + .001], 'bark', tb(a0 - 88 * (q0 + q1) / 28), 12, 7, False, .10)
it = {}
for ph in np.arange(-372, -690, -13): j = at(ph); L = TR[j] * 1.9 + .02; it.setdefault(tb(ph), []).append((TP[j] + X_ * TR[j] * .75 + TO[j] * TR[j] * .4, X_ * .55 + TO[j] * .8 - TT[j] * .35, X_ * .8 - TO[j] * .5, L, L * .30, -.25))
for bn, q in it.items(): K.blades(q, 'fern', bn, 'lance', 7, 3, fold=.3, thick=.05, mirror=True)
def acorn(o, ax, r, bone, pal, mirror=False):
    ax = unit(V(*ax)); K.orb(o, (r, r * 1.35, r), pal, bone, -ax, 15, 22, mirror, prof=[.55, .92, 1., .96, .66]); K.orb(o + ax * r * .62, (r * 1.16, r * .72, r * 1.16), 'cup', bone, ax, 7, 12, mirror, bump=.10, freq=30.); K.tube([o + ax * r * 1.2, o + ax * r * 1.75 + X_ * r * .2], [r * .16, r * .12], 'bark', bone, 4, 6, mirror)
acorn(S_, (.3, 1, .2), .046, BN[-1], 'nut')
it = {}          # the first leaves come up between the scales
for ph in np.arange(-84, -136, -5.5):
    for ax in (.15, .60, 1.05): j = at(ph + rr.uniform(-2, 2)); d = unit(TO[j] * np.cos(ax) + X_ * np.sin(ax)); p, n = K.hit(TP[j], d, .35); k = np.interp(ph, [-136, -84], [1.25, .6]); it.setdefault(tb(ph), []).append((p - n * .01, n * .9 - TT[j] * rr.uniform(-.2, .5) + X_ * rr.normal(0, .2), TT[j] + n * .3, .115 * k, .036 * k, -.25))
for bn, q in it.items(): K.blades(q, 'lf0', bn, 'oak', 12, 5, fold=.25, thick=.05, lobes=3, mirror=True)
# ---- acorn cap as a helmet, ear tufts, cheeks and breast
CP = M(0, .112, -.030); ca = unit(V(0, 1, -.22)); K.orb(CP, (.100, .058, .104), 'cup', 'head', ca, 7, 18); cr_ = align(ca)
for i in range(5):
    y = lerp(-.05, .92, i / 4.6); m_ = (18, 17, 14, 10, 5)[i]
    for j in range(m_): a = (j + .5 * (i % 2)) / m_ * 2 * PI; q = np.sqrt(max(0, 1 - y * y)); nl = V(q * np.cos(a), y, q * np.sin(a)); K.blades([(CP + cr_ @ (nl * V(.102, .062, .106)) + ca * .010, -ca * q + cr_ @ V(nl[0], 0, nl[2]) * (.35 + y), cr_ @ V(nl[0], nl[1] + .3, nl[2]), .036, .0165, -.1)], 'cup', 'head', 'petal', 5, 3, fold=.15, thick=.12, back=False)
K.tube([CP + ca * .050, CP + ca * .085 + V(.004, 0, -.006), CP + ca * .118 + V(.012, 0, -.022)], [.013, .010, .012], 'bark', 'head', 7, 7); K.blades([(CP + ca * .10, V(.9, .55, -.5), V(0, 1, 0), .125, .040, -.25)], 'lf3', 'head', 'oak', 16, 5, lobes=4)
E_ = K.h(.205, .50, -.10)
K.blades([(E_ + V(-.012, -.045 - .02 * abs(i - 1.5), -.006), V(.10 + .34 * (i - 1.5), 1, -.30), V(.3, .2, 1), L, .021, -.25, .15 * (i - 1.5)) for i, L in enumerate((.105, .150, .165, .115))], 'ruffl', 'head', 'oak', 14, 5, lobes=3, fold=.3, thick=.06, mirror=True)
# short fur on face, cheeks, throat and shoulders, combed away from the nose; long at the cheeks
import fairykit
for n_, c_ in (('hairc', ['#e8bc84', '#fbe2b4', '#fff6e0']), ('hairr', ['#a83a20', '#dc6a30', '#f8a862']), ('haird', ['#6a1c26', '#983026', '#cc5a30'])): K.paint(n_, c_, rough=.85)
hq = lambda P: (P - hc) / H; cream = lambda q: smooth(.185, .115, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.06, -.11, .22)) * V(1, 1, .8), axis=1))
def hkeep(P, N):
    q = hq(P); eye = np.linalg.norm((q - V(.128, .050, .175)) * V(.8, 1, .8), axis=1) > .108; nose = np.linalg.norm(q - V(0, -.014, K.nz + .010), axis=1) > .046; slit = (np.abs(P[:, 1] - K.my(P)) > .0035) | (q[:, 2] < K.nz - .09); split = (q[:, 0] > .008) | (q[:, 2] < K.nz - .02); body = (P[:, 1] > .62) | (N[:, 2] > -.1)
    return eye & nose & slit & split & body & (q[:, 1] < .125) & (np.linalg.norm(P - AR[1], axis=1) > .06)
hfar = lambda P: np.clip(np.linalg.norm(P - K.h(0, -.03, K.nz), axis=1) / .22, 0, 1)
def hflow_(P, N): q = hq(P); d = unit3(P - K.h(0, -.02, K.nz + .05)); return d + V(0, -.35, -.25) * smooth(.0, -.15, q[:, 1])[:, None] + V(0, -1.2, 0) * smooth(-.18, -.30, q[:, 1])[:, None]
def hpal_(P, N): q = hq(P); g = np.random.default_rng(3).random(len(P)); c = np.maximum(cream(q), smooth(.075, .050, P[:, 0]) * smooth(-.12, -.2, q[:, 1]) * smooth(.1, .4, N[:, 2])); return np.where(c > .25 + .4 * g, 'hairc', np.where((q[:, 1] > .02) & (g > .45), 'haird', 'hairr'))
fairykit.pelt(K, (0, .47, -.06), (.20, .90, .50), hkeep, hflow_, lambda P, N: lerp(.011, .046, hfar(P)) * (1 + .5 * smooth(.09, .16, hq(P)[:, 0]) * smooth(.05, -.05, hq(P)[:, 1])), lambda P, N: lerp(.0066, .0185, hfar(P)), lambda P, N: np.where((P[:, 1] < K.my(P)) & (hq(P)[:, 2] > K.nz - .16) & (hq(P)[:, 1] > -.17), 'jaw', np.where(hq(P)[:, 1] > -.20, 'head', np.where(P[:, 1] > .59, 'neck', 'chest'))), hpal_, lift=.16, width=.20, sag=.03, m=3, sway=.14, seed=10, name='face fur')
for i, (y_, z_, dy) in enumerate(((-.040, -.030, .20), (-.050, -.016, .02), (-.062, -.030, -.16), (-.052, -.046, -.05))): o = K.h(.052, y_, K.nz + z_); d = unit(V(1., dy, -.18 - .1 * i)); K.tube([o - d * .008, o + d * .05, o + d * .105 + V(0, -.012, -.012)], [.0014, .0011, .0003], 'haird', 'head', 7, 4, True)
K.claw(.8)
# ---- the first acorn, and the oak that is already coming out of it
AO = V(0, .455, .315); B('orb0', 'chest', AO); acorn(AO, (0, -1, -.15), .058, 'orb0', 'nut')
ST = K.tube([AO + V(0, .07, 0), AO + V(.012, .115, .050), AO + V(-.012, .165, .110), AO + V(.0, .225, .165)], [.010, .008, .006, .004], 'stem', 'orb0', 16, 7)
K.blades([(ST[-1], V(.05, .9, .75), V(.2, 0, 1), .20, .082, .15)] + [(ST[k], V(sg * .9, .55, .25), V(0, .5, 1), L, L * .34, -.15) for k, sg, L in ((6, 1, .16), (8, -1, .175), (11, 1, .19), (13, -1, .175))], 'sap', 'orb0', 'oak', 18, 5, fold=.2, lobes=4)
K.blades([(AO + V(0, .058, 0), V(np.sin(a), .55, np.cos(a)), V(0, 1, 0), .055, .016, .5) for a in np.arange(5) * 1.257], 'nut', 'orb0', 'lance', 6, 3, t0=.5, t1=1.)          # the shell bursts open
# ---- skin
TK = cKDTree(TP)
def wood(A, N, q, P):
    d, j = TK.query(np.c_[A[:, 0] * .8, A[:, 1:]], workers=-1); d, ph = d - TR[j], PH[j]; m = smooth(.05, .02, d) * smooth(-128, -146, ph); out = (N * TO[j]).sum(1); n1 = noise3(P, 14., 3); moss = ramp(['#2a4a1a', '#5a8a2a', '#b8c83a'], np.clip(n1 * 1.3 - .1, 0, 1)); under = ramp(['#4a1f22', '#8a4426', '#5a2a26'], n1); c = mix(under, moss, smooth(-.35, .10, out)); sun = smooth(.05, .60, out + (n1 - .5) * .9) * smooth(-372, -330, ph); c = mix(c, ramp(['#ffb52e', '#ffe07a', '#fff4c0'], np.clip(n1 * 1.4 - .2, 0, 1)), sun * .85); c = mix(c, ramp(['#4a8a2e', '#9ac83a', '#e6f07a'], np.clip(.5 + .5 * out, 0, 1)), smooth(-350, -385, ph)); return m, c, .55 * sun + .06 * smooth(-350, -385, ph)
def belly(A, N, q, P): w = noise3(P, 9., 2) - .5; return smooth(.095, .055, A[:, 0] + .05 * w) * smooth(.0, .4, N[:, 2]) * (A[:, 2] > -.05) * (A[:, 1] < .70) * (A[:, 1] > .10), '#fbe0b0', 0.
def face(A, N, q, P): return smooth(.17, .10, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.07, -.10, .24)) * V(1, 1, .8), axis=1)), '#fde6bc', 0.
def stripe(A, N, q, P): x = np.abs(q[:, 0]); return smooth(.028, .016, np.abs(np.hypot(x - .12, q[:, 1] - .055) - .155)) * smooth(.02, .10, q[:, 1]) * smooth(0, .1, q[:, 2]) * .8, '#ffd08a', 0.
def eari(A, N, q, P): return smooth(.17, .22, q[:, 1]) * smooth(.25, .6, N[:, 2]), ramp(['#6a1f44', '#e0607a', '#ffb08a'], np.clip((q[:, 1] - .18) / .3, 0, 1)), .05
def legs(A, N, q, P): return smooth(.16, .03, A[:, 1]) * .85, '#4a1a30', 0.
def paw(A, N, q, P): return smooth(.085, .035, np.linalg.norm(A - AR[2] - V(-.02, 0, .03), axis=1)) * .85, '#5a1f34', 0.
def nutglow(A, N, q, P): D = AO + V(0, .06, .0) - A; l = np.linalg.norm(D, axis=1); return .55 * np.exp(-(l / .16) ** 2) * np.clip((D * N).sum(1) / (l + 1e-6) + .2, 0, 1), '#ffc85a', .35
K.coat('#7a2430', '#c84f28', '#f0a860', 'fur', .034, marks=[belly, legs, paw, face, stripe, eari, nutglow, wood], nose='#3a1024', mouthc='#4a2620', tone=.16, gap=.42, flow=lambda p, n: unit3(np.c_[0 * p[:, 0], np.full(len(p), -.9), np.full(len(p), -.55)]))
K._skin = lambda P, N: Beast._skin(K, P, N); K.shade = (.72, .50, .62)
K.pose = dict(spine=[.10, .06, 0], chest=[.04, .10, 0], neck=[.0, .20, .0], head=[-.10, .28, .12], tail0=[-.04, .05, 0], tail2=[0, .04, .03], tail4=[0, .05, .0], faL=[-.10, 0, 0], baL=[0, .10, 0], root=[0, -.62, 0])
from wonder import wonder
wonder(K, flow=[(f'lf{i}', .3) for i in range(5)] + ['fern', ('sap', .3)], trace='leaves', power='orb0', reach=.20, colors=['#2a4a1a', '#e8a03a', '#fff4c0'])
from solid import solid; solid(K)
K.save(res=.0048, tris=32000)
