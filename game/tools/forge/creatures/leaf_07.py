"""LEAF 7. MANGOLIER, the fruit seller of the canopy.

One idea: a tiny bird whose beak is one huge ripe mango, a lantern: the skin glows from inside, and in the light stands the dark shape of a full-grown mango tree.
Power: the light in the fruit, it swells through the skin until the whole harvest bursts out of the beak, Market Day
Real animal, still readable: a toucan, by the beak and the round breast. Everything else is grown: wings that are pleated fan palms and hang like a cape, a crest of guava blossom, feathers that are leaves.
What cannot be: a tree inside a beak, and a beak that weighs more than the bird and is carried like nothing.
For the effects builder: cool dappled leaf shade lies round the bird though no tree is there, it sways slowly and follows each hop a moment late. The slices of the harvest (orange, kiwi, star fruit) fly only in the finisher.
Motif: the drop of a mango. Big: the beak. Medium: breast, crest. Small: body leaves.
Colour: violet shade and deep green (60), mango and guava (30), lime (10). The light sits in the fruit.
Differs from the others of the class: the smallest, front-heavy, a bird standing upright; light through the skin of a fruit."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leaf_a_kit import *
from fairykit import borrow
borrow(globals(), 'sky_02', 'PROF', 'along', 'Plume')
GLOW = '#ffb23e'
class Bird(Leafy, Plume):          # m_lid: the approved lid line of this bird, kept here because sky_02 has moved on
    hugs = []
    def m_lid(s, col, w0=.0035, w1=.013, low=.25):
        """Dark lid line, exactly where the skin meets the ball: full on the upper lid, a breath on the lower one."""
        def fn(A, N, q, P): e = s.ball; D = A - e['c']; g = np.linalg.norm(D, axis=1) - e['R']; up = smooth(-.75, .30, D @ e['v'] / e['z']); w = lerp(w0, w1, up) * s.H; near = smooth(1.75, 1.35, np.hypot(D @ e['u'], D @ e['v']) / e['z']) * (D @ e['d'] > 0); return smooth(1.12, .82, g / w) * near * lerp(low, 1., up), col, 0.
        return fn
K = Bird('leaf_07'); b = K.b; B = b.bone; X_ = V(1, 0, 0); rr = np.random.default_rng(7)
# ---- colours
K.paint('palm', ['#33206e', '#23606a', '#3f9a4a', '#a8d84a', '#f2f08a'], veined('#f6ffb0', 1, .13, rim='#ffd45a', rimw=.09, amt=.55), rough=.6)
K.paint('palm2', ['#2a1a5e', '#3b2f86', '#2c7a62', '#7cc24a'], veined('#dff59a', 1, .13, amt=.5), rough=.6)
for n_, c_, v_ in (('back', ['#22124e', '#38257e', '#3a5a86'], '#7f7ad0'), ('flank', ['#22405a', '#2c7a62', '#7cc24a'], '#cfee7a'), ('breast', ['#ff7a2e', '#ffb03a', '#ffe486'], '#fff3c0'), ('bib', ['#e8447a', '#ff7a7a', '#ffc27a'], '#ffe6c0'), ('nape', ['#1c0f42', '#3a2486', '#6a4ac0'], '#a48af0')): K.paint(n_, c_, veined(v_, 5, .12, amt=.45), rough=.62)
K.paint('crest', ['#7a1f6a', '#f0437e', '#ff8a7a', '#ffd98a'], veined('#fff0c0', 6, .12, amt=.5, glow=.1), rough=.55, glow=(0., .15)); K.paint('bloom', ['#ff5f9a', '#ff9cc0', '#fff0ea'], veined('#ff3f7e', 5, .12, amt=.35), rough=.6); K.paint('heart', ['#ffb52e', '#fff0a0'], glow=.35)
K.paint('claw', ['#5a2030', '#2a1440'], rough=.5); K.paint('bark', ['#5a2418', '#8a3f1c', '#6a3416'], rough=.75); K.paint('cush', ['#1c4a2a', '#2c7a34', '#66b03a'], rough=.8); K.paint('tleaf', ['#2c8a3a', '#7fd046', '#dcf57a'], rough=.6); K.paint('mini', ['#ff5f5a', '#ff9d2e', '#ffe06a'], glow=.35, rough=.45)
K.paint('fmango', ['#ffd45a', '#ff9d2e', '#ff4f6a', '#8ab83a'], rough=.5, glow=.10); K.paint('peel', ['#ff8a2a'], rough=.6)
K.paint('body', ['#ffffff'], lambda P, N, t, x, c, e: coatart(P, t, x), rough=.62)
# ---- body: a small round drop that stands upright under its huge lantern
H = .62; PIT = 54; c0 = V(0, .455, -.03); R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); hc = V(0, .868, .080); K.H, K.hc, K.S, K.L = H, hc, .5, .3; N0 = c0 + fw * .17 + up * .0; K.nk, K.nb = [N0, hc], N0; T0 = c0 - fw * .24 + up * .05; K.tail = [T0, T0 - fw * .3]
M = lambda x, y, z: hc + V(x, y, z)          # places on the head in metres
B('root', None, [0, 0, 0]); B('hips', 'root', c0 - fw * .10); B('spine', 'hips', c0); B('chest', 'spine', c0 + fw * .08); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.10, -.04)); B('jaw', 'head', M(0, -.075, .08)); B('tail0', 'hips', T0)
b.ell('spine', c0, [.158, .158, .200], .08, R_); b.ell('chest', c0 + fw * .05 - up * .035, [.166, .160, .155], .08, R_); b.cap('hips', c0 - fw * .12, T0, .110, .050, .10); b.cap('neck', N0, hc + V(0, -.03, -.02), .128, .118, .09)
K.bleg = K.limb('b', 'hips', [(.074, .33, -.01), (.104, .215, .045), (.096, .125, -.020), (.100, .044, .020)], [.066, .036, .023, .020], 'talon', 1.0, 3, (1.25, 1.05))
# ---- head and the fruit: long, full in the middle, bent like a ripe mango
b.ell('head', hc, [.140, .138, .146], .05); b.ell('head', M(.062, -.020, .020), [.082, .090, .092], .05)
BZ = [.03, .10, .20, .32, .45, .58, .70, .81, .90, .965, 1.0]; BY = pch(BZ, [.004, .010, .026, .042, .044, .024, -.018, -.080, -.146, -.205, -.240]); BH = pch(BZ, [.080, .108, .150, .182, .194, .184, .156, .114, .070, .034, .010]); BQ = np.linspace(.03, 1., 22)
for z0, z1 in zip(BQ[:-1], BQ[1:]): b.slab('head', M(0, BY(z0), z0), M(0, BY(z1), z1), float(BH(z0)), float(BH(z1)), V(1, 0, 0), .74, .020)
ML = lambda z: BY(np.clip(z, .03, 1.)) - .56 * BH(np.clip(z, .03, 1.))
for z0 in np.arange(.115, .865, .0095): w0 = min(.17, .05 + .6 * (z0 - .115)) if z0 < .75 else np.interp(z0, [.70, .86], [.17, .03]); b.slab('jaw', M(0, ML(z0), z0), M(w0, ML(z0), z0), .0070, .0070, V(0, 1, 0), 1., .003, -1)          # the line of the mouth: a row of fine cuts across, so it can follow the bend
K.nz = .6; K.my = lambda P: hc[1] + ML(P[:, 2] - hc[2]); K.mz = (.12 / H, .97 / H); K.nos = []
# ---- a big round eye in a real socket
from eyes import alive
def eyepaint(x, y):
    """Dark guava round the hole, then a ring of mango gold with threads like fruit flesh, a violet rim."""
    S = x.shape; ix, iy, ir = -.03, .0, .93; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; an = np.arctan2(dy, dx); st = (noise3(np.stack([np.cos(an) * 5, np.sin(an) * 5, r * 1.2], 2).reshape(-1, 3), 3., 3) - .5).reshape(S)
    C = ramp(['#ffe98a', '#ffc23a', '#ff8a2e', '#e8386a', '#7a2a8a', '#2a1450'], np.clip((r.ravel() - .42) / .62 + .16 * st.ravel(), 0, 1)).reshape(*S, 3); C = mix(C, hexc('#120a26'), smooth(.50, .46, r)); C = mix(C, hexc('#1a0f36'), smooth(.95, 1.02, r)); E = C * (.22 * smooth(.48, .56, r) * smooth(1., .8, r) * smooth(.4, -.6, y))[..., None]
    return alive(C, E, x, y, iris=(ix, iy, ir), pupil=(.49, .49), calm=.35, glow=.6, top=.62, light=(-.28, .33))
K.eyeball((.126 / H, .046 / H, .020 / H), (.88, .08, .46), 4, .122, 1.40, [(-1.02, -.10), (-.80, .30), (-.32, .52), (.24, .55), (.76, .38), (1.05, .02), (.86, -.46), (.38, -.76), (-.22, -.79), (-.78, -.52)], sink=-.004, hollow=(1.50, 1.42, 1.02), lift=.34, rim=(.0085, .0135), paint=eyepaint)
b.ell('head', M(0, .055, -.035), [.104, .112, .122], .04)
K.freeze(); E_ = K.ball; b.cut('head', E_['c'] + E_['d'] * E_['R'] * .75 - E_['v'] * .12 * E_['z'], [E_['z'] * .98, E_['z'] * .66, E_['R'] * .25 + .001], .001, np.stack([E_['u'], E_['v'], E_['d']], 1))          # a lens-shaped cut, so no skin comes through the ball
# ---- the tree in the light: a real shadow picture, drawn once and thrown on the skin of the fruit
from PIL import Image, ImageDraw
TW, TH, TZ, TY = .56, .40, (.17, .73), (-.165, .235)          # width and height of the picture in metres, where it lies on the beak
def treepic(S=2600):
    k = S / TW; im, fr = Image.new('L', (S, int(TH * k)), 0), Image.new('L', (S, int(TH * k)), 0); D, F = ImageDraw.Draw(im), ImageDraw.Draw(fr); g = np.random.default_rng(3); X = lambda p: (float((.44 + (p[0] - .44) * .90 - TZ[0]) * k), float((TY[1] + .046 - (p[1] + .105) * .76) * k))
    def limb(P, r):
        C = catmull(np.c_[np.array(P, float), np.zeros(len(P))], 60)[:, :2]; R = np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(r)), r)
        for p, q in zip(C, R): x, y = X(p); D.ellipse([x - q * k, y - q * k, x + q * k, y + q * k], fill=255)
        return C
    def leaf(p, a, L, w): d = np.array([np.cos(a), np.sin(a)]); n = np.array([-d[1], d[0]]); t = np.linspace(0, 1, 9); W = w * np.sin(PI * t ** .8) ** .9; D.polygon([X(p + d * L * q + n * v) for q, v in zip(t, W)] + [X(p + d * L * q - n * v) for q, v in zip(t[::-1], W[::-1])], fill=255)
    o = np.array([.44, -.105]); limb([o + (0, -.02), o + (.004, .03), o + (-.004, .075), o + (.004, .12), o + (.0, .19)], [.026, .0125, .0105, .008, .004])
    for x_, y_ in ((-.075, -.016), (-.040, -.026), (.045, -.026), (.085, -.014)): limb([o + (0, .012), o + (x_ * .45, -.004), o + (x_, y_)], [.012, .007, .0012])
    TIPS = []
    for h_, x_, y_ in ((.050, -.135, .100), (.058, .140, .092), (.075, -.095, .155), (.080, .100, .158), (.095, -.045, .205), (.100, .052, .208), (.066, -.165, .060), (.070, .170, .052), (.12, .0, .225)): C = limb([o + (0, h_), o + (x_ * .5, lerp(h_, y_, .66)), o + (x_, y_)], [.0085, .0055, .002]); TIPS += [C[59], C[44], C[30]]
    for p in TIPS:          # hanging bunches of long mango leaves, light falls through between them
        for i in range(17): a = g.uniform(-PI, PI) if i < 6 else -PI / 2 + g.normal(0, 1.0); q = p + g.normal(0, .011, 2) + (0, .006); leaf(q, a, g.uniform(.030, .050), g.uniform(.0042, .0062))
    for p in ([-.150, .035], [-.105, .070], [-.055, .085], [.040, .080], [.095, .066], [.150, .026], [.0, .125], [-.120, .110], [.120, .112]):
        p = o + p; limb([p + (0, .045), p + (.002, .02), p], [.0012, .0012, .0012]); x, y = X(p); r = .0125 * k; [q.ellipse([x - r * .78, y - r * .4, x + r * .78, y + r * 1.7], fill=v) for q, v in ((D, 0), (F, 255))]
    a, f = [np.asarray(q, float) / 255 for q in (im, fr)]; return gaussian_filter(a, S * .0019), gaussian_filter(f, S * .0024), gaussian_filter(a, S * .014), gaussian_filter(a, S * .0055)
TPIC = treepic()
from scipy.ndimage import map_coordinates
def tpic(i, r): S = TPIC[i].shape; return map_coordinates(TPIC[i], [(TY[1] - r[:, 1]) / TH * S[0], (r[:, 2] - TZ[0]) / TW * S[1]], order=1, mode='constant')
# ---- the coat of leaves: small and round at the neck, longer and freer down the breast, nothing in ranks
def coatart(P, t, x):
    f = smooth(-.35, .75, ((P[:, 2] - .0 + .55 * (P[:, 1] - .45)) - 0) / .20 - .55 * np.abs(P[:, 0]) / .16); y = np.clip((P[:, 1] - .24) / .52, 0, 1); ba = ramp(['#4fae52', '#1f7a6e', '#28408e', '#3a2488', '#241456'], y); fr = ramp(['#ffe89a', '#ffc04a', '#ff8f36', '#f45a72', '#a82a80'], y); ed = np.exp(-((f - .45) / .22) ** 2) * smooth(.9, .3, y)
    c = mix(ba, fr, f); c = mix(c, hexc('#c9e04e'), .55 * ed); m = np.maximum(smooth(.16, .06, x), .6 * smooth(.02, .008, np.abs((t * 5 - x * .9) % 1 - .5) / 5) * (x < .85)); c = c * lerp(.62, 1.12, smooth(0, .7, t))[:, None]; c = mix(c, c * 1.35 + .05, m * .55); return c, .0010 * m, c * (.05 * f * t)[:, None]
def eyefree(p, over): D = p - E_['c']; return D @ E_['d'] > .015 and abs(D @ E_['u']) < .115 and -.128 < D @ E_['v'] < over          # no leaf hangs into the eye
BL = catmull([hc + V(0, -.02, -.02), N0, c0, c0 - fw * .16, T0], 100); NQ = 21
for i in range(NQ):
    q = i / (NQ - 1); k = int(q * 99); o = BL[k]; T_ = -unit(BL[min(99, k + 1)] - BL[max(0, k - 1)]); T_ = T_ * -1 if T_[1] < 0 else T_; u_ = unit(np.cross(T_, X_)); u_ = u_ if u_[2] < 0 else -u_; m_ = int(np.interp(q, [0, .25, .55, .8, 1], [11, 13, 15, 12, 7]))
    for j in range(m_ + 1):
        a = PI * (j + .5 * (i % 2)) / m_ + rr.normal(0, .05) * (0 < j < m_)
        if a > PI + .01: continue
        mid = np.sin(a) < .03; oo = o + T_ * rr.normal(0, .010); p, n = K.hit(oo, u_ * np.cos(a) + X_ * np.sin(a), .5); p[0] *= not mid; r_ = p - hc
        if (r_[2] > .070 and r_[1] > -.090) or eyefree(p, .15): continue
        fr = max(0, -np.cos(a)); L = np.interp(q, [0, .2, .55, 1], [.066, .080, .098, .088]) * rr.choice([.78, .95, 1.1, 1.38], p=[.25, .35, .28, .12]) * (1 + .25 * fr); K.hug(p, -T_ + X_ * rr.normal(0, .16) * (not mid), n, L, L * rr.uniform(.27, .36), 'body', 'head' if q < .08 else 'neck' if q < .25 else 'chest' if q < .5 else 'spine' if q < .75 else 'hips', 'drop' if i % 3 else 'petal', .004, rr.uniform(.008, .026), .20, side=rr.normal(0, .10) * (not mid), mirror=not mid, m=7, nx=3)
for r_ in range(6):          # the crown of the head, smooth
    z = lerp(.045, -.125, r_ / 5)
    for j in range(7):
        a = .30 * (j + .5 * (r_ % 2)); p, n = K.hit(M(0, 0, z), V(np.sin(a), np.cos(a), 0), .4); mid = a < .02; p[0] *= not mid
        if a > 1.9 or eyefree(p, .10): continue
        K.hug(p, V(n[0] * .3, -.2 * (r_ / 5) - .5 * (r_ == 5), -1), n, .062, .021, 'body', 'head', 'drop', .003, .009, .2, mirror=not mid, m=6, nx=3)
K.lay()
# ---- crest: guava blossom and long petals that stream back
for i, (x, L, w, lift, z0) in enumerate(((0, .34, .048, .55, -.070), (0, .30, .044, 1.05, -.035), (.034, .29, .042, .42, -.066), (.058, .23, .037, .18, -.078), (.024, .23, .037, .95, -.020), (.044, .30, .042, .75, -.050), (.012, .33, .046, .25, -.085))): p, n = K.hit(M(x, .02, z0), V(x * 1.6, 1, -.1), .4); K.blade(p - n * .016, V(x * 2.6, lift, -1.), V(x * 2, 1., .55), L, w, 'crest', 'head', bend=.30, side=0., prof='drop', m=16, fold=.35, wave=.10, mirror=x > 0)
for x, y, z, r, s_ in ((.095, .125, -.066, .070, .2), (.050, .150, -.012, .050, .9)): p, n = K.hit(hc, V(x, y, z), .4); K.flower(p + n * .004, n + V(1.3, .1, .35), r, 'bloom', 'heart', 'head', spin=s_, mirror=True)
# ---- the palm cape: two great fans on each side fall from the shoulders over the back, a fifth covers the tail; one opens low to the side
SH = c0 + fw * .135 + up * .035 + X_ * .125; K.pair('wa', 'chest', SH); K.pair('wb', 'wa', SH + V(.02, -.03, -.02)); mA, nA = unit(V(.16, -.84, -.42)), unit(V(.62, .25, -.60)); mB, nB = unit(V(.26, -.95, -.10)), unit(V(.88, .12, .12))
b.ell('waR', SH, [.040, .065, .060], .04)
K.fanleaf(SH + V(-.030, .030, -.040) + nA * .024, mA, nA, .54, -34, 34, 9, 'palm', 'waR', mirror=True, fold=.50, bend=-.14, short=.80, cone=.10)
# the right fan stands open in the body itself: as a turn in the pose the game lifts it in front of the eye
_f = lambda m, n: np.stack([m, n, np.cross(m, n)], 1); _o = lambda m, n: unit(n - m * (n @ m)); WBR, WBL = SH + V(.02, -.03, -.02), (SH + V(.02, -.03, -.02)) * V(-1, 1, 1); m1 = unit(V(.88, -.36, -.22)); RO = _f(m1, _o(m1, unit(V(.42, .30, .86)))) @ _f(mB, _o(mB, nB)).T; FL = V(-1, 1, 1)
K.fanleaf(WBR + RO @ (SH + V(.018, -.020, -.010) - WBR), RO @ mB, RO @ nB, .53, -52, 52, 11, 'palm', 'wbR', fold=.45, bend=-.10, short=.78, cone=.10)
K.fanleaf((SH + V(.018, -.020, -.010)) * FL, mB * FL, nB * FL, .53, -52, 52, 11, 'palm', 'wbL', fold=.45, bend=-.10, short=.78, cone=.10)
K.fanleaf(WBR + RO @ (SH + V(.030, -.010, -.005) - WBR), RO @ mB, RO @ nB, .27, -52, 52, 8, 'palm2', 'wbR', fold=.38, bend=-.16, short=.82, cone=.12)
K.fanleaf((SH + V(.030, -.010, -.005)) * FL, mB * FL, nB * FL, .27, -52, 52, 8, 'palm2', 'wbL', fold=.38, bend=-.16, short=.82, cone=.12)
for i, (x, y, z, L) in enumerate(((.0, .050, .02, .17), (.030, .040, .045, .16), (.045, .015, .055, .145), (-.03, .055, -.03, .17), (.035, .045, -.02, .19))): p = SH + V(x, y, z); K.blade(p, V(.35 + x * 4, -.9, -.25 + z * 3), V(.8, .55, z * 6), L, .036, 'body', 'waR', bend=-.18, prof='drop', mirror=True, m=9, nx=5, fold=.2)
K.fanleaf(c0 + fw * .02 + up * .135, V(0, -.86, -.50), V(0, .45, -.85), .45, -40, 40, 9, 'palm2', 'spine', fold=.45, bend=-.10, short=.80, cone=.10)
K.claw(1.0)
# ---- skin
def beakz(A): r = A - hc; d = np.hypot(r[:, 0] / .74, r[:, 1] - BY(np.clip(r[:, 2], .03, 1))); return smooth(.075, .110, r[:, 2] + .30 * np.clip(.10 - np.abs(r[:, 1]), 0, .1))
def peel(A, N, q, P):
    """The skin of a lantern: guava at the face, gold where the light stands behind it, a red blush at the edge and the tip; the tree is a shadow in it."""
    r = A - hc; z = r[:, 2]; w = noise3(P, 4., 3) - .5; sd = np.abs(N[:, 0]); y = (r[:, 1] - BY(np.clip(z, .03, 1))) / np.maximum(BH(np.clip(z, .03, 1)), .02); hot = np.exp(-(((z - .45) / .27) ** 2 + ((y - .05) / .92) ** 2)); hot = hot * smooth(.10, .75, sd)
    t = np.clip(1.05 * hot + .10 * w + .10 * smooth(.6, .9, z), 0, 1); c = ramp(['#c8286e', '#f04a74', '#ff7a4a', '#ff9f2e', '#ffc23e', '#ffe07a', '#fff3b8'], t); c = mix(c, ramp(['#5a2a86', '#c23a86', '#f0506e'], np.clip((z - .06) / .13, 0, 1)), smooth(.22, .10, z) * .85); c = mix(c, hexc('#8fc24a'), .55 * smooth(.05, .0, np.abs(z - .105 - .02 * w)) * smooth(-.2, .8, y))
    fib = noise3(np.c_[z * 5, y * 16, P[:, 0] * 0], 1., 3) - .5; c = c * (1 + .34 * fib)[:, None]; d = noise3(P, 190., 1); c = mix(c, hexc('#fff0b0'), .5 * smooth(.82, .90, d) * smooth(.12, .22, z)); g = .06 + .62 * hot ** 1.2
    side = smooth(.18, .45, sd) * smooth(-.001, .002, r[:, 1] - ML(z)); T, F, S = tpic(0, r) * side, tpic(1, r) * side, tpic(2, r + V(0, .012, -.014)) * side
    far = tpic(3, (r - V(0, .055, .455)) * V(1, 1.12, -1.18) + V(0, .055, .440)) * side; c = mix(c, c * V(.80, .56, .40), .62 * far); g = g * (1 - .35 * far)          # a second bough, deeper in the fruit
    c = mix(c, c * V(.86, .62, .50), .55 * S * (1 - T)); dk = mix(np.tile(hexc('#3a1430'), (len(P), 1)), hexc('#173a30'), smooth(-.04, .06, r[:, 1])); c = mix(c, dk, T * .95); c = mix(c, hexc('#ff4a4a'), F * .95); g = g * (1 - .97 * T) * (1 - .25 * S); g = lerp(g, .55, F); mist = hot * (.16 + .34 * smooth(.35, .75, noise3(np.c_[z * 9, r[:, 1] * 13, 0 * z], 1., 3))) * np.clip(T + S, 0, 1); c = mix(c, hexc('#ffc65a'), mist * .75); g = g + .22 * mist          # light that lies in the flesh in front of the tree
    ln = np.abs(r[:, 1] - ML(z)); wd = .0045 * smooth(.10, .16, z) * smooth(.985, .80, z) + .0008; on = smooth(.10, .115, z); c = mix(c, c * V(1., .62, .62), .6 * on * smooth(.035, .0, ML(z) - r[:, 1]) * (r[:, 1] < ML(z))); q_ = smooth(wd * 1.25, wd * .8, ln) * on; c = mix(c, hexc('#5a1034'), q_); g = g * (1 - q_)
    return beakz(A), c, g
def ringeye(A, N, q, P): D = A - K.ball['c']; d = np.linalg.norm(D, axis=1); return smooth(.128, .112, d), ramp(['#e6f07a', '#7fd05a', '#2a9a8a'], np.clip((d - .088) / .036, 0, 1)), .06
def shank(A, N, q, P): return smooth(.235, .19, A[:, 1]), ramp(['#ffb04a', '#ff6f6a', '#b83a86'], np.clip(A[:, 1] / .3, 0, 1)) * (1 - .25 * smooth(.6, .9, .5 + .5 * np.sin(A[:, 1] * 260)))[:, None], .0
K.coat('#2c1a62', '#2a4a6e', '#3a5a8a', 'fur', .03, marks=[ringeye, K.m_lid('#1a0f36', .004, .011, .7), peel, shank], mouthc='#c83a4a', mouthglow=.05, tone=.10, gap=.2)
def skin_(P, N):
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; m = (beakz(A) > .5) | (A[:, 1] < .20); out = [np.zeros((len(P), 3)), np.zeros(len(P)), np.zeros(len(P)), np.zeros((len(P), 3))]
    for z, tex in ((m, 'plain'), (~m, 'fur')):
        if z.any(): K.coatf['tex'] = tex; [o.__setitem__(z, q) for o, q in zip(out, Beast._skin(K, P[z], N[z]))]
    return tuple(out)
K._skin = skin_; K.shade = (.70, .60, .86)
from scipy.spatial.transform import Rotation as RT
def turn(m0, n0, m1, n1): f = lambda m, n: (lambda m, n: np.stack([m, n, np.cross(m, n)], 1))(unit(V(*m)), unit(V(*n) - unit(V(*m)) * (V(*n) @ unit(V(*m))))); return [float(q) for q in RT.from_matrix(f(m1, n1) @ f(m0, n0).T).as_euler('xyz')]
K.pose = dict(spine=[-.05, 0, 0], neck=[.0, .06, .0], head=[-.10, .06, .13], jaw=[.0, 0, 0], waR=[0, 0, .06], waL=[0, 0, -.04], wbL=[0, -.10, -.05], baR=[-.12, 0, 0], baL=[.10, 0, 0], root=[0, -.72, 0])
from wonder import wonder
wonder(K, flow=[('palm', .6), ('crest', .5)], trace='leaves', power=tuple(M(0, .04, .45)), reach=.26, colors=['#33206e', '#ff9d2e', '#fff1c9'])
from solid import solid; solid(K)
K.save(res=.0048, tris=46000)
