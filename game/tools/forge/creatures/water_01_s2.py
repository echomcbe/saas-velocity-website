"""WATER 1, STAGE 2. PLESINDA, the half-grown Plesiora. Tools and coat come from water_01.py, the body is its own.

Power: a low wave runs along its crest from the forehead to the shoulders and never breaks; where it is highest, drops jump off it and stay in the air.
ONE IDEA: the neck has grown first and nobody has told the rest. It has swum into a circle and has just met a tail fin, its own, and wonders who that is.
THE MARK that goes through all three stages: standing water. The drip of the calf has become a crest of seven little waves, all leaning forward; at stage 3 they are one great breaking wave.
WHAT IS NOT GROWN UP: a slim body behind far too much neck, four fins half as long as they will be, short gill plumes, eyes still large; the border of running waves is already there.
RING: neck and tail close a circle, by accident. SHAPE MOTIF: the wave that leans forward. Big: the loop of the neck. Medium: the crest. Small: the border on the flank.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = open(os.path.join(HERE, 'water_01.py')).read().split('\n')
def take(a, b, *swap):
    """The lines of water_01.py from the one that starts with a up to the one that starts with b. swap: (old, new) in that text."""
    i = next(k for k, q in enumerate(SRC) if q.startswith(a)); j = next(k for k, q in enumerate(SRC) if k > i and q.startswith(b)); t = '\n'.join(SRC[i:j])
    for o, n in swap: assert o in t, o; t = t.replace(o, n)
    return '\n' * i + t
def use(*a): return compile(take(*a), 'water_01.py', 'exec')
exec(use('import sys', 'def iris'))
EYE_AT = (.05, .01, .70)
exec(use('def iris', 'EYE_AT', ('ix, iy, ir = .06, .02, .60', 'ix, iy, ir = EYE_AT'), ('pw = .232 * ir * np.clip(1 - (dy / (ir * .74)) ** 2, 0, 1) ** .62', 'pw = .34 * ir * np.clip(1 - (dy / (ir * .66)) ** 2, 0, 1) ** .55'), ('(np.abs(dy) < ir * .74)', '(np.abs(dy) < ir * .66)'), ('pupil=(.235, .74)', 'pupil=(.34, .66)')))
hero.eye_paint = iris
class Teen(Plesio):
    def _skin(s, P, N): s.fm = dict(on=np.zeros(len(P))); return super()._skin(P, N)      # no armour plates yet
K = Teen('water_01_s2'); K.lift = .35; b = K.b; B = b.bone
# ================= the spine line, tail to nape: z, y, half width, half height
ST = np.array([(-1.46, .660, .026, .036), (-1.20, .545, .056, .070), (-.92, .470, .108, .104), (-.60, .450, .186, .155), (-.20, .460, .246, .200), (.16, .490, .226, .192), (.44, .575, .158, .162), (.72, .715, .112, .122), (1.04, .905, .094, .104), (1.38, 1.095, .086, .096), (1.72, 1.270, .082, .090), (2.06, 1.430, .081, .088), (2.38, 1.585, .083, .090), (2.64, 1.710, .088, .094)])
exec(use('M_ = 3000', 'at = ')); at = lambda z=None, y=None: int(np.argmin(np.abs(C[:, 2] - (z if z is not None else .62))))
CHAIN = [('tail2', -9, -1.12), ('tail1', -1.12, -.78), ('hips', -.78, -.34), ('spine', -.34, .05), ('chest', .05, .50)]; NZ = [.50, .74, .98, 1.22, 1.46, 1.70, 1.94, 2.18, 2.42]
def boneof(j): z = C[j, 2]; return f'neck{max(0, sum(z > q for q in NZ) - 1)}' if z > .50 else next(n for n, a, c in CHAIN if a <= z <= c)
B('root', None, [0, 0, 0]); B('spine', 'root', C[at(-.10)]); B('chest', 'spine', C[at(.18)]); B('hips', 'spine', C[at(-.36)]); B('tail1', 'hips', C[at(-.80)]); B('tail2', 'tail1', C[at(-1.14)])
for i, z in enumerate(NZ): B(f'neck{i}', 'chest' if i == 0 else f'neck{i-1}', C[at(z)])
K.H = H = .90; K.hc = V(0, 1.800, 2.800); K.S, K.L = .7, 1.; K.nb = C[at(.5)]; K.nk = [C[-1]]; K.tail = [C[0], C[0] - V(0, 0, .3)]; K.nline, K.bline = C[at(.5):], C[::-1]; h = K.h
B('head', 'neck8', K.hc + V(0, -.06, -.17) * H); B('jaw', 'head', K.hc + V(0, -.09, .02) * H)
g_ = np.linspace(0, M_ - 1, 64).astype(int)
for a, c in zip(g_[:-1], g_[1:]): b.slab(boneof((a + c) // 2), C[a], C[c], CW[a], CW[c], CU[(a + c) // 2], float((CH[a] + CH[c]) / (CW[a] + CW[c])), .05)
b.cap('neck8', C[-1], h(0, -.01, -.10), .088, .098, .05); b.ell('chest', (.13, .475, .26), (.110, .105, .170), .09, rot(-14)); b.ell('hips', (.11, .440, -.52), (.092, .088, .140), .08)
# ================= four fins that are filling out
exec(use('def flipper', '# ---- colour of the sails')); exec(use('def sailpaint', 'FL, FS ='))
SRC_ = K.sail; K.sail = lambda R, pal, bone, **k: SRC_(R, pal, bone, **{**k, 'th': .014, 'rb': .010, 'T_': 17, 'K_': 4, 'bead': 5})
FL, FS = flipper('f', 'chest', [(.150, .500, .330), (.400, .525, .455), (.700, .505, .410), (.960, .440, .200), (1.140, .350, -.110)], [(.200, .460, .010), (.450, .450, -.070), (.700, .440, -.160), (.920, .405, -.270), (1.130, .345, -.250)], [.092, .078, .054, .050, .036, .021, .005], 9, 'sailF')
RL, RS = flipper('b', 'hips', [(.120, .450, -.440), (.330, .462, -.420), (.560, .445, -.530), (.750, .392, -.750), (.860, .335, -.980)], [(.130, .430, -.720), (.310, .420, -.790), (.500, .400, -.890), (.670, .370, -1.010), (.830, .332, -1.050)], [.076, .064, .046, .040, .030, .018, .004], 7, 'sailB'); K.sail = SRC_
K.pals['sailF']['fn'] = sailpaint(8, 1.); K.pals['sailB']['fn'] = sailpaint(6, 1.)
# ================= head: the wedge of the grown one is on its way, but the skull is still round and the eyes are large
e_, c_ = K._e, K._c; sl = lambda bn, a, c, wa, wc, ha, hc_, k_: b.slab(bn, h(*a), h(*c), wa * H, wc * H, unit(np.cross(unit(h(*c) - h(*a)), V(1, 0, 0))) * -1, (ha + hc_) / (wa + wc), k_ * H)
e_('head', (0, .034, -.030), (.170, .152, .212), .06); e_('head', (0, .052, .110), (.104, .068, .160), .07); c_('head', (0, .034, .13), (0, -.018, .380), .064, .026, .08); sl('head', (0, -.030, .06), (0, -.044, .365), .122, .050, .058, .036, .05); e_('head', (0, -.042, .378), (.047, .034, .042), .03); e_('head', (.102, -.055, -.020), (.060, .086, .122), .07); c_('head', (.030, .092, .245), (.122, .112, .040), .014, .022, .05)
sl('jaw', (0, -.100, .0), (0, -.100, .355), .106, .044, .038, .027, .04); e_('jaw', (.080, -.100, .02), (.042, .038, .105), .05)
K.b.cut('head', h(.029, .000, .370), np.array([.0080, .0085, .018]) * H, .008 * H, rot(20, -14, 0)); K.nz = .42; K.nos = []; K.mouth(-.078, .075, .46, .0052, .22, 6.)
AT, LK = V(.118, .036, .160), unit(V(.74, .10, .66)); b.ell('head', h(*(AT - LK * .070)), np.array([.094, .092, .094]) * H, .016 * H)
EYES['teen'] = [(-1.10, -.30), (-.70, .22), (-.18, .54), (.40, .60), (.92, .42), (1.08, .06), (.72, -.44), (.10, -.68), (-.56, -.62)]
K.look('teen', at=tuple(AT), look=tuple(LK), size=.092, top='#0a7486', low='#a6fbee', slit=.34, tall=.66, tilt=6, lid=0, lash='#021219', pupil='#021016', glow=.6)
E_ = K.dec[-1]; tp = E_['shape'][:int(np.argmax(E_['shape'][:, 0])) + 1]; tc = catmull(np.c_[tp, tp[:, 0] * 0], 17)[:, :2] + V(0, .10); tq = K.drop(b.arrays(), E_['o'] + (E_['u'] * tc[:, :1] + E_['v'] * tc[:, 1:]) * E_['z'], E_['d']); tr = np.interp(np.linspace(0, 1, 17), [0, .25, .6, 1], [.003, .0090, .0120, .0045]) * H
for i in range(1, 16): b.cap('head', tq[i] - E_['d'] * tr[i] * .3, tq[i + 1] - E_['d'] * tr[i + 1] * .3, tr[i], tr[i + 1], .013 * H)
K.freeze()
# ================= tail fan, short gill plumes; the armour plates of the grown one have not come yet
F_ = []
for i in range(8): f = i / 7; a = np.radians(lerp(-56, 66, f)); j = int(np.searchsorted(CS, np.interp(f, [0, .42, 1], [.18, .0, .32]))); ft, fu = -CT[j], CU[j]; o = C[j] + fu * np.interp(f, [0, .42, 1], [-1, 0, 1]) * CH[j] * .5; d = unit(ft * np.cos(a) + fu * np.sin(a)); L_ = np.interp(f, [0, .3, .75, 1], [.25, .30, .39, .30]); F_.append([o - d * .02, o + d * L_ * .4, o + d * L_ * .75 + fu * .01, o + d * L_ + fu * .045])
K.sail(F_, 'fan', 'tail2', False, 4, 16, th=.014, rb=.008, sc=.12, bead=4); K.pals['fan']['fn'] = sailpaint(7)
exec(use('def plume(', 'plume(['))
plume([(.098, .100, .06), (.126, .112, -.10), (.152, .172, -.30), (.156, .272, -.50)], [(.126, .070, .02), (.148, .072, -.14), (.170, .108, -.31), (.172, .178, -.46)], 3, .82, 'plumeA', .013, T_=14)
G_ = [[h(.116, y0, -.06), h(.166, y1, -.16), h(.202, y2, z2)] for y0, y1, y2, z2 in ((.008, .000, .012, -.30), (-.026, -.044, -.052, -.295), (-.056, -.090, -.120, -.255))]; K.pal('plumeB', ['#0f5a69']); K.sail(G_, 'plumeB', 'head', True, 4, 12, th=.011, rb=.005, sc=.14); K.pals['plumeB']['fn'] = plumepaint(2)
exec(use("K.pal('plate'", '# the rows climb', ('while s_ > .30:', 'while s_ > 99:'), ('(.50, 1.02)', '(.62,)'), ('* q * 1.12', '* q * .95')))
# ================= the low wave along the crest: a ridge of clear water, seven waves that all lean towards the head
WAT = []; WS = (640, 2048); BAND = dict(crest=(4, 516), rip=(524, 636)); B('perch', 'root', V(0, 0, 0)); exec(use('def grid_', "B('veil1'"))
top = [K.hit(h(0, .02, z), V(0, 1, 0), .5)[0] * V(0, 1, 1) for z in (.150, .095, .035, -.030, -.095)]; js = np.linspace(at(2.60), at(-.42), 60).astype(int); BP = np.vstack([np.array(top), C[js] + CU[js] * (CH[js] * .97)[:, None]])
from scipy.ndimage import gaussian_filter1d
BP = catmull(BP, 260); BP = np.c_[BP[:, 0], gaussian_filter1d(BP[:, 1], 5, mode='nearest'), gaussian_filter1d(BP[:, 2], 5, mode='nearest')]; BS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(BP, axis=0), axis=1))]; BT = unit3(np.gradient(BP, axis=0)); BU = np.c_[BT[:, 0] * 0, -BT[:, 2], BT[:, 1]]; BU = BU * np.sign((BU * V(0, 1, .0)).sum(1, keepdims=True) + 1e-9); u_ = BS / BS[-1]
NWV = 7; ph_ = np.interp(u_, [0, .115, .25, .385, .52, .655, .80, 1.], np.arange(8)); fp = ph_ % 1; bump = np.where(fp < .30, smooth(0, .30, fp), smooth(1., .30, fp) ** 1.25)      # steep in front, long behind
env = np.interp(u_, [0, .04, .10, .22, .45, .68, .84, 1], [.02, .12, .165, .150, .150, .200, .170, .0]); hgt = env * (.30 + .85 * bump); mc = 13; qv = np.linspace(-1, 1, mc); vv = 1 - np.abs(qv); wid = np.interp(u_, [0, .06, .3, .7, 1], [.018, .040, .038, .058, .022])
prof = vv ** .9; X_ = np.sign(qv) * (1 - vv) ** .62; P_ = BP[:, None] - BU[:, None] * .014 + BU[:, None] * (hgt[:, None] * (prof - .30 * vv ** 5 * bump[:, None]))[..., None] - BT[:, None] * ((hgt * bump)[:, None] * .95 * vv[None] ** 2.4)[..., None] + V(1, 0, 0) * (X_[None] * wid[:, None])[..., None]
vw = P_.reshape(-1, 3); fw = grid_(len(BP), mc); fw = turned(vw, fw, np.repeat(BU, mc, 0)[fw[:, 0]] + (X_[None] * np.ones((len(BP), 1))).reshape(-1, 1)[fw[:, 0]] * V(1, 0, 0)); addw(vw, fw, np.repeat(u_, mc), np.tile((qv + 1) / 2, len(BP)), 'crest', ('near', np.repeat(BP - BU * .01, mc, 0)))
K.pal('drop', ['#c9f3ea']); K.pals['drop']['fn'] = lambda t, u, P, N: (mix(AQUA, FOAM, smooth(-.3, .6, N[:, 1])), 0 * t, 0 * t + .15, mix(AQUA, LIGHT, smooth(-.4, .8, N[:, 1])) * .45)
pk = [int(np.argmin(np.abs(ph_ - (i + .30)))) for i in range(NWV)]
for i, (k, up, x, r) in enumerate(((0, 1.65, .02, .017), (1, 1.75, -.03, .012), (4, 1.60, .04, .015), (5, 1.55, -.03, .021), (5, 1.95, .05, .012))): bn = f'orb{i}' if i < 2 else f'veil{i}'; o = BP[pk[k]] + BU[pk[k]] * hgt[pk[k]] * up - BT[pk[k]] * .06 + V(x, 0, 0); B(bn, 'head' if k < 2 else 'neck1' if k == 4 else 'chest', o); K.ball(o, r, 'drop', bn, False, (1, 1.25, 1))
for r0, w in (): m = 64;      # ripples: drawn by the game
       # a = np.linspace(0, TAU, m); r = np.array([r0 - w, r0, r0 + w]); v = np.stack([.30 + np.outer(np.sin(a), r), np.full((m, 3), .008), .05 + np.outer(np.cos(a), r)], -1).reshape(-1, 3); addw(v, turned(v, grid_(m, 3), V(0, 1, 0)), np.repeat(np.linspace(0, 1, m), 3), np.tile([0, .5, 1.], m), 'rip', ('perch', None))
def waterimage():
    H_, W_ = WS; C_, AL, EM = np.zeros((H_, W_, 3)), np.zeros((H_, W_)), np.zeros((H_, W_, 3)); im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8)
    def co(b_): r0, r1 = BAND[b_]; q, t = np.meshgrid(np.clip((np.arange(r1 - r0) - 2) / (r1 - r0 - 4), 0, 1), np.clip((np.arange(W_) / (W_ - 1) - .004) / .992, 0, 1), indexing='ij'); return t.ravel(), q.ravel()
    def put(b_, c, al, e): r0, r1 = BAND[b_]; C_[r0:r1], AL[r0:r1], EM[r0:r1] = c.reshape(r1 - r0, W_, 3), al.reshape(r1 - r0, W_), e.reshape(r1 - r0, W_, 3)
    # the crest: deep at the root, threads that climb it, light where it is thin, foam only on the tips
    t, q = co('crest'); v = 1 - np.abs(2 * q - 1); sd = np.sign(q - .5); bp = np.interp(t, u_, bump); n1 = noise3(np.c_[t * 26, v * 1.2, sd], 1., 3) - .5; th_ = noise3(np.c_[t * 95 + 3.5 * v + 2 * n1, v * 1.4, sd * 3], 1., 2) - .5; lc = noise3(np.c_[t * 120, v * 5, sd * 2], 1., 3) - .5; c = ramp([DEEP, TEAL, SEA, AQUA, FOAM], np.clip(.10 + .62 * v + .55 * n1 + .35 * th_, 0, 1)); tw = smooth(.14, .26, th_) * smooth(.1, .5, v) * .6; fo = np.maximum(smooth(.80, .93, v + .35 * lc - .20 * (1 - bp)), smooth(.10, .0, v + .16 * lc) * .55); c = mix(c, PEARL, np.maximum(fo, tw * .5)); al = np.clip(.56 + .4 * n1 + .25 * tw, .3, .9); al = np.maximum(al, fo * .97) * smooth(0, .012, t) * smooth(1., .95, t); put('crest', c, al, c * (.10 + .22 * fo + .16 * tw + .10 * v)[:, None])
    t, q = co('rip'); d = np.abs(q - .5) * 2; al = smooth(1., .0, d) ** 1.6 * np.clip(.55 + 1.1 * (noise3(np.c_[np.sin(t * TAU) * 2.2, np.cos(t * TAU) * 2.2, t * 0], 1., 3) - .5), .1, .9); put('rip', 0 * np.repeat(t[:, None], 3, 1) + FOAM, al, mix(AQUA, LIGHT, .5) * (al * .35)[:, None])
    return Image.fromarray(np.dstack([im(srgb(C_)), im(AL)]), 'RGBA'), Image.fromarray(im(srgb(EM)))
exec(use('def withwater', 'WG0 = kit', ("w = np.zeros((len(v), len(bones)), np.float32); w[:, names.index(bn)] = 1\n", "w = np.zeros((len(v), len(bones)), np.float32)\n        if bn == 'near': sk = cKDTree(parts[0]['v']).query(up, k=10)[1]; w = parts[0]['w'][sk].mean(1).astype(np.float32); up = None\n        else: w[:, names.index(bn)] = 1\n"))); WG0 = kit.write_glb
exec(compile(take('def bend', 'kit.write_glb = bend', ("(('f', .72, 1.36), ('b', .52, .94))", "(('f', .42, .82), ('b', .33, .64))"), ('V(.10, 0, 0)', 'V(.05, 0, 0)'), ('far < .40', 'far < .24'), ('.045', '.028')).split("    ii = [bi[f'wave")[0] + "\n    parts[0]['w'] = w; withwater(path, bones, parts, **k)\n", 'water_01.py', 'exec')); kit.write_glb = bend
# ================= the coat of the grown one, measured on this body
exec(use('WV = catmull', 'K.coat(', ('at(y=1.5)', 'at(.70)'), ('(P[:, 1] > 2.7)', '(P[:, 2] > 2.25)'), ('((P[:, 1] < 1.6) | (P[:, 2] < .15))', '(P[:, 2] < .75)'), ('* (P[:, 2] > .6) * (1 - .55 * hd)', '* 0.'), ('mk * .80', 'mk * .38'), ('.021, np.clip(CR[jj(p)] * .16, .024, .052)', '.020, np.clip(CR[jj(p)] * .17, .018, .036)'), ('V(.033, .000, .466)', 'V(.029, .000, .370)')))
K.coat('#0a3a48', '#0f5a69', '#f4f0e2', 'slick', .05, relief=.5, tone=.08, bellyw=.5, mouthc='#46202c', rough=.52, marks=[coat])
# a closed ring: solved so that the head looks at its own tail fan (poses turn about the axes of the world, one after the other, so the order counts)
# the stance: a swan's S that is still too long for it; the tail comes round to look what is going on. Every bone gets a direction in the world
PAR = {n: p for n, p, _ in b.bones}; RESTP = {n: np.array(a, float) for n, _, a in b.bones}; FULL = {'root': np.eye(3)}
def frame(d, up): d = unit(d); up = unit(up - d * (up @ d)); return np.stack([d, up, np.cross(d, up)], 1)
def toward(e, psi): e, psi = np.radians([e, psi]); return V(np.sin(psi) * np.cos(e), np.sin(e), np.cos(psi) * np.cos(e)), V(-np.sin(psi) * np.sin(e), np.cos(e), -np.cos(psi) * np.sin(e))
def aim(n, child, e, psi, roll=0): d0 = RESTP[child] - RESTP[n]; d, up = toward(e, psi); FULL[n] = frame(d, up) @ rot(roll, 0, 0) @ frame(d0, V(0, 1, 0)).T
FULL.update(spine=rot(-4, 0, 3), chest=rot(-9, -3, 3), hips=rot(-3, 3, 3))
for i, (e, psi) in enumerate(((44, -6), (70, -14), (96, -24), (113, -32), (114, -36), (97, -34), (70, -24), (40, -8), (14, 8))): aim(f'neck{i}', f'neck{i+1}' if i < 8 else 'head', e, psi)
FULL['head'] = rot(13, 25, 7)      # looks at you, a little down, a little askew
FULL['tail1'] = rot(4, -20, 0); FULL['tail2'] = rot(16, -46, -6)
FULL.update(faR=rot(4, 6, -24), fbR=rot(6, 10, -30), fcR=rot(8, 16, -12), faL=rot(-4, -8, -14), fbL=rot(-4, -10, -22), fcL=rot(-6, -14, -34), baR=rot(0, 8, -14), bbR=rot(0, 12, -18), baL=rot(0, -6, 12), bbL=rot(0, -10, 18)); K.pose = {}
for n, p, _ in b.bones:
    if n in FULL and p: Q = FULL[n] @ FULL.get(p, FULL.get(PAR.get(p), np.eye(3))).T; K.pose[n] = [round(float(q), 3) for q in (np.arctan2(Q[2, 1], Q[2, 2]), np.arcsin(np.clip(-Q[2, 0], -1, 1)), np.arctan2(Q[1, 0], Q[0, 0]))]
K.pose['jaw'] = [-.04, 0, 0]
from wonder import wonder
wonder(K, trace='ripples', power=tuple(BP[pk[5]] + BU[pk[5]] * hgt[pk[5]] * .8), reach=.26)
K.save(res=.0056, tris=40000)
