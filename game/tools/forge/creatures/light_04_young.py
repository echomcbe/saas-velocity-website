"""The young ones of NECTARAY: NECTLET (AGE 1) and NECTARILLE (AGE 2). The tools come out of light_04.py, so parent and child keep the same hand.
Clear marks of the family, each growing by one step:
  the round mirror feather   one, at the throat, no bigger than an eye / half a shield, on one side only / the whole shield with a sun of its own
  the bill                   too long from the first day on; it takes two years until the rest of the bird has caught up
  the sun in the eye         a small one with few rays / more / the whole noon
  the colour                 lemon yellow / green and gold have begun, grey fluff is left / emerald, gold, magenta, violet"""
import os, sys, struct; HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE_, os.path.join(HERE_, '..')]
AGE = int(os.environ['AGE']); os.environ['STAGE'] = str(AGE)
from plans import *
from PIL import ImageFilter
import kit
from fairykit import borrow
from eyes import alive
A_ = lambda a, b: a if AGE == 1 else b
PI = np.pi; rad = np.radians; X_ = V(1, 0, 0); X = hexc; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float)); G_ = globals(); P4 = 'light_04'
borrow(G_, P4, 'PROF', 'along', 'Cock', 'pal', 'strew', 'ball_dir', 'flame', 'GA'); borrow(G_, P4, 'eyepaint', change=dict(eyepaint=A_([('/ (2 * PI) * 20)', '/ (2 * PI) * 12)'), ("'#1c9a78', '#0b5560', '#0c1a40'", "'#e88a3a', '#a85a2a', '#4a2a28'")], [('/ (2 * PI) * 20)', '/ (2 * PI) * 16)')])))
K = Cock(f'light_04_s{AGE}'); K.hugs = []; b = K.b; B = b.bone
# ================================================================ colours
pal('m0', ['#fff0b0', '#ffffff'], mir=(['#fffbe0', '#fff0a8', '#ffdc6a'], '#ffc23c', '#ffffff'), lit=('#ffffff', .08, .30)); pal('m1', ['#ffc23e', '#ffe08a'], mir=(['#fff0b4', '#ffcf52', '#ffa030', '#ff7a34'], '#e8622c', '#ffe9a0'), lit=('#fff0b8', .10, .30))
pal('m2', ['#ff6a9a', '#d92a8c'], mir=(['#ffd792', '#ff7f86', '#ec3a92', '#a81f8e'], '#6a1678', '#ffc88a'), lit=('#ffb0c4', .08, .24)); pal('m3', ['#1fa36b', '#0c5a5e'], mir=(['#fdf5a4', '#74dc96', '#1da872', '#0a6a68'], '#073f52', '#dcf7a0'), lit=('#b8ffd0', .08, .23))
pal('beak', ['#2a1a60', '#5a2a8c', '#c83c8e', '#ff9a4a', '#fff0b0'], glow=(.0, .50)); pal('claw', ['#c83c8e', '#ff9a6a', '#ffe08a'], glow=(.05, .25)); pal('sun', ['#ffffff', '#fffbe0', '#fff0a8', '#ffd95c'], glow=(.9, .60)); pal('sray', ['#ffffff', '#fff2b0', '#ffcf5c'], glow=(1., .8))
pal('ye0', ['#f5a820', '#ffc832', '#ffe25a', '#fff6b4'], under=.12, glow=(.03, .08), lit=('#fffbe0', .22, .14)); pal('ye1', ['#ffc23a', '#ffde62', '#fff092', '#fffce0'], under=.08, glow=(.04, .08), lit=('#ffffff', .22, .12)); pal('ye2', ['#e08a1c', '#f7b030', '#ffd04a', '#fff0a0'], under=.16, lit=('#fff4c0', .20, .14)); pal('lime', ['#5aa84a', '#94cc58', '#d0ea78', '#f8fac0'], under=.16, lit=('#fbffd8', .20, .18))
pal('gr0', ['#77727f', '#9c97a2', '#c4bfc4', '#efeae4'], under=.22, lit=('#fff8ea', .22, .10)); pal('gr1', ['#8c8590', '#b6aeb2', '#dcd3cc', '#fff6e6'], under=.16, lit=('#ffffff', .22, .12))
pal('bk0', ['#0a4a5a', '#12806c', '#38c088', '#a8f0a0'], under=.25, lit=('#d4ffb0', .18, .24)); pal('be0', ['#ff9a34', '#ffc24e', '#ffe190', '#fff4cc'], under=.10, glow=(.12, .08), lit=('#fffbe0', .16, .22)); pal('fa', ['#ff9c40', '#ffc05a', '#ffe09a'], under=.10, glow=(.05, .10), lit=('#fff6d8', .20, .18)); pal('cr', ['#0c5a60', '#1a9a74', '#66d890', '#d8f8a0'], under=.18, glow=(.02, .10), lit=('#f0ffc0', .20, .28))
pal('prim', A_(['#e8a028', '#ffd048', '#fff0a0', '#ffffe8'], ['#0d6a68', '#22b07c', '#b8e070', '#ffd74e', '#fff6c8']), under=.12, rib='#fffbe0', glow=(.0, .28), lit=('#fffbe0', .20, .60)); pal('tray', ['#ffb63c', '#ffd95e', '#ff8a6a', '#e0359a', '#7a38c0'], rib='#fff4c8', glow=(.30, .12), lit=('#fff0b0', .22, .50)); pal('crest', ['#1a9a74', '#7ae090', '#ffe27a', '#ffffff'], glow=(.05, .50), lit=('#ffffff', .2, .3))
pal('petal', ['#b8203c', '#ea4438', '#ff7440', '#ffb45e', '#ffe6a8'], under=.10, rib='#ffd48a', glow=(.08, .20), lit=('#ffe9b0', .16, .30)); pal('stem', ['#5a8a3a', '#9ac04a', '#e8c860'], glow=(.02, .10))
# ================================================================ body
PIT = A_(-16, 47); R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); c = A_(V(0, .800, 0), V(0, 1.400, 0)); hc = A_(V(0, .905, .235), V(0, 1.835, .285)); H = 1.06; K.H, K.hc, K.S, K.L = H, hc, A_(.7, .95), A_(.25, .33); h = K.h
if AGE == 1:
    N0, T0 = c + fw * .11 + up * .03, c - fw * .17 + up * .02; NP = [N0, lerp(N0, hc, .5), hc + V(0, -.03, -.05)]
    b.ell('chest', c + fw * .03, [.172, .166, .170], .06, R_); b.ell('hips', c - fw * .06, [.150, .145, .140], .08, R_); b.cap('neck', N0, NP[2], .150, .140, .07); b.cap('tail0', c - fw * .12, T0 - fw * .02, .085, .045, .06)
