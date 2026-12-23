"""FAIRY 3, stage 1. VELVABEE, the ball of velvet with a shield.
ONE IDEA: he has found a clover leaf as big as himself, and from this day on he is a knight. Nobody has told him that he is round.
CLEAR MARK of the family: the clover with its pale chevron, and the pollen that wants to become a lance. Here the leaf is a shield and the pollen three round grains; in Velvasquire the leaves sit crooked on his shoulders and the lance is far too long; in Velvalier both obey.
Power: one bud of pollen shines in his breast, and three grains of light float along with him and do not know yet what they are for.
SHAPE MOTIF: round, round, round, and one leaf. COLOUR: moss green, gold and cream, all of it softer than in the grown one."""
import os; os.environ['STAGE'] = '1'
import sys, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from scipy.ndimage import gaussian_filter
from eyes import alive
from fairykit import borrow, stretch, pelt, gleam
G_ = globals(); stretch(G_, 'fairy_03', 'TAU = 2 * np.pi', "K = Knight('fairy_03')")
K = Knight('fairy_03_s1'); b = K.b; B = b.bone
stretch(G_, 'fairy_03', "K.pal('leaf',", '# ====')
# ================================================================ the body: one ball for the body, one for the head, and hardly anything between them
K.S, K.L, K.H = .5, .2, 1.0; H = K.H; h = K.h; K.alive = .05; K.shade = (.90, .84, .66); HC = K.hc = V(0, .435, .110); TC = V(0, .262, -.060); K.nb = V(0, .36, .03); K.nk = [K.nb]
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('head', 'chest', h(0, -.10, -.06)); B('jaw', 'head', h(0, -.10, .04)); B('tail0', 'chest', V(0, .250, -.170))
b.ell('chest', TC, [.215, .200, .205], .06); b.ell('chest', TC + V(0, -.010, .090), [.150, .140, .110], .06); b.ell('tail0', [0, .250, -.205], [.160, .150, .125], .07); b.ell('tail0', [0, .235, -.320], [.050, .050, .040], .05)
LG = [[V(.120, .270, .080), V(.176, .225, .165), V(.140, .228, .240), V(.096, .246, .272)], [V(.115, .135, .030), V(.172, .100, .070), V(.176, .052, .092), V(.180, .022, .120)], [V(.115, .135, -.130), V(.176, .104, -.170), V(.186, .052, -.190), V(.194, .022, -.180)]]; LN = ('b', 'l1', 'l2')
for i, l in enumerate(LG):
    pr = 'chest'
    for q, p in zip('abc', l): K.pair(f'{LN[i]}{q}', pr, p); pr = f'{LN[i]}{q}'
    a, k_, w_, t_ = l; n_ = LN[i]; b.cap(n_ + 'aR', a, k_, .036, .027, .03); b.cap(n_ + 'bR', k_, w_, .027, .019, .015); b.ell(n_ + 'cR', w_, [.0205, .0200, .0205], .006); b.cap(n_ + 'cR', w_, t_, .0135, .0125, .006); b.ell(n_ + 'cR', t_, [.0165, .0155, .0165], .005); d_ = unit((t_ - w_) * V(1, .30, 1)); sd_ = unit(np.cross(d_, V(0, 1, 0)))
    for g in (-1, 1): K.hard2([t_ + d_ * .006 + sd_ * g * .006, t_ + d_ * .022 + sd_ * g * .014 + V(0, .005, 0), t_ + d_ * .038 + sd_ * g * .016 - V(0, .009, 0)], [.0072, .0054, .0008], 'claw', n_ + 'cR', n=8, seg=7)
