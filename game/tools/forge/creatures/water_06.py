"""WATER 06. SEAVEREIGN the seahorse, the Crown of the Reef: the king who stood still so that the little ones had something to hold on to.

ONE IDEA: its cloak is a seagrass meadow at sunrise. Broad blades of light grow from its shoulders and all lean in one slow tide, and foals of light live in it.
IMPOSSIBLE BODY: a king whose mantle is a living meadow; the light in the blades is this morning's sun, under water.
INVENTED OUTLINE: a tall S that ends in a tight spiral, with one great cloak that sweeps from the shoulders to the floor behind it.
FACE: long narrow head bowed a little, quiet eye, a branching crown of coral.
RING: none; the foals circle one by one when it dances.
MOTIF: the curl. Big: the S of the body. Medium: the spiral of the tail, the sweep of the blades. Small: rings of the armour.
DIFFERENT from the class: the only upright one, calm and royal; magic is a meadow that grows as clothing. Sapphire, violet, gold.
Power: the shoulders under the crown, they feed the meadow and the foals, Dawn Dance, Royal Spiral and Four Hundred Strong.
COLOUR: 50 sapphire, 25 violet to rose in the blades, 15 gold, 10 pale blue.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from water_a_kit import *
GLOW = '#ffd27a'
K = Sea('water_06'); W = K.W; b = K.b; B = b.bone; K.shade = (.50, .50, .80); K.alive = .10
SAPH, NAVY, GOLD, VIO, PALE, ROSE = [X(q) for q in ('#1f4fa8', '#101f5c', '#e8bf4a', '#7a4fc2', '#bfe6ff', '#ff9fae')]
K.H = H = .62; K.hc = V(0, 1.90, .24); K.S, K.L = 1.4, .2; K.nk = [V(0, 1.75, -.05)]; K.nb = V(0, 1.6, -.05); K.tail = [V(0, .5, -.2)] * 2; h = K.h
# ------------------------------------------------ the S and the spiral, from the nape to the tip of the tail
PT = catmull(np.array([(0, 1.88, .13), (0, 1.83, -.03), (0, 1.66, -.10), (0, 1.44, -.02), (0, 1.22, .10), (0, 1.00, .12), (0, .80, .02), (0, .62, -.14), (0, .43, -.26), (0, .23, -.25), (0, .11, -.10), (0, .10, .09), (0, .20, .24), (0, .34, .25), (0, .425, .13), (0, .39, .01), (0, .30, -.01), (0, .245, .055)]), 96)
PR = PI(np.linspace(0, 1, 10), [.100, .115, .175, .205, .165, .115, .084, .060, .038, .010])(np.linspace(0, 1, 96)); names = ['neck', 'chest', 'spine', 'hips'] + [f'tail{i}' for i in range(8)]; bk = np.r_[0, 11, 22, 32, 40, 48, 55, 62, 69, 76, 83, 90]
B('root', None, [0, 0, 0]); B('hips', 'root', PT[32]); B('spine', 'hips', PT[27]); B('chest', 'spine', PT[21]); B('neck', 'chest', PT[11]); B('head', 'neck', PT[1]); B('jaw', 'head', h(0, -.08, .10)); p_ = 'hips'
for i in range(8): p_ = B(f'tail{i}', p_, PT[bk[4 + i]])
bone = lambda i: names[int(np.searchsorted(bk, i, 'right') - 1)]
for i in range(95): b.cap(bone(i), PT[i], PT[i + 1], PR[i], PR[i + 1], .030 if i < 40 else .008)
b.ell('spine', PT[26] + V(0, 0, .05), (.150, .20, .15), .08)
PTn = unit3(np.gradient(PT, axis=0)); sN = np.r_[0, np.cumsum(np.linalg.norm(np.diff(PT, axis=0), axis=1))]; at = [int(np.searchsorted(sN, q)) for q in np.cumsum(np.interp(np.arange(46), [0, 14, 46], [.082, .072, .036])) if q < sN[-1] - .05]
for i in at:      # rings of bony armour, each a fine raised band
    T = PTn[i]; R = np.stack([V(1, 0, 0), np.cross(T, V(1, 0, 0)), T], 1); r = PR[i]; b.ell(bone(i), PT[i], (r * 1.03 + .004, r * 1.03 + .004, .007 + r * .03), .010, R)
    for a in ((.75, 2.4) if r > .05 else (1.57,)): d = V(np.sin(a), 0, 0) + np.cross(T, V(1, 0, 0)) * np.cos(a); b.cap(bone(i), PT[i] + d * r * .95, PT[i] + d * (r * 1.10 + .010), r * .10, .006, .012)
# ------------------------------------------------ the head: deep cheeks, a brow, a long narrow snout with a small mouth
e_, c_ = K._e, K._c; e_('head', (0, .040, -.04), (.170, .195, .215), .08); e_('head', (.075, -.060, .02), (.105, .130, .150), .07); c_('head', (0, .03, .14), (0, -.105, .52), .085, .046, .08); e_('head', (0, -.125, .575), (.050, .060, .050), .04); c_('head', (.085, .125, .115), (.150, .110, -.06), .024, .032, .03); c_('head', (0, .13, .12), (0, .17, -.10), .040, .055, .05)
e_('jaw', (0, -.160, .50), (.034, .024, .075), .03); b.cut('jaw', h(0, -.146, .59), np.array([.050, .008, .055]) * H, .010, rot(16)); K.nos = []; K.nz = .60
K.look('calm', at=(.158, .045, .070), look=(.90, .06, .43), size=.088, top='#7a4a10', low='#ffe28a', tilt=-2, lid=0, slit=0, lash='#0c1a48')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#a86a1c', low='#ffe79a', pupil='#0a0e22', lash='#142a68', slit=0, iris=(.0, -.04, .60), glow=.35, spark=0); return pupil(alive(c, e, x, y, iris=(.0, -.04, .60), pupil=None), x, y, (.0, -.03), (.30, .22))
hero._ep = hero.eye_paint; hero.eye_paint = eye
K.fold(.008, .008, .10); K.freeze(); A0 = K.base; K.eyeout = .002
# crown: coral that branches, gold at the tips
rg = np.random.default_rng(6); crown = []
def twig(p, d, L_, r, t0, dep):
    q = [np.asarray(p, float)]; d = unit(V(*d)); w = rg.normal(size=3) * .16
    for i in range(4): d = unit(d + w * .6 + V(0, .10, -.02)); q.append(q[-1] + d * L_ / 4)
    v, f, u = filament(catmull(np.array(q), 9), (r, r * .60), 7); u[:, 0] = t0 + (1 / 3) * u[:, 0]; crown.append((v, f, u)); ob = orb(q[-1], r * .72, 6, 8); crown.append((ob[0], ob[1], np.c_[np.full(len(ob[0]), t0 + 1 / 3), ob[2][:, 1]]))
    if dep < 2: [twig(q[k_], d * .8 + V(g * .55, .1, rg.uniform(-.35, .25)), L_ * .66, r * .66, t0 + 1 / 3, dep + 1) for k_, g in ((2, 1), (3, -1), (4, .5))]
for x, z, L_, dx in ((0, -.02, .19, 0), (.060, -.04, .16, .42), (-.060, -.04, .16, -.42), (.045, -.13, .15, .30), (-.045, -.13, .15, -.30)): twig(h(x * 1.4, .19, z), (dx, 1, -.28), L_, .021, 0., 0)
W.blobs(*shoal(crown), lambda t, q, P: (ramp(['#5a2fa0', '#c25ad0', '#ff9fae', '#ffe08a'], t) * (.88 + .16 * q)[:, None], 1, ramp(['#000000', '#5a2080', '#ffc870'], t) * .35), 'head', 'solid', 40)
# ------------------------------------------------ the cloak: a meadow in one tide
NG = 5; grp = lambda a: int(np.clip((a + 1) / 2 * NG, 0, NG - 1))
for g in range(NG): a = ((g + .5) / NG * 2 - 1) * 1.55; o = V(np.sin(a), 0, -np.cos(a)); B(f'veil{g}a', 'chest', V(0, 1.60, -.09) + o * .15); B(f'veil{g}b', f'veil{g}a', V(0, 1.42, -.09) + o * .52); B(f'veil{g}c', f'veil{g}b', V(0, .95, -.12) + o * .74)
def bladepaint(sd):
    def fn(t, q, P):
        n = noise3(np.c_[t * 5 + sd, q * 1.4, 0 * t], 1., 3); vein = smooth(.55, .95, np.abs(((q * .5 + .5) * 7 + .15 * n) % 1 - .5) * 2); c = ramp(['#14307c', '#2a62c8', '#6a5ad0', '#c870cc', '#ff9fae', '#ffd890'], np.clip(t * .98 + .22 * (n - .5) + .05 * np.sin(sd * 3), 0, 1)); c = c * (1 - .26 * vein * (1 - .5 * t))[:, None]; ed = smooth(.80, .94, np.abs(q)); c = mix(c, X('#ffe4a4'), ed * lerp(.35, .85, t)); caus = smooth(.60, .74, noise3(np.c_[t * 9 + sd * 2, q * 1.8 + t * 2, 0 * t + 5], 1., 2)) * smooth(.1, .4, t)      # sun that comes through moving water
        c = mix(c, X('#fff2c8'), caus * .45); return c, (lerp(.96, .74, smooth(.1, .8, t))) * smooth(1., .95, np.abs(q)), c * (.10 + .30 * smooth(.25, 1., t) + .30 * caus)[:, None]
    return fn
for layer, (N, L0, wd, lift) in enumerate(((13, 1.0, .125, .0), (12, .74, .105, .055))):
    for i in range(N):
        a = -1 + 2 * (i + .5) / N; th = a * 1.62; o = V(np.sin(th), 0, -np.cos(th)); L_ = L0 * (1 - .10 * abs(a)) * (1 + .06 * np.sin(i * 2.3)); p, _ = K.hit((0, 1.60 + lift, -.085), o, .4); p = p - o * .015; tide = V(-.16, 0, -.24)
        C = [p, p + o * .16 * L_ + V(0, .085, 0), p + o * .40 * L_ - V(0, .04, 0) + tide * .10, p + o * .60 * L_ - V(0, .36 * L_, 0) + tide * .35, p + o * .68 * L_ - V(0, .80 * L_, 0) + tide * .75, p + o * .80 * L_ - V(0, 1.20 * L_, 0) + tide * 1.25, p + o * 1.02 * L_ - V(0, 1.43 * L_, 0) + tide * 1.85]; g = grp(a); sd = np.cross(V(0, 1, 0), o); W.sheet(ribbon(C, [.030, wd * .72, wd, wd * 1.02, wd * .86, wd * .55, .004], sd, 40, 7, .25, .10, .10, 1.6, i * 1.7), bladepaint(i + layer * 20), [f'veil{g}a', f'veil{g}a', f'veil{g}b', f'veil{g}c', f'veil{g}c'], 'water', 46)
# cheek fins and the one tiny fin that drives it
def fan(p, d, up, L_, w_, n=12, m=13): d = unit(V(*d)); sd = unit(np.cross(V(*up), d)); s = np.linspace(0, 1, n)[:, None]; a = np.linspace(-1, 1, m)[None]; return V(*p) + (d * (np.cos(a * .9) * s * L_)[..., None]) + sd * ((np.sin(a * .9) * s * w_)[..., None]) + np.cross(d, sd) * (.012 * np.sin(a * 14) * s ** 2)[..., None]
finp = lambda t, q, P: (mix(ramp(['#1f4fa8', '#7a6ad8', '#ffd890'], t), NAVY, smooth(.6, .95, np.abs(((q * .5 + .5) * 9) % 1 - .5) * 2) * .35 * (1 - t)), lerp(.95, .7, t) * smooth(1., .97, t), ramp(['#000000', '#5a4a90', '#ffd890'], t) * .3)
p, _ = K.hit(h(0, -.03, -.13), (1, .1, -.2), .3); W.sheet(fan(p - V(.01, 0, 0), (.55, .20, -.8), (0, 0, 1), .15, .13), finp, 'head', 'water', 40, mirror=True)
# ------------------------------------------------ four foals of light, holding on by the tail
def foal(k, c, s, yaw, col):
    B(f'orb{k}', 'chest', c); R = rot(0, yaw, 0); T = lambda pts: [V(*c) + R @ (V(0, y, z) * s) for y, z in pts]
    fp = lambda t, q, P: (ramp(['#b8523a', col, '#ffe0a0'], np.clip(.5 + .22 * np.sin(t * 90) + .45 * np.sin(q * np.pi), 0, 1)), 1, ramp(['#7a2a1a', col, '#ffd890'], np.clip(.45 + .15 * np.sin(t * 90) + .4 * np.sin(q * np.pi), 0, 1)) * .28)
    W.tube(T([(.52, .10), (.46, -.04), (.28, -.06), (.08, .05), (-.12, .04), (-.32, -.08), (-.48, -.06), (-.52, .08), (-.42, .15), (-.34, .08)]), np.array([.075, .085, .110, .125, .090, .060, .045, .035, .025, .010]) * s, fp, f'orb{k}', 'light', 8, 34, 28); W.tube(T([(.56, .02), (.55, .12), (.50, .24), (.45, .36)]), np.array([.050, .115, .060, .036]) * s, fp, f'orb{k}', 'light', 8, 12, 16)
    for sx in (1, -1): W.blobs(*orb(V(*c) + R @ (V(sx * .095, .57, .145) * s), .026 * s, 6, 8), lambda t, q, P: (np.tile(X('#1a1030'), (len(t), 1)), 1, 0 * P), f'orb{k}', 'solid', 10)
    W.sheet(fan(V(*c) + R @ (V(0, .22, -.13) * s), R @ V(0, .1, -1), R @ V(1, 0, 0), .20 * s, .20 * s, 7, 9), lambda t, q, P: (ramp(['#ffd890', '#fff6dc'], t), .85 * smooth(1., .94, t), ramp(['#ffc060', '#ffe8b0'], t) * .6), f'orb{k}', 'water', 20)
foal(0, (.70, 1.42, -.62), .34, 30, '#f0a050'); foal(1, (.86, .98, -.86), .28, 15, '#f08a5a'); foal(2, (.52, 1.78, -.72), .26, 40, '#f0b45a')
# ------------------------------------------------ armour of sapphire, bands of gold, a pale throat and belly
def coat(A, N, q, P, Na):
    x, y, z = A.T; w1, w2, w3 = noise3(P, 5., 3) - .5, noise3(P + 5, 18., 3) - .5, noise3(P + 9, 90., 2) - .5; d, j = BT.query(np.c_[0 * x, y, z]); hd = q[:, 2] > -.18; hd = hd & (q[:, 1] > -.30); s = sN[np.minimum(j, 95)]; rs = np.abs(s[:, None] - sN[at][None]).min(1); T = PTn[j]; front = np.einsum('ij,ij->i', Na, np.cross(T, np.tile(V(1., 0, 0), (len(T), 1)))); front = np.where(hd, -Na[:, 1] * .8, front * np.where(np.cross(PTn[20], V(1, 0, 0))[2] > 0, 1, -1))
    c = mix(SAPH, NAVY, smooth(.1, -.8, front + .4 * w1) * .8); c = mix(c, PALE, smooth(.35, .85, front + .35 * w1) * .75); c = mix(c, VIO, smooth(.45, .75, noise3(P + 2, 3.4, 3)) * .40); band = smooth(.0052, .0022, rs) * (~hd) * smooth(.95, .5, front); c = mix(c, GOLD, band * .85); val = smooth(.012, .026, rs) * (~hd); c = c * (1 - .12 * val)[:, None]
    dots = cracks(P, .034, 4, .25); dt = smooth(.55, .75, dots[2]) * (dots[1] > .45); c = mix(c, X('#8fd0ff'), dt * .40 * smooth(.5, -.1, front)); c = c * (1 + .18 * w2 + .12 * w3)[:, None]
    br = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.115, .130, .02)) / V(.05, .035, .13), axis=1)) ** 2) * hd; c = mix(c, GOLD, br * .75); sn = smooth(.20, .58, q[:, 2]) * hd; c = mix(c, ramp(['#2a62c8', '#e8bf4a'], np.clip(sn * 1.0 + .3 * w1, 0, 1)), sn * .55); return c, .0015 * band + .0008 * w3, GOLD * (band * .10)[:, None] + c * .03
BT = KD(PT); K.paint(coat, mouthc='#0c1440', rough=.7)
K.pose = dict(root=[0, .0, .03], hips=[0, .05, .04], spine=[-.02, .04, .02], chest=[.0, .05, -.05], neck=[.0, .14, -.03], head=[.10, .20, -.06])
W.rough = dict(water=.6, solid=.8); W.done()
from wonder import wonder
wonder(K, trace='light', power=(0, 1.58, -.05), reach=.30)
K.save(res=.0068, tris=70000)
