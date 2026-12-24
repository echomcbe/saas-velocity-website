"""ICE 4. Polar bear. ARKAURORA, the Breaker of Floes.
Power: the open lead behind his ribs, where the light of the sea wells up; it runs through every crack to the ridge on his shoulders, the slabs tear loose and hang in the air round him before they fly, Coat of Shards; where his paw comes down the ground breaks and tips up, Floe Breaker.
ONE IDEA: he is not a bear on the pack ice, he IS the pack ice. Under his coat there is no skin, there is black winter sea; his white fur drifts on it in floes, and when he strikes they slam shut.
WHAT CANNOT BE:
  * the leads between the floes are deeper than he is thick. Down there, behind the ribs, the sea itself is lit, and the light comes up through every crack when he is about to strike.
  * the water stays on him. It stands in the shape of a bear and does not run off; at the rump the last floes have already drifted loose.
HIS RING: a heavy collar of cracked blue ice, broken in one place and frozen together again, with a tuft of his fur in the join. The scar above his eye is the same: a crack through the floe of his brow, healed with brighter ice.
SHAPE MOTIF: the broken slab, straight edges and one missing corner. OUTLINE: a pressure ridge with legs. The slabs of the shoulders tower, the head hangs low in front of them, the back falls away.
FLOW: low nose, through the ring, up the slabs, then smaller and smaller pieces down to the drift behind him. COLOUR: moon white on petrol black, aqua where the ice goes under, and one ember far down in each eye.
WHY ICE: polar bears live on the frozen Arctic sea and nowhere else; without the floes there is no bear."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.optimize import fsolve
import kit as kit_, hero as hero_
GLOW = '#7ff5e6'
near_lead = lambda P: np.exp(-(np.linalg.norm((np.c_[np.abs(P[:, 0]), P[:, 1:]] - LC) * V(.8, 1, 1), axis=1) / .31) ** 2)          # how much of the light from the lead falls on a point
X_ = hexc
SOFTV = []
def soft_normals(v, f, _n=kit_.normals):
    """The roots of the locks are lit like the body under them, so the long hair starts in the coat instead of sitting on it."""
    n = _n(v, f)
    if SOFTV:
        q = np.vstack(SOFTV); d, j = cKDTree(q[:, :3]).query(v, workers=-1); m = d < 1e-7; g = grads(K.base, v[m]); w = (q[j[m], 3] * smooth(-.4, .3, (g * n[m]).sum(1)))[:, None]; q_ = g * w + n[m] * (1 - w); n[m] = q_ / (np.linalg.norm(q_, axis=1, keepdims=True) + 1e-9)
    return n
kit_.normals = soft_normals
CREAM, WARM, COOL, SHADE, SNOW, SNOWB, INK = [X_(q) for q in ('#f6f9ff', '#c3d3e8', '#6fa3bd', '#5d87a3', '#fdfeff', '#b9d3e8', '#06141d')]
def dense_unwrap(groups):
    """Texture density by region, each region cut free as a whole (the library enlarges the head with one hard cut that smears the triangles on it). Lives in this file only."""
    base = kit_.unwrap
    def f_(v, f, n, size):
        c = v[f].mean(1); g = np.full(len(f), len(groups)); sc = [k for k, _ in groups] + [1.]
        for i, (_, t) in list(enumerate(groups))[::-1]: g[t(c)] = i
        m = len(v); mi, f2, uv = base(np.concatenate([v * k for k in sc]), f + (g * m)[:, None], np.concatenate([n] * len(sc)), size); return mi % m, f2, uv
    kit_.unwrap = f_
def furcol(P, N):
    """Moon white above, pale blue in the folds, petrol where the water throws its colour back from below."""
    b = noise3(P, 3.2, 3); c = mix(CREAM * np.ones((len(P), 3)), WARM, smooth(.40, .70, b) * .50); c = mix(c, COOL, smooth(.25, -.75, N[:, 1]) * .62); return mix(c, COOL, smooth(.42, .05, P[:, 1]) * .34)
class Floe(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        k = p.get('kind'); n = len(t)
        if k == 'floe':      # t: 0 at the broken edge, 1 inside. His coat, laid on ice
            c = furcol(P, N); hh, rr, sh = fur(s, P, N, FSF, FFL, None, .055, 5, 5.0); c = c * (1 + .12 * (rr - .5))[:, None]; c = mix(c, c * X_('#a9c3da'), sh * .45); w = noise3(P, 40., 2) - .5; e = smooth(.55, .0, t + w * .5); c = mix(c, X_('#d5fbf6'), e * .55); li = near_lead(P); c = mix(c, X_('#9ffbee'), li * (.18 + .40 * e)); return c, hh * (1 - .7 * e), .78 - .30 * e, X_(GLOW) * (.05 * e + li * (.05 + .45 * e))[:, None]
        if k == 'edge':      # broken side of a floe, t: 0 under water, 1 at the top: glassy aqua, one thin line for every winter
            la = noise3(P, 9., 3) - .5; c = ramp(['#0c6f80', '#1fb3b5', '#6fe9de', '#d3fbf5', '#f6ffff'], np.clip(t * .95 + .30 * la, 0, 1)); ln = smooth(.80, .96, .5 + .5 * np.cos(t * 19 + 6 * la)); c = mix(c, X_('#e8fffb'), ln * .3); return c, .002 * la, np.full(n, .26), X_(GLOW) * (.26 * smooth(.9, .1, t) + .95 * near_lead(P))[:, None]
        if k == 'lamp': c = ramp(['#22cfc6', '#8ffcee', '#ffffff'], t); return c, 0 * t, np.full(n, .4), c * (1.9 * (.5 + .5 * t))[:, None]
        if k == 'hair':      # x: 0..1 across the lock, t: root to tip
            u = x * 2 - 1; st_ = (.5 + .5 * np.cos(u * 9.4 + 1.2 * np.sin(t * 5.))) ** .8; fine = noise3(np.c_[P[:, 0] * 60 + P[:, 2] * 60, P[:, 1] * 5, P[:, 2] * 60], 1., 2); g = grads(K.base, P); c = furcol(P, g); c = mix(c * X_('#b4cbdc'), c, smooth(-.10, .42, t)); c = mix(c, CREAM, .55 * smooth(.4, 1., t)); c = c * (.86 + .15 * st_ + .30 * (fine - .5) - .10 * smooth(.55, 1., np.abs(u)))[:, None]
            a, b = p['ice']; i_ = smooth(a, b, t + .10 * (st_ - .5) + .10 * (fine - .5)); ic = mix(X_('#7fb9e2'), X_('#d9f2ff'), smooth(b - .1, 1., t)); c = mix(c, ic, i_ * .85); fr = p.get('frost', 0.); c = mix(c, SNOW, fr * smooth(.2, .8, t)); return c, .0012 * st_ + .0012 * (fine - .5), .80 - .45 * i_, 0 * c
        if k == 'wall':      # broken edge of a floe: white and grainy above, blue below, one thin line for every winter
            la = noise3(np.c_[P[:, 0] * 1.2, t * 7, P[:, 2] * 1.2], 1., 3); f = N @ unit(V(.45, .60, .65)); c = ramp(['#07495e', '#128a9c', '#3fc9c8', '#a5f0e8', '#ecfffc'], np.clip(t * .94 + .24 * (la - .5), 0, 1)) * (1 + .28 * f)[:, None]; ln = smooth(.78, .96, .5 + .5 * np.cos(t * 30 + 4 * la)); c = mix(c, X_('#d3ecf9'), ln * .28); c = mix(c, X_('#eaf7ff'), .75 * smooth(.80, 1., x)); sn = smooth(.62, .78, N[:, 1] + .3 * (noise3(P, 13., 3) - .5)); c = mix(c, SNOW, sn)
            return c, .0025 * (la - .5), .24 + .5 * sn, X_('#1fc8c8') * (.10 * smooth(.6, .0, t) * (1 - sn))[:, None]
        if k == 'under': cr, r2, _ = cracks(P, .17, 9, .06, .016); w = noise3(P, 6., 3); c = ramp(['#041a26', '#0a4152', '#168393', '#58d2cf'], np.clip(.10 + .60 * w + .35 * (r2 - .5) + .30 * smooth(.3, 1., x), 0, 1)); c = mix(c, X_('#bff7ee'), cr * .5); return c, -.0015 * cr, np.full(n, .24), 0 * c
        if k == 'deck':      # the old top of the floe, swept clean by the wind: milky ice, long straight healed cracks. t: 0 at the root, 1 at the broken end
            f = N @ unit(V(.45, .60, .65)); ic = ramp(['#07465a', '#15818f', '#5cc6ca', '#c9f4f2'], np.clip(t * .80 + .55 * (noise3(P, 3.5, 3) - .5), 0, 1)) * (1 + .28 * f)[:, None]; cr, r2, _ = cracks(P, .24, 9, .06, .020); ic = ic * (1 + .20 * (r2 - .5))[:, None]; ic = mix(ic, X_('#eef9ff'), cr * .75); bu = smooth(.62, .70, noise3(P, 80., 2)) * smooth(.5, .62, noise3(P, 9., 2)); ic = mix(ic, X_('#e2f4ff'), bu * .45); du = smooth(.60, .72, noise3(P, 6., 3) + .10 * N[:, 1]); c = mix(ic, SNOW, du * .60); c = mix(c, X_('#f2fbff'), .80 * smooth(.86, 1., x)); return c, .003 * du - .0015 * cr, .20 + .5 * du, 0 * c
        if k == 'snow':      # snow the wind has worked on: long ridges from front to back, blue in the troughs, bare ice where it was blown away
            w = noise3(P, 9., 3); q_ = P + .05 * (noise3(P, 6., 2) - .5)[:, None] * V(1, 1, 0); rg = 1 - np.abs(2 * noise3(q_ * V(1, 1, .22), 15., 3) - 1); rg = smooth(.55, .98, rg); c = mix(SNOWB * np.ones((n, 3)), SNOW, smooth(-.45, .45, N[:, 1] + .5 * (w - .5))); c = mix(X_('#a9cfe8') * np.ones((n, 3)), c, .45 + .55 * rg); ba = smooth(.60, .70, noise3(P * V(1, 1, .6), 4.5, 3)); cr, r2, _ = cracks(P, .15, 5, .06, .016); c = mix(c, mix(X_('#4fc3cf') * np.ones((n, 3)), X_('#d6fbf8'), .35 + .65 * r2), ba * .80); c = mix(c, X_('#1f93a6'), cr * (.18 + .5 * ba)); return c, .006 * rg * (1 - ba) - .003 * cr - .003 * ba, .82 - .55 * ba, 0 * c
        if k == 'rim':       # x: distance from the join, 0..1. Water-worn: glassy and dark inside, milky outside
            f = N @ unit(V(.45, .60, .65)); la = noise3(P, 4., 3); c = ramp(['#0a3f78', '#1f74b8', '#4fb4dc', '#a9e6f2'], np.clip(.08 + .55 * t + .70 * (la - .5) + .30 * f, 0, 1)) * (1 + .34 * f)[:, None]; cr, r2, _ = cracks(P, .22, 3, .08, .022); c = c * (1 + .16 * (r2 - .5))[:, None]; c = mix(c, X_('#eaf8ff'), cr * .85); br = smooth(.055, .0, x + .02 * (noise3(P, 30., 2) - .5)); c = mix(c, X_('#d8f7ff'), .8 * br)
            sn = smooth(.52, .70, N[:, 1] + .5 * (noise3(P, 9., 3) - .5)); c = mix(c, SNOW, sn); return c, .007 * sn - .002 * cr + .004 * (noise3(P, 16., 3) - .5), .16 + .62 * sn, X_(GLOW) * (.55 * br * (1 - sn))[:, None]
        if k == 'join': c = mix(X_('#8fe0fb'), X_('#f4feff'), smooth(.1, .9, t)); return c, 0 * t, np.full(n, .14), X_(GLOW) * (p['glow'] * (1 - .55 * t))[:, None]
        return super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(s, P, N)
K = Floe('ice_04'); b = K.b; B = b.bone
def pal(n, kind, c=('#ffffff',), glow=0., **k): K.pal(n, list(c), glow=glow); K.pals[n].update(kind=kind, **k)
pal('hair', 'hair', ice=(1.3, 1.5)); pal('wet', 'hair', ice=(.56, .86)); pal('breath', 'hair', ice=(.70, 1.), frost=.8); pal('wall', 'wall'); pal('deck', 'deck'); pal('rim', 'rim'); pal('snow', 'snow'); pal('join', 'join', glow=.75); K.pal('claw', ['#0a3a4a', '#2f9fae', '#d9fffa']); pal('floe', 'floe'); pal('edge', 'edge'); pal('lamp', 'lamp'); pal('under', 'under'); K.pal('iron', ['#0a1016', '#20303a'])
rj = lambda a: K.r.uniform(-a, a)
# ================= body: everything weighs on the forehand; long low neck, huge shoulders, high round rump
H = K.H = 1.16; K.S, K.L, K.G, K.leg = 1.1, .5, .2, 1.; HC = K.hc = V(0, .83, 1.13); NK = [V(0, .96, .60), V(0, .91, .86)]; K.nk = NK; K.nb = NK[0]
TAIL = [V(0, .98, -.92), V(0, .90, -1.03), V(0, .80, -1.08)]; K.tail = TAIL
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .88, -.58]); B('spine', 'hips', [0, .92, -.16]); B('chest', 'spine', [0, .92, .24]); B('neck', 'chest', NK[0]); B('head', 'neck', HC + V(0, .02, -.16)); B('jaw', 'head', HC + V(0, -.09, .02) * H); B('tail0', 'hips', TAIL[0]); B('tail1', 'tail0', TAIL[1])
FR = [V(.270, .92, .32), V(.345, .56, .20), V(.325, .22, .37), V(.315, .085, .40)]; BK = [V(.200, .84, -.62), V(.300, .52, -.42), V(.275, .19, -.76), V(.280, .080, -.62)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.ell('chest', [0, .88, .26], [.385, .400, .400], .10); b.ell('chest', [0, 1.17, .14], [.260, .220, .320], .14); b.ell('chest', [.205, 1.06, .22], [.150, .240, .230], .10, rot(-14, 0, 18))                    # barrel, hump, shoulder blades
b.cap('spine', [0, .91, .12], [0, .90, -.44], .345, .335, .14); b.ell('spine', [0, .70, -.10], [.320, .250, .460], .12); b.ell('hips', [0, .88, -.60], [.335, .340, .335], .12); b.ell('hips', [0, 1.02, -.62], [.235, .200, .270], .14)
b.chain(['chest', 'neck', 'neck'], [V(0, .97, .34), NK[0], NK[1], HC + V(0, .005, -.10)], (.330, .258, .204, .170), .12); b.ell('chest', [0, .74, .52], [.225, .235, .185], .12)
# foreleg: round shoulder, thick upper arm, elbow, a forearm like a post, wrist bent a little inwards
b.ell('faR', [.300, .84, .32], [.175, .275, .235], .09, rot(-10, 0, 8)); b.cap('faR', FR[0], FR[1], .190, .142, .07); b.ell('faR', lerp(FR[0], FR[1], .62) + V(.004, 0, -.055), [.118, .180, .125], .06); b.ell('fbR', FR[1] + V(.010, .0, -.045), [.085, .085, .085], .05)
b.cap('fbR', FR[1], FR[2], .140, .112, .05); b.ell('fbR', lerp(FR[1], FR[2], .30) + V(.012, 0, .015), [.135, .170, .145], .05, align(FR[2] - FR[1])); b.cap('fcR', FR[2], FR[3], .112, .118, .05)
# hind leg: heavy thigh, low knee, short shin, the heel almost on the ground
b.ell('baR', [.235, .73, -.55], [.170, .290, .260], .09, rot(12, 0, 6)); b.cap('baR', BK[0], BK[1], .200, .135, .08); b.ell('bbR', BK[1] + V(.0, .0, .010), [.112, .110, .112], .05); b.cap('bbR', BK[1], BK[2], .130, .092, .05); b.ell('bbR', lerp(BK[1], BK[2], .35) + V(.004, -.02, -.02), [.112, .165, .118], .05, align(BK[2] - BK[1])); b.cap('bcR', BK[2], BK[3], .092, .100, .05)
def bearpaw(bone, j, k, turn, long_):
    """A snowshoe: one wide pad, five short toes in a shallow arc, turned inwards; blunt black claws that hold on ice."""
    R = rot(0, turn); c = V(j[0], .064 * k, j[2] + .045 * long_); b.ell(bone, c, V(.132, .070, .150 * long_) * k, .035, R); b.ell(bone, c + V(0, .040, -.035) * k, V(.104, .070, .118 * long_) * k, .040, R)
    for i in range(5):
        a = (i - 2) / 2; d = R @ unit(V(a * .30, 0, 1)); p = c + R @ (V(a * .108, -.004, (.118 - .036 * a * a) * long_) * k); b.ell(bone, p, V(.0305, .050, .058) * k, .007, rot(0, turn + a * 15)); q = p + (d * .040 + V(0, -.018, 0)) * k; b.ell(bone, q, V(.0300, .038, .038) * k, .007, rot(0, turn + a * 15)); q = q + (d * .024 + V(0, .012, 0)) * k; K.hard2([q - d * .014 * k, q + (d * .012 + V(0, .003, 0)) * k, q + (d * .026 - V(0, .009, 0)) * k, q + (d * .034 - V(0, .024, 0)) * k], np.array([.0165, .0155, .0110, .0030]) * k, 'claw', bone, n=10, seg=10)
    for i in range(4): a = (i - 1.5) / 2; b.cut(bone, c + R @ (V(a * .110, .040, (.150 - .030 * a * a) * long_) * k), V(.0050, .034, .058) * k, .012, rot(22, turn + a * 15))
bearpaw('fcR', FR[3], 1.24, -13, 1.); bearpaw('bcR', BK[3], 1.08, -10, 1.22)
b.chain(['tail0', 'tail1'], TAIL, (.085, .062, .034), .06)
LC, LR = V(.300, .800, -.165), V(.215, .200, .190); b.cut('spine', LC, LR, .035)                                                          # the big lead behind the ribs: a hole down into the sea
# ================= head: a long flat wedge, small for him. Straight line from the forehead to the nose
c, e = K._c, K._e; h = K.h; K.nz = .37
e('head', (0, .022, -.050), (.142, .122, .168), .05); e('head', (0, .070, .040), (.098, .056, .120), .06); e('head', (.092, -.030, .000), (.074, .092, .112), .06)                                       # skull, flat forehead, cheek muscle
c('head', (0, .008, .090), (0, -.026, .262), .108, .078, .05); c('head', (0, .058, .090), (0, .012, .290), .050, .042, .04); e('head', (.044, -.046, .258), (.048, .042, .078), .025); e('head', (0, -.018, .312), (.058, .048, .044), .022)   # muzzle, nose bridge, lips
e('jaw', (0, -.108, .080), (.078, .048, .130), .05); c('jaw', (0, -.108, .130), (0, -.106, .232), .052, .034, .03)
c('head', (.050, .066, .140), (.112, .070, .058), .020, .022, .030); c('head', (.062, .000, .150), (.112, -.006, .075), .016, .020, .030)                                                               # bone of the brow, cheekbone: the eye lies between them
AT, LK = (.0900, .0400, .1120), unit(V(.56, .04, .82)); a_ = np.array(AT); yw = 34
b.cut('head', h(*(a_ + LK * .024)), V(.082, .064, .036) * H, .028 * H, rot(0, yw, 4)); b.ell('head', h(*(a_ - LK * .034)), V(.068, .064, .058) * H, .010 * H, rot(0, yw, 0))
EYES['nanuq'] = [(-1.00, -.34), (-.70, .18), (-.12, .46), (.48, .46), (.98, .12), (.82, -.38), (.18, -.68), (-.56, -.66)]
K.look('nanuq', at=AT, look=tuple(LK), size=.0690, top='#0e6f86', low='#aefcf2', tilt=5, lid=0, slit=.42, tall=.42, iris=(.00, -.08, .86), glow=.55)
def lid(rng, off, r, d_, k):
    """Rolls of skin that follow the outline of the eye."""
    q = K.dec[0]; p = catmull([(*EYES['nanuq'][i], 0) for i in rng], 9)[:, :2]; o = q['o'] + (q['u'] * p[:, :1] * 1.08 + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_
    for i in range(8): b.cap('head', o[i], o[i + 1], r * (1 - .40 * abs(i - 4) / 4), r * (1 - .40 * abs(i - 3) / 4), k)
lid((0, 1, 2, 3, 4), .30, .0140, .002, .014); lid((0, 7, 6, 5, 4), -.26, .0075, -.003, .010)
MX, MY = [0, .018, .040, .066, .095, .130], [-.068, -.082, -.100, -.122, -.144, -.164]; lipy = lambda x_: np.interp(np.abs(x_), MX, MY)
for x_ in (): b.cut('jaw', h(x_, lipy(x_), .215), V(.0066, .0032, .140) * H, .006 * H, rot(3, 0, np.degrees(np.arctan2(lipy(x_ + .004) - lipy(max(x_ - .004, 0)), .008))))
K.my = lambda P: K.hc[1] + H * lipy(P[:, 0] / H); K.mz = (.10, .36)
b.ell('head', h(0, .002, .352), V(.0480, .0330, .0240) * H, .008 * H, rot(-14)); b.cut('head', h(.0205, -.002, .377), V(.0100, .0080, .0140) * H, .005 * H, rot(0, 26, -26)); b.cut('head', h(0, -.040, .368), V(.0022, .024, .016) * H, .006 * H)      # broad black nose, nostrils, the split of the lip
ER = rot(-8, 24, -26); b.ell('head', h(.146, .196, -.094), V(.068, .092, .036) * H, .016 * H, ER); b.cut('head', h(.159, .208, -.052), V(.045, .062, .026) * H, .010 * H, ER)                          # small round ears
K.nline = catmull([V(0, .97, .34), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0], V(0, .95, .10), V(0, .92, -.45), TAIL[0]], 60)
K.freeze()
from eyes import alive
def eye_paint(x, y, shape, top='', low='', pupil='', lash='', white=None, slit=.4, tall=.4, iris=(0, 0, .6), edge=.13, glow=.6, spark=1.):
    """The eye is a breathing hole: a rim of cracked pale ice, black water in it, and far down one ember that has not gone out in eleven hours of waiting."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = iris; r = np.hypot(x - ix, y - iy) / ir; a = np.arctan2(y - iy, x - ix); W = mix(np.broadcast_to(X_('#04222e'), n + (3,)), X_('#0f6474'), smooth(.4, -.6, y)); nz = noise3(np.c_[np.cos(a).ravel() * 3, np.sin(a).ravel() * 3, r.ravel() * 1.2], 1., 2).reshape(n) - .5
    ck = np.abs((a / 6.283 * 11 + 1.3 * nz + .5 * np.sin(a * 3)) % 1 - .5) * 2; ck = smooth(.86, .97, ck) * smooth(.40, .60, r); g = mix(mix(np.broadcast_to(X_('#5ef0e2'), n + (3,)), X_('#b4f6f0'), smooth(.44, .66, r)), X_('#2aa9b8'), smooth(.76, .98, r)); g = mix(g, X_('#0a5868'), ck * .75); g = g * (1 - .30 * smooth(-.05, .55, y - iy))[..., None]; edge = .075; im = smooth(1.04, .96, r + .05 * nz); c = mix(W, g, im); e = g * (im * glow)[..., None]
    pr = r / slit * (1 + .12 * nz); pm = smooth(1.08, .92, pr); c = mix(c, X_('#021018'), pm); e = e * (1 - pm)[..., None]; lx = np.hypot((x - ix - .02) / (.075 * ir), (y - iy + .17 * ir) / (.080 * ir)); lm = np.exp(-lx ** 2) * pm; hl = np.exp(-(lx / 1.6) ** 2) * pm; c = mix(c, X_('#ff9a3a'), hl * .55); c = mix(c, X_('#ffe9b8'), lm); e = e + X_('#ff9a3a') * (hl * .45)[..., None] + X_('#ffe0a0') * lm[..., None]
    sh = smooth(-.36, .02, d) * smooth(-.05, .30, y); c = c * (1 - .50 * sh)[..., None]; e = e * (1 - .5 * sh)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X_('#083040'), c.shape), c, inn); e = e * inn[..., None]; up = edge * (.50 + .70 * smooth(-.25, .25, y)); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=iris, pupil=(slit, slit), calm=0.7, edge=edge)          # eyes.py: depth, soft pupil, shadow of the lid, wet rim
