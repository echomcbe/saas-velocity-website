"""DARK 6. GNARLSTROM, the Loudest Dinner Guest. 1.3 m.  STATE: new direction, plain grey body and head only. (The old whirlwind version is kept outside the repo.)
ONE IDEA: a whole, heavy, low animal, nearly half of it head and shoulders, planted on four short legs, with a grin that is crooked on purpose. The storm comes later and only AROUND him.
A FACE: broad jaw muscles, short blunt snout, half open crooked grin, one lower fang that never fits in, small bright eyes set wide, scarred nose, one torn ear.
LINE: a wedge: high at the neck, sloping down over a low rump into a thick carrot tail."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import hero, kit
from darkkit2 import *
import darkkit as dk
GLOW = '#8f86e8'
K = use2(Pawed('dark_06')); b = K.b; K.alive = .05; K.shade = (.70, .70, .74); K.orn = 1.
B = b.bone; H = .90; HC = V(0, .630, .560); K.H, K.hc, K.S, K.L = H, HC, .5, .4
# ============================================================ skeleton
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .390, -.290]); B('spine', 'hips', [0, .470, -.090]); B('chest', 'spine', [0, .530, .110]); B('neck', 'chest', [0, .600, .300]); B('head', 'neck', HC + V(0, -.02, -.16) * H); B('jaw', 'head', HC + V(0, -.10, .02) * H)
TAIL = [(0, .385, -.440), (0, .315, -.560), (0, .250, -.680), (0, .225, -.800), (0, .250, -.910)]; K.tail = [V(*q) for q in TAIL]; q = 'hips'
for i in range(4): q = B(f'tail{i}', q, TAIL[i])
K.nk = [V(0, .600, .300)]; K.nb = K.nk[0]
AR = [V(.200, .460, .190), V(.262, .255, .120), V(.240, .070, .200)]; LG = [V(.155, .350, -.290), V(.215, .215, -.190), V(.195, .070, -.310)]
for n_, par_, J_ in (('f', 'chest', AR), ('b', 'hips', LG)):
    q = par_
    for k, j in zip('abc', J_): K.pair(n_ + k, q, j); q = n_ + k
# ============================================================ body: a wedge
E_ = lambda bn, q, r, k, R=None: b.ell(bn, V(*q), list(r), k, R)
E_('hips', (0, .370, -.300), (.170, .155, .165), .09); E_('spine', (0, .435, -.110), (.205, .195, .220), .12, rot(-22)); E_('chest', (0, .490, .110), (.265, .265, .230), .12)
E_('chest', (.110, .715, .120), (.140, .125, .170), .10, rot(-16)); E_('chest', (0, .360, .250), (.150, .130, .120), .10); b.cap('neck', V(0, .560, .180), V(0, .620, .400), .245, .240, .12)
E_('faR', (.215, .455, .170), (.095, .165, .125), .07); b.cap('faR', AR[0], AR[1], .098, .078, .06); b.cap('fbR', AR[1], AR[2], .080, .058, .05); E_('fbR', lerp(AR[1], AR[2], .30), (.080, .095, .078), .05)
E_('baR', (.158, .315, -.270), (.095, .145, .135), .06); b.cap('baR', LG[0], LG[1], .100, .072, .06); b.cap('bbR', LG[1], LG[2], .064, .046, .04)
TOE = []
for bn, W, s in (('fcR', AR[2], 1.), ('bcR', LG[2], .88)):
    b.ell(bn, W + V(0, -.022, .034), V(.078, .044, .082) * s, .035)
    for i, a in enumerate((-.62, -.20, .22, .64)): d = V(np.sin(a), 0, np.cos(a)); s0 = W + V(np.sin(a) * .070, -.018, .060 + .024 * np.cos(a)) * s; s1 = s0 + (d * .040 + V(0, .006, 0)) * s; s2 = s1 + (d * .026 + V(0, -.018, 0)) * s; b.cap(bn, s0, s1, .029 * s, .027 * s, .012); b.cap(bn, s1, s2, .027 * s, .021 * s, .006); TOE.append((bn, s2, unit(d + V(0, -.32, 0)), s))
TL, tb = smooth_tail(TAIL, (.084, .082, .066, .044, .014), n=50, root=((0, .385, -.370), .105))
# ============================================================ head: very broad behind, short and blunt in front
h = K.h; e, c = K._e, K._c; K.nz = .43
e('head', (0, .045, -.050), (.255, .205, .235), .08); e('head', (.165, -.060, .010), (.130, .165, .165), .08); c('head', (0, .040, .130), (0, .005, .310), .150, .098, .08); e('head', (.058, -.030, .285), (.074, .062, .100), .040); e('head', (0, .030, .398), (.050, .036, .030), .016)
c('jaw', (0, -.185, .020), (0, -.165, .275), .120, .088, .07); c('jaw', (.140, -.140, .000), (.075, -.165, .240), .085, .062, .06); e('jaw', (0, -.200, .315), (.070, .048, .046), .035)
MN = unit(V(0, .34, .115)); my_ = lambda z: -.092 - (z - .40) * .34 + 1.1 * np.maximum(0, .22 - z) ** 1.6   # the plane of the mouth rises towards its corners: a grin
b.slab('jaw', h(0, my_(.24), .24), h(0, my_(.46), .46), .196 * H, .170 * H, MN, .125, .014 * H, op=-1)   # half open
e('head', (.196, my_(.13) + .045, .135), (.050, .040, .045), .040)   # the cheek pushed up by the grin
AT, LK = (.152, .098, .205), unit(V(.56, .10, .82)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .026)), V(.058, .046, .034) * H, .030 * H, rot(0, 34, 0)); b.ell('head', h(*(a_ - LK * .040)), V(.056, .052, .046) * H, .012 * H, rot(0, 34, 0))
b.cap('head', h(.074, .134, .258), h(.146, .170, .228), .020 * H, .025 * H, .030 * H); b.cap('head', h(.146, .170, .228), h(.222, .128, .150), .025 * H, .014 * H, .030 * H)   # a heavy brow
b.cap('head', h(.092, .052, .262), h(.170, .048, .232), .010 * H, .012 * H, .022 * H)   # cheek under the eye, pushed up by the grin
EYES['guest'] = [(-1., -.14), (-.72, .36), (-.12, .58), (.52, .54), (1., .10), (.70, -.46), (.02, -.68), (-.66, -.54)]
K.look('guest', at=AT, look=tuple(LK), size=.052, top='#6a6a72', low='#e8e8ee', tilt=4, lid=0, slit=.42, tall=.44, iris=(.0, .0, .70), glow=.10, white='#33333a', lash='#0c0c10', pupil='#0a0a0c')
b.cut('head', h(.026, .024, .424), V(.013, .010, .016) * H, .006 * H, rot(0, 30, -20))
K.my = lambda P: K.hc[1] + H * my_((P[:, 2] - K.hc[2]) / H); K.mz = (9., 9.1); K.nos = []
K.freeze()
NL = catmull([V(0, .56, .15), V(0, .60, .30), HC], 60); BL = catmull([V(0, .58, .24), V(0, .50, .10), V(0, .44, -.16), V(0, .39, -.42), V(0, .39, -.52)], 80); K.nline, K.bline = NL, BL
# ============================================================ teeth, claws, ears, scars
K.pal('tooth', ['#b0b0b4', '#e6e6ea', '#f4f4f6'], rough=.35); K.pal('claw', ['#707076', '#a8a8b0', '#d8d8de'], rough=.35); K.pal('earin', ['#5e5e66', '#74747c', '#8a8a92'], rough=.9); K.pal('earout', ['#8c8c92', '#9a9aa0'], rough=.9); K.pal('scar', ['#a6a6ac', '#b2b2b8', '#a6a6ac'], rough=.6)
def fang(z, side, up, L_, r, out=.0, lean=0.):   # side -1, 1 as in the model; up: grows from the lower jaw
    y = my_(z) + (-.040 if up else .036); q, n = K.hit(h(0, y, .17), V(side * .9 * (.47 - z) / .10 if z < .40 else side * .30, 0, 1.) if z > .33 else V(side, 0, (z - .17) / .13), .4); q = q - n * (.026 - out) * H; s = 1. if up else -1.
    d = unit(V(side * (.10 + lean), s, .10)); K.hard2([q - d * .030 * H, q + d * .010 * H, q + (d * .6 + n * .06) * L_ * H, q + (d + n * -.05) * L_ * H], [r * .9 * H, r * H, r * .66 * H, .0012], 'tooth', 'jaw' if up else 'head', False, n=12, seg=12)
for sd in (1, -1):
    for z, L_, r in ((.418, .046, .010), (.385, .082, .018), (.335, .050, .014), (.290, .052, .015), (.245, .046, .014)): fang(z, sd, False, L_, r)
    for z, L_, r in ((.330, .046, .013), (.285, .046, .014), (.240, .040, .014)): fang(z, sd, True, L_, r)
fang(.360, 1, True, .150, .023, out=.016, lean=.30); fang(.360, -1, True, .055, .015)   # the one that never fits in
for bn, p, d, s in TOE: K.hard2([p - d * .014, p + d * .014 * s + V(0, .003, 0), p + d * .042 * s + V(0, -.002, 0), p + d * .064 * s + V(0, -.012, 0)], [.0130 * s, .0135 * s, .0085 * s, .0010], 'claw', bn, n=12, seg=10)
dish((.165, .165, -.040), (.268, .335, -.085), .098, (.42, .05, 1.), cup=.50, m=22, n=13, prof=([0, .15, .4, .68, .88, 1], [.72, .92, 1., .88, .58, .0]))
(v_, f_, uv_), i8, bone_, _ = K.parts.pop(); K.parts.append(((v_, f_, uv_), i8, bone_, False)); w_ = v_ * V(-1, 1, 1)
u_ = (w_ - h(-.165, .165, -.040)) / H; T_ = (w_ - K.hc) / H; m_ = T_[f_].mean(1)   # the other ear is torn: a piece is missing at the outer edge, a nick at the tip
bite = (np.hypot(m_[:, 0] + .312, (m_[:, 1] - .275)) < .062) | (np.hypot(m_[:, 0] + .245, (m_[:, 1] - .345)) < .026); K.parts.append(((w_, f_[~bite][:, ::-1], uv_), i8, bone_, False))
for (x0, z0), (x1, z1) in (((-.050, .285), (.030, .345)), ((-.062, .250), (.040, .315)), ((-.030, .225), (.052, .275))):   # three old scratches, across the bridge of the nose
    P_ = [K.hit(h(lerp(x0, x1, t), .0, lerp(z0, z1, t)), V(0, 1, .15), .3) for t in np.linspace(0, 1, 7)]; K.hard2([q + n * .0005 for q, n in P_], [.0008, .0024, .0030, .0032, .0030, .0022, .0006], 'scar', 'head', False, n=22, seg=8)
gape = lambda A, N, q, P: (smooth(.062, .040, np.abs(q[:, 1] - my_(q[:, 2]))) * smooth(.10, .13, q[:, 2]) * (np.abs(N @ MN) > .55), '#3a3a40', 0.)
nose = lambda A, N, q, P: (smooth(1.25, .95, np.linalg.norm((q - V(0, .030, .402)) / V(.056, .042, .038), axis=1)), '#55555c', 0.)
K.coat('#8e8e94', '#96969c', '#a0a0a6', 'fur', .010, .15, tone=.10, bellyw=.35, nose=None, mouthc='#3a3a40', rough=.9, marks=[gape, nose])
dk.ready()
# ============================================================ stance: planted, weight forward, one paw up as if on a log, the head a little askew
K.pose = dict(spine=[.02, .04, .0], chest=[.03, .06, .03], neck=[-.04, .10, .03], head=[.04, .14, -.13], jaw=[.0, .05, .08], tail0=[.05, .10, 0], tail1=[-.10, .16, 0], tail2=[-.16, .20, 0], tail3=[-.2, .20, 0])
limb_to(('faR', 'fbR', 'fcR'), V(.255, .240, .420), (.9, .1, -.5)); limb_to(('faL', 'fbL', 'fcL'), V(-.262, .070, .215), (-.6, .1, -.8)); limb_to(('baL', 'bbL', 'bcL'), V(-.210, .070, -.390), (-.5, 0, 1.)); limb_to(('baR', 'bbR', 'bcR'), V(.205, .070, -.260), (.5, 0, 1.))
for q in ('fcR', 'fcL', 'bcR', 'bcL'): K.pose[q] = dk.eul(dk.world(dk.par[q])[0].T)
if __name__ == '__main__': K.save(res=.0075, tris=60000)