else:
    N0, T0 = c + fw * .21 + up * .02, c - fw * .33 + up * .03; NP = [N0, lerp(N0, hc, .42) + V(0, 0, -.025), hc + V(0, -.07, -.05)]
    b.ell('chest', c + fw * .11 - up * .010, [.150, .148, .175], .06, R_); b.ell('spine', c - fw * .04, [.126, .122, .200], .08, R_); b.cap('hips', c - fw * .15, T0, .108, .052, .08); b.cap('tail0', T0, T0 - fw * .07, .052, .034, .04); b.cap('neck', N0, NP[1], .110, .080, .06); b.cap('neck', NP[1], NP[2], .080, .084, .05)
K.nk, K.nb, K.tail = [NP[1], NP[2]], N0, [T0, T0 - fw * .16]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * A_(.07, .16)); B('spine', 'hips', c); B('chest', 'spine', c + fw * A_(.05, .11)); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.09, -.05)); B('jaw', 'head', hc + V(0, -.03, .12)); B('tail0', 'hips', T0); B('tail1', 'tail0', T0 - fw * A_(.04, .09))
TRUNK = b.arrays()
# ================================================================ wings
if AGE == 1: AR = np.array([c + V(*q) for q in ((.140, .055, .030), (.200, .085, -.015), (.250, .130, -.035), (.285, .180, -.045))]); FL = lambda u: np.interp(u, [0, .5, 1], [.17, .23, .25]); NB_, WB = 6, .038
else: AR = np.array([c + V(*q) for q in ((.115, .215, -.010), (.250, .285, -.100), (.360, .415, -.115), (.430, .530, -.135))]); FL = lambda u: np.interp(u, [0, .3, .5, .70, .88, 1], [.30, .34, .42, .56, .66, .66]); NB_, WB = 10, .046
AU = [0, .28, .60, 1.]; NW_ = unit(V(.50, -.34, .52)); at = lambda u: np.array([np.interp(u, AU, AR[:, k]) for k in range(3)]); DU = [0, .30, .60, .75, .90, 1.]; DD = np.array([(.42, -.42, -.80), (.60, -.10, -.78), (.80, .18, -.58), (.82, .40, -.42), (.72, .64, -.28), (.56, .80, -.18)]); di = lambda u: unit(np.array([np.interp(u, DU, DD[:, k]) for k in range(3)])); bn = lambda u: 'waR' if u < .28 else 'wbR' if u < .60 else 'wcR'
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', AR[0] * m_); B('wb' + s_, 'wa' + s_, AR[1] * m_); B('wc' + s_, 'wb' + s_, AR[2] * m_)
b.cap('waR', AR[0], AR[1], .047, .031, .05); b.cap('wbR', AR[1], AR[2], .029, .022, .03); b.cap('wcR', AR[2], AR[3], .020, .0085, .02)
# ================================================================ feet: they hold a petal and have not noticed that it is no branch / two that have grown faster than the rest
if AGE == 1: LEG = [c - fw * .07 + up * .105 + V(.052, 0, 0), c - fw * .135 + up * .200 + V(.066, 0, 0), c - fw * .085 + up * .275 + V(.050, 0, 0), c - fw * .070 + up * .325 + V(.040, 0, 0)]; TOE = ((-24, .060), (4, .068), (30, .058), (180, .046)); tf, tn = unit(fw + V(0, .05, 0)), -up
else: LEG = [c - fw * .17 - up * .080 + V(.050, 0, 0), c + V(.074, -.315, .030), c + V(.074, -.440, -.070), c + V(.078, -.560, -.040)]; TOE = ((-28, .078), (0, .092), (28, .078), (180, .058)); tf, tn = unit(V(0, -.45, 1)), V(0, -1, 0)
for q, s_ in ((-1, 'L'), (1, 'R')):
    par = 'hips'
    for n_, p in zip(('ba', 'bb', 'bc', 'bd'), LEG): par = B(n_ + s_, par, p * V(q, 1, 1))