hero_.eye_paint = eye_paint
# ================= tools
def add(v, f, tt, xx, pal_, bone, mirror=False): K.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.asarray(tt, float) + 2 * K.T(pal_), np.asarray(xx, float)]), 8, bone, mirror))
def hank(p, d, n, L_, w, bone, pal_, sway=.0, ph=0., lift=.04, grav=.9, th=.22, mirror=True, m=8, soft=.95, W_=(.66, 1., .94, .64, .32, .0)):
    """One lock of long hair: three strands side by side, wide at the root, running to a point."""
    p = np.asarray(p, float); n = unit(np.asarray(n, float)); d = unit(V(*d)); C = [p - n * .020 - d * .02]; t = np.linspace(0, 1, m); q0 = unit(np.cross(d, n))
    for i in range(1, m): g = unit(lerp(d, V(0, -1, 0), smooth(0, .55, t[i]) * grav)); C.append(C[-1] + g * L_ / (m - 1))
    C = np.array(C) + n * (lift * L_ * np.sin(np.pi * np.clip(t * 1.05, 0, 1)) ** .8)[:, None] + q0 * (sway * L_ * np.sin(ph + t * 3.6) * t ** .8)[:, None]; C[:, 1] = np.maximum(C[:, 1], .012); T = unit3(np.gradient(C, axis=0)); R = np.interp(t, [0, .14, .38, .70, .90, 1.], W_) * w
    X = np.array([-1, -.64, -.32, 0, .32, .64, 1.]); Y = np.array([0, .66, .46, 1., .46, .66, 0]); v, tt, xx, so = [], [], [], []
    for i in range(m - 1):
        nn = unit(n - T[i] * np.dot(n, T[i])); q = np.cross(T[i], nn)
        for x_, y_ in zip(X, Y): v.append(C[i] + q * x_ * R[i] + nn * y_ * R[i] * th); xx.append(x_ * .5 + .5)
        for x_, y_ in ((-1, 0), (0, -.25), (1, 0)): v.append(C[i] + q * x_ * R[i] + nn * (y_ * R[i] * th - 2e-5)); xx.append(.10)
        tt += [t[i]] * 10; so += [soft * smooth(.95, .25, t[i])] * 10
    v += [C[-1], C[-1] - n * 2e-5]; tt += [1., 1.]; xx += [.5, .1]; so += [0, 0]; f = []; E_ = (m - 1) * 10
    for i in range(m - 2):
        o = i * 10
        for j in range(6): f += [[o + j, o + 10 + j, o + j + 1], [o + j + 1, o + 10 + j, o + 11 + j]]
        for j in (7, 8): f += [[o + j, o + j + 1, o + 10 + j], [o + j + 1, o + 11 + j, o + 10 + j]]
    o = (m - 2) * 10; f += [[o + j, E_, o + j + 1] for j in range(6)] + [[o + j, o + j + 1, E_ + 1] for j in (7, 8)]; v, f = np.array(v), np.array(f); g = v[f[6]]; f = f if np.dot(np.cross(g[1] - g[0], g[2] - g[0]), n) > 0 else f[:, ::-1]
    add(v, f, tt, xx, pal_, bone, mirror); so = np.array(so)[:, None]; SOFTV.append(np.c_[v, so]); SOFTV.append(np.c_[v * V(-1, 1, 1), so]) if mirror else None