K.claws = []; K.nos = []; K.nz = .25
# ================================================================ the head: as big as the rest of him, eyes like two drops of dark honey
c_, e_ = K._c, K._e
e_('head', (0, .026, -.014), (.206, .182, .176), .07); e_('head', (.080, -.046, .040), (.094, .080, .090), .07); c_('head', (0, -.030, .100), (0, -.052, .160), .056, .034, .05); e_('jaw', (0, -.084, .112), (.030, .019, .042), .035)
EYES['knight'] = [(-.80, -.28), (-.84, .22), (-.54, .68), (-.02, .90), (.50, .76), (.80, .28), (.78, -.28), (.46, -.74), (-.04, -.90), (-.54, -.72)]; EYES['big'] = EYES['knight']
EA, EL = (.128, -.002, .108), (.72, .03, .70); ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); t6 = D(-5); eu, ev = eu * np.cos(t6) + ev * np.sin(t6), ev * np.cos(t6) - eu * np.sin(t6); ER_ = np.stack([eu, ev, ed], 1); ep = K.drop(b.arrays(), [h(*EA)], ed)[0]
b.ell('head', ep + ed * .034 * H, V(.096, .106, .028) * H, .040 * H, ER_, -1); b.ell('head', ep - ed * .0560 * H, V(.0900, .1000, .0610) * H, .009 * H, ER_)
K.my = lambda P: K.hc[1] + (-.076 + .010 * np.clip((K.hc[2] + .18 * K.H - P[:, 2]) / (.06 * K.H), 0, 2) ** 2) * K.H
K.look('knight', at=EA, look=EL, size=.0820, top='#22300f', low='#ffd45e', tilt=-5, lid=0, iris=(.0, .0, 1.02), lash='#141c0a')
borrow(G_, 'fairy_03', 'cells', 'clover_eye'); hero_.eye_paint = clover_eye; K.freeze()
stretch(G_, 'fairy_03', '# ================================================================ helpers', '# ================================================================ four clear wings')
borrow(G_, 'fairy_03', 'wing', 'leaf', 'bloom', change={'wing': [('.0125 - .0088 * u', '.0058 - .0040 * u'), ('np.sin(9 * x + 5 * t) * t', 'np.sin(9 * x + 5 * t) * t * .25')]})
# ================================================================ four wings, far too small
SM = dict(L=WL * .235, lead=lambda t: FORE['lead'](t) * .30, trail=lambda t: FORE['trail'](t) * .30); WR = V(.100, .425, -.090); K.pair('wa', 'chest', WR); wing(SM, 'fore', WR, V(.62, .70, -.40), V(.25, -.45, -.85), 'waR', .10); S2 = dict(L=WH * .235, lead=lambda t: HIND['lead'](t) * .30, trail=lambda t: HIND['trail'](t) * .30); K.pair('wb', 'chest', WR + V(.004, -.040, -.050)); wing(S2, 'hind', WR + V(.004, -.040, -.050), V(.80, .16, -.56), V(.10, -.72, -.60), 'wbR', .10)
# ================================================================ fur, long and loose, in bands
KQ = K.dec[0]; LP = [np.vstack([lerp(l[k], l[k + 1], np.linspace(0, 1, 20)[:, None]) for k in range(3)]) for l in LG]; LQ = [cKDTree(q) for q in LP]; BC = dict(fd='#5a7a36', fg='#87a24e', fa='#df9826', fb='#f6c044', fc='#f9e8c0')
def zone(P): A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = (P - K.hc) / H; ld = np.array([z.query(A)[0] for z in LQ]); lj = np.array([z.query(A)[1] for z in LQ]); wh = ld.argmin(0); hd = np.linalg.norm(q / V(1.04, .95, 1.), axis=1) < .222; return np.where((ld.min(0) < .040) & (np.choose(wh, list(lj)) > 7), 3, np.where(hd, 2, 1)), wh, np.choose(wh, list(lj))
def bands(P):
    z, wh, j = zone(P); q = (P - K.hc) / H; x = np.abs(q[:, 0]); w = .016 * (noise3(P, 26., 2) - .5); y = -P[:, 2] + .25 * (P[:, 1] - .26) + w; bd = np.array(['fb', 'fg', 'fc', 'fb', 'fg', 'fc'])[np.searchsorted([-.010, .085, .125, .190, .255], y)]
    v = 5.2 * np.maximum(x - .012, 0) + 5.0 * np.clip(q[:, 1] + .010, 0, 1) + 4.0 * np.clip(.105 - q[:, 2], 0, 1) + 6 * w; return np.where(z == 1, bd, np.where(z == 2, np.array(['fc', 'fb', 'fg'])[np.searchsorted([.30, .66], v)], np.where(j < 24, 'fg', 'fd')))