b.cap('baR', LEG[0], LEG[1], A_(.034, .036), .019, .03); b.cap('bbR', LEG[1], LEG[2], .0155, .0125, .012); b.cap('bcR', LEG[2], LEG[3], .0120, .0125, .008); CLAW = []
for a_, l_ in TOE: d_ = unit(tf * np.cos(rad(a_)) + X_ * np.sin(rad(a_)) * .8 - tn * A_(.22, 0) + tn * A_(0, .25)); b.cap('bdR', LEG[3], LEG[3] + d_ * l_, .0112, .0088, .008); CLAW.append((LEG[3] + d_ * l_, d_))
# ================================================================ head: two very big eyes and a bill that has gone ahead
e, cc = K._e, K._c
e('head', (0, .010, -.010), A_((.172, .162, .172), (.146, .140, .158)), .05); e('head', (0, .046, .045), A_((.118, .092, .112), (.104, .084, .110)), .05); e('head', (.072, -.052, .036), A_((.092, .084, .100), (.074, .070, .092)), .05); cc('head', (0, -.004, .115), (0, -.006, .168), .048, .033, .035); K.nz = .60
EL = [(-1.04, -.24), (-.82, .34), (-.30, .72), (.32, .78), (.86, .56), (1.06, .12), (.92, -.36), (.40, -.70), (-.26, -.74), (-.80, -.54)]
K.eyeball(A_((.122, .006, .074), (.110, .012, .074)), (.82, .02, .57), A_(2, 4), A_(.098, .089), 1.20, EL, sink=-.004, hollow=(1.34, 1.20, .90), lift=.34, rim=(.0045, .0092), paint=eyepaint); K.freeze(); FULL = K.base
if AGE == 1: K.loft([(.036, .104), (.030, .200), (.012, .310), (-.030, .410), (-.092, .490), (-.166, .545)], [(-.020, .104), (-.014, .200), (-.022, .310), (-.056, .404), (-.112, .480), (-.172, .540)], [.046, .030, .022, .0165, .0115, .0030], 'beak', 'head', ridge=.30, n=30, seg=18); K.loft([(-.016, .104), (-.015, .200), (-.024, .300), (-.054, .385), (-.100, .455)], [(-.046, .104), (-.034, .200), (-.040, .300), (-.066, .380), (-.105, .450)], [.040, .024, .016, .011, .0016], 'beak', 'jaw', ridge=-.30, n=22, seg=14)
else: K.loft([(.034, .104), (.028, .200), (.014, .310), (-.018, .405), (-.074, .495), (-.150, .566)], [(-.018, .104), (-.012, .200), (-.016, .310), (-.042, .402), (-.092, .488), (-.156, .562)], [.041, .027, .019, .0138, .0096, .0016], 'beak', 'head', ridge=.30, n=30, seg=18); K.loft([(-.014, .104), (-.013, .200), (-.018, .300), (-.040, .382), (-.079, .455)], [(-.042, .104), (-.031, .200), (-.032, .300), (-.052, .379), (-.083, .451)], [.036, .022, .014, .010, .0012], 'beak', 'jaw', ridge=-.30, n=22, seg=14)
for J_, d in CLAW: K.hard2([J_ - d * .006, J_ + d * .012, J_ + d * .024 + tn * .006, J_ + d * .030 + tn * .014], [.0080, .0072, .0045, .0006], 'claw', 'bdR', n=7, seg=6)
# ================================================================ the throat
DN = unit(V(0, -.05, 1)); DU_ = unit(V(0, 1, 0) - DN * DN[1]); sc_ = lambda f: lerp(.36, 1.0, float(smooth(.35, 1.70, abs(f)))); rg = np.random.default_rng(4)
if AGE == 1:   # one single mirror. It is very proud of it
    o_, n_ = K.hit(V(.030, c[1] - .012, .6), V(0, 0, 1), .8); FO = o_ + n_ * .030; K.quill(o_ + V(-.004, .072, 0) + n_ * .012, V(.10, -1., .06), n_, .150, .058, 'm1', 'chest', 'disc', bend=.10, camber=.16, m=13, nx=9, mirror=False, th=.0035); DC = o_
