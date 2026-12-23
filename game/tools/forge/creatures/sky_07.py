"""SKY 7. ALBATLAS, the bird the oldest sea chart was drawn from. Size 8 m.
Power: the growing edge of the map near its wingtips, where golden pen points still draw the coast; from there long streams of wind run back, Long Wing / Low Pass.

One idea: it has flown round the whole world, and its wings remember. Their skin is a living sea chart, coasts, shoals and the dotted line of its own way; towards the tips the chart runs out into blank white, and there it is still being drawn.
Real animal, still readable at once: an albatross, by the longest and narrowest wings of all, the heavy hooked bill and the small dark eye under its brow.
What cannot be: the coastlines go on growing while you look, with a drop of light at the end of each.
Motif: the line. Big: wings. Medium: bill, mantle. Small: the coasts.
Colour: 60 sail white, 25 slate and ink blue, 10 parchment, 5 amber gold, the only thing that shines."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from skykit2 import *
from chicks import Bird, legs
from fairykit2 import lid_line
from forge import field, grads
K = Sky('sky_07'); b = K.b; B = b.bone
def beakart(P, t, x, c, e):
    q = (P - K.hc) / K.H; y, z = q[:, 1], q[:, 2]; o = ramp(['#d9826a', '#e8a884', '#efc79c', '#f2d5ab'], np.clip((z - .09) / .26 + .22 * (noise3(P * np.array([1, 1, .25]), 38., 3) - .5), 0, 1)); o = mix(o, hexc('#f8e4c4'), .45 * smooth(.012, .040, y) * smooth(.34, .28, z)); nail = smooth(.362, .374, z + .35 * (y + .02)); o = mix(o, ramp(['#d99a62', '#b9713f'], np.clip((.02 - y) / .09, 0, 1)), .85 * nail)
    for d in (y - np.interp(z, [.08, .20, .30, .38], [.020, .012, -.002, -.010]), (z + .35 * (y + .02) - .368) * 1.): o = mix(o, hexc('#8d4a3a'), .62 * smooth(.0030, .0008, np.abs(d)) * smooth(.40, .37, z))
    return o * (1 - .35 * smooth(.125, .098, z))[:, None], o * .03
def beak2art(P, t, x, c, e): o, l = beakart(P + np.array([0, .16, 0]) * K.H, t, x, c, e); return mix(o, hexc('#d58a6a'), .35), l
# ---- the chart. u: metres along the wing, w: metres back from its front edge line; every feather paints its piece of the same sheet
SEED = dict(R=3.7, L=11.2)
def land(u, w, sd):
    P = np.c_[u, w, np.full(len(u), sd)]; q = np.c_[noise3(P + 5., 1.6, 2), noise3(P + 9., 1.6, 2)] - .5; P = P + np.c_[q * .30, np.zeros(len(u))]; return noise3(P, 2.3, 5, .52)
def line(f, g, iso, wd): return smooth(1.35, .55, np.abs(f - iso) / g / wd)      # a pen line of the same width everywhere, wd in metres
def route(u, sd): return -.075 + .085 * np.sin(u * 2.7 + sd) - .03 * np.sin(u * 6.1 + 2 * sd)
def chart(P):
    """Colour, light. Runs out into white between u = 1.5 and 2.2."""
    n = len(P); u = np.abs(P[:, 0]); w = P[:, 2]; o, lit = np.zeros((n, 3)), np.zeros(n)
    for m, sd in ((P[:, 0] >= 0, SEED['R']), (P[:, 0] < 0, SEED['L'])):
        if not m.any(): continue
        a, z = u[m], w[m]; h_ = .004; f = land(a, z, sd); g = np.hypot(land(a + h_, z, sd) - f, land(a, z + h_, sd) - f) / h_ + .12; wob = noise3(np.c_[a, z, np.full(len(a), sd + 40)], 3., 3) - .5; front = 1.98 + .9 * wob; ink = smooth(.16, -.10, a - front); wash = smooth(2.0, 1.15, a + .9 * wob); iso = .535
        paper = ramp(['#f6ecd6', '#fbf5e8', '#ffffff'], np.clip(a / 2.2, 0, 1)) * (.97 + .06 * noise3(np.c_[a, z, np.full(len(a), 3.)], 22., 3))[:, None]; dl = (f - iso) / g      # metres from the coast, + is land
        sea = ramp(['#5d9cc8', '#a5cde2', '#dcebee'], np.clip(-dl / .085, 0, 1)); c = mix(paper, sea, .85 * wash * (dl < 0) * smooth(.16, .0, -dl)); c = mix(c, ramp(['#e9b96c', '#f3d9a2', '#e8dcb0'], np.clip(dl / .06, 0, 1)), .80 * wash * (dl >= 0))
        INK = hexc('#1d3560')
        for i_, wd, k in ((0, .0042, 1.), (-.011, .0016, .60), (-.024, .0014, .42), (-.040, .0013, .28)): c = mix(c, INK, k * ink * smooth(1.35, .55, np.abs(dl - i_) / wd))      # the coast and the shoal lines that follow it out to sea
        hill = smooth(.020, .036, dl) * smooth(.34, .22, np.abs(((a * 1. + z * .35) / .017) % 1 - .5)) * smooth(.48, .60, noise3(np.c_[a, z, np.full(len(a), 77.)], 12., 2)); c = mix(c, hexc('#7a5a3c'), .55 * hill * ink)
        for ox, oz in ((.42, .52), (1.52, -.62)):      # the straight wind lines of an old sea chart
            an = np.arctan2(z - oz, a - ox); r = np.hypot(a - ox, z - oz); st = PI / 16; c = mix(c, hexc('#b98a52'), .34 * ink * (dl < -.004) * smooth(1.4, .5, np.abs((an / st + .5) % 1 - .5) * st * r / .0011))
        rt = z - route(a, sd); ds = np.abs((a / .040) % 1 - .5) < .30; q = smooth(1.3, .6, np.abs(rt) / .0048) * ds * smooth(.22, .30, a); c = mix(c, hexc('#d2502e'), q * smooth(.10, -.02, a - 2.06))      # its own way round the world
        pen = np.exp(-((a - front + .02) / .085) ** 2); ln = smooth(1.4, .5, np.abs(dl) / .0062); c = mix(c, hexc('#ffb43c'), pen * ln); hal = pen * np.exp(-(dl / .020) ** 2); c = mix(c, hexc('#ffdf9a'), .55 * hal); o[m] = c; lit[m] = pen * ln + .35 * hal
    return o, lit
def wingart(P, t, x, c, e):      # flight feathers: the chart, a clean slate hem behind
    o, l = chart(P); tip = smooth(.80, .90, t) * smooth(2.25, 1.85, np.abs(P[:, 0])); o = mix(o, ramp(['#3f536f', '#2b3b55'], t), tip); o = o * (1 - .16 * smooth(.86, 1., x) - .10 * np.exp(-(x / .05) ** 2))[:, None]; return o, hexc('#ffb03a') * (1.1 * l * (1 - tip))[:, None] + o * .05
def covart(P, t, x, c, e): o, l = chart(P); o = o * (1 - .13 * smooth(.80, 1., np.maximum(x, smooth(.86, 1., t))))[:, None]; k = smooth(.62, .24, np.abs(P[:, 0]) + .25 * (t - .5)); o = mix(o, ramp(['#33445f', '#566b8a', '#8fa3bd'], np.clip(t * .7 + .2 * x, 0, 1)), k); return o, hexc('#ffb03a') * (1.1 * l * (1 - k))[:, None] + o * .05
def ucovart(P, t, x, c, e): o, l = chart(P); o = o * (1 - .13 * smooth(.80, 1., np.maximum(x, smooth(.86, 1., t))))[:, None]; return o, hexc('#ffb03a') * (1.1 * l)[:, None] + o * .05
K.colour('prim', ['#f8f8f4'], art=wingart, rough=.75); K.colour('wcov', ['#f8f8f4'], art=covart, rough=.75); K.colour('ucov', ['#f8f8f4'], art=ucovart, rough=.75); K.colour('edge', ['#2f3e59', '#48607f', '#6c84a3'], under=.2, rough=.75)
K.colour('back', ['#2b3a54', '#50658a', '#93a8c4'], under=.28, edgec='#b9c8da', rough=.8); K.colour('mid', ['#7f93ae', '#b9c7d8', '#e8eef4'], under=.22, rough=.8); K.colour('belly', ['#e6e9ee', '#f4f5f4', '#fbfaf7'], under=.05, barbs=.08, rough=.8); K.colour('face', ['#e9eaec', '#f6f6f3', '#fbfaf7'], under=.05, rough=.8); K.colour('cap', ['#1f2b42', '#33456a', '#5d759c'], under=.25, rough=.8)
K.colour('tail', ['#eceff2', '#ffffff', '#ffffff', '#4a5f7e', '#32435f'], under=.18, rough=.75); K.colour('beak', ['#d98560', '#eda76c', '#f5c98a', '#f7d9a4', '#dd9a66'], art=beakart, rough=.72); K.colour('beak2', ['#c9785a', '#e09a68', '#efc08a'], art=beak2art, rough=.72); K.colour('tube', ['#d9907a', '#e9b08a', '#8d4a3a'], rough=.72); K.colour('gape', ['#33232c', '#4a3038'], rough=.8); K.colour('web', ['#c98a86', '#dca79c', '#e9c2b0'], under=.1, rough=.6); K.colour('claw', ['#6a5560', '#a58c8c'], rough=.6)
# ---- body: a long deep hull, the neck drawn in, the head heavy
c = V(0, 1.5, 0); H = 1.06; hc = V(0, 1.590, .560); T0 = V(0, 1.515, -.60); N0 = V(0, 1.545, .36); K.H, K.hc, K.S, K.L = H, hc, 1.5, .4; K.nk, K.nb, K.tail = [N0, hc], N0, [T0, T0 - Z_ * .3]; h = K.h; SH = V(.135, 1.590, .185)
for n_, p_, o_ in (('root', None, [0, 0, 0]), ('hips', 'root', V(0, 1.5, -.20)), ('spine', 'hips', c), ('chest', 'spine', V(0, 1.5, .14)), ('neck', 'chest', N0), ('head', 'neck', hc + V(0, -.05, -.10) * H), ('jaw', 'head', hc + V(0, -.05, .08) * H), ('tail0', 'hips', V(0, 1.505, -.34)), ('tail1', 'tail0', V(0, 1.512, -.48))): B(n_, p_, o_)
b.ell('spine', c + V(0, -.004, .02), [.150, .142, .30], .09); b.ell('chest', c + V(0, -.018, .17), [.176, .166, .235], .10); b.cap('hips', c - Z_ * .12, V(0, 1.503, -.32), .134, .106, .07); b.cap('tail0', V(0, 1.503, -.32), V(0, 1.512, -.46), .106, .066, .06); b.cap('tail1', V(0, 1.512, -.46), T0, .066, .024, .05); b.cap('neck', V(0, 1.53, .31), hc + V(0, -.015, -.05), .142, .118, .11)
e_, cc = K._e, K._c; e_('head', (0, .008, -.035), (.120, .108, .165), .06); e_('head', (0, -.006, .070), (.082, .080, .105), .06); e_('head', (.044, -.044, .020), (.066, .056, .100), .05); K.nz = .4
def eyepaint(x, y):
    """Small, dark, patient: umber that turns to amber below, one soft spark."""
    S = x.shape; dx, dy = x, y + .04; r = np.hypot(dx, dy) / .94; an = np.arctan2(dy, dx); st = noise3(np.stack([np.cos(an) * 3, np.sin(an) * 3, r * .4], 2).reshape(-1, 3), 5., 3).reshape(S) - .5
    C = ramp(['#e0a050', '#a8652c', '#64381e', '#371f16', '#1f1314'], np.clip((dy.ravel() + .62) / 1.15 + .16 * st.ravel(), 0, 1)).reshape(*S, 3); C = C * (1 + .7 * st)[..., None]; C = mix(C, hexc('#070508'), smooth(.66, .56, r)); C = mix(C, hexc('#120b10'), smooth(.84, 1., r)); E = C * (.30 * smooth(.60, .72, r) * smooth(1., .84, r) * smooth(.15, -.45, dy))[..., None]
    o, g = alive(C, C * .03 + E, x, y, iris=(0., -.04, .94), pupil=(.60, .60), calm=.3, glow=.35, top=.60, light=(-.24, .10), shadow=1.1, glint=0.); k = .85 * smooth(.17, .05, np.hypot(x + .24, y - .18)); o[..., :3] = mix(o[..., :3], hexc('#fff8ee'), k); g[..., :3] = g[..., :3] + k[..., None] * .5; return o, g
K.eyerim = -.085; K.eyeball((.098, .016, .050), (.84, .03, .55), 6, .064, 1.32, [(-.86, -.08), (-.70, .30), (-.30, .52), (.20, .58), (.66, .42), (.88, .02), (.76, -.42), (.36, -.70), (-.22, -.74), (-.68, -.50)], sink=-.010, hollow=(1.25, 1.15, .60), lift=.30, rim=(.0055, .0090), paint=eyepaint)
b.cap('head', h(.046, .062, .096), h(.112, .062, -.004), .013 * H, .012 * H, .06 * H)      # the brow, a captain's cap drawn down over the eye
# ---- legs: short, webbed; in the air they trail under the tail
J = [V(.082, 1.42, -.17), V(.098, 1.330, -.110), V(.098, 1.235, -.165), V(.100, 1.105, -.125)]; TOE = ((-30, .170, .0150), (3, .195, .0160), (36, .170, .0150)); claws = legs(K, J, [.072, .040, .022, .019], TOE, foot=.026, thigh=([.080, 1.40, -.165], [.066, .078, .085], .05), base=1.085); K.freeze(); claws(.7)
for (a0, l0, _), (a1, l1, _) in zip(TOE[:-1], TOE[1:]):      # the webs
    A_ = V(.100, 1.100, -.125); X = np.linspace(0, 1, 7); t = np.linspace(.12, 1, 8); G = np.stack([np.stack([A_ + V(np.sin(rad(lerp(a0, a1, q))), 0, np.cos(rad(lerp(a0, a1, q)))) * lerp(l0, l1, q) * .97 * (1 - .20 * np.sin(PI * q) * s_) * s_ + Y_ * (.012 * (1 - s_) - .003 * np.sin(PI * q)) for s_ in t]) for q in X]); K.grid(G, t, np.linspace(-1, 1, 7), Y_, 'web', 'bdR', th=.0025)
# ---- bill: long, deep, hooked, with the tube of a sea bird along its side
Bird.loft(K, [(.040, .085), (.040, .165), (.020, .250), (.012, .325), (.014, .380), (-.006, .424), (-.050, .444), (-.076, .438)], [(-.034, .100), (-.036, .165), (-.040, .250), (-.044, .325), (-.048, .370), (-.056, .400), (-.072, .424), (-.080, .440)], [.060, .050, .037, .031, .031, .026, .012, .002], 'beak', 'head', n=34)
Bird.loft(K, [(-.036, .096), (-.038, .165), (-.042, .250), (-.046, .325), (-.052, .386)], [(-.070, .085), (-.071, .165), (-.070, .250), (-.070, .325), (-.060, .392)], [.050, .042, .031, .024, .006], 'beak2', 'jaw', ridge=-.30)
K.yarn([h(.046, .016, .112), h(.043, .016, .160), h(.036, .012, .195), h(.031, .008, .222)], lambda t: .0075 * H * pch([0, .4, .85, 1.], [.7, 1., .9, .5])(t), 'tube', 'head', plies=1, m=14, seg=8, mirror=True)
GP = [h(.0525, -.036, .112), h(.045, -.038, .165), h(.034, -.042, .250), h(.027, -.046, .325), h(.022, -.051, .372)]; K.yarn(GP, lambda t: .0040 * H * pch([0, .2, .8, 1.], [.5, 1., .8, .1])(t), 'gape', 'head', plies=1, m=20, seg=6, mirror=True)
# ---- feathers: one coat from the bill to the tail, tiny on the face, broad on the back; round the eye they follow the lid
eye = K.ball_; g_ = np.random.default_rng(12); Q = g_.uniform((0, 1.28, -.64), (.22, 1.80, .76), (420000, 3)); Q = Q[np.abs(field(K.base, Q)) < .03]
for _ in range(8): Q = Q - grads(K.base, Q) * field(K.base, Q)[:, None] * .9
Q = Q[(np.abs(field(K.base, Q)) < .002) & (Q[:, 1] > 1.32)]; QN = grads(K.base, Q); QT = cKDTree(Q); dead = np.zeros(len(Q), bool); cnt = 0
E_ = lambda q: ((q - eye['c']) @ eye['u'] / eye['z'], (q - eye['c']) @ eye['v'] / eye['z']); at = lambda x, y: float(poly(np.array([x]), np.array([y]), eye['shape'])[0])
for i in range(len(Q)):
    if dead[i]: continue
    p, n = Q[i], unit(QN[i]); z = p[2]; hd = float(smooth(.30, .50, z)); face = float(smooth(.52, .62, z)); L_ = lerp(lerp(.120, .070, hd), .036, face) * float(lerp(.80, 1., smooth(-.56, -.36, z))); dead[QT.query_ball_point(p, L_ * lerp(.27, .40, face))] = True; u = (p - hc) / H; e0 = 9.
    if p[0] < .003 or (z > hc[2] + .110 * H and abs(u[1] + .012) < .058 and u[0] < .062) or np.linalg.norm(p - SH) < .055 or (p[1] < 1.41 and np.linalg.norm((p - J[0]) * V(1, 0, 1)) < .060): continue
    d_ = V(n[0] * .12, -.10 * hd, -1.); f = unit(d_ - n * (d_ @ n))
    if (p - eye['c']) @ eye['d'] > 0:
        x, y = E_(p); e0 = at(x, y)
        if e0 < .05: continue
        L_ *= lerp(.55, 1., float(smooth(.2, 1.0, e0)))
        gr = V(at(x + .02, y) - e0, at(x, y + .02) - e0, 0); gr = gr / (np.hypot(*gr[:2]) + 1e-9); r_ = eye['u'] * gr[0] + eye['v'] * gr[1]; tg = eye['v'] * gr[0] - eye['u'] * gr[1]; tg = tg * (np.sign(tg @ f) or 1.); w_ = tg + r_ * .30; w_ = unit(w_ - n * (w_ @ n)); f = unit(lerp(f, w_, float(smooth(.9, .25, e0))))
    bl = .052 + .16 * max(0., .015 - u[2]) - .30 * max(0., u[2] - .075); brow = u[0] > .018 and abs(u[1] - bl) < .030 * float(smooth(-.105, .0, u[2]) * smooth(.150, .110, u[2])) + .006 or e0 < .35 and u[1] > .0; bk = (p[1] - 1.5) / .15 + .9 * float(smooth(.18, .42, z)) * -1
    pn = 'cap' if brow and face > .3 else 'face' if z > .42 else 'back' if bk > .45 + g_.normal(0, .05) else 'mid' if bk > .18 and z < .30 else 'belly'
    bone = 'head' if z > .47 else 'neck' if z > .345 else 'chest' if z > .07 else 'spine' if z > -.11 else 'hips' if z > -.31 else 'tail0' if z > -.46 else 'tail1'
    K.hug(p, f, n, L_ * g_.uniform(.92, 1.12), L_ * lerp(.205, .24, face), pn, bone, 'cov' if face > .5 else 'petal', .0016, lerp(.0045 if pn == 'back' else .0024, .0022, face), lerp(.10 if pn == 'back' else .05, .06, face), m=6 if face > .5 else 7, nx=3); cnt += 1
    if face > .5: G_, O__, t_, *R_ = K.hugs[-1]; K.hugs[-1] = (G_, np.stack([.0008 + .0036 * t_ + .0009 * (1 - x_ * x_) - .0022 * (1 - smooth(0, .25, t_)) for x_ in R_[0]]), t_, *R_)
print('coat feathers', cnt)
# ---- the wings: four times the body. LEAD is the front edge, every flight feather hangs from it at a right angle to its bone
EL, WR = V(.86, 1.628, .085), V(1.58, 1.632, .180)
for q, s_ in ((-1, 'L'), (1, 'R')): m = V(q, 1, 1); B('wa' + s_, 'chest', SH * m); B('wb' + s_, 'wa' + s_, EL * m); B('wc' + s_, 'wb' + s_, WR * m)
LEAD = catmull([SH, V(.48, 1.614, .150), EL + Z_ * .03, V(1.22, 1.632, .165), WR + Z_ * .03, V(1.96, 1.612, .125), V(2.32, 1.570, -.06), V(2.60, 1.515, -.33)], 500); LX = LEAD[:, 0]; lead = lambda x: np.array([np.interp(x, LX, LEAD[:, k]) for k in range(3)])
b.slab('waR', SH - X_ * .06, V(.48, 1.606, .125), .066, .040, Y_, .60, .06); b.slab('waR', V(.48, 1.606, .125), EL, .040, .028, Y_, .60, .04); b.slab('wbR', EL, WR, .028, .020, Y_, .60, .03); b.slab('wcR', WR, V(2.15, 1.585, .01), .020, .007, Y_, .60, .02)
FL = []      # (root, tip, bone) from the body outwards
for x in np.linspace(.21, .82, 9): FL.append((lead(x) - Z_ * .030, V(x - .010, 1.585 + .03 * x, lead(x)[2] - lerp(.395, .345, (x - .21) / .61)), 'waR'))
for x in np.linspace(.90, 1.53, 12): FL.append((lead(x) - Z_ * .026, V(x + .010, 1.612, lead(x)[2] - lerp(.342, .325, (x - .9) / .63)), 'wbR'))
TPS = catmull([V(1.615, 1.612, -.140), V(1.80, 1.606, -.165), V(2.02, 1.592, -.205), V(2.26, 1.566, -.285), V(2.48, 1.532, -.395), V(2.655, 1.500, -.520)], 90)
for i in range(11): FL.append((lead(lerp(1.60, 2.18, (i / 10) ** .9)) - Z_ * .020, TPS[int(i / 10 * 89)], 'wcR'))
NF = len(FL); FR, FT = np.array([q[0] for q in FL]), np.array([q[1] for q in FL])
def feather(i, a1, off, w, pal, prof='cov', back=True, sg=1, tw=.11, **k):
    j = int(min(i, NF - 1.001)); q = i - j; r0, tp = lerp(FR[j], FR[j + 1], q), lerp(FT[j], FT[j + 1], q); g = np.linspace(0, 1, 7)[:, None] * a1; L = np.linalg.norm(tp - r0); u = unit(tp - r0); out = V(-u[2], 0, u[0]); C = r0 + (tp - r0) * g + out * L * .05 * 4 * g * (1 - g) + Y_ * L * .10 * g * (1 - g) * 1.
    K.vane(C, Y_ * sg, w, pal, FL[int(round(min(i, NF - 1)))][2], prof, off=off, back=back, twist=tw, camber=.08, **k)
for i in range(NF): feather(i, 1., 0., .058 if i < 21 else lerp(.058, .040, (i - 21) / 10), 'prim', 'cov' if i < 22 else 'prim', m=16)
for sg in (1, -1):
    for r, (f, w, n_) in enumerate(((.74, .056, 32), (.56, .052, 34), (.39, .048, 36), (.23, .042, 38))):
        for j in range(n_): i = j / (n_ - 1) * (NF - 1); o_ = smooth(21, 31, i); feather(i, f * lerp(1., .62, float(o_)), .0065 * (r + 1), w * lerp(1., .62, float(o_)), 'wcov' if sg > 0 else 'ucov', 'petal', back=False, sg=sg, m=8)
    for j in range(46): x = lerp(.17, 2.42, j / 45); a = lead(x); d = unit(lead(x + .05) - a); K.vane([a - d * .02 + V(0, sg * .008, .004), a + d * .045 + V(0, sg * .017, .002), a + d * .115 + V(0, sg * .010, -.020)], unit(Y_ * sg + Z_ * .5), lerp(.024, .011, j / 45), 'edge' if sg > 0 else 'mid', 'waR' if x < .84 else 'wbR' if x < 1.55 else 'wcR', 'petal', back=False, m=7)
for j in range(9):      # the mantle: long shoulder feathers bridge body and wing
    q = j / 8; p, n = K.hit(V(0, 1.52, lerp(.20, -.16, q)), V(1., 1.15, 0), .5); K.quill(p - n * .014, V(lerp(.62, .30, q), .02, -1), V(.35, 1, 0), lerp(.30, .25, q), .062, 'back', 'chest' if p[2] > .05 else 'spine', 'petal', bend=-.03, camber=.18, m=9, nx=5)
for i, (x1, L_) in enumerate(((0., .30), (.055, .30), (.115, .285), (.175, .255))): K.vane([T0 + V(.010 * i, .006 - .004 * i, .11), T0 + V(.012 * i + x1 * .35, -.004 * i, -.08), T0 + V(x1, -.008 * i, -L_)], Y_, .046, 'tail', 'tail1', 'cov', mirror=i > 0, m=10)
# ---- pose: the slow turn of a very big bird, the back and both charts towards you
CAM, RT = unit(V(.5, .16, .87)), V(.87, 0, -.5); W = Pose(K); fwd = unit(-.70 * unit(RT) + .58 * CAM - .26 * Y_); upb = V(*(.18 * unit(RT) + .60 * Y_ + .74 * CAM)); upb = unit(upb - fwd * (upb @ fwd)); print('span in the picture', np.round([np.cross(upb, fwd) @ q for q in (unit(RT), Y_, CAM)], 2))
bow = lambda a: (fwd * np.cos(rad(a)) + upb * np.sin(rad(a)), upb * np.cos(rad(a)) - fwd * np.sin(rad(a))); W.set('hips', *bow(2)); W.set('spine', *bow(4)); W.set('chest', *bow(7)); W.set('tail0', *bow(-2)); W.set('tail1', *bow(-6))
hf = unit(-.74 * RT + .66 * CAM - .10 * Y_); xn = unit(np.cross(Y_, hf)); W.set('neck', unit(fwd + hf), unit(upb + Y_)); W.set('head', hf, Y_ * np.cos(rad(9)) + xn * np.sin(rad(9)))
for s_ in 'RL': W.set('ba' + s_, *bow(-66)); W.set('bb' + s_, *bow(-78)); W.set('bc' + s_, *bow(-72)); W.set('bd' + s_, *bow(-128))
K.lay()
from skywind import Air
air = Air(K, colors=('#ffffff', '#e4eefb', '#bcd4f2', '#a9c6ee')); air.bone('veil1R', 'wcR', V(2.45, 1.54, -.36)); air.bone('veil1L', 'wcL', V(-2.45, 1.54, -.36))
air.band([V(2.40, 1.55, -.30), V(2.62, 1.52, -.62), V(2.70, 1.53, -1.02), V(2.58, 1.57, -1.45), V(2.36, 1.60, -1.80)], V(1, .25, 0), np.array([.03, .09, .13, .12, .05]), 'veil1R', e0=.12, e1=.50, edge=.35, streaks=2.5, ends=(.20, .45), mirror=True)
air.band([V(1.95, 1.60, -.15), V(2.10, 1.59, -.50), V(2.12, 1.60, -.92), V(1.98, 1.62, -1.28)], V(1, .15, 0), np.array([.02, .06, .08, .03]), 'veil1R', e0=.25, e1=.60, edge=.30, streaks=2., ends=(.22, .5), mirror=True, seed=.4)
K.ball = K.ball_; LID = lid_line(K, '#1a2236', .004, .010, .8)
K.coat('#7d8fa8', '#8496b0', '#f8f8f4', 'feather', .036, under=lambda A, N: np.maximum(smooth(.25, -.25, N[:, 1]), smooth(.36, .48, A[:, 2])), marks=[K.m_region('#50658a', (.55, 1.62, .1), (.45, .06, .25)), K.m_region('#dfa79a', (.100, 1.20, -.10), (.09, .17, .26)), K.m_head('#33456a', (.085, .066, .060), (.055, .036, .080)), LID], tone=.06, gap=.25); K.headr = .20; K.shade = (.70, .76, .92); K.alive = .05; K.lift = .3
K.texw = [(('prim', 'wcov', 'ucov'), 1.5), (('back', 'mid', 'belly', 'web', 'tail'), .7)]
from wonder import wonder
wonder(K, ends=[air.fade], into='mist', colors=['#50658a', '#dbe8f8', '#ffffff'], power=(1.98, 1.61, -.02), reach=.34)
K.save(tris=30000)