def fur():
    HT = h(0, -.050, .185); ht = lambda P: np.linalg.norm(P - HT, axis=1) / H; z_ = lambda P: zone(P)[0]
    def keep(P, N):
        z, wh, j = zone(P); q = P - ep; x, y = q @ KQ['u'] / KQ['z'], q @ KQ['v'] / KQ['z']; return ~((z == 2) & (((np.hypot(x / .92, y / 1.02) < 1.) & (P[:, 0] > .04)) | ((np.abs(P[:, 1] - K.my(P)) < .007) & (P[:, 2] - K.hc[2] > .12)))) & ~((z == 3) & (j > 40)) & ~((P[:, 1] < .080) & (z == 1))
    def flow(P, N):
        z, wh, j = zone(P); q = (P - K.hc) / H; f = q - V(0, -.045, .20); f = f / (np.linalg.norm(f, axis=1, keepdims=True) + 1e-9) + V(0, -.20, 0) * smooth(.02, -.10, q[:, 1])[:, None] + V(0, .20, -.2) * smooth(.04, .12, q[:, 1])[:, None]; lg = np.where((j < 20)[:, None], np.array([unit(l[1] - l[0]) for l in LG])[wh], np.array([unit(l[2] - l[1]) for l in LG])[wh]); return np.where((z == 2)[:, None], f, np.where((z == 3)[:, None], lg, V(0, -.45, -1.) * np.ones((len(P), 1))))
    pelt(K, (0, .05, -.42), (.30, .70, .40), keep, flow, lambda P, N: np.where(z_(P) == 2, lerp(.012, .050, smooth(.03, .22, ht(P))), np.where(z_(P) == 3, .026, .066 + .030 * smooth(.270, .330, P[:, 1]) * smooth(-.04, .04, P[:, 2]))), lambda P, N: np.where(z_(P) == 2, lerp(.0072, .0150, smooth(.03, .20, ht(P))), np.where(z_(P) == 3, .0120, .0195)),
         lambda P, N: ['head' if z == 2 else LN[w] + ('aR' if j < 20 else 'bR') if z == 3 else 'tail0' if y < -.19 else 'chest' for z, w, j, y in zip(*zone(P), P[:, 2])], lambda P, N: bands(P), lift=lambda P, N: np.where(z_(P) == 2, .15, .34), width=.125, sway=.14, n0=120000)
fur()
# ================================================================ long fluff at throat and tail
for k, (y, z, As, L, w, nm, li) in enumerate(()):
    for a in As: q, _ = K.hit(V(0, y, z), V(np.sin(D(a)), -.05, np.cos(D(a))), .5); down(q, V(.35 * np.sin(D(a)), -1, .10), L, w, 'chest', li, a > 1, m=9, n=4, name=nm)
for e_l, As in ((40, (0, 60, 120, 180)), (0, (30, 90, 150)), (-35, (60, 120))):
    for a in As: q, _ = K.hit(V(0, .245, -.24), V(np.sin(D(a)) * np.cos(D(e_l)), np.sin(D(e_l)), -np.abs(np.cos(D(a))) * np.cos(D(e_l)) - .2), .4); down(q, V(.3 * np.sin(D(a)), .1, -1), .075, .026, 'tail0', .40, np.sin(D(a)) > .06, m=8, n=4, name='cream')