def facet(V_, tt, xx, pal_, bone, mid):
    """Loose triangles with sharp edges, turned outward from `mid`."""
    v = np.array(V_); f = np.arange(len(v)).reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = (nn * (v[f].mean(1) - mid)).sum(1) < 0; f[fl] = f[fl][:, ::-1]; add(v, f, tt, xx, pal_, bone)
bone_at = lambda z: 'chest' if z > .02 else 'spine' if z > -.36 else 'hips'
SHAPES = [[(-.36, -.1), (-.50, .55), (-.24, 1.0), (.08, .80), (.54, .94), (.44, -.1)], [(-.42, -.1), (-.54, .78), (.0, 1.04), (.50, .52), (.36, -.1)], [(-.40, -.1), (-.48, .44), (-.32, .60), (-.12, 1.05), (.48, .74), (.42, -.1)], [(-.34, -.1), (-.54, .40), (-.42, 1.0), (.26, .88), (.32, .54), (.54, .44), (.40, -.1)]]
def slab_(O, up, y0, y1, bone, tf):
    """A flat piece of ice with chamfered edges. O: outline, tf: position along the slab for the colour of the top."""
    mid = O.mean(0); m = len(O); jt = 1 + K.r.uniform(-.04, .04, (4, m)); ring_ = lambda i, q, y: mid + (O - mid) * (q * jt[i])[:, None] + up * (y0 + (y1 - y0) * y); R = [ring_(0, .84, 0.), ring_(1, .97, .26), ring_(2, 1.0, .80), ring_(3, .91, 1.)]; tv = (0., .30, .84, 1.); vv, tt, xx = [], [], []
    for i in range(3):
        for j in range(m):
            g = (j + 1) % m; A0, A1, B0, B1 = R[i][j], R[i][g], R[i + 1][j], R[i + 1][g]; cs = (0., .5, 1.) if i < 2 else (0., 1.)      # light runs along the corners and along the upper edge
            for q0, q1 in zip(cs[:-1], cs[1:]):
                ex = lambda q: 1. if i == 2 else (.86 if q in (0., 1.) else 0.); a0, a1, b0, b1 = lerp(A0, A1, q0), lerp(A0, A1, q1), lerp(B0, B1, q0), lerp(B0, B1, q1); vv += [a0, a1, b1, a0, b1, b0]; tt += [tv[i], tv[i], tv[i + 1], tv[i], tv[i + 1], tv[i + 1]]; xx += [ex(q0), ex(q1), ex(q1), ex(q0), ex(q1), ex(q0)]
    lo = R[0].mean(0)
    for j in range(m): vv += [R[0][j], R[0][(j + 1) % m], lo]; tt += [0, 0, 0]; xx += [1, 1, 0]
    k_ = 3 * m; facet(vv[:-k_], tt[:-k_], xx[:-k_], 'wall', bone, mid + up * (y0 + y1) / 2); facet(vv[-k_:], tt[-k_:], xx[-k_:], 'under', bone, mid + up * (y0 + y1) / 2); vv, xx = [], []; hi = R[3].mean(0) + up * .02 * (y1 - y0); R1 = hi + (R[3] - hi) * .80
    for j in range(m): g = (j + 1) % m; vv += [R[3][j], R[3][g], R1[g], R[3][j], R1[g], R1[j], R1[j], R1[g], hi]; xx += [1, 1, 0, 1, 0, 0, 0, 0, 0]
    facet(vv, [tf(q) for q in vv], xx, 'deck', bone, mid - up * .5)
