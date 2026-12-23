"""DARK 5, the young ones of Angloom. AGE 1: ANGLIM, a black marble of a fish with one spark on a thread, which it follows round and round in circles. AGE 2: ANGLIMMER, the teeth have come in before the jaw is ready for them, the fins are frayed, and the lantern is the size of a cherry and will not hold still (dark_05_s2.py runs this file with AGE = 2).
Power: the light at the end of its own rod. It does not know yet that it carries it; from the light soft rings run over the dark skin.
MARK       The light on the thread: a spark, a cherry with a sliver of moon, a whole drop of night sea with the moon in it.
SHAPE      A marble. Then a mouth full of glass needles on a body that is still too small for it.
COLOUR     Night sea and violet; the only light is pale moon green."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
AGE = 1
os.environ['STAGE'] = str(AGE)
from plans import *
import plans, hero, kit
from darkkit import *
import darkkit as dk
from eyes import alive
from fairykit import borrow
GLOW = '#6fae8a'; ID = f'dark_05_s{AGE}'; A_ = lambda one, two: one if AGE == 1 else two; T1 = AGE == 1; GREEN = X('#c5f0b8')
borrow(globals(), 'dark_05', 'mirror_moon', 'eye_paint'); _ep5 = eye_paint
def eye_paint(x, y, shape, **k):   # the deep well of the grown one, only wide open
    global mirror_moon
    mm = mirror_moon; mirror_moon = lambda a, *r: np.zeros(len(a)); c, e = _ep5(x, y, shape, **k); mirror_moon = mm; q = c[..., :3]; ix, iy, ir = k['iris']; u, v = (x - ix) / ir, (y - iy) / ir; r = np.hypot(u, v); q = q * (.92 - .24 * smooth(.70, .98, r) * smooth(.4, -.5, v))[..., None]; c, e = alive(np.dstack([q, c[..., 3]]), e * .8, x, y, iris=k['iris'], pupil=(.52, .52), calm=.5, fibre=.8, glow=.8, edge=.055, glint=.5, light=(-.30, .44))
    from scipy.ndimage import gaussian_filter
    m = gaussian_filter(np.clip(smooth(.19, .15, np.hypot(u - .02, v - .12)) * smooth(.13, .17, np.hypot(u - .10, v - .17)), 0, 1), 1.5); q = mix(c[..., :3], X('#d8f4d4'), m * .85); e = mix(e, X('#d8f4d4') * .6, m); return np.dstack([q, c[..., 3]]), e
hero.eye_paint = eye_paint
class Fish(Beast):
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .85; return e
K = use(Fish(ID)); b = K.b; K.alive = .22; K.shade = (.50, .50, .74); K.orn = 1.; plans.STAGE = 3
YC = A_(.42, .72); H, hc = A_((.62, V(0, .42, .06)), (.74, V(0, .72, .14))); K.H, K.hc = H, hc; K.S, K.L = YC, .3; B = b.bone; h, e, c = K.h, K._e, K._c
ZB = A_([.02, -.16, -.28, -.36], [.0, -.24, -.42, -.58])
B('root', None, [0, 0, 0]); B('body1', 'root', V(0, YC, 0)); B('body0', 'body1', V(0, YC, .06)); B('body2', 'body1', V(0, YC, ZB[1])); B('body3', 'body2', V(0, YC + .01, ZB[2])); B('head', 'body0', V(0, YC + .01, .10)); B('jaw', 'head', V(0, YC - .03, A_(.06, .02))); K.nk = [V(0, YC, .1)]; K.nb = V(0, YC, .05); K.tail = [V(0, YC, ZB[2])] * 2
if T1: b.ell('body1', [0, YC, -.02], [.265, .262, .262], .08); b.ell('head', [0, YC + .02, .08], [.225, .215, .205], .10); b.ell('jaw', [0, YC - .105, .125], [.165, .095, .130], .08); b.cap('body2', [0, YC, -.18], [0, YC + .01, -.33], .130, .050, .09)
else: b.ell('body1', [0, YC + .02, -.06], [.225, .240, .260], .09); b.ell('head', [0, YC + .055, .120], [.225, .190, .210], .10); b.ell('jaw', [0, YC - .135, .160], [.225, .105, .215], .07); b.cap('body2', [0, YC + .02, -.22], [0, YC + .04, -.48], .150, .050, .09); b.cap('jaw', [0, YC - .115, .30], [.10, YC - .110, .28], .060, .055, .05)
RAD = A_(.30, .34); LIPY = A_(-.115, -.070)      # the mouth line, in metres from the middle
lipy = lambda x: LIPY + (A_(.10, .05) * np.clip(np.abs(x) / .17, 0, 1.4) ** 2 if T1 else -.028 * np.sin(np.clip(np.abs(x) / .20, 0, 1.2) * np.pi) + .11 * np.clip(np.abs(x) / .21, 0, 1.3) ** 3)
for i in range(A_(4, 6)):
    dx = A_(.024, .034); x0, x1 = i * dx, (i + 1) * dx; o = A_(.0045, .017) * (1 - (i / 6.5) ** 2); b.cut('jaw', V((x0 + x1) / 2, YC + (lipy(x0) + lipy(x1)) / 2, .33), V(dx * .62, o, A_(.10, .17)), .006, rot(0, 0, np.degrees(np.arctan2(lipy(x1) - lipy(x0), dx))))
K.my = lambda P: YC + lipy(P[:, 0])
EYES['well'] = [(-1.00, .02), (-.80, .56), (-.28, .86), (.34, .86), (.86, .52), (1.02, -.06), (.76, -.60), (.06, -.84), (-.66, -.58)]
b.cut('head', h(*A_((.205, .085, .300), (.185, .180, .270))), V(.072, .070, .044) * H, .030 * H)
K.look('well', at=A_((.200, .085, .200), (.182, .175, .170)), look=A_((.44, .10, .88), (.44, .16, .86)), size=A_(.168, .128), top='#3a6f8a', low='#c5f0b8', tilt=0, slit=.56, tall=.60, iris=(.0, .02, .92), glow=.55, white='#10142a', lid=A_(.016, .026), lash='#070a1a', pupil='#05070f')
K.freeze(); BODY = K.base
# ============================================================ colours
K.pal('tooth', ['#5f8f86', '#b9dcc0', '#f2fbe8'], rough=.35, glow=(.0, .10)); K.pal('rod', ['#141650', '#2c2288', '#4a38c0', '#8fd8d0'], rough=.6); K.pal('claw', ['#22206a', '#8f86f4']); K.pal('spark', ['#e9f7dc', '#ffffff', '#c5f0b8'], glow=1., rough=.9)
# ============================================================ the rod and the light
RP = A_([V(0, YC + .235, .06), V(-.01, YC + .33, .04), V(-.02, YC + .43, .10), V(-.02, YC + .46, .22), V(-.01, YC + .42, .34), V(0, YC + .345, .40)], [V(0, YC + .235, .06), V(.03, YC + .36, .0), V(.02, YC + .52, .04), V(-.05, YC + .58, .16), V(-.02, YC + .52, .28), V(.06, YC + .53, .36), V(.05, YC + .45, .44), V(.0, YC + .40, .47)])
RC = catmull(RP, 46); JS = [1, 15, 30, 45]; B('lure0', 'head', RC[1]); B('lure1', 'lure0', RC[15]); B('lure2', 'lure1', RC[30]); OC = RC[-1] + V(0, -A_(.030, .058), 0); B('orb', 'lure2', OC); rr = np.interp(np.linspace(0, 1, 46), [0, .10, .5, 1], A_([.022, .011, .0065, .0040], [.026, .015, .0090, .0055]))
for i in range(3): a, z = (JS[i] - 1 if i else 0), min(45, JS[i + 1] + 1); v, f, q = sweep(list(RC[a:z + 1]), rr[a:z + 1], n=(z - a) * 2, seg=8, up=(1, 0, 0)); K.parts.append(((v, f, np.c_[np.clip((a + q * (z - a)) / 45, 0, 1) + 2 * K.T('rod'), np.zeros(len(q))]), 8, f'lure{i}', False))
OR = A_(.024, .050)
def lamp(D):
    n1 = noise3(D * 2. + 3, 1., 3) - .5
    if T1: k = np.clip(.75 + .25 * D[:, 1], 0, 1); c = mix(np.tile(GREEN, (len(D), 1)), X('#ffffff'), k); return c, c * .95
    ring = np.hypot(D[:, 0] - .05, D[:, 1] - .05); mo = smooth(.58, .52, ring) * smooth(.46, .52, np.hypot(D[:, 0] - .27, D[:, 1] - .17)) * (D[:, 2] > 0) + smooth(.58, .52, np.hypot(D[:, 0] + .05, D[:, 1] - .05)) * smooth(.46, .52, np.hypot(D[:, 0] + .27, D[:, 1] - .17)) * (D[:, 2] <= 0); c = ramp(['#1c2a9a', '#3f8ec8', '#a8ecd0'], np.clip(.30 + .25 * D[:, 1] + .9 * n1 + .3 * np.exp(-(ring / .8) ** 2), 0, 1)); c = mix(c, X('#f6ffe8'), mo); return c, c * (.40 + .55 * mo)[:, None]
def shine(x, y): r = np.hypot(x, y); a = (.62 * np.exp(-(r / .17) ** 2) + .22 * np.exp(-(r / .45) ** 2)) * smooth(1., .5, r); q = np.ones(x.shape + (1,)) * X('#a8f0cc'); return q, q * .85, a
parts = [ball('lamp', OC, OR, 'orb', lamp, Z=128 if T1 else 256, n=16, m=26), disc('shine', OC + V(0, 0, .002), OR * A_(4.6, 3.6), 'orb', shine, V(.45, .0, .9))]
if T1:     # the way the spark has just come: a few smaller ones in a curve behind it
    for i in range(7): a = .45 + i * .34; R_ = .16 + .018 * i; p = OC + V(-R_ * np.sin(a) * 1.1, .055 * i ** .8, -R_ * (1 - np.cos(a)) * .8); s_ = .0100 * (1 - i / 8.5); K.hard2([p - V(0, s_, 0), p - V(0, s_ * .4, 0), p + V(0, s_ * .4, 0), p + V(0, s_, 0)], [s_ * .1, s_ * .85, s_ * .85, s_ * .1], 'spark', 'orb', mirror=False, n=7, seg=8)
# ============================================================ teeth
def tooth(x, up, L_, w, lean=0., bone=None):
    y = YC + lipy(x); g = V(x, y + (.012 if up else -.012), .0); p, n = K.hit(V(x * .55, g[1], .05), V(x * .5, 0, 1), .6); d = unit(V(lean + x * .9, -1 if up else 1, .16)); q = p - n * .016 - d * .012; K.hard2([q, q + d * L_ * .55 + n * .010, q + d * L_ + n * .004], [w, w * .72, w * .04], 'tooth', bone or ('head' if up else 'jaw'), mirror=False, n=12, seg=8)
if T1: tooth(.030, False, .040, .0095); tooth(-.052, False, .030, .0085)
else:
    r_ = np.random.default_rng(4)
    for i, x in enumerate(np.linspace(-.185, .185, 13)): tooth(x + r_.uniform(-.006, .006), False, (.085, .150, .060, .120, .190, .075, .140, .055, .165, .100, .060, .130, .080)[i], .0125, r_.uniform(-.35, .35))
    for i, x in enumerate(np.linspace(-.17, .17, 10)): tooth(x + r_.uniform(-.006, .006), True, (.055, .090, .045, .110, .060, .040, .100, .050, .085, .060)[i], .0105, r_.uniform(-.35, .35))
# ============================================================ fins: small stiff fans; the older one has torn them already
def N3(*z, o=3): return noise3(np.stack(z, 1), 1., o) - .5
def finpaint(side, q, P):
    u, t, k, sd = q.T; rib = np.minimum(k, 1 - k); n1 = N3(u * 3, t * 3, sd * 3); thr = N3(u * 40, t * 3, sd, o=2); c = ramp(['#0c1038', '#1f1a74', '#4030b8', '#7a68ec'], np.clip(t * .95 + .5 * n1 + .05, 0, 1)); c = c * (1 + .5 * thr)[:, None]; c = mix(c, X('#8f86f4'), smooth(.12, .04, rib) * (.35 + .4 * t)); hem = smooth(.90, .97, t); c = mix(c, X('#a8ecd0'), hem * .75); dot = smooth(.20, .10, np.hypot(rib * 3, (t * 6) % 1 - .5)) * (t > .25) * (np.sin(np.floor(t * 6) * 12.9 + np.floor(u * 9) * 7.7) > .1); return c.clip(0, 1), .0012 * thr + .0016 * smooth(.12, .04, rib), GREEN * (dot * .35)[:, None] + X('#8fe0c8') * (hem * .30)[:, None] + c * .10
def fan(name, base, tips, bone, out, rays=7, tear=.10, mirror=False, seed=1, curl=.05):
    """base: line of the root, tips: line of the ray ends"""
    rg = np.random.default_rng(seed); n, m = rays * 6 + 1, 13; u = np.linspace(0, 1, n); b0, t0 = catmull(np.array(base, float), n), catmull(np.array(tips, float), n); k = (u * rays) % 1; k[-1] = 1; j = np.minimum((u * rays).astype(int), rays - 1); dp = tear * rg.uniform(.5, 1.7, rays)[j]; ln = rg.uniform(1 - tear, 1 + tear * .5, rays + 1); e_ = (ln[j] * (1 - k) + ln[np.minimum(j + 1, rays)] * k) * (1 - dp * np.sin(np.pi * k) ** .8); t = np.linspace(0, 1, m) ** .9; P = b0[:, None] + (t0 - b0)[:, None] * (t[None, :, None] * e_[:, None, None]) + V(*out) * (curl * (t[None] ** 2) * (1 + .6 * np.sin(u * 9 + seed))[:, None] + .010 * np.cos(2 * np.pi * u * rays)[:, None] * t[None])[..., None]
    def fn(bn, bi, one, S):
        o = []
        for sg in ((1, -1) if mirror else (1,)): U = np.stack([np.repeat(u[:, None], m, 1), np.repeat(t[None], n, 0), np.repeat(k[:, None], m, 1), np.full((n, m), sg)], 2); bn_ = bone if sg > 0 else bone.replace('R', 'L'); o.append(cloth(name + ('' if sg > 0 else 'L'), P * V(sg, 1, 1), U, finpaint, np.repeat(np.repeat(one(1, bn_)[0][None, None], n, 0), m, 1), .0045, Z=256))
        return o
    return fn
if T1:
    B('cfin', 'body3', V(0, YC + .01, -.33)); K.pair('pfa', 'body1', V(.245, YC - .02, -.02)); B('dfin', 'body1', V(0, YC + .245, -.08))
    parts += [fan('cfin', [(0, YC + .040, -.315), (0, YC + .01, -.335), (0, YC - .020, -.315)], [(0, YC + .175, -.455), (0, YC + .03, -.520), (0, YC - .125, -.450)], 'cfin', (1, 0, 0), 5, .07, seed=3, curl=.03), fan('pfin', [(.245, YC + .020, .0), (.250, YC - .015, -.02), (.240, YC - .050, -.03)], [(.390, YC + .100, -.080), (.430, YC - .010, -.120), (.365, YC - .110, -.120)], 'pfaR', (0, 0, -1), 5, .07, True, seed=5, curl=.03), fan('dfin', [(0, YC + .250, -.03), (0, YC + .245, -.10), (0, YC + .200, -.17)], [(0, YC + .345, -.100), (0, YC + .350, -.200), (0, YC + .270, -.270)], 'dfin', (1, 0, 0), 4, .07, seed=8, curl=.02)]
else:
    B('cfin', 'body3', V(0, YC + .04, -.48)); K.pair('pfa', 'body1', V(.215, YC - .02, -.06)); B('dfin', 'body2', V(0, YC + .250, -.14)); B('kfin', 'body2', V(0, YC - .16, -.26))
    parts += [fan('cfin', [(0, YC + .080, -.465), (0, YC + .04, -.500), (0, YC + .0, -.465)], [(0, YC + .400, -.700), (0, YC + .160, -.900), (0, YC - .040, -.880), (0, YC - .270, -.690)], 'cfin', (1, 0, 0), 7, .30, seed=3), fan('pfin', [(.205, YC + .030, -.02), (.215, YC - .02, -.06), (.200, YC - .070, -.08)], [(.460, YC + .150, -.220), (.520, YC - .040, -.300), (.400, YC - .220, -.280)], 'pfaR', (0, 0, -1), 6, .28, True, seed=5), fan('dfin', [(0, YC + .245, -.05), (0, YC + .235, -.18), (0, YC + .150, -.32)], [(0, YC + .470, -.200), (0, YC + .500, -.400), (0, YC + .300, -.520)], 'dfin', (1, 0, 0), 6, .30, seed=8), fan('kfin', [(0, YC - .175, -.20), (0, YC - .130, -.32)], [(0, YC - .370, -.340), (0, YC - .260, -.500)], 'kfin', (1, 0, 0), 4, .28, seed=9)]
    for i, (p, d, L_) in enumerate(((V(0, YC + .36, -.70), V(0, .30, -1), .30), (V(0, YC + .10, -.84), V(0, -.05, -1), .34), (V(0, YC - .20, -.70), V(0, -.35, -1), .28))): flame(p, d, V(1, 0, 0), L_, .050, 'cfin', .4 * (-1) ** i, i * 1.9, False, .3)
    for i, (p, L_) in enumerate(((V(.44, YC + .08, -.24), .22), (V(.42, YC - .15, -.27), .24))): flame(p, V(.5, -.2, -1), V(0, 1, 0), L_, .040, 'pfaR', .4 * (-1) ** i, 2 + i * 1.9, True, .3)
    parts.append(lambda bn, bi, one, S_: night(bn, bi, one, S_, stars=1, cols=('#04051c', '#0b0b38', '#1a1470', '#2a1a96'), edge='#5a4ad8', hot='#a8d8ff'))
# ============================================================ skin: polished night, a few stars deep inside it, and soft rings that run away from the light
def lit(P, N, k=A_(.010, .016)): d = OC - P; r = np.linalg.norm(d, axis=1); return np.clip((N * d).sum(1) / (r + 1e-9) * .8 + .2, 0, 1) * np.clip(k / (r * r), 0, 1.)
_sk = K._skin
def skin(P, N):
    cc, hm, ro, em = _sk(P, N); l = np.clip(lit(P, N), 0, 1); r = np.linalg.norm(P - OC, axis=1); n1 = noise3(P * 6. + 2, 1., 3) - .5; rg_ = smooth(.80, .98, .5 + .5 * np.cos(2 * np.pi * (r / A_(.056, .064) + .35 * n1))) * np.exp(-np.maximum(r - .14, 0) / A_(.16, .22)) * smooth(-.1, .4, ((OC - P) * N).sum(1) / r); q = K.hp(P)
    neb = noise3(P * 5. + 9, 1., 4) - .5; cc = mix(cc, X('#3a26b0'), np.clip(1.6 * neb, 0, .5)); cs = A_(.040, .050); g0 = np.floor(P / cs); hs = lambda m_: (np.sin(g0 @ V(12.9898, 78.233, 37.719) + m_ * 17.17) * 43758.5453) % 1; ce = (g0 + .5 + (np.stack([hs(1), hs(2), hs(3)], 1) - .5) * .5) * cs; st = smooth(1.1, .3, np.linalg.norm(P - ce, axis=1) / (.0022 + .0032 * hs(4) ** 2)) * (hs(5) > .60) * smooth(.3, -.2, np.abs(N[:, 1]) - .7) * smooth(YC - .16, YC - .02, P[:, 1])
    mo = m_in(None, N, q, P)[0]; rg_, st = rg_ * (1 - mo), st * (1 - mo); cc = mix(cc, X('#3f74c0'), l * .50 * (1 - mo)); cc = mix(cc, X('#a8ecd0'), np.clip(rg_ * .75, 0, .8)); cc = mix(cc, X('#e8f4ff'), st * .9); em = em + X('#8fe0c8') * (rg_ * .38 + l * .10 * (1 - mo))[:, None] + X('#dcebff') * (st * .7)[:, None]
    if not T1: po = smooth(.62, .74, noise3(P, 34., 2)) * smooth(YC + .02, YC - .06, P[:, 1]); hm = hm - .003 * po; cc = cc * (1 - .30 * po)[:, None]
    return cc, hm, ro, em
def m_in(A9, N, q, P): dy = P[:, 1] - YC - lipy(P[:, 0]); w = np.abs(P[:, 0]); o = A_(.0045, .017) * np.clip(1 - (w / A_(.156, .22)) ** 2, 0, 1); return smooth(o + .007, o + .001, np.abs(dy)) * smooth(A_(.110, .215), A_(.095, .195), w) * smooth(.10, .16, P[:, 2]), '#141c5a', .35
belly = lambda A9, N, q, P: (smooth(.1, -.75, N[:, 1]) * .55, '#3a2a92', 0.); cheek = lambda A9, N, q, P: (np.exp(-((np.abs(P[:, 0]) - A_(.175, .19)) ** 2 + (P[:, 1] - YC + A_(.055, .0)) ** 2) / .0022) * smooth(0, .1, P[:, 2]) * A_(.45, .0), '#7a5ae0', .06)
K.coat('#080b2a', '#12103f', '#2c1f86', 'slick', .05, relief=.5, tone=.12, bellyw=.5, mouthc='#141c5a', rough=.46, marks=[belly, cheek, m_in]); K._skin = skin
dk.ready(); K.lift = A_(.16, .14); extras(parts)
if T1: K.pose = dict(body1=[-.10, .04, .20], head=[-.04, .06, 0], body2=[0, .16, 0], body3=[0, .20, 0], cfin=[0, .25, .06], pfaR=[0, .20, .25], pfaL=[0, .25, -.45], lure0=[.0, .20, 0], lure1=[.05, .22, 0], lure2=[.05, .20, 0])
else: K.pose = dict(body1=[-.08, .02, -.07], head=[-.02, .10, 0], body2=[.03, -.12, 0], body3=[.04, -.20, 0], cfin=[.03, -.22, 0], pfaR=[0, .25, .20], pfaL=[0, .15, -.30], dfin=[0, .05, .10], lure0=[0, .05, .05])
from wonder import wonder
wonder(K, flow=[lambda A9, N, q, P: (np.clip(lit(P, N), 0, 1), '#8fe0c8', .3)], into='smoke', trace='ripples', colors=['#0c1038', '#4030b8', '#c5f0b8'], power='orb', heart=tuple(OC), pulse=A_(1.3, 1.1), reach=A_(.12, .18))
if __name__ == '__main__': K.save(res=A_(.0052, .0058), tris=A_(18000, 26000))