else:
    DC = V(0, hc[1] - .285, hc[2] - .030); dish = lambda f, rho, off: DC + (X_ * np.sin(f) + DU_ * np.cos(f)) * (np.asarray(rho) * sc_(f))[:, None] + DN * (.62 * (np.asarray(rho) * sc_(f)) ** 2 + off)[:, None]; ND = 84
    for i in range(ND):
        u = np.sqrt((i + .6) / ND); rho = .022 + .350 * u; f = (GA * i + PI) % (2 * PI) - PI; e_ = X_ * np.sin(f) + DU_ * np.cos(f); side_ = np.sin(f) * rho; L_ = lerp(.084, .150, u ** 1.1); ed = abs(side_ - .012) < .030   # where the two halves meet they mix
        if side_ > .012 or (ed and i % 2):
            q = rho + .030 * np.sin(i * 7.3); pl = 'm0' if q < .100 else 'm1' if q < .180 else 'm2' if q < .262 else 'm3'; off = .036 * (1 - u) + .0012 * (i % 5); K.quill(None, None, unit(DN - e_ * 1.24 * rho), 1., L_ * .36, pl, 'chest', 'cov', camber=.14, m=9, nx=5, mirror=False, path=lambda t, f=f, rho=rho, L_=L_, off=off: dish(f, rho - L_ * .45 + L_ * t, off + .022 * t), th=.0030)
        elif rho < .300:
            L2 = L_ * rg.uniform(.80, 1.25); o = dish(f, np.array([rho * .86]), .004)[0]; d = unit(e_ + V(0, -.55, .10) + rg.normal(size=3) * .22); K.quill(o - d * L2 * .35, d, unit(DN + e_ * .25 + rg.normal(size=3) * .12), L2, L2 * .30, ('gr0', 'gr1', 'gr1')[i % 3], 'chest', 'cloud', bend=rg.uniform(-.05, .22), side=rg.uniform(-.12, .12), camber=.30, m=9, nx=5, mirror=False, th=.0025)
    for i in range(9): d = unit(V(-1., -.2 + rg.uniform(-.7, .7), .35 + rg.uniform(0, .5))); K.quill(DC + V(-.05, rg.uniform(-.12, .06), .012), d, unit(V(.2, .5, 1)), rg.uniform(.15, .21), .0125, 'gr1', 'chest', 'lance', bend=-.18, side=rg.uniform(-.2, .2), camber=.25, m=9, nx=3, mirror=False, th=.002)   # single hairs of the old down
    FO = DC + DN * .330 + V(.150, .035, 0)