def clip(S_, yc, sl):
    """The part of an outline that is snowed over: everything below the line y = yc + sl * x."""
    o = []; g = lambda q: q[1] - yc - sl * q[0]
    for a, c_ in zip(S_, S_[1:] + S_[:1]):
        if g(a) <= 0: o.append(a)
        if g(a) * g(c_) < 0: u_ = g(a) / (g(a) - g(c_)); o.append((lerp(a[0], c_[0], u_), lerp(a[1], c_[1], u_)))
    return o
def pillow(O, up, k, bone, S_=20):
    """Snow lying on a flat piece: soft, thicker in the middle, hanging a little over the edge."""
    m = len(O); cl = catmull(np.vstack([O, O[:1]]), S_ + 1)[:-1]; lin = np.array([lerp(O[int(q / S_ * m)], O[(int(q / S_ * m) + 1) % m], q / S_ * m % 1) for q in range(S_)]); R = lerp(lin, cl, .55); o = R.mean(0); sg = K.r.uniform(.5, 1.5, S_); sg = (sg + np.roll(sg, 1)) / 2; v = np.vstack([o + (R - o) * .90 - up * k * .5, o + (R - o) * 1.0 - up * (k * .35 * sg)[:, None], o + (R - o) * 1.01 + up * k * .25, o + (R - o) * .93 + up * k * .75, o + (R - o) * .60 + up * k * 1.05, [o + up * k * 1.15]])
    f = np.array([q for a in range(4) for j in range(S_) for q in ([a * S_ + j, a * S_ + (j + 1) % S_, a * S_ + S_ + j], [a * S_ + (j + 1) % S_, a * S_ + S_ + (j + 1) % S_, a * S_ + S_ + j])] + [[4 * S_ + j, 4 * S_ + (j + 1) % S_, 5 * S_] for j in range(S_)]); g = v[f[-1]]; f = f if np.dot(np.cross(g[1] - g[0], g[2] - g[0]), up) > 0 else f[:, ::-1]; add(v, f, np.zeros(len(v)), np.zeros(len(v)), 'snow', bone)
def floe(p, n, w, l_, th, lift, roll, bone, k, turn=0.):
    """One slab. Its front end is frozen into the coat, its broken end is pushed up (lift, degrees). Big ones carry a second, thinner layer: floes that slid over each other."""
    n = unit(np.asarray(n, float)); bk = V(p[0] * .60, .34, -1.); bk = unit(bk - n * np.dot(bk, n)); s_ = np.cross(n, bk); a = np.radians(turn); bk, s_ = bk * np.cos(a) + s_ * np.sin(a), s_ * np.cos(a) - bk * np.sin(a); a = np.radians(lift); al, up = bk * np.cos(a) + n * np.sin(a), n * np.cos(a) - bk * np.sin(a); a = np.radians(roll); s_, up = s_ * np.cos(a) + up * np.sin(a), up * np.cos(a) - s_ * np.sin(a)
    sg = -1 if k % 2 else 1; out = lambda S_, w_, l__: np.array([p + s_ * sg * (x_ + rj(.03)) * w_ + al * (y_ + rj(.03)) * l__ for x_, y_ in S_]); tf = lambda q: float(np.clip(np.dot(q - p, al) / l_, 0, 1)); slab_(out(SHAPES[k % 4], w, l_), up, -.62 * th, .42 * th, bone, tf)
    two = w > .36; S2 = SHAPES[(k + 1) % 4] if two else SHAPES[k % 4]
    if two: slab_(out(S2, w * .82, l_ * .66) + s_ * rj(.05) * w, up, .36 * th, .84 * th, bone, lambda q: tf(q) * .8)
    q_ = np.array([p + s_ * sg * x_ * w * (.80 if two else .97) + al * y_ * l_ * (.66 if two else .98) for x_, y_ in clip(S2, K.r.uniform(.56, .80), rj(.7))]); pillow(q_ + up * (.86 if two else .44) * th, up, .020 * (w / .3) ** .5, bone)
    return p, up, al, s_
AX = lambda z: V(0, np.interp(z, [-.7, -.3, .1, .5], [.92, .92, .93, .95]), z)
EY = K.dec[0]; SCAR = catmull([h(*q) for q in ((.022, .176, .000), (.038, .148, .050), (.060, .112, .092), (.080, .080, .112))], 60); SK_ = cKDTree(SCAR)
# ================= THE COAT: the skin of a bear, broken into floes
def surf(s_, lo, hi):
    v, f = polygonise(K.base, lo, hi, s_); v, f = v.astype(float), f.astype(np.int64); n = grads(K.base, v); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f[:, ::-1] if (g * n[f].mean(1)).sum() < 0 else f; return v, f, n
BD, HD = surf(.034, [-.75, -.03, -1.35], [.75, 1.55, 1.10]), surf(.0138, [-.40, .50, .82], [.40, 1.20, 1.70]); r = K.r
def size_(p):
    """Big floes on the back and the shoulders, small ones where he moves."""
    leg = p[1] < .62; z = p[2]; s_ = np.interp(z, [-1., -.6, -.1, .3, .62, .8], [.105, .150, .190, .230, .150, .110]); return np.interp(p[1], [0, .12, .30, .62, .75], [.060, .070, .100, .135, 1.]) if p[1] < .62 else s_ * np.interp(p[1], [.62, .9], [.85, 1.])
SEED, SB, SFINE = [], [], []
for q in ((0, .115, -.040), (.085, .110, -.125), (-.085, .110, -.125), (0, .010, .250), (.120, -.040, .030), (-.120, -.040, .030), (0, -.150, .200), (0, -.165, .0)): SEED.append(h(*q)); SB.append('jaw' if q[1] < -.12 else 'head'); SFINE.append(True)
SEED = [HD[0][np.argmin(np.linalg.norm(HD[0] - q, axis=1))] for q in SEED]; NHEAD = len(SEED); RS = [.05] * NHEAD
for J, k_, tn, lg in ((FR[3], 1.24, -13, 1.), (BK[3], 1.08, -10, 1.22)):                                                                          # one small floe for every toe, one for the back of the foot
    c_ = V(J[0], .064 * k_, J[2] + .045 * lg); R_t = rot(0, tn)
    for sx in (1, -1):
        for a in (-1, -.5, 0, .5, 1): q = c_ + R_t @ (V(a * .112, .040, (.142 - .036 * a * a) * lg) * k_); SEED.append(q * V(sx, 1, 1)); RS.append(.050); SFINE.append(False)
        SEED.append((c_ + R_t @ V(0, .080, -.03)) * V(sx, 1, 1)); RS.append(.10); SFINE.append(False)
def onskin(q): return BD[0][np.argmin(np.linalg.norm(BD[0] - q, axis=1))]
for sx in (1, -1):                                                                                                                              # the legs: every plate has its place, so they bend where he bends
    for q, w in (((.50, .84, .36), .30), ((.42, .60, .46), .17), ((.47, .60, .16), .17), ((.20, .62, .30), .16), ((.42, .36, .42), .15), ((.44, .34, .22), .14), ((.23, .36, .34), .14), ((.40, .185, .40), .10), ((.24, .18, .36), .09), ((.44, .80, -.62), .30), ((.36, .52, -.30), .17), ((.42, .48, -.56), .16), ((.16, .56, -.52), .16), ((.38, .30, -.60), .14), ((.34, .22, -.86), .10), ((.18, .30, -.66), .12), ((.36, .17, -.66), .09)):
        q = V(sx * q[0], q[1], q[2]) + r.normal(size=3) * .012; SEED.append(onskin(q)); RS.append(w); SFINE.append(False)