# ================================================================ a bud of pollen in his breast
SP, SN = K.hit(V(0, .270, .02), V(.10, .0, 1.), .5); SP = SP + SN * .020; bloom(SP, SN + V(0, .10, 0), .040, 'chest', False, 'floret', ((14, 5), (44, 9), (74, 11))); sprite(SP + SN * .034, .085, 'chest', 'light')
# ================================================================ feelers: two short threads with a lit bead, one little blossom beside them
AN = catmull([h(.052, .165, .070), h(.076, .235, .110), h(.108, .285, .118), h(.150, .300, .090)], 20); K.pair('ana', 'head', AN[0]); K.pair('anb', 'ana', AN[10]); u = np.linspace(0, 1, 20); r_ = np.interp(u, [0, 1], [.0068, .0036]); rope(AN[:11], r_[:11], u[:11], 'feel', 'anaR', V(1, 0, 0), 6); rope(AN[9:], r_[9:], u[9:], 'feel', 'anbR', V(1, 0, 0), 6); K.ball(AN[-1], .0135, 'lance', 'anbR')
p, n_ = K.hit(h(0, .03, -.01), V(-.42, .85, .32), .4); bloom(p + n_ * .012, n_ + CAM * .15, .042, 'head', False, 'floretc'); [leaf(p + n_ * .006 + o * .030, unit(n_ + o * .3), o, .036, 'head', False, k, .1) for k, o in enumerate((V(.8, -.1, .5), V(-.7, -.4, .4)))]
# ================================================================ the shield: a clover leaf as big as he is, carried by its stem
SHN = unit(V(-.18, .20, 1.)); SHU = unit(V(-.10, 1, 0) - SHN * (V(-.10, 1, 0) @ SHN)); SHP = V(-.150, .232, .318); leaf(SHP, SHN, SHU, .150, 'bcL', False, 0, .02, m=9)
C = catmull([SHP - SHU * .010 - SHN * .006, SHP - SHU * .060 - SHN * .012, V(-.104, .150, .300), V(-.096, .105, .282)], 14); rope(C, np.linspace(.0062, .0050, 14), np.linspace(0, 1, 14), 'stem', 'bcL', V(1, 0, 0), 6)
# ================================================================ three grains that will be lances one day
for k, (p, r) in enumerate(((V(.350, .520, .140), .0190), (V(-.040, .850, -.040), .0165), (V(-.340, .560, .060), .0180))): B(f'orb{k}', 'root', p); K.ball(p, r, 'lance', f'orb{k}', mirror=False, sq=(1, 1.18, 1)); sprite(p, r * 3.6, f'orb{k}', 'light')
# ================================================================ the mouth
K.pal('tong', ['#2c1a10', '#5a3a1a', '#8a5a22']); K.hard2([h(.0195, -.060, .170), h(.0240, -.077, .184), h(.0215, -.095, .190), h(.0145, -.110, .188)], [.0058, .0056, .0040, .0008], 'tong', 'jaw', n=12, seg=8)
# ================================================================ painting
stretch(G_, 'fairy_03', 'def put(M, name', 'def m_bands(', change=[("z = mix(z, hexc('#eefab8'), np.clip(ch, 0, 1) * .88)", "z = mix(z, hexc('#c4da92'), np.clip(ch, 0, 1) * (.40 + .45 * nz(X * .5 + .5, Y, 16, 16, seed + 5, 3)))"), ('np.clip(ch, 0, 1) * .26 + .05', 'np.clip(ch, 0, 1) * .02 + .05'), ("rough=.25 if mat == 'wingm' else .7", "rough=.25 if mat == 'wingm' else .95")])
def m_bands(A, N, q, P): z = bands(P); ks = ('fd', 'fg', 'fa', 'fb', 'fc'); c = np.array([hexc(BC[k]) for k in ks]); return np.ones(len(A)), c[np.array([ks.index(k) for k in z])], .04
LS = [cKDTree(np.vstack([lerp(l[k], l[k + 1], np.linspace(0, 1, 40)[:, None]) for k in range(3)])) for l in LG]
borrow(G_, 'fairy_03', 'm_legs', 'm_sun', change={'m_legs': [('smooth(.070, .055, d) * smooth(32, 40, j)', 'smooth(.040, .032, d) * smooth(76, 84, j)'), ("'#35401a'", "'#4a4a22'")], 'm_sun': [('smooth(.42, .05, r)', 'smooth(.20, .03, r)')]})
def m_cheek(A, N, q, P): d = np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.112, -.092, .110)) / V(.044, .030, .050), axis=1); return smooth(1.1, .3, d) * .8, '#ffb86a', .08
K.coat('#7ea03a', '#6f9234', '#b4c85e', 'fur', .026, .6, tone=.08, gap=.10, nose=None, mouthc='#a8642a', marks=[m_bands, m_legs, m_sun])
# ================================================================ the pose: chest out, shield up, very serious
K.pose = dict(head=[D(-7), .20, D(7)], anaR=[0, .05, D(-6)], anaL=[.10, 0, D(16)], anbL=[0, 0, D(22)], waR=[0, 0, D(8)], waL=[0, 0, D(-4)], tail0=[D(-5), 0, 0], baL=[D(-4), D(6), 0])
from wonder import wonder
wonder(K, trace='blossoms', power=tuple(SP + SN * .03), reach=.10)
K.save(tris=26000)
