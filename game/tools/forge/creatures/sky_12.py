"""SKY 12. HIRUNDASH, the courier that is sewn from the two threads it carries. Size 0.8 m.
Power: the rust-red seal of its throat; two threads of light, one red and one blue, stream from its tail and write a glowing loop, Return To Sender / Every Letter Ever Sent.

One idea: thirty-one years with a red thread one way and a blue one back, and by now the bird IS the two threads: one wing red, one wing blue, and out of the two long tail feathers they run on as light, a tail without an end.
Real animal, still readable at once: a barn swallow, by the sickle wings, the flat head with the short wide bill, the rust throat and the forked tail.
What cannot be: the tail never stops. It writes what the bird has just flown, and the writing stays in the air and glows.
Motif: the sickle. Big: wings. Medium: tail feathers, crest. Small: the scales of the breast.
Colour: 60 night indigo, 30 cream, 10 thread red and thread blue, the only things that shine."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from skykit2 import *
from chicks import Bird
from fairykit2 import lid_line
GLOW = '#8fb8ff'
K = Sky('sky_12'); b = K.b; B = b.bone
RED = ['#5c1030', '#b81e3c', '#f2423e', '#ff8a5c']; BLUE = ['#152a80', '#1f5fd8', '#2fa4ff', '#8fe4ff']
two = lambda P, f, q: np.where((P[:, 0] > 0)[:, None], ramp([f, *RED[1:]], q), ramp([f, *BLUE[1:]], q))      # right side red, left side blue
def wingart(P, t, x, c, e):
    a = np.abs(P[:, 0]); q = np.clip((a - .30) / 1.30 * .60 + .52 * smooth(.25, 1., t), 0, 1); k = two(P, '#1c2768', smooth(.10, .95, q)); c = mix(k * (1 - .28 * smooth(.35, .0, t))[:, None], two(P, '#ff9a7a', np.full(len(t), 1.)), .75 * smooth(.80, .97, x) * smooth(.1, .4, t)); r = np.exp(-(x / .10) ** 2) * smooth(1., .8, t)
    c = mix(c, two(P, '#ffffff', np.full(len(t), .92)), r * .8); return c, c * (.05 + .30 * smooth(.45, 1., q) + .30 * r * smooth(.1, .5, q))[:, None]
def covart(P, t, x, c, e):
    a = np.abs(P[:, 0]); q = np.clip((a - .35) / 1.2, 0, 1); c = mix(c, two(P, '#26358a', np.full(len(t), .45)), .75 * smooth(.05, .7, q)); return mix(c, two(P, '#8fa0ff', np.full(len(t), .8)), .45 * smooth(.78, .97, np.maximum(x, smooth(.7, 1., t)))), c * 0
def ucovart(P, t, x, c, e):      # the lining runs over into the flight feathers without a step
    a = np.abs(P[:, 0]); q = np.clip((a - .30) / 1.30 * .62 + .16 * t, 0, 1); k = two(P, '#1c2768', smooth(.08, .80, q)); return k * (1 - .22 * smooth(.4, .0, t))[:, None], c * 0
def tailart(P, t, x, c, e): c = mix(two(P, '#1c2768', smooth(.12, .85, t)), two(P, '#ffffff', np.full(len(t), .95)), .8 * np.exp(-(x / .16) ** 2) * smooth(.0, .3, t)); return c, c * (.05 + .50 * smooth(.25, 1., t))[:, None]
SP = dict(c=None)
def seal(P, t, x, c, e):
    """The letter seal: deep rust at the rim, warm in the middle, its last feathers soft and pale."""
    D = P - SP['c']; r = np.sqrt((D[:, 0] / 1.05) ** 2 + (D @ SP['w'] / 1.25) ** 2 + (D @ SP['f'] / 1.6) ** 2) / SP['r']; o = ramp(['#ff9a5c', '#f2603a', '#c93a2c', '#96242a', '#7a1c2c'], np.clip(r, 0, 1)); o = o * (1 - .30 * smooth(.45, .0, t))[:, None]; o = mix(o, o * 1.35 + .03, .6 * smooth(.6, .95, np.maximum(x, t)) * smooth(1., .5, r)); o = mix(o, hexc('#f4c9ae'), smooth(.92, 1.22, r + .24 * (t - .5))); g = smooth(.75, .0, r); return o, o * (.03 + .50 * g)[:, None]
XS = []; SIDE = dict(n=1.)      # XS: where the threads cross, there they shine brightest
def threadart(P, t, x, c, e):
    d = cKDTree(np.array(XS)).query(P)[0] if XS else np.full(len(t), 9.); k = np.exp(-(d / .17) ** 2); o = mix(two(P * 0 + SIDE['n'], '#ffffff', .52 + .36 * smooth(0, .8, t)), hexc('#fff4e4'), .80 * k); return o, o * (.50 + .75 * k)[:, None]
def bodyart(P, t, x, c, e):      # towards the tail the body takes the colour of its two threads
    z = P[:, 2]; a = smooth(.02, -.27, z + .05 * (t - .5)); k = mix(two(P, '#2c3a96', np.full(len(t), .34)), two(P, '#2c3a96', np.full(len(t), .72)), smooth(.3, 1., t)); return mix(mix(c, ramp(['#8d86cc', '#4a55b4', '#2c3a96'], a), a), k, .92 * smooth(-.28, -.52, z)), e * (1 - a)[:, None]
def bellyart(P, t, x, c, e): a = smooth(.02, -.40, P[:, 2] + .06 * (t - .5)); return mix(c, ramp(['#e4daf2', '#b9aee6', '#8f88d6'], np.clip(a * .75 + .25 * t * a, 0, 1)), .95 * a), e * (1 - a)[:, None]
def utailart(P, t, x, c, e): z = smooth(-.48, -.80, P[:, 2]); k = mix(c, two(P, '#cfc6f2', np.full(len(t), .80)), .85 * z); return k * (1 - .25 * smooth(.35, 0, t))[:, None], e
K.colour('utail', ['#a79ee0', '#d9d2f4', '#fbf6ff'], under=.22, art=utailart, rough=.7)
K.colour('back', ['#131a4e', '#26358a', '#4a5fc8'], under=.3, edgec='#7f7cf0', art=bodyart); K.colour('belly', ['#e6c7b4', '#fbeedd', '#fffaf0'], under=.18, barbs=.12, glow=(.0, .06), art=bellyart); K.colour('flank', ['#7a6aa8', '#c7b4d4', '#f6e6dc'], under=.25, art=bellyart)
K.colour('cap', ['#131a4e', '#223086', '#4256c4'], under=.3, edgec='#8a86ff'); K.colour('fcap', ['#0e1442', '#1c2876', '#3348a8'], under=.35); K.colour('ffront', ['#8e2338', '#c9423a', '#f07048'], under=.3); K.colour('front', ['#8e2338', '#d1493c', '#ff8a5c'], under=.25); K.colour('cheek', ['#f0d8c8', '#fff4e6', '#ffffff'], under=.12)
K.colour('prim', ['#1c2768'], art=wingart, rough=.6); K.colour('wcov', ['#131a4e', '#22308a', '#3c50c4'], under=.3, art=covart); K.colour('ucov', ['#1c2768'], art=ucovart, rough=.65); K.colour('seal', ['#c9503a'], art=seal, rough=.65); K.colour('tail', ['#1c2768'], art=tailart, rough=.6)
K.colour('beak', ['#2a1c44', '#3a2858', '#6a4a78'], rough=.5); K.colour('crest', ['#1c2768', '#3448b8', '#8a86ff', '#cfe0ff'], under=.2, glow=(0, .25))
def redart(*a): SIDE['n'] = 1.; return threadart(*a)
def blueart(*a): SIDE['n'] = -1.; return threadart(*a)
K.colour('red', ['#ff5a48'], art=redart, rough=.8); K.colour('blue', ['#3aa0ff'], art=blueart, rough=.8); K.colour('gape', ['#150c2c', '#2a1840'], rough=.8)
# ---- body: a drop with the point behind, the chest full and forward
c = V(0, 1.5, 0); H = .98; hc = V(0, 1.560, .440); T0 = V(0, 1.50, -.60); N0 = V(0, 1.53, .26); K.H, K.hc, K.S, K.L = H, hc, 1.5, .4; K.nk, K.nb, K.tail = [N0, hc], N0, [T0, T0 - Z_ * .3]; h = K.h; SH = V(.125, 1.555, .145)
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, 1.5, -.12)); B('spine', 'hips', c); B('chest', 'spine', V(0, 1.5, .12)); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.05, -.10) * H); B('jaw', 'head', hc + V(0, -.05, .08) * H); B('tail0', 'hips', V(0, 1.5, -.22)); B('tail1', 'tail0', V(0, 1.502, -.34)); B('tail2', 'tail1', V(0, 1.503, -.46))      # the bend of the rump is shared by three joints
b.ell('spine', c + Z_ * .02, [.112, .108, .235], .08); b.ell('chest', c + V(0, -.014, .125), [.138, .134, .215], .09); b.cap('hips', c - Z_ * .08, V(0, 1.500, -.20), .104, .086, .05); b.cap('tail0', V(0, 1.500, -.20), V(0, 1.502, -.33), .086, .065, .05); b.cap('tail1', V(0, 1.502, -.33), V(0, 1.503, -.45), .065, .043, .04); b.cap('tail2', V(0, 1.503, -.45), T0 - Z_ * .08, .043, .012, .04); b.cap('neck', N0, hc + V(0, -.02, -.04), .126, .118, .10)
e_, cc = K._e, K._c; e_('head', (0, .014, -.030), (.136, .108, .165), .05); e_('head', (.046, -.036, .022), (.076, .062, .096), .05); cc('head', (0, .004, .090), (0, -.020, .140), .066, .030, .04); e_('head', (0, .050, .030), (.098, .080, .110), .05); K.nz = .3
def eyepaint(x, y):
    """A dark wet bird eye: night blue, a little lighter where the light gathers below, one small round spark."""
    S = x.shape; dx, dy = x, y + .06; r = np.hypot(dx, dy) / .90; an = np.arctan2(dy, dx); st = noise3(np.stack([np.cos(an) * 3, np.sin(an) * 3, r * .4], 2).reshape(-1, 3), 5., 3).reshape(S) - .5
    C = ramp(['#58aae8', '#3277cc', '#1d489c', '#112a66', '#0a1744'], np.clip((dy.ravel() + .60) / 1.10 + .16 * st.ravel(), 0, 1)).reshape(*S, 3); C = C * (1 + .7 * st)[..., None]; C = mix(C, hexc('#04050f'), smooth(.70, .60, r)); C = mix(C, hexc('#070a26'), smooth(.84, 1.0, r)); E = C * (.35 * smooth(.64, .74, r) * smooth(1., .84, r) * smooth(.15, -.45, dy))[..., None]
    o, g = alive(C, C * .03 + E, x, y, iris=(0., -.06, .90), pupil=(.64, .64), calm=.3, glow=.4, top=.62, light=(-.24, .06), shadow=1.1, glint=0.)
    for px, py, pr, a in ((-.22, .16, .115, .62),): k = a * smooth(pr * 1.35, pr * .15, np.hypot(x - px, y - py)); o[..., :3] = mix(o[..., :3], hexc('#f2f8ff'), k); g[..., :3] = g[..., :3] + k[..., None] * .55
    return o, g
K.eyerim = -.085; K.eyeball((.118, .008, .078), (.86, .02, .50), 8, .088, 1.40, [(-.82, -.10), (-.68, .28), (-.30, .52), (.20, .60), (.64, .42), (.86, .02), (.74, -.42), (.34, -.70), (-.22, -.72), (-.66, -.48)], sink=-.006, hollow=(1.5, 1.35, .85), lift=.34, rim=(.0100, .0140), paint=eyepaint)
b.cap('head', h(.044, .062, .140), h(.140, .066, .030), .017 * H, .013 * H, .06 * H); K.freeze()
# ---- bill: short, wide, a little hooked
Bird.loft(K, [(.008, .108), (.002, .160), (-.012, .206), (-.036, .240)], [(-.026, .108), (-.028, .160), (-.032, .206), (-.039, .240)], [.056, .042, .021, .002], 'beak', 'head'); Bird.loft(K, [(-.028, .104), (-.030, .155), (-.034, .198), (-.040, .228)], [(-.044, .104), (-.045, .155), (-.044, .198), (-.042, .228)], [.052, .038, .018, .002], 'beak', 'jaw', ridge=-.30)
GP = [(lambda pn: pn[0] + pn[1] * .0035)(K.hit(h(0, lerp(-.031, -.094, q ** .85), .06), V(np.sin(a), 0, np.cos(a)), .4)) for q, a in zip(np.linspace(0, 1, 16), np.linspace(.32, 1.02, 16))]; K.yarn(GP, lambda t: .0050 * H * pch([0, .3, .8, 1.], [1., 1., .6, .05])(t), 'gape', 'head', plies=1, m=26, seg=6, mirror=True)      # the wide mouth of a bird that catches in flight
# ---- head feathers: rust forehead, indigo cap, cream cheeks
eye = K.ball_
for r_ in range(13):
    q = r_ / 12; z = lerp(.150, -.170, q); rr = lerp(.62, 1.2, smooth(0, .5, q))
    if z > -.005: continue
    for j in range(16):
        a = .27 * (j + .5 * (r_ % 2)) / rr ** .4
        if a > PI: continue
        p, n = K.hit(h(0, -.012, z), V(np.sin(a), np.cos(a), 0), .4); mid = a < .02; p[0] *= not mid
        if np.linalg.norm(p - eye['c'] - eye['d'] * eye['R']) / H < .104 or (a > 1.0 and a < 1.75 and z > .035) or (a > 1.9 and z > .02 and z < .19 and q > .9): continue
        if (a < 1.0 and z > .128) or (a > 1.75 and z > .10): continue
        pn = 'front' if a > 1.80 or (a < .5 and z > .110) else 'cap' if a < 1.60 + .35 * smooth(.05, -.12, z) else 'front'
        K.hug(p, (n[0] * .30, -.25 * q, -1), n, .078 * rr ** .85 * H, .0245 * rr ** .5 * H, pn, 'head', 'petal', .002, .0045, .13, mirror=not mid, m=7)
from forge import field, grads
GA = np.array(GP); g_ = np.random.default_rng(12); Q = g_.uniform(h(0, -.17, -.03), h(.19, .17, .22), (160000, 3)); Q = Q[np.abs(field(K.base, Q)) < .03]
for _ in range(8): Q = Q - grads(K.base, Q) * field(K.base, Q)[:, None] * .9
Q = Q[np.abs(field(K.base, Q)) < .002]; QN = grads(K.base, Q); QT = cKDTree(Q); dead = np.zeros(len(Q), bool); seen = 0
E_ = lambda q: ((q - eye['c']) @ eye['u'] / eye['z'], (q - eye['c']) @ eye['v'] / eye['z']); at = lambda x, y: float(poly(np.array([x]), np.array([y]), eye['shape'])[0])
for i in range(len(Q)):      # the face: hundreds of tiny flat feathers lying back from the bill; round the eye they follow the lid
    if dead[i]: continue
    p, n = Q[i], unit(QN[i]); dead[QT.query_ball_point(p, .0135 * H)] = True; u = (p - hc) / H; e0 = 9.
    if u[0] < .002: continue
    f = unit(V(n[0] * .15, -.12, -1.) - n * (V(n[0] * .15, -.12, -1.) @ n))
    if (p - eye['c']) @ eye['d'] > 0:
        x, y = E_(p); e0 = at(x, y)
        if e0 < .05: continue
        gr = V(at(x + .02, y) - e0, at(x, y + .02) - e0, 0); gr = gr / (np.hypot(*gr[:2]) + 1e-9); r_ = eye['u'] * gr[0] + eye['v'] * gr[1]; tg = eye['v'] * gr[0] - eye['u'] * gr[1]; tg = tg * (np.sign(tg @ f) or 1.); w_ = tg + r_ * .30; w_ = unit(w_ - n * (w_ @ n)); f = unit(lerp(f, w_, float(smooth(.75, .25, e0))))
    L_ = .046 * g_.uniform(.85, 1.15) * float(lerp(.70, 1.2, smooth(.15, .0, u[2]))) * H * (.75 if e0 < .3 else 1.)
    if min(np.linalg.norm(GA - (p + f * L_ * q), axis=1).min() for q in (0, .35, .7, 1.)) < .0075 * H: continue
    low = u[1] < lerp(-.018, -.080, smooth(.0, .09, u[0])) and (e0 > .30 or u[2] > .10); K.hug(p, f, n, L_, .0092 * H, 'ffront' if low or (u[0] < .046 and u[1] > -.02 and u[2] > .075 and e0 > .3) else 'fcap', 'head', 'cov', .0014, .0022, .05, m=6, nx=3); G_, O__, t_, *R_ = K.hugs[-1]; K.hugs[-1] = (G_, np.stack([.0008 + .0042 * t_ + .0009 * (1 - x_ * x_) - .0022 * (1 - smooth(0, .25, t_)) for x_ in R_[0]]), t_, *R_); seen += 1      # hug() sinks a root 14 mm deep, far too much for feathers this small
print('face feathers', seen)
for i, (a, L_, w) in enumerate(((0, .42, .034), (.42, .36, .031), (.84, .28, .027))):      # crest: three pairs of small sickles laid back by the speed
    p, n = K.hit(h(0, .0, -.085 - .012 * i), V(np.sin(a), np.cos(a), -.1), .4); mid = a < .02; p[0] *= not mid; K.quill(p - n * .018, V(n[0] * .30, .20, -1), V(n[0], 1, .2), L_ * H, w * H, 'crest', 'head', 'sickle', bend=.16, camber=.4, mirror=not mid, m=12)
# ---- breast: rust shield with the spool
F = unit(V(0, -.80, .60)); SC, _ = K.hit(V(0, 1.50, .24), F, .5); SP.update(c=SC, w=np.cross(X_, F), f=F, r=.175); BL = catmull([V(0, 1.55, .36), V(0, 1.5, .10), V(0, 1.5, -.20), V(0, 1.505, -.44), T0], 100); jit = np.random.default_rng(4)
for i in range(24):
    q = i / 23; k = int(q * 99); o = BL[k]; sz = lerp(1., .72, smooth(.4, 1., q)); m_ = 17 if q < .6 else 12 if q < .85 else 8
    for j in range(m_ + 1):
        a = PI * (j + .5 * (i % 2)) / m_
        if a > PI + .01 or o[2] < -.53: continue
        dr = Y_ * np.cos(a) + X_ * np.sin(a); mid = a < .02 or a > PI - .02; p, n = K.hit(o, dr, .5); p[0] *= not mid; th = a / PI
        if np.linalg.norm(p - hc) < .138 or np.linalg.norm(p - SH) < .075: continue
        dS = np.linalg.norm(p + V(0, 0, -.045) - SC); pn = 'seal' if dS < .205 and th > .36 else 'back' if dS < .262 and th > .36 else 'back' if th < .50 else 'flank' if th < .60 else 'belly'
        K.hug(p, V(0, 0, -1) + X_ * jit.uniform(-.08, .08), n, .112 * sz * (1 + .30 * smooth(.34, .12, q) + (.65 if pn in ('belly', 'flank') and -.26 < p[2] < .16 else 0)) *      # long enough to bridge the joints of chest, back and hips
               jit.uniform(.94, 1.08), .034 * sz * (.9 if pn == 'seal' else 1), pn, 'chest' if q < .34 else 'spine' if p[2] > -.09 else 'hips' if p[2] > -.21 else 'tail0' if p[2] > -.33 else 'tail1' if p[2] > -.45 else 'tail2', 'cov', .004, (.008 if pn == 'seal' or pn == 'back' and (th < .40 or q < .34) else .004 if pn != 'back' else .0025), .18 if pn != 'back' or th < .40 or q < .34 else .08, mirror=not mid, m=8, nx=5 if pn == 'seal' else 3)
# ---- the wings: two sickles
for q, s_ in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1); B('wa' + s_, 'chest', SH * m); B('wb' + s_, 'wa' + s_, V(.40, 1.60, .29) * m)
LEAD = catmull([SH, V(.30, 1.600, .285), V(.46, 1.615, .310), V(.90, 1.630, .160), V(1.34, 1.585, -.200), V(1.70, 1.500, -.720), V(1.90, 1.430, -1.22)], 400); lead = lambda s: LEAD[int(np.clip(s, 0, 1) * 399)]
b.slab('waR', SH - X_ * .05, V(.30, 1.598, .262), .060, .040, Y_, .62, .05); b.slab('wbR', V(.30, 1.598, .262), V(.50, 1.612, .285), .040, .024, Y_, .62, .03); b.slab('wbR', V(.50, 1.612, .285), V(.82, 1.62, .19), .024, .008, Y_, .62, .02)
TIPS = [(1.90, 1.430, -1.22), (1.70, 1.46, -1.02), (1.52, 1.485, -.83), (1.35, 1.505, -.655), (1.19, 1.52, -.505), (1.04, 1.53, -.38), (.90, 1.54, -.275), (.77, 1.55, -.195), (.65, 1.555, -.135), (.54, 1.555, -.100), (.43, 1.555, -.085), (.33, 1.555, -.085), (.24, 1.55, -.10)]; N = len(TIPS)
def feather(i, a0, a1, off, w, pal, prof='sickle', back=True, sg=1, **k):
    """One flight feather along its own curve between the front edge and its tip. a0, a1: which part of the curve."""
    s = i / (N - 1); r0 = lead(lerp(.36, .015, s ** .75)) - V(0, 0, .012); tp = V(*TIPS[int(i)]) if float(i).is_integer() else lerp(V(*TIPS[int(i)]), V(*TIPS[min(N - 1, int(i) + 1)]), i % 1); L = np.linalg.norm(tp - r0); u = unit(tp - r0); fw_ = unit(V(u[2], 0, -u[0]) * -1); fw_ = fw_ if fw_ @ V(1, 0, 1) > 0 else -fw_; g = np.linspace(0, 1, 9)[:, None]; bow = lerp(.185, .03, s ** .6)
    C = r0 + (tp - r0) * g + fw_ * L * bow * 4 * g * (1 - g) + Y_ * (.022 * L * 4 * g * (1 - g)); C = paths(C, np.linspace(a0, a1, 9)); K.vane(C, Y_ * sg, w, pal, 'wbR' if s < .62 else 'waR', prof, off=off, back=back, **k)
stk = lambda i: .0055 * (i if i <= 6 else 12 - i); twi = lambda i: .10 if i <= 6 else -.10      # the hand is laid upwards from tip to wrist, the arm downwards from there, as tips and roots lie: so no feather cuts through the next
for i in range(N): s = i / (N - 1); feather(i, 0, 1, stk(i), lerp(.054, .058, s), 'prim', 'sickle' if i < 8 else 'cov', m=22, twist=twi(i), lead=.75, trail=1.15)
for sg in (1, -1):      # each covert lies on the outside of the flight feather under it, above and below
    for r, (f, w, cnt) in enumerate(((.46, .042, 19), (.29, .036, 20), (.16, .031, 21))):
        for j in range(cnt): i = j / (cnt - 1) * (N - 1); s = i / (N - 1); feather(i, .0, lerp(f * .86, f * 1.12, s), .021 + .009 * r + sg * stk(i) + (sg < 0) * .045 * float(smooth(.5, 1., s)), w * lerp(.85, 1.05, s), 'wcov' if sg > 0 else 'ucov', 'cov', back=False, sg=sg, m=12, twist=twi(i))
    for j in range(9): K.vane([lead(j / 9 * .42) + V(0, sg * .010, .006), lead(j / 9 * .42 + .05) + V(0, sg * .016, .004), lead(j / 9 * .42 + .11) + V(0, sg * .008, -.012)], Y_ * sg, .030 - .0016 * j, 'wcov', 'waR' if j < 5 else 'wbR', 'petal', back=False, m=7)
# ---- pose: hard over in a turn, the breast with the spool towards you, the head held level
CAM, RT = unit(V(.5, .16, .87)), V(.87, 0, -.5); W = Pose(K); fwd = unit(-.80 * RT + .50 * CAM + .20 * Y_); xh = unit(np.cross(Y_, fwd)); BA = rad(60); upb = Y_ * np.cos(BA) - xh * np.sin(BA)
bow = lambda a: (fwd * np.cos(rad(a)) + upb * np.sin(rad(a)), upb * np.cos(rad(a)) - fwd * np.sin(rad(a))); W.set('hips', *bow(-4)); W.set('spine', *bow(7)); W.set('chest', *bow(19)); H1, H2 = bow(-4); T1, T2 = unit(-.95 * RT + .30 * CAM - .16 * Y_), unit(-CAM * .85 + Y_ * .25); [W.set(f'tail{i}', unit(lerp(H1, T1, q)), unit(lerp(H2, T2, q))) for i, q in enumerate((.36, .70, 1.))];      # bent like a bow into the turn
hf = unit(-.62 * RT + .78 * CAM + .02 * Y_); xn = unit(np.cross(Y_, hf)); W.set('neck', unit(fwd * .55 + hf * .45), unit(upb * .6 + Y_ * .4)); W.set('head', hf, Y_ * np.cos(rad(14)) - xn * np.sin(rad(14)))
# ---- the tail: two long feathers that never end. The way they have come still hangs in the air
for i, (x1, z1) in enumerate(((.045, -.80), (.12, -.86), (.21, -.98))): K.vane([T0 + V(.012 + .010 * i, .004 * i, .10), T0 + V(.03 + .03 * i, 0, -.10), V(x1, 1.50, z1)], Y_, .046, 'tail', 'tail2', 'cov', m=11)
def rump(z0, L0, cnt, bone, w, lay):      # one ring of long feathers that starts in the skin and lies back over the next ring and the tail
    for j in range(cnt + 1):
        a = PI * j / cnt; mid = j in (0, cnt); dr = V(np.sin(a) * (not mid), np.cos(a), 0); p, n = K.hit(V(0, 1.503, z0), dr, .4); p[0] *= not mid; dn = a > PI * .52; l = L0 * (1.30 if dn else 1.) * (1 - .10 * abs(np.sin(2 * a)))
        K.quill(p - n * .012, -Z_ - dr * (.17 - lay), n, l, w * (1.1 if dn else 1.), 'utail' if dn else 'back', bone, 'petal', bend=.02, camber=.30, mirror=not mid, m=9)
for q_ in ((-.40, .20, 6, 'tail1', .023, .04), (-.47, .22, 6, 'tail2', .021, .06), (-.53, .24, 4, 'tail2', .020, .09)): rump(*q_)
TP = V(.50, 1.475, -1.62); K.vane([T0 + V(.035, .012, .12), V(.150, 1.505, -.74), V(.330, 1.50, -1.02), V(.445, 1.49, -1.32), TP], Y_, .070, 'tail', 'tail2', pch([0, .08, .30, .65, .9, 1.], [.4, .8, 1., .60, .30, .14]), m=26)
LOOP = ((1.90, .0, -.62, .05, 1), (2.22, -.14, -.52, .5, .87), (2.47, -.44, -.40, .93, .36), (2.46, -.82, -.35, .9, -.42), (2.18, -1.09, -.30, .36, -.93), (1.82, -1.08, -.30, -.4, -.92), (1.56, -.80, -.35, -.93, -.37), (1.56, -.42, -.45, -.95, .3), (1.76, -.06, -.62, -.8, .6), (2.10, .24, -.72, -.55, .83), (2.44, .36, -.80, -.25, .97))
TW = [W.world('tail2', TP * V(q, 1, 1)) for q in (1, -1)]; D0 = [unit(W.world('tail2', TP * V(q, 1, 1)) - W.world('tail2', V(.476 * q, 1.482, -1.47))) for q in (1, -1)]; O_ = W.world('chest', c); scr = lambda p: ((p - O_) @ unit(RT), (p - O_) @ Y_, (p - O_) @ CAM); pic = lambda x, y, d=0.: O_ + unit(RT) * x + Y_ * y + unit(CAM * V(1, 0, 1)) * d
print('tail heads', [np.round([d @ unit(RT), d @ Y_, d @ CAM], 2) for d in D0]); print('in the picture: tail', [np.round(scr(p), 2) for p in TW], 'wings', [np.round(scr(W.world('wbR', TIPS[0] * V(q, 1, 1))), 2) for q in (1, -1)], 'head', np.round(scr(W.world('head', hc)), 2))
CP = {}
for q, pal, tw, d0, o in ((1, 'red', TW[0], D0[0], 1.), (-1, 'blue', TW[1], D0[1], -1.)):
    way = [tw - d0 * .16, tw, pic(1.62, .50, -.55) if q > 0 else tw + d0 * .20, *[pic(x + .036 * o * nx, y + .036 * o * ny, d + (q < 0) * (-.30, -.24, -.14, -.05, *[0] * 9)[i_]) for i_, (x, y, d, nx, ny) in enumerate(LOOP)]]; CP[pal] = paths(np.array([W.rest('tail2', p) for p in way]), np.linspace(0, 1, 260), 900)
    from scipy.ndimage import gaussian_filter1d; k_ = smooth(0, .03, np.linspace(0, 1, 260))[:, None]; CP[pal] = lerp(CP[pal], gaussian_filter1d(CP[pal], 7., axis=0, mode='nearest'), k_)
flat2 = {n: np.array([scr(W.world('tail2', p))[:2] for p in C]) for n, C in CP.items()}      # crossings as the eye sees them
for n, m in (('red', 'blue'), ('red', 'red'), ('blue', 'blue')):
    D = np.linalg.norm(flat2[n][:, None] - flat2[m][None], axis=2); ij = np.abs(np.arange(260)[:, None] - np.arange(260)[None]); D = np.where(ij < 40, 9., D)
    for i, j in zip(*np.nonzero(D < .012)): XS += [CP[n][i], CP[m][j]]
for q, pal in ((1, 'red'), (-1, 'blue')): K.yarn(CP[pal], lambda t: .0078 * pch([0, .06, .5, .85, 1.], [1.25, 1.05, .95, .70, .45])(t), pal, B('veil' + ('1' if q > 0 else '2'), 'tail2', TP * V(q, 1, 1)), plies=1, m=170, seg=6)
K.lay()
# ---- skin under the feathers
K.ball = K.ball_; LID = lid_line(K, '#0d1240', .005, .012, .8)
K.coat('#26358a', '#26358a', '#f7eef0', 'feather', .036, under=lambda A, N: smooth(.05, .35, -N[:, 1]) * smooth(.30, .16, A[:, 2]), marks=[K.m_region('#1c2768', (.55, 1.62, .2), (.45, .2, .4)), K.m_region('#1c2768', (.23, 1.58, .16), (.13, .09, .15)), K.m_region('#2c3a96', (0, 1.5, -.56), (.12, .12, .20)), K.m_head('#c23f34', (0, -.12, .05), (.16, .085, .20)), K.m_head('#c9503a', (0, .050, .150), (.052, .055, .060), .3), K.m_head('#111744', (.105, -.008, .080), (.080, .078, .11)), LID], tone=.08, gap=.25); K.headr = .20; K.shade = (.70, .74, 1.); K.alive = .05; K.lift = .25
from wonder import wonder
# no flow= on the threads: the game pushes flowing points 2 to 5 cm along their normals, which blows an 8 mm thread up into a wide ribbon; the bones veil1, veil2 move them
wonder(K, ends=[('red', .86), ('blue', .86)], into='light', trace='light', colors=['#26358a', '#ffd9cc', '#ffffff'], power=tuple(float(q) for q in SC + F * .04), reach=.26)
K.save(tris=46000)
# ---- the two threads share their bones: each hangs on its own feather, but from the loop on both follow the mean of veil1 and veil2, so their crossing never drifts apart
import wonder as wd
def share(path):
    g_, V_ = wd.load(path); nm = [g_['nodes'][j]['name'] for j in g_['skins'][0]['joints']]; j1, j2 = nm.index('veil1'), nm.index('veil2'); m = 0
    for pr in g_['meshes'][0]['primitives']:
        A_ = pr['attributes']; v, J, w = [wd.arr(g_, V_, A_[q]) for q in ('POSITION', 'JOINTS_0', 'WEIGHTS_0')]; own = J[np.arange(len(v)), w.argmax(1)]; J, w = J.copy(), w.copy(); full = 255 if w.dtype == np.uint8 else 65535 if w.dtype == np.uint16 else 1.
        for me, ot, C in ((j1, j2, CP['red']), (j2, j1, CP['blue'])):
            z = np.flatnonzero(own == me)
            if not len(z): continue
            k = .5 * smooth(.02, .22, cKDTree(C).query(v[z])[1] / (len(C) - 1)); a_ = np.round(k * full) if full > 1 else k; J[z] = 0; w[z] = 0; J[z, 0], J[z, 1] = me, ot; w[z, 0], w[z, 1] = full - a_, a_; m += len(z)
        for q, x in (('JOINTS_0', J), ('WEIGHTS_0', w)):
            ac = g_['accessors'][A_[q]]; o = ac.get('byteOffset', 0); b_ = bytearray(V_[ac['bufferView']]); d_ = x.tobytes(); b_[o:o + len(d_)] = d_; V_[ac['bufferView']] = bytes(b_)
    wd.store(path, g_, V_); print('threads share their bones:', m, 'points')
share(sys.argv[1])