for lo_, hi_, tries in ((1.45, 1.75, 400), (.85, 1.15, 3000)):                                                                                  # the trunk: great plates first, then the ones between
    for j in r.permutation(len(BD[0]))[:tries]:
        p = BD[0][j]
        if np.linalg.norm(p - HC) < .30 or p[2] > .95 or p[1] < .60 or (p[1] < .74 and abs(p[0]) > .2 and abs(p[2] + .1) > .25): continue
        s_ = size_(p) * r.uniform(lo_, hi_)
        if all(np.linalg.norm(p - q) > (s_ + w) * .62 for q, w in zip(SEED, RS)): SEED.append(p); RS.append(s_); SFINE.append(False)
SEED = np.array(SEED); RS = np.array(RS); WP = .30; BN = [q[0] for q in b.bones]; SIDE_ = np.array([[({q: i for i, q in enumerate(BN)})[(q[:-1] + c) if q[-1] in 'LR' and q[:-1] + 'R' in BN else q] for c in 'LR'] for q in BN]); SW = skin(K.base, SEED, len(BN), SIDE_); SB += [BN[int(np.argmax(w))] for w in SW[NHEAD:]]; ST_ = cKDTree(SEED)
def lead(P):
    """Half width of the water between two floes: tight joints in front, wide open leads behind and round the big hole."""
    w = noise3(P, 2.4, 2); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; big = smooth(1.55, .80, np.linalg.norm((A - LC) / (LR * V(1, .95, .85)), axis=1)); z = P[:, 2]; hd = np.linalg.norm(P - HC, axis=1); tr_ = smooth(.55, .75, P[:, 1]); base = .0070 + (.012 + .026 * tr_) * smooth(.42, .68, w) + .016 * tr_ * smooth(.0, -.8, z); base = lerp(base, .0040, smooth(.42, .28, hd)); return base + .15 * big ** 1.5 * (hd > .5)
def cellf(P, i, nn=14):
    """Signed distance to the border of floe i, straight like broken ice."""
    d, j = ST_.query(SEED[i], k=nn + 12); q = np.full(len(P), 9.)
    for k in j:
        if k != i: v = SEED[k] - SEED[i]; L_ = np.linalg.norm(v) + 1e-9; q = np.minimum(q, L_ / 2 + (RS[i] ** 2 - RS[k] ** 2) * WP / (2 * L_) - (P - SEED[i]) @ v / L_)
    return q
def earhole(P): m = K.hp(P); return (np.linalg.norm((np.c_[np.abs(m[:, 0]), m[:, 1], m[:, 2]] - V(.152, .214, -.090)) / V(.122, .128, .104), axis=1) - 1) * .09          # no floe grows over the ears
def holes(P):
    """Openings that belong to the face: eyes, nose, mouth, the healed crack."""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = A - EY['o']; u, v = d @ EY['u'] / EY['z'], d @ EY['v'] / EY['z']; q = (np.hypot(u / 1.14, (v + .09 - .06 * u) / .78) - 1) * EY['z'] * .85; q = np.where(np.abs(d @ EY['d']) > .09, 9., q); m = K.hp(P); x, y, z = np.abs(m[:, 0]), m[:, 1], m[:, 2]; no = (np.linalg.norm((np.c_[x, y, z] - V(0, .002, .360)) / V(.058, .042, .046), axis=1) - 1) * .045; s_, _ = SK_.query(P); return np.minimum(np.minimum(q, no), np.minimum(earhole(P), np.where(P[:, 0] > 0, s_ - .0125, 9.)))          # the mouth needs no cut: it is the crack between the floe of the muzzle and the floe of the jaw
def FSF(p): return np.where(np.linalg.norm(p - HC, axis=1) < .36, .017, np.where(p[:, 1] < .60, .027, .036))
def FFL(p, n_):
    nk = smooth(.45, .75, p[:, 2])[:, None]; leg = smooth(.62, .45, p[:, 1])[:, None]; f_ = np.c_[p[:, 0] * .3, np.full(len(p), -.25), np.full(len(p), -1.)] * (1 - leg) + np.c_[p[:, 0] * 0, np.full(len(p), -1.), np.full(len(p), -.15)] * leg; r_ = (p - h(0, -.03, .42)) * V(1.2, .8, 1.); return unit3(f_ * (1 - nk) + r_ / (np.linalg.norm(r_, axis=1, keepdims=True) + 1e-6) * nk)
ALIVE = np.zeros(len(SEED)); TOPS, EDGES, FL_INFO = {}, {}, []; NORB = [0]
def put(D_, bone, v, f, t): a = D_.setdefault(bone, [[], [], [], 0]); a[0].append(v); a[1].append(f + a[3]); a[2].append(t); a[3] += len(v)
def one_floe(i):
    fine = SFINE[i]; V_, F_, N_ = HD if fine else BD; c0 = SEED[i]; rad = .34 if fine else .62; near = np.linalg.norm(V_ - c0, axis=1) < rad; T_ = F_[near[F_].all(1)]
    if not len(T_): return
    us, inv = np.unique(T_, return_inverse=True); T_ = inv.reshape(-1, 3); P, N = V_[us], N_[us]; q = cellf(P, i) - lead(P)
    q = np.minimum(q, holes(P) if fine else earhole(P))
    q = np.where((N @ N[np.argmin(np.linalg.norm(P - c0, axis=1))] < (-.6 if fine or c0[1] < .17 else -.25)), -.02, q); q[np.abs(q) < 1e-5] = 1e-5; ins = q > 0
    if ins.sum() < 3: return
    pts, nor, qv, em, tr, seg = list(P), list(N), list(q), {}, [], []
    def ed(a, c_):
        k = (min(a, c_), max(a, c_))
        if k not in em: u_ = q[a] / (q[a] - q[c_]); em[k] = len(pts); pts.append(lerp(P[a], P[c_], u_)); nor.append(unit(lerp(N[a], N[c_], u_))); qv.append(0.)
        return em[k]
    for t in T_:
        k = ins[t].sum()
        if k == 3: tr.append(tuple(t))
        elif k: s_ = int(np.argmax(ins[t] == (k == 1))); a, b_, c_ = t[s_], t[(s_ + 1) % 3], t[(s_ + 2) % 3]; e1, e2 = ed(a, b_), ed(a, c_); (tr.append((a, e1, e2)), seg.append((e1, e2))) if k == 1 else (tr.append((e1, b_, c_)), tr.append((e1, c_, e2)), seg.append((e2, e1)))
    tr = np.array(tr); pts, nor, qv = np.array(pts), np.array(nor), np.array(qv); us, inv = np.unique(np.r_[tr.ravel(), np.array(seg).ravel()] if seg else tr.ravel(), return_inverse=True); nt = len(tr) * 3; tr, seg = inv[:nt].reshape(-1, 3), inv[nt:].reshape(-1, 2); pts, nor, qv = pts[us], nor[us], qv[us]; area = np.linalg.norm(np.cross(pts[tr[:, 1]] - pts[tr[:, 0]], pts[tr[:, 2]] - pts[tr[:, 0]]), axis=1).sum() / 2; R_ = np.sqrt(area / np.pi); m = unit(nor.mean(0)); o_ = pts.mean(0)
    if R_ < (.012 if fine else .016): return
    ALIVE[i] = 1
    th = np.clip(.26 * R_, .010, .050) if not fine else np.clip(.15 * R_, .006, .013); th = min(th, .016) if c0[1] < .17 else th; lf = .004 if fine else .006 + .012 * r.uniform() + .16 * max(0, R_ - .06) * smooth(.55, .9, c0[1]); er = .009 if fine else .022; t = np.clip(qv / (er * 2.2), 0, 1); dome = lerp(.62, 1., np.clip(qv / er, 0, 1) ** .6)
    top = pts + nor * (lf + th * dome)[:, None]; bot = pts + nor * (lf - th * .30) - unit3(pts - o_ + 1e-9) * .10 * th; bone = SB[i]
    if not fine:                                                                                                                              # a floe never lies quite level
        w = np.cross(m, unit(r.normal(size=3))); a = r.uniform(-1, 1) * np.radians(5 if R_ > .07 else 3); Q = np.eye(3) + np.sin(a) * np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]]); top, bot = o_ + (top - o_) @ Q.T, o_ + (bot - o_) @ Q.T
        if R_ > .088 and c0[1] > .72 and bone in ('chest', 'spine', 'hips') and NORB[0] < 14: nb_ = f'orb{NORB[0]}'; NORB[0] += 1; B(nb_, bone, o_ + m * (lf + th)); bone = nb_
    bot[:, 1] = np.maximum(bot[:, 1], .003); top[:, 1] = np.maximum(top[:, 1], .004); put(TOPS, bone, top, tr, t); e = seg; n_ = len(e); vv = np.concatenate([top[e[:, 0]], top[e[:, 1]], bot[e[:, 1]], bot[e[:, 0]]]); I_ = np.arange(n_); f = np.concatenate([np.c_[I_, I_ + 2 * n_, I_ + n_], np.c_[I_, I_ + 3 * n_, I_ + 2 * n_]]); put(EDGES, bone, vv, f, np.r_[np.ones(2 * n_), np.zeros(2 * n_)]); FL_INFO.append((bone, o_, m, R_, lf + th, top[np.unique(e)], fine))
