"""LIGHT 8. ZERDAWN, the Ears of the Dunes.  Size 0.9 m
ONE IDEA: a tiny desert fox whose ears are two bowls full of morning light, and every sound it hears runs through them, and on through its whole body, as golden ripples.
Power: the small ball of morning between its ears, which both bowls fill; its light lies on ears and brow and ripples run out from it over head, shoulder and back; Sun Dish, then What the Sun Says at Noon.
STORY: it hears a seed turn over forty steps down. Where it walked its paw prints stay lit, hum what they heard and sprout green: three small gardens on no map. (In the game only: the paws themselves carry that light.)
IMPOSSIBLE: the ears are deeper than they are wide and it is always sunrise in them; the tail lets go of its fur and goes on as a beam of sun.
MOTIF: the ripple (ears, hoop, eye, coat). COLOUR: cream and honey into dawn pink and lilac on the legs, one gold that glows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from lightkit2 import *
import hero as hero_
from scipy.ndimage import map_coordinates
from eyes import alive
class Fox(Lit):
    def _eyes(s, iris, one, S=512):
        a = s.b.arrays; s.b.arrays = lambda: EYE0
        try: return super()._eyes(iris, one, S)
        finally: s.b.arrays = a
SINK = []; K = Fox('light_08'); G = Glow(K); b = K.b; B = b.bone; h = K.h
# ================================================================ the body: a handful of fox, high on furry feet
H = K.H = 1.02; K.S, K.L = .52, .24; K.alive = .05; K.shade = (.97, .80, .80); HC = K.hc = V(0, .865, .345)
NK = [V(0, .600, .215), V(0, .700, .265)]; K.nk = NK; K.nb = NK[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .500, -.215]); B('spine', 'hips', [0, .515, -.05]); B('chest', 'spine', [0, .520, .10]); B('neck', 'chest', NK[0]); B('head', 'neck', h(0, -.10, -.09)); B('jaw', 'head', h(0, -.09, .03))
b.ell('hips', [0, .492, -.225], [.138, .152, .165], .08, rot(-6)); b.cap('spine', [0, .512, -.13], [0, .522, .05], .126, .126, .09); b.ell('chest', [0, .512, .120], [.132, .156, .160], .08, rot(-14)); b.ell('chest', [0, .560, .200], [.106, .128, .092], .06, rot(-22)); b.chain(['chest', 'neck', 'neck'], [V(0, .570, .180), NK[0], NK[1], h(0, -.05, -.05)], (.112, .102, .092, .092), .08); b.ell('neck', h(0, -.125, -.010), [.104, .085, .110], .07); b.ell('neck', [0, .635, .220], [.126, .100, .112], .08, rot(-24)); b.cap('neck', h(0, .035, -.090), [0, .640, .150], .118, .122, .10); b.ell('neck', h(0, -.075, -.150), [.112, .130, .100], .10, rot(-28))
FR = [V(.082, .490, .165), V(.086, .322, .110), V(.080, .128, .146), V(.080, .034, .166)]; BK = [V(.080, .490, -.215), V(.116, .350, -.095), V(.104, .185, -.300), V(.100, .034, -.250)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
al = lambda a, c: align(c - a)
b.cap('faR', FR[0], FR[1], .056, .045, .045); b.cap('fbR', FR[1], FR[2], .043, .0275, .035); b.ell('fbR', lerp(FR[1], FR[2], .22), [.040, .085, .045], .03, al(FR[1], FR[2])); b.cap('fcR', FR[2], FR[3], .0275, .029, .02)
b.ell('baR', lerp(BK[0], BK[1], .42) + V(0, .004, -.018), [.076, .150, .118], .05, al(BK[0], BK[1])); b.cap('bbR', BK[1], BK[2] + V(0, .006, .006), .036, .0230, .03); b.ell('bbR', lerp(BK[1], BK[2], .34), [.034, .092, .042], .025, al(BK[1], BK[2])); b.ell('bcR', BK[2] + V(0, .002, -.004), [.024, .032, .029], .014); b.cap('bcR', BK[2], BK[3], .0225, .026, .016); K.claws = []; K.nos = []
for bn, j in (('fcR', FR[3]), ('bcR', BK[3])):   # snowshoe feet of fur: a soft pad and four round toes
    c = V(j[0], .032, j[2] + .022); b.ell(bn, c, [.038, .030, .046], .02)
    for i in range(4): a = (i - 1.5) / 1.5; b.ell(bn, c + V(a * .027, -.004, .034 - .012 * abs(a) ** 1.6), [.0135, .0205, .024], .005, rot(0, a * 14))
# ================================================================ the head: wide and round behind, a small sharp muzzle, eyes for the dark
c_, e_ = K._c, K._e; K.nz = .33
e_('head', (0, .040, -.030), (.170, .150, .165), .06); e_('head', (0, .070, .065), (.120, .086, .112), .07); c_('head', (0, .012, .115), (0, -.046, .262), .078, .034, .06); e_('head', (.094, -.050, .040), (.088, .080, .098), .06)
e_('head', (.017, -.064, .250), (.024, .022, .036), .018); e_('head', (0, -.036, .302), (.0215, .0175, .0165), .008); e_('jaw', (0, -.100, .125), (.044, .028, .095), .045); e_('jaw', (0, -.092, .215), (.021, .017, .046), .045)
EA, EL = (.102, .012, .125), (.66, .06, .75); SHAPE = [(-1.06, -.34), (-.70, .22), (-.12, .56), (.46, .62), (1.04, .40), (.92, -.12), (.42, -.52), (-.22, -.62), (-.78, -.54)]
ep, eu, ev, ed = K.seat_eye(EA, EL, 8, .084, SHAPE)
K.eyelid((0, 1, 2, 3, 4), .13, .0065, -.0010, .012)
EYE0 = b.arrays().copy()      # the eye is laid on this face; then the skin under it is sunk, so that no skin can come through when the game thins the model
_g = np.array([(x_, y_) for x_ in np.linspace(-1., 1., 9) for y_ in np.linspace(-.6, .6, 6)]); _d = K.dec[0]; _g = _g[poly(_g[:, 0] * 1.0, _g[:, 1] * 1.0, np.array(SHAPE)) < -.10]
for q_ in K.drop(EYE0, _d['o'] + (_d['u'] * _g[:, :1] + _d['v'] * _g[:, 1:]) * _d['z'], _d['d']): SINK.append(q_)
K.my = lambda P: K.hc[1] + (-.085 - .16 * np.clip(K.hc[2] / K.H + .31 - P[:, 2] / K.H, 0, .10)) * K.H; b.cut('head', h(.0125, -.038, .312), np.array([.0050, .0032, .007]) * H, .003 * H, rot(0, 24, -30))
# ---------------------------------------------------------------- the ears: where they stand, before the skin is closed
EP = catmull([h(*p) for p in ((.088, .090, -.020), (.142, .205, -.030), (.258, .375, -.050), (.402, .565, -.085), (.540, .735, -.135), (.655, .870, -.190), (.740, .965, -.240))], 49); EM = 49; et = np.linspace(0, 1, EM); LE = np.linalg.norm(np.diff(EP, axis=0), axis=1).sum()
EW = PchipInterpolator([0, .06, .16, .30, .46, .62, .78, .90, .97, 1], [.050, .072, .132, .204, .246, .238, .182, .104, .040, .003])(et) * H; ET = unit3(np.gradient(EP, axis=0)); EN = V(.20, .06, 1.); EN = unit3(EN - ET * (ET @ EN)[:, None]); ES = np.cross(ET, EN); ES = ES * np.sign(ES[24, 0])
par = 'head'
for i in range(4): K.pair('ea' + 'abcd'[i], par, EP[i * 12]); par = 'ea' + 'abcd'[i]
for i in range(4): b.cap('eaaR', EP[i] - EN[i] * .016, EP[i + 1] - EN[i + 1] * .020, .050 - .006 * i, .044 - .006 * i, .05 if i == 0 else .010)
TP = [V(0, .505, -.330), V(0, .500, -.450), V(0, .520, -.600), V(0, .600, -.760), V(0, .735, -.900), V(0, .900, -1.010), V(0, 1.085, -1.080)]; TL = catmull(TP, 73); K.tail = TP; p_ = 'hips'
for i in range(6): p_ = B(f'tail{i}', p_, TL[i * 12])
TR = np.interp(np.linspace(0, 1, 73), [0, .1, .3, .5, .62, .8], [.046, .062, .100, .100, .078, .030])
for i in range(0, 57, 3): b.cap(f'tail{i // 12}', TL[i], TL[i + 3], TR[i], TR[i + 3], .03)
K.nline = catmull([V(0, .53, .12), NK[0], NK[1], h(0, 0, -.03)], 60); K.bline = catmull([NK[0], V(0, .515, .05), V(0, .505, -.2), TP[0]], 60); K.freeze()
for q_ in SINK: b.ell('head', q_ - K.ed * .002, [.0125, .0125, .0125], .004, None, -1)
# ================================================================ colour: one function for skin and fur
HEAR = h(0, .22, -.02); HOOP = h(0, .520, .050); TT = cKDTree(TL)
def ripple(r, r0, gap, w=.16):
    """Rings that run outward: a bright crest, a soft wake behind it."""
    f = ((r - r0) / gap) % 1; return np.exp(-((f - .72) / w) ** 2) + .32 * smooth(.0, .72, f) * (f < .72)
def coat(A, N, q, P):
    n = len(A); w = noise3(P, 5., 3) - .5; up = np.clip(N[:, 1] * .75 + .35 * w + .15 + .9 * (A[:, 1] - .50), -1, 1); c = ramp(['#fff6ea', '#ffe6cc', '#ffcf98', '#fcbd70', '#f8b062'], up * .62 + .46); bib = smooth(.215, .10, np.linalg.norm((A - V(0, .575, .275)) * V(1.25, .75, 1), axis=1)); under = np.maximum(bib, smooth(-.05, .55, -N[:, 1]) * smooth(.30, .40, A[:, 1])); c = mix(c, hexc('#fff0da'), np.maximum(bib * .95, under * .75)); e = hexc('#ffdcae') * (.20 * under)[:, None] + hexc('#ffc27a') * (.13 * (1 - under))[:, None]
    hd = smooth(.40, .22, np.linalg.norm((q - V(0, .02, .05)) * V(1, 1.05, .85), axis=1)) * smooth(-.25, -.12, q[:, 1]) * smooth(-.15, .03, q[:, 2]); low = smooth(.40, .10, A[:, 1]) * (A[:, 2] > -.36)      # legs: dawn pink into lilac, and light in the feet
    lc = ramp(['#fff3c4', '#ffd9a0', '#f7a9a4', '#d79ac8', '#f3b4b0', '#ffd9a8'], (A[:, 1] - .01) / .40); c = mix(c, lc, low * (1 - hd)); e += hexc('#ffc46a') * (.75 * smooth(.095, .010, A[:, 1]) * low)[:, None]
    be = smooth(.15, .75, -N[:, 1]) * smooth(.60, .45, A[:, 1]) * (1 - low); c = mix(c, hexc('#f8c0c0'), be * .55)
    r = np.linalg.norm(P - HEAR, axis=1); g = ripple(r, .02, .118, .105) * smooth(.30, .42, r) * smooth(1.05, .55, r) * smooth(.22, .40, A[:, 1]) * (1 - hd) * smooth(-.65, -.1, N[:, 1] + .4) * (1 - .95 * smooth(.02, .16, A[:, 2] + .55 * (A[:, 1] - .58))); c = mix(c, hexc('#fff0b4'), np.clip(g, 0, 1) * .85); e += hexc('#ffb63e') * (.80 * np.clip(g, 0, 1))[:, None]
    # face: cream mask, honey brow, a warm line from the eye to the nose
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; fc = ramp(['#fffaf0', '#ffefd0', '#ffd08a', '#fbbb68', '#f8b062'], np.clip(.06 + 5.2 * (y + .010 - .30 * x + .30 * smooth(.02, -.12, z) - .10 * smooth(.16, .28, z)) + .5 * w, 0, 1)); fc = mix(fc, hexc('#f0a050'), np.exp(-(((x - .058) / .026) ** 2 + ((y + .004) / .030) ** 2)) * .55 * (z > .10)); fc = mix(fc, hexc('#fff8ea'), smooth(.030, .012, np.hypot(x - .046, (y - .098) * .8)) * (z > .05) * .9); c = mix(c, fc, hd)
    ns = smooth(1.12, .95, np.linalg.norm((np.c_[x, y, z] - V(0, -.034, .306)) / V(.0240, .0190, .0215), axis=1)); c = mix(c, hexc('#5a2536'), ns)
    s = np.abs(P[:, 1] - K.my(P)) / H; lip = np.exp(-(s / .0032) ** 2) * smooth(.236, .262, z) * (z < .315) * hd * (1 - ns); c = mix(c, hexc('#9a5148'), lip * .50); c = mix(c, hexc('#9a5148'), np.exp(-(x / .0030) ** 2) * smooth(-.090, -.082, y) * smooth(-.050, -.058, y) * (z > .27) * .7)
    td = TT.query(A); on = (A[:, 2] < -.34) & (A[:, 1] < 1.2) & (td[0] < .20); t = td[1] / 72.; tc = ramp(['#f9b35c', '#ffc873', '#ffdd8e', '#fff0b8', '#fffbe6'], t * 1.7); o = on * smooth(.02, .14, t); c = mix(c, tc, o); e = mix(e, tc * np.clip(1.1 * t, 0, .55)[:, None], o)
    li = np.clip((unit3(HOOP - P) * N).sum(1), 0, 1) * np.exp(-(np.linalg.norm(HOOP - P, axis=1) / .62) ** 2); c = mix(c, hexc('#ffe9b0'), li * .45); e += hexc('#ffb850') * (.50 * li)[:, None]; return c, e
K.coatfn = coat
def paint(A, N, q, P): c, e = coat(A, N, q, P); return np.ones(len(A)), c, e.max(1) / np.maximum(c.max(1), .05)
K.coat('#f9b35c', '#ffe0ae', '#fff3dd', 'fur', .030, .40, tone=.05, gap=.10, nose=None, mouthc='#a85a4e', marks=[paint])
K.furpal('fur')
# ================================================================ fur: short on the face, soft and deep on cheek, breast and thigh
def bone_of(P):
    A_ = b.arrays(); ids = [q[0] for q in b.bones]; best = np.full(len(P), 9.); o = np.zeros(len(P), int)
    for i in np.unique(A_[:, 1]).astype(int):
        z = A_[(A_[:, 1] == i) & (A_[:, 21] > 0)]
        if len(z): d = field(z, P); m = d < best; best[m] = d[m]; o[m] = i
    return np.array([ids[i][:-1] + 'R' if ids[i][-1] in 'LR' and ids[i][:-1] + 'R' in ids else ids[i] for i in o])
NOSE = h(0, -.034, .306); EDX = K.dec[0]
def eyed(P): d = P - K.ep; return np.hypot(d @ EDX['u'], (d @ EDX['v']) * 1.35) / EDX['z'] + 9. * (np.abs(d @ K.ed) > .10 * H)
def face(P): q = (P - HC) / H; return smooth(.40, .30, np.linalg.norm((q - V(0, 0, .08)) * V(1, 1, .9), axis=1)) * smooth(-.22, -.14, q[:, 1])
def seam(P):
    """Where head and neck meet the skin stretches; a lock tied to one of them would tear open there."""
    A_ = b.arrays(); d = [field(A_[(A_[:, 1] == b.names[n_]) & (A_[:, 21] > 0)], P) for n_ in ('head', 'neck')]; return (np.abs(d[0] - d[1]) < .011) & (P[:, 1] > .70)
def keep(P, N): q = (P - HC) / H; return ~seam(P) & (eyed(P) > 1.32) & (np.linalg.norm(P - NOSE, axis=1) > .040 * H) & ~((np.abs(P[:, 1] - K.my(P)) < .006 * H) & (q[:, 2] > .19)) & (P[:, 1] > .036) & ~(P[:, 2] < -.49) & (np.linalg.norm(P - EP[2], axis=1) > .036) & ~((P[:, 0] < .048) & (P[:, 1] < .43) & (np.abs(P[:, 2]) < .24))
def flow(P, N):
    f = face(P)[:, None]; a_ = unit3(P - NOSE) + V(.10, -.18, -.35); leg = smooth(.42, .34, P[:, 1])[:, None]; bd = V(0, -.55, -1.) * (1 - leg) + V(0, -1, -.15) * leg; ch = smooth(.24, .12, np.linalg.norm(P - V(0, .60, .29), axis=1))[:, None]; bd = bd * (1 - ch) + V(.0, -1., .05) * ch; return a_ * f + bd * (1 - f)
def flen(P, N):
    q = (P - HC) / H; f = face(P); dn = np.linalg.norm(P - NOSE, axis=1) / H; fl = np.interp(dn, [.04, .14, .24, .34, .44], [.010, .017, .026, .042, .066]) * lerp(1., .62, smooth(.02, .12, q[:, 1])); ch = smooth(.30, .16, np.linalg.norm((P - V(0, .57, .27)) * V(1, .8, 1), axis=1)); bd = np.where(P[:, 1] < .32, lerp(.014, .028, smooth(.05, .16, P[:, 1])), lerp(.028, .060, smooth(.34, .47, P[:, 1]))) + .034 * ch; return fl * f + bd * (1 - f)
def soft_(P, N): return np.maximum(smooth(.30, .17, np.linalg.norm((P - V(0, .57, .27)) * V(1, .75, 1), axis=1)), np.maximum(smooth(.0, .5, -N[:, 1]) * (P[:, 1] > .36), smooth(.62, .72, P[:, 1]) * smooth(.40, .30, P[:, 2]))) * (1 - face(P) * smooth(.28, .40, P[:, 2]))
def fgap(P, N): L = flen(P, N); return (.0086 + .180 * L) * (1 - .20 * soft_(P, N))
K.pelt([0, .05, -.52], [.26, 1.12, .70], keep, flow, flen, fgap, lambda P, N: bone_of(P), lambda P, N: np.full(len(P), 'fur'), lift=lambda P, N: .055 - .045 * soft_(P, N) + .10 * face(P) * smooth(.02, -.10, (P[:, 1] - HC[1]) / H), width=.255, sag=.12, n0=170000, m=3, sway=.13)
# ================================================================ the ears: bowls of morning light
FX = 15; Xe = np.linspace(-1, 1, FX); Te = np.tile(et[:, None], (1, FX)); XX = np.tile(Xe[None], (EM, 1)); FT = .17      # FT: where along the ear the light springs
cup = PchipInterpolator([0, .10, .25, .45, .70, .90, 1], [1.25, 1.10, .92, .70, .44, .22, .05])(et)[:, None]
RK = np.array([.115, .185, .275, .395, .515, .680, .835]); RW = np.array([.0160, .0140, .0125, .0100, .0085, .0070, .0060]); RA = np.array([1., 1., .85, .72, .52, .38, .22])
def erad(t, x): return np.hypot(np.interp(np.clip(t, 0, 1), et, EW) * x / LE, (t - FT))          # distance from the spring, in ear lengths
RG = .118; relief = sum(.0075 * a_ * np.exp(-((erad(Te, XX) - r_) / .030) ** 2) for r_, a_ in zip(RK, RA)) * smooth(1., .82, np.abs(XX))
PE = EP[:, None] + ES[:, None] * (EW[:, None] * XX * (1 - .10 * cup * XX ** 2))[..., None] + EN[:, None] * (EW[:, None] * cup * (np.abs(XX) ** 2.1 - .34) + relief)[..., None]; NEr = unit3(np.cross(np.gradient(PE, axis=0), np.gradient(PE, axis=1))); NEr = NEr * np.sign((NEr[24] @ EN[24]).mean()); th = (.0085 * (1 - np.abs(XX) ** 3) + .0010)[..., None] * smooth(1.0, .9, Te)[..., None]
k1, k2, k3 = smooth(.18, .32, Te), smooth(.43, .57, Te), smooth(.68, .82, Te); we = [('eaaR', 1 - k1), ('eabR', k1 * (1 - k2)), ('eacR', k2 * (1 - k3)), ('eadR', k3)]
def earin(t, x):
    r = erad(t, x); ax = np.abs(x); w1 = nz(t, x, 5, 1.6, 3); c = ramp2(['#fffbe0', '#ffe68a', '#ffc04a', '#ff9838', '#f8744e', '#ec5f7c', '#cf6cae', '#a87ccc'], r * 1.12 + .10 * (w1 - .5)); e = c * (.75 * np.exp(-(r / .26) ** 2) + .30 * smooth(.95, .2, r))[..., None]
    an = np.arctan2(x * .6, t - FT); rr = r + .016 * (nz(t, x, 2.2, .9, 21, 2) - .5) + .006 * np.sin(an * 2 + 1); br = .45 + .75 * smooth(.35, .62, nz(rr * 3, an, 1.5, 1.1, 33, 2)); cr, wk = 0 * t, 0 * t
    for r_, w_, a_ in zip(RK, RW, RA): d_ = rr - r_; cr = np.maximum(cr, a_ * np.exp(-(d_ / (w_ * (1 + 1.2 * r))) ** 2)); wk = np.maximum(wk, .60 * a_ * np.exp(-np.clip(-d_, 0, 9) / .050) * (d_ < 0))      # a fine crest, a soft wake behind it
    cr, wk = cr * br * smooth(.98, .80, ax), wk * br * smooth(.98, .80, ax); c = mix(c, hexc('#ffe39a'), wk * .55); c = mix(c, hexc('#fffbe0'), np.clip(cr, 0, 1) * .80); e = e + (hexc('#ffc860') * (wk * .30)[..., None]) + hexc('#ffe9a0') * (np.clip(cr, 0, 1) * .55)[..., None]
    dp = np.linalg.norm(np.stack([map_coordinates(PE[..., k_], [t * (EM - 1), (x + 1) / 2 * (FX - 1)], order=1) for k_ in range(3)], -1) - HOOP, axis=-1); lt = np.exp(-(dp / .26) ** 2); c = mix(c, hexc('#fff0c0'), lt * .55); e = e + hexc('#ffcf78') * (.55 * lt)[..., None]      # the ball of morning lies on the ear beside it
    fi = smooth(.55, .8, nz(t, np.arctan2(x, t - FT + .001) * 1.6, 1.2, 14, 9, 3)); c = mix(c, c * 1.12 + .03, fi * .4 * smooth(.9, .3, r))      # fine threads fan out from the spring
    rim = smooth(.90, .965, ax + .010 * np.sin(t * 160)); c = mix(c, ramp2(['#ffe9c6', '#fff6e6', '#fff3dd', '#ffe3c0'], t), rim); e = e * (1 - .55 * rim)[..., None]; c = mix(c, hexc('#fff3dd'), smooth(.10, .03, t) * .8); return c, 1. + 0 * t, e
def earout(t, x): ax = np.abs(x); s = nz(t, x, 7, 26, 6, 3) - .5; c = ramp2(['#ffd28f', '#f9b35c', '#f3a062', '#f0998a', '#e0a0c0'], t + .2 * s) * (1 + .22 * s)[..., None]; c = mix(c, hexc('#fff3dd'), smooth(.72, .97, ax + .12 * s)); r = erad(t, x); g = np.exp(-(r / .34) ** 2) + .35 * np.exp(-((((r / RG) % 1) - .72) / .12) ** 2) * smooth(.9, .3, r); return c, 1. + 0 * t, hexc('#ff9a3a') * (.42 * np.clip(g, 0, 1) * smooth(.98, .8, ax))[..., None]
G.tex('earin', 1024, 1536, earin, True); G.tex('earout', 512, 1024, earout, True); G.sheet('earin', PE + NEr * th, we, NEr, Te, XX, True); G.sheet('earout', PE - NEr * th, we, -NEr, Te, XX, True)
rg = np.random.default_rng(8); K.pal('rim', ['#ffdfb4', '#ffecd0', '#fff8ea'], glow=(.05, .22)); K.pal('ray', ['#ffdc92', '#ffe09a', '#ffe7a4', '#fffbe6'], glow=(.42, .85)); K.pal('ray2', ['#ffcf88', '#ffd994', '#ffe2a0', '#fff3c4'], glow=(.45, .7))
eb = lambda t: ('eaaR', 'eabR', 'eacR', 'eadR')[int(np.clip(t * 4, 0, 3.99))]
for s in (-1, 1):   # the soft hem of the ear
    for i in range(200): t = .045 + .94 * i / 199 + rg.uniform(-.003, .003); j = int(t * (EM - 1)); p = PE[j, 0 if s < 0 else -1]; o = ES[j] * s; L = (.062 - .026 * t) * rg.choice([.55, .75, 1., 1.25, 1.6], p=[.2, .25, .3, .17, .08]) * rg.uniform(.9, 1.1); eg = PE[min(j + 1, EM - 1), 0 if s < 0 else -1] - PE[max(j - 1, 0), 0 if s < 0 else -1]; d = unit(o * rg.uniform(.02, .42) * (1 - .7 * t ** 4) + unit(eg) + EN[j] * rg.uniform(-.35, .40)); G.petal([p - o * .010 - d * L * .2, p + d * L * .5, p + d * L + o * L * rg.uniform(-.12, .05)], EN[j],   .0018 + L * .014, 'rim', eb(t), 'lock', m=3, q=2, th=.0008, mirror=True)
for s in (-1, 1):   # long hairs of light that guard the bowl
    for i in range(16): t = .03 + .17 * i / 15 + rg.uniform(-.008, .008); j = int(t * (EM - 1)); p = PE[j, 1 if s < 0 else -2]; L = lerp(.21, .11, i / 15) * rg.uniform(.6, 1.25); d = unit(ES[j] * -s * rg.uniform(.10, .55) + ET[j] + EN[j] * rg.uniform(.15, .5)); G.petal([p, p + d * L * .5 + EN[j] * L * .10, p + d * L + ET[j] * L * .30], EN[j], L * .026, 'ray', eb(t), 'lock', m=7, q=3, mirror=True)
for i in range(9):      # a forelock of light on the crown: the ball of morning stands over it
    a_ = i / 9 * TAU + .3; o = V(np.sin(a_), 0, np.cos(a_)); p = K.hit(h(0, .02, .02) + o * .020, V(0, 1, 0), .4)[0]; L = (HOOP[1] - .070 - p[1]) * rg.uniform(.72, 1.); G.petal([p - V(0, .012, 0), p + V(0, L * .5, 0) + o * L * .10, p + V(0, L, 0) + o * L * (.03 if i % 2 else .13)], unit(o), L * .040, 'ray', 'head', 'lock', m=5, q=3)
# light stands in the bowls and lifts out of them
def pool(t, x): r = np.hypot(x, 2 * t - 1); return ramp2(['#fffdf0', '#ffe9a0', '#ffc46a', '#ff9a70'], r), .85 * np.exp(-(r / .36) ** 2) * smooth(1., .8, r), ramp2(['#fffbe0', '#ffdf8a', '#ffb04a', '#ff8a5a'], r) * .95
G.tex('pool', 256, 256, pool)
for k, (dt, r_) in enumerate(((.02, .19), (.10, .15))): j = int((FT + dt) * (EM - 1)); G.disc('pool', EP[j] + EN[j] * (.05 + .05 * k), EN[j], r_, 'eaaR' if k == 0 else 'eabR', mirror=True)
# ================================================================ a small soft ball of morning between them
B('orb0', 'head', HOOP); HR = .056; K.pal('dawn', ['#fff0c8', '#fff8e0', '#fffdf2'], glow=1.); G.ball(HOOP, HR * .80, 'dawn', 'orb0', seg=16, n=11)
NM = 22; MR = .056 + .140 * np.linspace(0, 1, NM) ** 1.25; MA = .20 * (1 - np.linspace(0, 1, NM)) ** 1.7 + .002
def mist(t, x):      # many thin shells, each fainter than the one inside: a sun behind mist, soft from every side
    k_ = np.clip((t * NM).astype(int), 0, NM - 1); q = k_ / (NM - 1.); return ramp2(['#fffbe6', '#ffeab0', '#ffd080', '#ffb880'], q), MA[k_], ramp2(['#fff8dc', '#ffe39a', '#ffc25e', '#ff9e60'], q)
G.tex('mist', 16, 440, mist)
for k_, r_ in enumerate(MR): th_, ph_ = np.meshgrid(np.linspace(.02, np.pi - .02, 8), np.linspace(0, TAU, 13), indexing='ij'); dr = np.stack([np.sin(th_) * np.cos(ph_), np.cos(th_), np.sin(th_) * np.sin(ph_)], -1); G.sheet('mist', HOOP + dr * r_, 'orb0', dr, np.full(th_.shape, (k_ + .5) / NM), 0 * th_)
def veil(t, x): a = np.exp(-(x / .42) ** 2) * np.sin(np.pi * t) ** 1.5 * (.35 + .9 * smooth(.35, .65, nz(t, x, 2.6, 1.6, 44, 3))); return ramp2(['#ffe9c4', '#fff4e0', '#ffe0d0'], t), np.clip(a, 0, 1) * .42 * smooth(1., .75, np.abs(x)), ramp2(['#ffd49a', '#ffe6bc', '#ffc8b0'], t) * .75
G.tex('veil', 96, 384, veil)
for y_, z_, L_, w_ in ((.010, .085, .165, .040), (-.050, .060, .140, .032), (.062, -.070, .150, .032)): G.band('veil', [HOOP + V(-L_, y_ - .02, z_ * .3), HOOP + V(-L_ * .35, y_ + .012, z_), HOOP + V(L_ * .35, y_ - .010, z_), HOOP + V(L_, y_ + .02, z_ * .3)], w_, V(0, 1, 0), 'orb0', m=18, n=5)
def star(t, x): g = rays(x, 2 * t - 1, .95); c = ramp2(['#ffd070', '#fff6d0'], g * 1.4); return c, g * smooth(1, .85, np.hypot(x, 2 * t - 1)), c
G.tex('star', 192, 192, star)
# ================================================================ the tail: fur, then sunbeam
TT_ = unit3(np.gradient(TL, axis=0)); TU = unit3(np.cross(TT_, X_)); TU = TU * np.sign(TU[:, 1:2] + 1e-6)
LT = np.linalg.norm(np.diff(TL, axis=0), axis=1).sum()
def skinat(jf, a_):
    """Point and outward direction on the skin of the tail, jf along (0 to 72), a_ around."""
    j = int(np.clip(jf, 0, 72)); o = X_ * np.sin(a_) + TU[j] * np.cos(a_); r = np.linalg.norm(K.hit(TL[j], o, .22)[0] - TL[j]); r = max(r if r < .20 else 0., np.interp(j / 72., [0, .6, .8, 1], [.03, .06, .035, .012])); return TL[j] + o * r, o
for r_ in range(17):
    t = .10 + .62 * r_ / 16; j = t * 72; m_ = 11
    for i in range(m_):
        a_ = (i + .5 * (r_ % 2) + rg.uniform(-.12, .12)) / m_ * TAU; L = np.interp(t, [0, .15, .4, .7], [.105, .150, .21, .30]) * rg.uniform(.8, 1.25); q0, o = skinat(j, a_); q1, o1 = skinat(j + 72 * L * .5 / LT, a_); q2, o2 = skinat(j + 72 * L / LT, a_)
        if unit(q1 - q0) @ unit(q2 - q1) < .80 or unit(q1 - q0) @ TT_[int(j)] < .70: continue      # never a lock that stands up like a hook
        G.petal([q0 - o * .004, q1 + o1 * L * .050, q2 + o2 * L * .045], o1, L * .175, 'ray2' if r_ < 7 else 'ray', f'tail{min(5, int(j) // 12)}', 'lock', m=4, q=3, cup=.12)
def beam(t, x): ax = np.abs(x); s = nz(t, x, .9, 5, 21, 3); core = np.exp(-(x / .38) ** 2); al_ = 1.25 * (.60 * core + .40 * smooth(.42, .68, s)) * smooth(1, .45, ax) * smooth(0, .10, t) * smooth(1., .18, t) ** 1.15; return ramp2(['#ffd070', '#ffe7a4', '#fff6d0', '#ffe6d8', '#ffd0d8'], t), al_, ramp2(['#ffb844', '#ffd978', '#fff0b8', '#ffd8b8', '#ffb8b8'], t) * .95
G.tex('beam', 256, 768, beam); DB = unit(V(0, .62, -.60))
for i in range(22):
    a_ = (i + .5) / 22 * TAU * 3.0; k = np.sqrt((i + .5) / 22); o = X_ * np.sin(a_) + unit(np.cross(DB, X_)) * np.cos(a_); j = 40 + (i * 3) % 18; p = TL[j] + o * .045 * k; d = unit(DB + o * .46 * k); L = lerp(1.05, .72, k) * rg.uniform(.9, 1.1); q = unit(np.cross(d, V(.5, .2, .85))); G.band('beam', [p - d * .04, p + d * L * .5, p + d * L], [.040, .085, .140], q, f'tail{min(5, j // 12)}', m=8, n=5)
for i in range(20):      # the light starts inside the fur, so fur becomes light without an edge
    a_ = i * 2.4; j = 28 + (i * 7) % 20; o = X_ * np.sin(a_) + TU[j] * np.cos(a_); p = TL[j] + o * np.interp(j / 72., np.linspace(0, 1, 73), TR) * .85; L = rg.uniform(.42, .60); d = unit(TT_[min(72, j + 10)] + o * .20); G.band('beam', [p, p + d * L * .5, p + d * L], [.030, .055, .075], unit(np.cross(d, V(.5, .2, .85))), f'tail{min(5, j // 12)}', m=7, n=5)
for i in range(7): k = rg.uniform(.1, .7); a_ = rg.uniform(0, TAU); p = TL[58] + DB * k * .62 + (X_ * np.sin(a_) + V(0, np.cos(a_), np.cos(a_) * .5)) * (.05 + .16 * k); G.sprite('star', p, rg.choice([.018, .026, .036]), 'tail5')
# ================================================================ the eye: a still dark pool with the same ripples in it
def eye(x, y, shape, **k):
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = .01, .01, .74; r = np.hypot(x - ix, y - iy) / ir; dy = (y - iy) / ir
    c = ramp2(['#ffd66a', '#f79a3a', '#b8502e', '#6a2440', '#3a1438'], .5 + .56 * dy + .05); rp = np.exp(-((((r - .50) / .17) % 1 - .5) / .20) ** 2) * smooth(.48, .56, r) * smooth(1.02, .92, r) * smooth(.75, -.35, dy); c = mix(c, hexc('#ffe9a0'), rp * .70); c = mix(c, hexc('#3a1430'), smooth(.93, 1.02, r) * .85); e = c * (.35 * smooth(.4, -.9, dy) + .30 * rp)[..., None] * smooth(1., .92, r)[..., None]
    p = smooth(1.06, .94, r / .46); c = mix(c, hexc('#1c0a1e'), p); e = e * (1 - p)[..., None]; inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#4a2230'), c.shape), c, inn); e = e * inn[..., None]; up = .022 + .060 * smooth(-.10, .34, y); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=(ix, iy, ir), pupil=(.47, .47), calm=.6, edge=.08, glow=.8)
hero_.eye_paint = eye
def hair(t, x): a = np.exp(-(x / (.55 - .35 * t)) ** 2) * smooth(1., .55, t) * smooth(0, .06, t); return ramp2(['#fff3dd', '#fffaf0'], t), a, ramp2(['#ffe9c4', '#fff6e0'], t) * .5
G.tex('hair', 16, 256, hair)
for y, z, L, dy in ((-.052, .238, .19, .04), (-.060, .230, .20, -.05), (-.068, .236, .18, -.16), (-.072, .224, .15, -.30)): p, n = K.hit(h(0, y, z), V(1, 0, .25), .2); d = unit(V(1, dy, .05)); G.band('hair', [p - d * .004, p + d * L * .5 + V(0, .010, 0), p + d * L + V(0, -.004, -.05)], .0016, V(0, 1, 0), 'head', m=6, n=2, mirror=True)
# ================================================================ the pose: one paw stopped in the air, the head tipped, one ear still turning
K.pose = dict(hips=[D(1), 0, 0], spine=[D(-1), .04, 0], chest=[D(0), .05, 0], neck=[D(3), .0, D(10)], head=[D(3), -.02, D(7)], eaaR=[D(2), .16, D(-4)], eabR=[D(3), .06, D(-2)], eaaL=[D(-3), .20, D(3)], eabL=[D(-3), .10, D(2)], tail0=[D(8), -.55, 0], tail1=[0, -.28, 0], tail2=[0, -.12, 0])
PB = lambda n: (n, b.bones[b.names[n]][2]); CH = [PB('hips'), PB('spine'), PB('chest')]
plant(K, 'f', FR, (-.066, .034, .180), -1, CH, (0, -1, .10)); _, Gc = world(K, CH, V(0, 0, 0)); aim(K, 'f', FR, [(.10, -.62, .78), (.10, -.10, .99), (.02, -.93, .36)], 1, Gc)      # one paw held high, listening
plant(K, 'b', BK, (.104, .034, -.190), 1, CH[:1], (0, -1, .33)); plant(K, 'b', BK, (-.106, .034, -.300), -1, CH[:1], (0, -1, .33))
from wonder import wonder
wonder(K, flow=['ray'], trace='light', power='orb0', reach=.22); solid(K)
G.install(); K.save(res=.0060, tris=30000)
