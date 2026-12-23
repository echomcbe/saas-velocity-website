"""WATER 06. SEAVEREIGN the seahorse, the Crown of the Reef: the king who stood still so that the little ones had something to hold on to.

ONE IDEA: its cloak is a seagrass meadow at sunrise. Broad blades of light grow from its shoulders and all lean in one slow tide, and it never stops leaning in the tide.
IMPOSSIBLE BODY: a king whose mantle is a living meadow; the light in the blades is this morning's sun, under water.
INVENTED OUTLINE: a tall S that ends in a tight spiral, with one great cloak that sweeps from the shoulders to the floor behind it.
FACE: long narrow head bowed a little, quiet eye, a branching crown of coral.
RING: none.
MOTIF: the curl. Big: the S of the body. Medium: the spiral of the tail, the sweep of the blades. Small: rings of the armour.
DIFFERENT from the class: the only upright one, calm and royal; magic is a meadow that grows as clothing. Sapphire, violet, gold.
Power: the shoulders under the crown, they feed the meadow, Dawn Dance, Royal Spiral and Four Hundred Strong.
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
e_, c_ = K._e, K._c; e_('head', (0, .040, -.04), (.170, .195, .215), .08); e_('head', (.075, -.060, .02), (.105, .130, .150), .07); c_('head', (0, .020, .13), (0, -.070, .33), .094, .046, .07); c_('head', (0, -.070, .33), (0, -.120, .60), .044, .030, .03); c_('head', (0, -.120, .60), (0, -.126, .640), .030, .034, .02); c_('head', (.085, .125, .115), (.150, .110, -.06), .024, .032, .03); c_('head', (0, .13, .12), (0, .17, -.10), .040, .055, .05)
e_('jaw', (0, -.146, .590), (.017, .010, .050), .02); b.cut('jaw', h(0, -.138, .705), np.array([.026, .010, .040]) * H, .006, rot(12)); K.nos = []; K.nz = .67
import plans; plans.EYES['round'] = [(float(-np.cos(a) * .92), float(np.sin(a) * .84)) for a in np.arange(12) / 12 * TAU]
K.look('round', at=(.158, .045, .070), look=(.90, .06, .43), size=.057, top='#7a4a10', low='#ffe28a', tilt=-2, lid=0, slit=0, lash='#0c1a48')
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
for g in range(NG): a = ((g + .5) / NG * 2 - 1) * 1.55; o = V(np.sin(a), 0, -np.cos(a)); B(f'veil{g}a', 'chest', V(0, 1.72, -.08) + o * .12); B(f'veil{g}b', f'veil{g}a', V(0, 1.25, -.10) + o * .34); B(f'veil{g}c', f'veil{g}b', V(0, .62, -.16) + o * .46)
def bladepaint(sd):
    def fn(t, q, P):
        n = noise3(np.c_[t * 5 + sd, q * 1.4, 0 * t], 1., 3); vein = smooth(.55, .95, np.abs(((q * .5 + .5) * 7 + .15 * n) % 1 - .5) * 2); c = ramp(['#14307c', '#2a62c8', '#6a5ad0', '#c870cc', '#ff9fae', '#ffd890'], np.clip(t * .98 + .22 * (n - .5) + .05 * np.sin(sd * 3), 0, 1)); c = c * (1 - .26 * vein * (1 - .5 * t))[:, None]; ed = smooth(.80, .94, np.abs(q)); c = mix(c, X('#ffe4a4'), ed * lerp(.35, .85, t)); caus = smooth(.60, .74, noise3(np.c_[t * 9 + sd * 2, q * 1.8 + t * 2, 0 * t + 5], 1., 2)) * smooth(.1, .4, t)      # sun that comes through moving water
        c = mix(c, X('#fff2c8'), caus * .45); return c, (lerp(.96, .74, smooth(.1, .8, t))) * smooth(1., .95, np.abs(q)), c * (.10 + .30 * smooth(.25, 1., t) + .30 * caus)[:, None]
    return fn
LINES = {}
for layer, (N, L0, wd, lift) in enumerate(((15, 1.0, .105, .10), (14, .60, .088, .135))):
    for i in range(N):
        a = -1 + 2 * (i + .5) / N; th = a * 1.50; o = V(np.sin(th), 0, -np.cos(th)); L_ = L0 * (1 - .10 * abs(a)) * (1 + .06 * np.sin(i * 2.3)); p, _ = K.hit((0, 1.60 + lift, -.085), o, .4); p = p - o * .015; tide = V(-.16, 0, -.24)
        up = layer * .035; fall = (p[1] - .025) * L_ if layer else p[1] - .025; wob = .03 * np.sin(i * 1.9 + 1); S_ = lambda u, r_, k_: V(p[0], p[1] - fall * u, p[2]) + o * (r_ + up) + tide * k_
        C = [p, S_(-.012, .075, 0), S_(.09, .175, .03), S_(.30, .27 + wob, .12), S_(.56, .33 - wob, .30), S_(.80, .42 + wob, .65), S_(.95, .56, 1.1), S_(1., .74, 1.6)]; LINES[layer, i] = (C, o, grp(a)); g = grp(a); sd = np.cross(V(0, 1, 0), o); W.sheet(ribbon(C, [.030, wd * .62, wd * .86, wd * 1.05, wd * 1.10, wd * .90, .004], sd, 44, 7, .06, .10, .10, 1.6, i * 1.7), bladepaint(i + layer * 20), [f'veil{g}a', f'veil{g}a', f'veil{g}b', f'veil{g}c', f'veil{g}c'], 'water', 46)
# cheek fins and the one tiny fin that drives it
def fan(p, d, up, L_, w_, n=12, m=13): d = unit(V(*d)); sd = unit(np.cross(V(*up), d)); s = np.linspace(0, 1, n)[:, None]; a = np.linspace(-1, 1, m)[None]; return V(*p) + (d * (np.cos(a * .9) * s * L_)[..., None]) + sd * ((np.sin(a * .9) * s * w_)[..., None]) + np.cross(d, sd) * (.012 * np.sin(a * 14) * s ** 2)[..., None]
finp = lambda t, q, P: (mix(ramp(['#1f4fa8', '#7a6ad8', '#ffd890'], t), NAVY, smooth(.6, .95, np.abs(((q * .5 + .5) * 9) % 1 - .5) * 2) * .35 * (1 - t)), lerp(.95, .7, t) * smooth(1., .97, t), ramp(['#000000', '#5a4a90', '#ffd890'], t) * .3)
p, _ = K.hit(h(0, -.03, -.13), (1, .1, -.2), .3); W.sheet(fan(p - V(.01, 0, 0), (.55, .20, -.8), (0, 0, 1), .15, .13), finp, 'head', 'water', 40, mirror=True)
# ------------------------------------------------ armour of sapphire, bands of gold, a pale throat and belly
def coat(A, N, q, P, Na):
    x, y, z = A.T; w1, w2, w3 = noise3(P, 5., 3) - .5, noise3(P + 5, 18., 3) - .5, noise3(P + 9, 90., 2) - .5; d, j = BT.query(np.c_[0 * x, y, z]); hd = q[:, 2] > -.18; hd = hd & (q[:, 1] > -.30); s = sNf[j]; j = np.minimum(np.round(j * 95 / 1899.).astype(int), 95); rs = np.abs(s[:, None] - sN[at][None]).min(1); T = PTn[j]; front = np.einsum('ij,ij->i', Na, np.cross(T, np.tile(V(1., 0, 0), (len(T), 1)))); front = np.where(hd, -Na[:, 1] * .8, front * np.where(np.cross(PTn[20], V(1, 0, 0))[2] > 0, 1, -1))
    c = mix(SAPH, NAVY, smooth(.1, -.8, front + .4 * w1) * .8); c = mix(c, PALE, smooth(.35, .85, front + .35 * w1) * .75); c = mix(c, VIO, np.clip(.62 * smooth(.40, .70, noise3(P + 2, 3.4, 3)) + .70 * smooth(1.1, .35, y) * (~hd), 0, .85)); band = smooth(.0046, .0026, rs) * (~hd) * smooth(.95, .5, front); c = mix(c, GOLD, band * .85); val = smooth(.012, .026, rs) * (~hd); c = c * (1 - .12 * val)[:, None]
    dots = cracks(P, .034, 4, .25); dt = smooth(.55, .75, dots[2]) * (dots[1] > .45); c = mix(c, X('#8fd0ff'), dt * .40 * smooth(.5, -.1, front)); c = c * (1 + .18 * w2 + .12 * w3)[:, None]
    br = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.115, .130, .02)) / V(.05, .035, .13), axis=1)) ** 2) * hd; c = mix(c, NAVY, br * .25); sn = smooth(.18, .46, q[:, 2]) * hd; c = mix(c, NAVY, sn * .35); tip = smooth(.44, .49, q[:, 2]) * hd; c = mix(c, X('#0c1540'), tip * .35); return c, .0015 * band + .0008 * w3, GOLD * (band * .10)[:, None] + c * .03
PTf = np.stack([np.interp(np.linspace(0, 95, 1900), np.arange(96), PT[:, i]) for i in range(3)], 1); sNf = np.interp(np.linspace(0, 95, 1900), np.arange(96), sN); BT = KD(PTf); K.paint(coat, mouthc='#0c1440', rough=.7)
K.pose = dict(root=[0, .0, .03], hips=[0, .05, .04], spine=[-.02, .04, .02], chest=[.0, .05, -.05], neck=[.0, .14, -.03], head=[.10, .20, -.06])
K.whole = True; W.rough = dict(water=.6, solid=.8); W.done()
from wonder import wonder
wonder(K, trace='light', power=(0, 1.58, -.05), reach=.30)
from solid import solid; solid(K)
K.save(res=.0068, tris=30000)
