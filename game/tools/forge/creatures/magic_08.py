"""MAGIC 8. TARSORCER, the Small Hours (tarsier + sorcerer). Size 0.7 m.
ONE IDEA: a shy handful of fur that lives inside its own spell: it clings to a bough of light, and the bough grows out on both sides into two great hands of light that do, larger and braver, what its own small hands do.
BODY: cocoa and plum fur in which moths of light have settled; the hat is no hat but a crest of dark living leaves of fur that hovers a finger's width over its head.
CANNOT BE: the hands have nobody behind them, the hat has nothing under it.
TARSIER: eyes a third of the face, thin ears like petals, very long fingers with round pads, folded hind legs, a long bare tail with a brush. FACE: all eyes, awake at three in the morning, not sure whether you clapped.
Its ring: spectacle rings, the two pale rims round the eyes. Colour: 60 cocoa and plum, 25 amber, 15 magenta; only the spell and the moths glow.
Power: the two hands of light, they gather every light its eyes have collected in the dark, What The Night Saw (and Pointed Finger, Blink)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from magickit2 import *
GLOW = '#ffb52e'
K = Beast('magic_08'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.62, .44, .66); X_ = hexc; UP = V(0, 1, 0); O = .55   # O: height of the bough
K.H = H = .66; K.hc = HC = V(0, O + .775, .10); K.S, K.L = O + .5, .4; h = K.h; e, c = K._e, K._c; Q_ = lambda x, y, z=0.: V(x, O + y, z)
for n, p, a in (('root', None, V(0, 0, 0)), ('hips', 'root', Q_(0, .24, -.06)), ('spine', 'hips', Q_(0, .36, -.05)), ('chest', 'spine', Q_(0, .48, -.01)), ('neck', 'chest', Q_(0, .56, .02)), ('head', 'neck', Q_(0, .62, .05)), ('jaw', 'head', Q_(0, .66, .20))): B(n, p, a)
K.nk = [Q_(0, .56, .02), HC]; K.nb = K.nk[0]
# ============================================================ body: a small pear, folded up like a spring
b.slab('hips', Q_(0, .20, -.05), Q_(0, .36, -.05), .172, .160, V(0, 0, 1), .92, .05); b.slab('chest', Q_(0, .36, -.05), Q_(0, .52, .0), .160, .130, V(0, 0, 1), .90, .06); b.cap('neck', Q_(0, .52, .0), Q_(0, .64, .05), .125, .130, .06); b.ell('spine', Q_(0, .27, .05), (.120, .120, .100), .06)
# head: wide, low, all eyes
e('head', (0, .040, -.06), (.330, .285, .300), .06); e('head', (0, .180, -.02), (.230, .150, .240), .08); e('head', (.225, -.110, .02), (.130, .110, .180), .08); e('head', (0, -.150, .230), (.088, .066, .100), .06); e('jaw', (0, -.185, .170), (.100, .050, .110), .05)
e('head', (.150, .140, -.010), (.165, .085, .130), .14); ER = .186; EL = unit(V(.26, .03, .965)); EC = V(.180, .022, .098); e('head', tuple(EC), (ER,) * 3, .03)
_cut = b.cut; b.cut = lambda *a, **k: None; K.mouth(-.186, .16, .40, .0040, .10, 0., bow=.02); b.cut = _cut
EYES['tarsier'] = [(-1.0, -.02), (-.90, .30), (-.54, .55), (.0, .63), (.52, .54), (.88, .24), (1.0, -.12), (.88, -.50), (.52, -.86), (.0, -.99), (-.52, -.86), (-.88, -.50)]
K.look('tarsier', at=tuple(EC + EL * ER), look=tuple(EL), size=.168, top='#5a2a10', low='#ffe08a', tilt=0, lid=0, iris=(-.04, -.02, .97), pupil='#170a22', lash='#2a1428')
_d = K.dec[-1]; _D = b.arrays(); ECW, ERW = h(*EC), ER * H; SH = _d['shape']; IO = 7
eyefold(K, _d, _D, SH[:IO], .05, .010, .002, H, k=.030); eyefold(K, _d, _D, np.vstack([SH[IO - 1:], SH[:1]]), -.07, .015, .001, H, k=.022)
# arms: thin, fingers very long with round pads
TIPS = []
def hand(q, w, d, up, L, th):
    """w: wrist, d: where the fingers point, up: where the back of the hand looks. Long tarsier fingers in a fan."""
    d, up = unit(V(*d)), unit(V(*up)); sd = np.cross(up, d); pc = w + d * L * .20; b.slab(q, w, pc, .022, .030, up, .62, .02)
    for i, a in enumerate((-62, -26, -4, 18, 42)):
        l = L * (.62, .92, 1.06, .96, .78)[i]; f = unit(d * np.cos(D2R(a)) + sd * np.sin(D2R(a)) * th); m = pc + f * l * .48 + up * .012; t = pc + f * l; b.cap(q, pc + f * .012, m, .0125, .0105, .010); b.cap(q, m, t, .0105, .0100, .006); b.slab(q, t - f * .010, t + f * .004, .0135, .0130, up, .74, .014); TIPS.append(t)
AJ = [Q_(.095, .50, .02), Q_(.205, .345, .07), Q_(.185, .455, .205)]
for n, p, a in (('aa', 'chest', AJ[0]), ('ab', 'aa', AJ[1]), ('ac', 'ab', AJ[2])): K.pair(n, p, a)
b.cap('aaR', AJ[0], AJ[1], .052, .034, .05); b.cap('abR', AJ[1], AJ[2], .036, .022, .015); hand('acR', AJ[2], (.10, .86, .42), (0, .45, -.9), .150, 1.)
# hind legs: thighs like springs, knees high and wide, long feet that hold on to the bough
LJ = [Q_(.085, .235, -.05), Q_(.255, .300, .10), Q_(.165, .060, -.075), Q_(.155, .030, .06)]
for n, p, a in (('la', 'hips', LJ[0]), ('lb', 'la', LJ[1]), ('lc', 'lb', LJ[2])): K.pair(n, p, a)
b.cap('laR', LJ[0], lerp(LJ[0], LJ[1], .5), .100, .088, .05); b.cap('laR', lerp(LJ[0], LJ[1], .5), LJ[1], .088, .050, .03); b.cap('lbR', LJ[1], LJ[2], .048, .026, .018); b.cap('lcR', LJ[2], LJ[3], .026, .024, .012)
for i, a in enumerate((-34, -10, 12, 36, 74)):
    f = V(np.sin(D2R(a)), 0, np.cos(D2R(a))); l = (.10, .125, .12, .10, .075)[i]; m = LJ[3] + f * l * .55 + V(0, .012, 0); t = LJ[3] + f * l + V(0, -.018, 0); b.cap('lcR', LJ[3], m, .017, .013, .010); b.cap('lcR', m, t, .013, .0112, .006); b.slab('lcR', t - f * .010, t + f * .004, .0150, .0145, V(0, 1, 0), .74, .014); TIPS.append(t)
# tail: hangs, then curls up at the side
TL = [Q_(0, .20, -.17), Q_(0, .05, -.28), Q_(0, -.13, -.30), Q_(0, -.28, -.21), Q_(0, -.33, -.05), Q_(0, -.26, .09), Q_(0, -.14, .10)]; TV = catmull(TL, 25)   # in the middle plane (the body is mirrored); the pose swings it to the side
for i in range(6): B(f'tail{i}', f'tail{i - 1}' if i else 'hips', TV[i * 4])
for i in range(24): b.cap(f'tail{i // 4}', TV[i], TV[i + 1], lerp(.030, .013, (i / 24) ** .7), lerp(.030, .013, ((i + 1) / 24) ** .7), .02)
K.tail = TL
# ============================================================ the hat: a crooked cone that hovers
HT = [h(.0, .475, -.10), h(.03, .640, -.13), h(.10, .815, -.20), h(.22, .940, -.24), h(.36, .965, -.20)]; HV = catmull(HT, 25); HT_ = unit3(np.gradient(HV, axis=0)); HR = np.interp(np.linspace(0, 1, 25), [0, .18, .45, .75, 1], [.205, .150, .090, .042, .008]) * H * 1.02
K.freeze(); ARR = b.arrays(); B('orbhat', 'head', HT[0])
C = Cloth(K); AMB, MAG = X_('#ffb52e'), X_('#d84a9c'); FL = K.r
# ============================================================ fur: a dense soft coat of see-through brushes
BR_ = dict(coat=('#4a2c20', '#6e4934', '#9c6e4c'), flank=('#4a2a2e', '#6c4440', '#99655c'), crown=('#5a3a2b', '#6e4936', '#875d43'), face=('#644230', '#7a5239', '#916848'), cream=('#c8a27c', '#d4b088', '#e6cba4'), tail=('#3a1c34', '#6d2f6b', '#d88aa0'))
cells = {}; tone_ = lambda h_, k: '#%02x%02x%02x' % tuple(int(np.clip(int(h_[i:i + 2], 16) * k_, 0, 255)) for i, k_ in zip((1, 3, 5), k))
BR_ = {k_: q_ if k_ == 'cream' else tuple(tone_(h_, (1.17, 1.15, 1.12)) for h_ in q_) for k_, q_ in BR_.items()}   # a little lighter than it looks right in the studio: in the shade of the game it would turn black
for i, (k_, q_) in enumerate(BR_.items()):
    for j in range(2): cells[f'{k_}{j}'] = (i / 7, j / 2, (i + 1) / 7, (j + 1) / 2, p_locks(*[tone_(h_, ((1., 1., 1.), (.93, .91, .92))[j]) for h_ in q_], seed=3 + i * 5 + j, n=15 if k_ != 'face' else 19, var=.12 if k_ in ('face', 'crown') else .20, broad=1.15, cut=.62 if k_ == 'tail' else .28))
def p_tips(cols, seed):   # the same hair, but the spell has reached its tips
    base = p_locks(*cols, seed=seed, n=15, var=.20, broad=1.15, cut=.45)
    def fn(t, x): c, a, e_, h_ = base(t, x); k = smooth(.40, 1., t); hot = mix(X_('#7a3a9c'), X_('#e07ad0'), smooth(.6, 1., t)); return mix(c, hot, .80 * k), a, hot * (.42 * k)[..., None], h_
    return fn
cells['spark0'] = (6 / 7, 0, 1, .5, p_tips(BR_['coat'], 41)); cells['spark1'] = (6 / 7, .5, 1, 1, p_tips(('#3a1c34', '#6d2f6b', '#a04898'), 42))
C.atlas('fur', 1792, 768, cells, rough=.9, bump=.5)
RE = lambda q: np.linalg.norm(np.c_[np.abs(q[:, 0]), q[:, 1:]] - EC, axis=1) / ER
def ishead(P): return smooth(O + .575, O + .605, P[:, 1] - .10 * np.clip(P[:, 2] - .08, 0, .2) * 3) > .5
def legd(P): return np.min([seg_d(P, a, z)[1] for a, z in ((LJ[1], LJ[2]), (LJ[2], LJ[3]))], 0), np.min([seg_d(P, a, z)[1] for a, z in ((AJ[0], AJ[1]), (AJ[1], AJ[2]))], 0)
def fsize(P): q = (P - HC) / H; hd = ishead(P); r = RE(q); return np.where(hd, np.where(q[:, 2] > .02, np.interp(r, [1.1, 1.6], [.019, .024]), .029), np.where((P[:, 2] > .02) & (P[:, 0] < .11) & (P[:, 1] > O + .12), .026, .030))
def rule(P, n):
    q = (P - HC) / H; hd = ishead(P); r = RE(q); N_ = len(P); lb, ar = legd(P); th, _ = seg_d(P, LJ[0], LJ[1]); y = P[:, 1] - O; L = np.full(N_, .085); w = np.full(N_, .034); lift = np.full(N_, .20); key = np.full(N_, 'coat ', dtype='<U8'); d = np.tile(V(0, -1., -.22), (N_, 1)); vs = (N_ and FL.random(N_))
    back = n[:, 2] < -.1; belly = (n[:, 2] > .45) & (np.abs(P[:, 0]) < .105); sh = (y > .40) & ~belly; L = np.where(sh, .105, np.where(belly, .070, .095)); key = np.where(belly, 'cream', np.where(y < .13 + .12 * vs, 'flank', 'coat')); lift = np.where(belly, .13, .20)
    # limbs: along the bone, short and shorter towards hands and feet
    ta, da = seg_d(P, AJ[0], AJ[1]); tb, db = seg_d(P, AJ[1], AJ[2]); arm = (np.minimum(da, db) < .062) & (P[:, 0] > .12) & (P[:, 2] > -.02) & ~hd; up_ = da < db; dA = np.where(up_[:, None], unit(AJ[1] - AJ[0]), unit(AJ[2] - AJ[1])); d = np.where(arm[:, None], dA, d); L = np.where(arm, np.where(up_, .070, .052 * (1.1 - .55 * tb)), L); w = np.where(arm, .022, w); key = np.where(arm, 'coat', key); L = np.where((db < .06) & (tb > .84) & (P[:, 2] > .16), 0, L)
    hn = np.min([seg_d(P, AJ[2], q_)[1] for q_ in TIPS[:5]], 0); L = np.where(hn < .034, 0, L)
    tt, dt = seg_d(P, LJ[0], LJ[1]); ts, ds = seg_d(P, LJ[1], LJ[2]); tf, df = seg_d(P, LJ[2], LJ[3] + V(0, 0, .10)); shin = (ds < .060) & (ds < dt) & (y < .27); d = np.where(shin[:, None], unit(LJ[2] - LJ[1]) + V(0, 0, -.2), d); L = np.where(shin, .055 * (1.05 - .5 * ts), L); w = np.where(shin, .021, w); key = np.where(shin, 'flank', key); L = np.where((y < .075) | (np.linalg.norm(P - (LJ[3] + V(0, 0, .06)), axis=1) < .11), 0, L)
    # head: short round the eyes, longer to the back, a ruff at the cheeks
    rad = np.c_[np.abs(q[:, 0]) - .06, q[:, 1] + .02, np.zeros(N_)]; dh = unit3(rad) * smooth(.35, .05, np.abs(q[:, 2] - .15))[:, None] * .7 + V(0, -.12, -1.); eye = np.c_[np.abs(q[:, 0]), q[:, 1:]] - EC; ne = smooth(1.75, 1.15, r); dh = dh * (1 - ne)[:, None] + (unit3(eye) + V(0, 0, -.55)) * ne[:, None]; muz = np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(0, -.165, .24)) / V(.13, .085, .13), axis=1); dh = np.where((muz < 1.5)[:, None], np.c_[q[:, 0] * 2.4, -.35 + q[:, 1] * 0, np.full(N_, -1.)], dh); LH = np.interp(r, [1.08, 1.25, 1.7, 2.4, 3.2], [.030, .040, .060, .090, .100]); cheek = smooth(.12, -.12, q[:, 1]) * smooth(.12, -.06, q[:, 2]) * smooth(.16, .26, np.abs(q[:, 0])); LH = LH * (1 + .45 * cheek); LH = np.where(muz < 1.45, .020, LH); LH = np.where((r < 1.09) & (((np.c_[np.abs(q[:, 0]), q[:, 1:]] - EC) @ EL) / ER > .50), 0, np.maximum(LH, .030)); LH = np.where((r < 1.42) & (q[:, 1] < -.03) & (q[:, 2] > .08) & (np.abs(q[:, 0]) < .20), 0, LH); LH = np.where((muz < 1.02) & (q[:, 2] > .20), 0, LH); LH = np.where((q[:, 1] > .24) & (np.hypot(q[:, 0], q[:, 2] + .10) < .16), LH * 1.1, LH)
    kh = np.where(q[:, 1] > .31 + .08 * vs, 'crown', np.where((q[:, 2] > -.02 + .06 * vs) & (r < 1.85 + .40 * vs), 'face', np.where(cheek > .35 + .3 * vs, 'face', 'coat'))); kh = np.where((r < 1.55) & (kh == 'cream'), 'face', kh); kh = np.where(muz < 1.15, 'cream', kh)
    L = np.where(hd, LH, L); d = np.where(hd[:, None], dh, d); key = np.where(hd, kh, key); w = np.where(hd, np.clip(LH * .42, .0170, .032), w); lift = np.where(hd, .05 + .16 * cheek + .05 * smooth(1.4, 2.2, r), lift)
    j_ = np.where(hd & (muz > 1.2), 1., 0.); L = L * (1 + j_ * FL.uniform(-.30, .32, N_)); d = d + FL.normal(0, .20, (N_, 3)) * j_[:, None]; w = w * (1 + j_ * FL.uniform(-.25, .20, N_)); lift = lift + j_ * FL.uniform(0, .07, N_)
    # the tail is bare up to its brush
    ti, dti = cKDTree(TV).query(P)[::-1]; onT = (dti < .050) & (y < .16) & ((P[:, 2] < -.20) | (y < -.02)); TT_ = unit3(np.gradient(TV, axis=0)); L = np.where(onT, np.interp(ti, [0, 3, 12, 15, 24], [.05, .022, .022, .080, .115]), L); w = np.where(onT, np.interp(ti, [0, 13, 18], [.017, .014, .024]), w); d = np.where(onT[:, None], TT_[ti], d); key = np.where(onT, 'tail', key); lift = np.where(onT, np.interp(ti, [0, 13, 18], [.08, .08, .40]), lift)
    lit = np.where(onT, (ti > 13) * .45, np.where(~hd, (back & (np.abs(P[:, 0]) < .16)) * (.06 + .60 * smooth(.14, .02, np.abs(P[:, 0])) * smooth(.05, .30, y)), (q[:, 2] < -.05) * .30 * smooth(.22, .05, np.abs(q[:, 0])))); lit = FL.random(N_) < lit; L = np.where(lit, L * 1.12, L)
    return dict(L=L, w=w, d=d, lift=lift, key=np.array([('spark1' if o_ else 'spark0') if g_ else k_.strip() + str(int(z_ > .5)) for k_, z_, g_, o_ in zip(key, FL.random(N_), lit, onT)]))
FP = coatof(K, C, ARR, fsize, rule, base=.0085, order=lambda P: np.where(ishead(P), 10 + P[:, 2], P[:, 1]))
# ears: thin skin with light behind it, a fold at the root, down on the back
def p_ear(t, x):
    u = 2 * x - 1; n1 = nz(t, x, 5, 5, 71); c = R3(['#5a2238', '#a84a58', '#e08a68', '#ffc08a'], 1.15 * np.exp(-((u / .75) ** 2 + ((t - .55) / .42) ** 2)) + .18 * (n1 - .5)); ve = np.zeros(t.shape)
    for k_, b_ in ((-.72, .3), (-.42, -.2), (-.12, .15), (.18, -.15), (.50, .2), (.78, -.3)):
        m_ = k_ * smooth(0, .9, t) ** .8 + .06 * np.sin(t * 7 + k_ * 9); ve = np.maximum(ve, np.exp(-((u - m_) / (.030 * (1.15 - .8 * t))) ** 2) * smooth(.04, .15, t) * smooth(.95, .7, t))
        for sg in (-1, 1): m2 = m_ + sg * .30 * np.clip(t - .42, 0, 1) ** 1.3 * 1.4; ve = np.maximum(ve, .55 * np.exp(-((u - m2) / .016) ** 2) * smooth(.42, .5, t) * smooth(.92, .7, t))
    c = mix(c, X_('#8a2444'), .62 * ve); ed = np.maximum(np.abs(u), 2 * t - 1); c = mix(c, X_('#4a2834'), .8 * smooth(.80, .98, ed)); c = c * (1 - .55 * smooth(.20, .0, t))[..., None]; return c, 1, c * (.40 * np.exp(-((u / .7) ** 2 + ((t - .58) / .36) ** 2)))[..., None], 2 * ve
def p_earb(t, x):   # short fur that thins out towards the edge, light and veins through the thin skin
    u = 2 * x - 1; hb = nz(t, x, 9, 95, 77, 3); h2 = nz(t, x + .05 * np.sin(t * 9), 22, 60, 78, 2); thin = np.exp(-((u / .72) ** 2 + ((t - .62) / .30) ** 2)); _, _, _, ve = p_ear(t, x); ve = np.clip(ve / 2, 0, 1); sk = mix(R3(['#8a4450', '#c87060', '#e89a70'], thin), X_('#7a2048'), .75 * ve); fu = R3(['#3e261c', '#6c4735', '#a07351'], .15 + .85 * hb) * (.75 + .5 * h2)[..., None]; k = np.clip(1 - .62 * thin * smooth(.35, .65, h2 * .5 + .5 * (1 - hb)) - .25 * thin, 0, 1); c = mix(sk, fu, k); return c, 1, sk * (.20 * (1 - k) + .10 * thin)[..., None], 2.4 * hb + 1.2 * ve
C.atlas('ear', 768, 512, dict(earin=(0, 0, .6, 1, p_ear), earout=(.6, 0, 1, 1, p_earb)), blend=False, double=False, rough=.7, bump=.6)
EA, ED, EF_ = h(.262, .100, -.085), unit(V(.93, .36, -.10)), V(-.28, .10, 1); EF_ = unit(EF_ - ED * (EF_ @ ED)); ES = np.cross(ED, EF_); m_, n_ = 15, 13; te, xe = np.linspace(0, 1, m_), np.linspace(-1, 1, n_); EWp = np.interp(te, [0, .10, .28, .55, .78, .92, 1], [.40, .62, .92, 1., .80, .46, .06]); EWp = PchipInterpolator([0, .12, .30, .55, .78, .92, 1], [.36, .66, .93, 1., .82, .50, .05])(te) * .160 * H; EC_ = EA + ED * ((te - .10) * .50 * H)[:, None] + EF_ * (.10 * np.sin(te * PI) * -.35 * H)[:, None] - UP * (.045 * te ** 2)[:, None]
def earg(off): u = xe[None]; dep = .55 * EWp[:, None] * (np.abs(u) ** 2.2); fold = .030 * np.exp(-((te[:, None] - .16) / .13) ** 2) * np.exp(-((u + .55) / .28) ** 2); rim_ = -.010 * smooth(.80, 1., np.abs(u)); return EC_[:, None] + ES * (EWp[:, None] * u * (1 - .10 * np.abs(u)))[..., None] + EF_ * (dep + fold + rim_ + off * (1 - np.abs(u) ** 6))[..., None]
G1, G2 = earg(0.), earg(-.007); fl_ = np.cross(G1[7, 7] - G1[7, 6], G1[8, 6] - G1[7, 6]) @ EF_ < 0; C.sheet('earin', G1, te[:, None], (xe[None] + 1) / 2, 'head', mirror=True, flip=fl_); C.sheet('earout', G2, te[:, None], (xe[None] + 1) / 2, 'head', mirror=True, flip=not fl_)
for i, (x_, l_) in enumerate(((-.70, .10), (-.35, .12), (.0, .115), (.35, .10), (.70, .085))): q_ = EC_[1] + ES * EWp[1] * x_ + EF_ * .022; leafcard(C, 'cream' + str(i % 2), q_ - ED * .030, ED + ES * x_ * .5 + EF_ * .35, EF_, l_, .024, 'head', .05, mirror=True)
# leaves of the hat, from the brim up: each one a thin painted sheet
C.atlas('leaves', 512, 512, dict(hat=(0, 0, .5, 1, p_leaf(['#1e1230', '#35204c', '#5a2f66', '#8a3f7c'], '#c0589a', '#a8528e', .06)), brim=(.5, 0, 1, 1, p_leaf(['#24163a', '#4a2a5c', '#7a3a74', '#d87aa8'], '#f0a080', '#c86a9a', .16, rimglow=.10))), cut=True, rough=.8, bump=.7); K.pal('core', ['#140c22', '#24163a'], rough=.9)
K.hard2([HT[0] - V(0, .004, 0)] + HT[1:], [HR[0] * .96, HR[6], HR[12], HR[18], .006], 'core', 'orbhat', mirror=False, n=16, seg=12)
for i in range(6): a = i / 6 * TAU; B(f'veilb{i}', 'orbhat', HT[0] + V(np.sin(a), 0, np.cos(a)) * HR[0] * .9)
def hatrow(t, m, L, w, pal, out, ph, bend=.10):
    j = int(t * 24); T = HT_[j]; e1 = unit(np.cross(T, V(0, 0, 1))); e2 = np.cross(T, e1)
    for i in range(m): a = (i + ph) / m * TAU; r = e1 * np.cos(a) + e2 * np.sin(a); g = FL.uniform(.88, 1.14); tb_ = f'veilb{int(round(np.arctan2(r[0], r[2]) / TAU * 6)) % 6}' if pal == 'brim' else None; leafcard(C, pal, HV[j] + r * HR[j] * .93, r * out - T, r, L * g, w, 'orbhat', bend, FL.uniform(-.14, .14), .30, tipbone=tb_)
hatrow(.0, 17, .150, .034, 'brim', 2.4, 0, .02); hatrow(.05, 16, .135, .034, 'brim', 1.6, .5, .22)
for q, (t, m, L) in enumerate(((.16, 15, .115), (.27, 13, .110), (.38, 11, .105), (.50, 9, .095), (.62, 8, .085), (.74, 6, .075), (.86, 5, .062))): hatrow(t, m, L, .030 - .0022 * q, 'hat', .42, q * .5, .16)
leafcard(C, 'brim', HV[23], HT_[24], V(0, 0, 1), .10, .016, 'orbhat', .3, .2)
# ============================================================ the spell: bough and hands of light
B('bough', 'hips', Q_(0, -.02, .02))
for s_ in 'RL': B('orbhand' + s_, 'bough', V(.50 * (1 if s_ == 'R' else -1), O + .10, -.06))
BR = [Q_(0, -.035, .035), Q_(.22, -.020, .045), Q_(.42, .060, -.02), Q_(.57, .200, -.12), Q_(.66, .345, -.22)]; BV = catmull([V(-p[0], p[1], p[2]) for p in BR[:0:-1]] + BR, 81); WR = BR[-1]
W_ = lambda P: (lambda t: [('bough', 1 - t), ('orbhandR', t * (P[..., 0] > 0)), ('orbhandL', t * (P[..., 0] <= 0))])(smooth(.36, .54, np.abs(P[..., 0])))
K.pal('bough', ['#a03ab0', '#e85a9a', '#ffb870', '#ffe0a0', '#ffb870', '#e85a9a', '#a03ab0'], glow=(.32, .32), rough=.7)
K.hard2(list(BV[8:73:6]), [.006, .012, .018, .022, .024, .024, .024, .022, .018, .012, .006], 'bough', 'bough', mirror=False, n=30, seg=8)
def p_stream(t, x): a = np.abs(2 * x - 1); s1, s2 = nz(t, x, 7, 6, 5), nz(t, x, 16, 3, 6, 3); al = smooth(1., .2, a) * (.22 + .65 * smooth(.45, .70, s1)) + .6 * gauss(a, .80 + .08 * np.sin(t * 25), .035); al = al * smooth(0, .06, t) * smooth(1., .94, t); cc = mix(R3(['#9a3ab8', '#e0509a', '#ffb060', '#ffd080', '#ffb060', '#e0509a', '#9a3ab8'], t), X_('#ffe2d0'), .5 * smooth(.6, .8, s1)); return cc, np.clip(al, 0, 1), cc * .35
def p_moth(t, x):
    u, v = np.abs(2 * x - 1), 1 - 2 * t; w1 = np.hypot((u - .46) / .46, (v - .26 - .25 * u) / .50); w2 = np.hypot((u - .34) / .32, (v + .42) / .42); m = np.maximum(smooth(1., .93, w1), smooth(1., .93, w2)); cc = R3(['#fffbe0', '#ffdc80', '#ffb040', '#f0789a'], np.minimum(w1, w2 + .1)); ey = gauss(np.hypot(u - .52, v - .36), .13, .035); ve = .4 * smooth(.85, 1., np.abs(((np.arctan2(v, u) * 5) % 1) - .5) * 2); cc = mix(cc, X_('#c04a80'), .75 * ey + .3 * ve); bd = smooth(1.1, .8, np.hypot(u / .075, (v - .0) / .62)); cc = mix(cc, X_('#fff4d0'), bd); return cc, np.clip(np.maximum(m * .96, bd), 0, 1), cc * .38
def p_halo(t, x): r = np.hypot(2 * x - 1, 2 * t - 1); cc = R3(['#ffd0d8', '#e060a8', '#7a3ac0'], r); return cc, .16 * np.exp(-(r / .42) ** 2) * smooth(1., .8, r), cc * .8
C.atlas('light', 1024, 1024, dict(stream=(0, 0, .25, 1, p_stream), moth=(.25, 0, .5, .25, p_moth), halo=(.5, 0, .75, .25, p_halo)))
for i, (w, tw, ph) in enumerate(((.070, 4.5, 0.), (.052, -5.5, 1.9), (.040, 6.5, 3.6))): P, t, x = ribbon(BV, np.array([.4, .8, 1., 1., 1., .8, .4]) * w, V(0, .35, 1), m=41, nx=5, cup=.4, ruf=.10, waves=5, roll=[ph + np.sin(q * tw) for q in np.linspace(0, 1, 14)]); C.sheet('stream', P, t, x, W_(P))
# the great hand: the same gesture as the small one, drawn in light
HS = 3.05; PALM = WR + V(.020, .155, .015); FA = [(-62, .27, .034), (-25, .385, .034), (-5, .44, .036), (15, .405, .034), (38, .32, .030)]; NRM = unit(V(-.12, .05, 1)); XH = unit(np.cross(UP, NRM)); FT = []
def great(bb):
    bb.slab('x', WR - V(.005, .05, 0), PALM - UP * .05, .036, .074, NRM, .52, .03); bb.slab('x', PALM - UP * .06, PALM + UP * .045, .082, .092, NRM, .44, .03)
    for a, l, r in FA:
        f = -XH * np.sin(D2R(a)) * -1 + UP * np.cos(D2R(a)); f = unit(f); o = PALM + f * .060 + (UP * -.055 if a < -50 else 0); m = o + f * l * .50 + NRM * .030; t = o + f * l + NRM * .055 * (1 if a > -50 else .6); bb.cap('x', o, m, r * .92, r * .74, .022); bb.cap('x', m, t, r * .74, r * .64, .012); bb.slab('x', t - f * .020, t + f * .008, r * .86, r * .80, NRM, .72, .034); FT.append(t)
gv, gf, gF = solid(great, .012, 5600); gf = gf[gv[gf].mean(1)[:, 0] > 0]; u_ix, gf = np.unique(gf, return_inverse=True); gv, gf = gv[u_ix], gf.reshape(-1, 3);   # one hand only, the mirror adds the other
HB = PALM + UP * .13; HZ = .43
def p_hand(t, x):  # seen flat, as the hand is looked at; how deep inside the hand we are is measured on the shape itself
    u, v = (2 * x - 1) * HZ, (1 - 2 * t) * HZ; P = HB + XH * u.reshape(-1, 1) + UP * v.reshape(-1, 1); dp = np.full(len(P), 9.)
    for z in np.linspace(-.05, .09, 9): dp = np.minimum(dp, gF(P + NRM * z))
    d = np.clip(-dp.reshape(u.shape), 0, .06); rim = smooth(.017, .003, d); n1 = nz(t, x, 7, 5, 8); lv = np.clip((v + HZ) / (2 * HZ), 0, 1); cc = R3(['#7a34c0', '#8a34b8', '#b838a8', '#e0489c', '#f0609a'], lv * 1.05 + .25 * (n1 - .5)); tip = np.zeros(u.shape)
    for q in FT: tip = np.maximum(tip, np.exp(-((u - (q - HB) @ XH) ** 2 + (v - (q - HB) @ UP) ** 2) / .042 ** 2))
    th = np.zeros(u.shape)   # threads of light that run from the wrist into every finger
    for (a, l, r), q in zip(FA, FT):
        A0 = np.array([(WR - HB) @ XH, (WR - HB) @ UP]); C1 = np.array([(PALM - HB) @ XH, (PALM - HB) @ UP]); E1 = np.array([(q - HB) @ XH, (q - HB) @ UP]); cv = catmull(np.array([[*A0, 0], [*lerp(A0, C1, .8), 0], [*lerp(C1, E1, .3), 0], [*E1, 0]]), 500)[:, :2]; D, _ = cKDTree(cv).query(np.c_[u.ravel(), v.ravel()]); th = np.maximum(th, np.exp(-(D.reshape(u.shape) / .0036) ** 2))
    pc = np.array([(PALM - HB) @ XH, (PALM - HB) @ UP]); pu, pv = u - pc[0], v - pc[1]; pl = np.zeros(u.shape)   # fine lines of light in the palm
    for (c0, c1, rr, a0, a1) in ((.075, -.075, .085, 1.65, 3.35), (.02, .130, .125, 3.75, 5.45), (-.01, .100, .125, 3.95, 5.60)): rr_ = np.hypot(pu - c0, pv - c1); an = np.arctan2(pv - c1, pu - c0) % TAU; pl = np.maximum(pl, np.exp(-((rr_ - rr) / .0034) ** 2) * smooth(a0, a0 + .35, an) * smooth(a1, a1 - .35, an))
    # light streams out of the bough through the wrist up to the tips: amber, rose, violet; dense at the edges, clear in the palm
    wu, wv = (WR - HB) @ XH, (WR - HB) @ UP; rr0 = np.hypot(u - wu, v - wv); an0 = np.arctan2(u - wu, v - wv); go_ = np.clip(rr0 / .66, 0, 1); st1, st2 = nz(rr0 * 1.6 + .1, an0 * .45 + .5, 3, 22, 9), nz(rr0 * 1.6 + .1, an0 * .45 + .5, 5, 60, 10); stm = lerp(.5, smooth(.42, .72, .6 * st1 + .4 * st2), smooth(.05, .20, rr0))
    clear = np.exp(-((pu / .085) ** 2 + (pv / .080) ** 2) ** 1.5); ed = smooth(.020, .001, d); ol = smooth(.0100, .0050, d); cc = R3(['#ffc878', '#ff9a7a', '#f4509c', '#c23cc6', '#8644dc', '#a860f0'], go_ + .16 * (stm - .5)); cc = mix(cc, X_('#ff86ca'), np.clip(.85 * ol + .7 * th + .35 * stm * (1 - clear), 0, 1)); cc = mix(cc, X_('#ffd27c'), np.clip(.95 * tip + .85 * pl + .6 * np.exp(-(rr0 / .12) ** 2), 0, 1)); cc = cc * .66
    al = (.46 + .26 * stm) * (1 - .40 * clear) + .30 * ed + .55 * ol + .62 * tip + .50 * th + .75 * pl + .35 * np.exp(-(rr0 / .16) ** 2); al = np.clip(al, 0, .97) * smooth(-HZ + .02, -HZ + .14, v); return cc, al, cc * (.22 + .16 * stm + .52 * ol + .62 * tip + .45 * th + .60 * pl)[..., None]
C.pic('hand', 768, 768, p_hand, double=False, rough=.6)
rel = gv - HB; C.mesh('hand', gv, gf, .5 - rel @ UP / HZ / 2, .5 + rel @ XH / HZ / 2, 'orbhandR', mirror=True)
# the light climbs from the bough into him: threads over feet, shins and thighs up to the flanks, thinner and thinner
def p_vein(t, x): a = np.abs(2 * x - 1); fl_ = nz(t, x, 14, 1, 91, 2); cc = R3(['#ffd890', '#ff9a9a', '#f060b8', '#b050e0', '#8a48e0'], t); cc = mix(cc, X_('#ffe0d0'), .40 * smooth(.22, .04, a)); return cc, np.clip((.75 * smooth(.26, .06, a) + .42 * smooth(1., .05, a) ** 1.4) * smooth(0, .03, t) * (1 - t) ** .55 * (.70 + .5 * fl_), 0, 1), cc * .62
C.pic('vein', 64, 512, p_vein, rough=.7)
bn_ = [q[0] for q in b.bones]; bi_ = {q: i for i, q in enumerate(bn_)}; pr_ = lambda q, c_: bi_[q[:-1] + c_] if q[-1] in 'LR' and q[:-1] + 'R' in bi_ else bi_[q]
def vein(pts, w, off):
    Q = catmull(np.array(pts), 40)
    for i in range(14):
        Q = Q - forge_.grads(ARR, Q) * np.clip(field(ARR, Q) - off, -.03, .03)[:, None]
        for _ in range(4 if i < 13 else 1): Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
    Q = catmull(Q[::4].tolist() + [Q[-1]], 40); n = unit3(forge_.grads(ARR, Q)); n[1:-1] = unit3(n[:-2] + n[1:-1] + n[2:]); w = w * 2.1; W = forge_.skin(ARR, Q, len(bn_), np.array([[pr_(q, 'L'), pr_(q, 'R')] for q in bn_])); T = unit3(np.gradient(Q, axis=0)); S = np.cross(T, n); r = w * np.linspace(1, .35, 40)[:, None]; P = np.stack([Q - S * r - n * r * .3, Q + n * r * .3, Q + S * r - n * r * .3], 1); wt = [(bn_[k], np.repeat(W[:, k:k + 1], 3, 1)) for k in range(len(bn_)) if W[:, k].max() > .01]; C.sheet('vein', P, np.tile(np.linspace(0, 1, 40)[:, None], (1, 3)), np.tile(np.linspace(0, 1, 3), (40, 1)), wt, mirror=True)
F_ = LJ[3]; KN, AN, HI = LJ[1], LJ[2], LJ[0]
vein([F_ + V(-.01, .03, .03), AN + V(.0, .02, .04), lerp(AN, KN, .5) + V(-.02, .02, .06), KN + V(-.02, .02, .06), lerp(KN, HI, .45) + V(.0, .08, .06), Q_(.14, .36, .04), Q_(.10, .44, .10)], .0075, .019)
vein([F_ + V(.03, .02, -.01), AN + V(.04, .0, .0), lerp(AN, KN, .45) + V(.05, .0, .02), KN + V(.05, .0, .0), lerp(KN, HI, .4) + V(.06, .02, -.03), Q_(.17, .30, -.12), Q_(.13, .42, -.13), Q_(.06, .50, -.12)], .0070, .021)
vein([lerp(AN, KN, .55) + V(.05, .0, .03), KN + V(.05, .03, .04), lerp(KN, HI, .3) + V(.07, .06, .03), Q_(.17, .33, .0), Q_(.16, .42, -.03)], .0052, .021)
vein([Q_(.05, .16, -.14), Q_(.06, .24, -.20), Q_(.03, .34, -.21), Q_(.05, .44, -.17), Q_(.02, .53, -.13)], .0055, .021)
vein([AJ[2] + V(.0, .0, -.02), lerp(AJ[2], AJ[1], .5) + V(.02, .0, .02), AJ[1] + V(.04, -.02, .0), lerp(AJ[1], AJ[0], .5) + V(.05, .0, .0), Q_(.13, .50, .0)], .0050, .017)
# moths: most have settled in the fur, three are in the air round the hands
def moth(p, n, up, s_, bone, fold=.5):
    n = unit(V(*n)); up = unit(V(*up) - n * (V(*up) @ n)); sx = np.cross(up, n); X = np.linspace(-1, 1, 5); g = np.array([[V(*p) + sx * q * s_ + up * w * s_ + n * (abs(q) * fold * s_ + .004) for q in X] for w in (1, 0, -1)]); C.sheet('moth', g, np.array([[0.], [.5], [1.]]), (X[None] + 1) / 2, bone)
MS = [((.10, .44, .0), (.9, .15, .8), .025, 'chest', .3), ((-.20, .27, .02), (-.5, .9, .5), .023, 'laL', -.3), ((-.06, .40, -.05), (-.7, .3, -1), .028, 'spine', .4), ((.06, .28, -.05), (.6, .2, -1), .024, 'spine', -.3)]
for (x, y, z), d, s_, bn, rl in MS: p, n = K.hit(Q_(x * .6, y, z), unit(V(*d)), .5); moth(p + n * .005, n, V(rl, 1, 0), s_, bn)
for x, y, z, d, s_, rl in ((.17, .24, -.05, (.5, .8, .3), .027, .5),): p, n = K.hit(h(x * .5, y * .5, z), unit(V(*d)), .8); moth(p + n * .005, n, V(rl, .8, -.4), s_, 'head')
for i, (p, n, s_) in enumerate(((Q_(.36, .92, .10), (-.3, .2, 1), .038), (Q_(-.40, 1.02, .02), (.5, .1, 1), .032), (Q_(-.30, .10, .22), (.2, .5, 1), .028))): B(f'orbm{i}', 'chest', p); moth(p, n, V(.5 - .5 * i, 1, 0), s_, f'orbm{i}', .75)
# ============================================================ pose: shy, a little to one side, one hand higher
K.pose = dict(tail1=[0, .75, 0], tail3=[0, .45, 0], chest=[.05, .06, .03], head=[.05, .16, -.11], aaR=[-.10, 0, .10], aaL=[.12, 0, .06], orbhandR=[-.05, 0, .05], orbhandL=[.10, 0, .10], orbhat=[0, 0, .05]); K.lift = .10
# ============================================================ paint
edge = edge_of_eye(K, _d, ECW, ERW); TT = cKDTree(np.array(TIPS)); MM = [np.array(q) for q in ()]
def m_eyes(A, N, q, P):  # dark well, then the pale rim of the spectacles
    r = np.linalg.norm(np.c_[np.abs(q[:, 0]), q[:, 1:]] - EC, axis=1) / ER; f = smooth(-.12, .02, q[:, 2]); return smooth(2.2, 1.6, r) * smooth(1.05, 1.14, r) * f * .9, '#b88a62', 0.
def m_well(A, N, q, P): r = np.linalg.norm(np.c_[np.abs(q[:, 0]), q[:, 1:]] - EC, axis=1) / ER; return smooth(1.10, 1.03, r) * .55 * smooth(.012, .004, edge(A)[0]) * smooth(.12, .30, ((np.c_[np.abs(q[:, 0]), q[:, 1:]] - EC) @ EL) / ER), '#3a1c30', 0.
def m_lid(A, N, q, P): d, u = edge(A); w = lerp(.0024, .0060, smooth(-.5, 0, u)) * H; return smooth(1.15, .75, d / w) * lerp(.5, 1., smooth(-.5, 0, u)), '#1c0c1c', 0.
def m_mouth(A, N, q, P): ml = q[:, 1] + .182 + .30 * np.abs(q[:, 0]); f = smooth(.20, .24, q[:, 2]); a = np.maximum(smooth(.0060, .0025, np.abs(ml)) * smooth(.036, .026, np.abs(q[:, 0])), smooth(.0050, .002, np.abs(q[:, 0])) * smooth(-.19, -.18, q[:, 1]) * smooth(-.13, -.14, q[:, 1])) * f; return a, '#3a1826', 0.
def m_nose(A, N, q, P): return smooth(1.15, .85, np.linalg.norm((np.c_[np.abs(q[:, 0]) * .8, q[:, 1:]] - NOS) / V(.036, .024, .05), axis=1)), '#a8506a', 0.
NOS = (K.hit(h(0, -.118, .1), V(0, 0, 1), .6)[0] - HC) / H
def m_tips(A, N, q, P): d, _ = TT.query(A); return smooth(.060, .012, d), X_('#e08a70'), .16
def m_pads(A, N, q, P): d, _ = TT.query(A); return smooth(.022, .014, d), X_('#ffb88a'), .42
_fk = {}
HUP = unit(V(0, .45, -.9)); FING = [(AJ[2], t_, HUP) for t_ in TIPS[:5]] + [(LJ[3], t_, UP) for t_ in TIPS[5:10]]
def m_palm(A, N, q, P):   # his own palms answer the great ones
    pc = AJ[2] + unit(V(.10, .86, .42)) * .034; d = np.linalg.norm(A - pc, axis=1); k = smooth(.052, .012, d) * smooth(.1, .5, -(N * np.where(P[:, :1] < 0, V(-1, 1, 1), 1.)) @ HUP); return k * .85, mix(X_('#ff7ac0'), X_('#ffc890'), smooth(.030, .010, d)), .42
def m_veins(A, N, q, P):   # threads of the spell along every finger and toe
    k = np.zeros(len(A))
    for a0, t_, up in FING: f = unit(t_ - a0); la = np.abs((A - a0) @ unit(np.cross(f, up))); s_ = (A - a0) @ f; near = np.linalg.norm(A - a0 - f * s_[:, None], axis=1) < .030; k = np.maximum(k, smooth(.0034, .0012, la) * near * smooth(-.012, .010, s_) * smooth(np.linalg.norm(t_ - a0) + .004, np.linalg.norm(t_ - a0) - .012, s_))
    return k * .9, '#ff9ad4', .75
def m_fur(A, N, q, P):  # the skin wears the mean colour of the fur that grows on it, so that a missing brush leaves no hole
    if not _fk: k_ = [('tail0' if z == 'spark1' else 'coat0') if z[:5] == 'spark' else z for z in rule(FP, forge_.grads(ARR, FP))['key']]; _fk['c'] = np.array([mix(X_(BR_[z[:-1]][1]), X_(BR_[z[:-1]][2]), .30) * .62 for z in k_]); _fk['t'] = cKDTree(FP)
    D, I = _fk['t'].query(A, k=10); w = np.exp(-(D / .016) ** 2) + 1e-9; c = (_fk['c'][I] * w[..., None]).sum(1) / w.sum(1)[:, None]; return smooth(.040, .024, D[:, 0]), c, 0.
def m_muzz(A, N, q, P): return smooth(1.2, .7, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(0, -.17, .24)) / V(.12, .075, .12), axis=1)), '#f6dcb4', 0.
def m_crown(A, N, q, P): r = np.linalg.norm(np.c_[np.abs(q[:, 0]), q[:, 1:]] - EC, axis=1) / ER; return smooth(.29, .36, q[:, 1]) * .92, '#5f3c3e', 0.
def m_limb(A, N, q, P): return smooth(.095, .125, A[:, 0]) * smooth(O + .56, O + .50, P[:, 1]) * .92, '#6b4632', 0.
def m_bib(A, N, q, P): return smooth(.125, .100, A[:, 0]) * smooth(.25, .5, N[:, 2]) * smooth(O + .10, O + .16, P[:, 1]) * .95, '#d0ab84', 0.
K.coat('#6b4632', '#7a4a48', '#e8c49a', 'fur', .015, 1.0, bellyw=.60, marks=[m_fur, m_well, m_muzz, m_nose, m_mouth, m_tips, m_palm, m_veins, m_pads, m_lid], tone=.42, gap=.50, rough=.78)
def deep(u, v, g):   # soft depth: warm light gathers below, and far inside a few of the night's lights
    r = np.hypot(u, v); g = g * (1 - .34 * smooth(.15, .95, v))[..., None]; g = mix(g, X_('#ffe9a8'), .30 * np.exp(-((u + .1) ** 2 / .30 + (v + .62) ** 2 / .05))); g = mix(g, X_('#5a2a6a'), .55 * np.exp(-(r / .40) ** 2) * smooth(.45, .30, r))
    for a_, r_, w_, c_ in ((2.0, .20, .030, '#ffb0e8'), (3.4, .30, .020, '#ffe0a0'), (4.3, .14, .016, '#c8a0ff'), (5.2, .31, .026, '#ff90d0'), (.5, .27, .016, '#ffe8c8'), (1.3, .33, .014, '#d0a8ff'), (3.9, .58, .022, '#fff0c0'), (5.0, .70, .018, '#ffd0f0'), (2.7, .66, .016, '#fff0c0')): d_ = np.hypot(u - r_ * np.cos(a_), v - r_ * np.sin(a_)); g = mix(g, X_(c_), .85 * np.exp(-(d_ / w_) ** 2) + .22 * np.exp(-(d_ / (w_ * 2.6)) ** 2))
    return g
iris_paint(['#ffedb0', '#ffcf6a', '#fba63c', '#dc6e48', '#8c3a62', '#3c1a44'], pupil=.42, edge=.028, light=(-.32, .20), glint=.45, flecks=0, glow=.34, extra=deep); seated(K, ECW, ERW); stilljaw(K)
_my = K.my; del K.my
from wonder import wonder
wonder(K, power=tuple(PALM), reach=.4, colors=['#2b1a2e', '#d84a9c', '#ffe7b0'])
K.save(res=.0060, tris=36000, head_tex=1.7)
import json; j_ = json.load(open(sys.argv[1] + '.json')); j_.update(whole=['hand'], lid='#2a1428'); json.dump(j_, open(sys.argv[1] + '.json', 'w'))