B('orb0', 'chest', FO)
if AGE == 2:   # a spot of light that has been thrown, but not to where it was meant to go
    for i in range(26): y_ = 1 - 2 * (i + .5) / 26; r = np.sqrt(1 - y_ * y_); d = V(np.cos(GA * i) * r, y_, np.sin(GA * i) * r); L_ = (.062, .028, .042)[i % 3]; t_ = np.linspace(0, 1, 6)[:, None]; flame(FO + d * (-.004 + L_ * t_), .0078, .0078, 'sray', 'orb0', side=np.cross(d, V(.3, .8, .5)), m=6, seg=5)
# ================================================================ plumage
def src_body(g, n): s_ = g.uniform(-A_(.13, .30), A_(.10, .22), n); D = ball_dir(g, n); D[:, 0] = np.abs(D[:, 0]); return c + fw * s_[:, None] + V(.004, 0, 0), D
def keep_body(P, N):
    k = ~(np.linalg.norm(P - LEG[0], axis=1) < .030) & ~(np.linalg.norm(P - hc, axis=1) < .150) & (np.linalg.norm(P - AR[0], axis=1) > .035)
    return k if AGE == 1 else k & ~((np.linalg.norm(P - DC, axis=1) < .10) & (N[:, 2] > .4))
def pick_body(p, n):
    s_ = (p - c) @ fw; a = n @ up; j = int(abs(np.sin(p @ V(91.7, 47.3, 63.1)) * 997)) % 7
    if AGE == 1: return ('ye2' if a > .55 else 'ye0' if a > -.25 else 'ye1'), ('chest' if s_ > .02 else 'spine' if s_ > -.06 else 'hips'), 'cloud', .42
    bo = 'neck' if s_ > .25 else 'chest' if s_ > .05 else 'spine' if s_ > -.11 else 'hips'; pl = 'gr0' if j < 2 and a < .3 else 'bk0' if a > .20 else 'lime' if a > -.05 else 'ye0' if a > -.4 else 'be0'; return pl, bo, ('cloud' if pl == 'gr0' else 'cov'), (.44 if pl == 'gr0' else .35)
K.base = TRUNK; n1 = strew(4200, src_body, keep_body, lambda P, N: np.tile(-fw + V(0, -.12, 0), (len(P), 1)), lambda P: np.full(len(P), A_(.088, .108)), pick_body); K.base = FULL; ey = K.ball_
def keep_head(P, N): q = K.hp(P); D = P - ey['c']; return ((poly(D @ ey['u'] / ey['z'], D @ ey['v'] / ey['z'], ey['shape']) > .17) | (D @ ey['d'] < .35 * ey['R'])) & (np.linalg.norm(q - V(0, .002, .160), axis=1) > .034) & (np.linalg.norm(q, axis=1) < A_(.29, .26)) & (q[:, 1] > A_(-.20, -.16))
def flow_head(P, N): return unit3(P - h(0, .0, .20)) + V(0, -.25, -.55)
def pick_head(p, n):
    q = K.hp(p[None])[0]; top = q[1] - .35 * q[2]; j = int(abs(np.sin(p @ V(71.7, 27.3, 83.1)) * 997)) % 8
    if AGE == 1: return ('lime' if top > .105 and abs(q[0]) < .05 else 'ye2' if top > .06 else 'ye0' if q[1] > -.05 else 'ye1'), 'head', 'cloud', .40
    return ('gr1' if j < 1 and q[2] < .06 else 'cr' if top > .045 else 'lime' if top > .02 else 'fa' if q[2] > .02 or q[1] < -.02 else 'lime'), 'head', 'cov', .34