for i in range(len(SEED)): one_floe(i)
for D_, pn in ((TOPS, 'floe'), (EDGES, 'edge')):
    for bn, (v, f, t, _) in D_.items(): t = np.concatenate(t); add(np.concatenate(v), np.concatenate(f), np.clip(t, 0, .999), np.zeros(len(t)), pn, bn)
print('floes', len(FL_INFO), 'free', NORB[0], 'triangles', sum(len(np.concatenate(q[1])) for D_ in (TOPS, EDGES) for q in D_.values()))
TF = {}
def tuft(p, d, n, L_, w, bn, up=.05):
    """A small three-sided lock of fur."""
    d = unit(np.asarray(d, float)); n = unit(n - d * (n @ d)); q = np.cross(d, n); c1 = p + d * L_ * .50 + n * L_ * up; tp = p + d * L_ - V(0, .16 * L_, 0) * (n[1] < .8) + n * L_ * up * .6; v = [p - q * w, p + n * w * .24, p + q * w, c1 - q * w * .72, c1 + n * w * .20, c1 + q * w * .72, tp]; a = TF.setdefault(bn, [[], [], 0]); a[0] += v; a[1] += [[x_ + a[2] for x_ in t] for t in ((0, 3, 1), (1, 3, 4), (1, 4, 2), (2, 4, 5), (3, 6, 4), (4, 6, 5), (0, 5, 3), (0, 2, 5), (3, 5, 6))]; a[2] += 7; SOFTV.append(np.c_[np.array(v), np.full(7, .97)])
for bn, o_, m, R_, hi, E_, fine in FL_INFO:                                                                                                    # his fur hangs over the back edge of the floes, into the water
    if fine or R_ < .045: continue
    fd = FFL(o_[None], m[None])[0]; s_ = (E_ - o_) @ fd; pass
    lee = np.flatnonzero((s_ > .15 * R_) & (E_[:, 1] > .52))
    for j in lee[np.linspace(0, len(lee) - 1, min(len(lee), int(10 + R_ * 190))).astype(int)] if len(lee) else (): d_ = unit(fd + unit(E_[j] - o_) * .35 + rj(.16) * np.cross(m, fd)); g_, n_ = K.hit(E_[j] - m * .08, m, .3) if True else (0, 0); n_ = n_ if n_ @ m > .2 else m; tuft(E_[j] - d_ * .026 - m * .004, d_, unit(n_ + m), (.030 + .15 * R_) * r.uniform(.60, 1.40), .012 + .042 * R_, bn, .02)
for bn, (v, f, _) in TF.items():
    v, f = np.array(v), np.array(f); g = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if g @ (v[1] - (v[0] + v[2]) / 2) > 0 else f[:, ::-1]; add(v, f, np.tile([.05, .0, .05, .55, .5, .55, .99], len(v) // 7), np.tile([.1, .5, .9, .1, .5, .9, .5], len(v) // 7), 'hair', bn)
print('tufts', sum(q[2] for q in TF.values()) // 7)
nc = 0
for j in r.permutation(len(BD[0])):                                                                                                             # brash ice: crumbs that swim where the water is wide
    p, n = BD[0][j], BD[2][j]
    if p[1] < .45 or np.linalg.norm(p - HC) < .34 or n[1] < -.4: continue
    A_ = V(abs(p[0]), p[1], p[2])
    if np.linalg.norm((A_ - LC) / LR) < 1.12: continue
    d, k = ST_.query(p, k=8); f_ = max(float(cellf(p[None], q)[0]) for q in k); w_ = float(lead(p[None])[0]) - f_
    if w_ < .014: continue
    s_ = min(.045, w_ * r.uniform(.7, 1.1)); X_1 = unit(np.cross(n, V(.3, 1, .1))); Z_1 = np.cross(X_1, n); m = 5; a = np.arange(m) / m * 6.283 + r.uniform(0, 1); rr = s_ * r.uniform(.7, 1.1, m); O_ = np.array([p + (X_1 * np.cos(a[q]) + Z_1 * np.sin(a[q])) * rr[q] for q in range(m)]); slab_(O_, n, -.10 * s_, .35 * s_, BN[int(np.argmax(skin(K.base, p[None], len(BN), SIDE_)[0]))], lambda q: 1.); nc += 1
    if nc > 46: break
print('crumbs', nc)
# ================= the pressure ridge: the biggest slabs stand up on the shoulders, loose, each on its own water
def ridge(i, p, n, w, l_, th, lift, roll, k, turn, par): nb_ = f'orb{20 + i}'; B(nb_, par, V(*p)); floe(V(*p), n, w, l_, th, lift, roll, nb_, k, turn)
for i, (p, n, w, l_, th, lift, roll, k, turn, par) in enumerate((((.300, 1.200, .330), (.60, .80, .10), .42, .66, .150, 50, -8, 3, 10, 'chest'), ((-.290, 1.200, .350), (-.60, .80, .10), .40, .56, .140, 54, 10, 2, -14, 'chest'), ((-.030, 1.400, .330), (-.1, 1, .10), .44, .78, .145, 46, 5, 0, -6, 'chest'),
    ((.190, 1.330, .020), (.45, .90, .0), .28, .36, .100, 40, 9, 2, 16, 'spine'), ((-.200, 1.330, -.060), (-.45, .90, .0), .25, .30, .085, 42, -9, 1, -12, 'spine'), ((.060, 1.280, -.330), (.1, 1, .0), .20, .22, .070, 30, 6, 3, 0, 'spine'))): ridge(i, p, n, w, l_, th, lift, roll, k, turn, par)
for i, (p, s_) in enumerate((((.16, 1.33, -.62), .125), ((-.17, 1.38, -.80), .100), ((.05, 1.47, -.98), .082), ((.27, 1.22, -1.02), .070), ((-.10, 1.30, -1.20), .060), ((.12, 1.55, -1.30), .046), ((.02, 1.42, -1.50), .034))):                                   # the last ones have drifted loose
    nb_ = f'orb{40 + i}'; B(nb_, 'hips', V(*p)); up = unit(V(rj(.35), 1, rj(.35))); X_1 = unit(np.cross(up, V(0, 0, 1))); Z_1 = np.cross(X_1, up); m = 6; a = np.arange(m) / m * 6.283 + r.uniform(0, 1); rr = s_ * r.uniform(.75, 1.15, m); O_ = np.array([V(*p) + (X_1 * np.cos(a[j]) * .85 + Z_1 * np.sin(a[j]) * 1.15) * rr[j] for j in range(m)]); slab_(O_, up, -.30 * s_, .22 * s_, nb_, lambda q: .5); pillow(O_ * .92 + V(*p) * .08 + up * .23 * s_, up, .022 * (s_ / .1), nb_)
# ================= HIS POWER: the plates of his coat are already in the air, an arc of shards that opens from the shoulders
def plate(c0, up, long_, L_, w, th, bone, snow=True):
    """One loose piece of ice: long axis, a broken outline, snow on the upper side."""
    up = unit(up); long_ = unit(long_ - up * (long_ @ up)); sd = np.cross(up, long_); O_ = np.array([c0 + sd * x_ * w * r.uniform(.62, 1.25) + long_ * y_ * L_ * r.uniform(.75, 1.25) for x_, y_ in ((-.42, -.40), (-.50, .14), (-.20, .52), (.16, .44), (.50, .06), (.34, -.46))]); slab_(O_, up, -.5 * th, .5 * th, bone, lambda q: .75)
    if snow: pillow(c0 + (O_ - c0) * .88 + up * .5 * th, up, .022 * (w / .16) ** .5, bone)
for i in range(18):
    s_ = i / 17; a = np.radians(lerp(-118, 118, s_)); lift_ = r.uniform(.0, .26); R_ = .98 + .30 * (i % 3) / 2 + r.uniform(0, .08); d = unit(V(np.sin(a), np.cos(a) * .80 + .16, -.38 + .30 * (i % 2))); c0 = V(0, 1.02, .16) + d * R_; g_ = i // 3
    if i % 3 == 0: B(f'orb{70 + g_}', 'chest', c0)
    L_ = (.30, .20, .12)[i % 3] * r.uniform(.85, 1.15); plate(c0, unit(np.cross(d, V(0, 0, 1.)) * (1 if a < 0 else -1) + V(0, .5, .35) + r.normal(size=3) * .18), d, L_, L_ * r.uniform(.50, .85), L_ * .15, f'orb{70 + g_}', i % 3 < 2)
# and the ground answers: it breaks under the forepaw he has just put down (only for the picture)
B('perch', 'root', V(0, 0, 0)); PC = V(.33, 0, .60)
for i in range(13): a = i / 13 * 6.283 + r.uniform(-.12, .12); o = V(np.sin(a), 0, np.cos(a)); R_ = .40 + .17 * (i % 2) + r.uniform(0, .05); tl = r.uniform(.35, .85) * (1.15 - .5 * (i % 2)); L_ = r.uniform(.17, .27) * (1. if i % 2 else 1.2); plate(PC + o * R_ + V(0, .035 + .10 * tl, 0), V(0, 1, 0) - o * tl, o + V(0, tl, 0), L_, L_ * .85, .050, 'perch', True)
for i in range(7):                                                                                                                              # cracks that run away from the blow, light in them
    a = i / 7 * 6.283 + .3; q = PC + V(np.sin(a), 0, np.cos(a)) * .24; pts_ = [q + V(0, .002, 0)]
    for k in range(6): a += r.choice([-1, 1]) * r.uniform(.25, .75) * (1 if k % 2 else -1); q = q + V(np.sin(a), 0, np.cos(a)) * r.uniform(.07, .13); pts_.append(q + V(0, .002, 0))
    pts_ = np.array(pts_); w_ = np.interp(np.linspace(0, 1, 7), [0, .3, 1.], [.024, .017, .0005]) * r.uniform(.7, 1.3, 7); e_ = unit3(np.cross(np.gradient(pts_, axis=0), V(0, 1, 0))); A_, B_ = pts_ + e_ * w_[:, None], pts_ - e_ * w_[:, None]; tr_ = [q_ for k in range(6) for q_ in (A_[k], A_[k + 1], B_[k], B_[k], A_[k + 1], B_[k + 1])]; facet(tr_, [.35] * 36, [0.] * 36, 'join', 'perch', np.array(tr_).mean(0) - V(0, 1, 0))
# ================= the light of the sea, far down in the lead
K.pair('orb60', 'spine', LC + V(-.050, .020, -.070)); LP = LC + V(-.050, .020, -.070); K.ball(LP, .030, 'lamp', 'orb60R', True, V(.8, 1.7, 1.), np.eye(3)); [K.ball(LP + V(.05 + .02 * np.sin(i * 2.), .095 * np.cos(i * 2.4) * (1 + .25 * (i % 3)), .095 * np.sin(i * 2.4) * (1 + .25 * (i % 3))), (.012, .008, .015)[i % 3], 'lamp', 'orb60R', True, V(1, 1.5, 1), np.eye(3)) for i in range(9)]          # sparks of the sea round it
# ================= HIS RING: the rim of the breathing hole
CC, CF = V(0, .955, .600), unit(V(0, -.18, 1.)); CU = unit(np.cross(CF, V(1, 0, 0))); CU = CU if CU[1] > 0 else -CU; GAP = 128.                                   # the join is low on his right-hand side, below the scar
def rim(a): d = V(1, 0, 0) * np.sin(np.radians(a)) + CU * np.cos(np.radians(a)); p, _ = K.hit(CC, d, .8); return np.linalg.norm(p - CC), d
AN = np.linspace(0, 360, 61)[:-1]; RD = np.array([rim(a)[0] for a in AN]); RD = np.array([np.mean(RD[(i + np.arange(-3, 4)) % 60]) for i in range(60)]) + .026
RN = np.random.default_rng(11).uniform(0, 6.283, 6); thick = lambda a: .092 * (1 + .12 * np.sin(np.radians(a) * 2 + RN[0]) + .09 * np.sin(np.radians(a) * 5 + RN[1]) + .05 * np.sin(np.radians(a) * 9 + RN[2]) - .10 * np.cos(np.radians(a)))
def rimring(a, n_=14, q=None, off=0.):
    """Cross-section of the rim: rounded by the water inside, thicker and rougher outside."""
    r = np.interp(a % 360, np.r_[AN, 360], np.r_[RD, RD[0]]); d = V(1, 0, 0) * np.sin(np.radians(a)) + CU * np.cos(np.radians(a)); q = thick(a) if q is None else q; u = np.arange(n_) / n_ * 6.283; cs, sn = np.cos(u), np.sin(u); X_r = np.sign(cs) * np.abs(cs) ** .72 * (.86 + .14 * cs); Y_r = np.sign(sn) * np.abs(sn) ** .72 * (1.0 + .10 * cs); w_ = 1 + .16 * (noise3(np.c_[np.full(n_, a * .05), cs * 1.3, sn * 1.3 + 3], 1., 2) - .5)
    return CC + d * (r + off) + d[None] * (q * X_r * w_)[:, None] + CF * (q * .98 * Y_r * w_)[:, None], (cs + 1) / 2
NA, NS = 25, 6; AS = GAP + 3 + 354 * np.clip(np.linspace(0, 1, NA) + np.r_[0, K.r.uniform(-.013, .013, NA - 2), 0], 0, 1); RR = []                 # hewn, not turned: big flat breaks, every one catches the light in its own way
for i, a in enumerate(AS):
    e_ = min(i, NA - 1 - i); R_, t_ = rimring(a, 48, off=.030 * np.exp(-((GAP + 360 - a) / 30) ** 2), q=thick(a) * (.86 if e_ == 0 else 1.)); j = (np.arange(NS) * 8 + K.r.integers(-3, 4, NS)) % 48; o = R_.mean(0); k_ = 1 + K.r.uniform(-.10, .10, NS) + .11 * K.r.uniform(-.5, 1., NS) * (t_[j] > .55); RR.append((o + (R_[j] - o) * k_[:, None], t_[j], o))
vv, tt, xx, MM = [], [], [], []
for i in range(NA - 1):
    (A_, ta, oa), (B_, tb, ob) = RR[i], RR[i + 1]; o = (oa + ob) / 2; xa, xb = (min(AS[q] - GAP, 360 - AS[q] + GAP) / 180 for q in (i, i + 1))
    for j in range(NS):
        g = (j + 1) % NS; T_ = ((A_, j, B_, j, A_, g), (A_, g, B_, j, B_, g)) if i % 2 else ((A_, j, B_, j, B_, g), (A_, j, B_, g, A_, g))
        for q in T_:
            for S_, l in (q[:2], q[2:4], q[4:]): vv.append(S_[l]); tt.append((ta if S_ is A_ else tb)[l]); xx.append(xa if S_ is A_ else xb)
            MM.append(o)
for (A_, ta, oa), o in ((RR[0], RR[1][2]), (RR[-1], RR[-2][2])):
    for j in range(NS): vv += [A_[j], A_[(j + 1) % NS], A_.mean(0)]; tt += [.5] * 3; xx += [0] * 3; MM.append(o)
facet(vv, tt, xx, 'rim', 'chest', np.array(MM))
def crystal(p, d, L_, w, pal_, bone, seg=5):
    """A small blunt crystal of ice."""
    d = unit(V(*d)); Q = align(d); a = np.arange(seg) / seg * 6.283 + K.r.uniform(0, 1); t = (0., .55, .80); r = (1., .92, .60); C = [p + d * L_ * q for q in t]; R_ = [C[i] + (Q[:, :1] * np.cos(a) + Q[:, 2:] * np.sin(a)).T * w * r[i] for i in range(3)]; vv, tt = [], []; tip = p + d * L_ + Q[:, 0] * w * .3
    for i in range(2):
        for j in range(seg): g = (j + 1) % seg; vv += [R_[i][j], R_[i][g], R_[i + 1][g], R_[i][j], R_[i + 1][g], R_[i + 1][j]]; tt += [t[i], t[i], t[i + 1], t[i], t[i + 1], t[i + 1]]
    for j in range(seg): vv += [R_[2][j], R_[2][(j + 1) % seg], tip]; tt += [.8, .8, 1.]
    facet(vv, tt, [0.] * len(tt), pal_, bone, p + d * L_ * .4)
jo = rimring(GAP)[0]; jc = jo.mean(0); jd = unit(V(1, 0, 0) * np.sin(np.radians(GAP)) + CU * np.cos(np.radians(GAP))); jt = np.cross(CF, jd)
for i in range(22):                                                                                                                  # the join: new clear ice that has grown across the break
    a = i * 2.4; r = .074 + rj(.014); q = jc + (jd * np.cos(a) + CF * np.sin(a)) * r + jt * rj(.040); crystal(q - (q - jc) * .5, unit(q - jc) + jt * rj(.8), K.r.uniform(.050, .080), K.r.uniform(.014, .022), 'join', 'chest')
for i in range(9): a = lerp(-1.1, 1.1, i / 8); q = jc + (jd * np.cos(a) + CF * np.sin(a)) * .070 + jt * rj(.014); d = jd * np.cos(a) + CF * np.sin(a); hank(q, d + V(0, -.55, 0) + jt * rj(.3), unit(jt * rj(1.) + d * .2 + V(0, .3, .5)), K.r.uniform(.11, .16), .027, 'chest', 'hair', .12, i * 2., .06, .75, .30, False, 7, soft=.8)      # and the tuft of fur caught in it
for i in range(3, 57):                                                                                                                         # the scar: the crack in the floe of his brow, healed with the same bright ice as the join
    o = SCAR[i]; dn = unit(V(.40, .72, .56))
    if np.hypot((o - EY['o']) @ EY['u'] / EY['z'] / 1.15, (o - EY['o']) @ EY['v'] / EY['z'] / .72) < 1.: continue
    p, n = K.hit(o - dn * .09, dn, .25); w = .0125 * np.sin(np.pi * np.clip(i / 60, .1, .9)) ** .5
    for q in (0, 1): crystal(p - n * .004 + V(rj(.004), rj(.004), 0), n + V(rj(.6), rj(.6), 0), K.r.uniform(.012, .024), w * K.r.uniform(.7, 1.2), 'join', 'head', 4)
# ================= long hair, only at the throat and behind the forelegs
for r_, (t, L_, w) in enumerate(((.50, .21, .030), (.64, .19, .027))):                                                                # the throat
    for i in range(9):
        a = lerp(2.05, np.pi, (i + .5 * (r_ % 2)) / 8.5)
        if a > np.pi: continue
        p, T, n = K.aim(K.nline, t, a, .8); mir = np.sin(a) > .05; hank(p, -T + V(0, -.55, 0) + n * .10, n, L_ * np.interp(a, [2.0, 3.14], [.75, 1.15]) * K.r.uniform(.90, 1.10), w, 'neck', 'hair', .05, a * 5 + r_, .06, .55, .26, mir, 6)
for r_, (t, L_) in enumerate(((.90, .17), (.76, .20))):                                                                                    # and a ruff behind the cheeks: he is a bear, not a turtle
    for i in range(6): a = lerp(.95, 2.05, (i + .5 * r_) / 6); p, T, n = K.aim(K.nline, t, a, .8); hank(p + n * .012, -T + V(0, -.35, 0) + n * .22, n, L_ * K.r.uniform(.85, 1.15), .031, 'neck', 'hair', .05, i * 2. + r_, .07, .45, .22, True, 6)
for i in range(5): z = lerp(.110, .000, i / 4); p, n = K.hit(h(0, -.10, z), V(.42, -1, 0), .4); hank(p, V(.10, -.6, -.80), n, .060 + .010 * i, .021, 'jaw', 'hair', .05, i, .06, .6, .36, True, 6)          # a short beard
for i in range(5): a = np.radians(lerp(-52, 52, i / 4)); q = h(.159, .208, -.050) + ER @ V(np.sin(a) * .040, -np.cos(a) * .056, .004) * H; hank(q, ER @ V(-np.sin(a) * .35, 1., .22), ER @ V(0, 0, 1.), (.070, .092, .100, .088, .066)[i], .016, 'head', 'hair', .05, i, .06, .6, .30, True, 6)          # fur in the ears
for r_, (a0, a1, t, L_, arc_) in enumerate(((0, 1, .80, .19, 1.0), (1, 2, .02, .19, 1.2), (1, 2, .30, .18, 1.3), (1, 2, .58, .16, 1.5), (1, 2, .86, .12, 1.8))):          # behind the forelegs: long, and still frozen from the swim
    for i in range(9): a = np.pi + lerp(-arc_, arc_, (i + .5 * (r_ % 2)) / 8.5) + rj(.05); p, n = K.hit(lerp(FR[a0], FR[a1], t) + V(0, rj(.014), 0), V(np.sin(a), 0, np.cos(a)), .4); hank(p, V(np.sin(a) * .25, -1, np.cos(a) * .45), n, min(L_ * K.r.uniform(.82, 1.15) * np.interp(abs(a - np.pi), [0, arc_], [1.1, .7]), p[1] - .02), .030 - .002 * r_, 'faR' if a0 == 0 else 'fbR', 'hair' if r_ < 3 else 'wet', .05, i * 1.4 + r_, .04, .8, .24, True, 6)
# ================= paint: under the coat the sea
def OPEN(P, hd=None):
    """How far out on the open water a point of the skin lies. Below zero: under a floe."""
    hd = np.linalg.norm(P - HC, axis=1) < .46 if hd is None else hd
    d, j = ST_.query(P, k=10); o_ = np.argsort(d ** 2 - RS[j] ** 2 * WP, axis=1); j = np.take_along_axis(j, o_, 1); v = SEED[j[:, 1:]] - SEED[j[:, :1]]; L_ = np.linalg.norm(v, axis=2) + 1e-9; f = (L_ / 2 + (RS[j[:, :1]] ** 2 - RS[j[:, 1:]] ** 2) * WP / (2 * L_) - ((P - SEED[j[:, 0]])[:, None] * v).sum(2) / L_).min(1); f = np.where(hd, np.minimum(f, holes(P)), f); w = lead(P) - f + .010 * (noise3(P, 24., 3) - .5); w = np.where((ALIVE[j[:, 0]] > 0) & (w > -.010), w, .03 + np.abs(f)); return w
def paint(s, P, N):
    n = len(P); q = s.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; hd = np.linalg.norm(P - HC, axis=1) < .46; A = np.c_[np.abs(P[:, 0]), P[:, 1:]]
    w = OPEN(P, hd)
    ho = smooth(1.15, .85, np.linalg.norm((A - LC) / LR, axis=1)); dp = np.clip((.300 - np.abs(P[:, 0])) / .20, 0, 1) * ho; k_ = np.where(hd, .45, 1.); c = ramp(['#86f2e6', '#22a5a8', '#0a5568', '#074052', '#05303f', '#042634'], np.clip(w / (.040 * k_) + .10, 0, 1)); sw = noise3(P * V(1, 1.6, 1), 7., 3); c = c * (.80 + .45 * sw)[:, None]
    ca = 1 - np.abs(noise3(P, 11., 2) - .5) * 9; c = mix(c, X_('#3fb9c0'), np.clip(ca, 0, 1) * .22 * smooth(.01, .05, w)); em = X_(GLOW) * (.10 * smooth(.012, .0, np.abs(w)))[:, None]
    c = mix(c, X_('#010b12'), dp * .85); g = np.linalg.norm((A - LP) * V(.5, 1, 1), axis=1); lg = ho * np.exp(-(g / .095) ** 2); l2 = ho * np.exp(-(g / .185) ** 2); c = mix(c, X_('#7ffbe8'), lg * .80); em = em * (1 - ho)[:, None] + X_('#7dffe6') * (1.6 * lg)[:, None] + X_('#18b4c4') * (.55 * l2)[:, None]; rp = .5 + .5 * np.cos(g * 260 + 3 * sw); em += X_('#b8fff4') * (rp ** 6 * l2 * .30)[:, None]
    sr = np.exp(-(np.linalg.norm(A - LC, axis=1) / .58) ** 2) * (1 - hd) * (1 - ho); wl = smooth(-.004, .010, w) * smooth(.050, .012, w); c = mix(c, X_('#6ff5e2'), wl * sr * .75); em += X_('#4fead4') * (wl * (.10 + .80 * sr))[:, None]          # the light runs away from the lead through every crack, weaker with every hand's breadth
    pw = smooth(.34, .20, P[:, 1]); c = mix(c, mix(X_('#2fb2ba'), X_('#0c5c70'), smooth(.0, .045, w)), pw * .85)          # in the paws the water is shallow: no black hole between the plates
    ro, hm = np.full(n, .20), .003 * (sw - .5)
    d_ = A - EY['o']; u, v_ = d_ @ EY['u'] / EY['z'], d_ @ EY['v'] / EY['z']; near = (np.linalg.norm(d_, axis=1) < EY['z'] * 2.6) & hd; so = smooth(1.36, .96, np.hypot(u / 1.08, v_ + .08)) * near; c = mix(c, X_('#0b4052'), so); em = em * (1 - so)[:, None]; lp = smooth(.30, .10, np.abs(np.hypot(u / 1.20, (v_ + .05 - .1 * u) / .72) - 1.02)) * near; c = mix(c, X_('#1b7d8c'), lp * .55); ro = lerp(ro, .55, so)
    no = smooth(1.10, 1.0, np.linalg.norm((np.c_[x, y, z] - V(0, .000, .356)) / V(.0530, .0375, .0360), axis=1)) * hd; c = mix(c, X_('#0a1c28'), no); c = mix(c, X_('#5fb9c4'), no * smooth(.35, .95, N[:, 1]) * .55); hm = hm * (1 - no) + no * .0012 * noise3(P, 160., 2); ro = lerp(ro, .36, no); em = em * (1 - no)[:, None]; mo = smooth(-.060, -.085, y) * smooth(.120, .160, z) * hd * (1 - no); c = mix(c, X_('#1c5a6c'), mo * .8); em = em * (1 - .85 * mo)[:, None]
    er = hd * smooth(1.05, .75, np.linalg.norm((np.c_[x, y, z] - V(.158, .206, -.062)) / V(.044, .060, .032), axis=1)) * smooth(-.2, .2, N[:, 2]); ea = hd * smooth(1.25, 1.10, np.linalg.norm((np.c_[x, y, z] - V(.148, .212, -.086)) / V(.110, .120, .090), axis=1)); c = mix(c, furcol(P, N), ea); em = em * (1 - ea)[:, None]; ro = lerp(ro, .75, ea); c = mix(c, mix(X_('#4f7690'), X_('#b9d0de'), smooth(.165, .250, y)), er * .85); em = em * (1 - er)[:, None]; return c, hm, ro, em
K.coat('#f6f9ff', '#f6f9ff', '#6fa3bd')
# ================= pose: head low, one heavy forepaw put down in front of him, eyes on you
def step(J, n, dz, dy=0.):
    """Two-bone leg: moves the foot dz along the ground and keeps it flat."""
    r = lambda v, a: V(0, v[1] * np.cos(a) - v[2] * np.sin(a), v[1] * np.sin(a) + v[2] * np.cos(a)); g = lambda q: (lambda w: [w[1] - dy, w[2] - dz])(r(J[1] - J[0], q[0]) + r(J[2] - J[1], q[0] + q[1]) - (J[2] - J[0])); a, c_ = fsolve(g, [0., 0.]); K.pose[n[0] + 'a' + n[1]] = [a, 0, 0]; K.pose[n[0] + 'b' + n[1]] = [c_, 0, 0]; K.pose[n[0] + 'c' + n[1]] = [-a - c_, 0, 0]
K.pose = dict(neck=[.20, .12, 0], head=[-.16, .20, .05])
step(FR, 'fR', .17); step(FR, 'fL', -.13); step(BK, 'bR', -.12); step(BK, 'bL', .13)
dense_unwrap([(2.2, lambda c: (c[:, 2] > 1.02) & (np.linalg.norm(c - HC, axis=1) < .50)), (1.15, lambda c: (c[:, 2] > .52)), (1.05, lambda c: c[:, 1] < .22)])
def water(A, N, q, P):
    """Where the coat is open you look down into the living sea; the hole with the light stays as it is painted."""
    return ((np.abs(field(K.base, A)) < .0032) * smooth(.004, .016, OPEN(P)) * (np.linalg.norm(P - HC, axis=1) > .50) * (P[:, 1] > .30) * smooth(1.0, 1.25, np.linalg.norm((A - LC) / LR, axis=1)),)
K.parts = [q for q in K.parts if q[2] != 'perch']          # picture floors stay empty: the ice that answers on the ground is drawn by the game (js/combat/fx/bring.js)
from wonder import wonder
wonder(K, sky='sea', window=[water], colors=['#02141e', '#0b5566', '#6ff0e4'], trace='ripples', power=(0, .98, -.10), reach=.85)
K.save(tris=17000, head_tex=1.)