n2 = strew(12000, lambda g, n: (np.tile(h(0, 0, 0), (n, 1)), ball_dir(g, n)), keep_head, flow_head, lambda P: np.interp(np.linalg.norm(P - h(0, 0, .16), axis=1), [.030, .14, .30], A_([.020, .048, .078], [.018, .044, .074])) * H, pick_head, 9, .36)
if AGE == 1: [K.quill(h(x_, .148, -.045), V(x_ * 4, 1., -.35), V(0, .3, 1), L_, .020, 'lime', 'head', 'cloud', bend=-.25, side=s2, camber=.3, m=9, nx=5, mirror=False) for x_, L_, s2 in ((.0, .105, .10), (.022, .080, .22), (-.024, .070, -.22))]
else: [K.quill(None, None, V(0, .5, .6), 1., .0150, 'crest', 'head', 'lance', camber=.35, m=12, nx=5, mirror=False, path=lambda t, x_=x_, L_=L_, k=k: h(x_, .140, -.030) + V(k, .55, -.80) * (L_ * t)[:, None] + V(k, .30, .06) * (L_ * t ** 2)[:, None]) for x_, L_, k in ((.004, .19, .05), (.030, .12, .28), (-.028, .085, -.42))]   # the crest: three lengths, three opinions
# ================================================================ wing feathers
for i, u in enumerate(np.linspace(.04, 1., NB_)): K.quill(at(u) + NW_ * .0025 * i, di(u), NW_, FL(u), WB * (1 if AGE == 1 else np.interp(u, [0, 1], [1.05, .92])), 'prim', bn(u), A_('sec', 'ray' if u > .55 else 'sec'), bend=-.08, side=.10, camber=.24, m=13, nx=5)
for sg in (1, -1):
    for i in range(A_(6, 9)):
        u = lerp(.03, .92, i / A_(5, 8)); gy = AGE == 2 and i in (1, 2, 5); K.quill(at(u) + NW_ * sg * .016, di(u) + NW_ * sg * .18, NW_ * sg, A_(.085, .140), A_(.034, .040), 'ye0' if AGE == 1 else 'gr1' if gy else ('m3' if i % 3 == 0 else 'lime'), bn(u), 'cloud' if AGE == 1 or gy else 'disc', bend=-.10, camber=.28, m=9, nx=5, back=False)
for i in range(A_(6, 8)):   # the arm itself
    u = .08 + .88 * i / A_(5, 7); o = at(u); T = unit(at(min(1, u + .04)) - at(max(0, u - .04))); f1 = unit(-di(u) + T * (di(u) @ T)); f2 = np.cross(T, f1)
    for j in range(5): a = (j - 2 + .5 * (i % 2)) * .70; p, n = K.hit(o, f1 * np.cos(a) + f2 * np.sin(a), .16); K.hug(p, di(u) * .8 + T * .55, n, A_(.056, .072), A_(.024, .027), A_('ye0', 'lime'), bn(u), A_('cloud', 'cov'), .004 + .002 * (j % 2), .012, .26, m=6, nx=3)
# ================================================================ tail
TD = unit(-fw + V(0, A_(.25, -.10), 0)); TNn = unit(np.cross(X_, TD)); TNn = TNn * np.sign(TNn @ up)
if AGE == 1:   # two stumps with a closed bud
    for g_, L_ in ((1, .150), (-1, .118)): d = unit(TD + X_ * g_ * .34); K.quill(T0 + d * .01, d, TNn, L_, .013, 'tray', 'tail1', 'ray', bend=.12, camber=.3, m=10, nx=5, mirror=False, th=.004); E_ = T0 + d * (.01 + L_ * .86) + TNn * (.12 * L_ * .74); K.quill(E_, d + TNn * .2, TNn, .060, .021, 'm1', 'tail1', 'disc', bend=.1, camber=.5, m=9, nx=7, mirror=False, th=.006)
else:   # one ray is ready, three are on their way
    for a_, L_, w, pl in ((10, .92, .024, 'm2'), (-8, .52, .022, 'gr1'), (27, .44, .021, 'm3'), (-29, .33, .020, 'lime')):
        a = rad(a_); d = TD * np.cos(a) + X_ * np.sin(a); q = -TD * np.sin(a) + X_ * np.cos(a); P_ = lambda t, d=d, q=q, L_=L_, a=a: T0 - TD * .02 + TNn * .008 + d * (L_ * t)[:, None] + q * (np.sign(a) * .10 * L_ * t ** 2)[:, None] - TNn * (.20 * L_ * t ** 2.2)[:, None]; K.quill(None, None, TNn, 1., w, 'tray', 'tail1', 'ray', camber=.24, m=16, nx=5, mirror=False, path=P_, th=.0035); E_ = P_(np.array([.90, .96])); dd = unit(E_[1] - E_[0]); mi = pl[0] == 'm'; K.quill(E_[0], dd, TNn, .140 if mi else .10, .048 if mi else .030, pl, 'tail1', 'disc' if mi else 'cloud', camber=.24, bend=-.12, m=12, nx=7, mirror=False, th=.0035)
for i in range(3):
    for j in range(A_(3, 4)): a = (.22 + .50 * j) + .25 * (i % 2); d = X_ * np.sin(a) + TNn * np.cos(a); K.quill(T0 + fw * (.05 - .035 * i) + d * A_(.050, .040), TD + d * .30, d, A_(.100, .165) - .015 * i, A_(.036, .038), A_(('ye0', 'ye1', 'ye2'), ('bk0', 'lime', 'gr0'))[i], 'tail0', A_('cloud', 'cov'), bend=.06, camber=.28, m=8, nx=5)
if AGE == 1:   # the petal
    Pc = c - fw * .070 + up * .345; B('veil1', 'hips', Pc); lv = catmull([Pc + V(*q) for q in ((0, -.030, -.235), (0, .022, -.130), (0, .034, 0), (0, .016, .130), (0, -.050, .245))], 200); K.quill(None, None, V(0, 1, 0), 1., .098, 'petal', 'veil1', 'cloud', camber=.42, m=22, nx=11, mirror=False, path=lambda t: lv[(np.clip(t, 0, 1) * 199).astype(int)], th=.0045); K.hard2([lv[0] + V(0, .004, .014), lv[0] + V(.004, -.012, -.030), lv[0] + V(.014, -.002, -.075)], [.0100, .0085, .0070], 'stem', 'veil1', mirror=False, n=12, seg=9)
K.lay(); print('feathers', n1, n2, flush=True)
# ================================================================ skin where it shows
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); x, y, z = q.T; fine = noise3(P, 80., 3) - .5; big = noise3(P, 7., 3) - .5; a = N @ up; em = np.zeros((n, 3)); ro = np.full(n, .78); hm = .0008 * fine
    c_ = ramp(A_(['#ffe690', '#ffd45c', '#ffc23e', '#f7ab30'], ['#ffd27a', '#ffb45a', '#c8b04a', '#5aa468', '#2a8a74']), np.clip(.5 + .55 * a + .15 * big, 0, 1)); hd = smooth(.30, .26, np.linalg.norm(q, axis=1)) * smooth(-.20, -.13, y); fc = ramp(A_(['#ffe07a', '#ffd458', '#ffca48', '#f0b43a'], ['#ffc068', '#ffce78', '#ffdc90', '#8cc87a', '#2c9a74']), np.clip((y - .35 * z + .06) / .16 + .15 * big, 0, 1)) * (1 + .3 * fine)[:, None]; c_ = mix(c_, fc, hd); em = em + fc * (.06 * hd)[:, None]
    D = A - ey['c']; f_ = D @ ey['d'] > .45 * ey['R']; vv = D @ ey['v'] / ey['z']; ins = poly(D @ ey['u'] / ey['z'], vv, ey['shape']); ld = smooth(.130, .045, ins) * f_ * lerp(.45, 1., smooth(-.5, .2, vv)); c_ = mix(c_, X(A_('#6a3424', '#3a1c50')), ld)
    _, d_ = kit.seg_d(A, LEG[1], LEG[3]); d_ = np.minimum(d_, np.linalg.norm(A - LEG[3], axis=1) - .06); lg = smooth(.050, .030, d_); c_ = mix(c_, X('#d8508c'), lg); c_ = mix(c_, X('#ff9a6a'), smooth(.030, .0, np.abs(noise3(P, 60., 2) - .5)) * lg * .4); return c_, hm, ro, em
K._skin = _skin
# ================================================================ how it hangs in the air
if AGE == 1: K.alive = .05; K.lift = .10; K.pose = dict(root=[0, 0, .10], chest=[0, .06, 0], neck=[-.02, .08, 0], head=[-.06, .14, .16], waR=[.05, 0, .16], waL=[-.04, 0, .10], tail0=[.05, .06, 0], veil1=[.05, .10, -.10])
else: K.alive = .05; K.lift = .10; K.pose = dict(chest=[-.04, .10, .04], neck=[.02, .08, 0], head=[.04, .16, -.13], tail0=[.05, .04, 0], tail1=[-.04, .05, 0], waL=[.08, -.05, .14], waR=[-.04, 0, -.05], baR=[.12, 0, .06], bbR=[-.14, 0, 0], baL=[-.10, 0, .03])
from wonder import wonder
wonder(K, shed=[('prim', .30)], into='light', flow=[('petal', .25)] if AGE == 1 else ['crest', ('tray', .3)], trace='light', power=tuple(float(k) for k in FO), reach=A_(.10, .16))
from solid import solid; solid(K)   # the skin itself never dissolves
SAVE = dict(res=.0056, tris=22000, head_tex=2.0)
