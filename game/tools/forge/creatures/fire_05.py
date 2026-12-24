"""FIRE 5. SALABRASA, the Hearth Guest.
ONE IDEA: it is a fireplace that walks. Belly and throat are clear as dark honey and a fire burns behind them; wherever it lies down, somebody gets warm.
Its story in its body: the winter fire it kept alive while a family slept has never gone out. It carries it on in the ring of its tail, a small sun, and is still looking for the house it belongs to.
Impossible body: you look through the skin of the belly into a hearth. The back is split by a river of lava that runs down into the coil of the tail and burns there, a ring of fire round a small sun.
Animal family: fire salamander and axolotl: low glossy body, broad flat head, feathered gills, soft round toes, lemon spots.
FACE: a guest who has come in out of the dark and does not say so. A salamander's own long flat mouth, shut, with a little hearth light at the hinge; big round eyes, a small fire in each.
HIS RING: the coil of the tail with the lava inside it. MOTIF: the ring that keeps a fire. Big: coil. Medium: spots that rise like small suns. Small: iris.
COLOUR: midnight blue, honey amber, lava orange, lemon.
Power: the sun in the ring of its tail; from there the lemon spots light up one by one and fly in an arch over the back, small round suns, the largest nearest to the ring, while the river on its back stands up in flames, Spot by Spot."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from eyes import alive
from PIL import Image
GLOW = '#ffb03c'; PI = np.pi; X_ = hexc
class Newt(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): f = PAINT.get(p.get('fn')); return f(p, t, x, P, N) if f else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(P, N)
    def _eyes(s, iris, one, S=512, na=22, nb=36):
        """A round dark pupil in an iris of fine lemon rays, and low in the iris the glow of a small hearth."""
        a, b_ = np.meshgrid(np.linspace(0, 2.0, na), np.linspace(0, 2 * PI, nb + 1), indexing='ij'); d = np.stack([np.sin(a) * np.cos(b_), np.sin(a) * np.sin(b_), np.cos(a)], -1).reshape(-1, 3); g = np.array([t for i in range(na - 1) for j in range(nb) for t in ([i * (nb + 1) + j, (i + 1) * (nb + 1) + j, i * (nb + 1) + j + 1], [i * (nb + 1) + j + 1, (i + 1) * (nb + 1) + j, (i + 1) * (nb + 1) + j + 1])]); x_ = unit(np.cross(V(0, 1, 0), GAZE)); r = d @ np.stack([x_, np.cross(GAZE, x_), GAZE], 1).T; k = np.where(d[:, 2] > 0, 1, 2 - np.hypot(d[:, 0], d[:, 1])); uv = np.c_[.5 + d[:, 0] * k * .245, .5 - d[:, 1] * k * .245]
        y, x = np.mgrid[0:S, 0:S] / (S - 1) * 2 - 1; x, y = x / .49, -y / .49; q = np.hypot(x, y); an = np.arctan2(y, x); fib = noise3(np.stack([np.cos(an) * 9, np.sin(an) * 9, q * 1.4], -1).reshape(-1, 3), 1.6, 3).reshape(S, S)
        low = smooth(.35, -.75, y); v_ = np.clip(.30 + .55 * low + .75 * (fib - .5) + .20 * smooth(.75, .45, q), 0, 1); I = ramp(['#7a1c08', '#e2520c', '#ff9a22', '#ffd23c', '#fff2a8'], v_.ravel()).reshape(S, S, 3); I = I * (1 - .55 * smooth(.0, .8, y))[..., None]; I = mix(I, X_('#120a1c'), smooth(.78, .90, q)); pr = .43; pu = smooth(pr + .02, pr - .015, q); ring_ = smooth(.05, .015, np.abs(q - pr - .035)); I = mix(I, X_('#ffe27a'), ring_ * .7)
        c = mix(I, X_('#07060f'), pu); fl = pu * smooth(.10, -.36, y + .10 * np.abs(x) - .10 * np.cos(x * 16) * smooth(.4, .1, np.abs(x))) * smooth(.40, .30, q); c = mix(c, X_('#ff8a22'), fl * .75); c = mix(c, X_('#08070d'), smooth(.89, .94, q)); e_ = I * (.60 * (1 - pu) * smooth(.88, .72, q) * (.25 + .75 * low))[..., None] + X_('#ff7a18') * (fl * .55)[..., None]
        c, e_ = alive(c, e_, x, y, iris=(0, 0, .89), pupil=(.49, .49), top=.80, calm=.6, glow=.60); f8 = lambda z: Image.fromarray((srgb(z.clip(0, 1)) * 255 + .5).astype(np.uint8)); n = len(r); M_ = V(-1, 1, 1); bn = [z[0] for z in s.b.bones]; w = np.zeros((2 * n, len(bn)), np.float32); w[:, bn.index('head')] = 1
        return dict(name='eye', v=np.vstack([r * ER_ + EC, (r * ER_ + EC) * M_]), n=np.vstack([r, r * M_]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + n]), w=w, color=Image.merge('RGBA', (*f8(c).split(), Image.new('L', (S, S), 255))), emit=f8(e_), rough=.55)
K = Newt('fire_05'); b = K.b; B = b.bone; PAINT = {}; K.shade = (.46, .50, .74)
for n in ('flame', 'gill', 'sun', 'ray', 'core', 'scorch'): K.pal(n, ['#2a2627']); K.pals[n]['fn'] = n
# ================= body: low and long, chest and head lifted, the tail stands up behind it in one great ring
H = K.H = .68; HC = K.hc = V(0, .83, 1.02); h = K.h; CC = V(0, .885, -1.50); RC = lambda f: .620 - .285 * smooth(200, 470, f) * 1.0 - .05 * smooth(420, 480, f)      # middle and radius of the coil, f in degrees from the ground up behind the back
coil = lambda f: CC + V(0, -np.cos(np.radians(f)), -np.sin(np.radians(f))) * RC(f)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .34, -.52]); B('spine', 'hips', [0, .36, -.10]); B('chest', 'spine', [0, .40, .30]); B('neck', 'chest', [0, .50, .62]); B('head', 'neck', HC + V(0, -.04, -.17)); B('jaw', 'head', HC + V(0, -.06, .02))
TB = [V(0, .32, -.82), V(0, .27, -1.18), coil(20), coil(75), coil(130), coil(185), coil(240), coil(310), coil(380)]; p_ = 'hips'
for i, q in enumerate(TB): B(f'tail{i}', p_, q); p_ = f'tail{i}'
LINE = catmull([V(0, .345, -.52), V(0, .325, -.82), V(0, .275, -1.18)] + [coil(f) for f in (12, 50, 90, 130, 170, 210, 250, 290, 330, 370, 410, 450)], 74); LN = len(LINE); LR = np.interp(np.linspace(0, 1, LN), [0, .08, .16, .26, .40, .55, .72, .88, 1], [.215, .190, .165, .150, .132, .112, .086, .056, .020]); TBB = np.array(TB)
seg_ = lambda p: 'hips' if p < 3 else f'tail{int(np.argmin([np.linalg.norm(LINE[p] - q) + (9 if LINE[p][2] > q[2] + .05 and i < 2 else 0) for i, q in enumerate(TB)]))}'
SB = []
for i in range(LN - 1):
    j = int(np.searchsorted([np.argmin(np.linalg.norm(LINE - q, axis=1)) for q in TB], i, side='right')) - 1; SB.append('hips' if j < 0 else f'tail{j}'); b.cap(SB[-1], LINE[i], LINE[i + 1], LR[i], LR[i + 1], .06 if i < 14 else .012)
b.ell('hips', [0, .345, -.50], [.235, .200, .34], .10); b.ell('spine', [0, .355, -.06], [.250, .215, .40], .10); b.ell('chest', [0, .395, .36], [.265, .235, .34], .10); b.ell('spine', [0, .270, .10], [.225, .165, .46], .08)      # a full soft belly, that is where the fire lives
NL = catmull([V(0, .40, .42), V(0, .52, .66), V(0, .67, .83), V(0, .78, .93)], 9); NR = [.235, .220, .205, .192, .182, .176, .172, .170, .170]
for i in range(8): b.cap('chest' if i < 2 else 'neck', NL[i], NL[i + 1], NR[i], NR[i + 1], .06)
def leg(n, par, pts, rad, toes, spread, fw):
    P = [V(*q) for q in pts]; K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2]); b.cap(n + 'aR', P[0], P[1], rad[0], rad[1], .07); b.cap(n + 'bR', P[1], P[2], rad[1] * .92, rad[2] * .86, .035); b.ell(n + 'aR', lerp(P[0], P[1], .40) + V(0, .012, 0), [rad[0] * 1.35, rad[0] * 1.12, rad[0] * 1.22], .05); b.ell(n + 'bR', lerp(P[1], P[2], .34), [rad[1] * 1.08, rad[1] * 1.25, rad[1] * 1.12], .04); c_ = V(P[2][0], .052, P[2][2]) + fw * .05; b.ell(n + 'cR', c_, [.082, .050, .082], .035)
    for i in range(toes): a = np.arctan2(fw[0], fw[2]) + (i - (toes - 1) / 2) * spread; d = V(np.sin(a), 0, np.cos(a)); L_ = .185 + .035 * np.sin(PI * (i + .5) / toes); b.cap(n + 'cR', c_ + d * .05, c_ + d * L_, .030, .024, .014); b.ell(n + 'cR', c_ + d * (L_ + .016) - V(0, .014, 0), [.040, .032, .040], .010); TOES.append(c_ + d * (L_ + .016) - V(0, .010, 0))
TOES = []; leg('f', 'chest', [(.17, .38, .42), (.405, .345, .46), (.455, .105, .60)], (.110, .082, .066), 4, .56, unit(V(.35, 0, 1))); leg('b', 'hips', [(.15, .32, -.50), (.400, .330, -.40), (.455, .105, -.52)], (.125, .092, .070), 5, .47, unit(V(.55, 0, 1)))
K.nk = [V(0, .5, .62), HC]; K.nb = K.nk[0]; K.tail = [V(0, .32, -.82), V(0, .27, -1.18)]; e, c = K._e, K._c; K.nz = .43; K.nos = [(.050, .046, .432)]
# ================= head: broad and flat like a river stone, the eyes sit up on the corners
e('head', (0, .015, -.045), (.285, .165, .285), .09); e('head', (0, -.014, .205), (.236, .100, .235), .09); e('head', (.175, -.030, .060), (.130, .110, .220), .07); e('head', (0, .022, .350), (.112, .056, .100), .06); c('head', (0, .120, -.02), (0, .055, .370), .050, .036, .06); c('head', (.120, .120, .262), (.318, .150, -.010), .022, .030, .05); c('head', (0, .11, -.20), (0, .100, .10), .10, .06, .08); e('jaw', (0, -.114, .155), (.212, .054, .250), .045); e('jaw', (0, -.150, -.02), (.190, .080, .200), .08); e('jaw', (0, -.094, .275), (.182, .050, .150), .035)
ER_ = .112 * H; EC = h(.215, .110, .140); ED = unit(V(.66, .16, .74)); GAZE = unit(V(.42, .02, .90)); eu = unit(np.cross(V(0, 1, 0), ED)); ev = np.cross(ED, eu); EM = np.stack([eu, ev, ED], 1); at_ = lambda x, y, z: EC + (eu * x + ev * y + ED * z) * ER_
b.ell('head', EC - ED * .010, V(1.15, 1.12, 1.08) * ER_, .060); b.cut('head', at_(0, -.02, 1.0), V(1.06, .84, 1.02) * ER_, .010, EM); b.ell('head', EC, V(1, 1, 1) * ER_ * .90, .001)
LIDU = catmull([at_(-1.16, -.10, .30), at_(-.80, .50, .72), at_(.0, .80, .82), at_(.82, .46, .70), at_(1.16, -.16, .26)], 27); LIDD = catmull([at_(-1.16, -.10, .30), at_(-.70, -.64, .74), at_(.05, -.82, .74), at_(.76, -.66, .66), at_(1.16, -.16, .26)], 27)
for i in range(26): r9 = lambda k: .0100 * (.55 + .45 * np.sin(PI * k / 26)); b.cap('head', LIDU[i], LIDU[i + 1], r9(i), r9(i + 1), .018); b.cap('head', LIDD[i], LIDD[i + 1], .72 * r9(i), .72 * r9(i + 1), .010)
LX = [0, .06, .12, .18, .23, .270, .36]; LY = [-.066, -.071, -.080, -.084, -.081, -.084, -.094]; lipy = lambda x: PchipInterpolator(LX, LY)(np.clip(np.abs(x), 0, .36))
for x_ in np.linspace(0, .256, 44): b.cut('jaw', h(x_, float(lipy(x_)), .40 - 2.6 * x_ ** 2), V(.012, .0030 * (1 - .75 * (x_ / .262) ** 4), .17) * H, .005 * H, rot(0, 0, np.degrees(np.arctan2(float(lipy(x_ + .01) - lipy(max(0, x_ - .01))), .02 if x_ > .01 else .02))))
b.cut('head', h(*K.nos[0]), V(.011, .008, .015) * H, .005); K.my = lambda P: HC[1] + H * lipy(P[:, 0] / H); K.mz = (.02, .55)
# the centre line of the whole animal from the tip of the tail to the chin, with the side that is belly
CL = np.vstack([LINE[::-1], catmull([V(0, .355, -.30), V(0, .365, 0), V(0, .385, .30), V(0, .44, .52), V(0, .56, .72), V(0, .70, .86), V(0, .80, .95)], 40)]); CR = np.concatenate([LR[::-1], np.interp(np.linspace(0, 1, 40), [0, .3, .55, .8, 1], [.225, .240, .245, .200, .172])]); CT_ = unit3(np.gradient(CL, axis=0)); DN = np.c_[0 * CT_[:, 0], -CT_[:, 2], CT_[:, 1]]; CTREE = cKDTree(CL); CF = np.stack([np.interp(np.linspace(0, len(CL) - 1, 900), np.arange(len(CL)), CL[:, k]) for k in range(3)], 1); FJ = np.linspace(0, len(CL) - 1, 900); FTREE = cKDTree(CF); CS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(CL, axis=0), axis=1))]; NT_ = LN
# the bed of the river: a groove down the back, from the nape into the inner side of the coil
for i in range(8, len(CL) - 6, 1): w = CR[i]; b.cut('spine', CL[i] - DN[i] * w * 1.04, [.030 + .16 * w, .24 * w, .05], .022, np.stack([V(1, 0, 0), -DN[i], CT_[i]], 1)) if i > 14 else None
K.nline = NL; K.bline = catmull([V(0, .4, .5), V(0, .36, 0), V(0, .32, -.7)], 40); K.freeze(); K.dec = [dict(o=EC, d=ED, u=eu, v=ev, z=ER_, shape=np.array([(np.cos(a), np.sin(a)) for a in np.linspace(0, 2 * PI, 24, endpoint=False)]), paint=None, bone='head')]
bone_at = lambda i: SB[max(0, min(len(SB) - 1, LN - 1 - i))] if i < LN else 'spine' if CL[i][2] < .15 else 'chest' if CL[i][2] < .55 else 'neck'
# ================= fire: soft tongues with a hot root
RG = np.random.default_rng(8)
def tongue(p, d, L_, w, bone, side=(0, 0, 1), sway=.18, mirror=False, pal='flame', flat=.42, n=11, seg=7):
    d = unit(d); s_ = unit(V(*side) - d * np.dot(V(*side), d)); K.hard2([p - d * L_ * .10, p + d * L_ * .18 + s_ * L_ * sway * .55, p + d * L_ * .48 + s_ * L_ * sway * .35, p + d * L_ * .76 - s_ * L_ * sway * .55, p + d * L_ - s_ * L_ * sway * 1.0], np.array([.62, 1., .74, .34, .02]) * w, pal, bone, mirror, flat=flat, n=n, seg=seg, up=tuple(s_))
# the river stands up: a low crest of flames along the back, inside the coil it points to the log
i = 16; k9 = 0
while i < len(CL) - 5:
    w = CR[i]; inn = i < LN - 14; d = -DN[i] * 1. - CT_[i] * (.75 if not inn else .55); L_ = (.95 * w + .045) * (1.0 + .45 * np.sin(k9 * 2.1)) * (.85 if i > LN + 28 else 1.); tongue(CL[i] - DN[i] * w * .86 + V(.018 * (-1) ** k9 * (w > .1), 0, 0), d, L_ * (1.2 if inn else 1.25), .30 * w + .012, bone_at(i), CT_[i], .20 * (-1) ** k9 + .08, flat=.55); k9 += 1; i += 2 if w > .1 else 3
# ================= the sun in the middle of the ring, and the fire round it
LC = CC + V(0, -.02, .0); B('orbL', 'tail4', LC); B('veilF', 'tail4', LC)
for a, L_, w, lean in ((-.9, .34, .050, -.5), (-.35, .56, .066, -.18), (.15, .74, .078, .05), (.6, .50, .060, .28), (1.0, .32, .046, .55)): tongue(LC + V(0, .05, a * .07), V(0, 1, -lean * .8), L_, w, 'veilF', (0, 0, 1), .16 * (1 if a > 0 else -1), flat=.8, n=14, seg=9)
for x0, z0, L_, w, sg in ((.10, -.14, .96, .046, 1), (.12, .13, .74, .040, -1)):      # flames that climb out past the ring on both sides
    for m_ in (-1, 1): p = LC + V(x0 * m_ * .8, .06, z0 * .6); K.hard2([p, p + V(.10 * m_, .22 * L_, .05 * sg), p + V(.15 * m_, .50 * L_, -.03 * sg), p + V(.09 * m_, .78 * L_, -.10 * sg), p + V(.12 * m_, L_, -.02 * sg)], np.array([.35, 1., .80, .42, .02]) * w, 'flame', 'veilF', False, flat=.6, n=15, seg=8, up=(0, 0, 1))
# ================= gills: three burning feathers on each side of the head
for k9, (p0, d0, L_, up_) in enumerate((((.255, .100, -.190), (.62, .80, -.42), .78, .16), ((.285, .020, -.170), (1.0, .34, -.40), .72, .20), ((.265, -.070, -.130), (.95, -.18, -.42), .52, .20))):
    bn = f'gill{k9}'; K.pair(bn, 'head', h(*p0)); d0 = unit(V(*d0)); P = [V(*p0) - d0 * .05, V(*p0) + d0 * L_ * .33 + V(0, .00, -.02), V(*p0) + d0 * L_ * .68 + V(0, up_ * .40, -.07), V(*p0) + d0 * L_ + V(-.02, up_ * 1.25, -.14)]; Q = catmull([h(*q) for q in P], 26); K.hard2([h(*q) for q in P], np.array([.046, .030, .020, .004]) * H, 'gill', bn + 'R', True, n=16, seg=9); T = unit3(np.gradient(Q, axis=0)); nn = unit(np.cross(T[12], V(0, .2, 1.)))
    for j in range(1, 26, 2):
        u = j / 25; l9 = H * .46 * (.62 + .38 * np.sin(PI * min(1, .15 + .85 * u))) * (L_ / .75) * RG.uniform(.80, 1.15)
        for sg in (-1, 1): s9 = unit(np.cross(V(0, 0, 1.), T[j])); d = unit(T[j] + s9 * sg * lerp(.62, .30, u) + V(0, .14, -.08 * sg)); tongue(Q[j] - T[j] * .02, d, l9, .044 * H * (1.15 - .45 * u), bn + 'R', s9 * sg, RG.uniform(-.16, -.06), True, 'gill', .42, 10, 6)
    tongue(Q[24], T[24] + V(0, .3, 0), H * .30, .030 * H, bn + 'R', V(0, 0, 1), .14, True, 'gill', .5, 9, 6)
# ================= the spots: they lift off one after the other, small at the tail, a sun at the nose
def ball(c_, r, pal, bone, n9, sq=.62, n=8, m=14):
    a, b_ = np.linspace(-PI / 2, PI / 2, n), np.arange(m) / m * 2 * PI; v = np.stack([np.outer(np.cos(a), np.cos(b_)), np.outer(np.cos(a), np.sin(b_)), np.outer(np.sin(a), np.ones(m)) * sq], 2)[1:-1].reshape(-1, 3); v = np.vstack([v, [0, 0, -sq], [0, 0, sq]]); t9 = np.clip(np.hypot(v[:, 0], v[:, 1]), 0, 1) * .99; q = n - 2; f = [x for i in range(q - 1) for j in range(m) for k in [(j + 1) % m] for x in ([i * m + j, i * m + k, (i + 1) * m + j], [i * m + k, (i + 1) * m + k, (i + 1) * m + j])] + [[q * m, (j + 1) % m, j] for j in range(m)] + [[q * m + 1, (q - 1) * m + j, (q - 1) * m + (j + 1) % m] for j in range(m)]; f = np.array(f); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = np.where(((g * v[f].mean(1)).sum(1) > 0)[:, None], f, f[:, ::-1]); K.parts.append(((v @ align(n9).T * r + c_, f, np.c_[t9 + 2 * K.T(pal), 0 * t9]), 8, bone, False))
ball(LC, .135, 'core', 'orbL', V(0, .3, 1), .98, 14, 22); SUNS = []
def blaze(c_, r, bone, seed, n=22, m=34):
    """A small round sun: a smooth ball whose rim burns unevenly, a few broad low flames and many small ones, no tail."""
    g = np.random.default_rng(seed); a, b_ = np.linspace(-PI / 2, PI / 2, n)[1:-1], np.arange(m) / m * 2 * PI; v = np.vstack([np.stack([np.outer(np.cos(a), np.cos(b_)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(b_))], 2).reshape(-1, 3), [0, -1., 0], [0, 1., 0]]); e = np.zeros(len(v))
    for k in range(15): d = unit(g.normal(size=3) + V(0, .35, 0)); w = g.uniform(.10, .30); q = np.arccos(np.clip(v @ d, -1, 1)); e = np.maximum(e, g.uniform(.14, .30 + .9 * w) * np.exp(-(q / w) ** 1.5))
    e = e + .07 * (noise3(v + seed, 3.4, 3) - .4); lick = unit(g.normal(size=3)) * .22; o = v * (1 + e)[:, None] + lick * (np.clip(e, 0, 1) ** 1.6)[:, None] + V(0, .20, 0) * (np.clip(e, 0, 1) ** 1.4)[:, None]; q = n - 2
    f = np.array([x for i in range(q - 1) for j in range(m) for k in [(j + 1) % m] for x in ([i * m + j, i * m + k, (i + 1) * m + j], [i * m + k, (i + 1) * m + k, (i + 1) * m + j])] + [[q * m, (j + 1) % m, j] for j in range(m)] + [[q * m + 1, (q - 1) * m + j, (q - 1) * m + (j + 1) % m] for j in range(m)]); G = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = np.where(((G * v[f].mean(1)).sum(1) > 0)[:, None], f, f[:, ::-1]); K.parts.append(((o * r + c_, f, np.c_[np.clip(e / .42, 0, 1) * .99 + 2 * K.T('sun'), 0 * e]), 8, bone, False))
def sun(p0, c_, r, bone, name):
    B(name, bone, c_); SUNS.append(c_); g = np.random.default_rng(int(r * 1e4)); blaze(c_, r, name, int(r * 1e4)); a0 = g.uniform(0, 6)
    for k in range(3): a = a0 + k * 2.1 + g.uniform(-.5, .5); ball(c_ + (V(np.cos(a) * .6, .55 * np.sin(a) + .35, np.sin(a * 1.0 + .7))) * r * g.uniform(1.75, 2.35), r * g.uniform(.09, .19), 'sun', name, V(0, 0, 1), .96, 6, 8)
for k, (i, r) in enumerate(((LN - 34, .088), (LN - 16, .073), (LN - 4, .062), (LN + 6, .049), (LN + 14, .042), (LN + 22, .034), (LN + 29, .029))):
    s9 = k / 7; c9 = V(.24 + .05 * np.sin(k * 2.2), 1.30 + .30 * np.sin(PI * (.12 + .70 * s9)), lerp(-1.02, .78, s9)); d9 = V(1, 0, 0) * np.cos(1.0) - DN[i] * np.sin(1.0); p, n9 = K.hit(CL[i], d9, CR[i] * 2.4); sun(p, c9, r, bone_at(i), f'orb{k}')
p, n9 = K.hit(h(0, 0, .02), V(0, 1, 0), .3); FH = p; sun(p, p + V(.03, .46, .06), .038, 'head', 'orb7')
# ================= the ground answers
B('perch', 'root', [0, 0, 0])
GC, GR = V(0, 0, -.10), (1.12, 1.72)
# ================= colours
def p_flame(p, t, x, P, N): n = noise3(P * V(1, .5, 1), 16., 3); q = np.clip(t * 1.05 + .30 * (n - .5), 0, 1); c = ramp(['#ffcc50', '#ff9c22', '#ff6410', '#dc340a', '#8a160a'], q); return c, -.002 * n, np.full(len(t), .5), c * lerp(.62, .50, t)[:, None]
def p_gill(p, t, x, P, N): n = noise3(P, 22., 3); q = np.clip(t * 1.0 + .22 * (n - .5), 0, 1); c = ramp(['#7a1420', '#c62a14', '#f8600f', '#ffa42a', '#ffe27a'], q); return c, -.002 * n, np.full(len(t), .45), c * lerp(.22, .62, smooth(.1, .8, t))[:, None]
def p_sun(p, t, x, P, N): n = noise3(P, 30., 3); c = ramp(['#ffe27a', '#ffc23a', '#ff8e18', '#f2540c', '#a8240a'], np.clip(.10 + t * 1.05 + .95 * (n - .5), 0, 1)); return c, 0 * t, np.full(len(t), .6), c * lerp(.50, .42, t)[:, None]
def p_ray(p, t, x, P, N): c = ramp(['#ffd848', '#ffb02c', '#ff7a14', '#ff9a24'], t); return c, 0 * t, np.full(len(t), .4), c * .65
def p_core(p, t, x, P, N): _, i, e_ = cracks(P, .085, 4, .5, .04); n = noise3(P, 24., 3); v = np.clip(.15 + .85 * smooth(.02, .30, e_) * (.6 + .8 * (n - .1)), 0, 1); c = ramp(['#fff6c8', '#ffd850', '#ff9a1c', '#e8480c'], v); return c, -.004 * smooth(.12, 0, e_), np.full(len(t), .5), c * .85
def p_scorch(p, t, x, P, N):
    l, i, e = cracks(P * V(1, 0, 1), .27, 6, .6, .05); n1, n2 = noise3(P, 7., 3) - .5, noise3(P, 40., 3) - .5; c = ramp(['#0c0c12', '#15151e', '#23232e', '#3a3a48'], np.clip(.40 + .55 * (i - .5) + .5 * n1 + .5 * n2, 0, 1)); h_ = smooth(1.02, .55, t + .35 * n1); w_ = lerp(.008, .044, h_); hot = smooth(w_, w_ * .3, e) * smooth(.02, .2, h_); ha = smooth(w_ * 4.5, w_, e) * h_; hc_ = ramp(['#8a1a06', '#ff5a10', '#ffb840'], h_); c = mix(mix(c, X_('#7a2408'), ha * .8), hc_, hot)
    be = np.exp(-(P[:, 0] / .30) ** 2 - ((P[:, 2] - .15) / .55) ** 2); c = mix(c, X_('#c8641a'), be * .55); return c, -.009 * smooth(.09, .0, e) + .004 * n2, np.full(len(t), .8), X_('#ff4a10') * (ha * .35)[:, None] + hc_ * (hot * .95)[:, None] + X_('#ff8a20') * (be * .30)[:, None]
PAINT.update(flame=p_flame, gill=p_gill, sun=p_sun, ray=p_ray, core=p_core, scorch=p_scorch)
SPOT = []                                                        # places on the flank where spots sit: two loose rows from the tail to the cheek
for k, i in enumerate(list(range(20, LN - 8, 7)) + list(range(LN - 6, len(CL) - 5, 5))): SPOT.append((i, .30 + .22 * (-1) ** k + .06 * np.sin(k * 2.3), .85 + .30 * np.cos(k * 1.7)))
SPP = []
for i, a, s9 in SPOT: d9 = V(1, 0, 0) * np.cos(a) - DN[i] * np.sin(a); p, n9 = K.hit(CL[i], d9, CR[i] * 2.4); SPP.append((p, s9 * (.030 + .13 * CR[i])))
SPQ = np.array([q[0] for q in SPP]); SPR = np.array([q[1] for q in SPP])
FA9 = np.random.default_rng(12); FRP, FRR = [], []
for k in range(120): i = FA9.integers(24, len(CL) - 3); a = FA9.uniform(-.1, 1.25); d9 = V(1, 0, 0) * np.cos(a) - DN[i] * np.sin(a); p, n9 = K.hit(CL[i], d9, CR[i] * 2.4); FRP.append(p); FRR.append(FA9.uniform(.0045, .0105))
for x9, y9, z9, r9 in ((.105, .30, -.17, .017), (.075, .30, -.06, .012), (.085, .30, .035, .009), (.070, .30, .12, .008), (.055, .30, .19, .007), (.035, .30, .255, .006), (.17, .30, -.12, .008), (.19, -.02, .33, .007), (.225, .01, .28, .010), (.17, .03, .33, .006), (.12, .30, .20, .006)):
    p, n9 = K.hit(h(x9, 0, z9), V(0, 1, 0), .3); FRP.append(p if y9 > .1 else h(x9, y9, z9)); FRR.append(r9 * 1.25)
FRT, FRR = cKDTree(np.array(FRP)), np.array(FRR)
def belly(P, N):
    """0 blue skin, 1 clear honey. The border licks up the flanks like slow flames."""
    d, k = FTREE.query(P); q = P - CF[k]; u = FJ[k]; j = np.round(u).astype(int); r = np.interp(u, np.arange(len(CR)), CR); D_ = np.stack([np.interp(u, np.arange(len(CR)), DN[:, m]) for m in range(3)], 1); dn = (q * D_).sum(1) / r; s_ = np.interp(u, np.arange(len(CR)), CS); wv = np.abs(((s_ * 5.2 + .10 * np.sin(s_ * 9)) % 1) - .5) * 2; wv2 = np.abs(((s_ * 11.7 + .3) % 1) - .5) * 2; tn = smooth(CS[LN - 12], CS[LN - 40], s_); th = lerp(.02, .52, tn); return dn - th - .75 * smooth(.17, .30, np.abs(P[:, 0])) + .34 * wv ** 1.7 * (1 - .4 * tn) + .12 * wv2 ** 2, j, dn, s_, tn
def hearth(P, N):
    q = K.hp(P); m, j, dn, s_, tn = belly(P, N); sp = smooth(.07, -.02, q[:, 2] - .03) ; lim = smooth(.345, .245, np.abs(P[:, 0])) ; legs = np.minimum(cKDTree(np.vstack([catmull([V(.27, .36, .44), V(.405, .345, .46), V(.455, .10, .60)], 20), catmull([V(.26, .33, -.46), V(.40, .33, -.40), V(.455, .10, -.52)], 20)])).query(np.c_[np.abs(P[:, 0]), P[:, 1:]])[0] / .115, 1.5); lg = smooth(.95, 1.45, legs); ny_ = noise3(P, 14., 2) - .5; hd = 1 - smooth(-.235, -.165, q[:, 1] + .05 * ny_ + .55 * np.maximum(0, -.02 - q[:, 2])) * smooth(-.46, -.30, q[:, 2]); return smooth(-.03, .05, m) * lg * hd * lim, j, dn, s_, tn
def bars(s_, dn): return smooth(.42, .28, np.abs(((s_ * 5.6) % 1) - .5) * 2 + .10 * dn)      # the ribs stand before the fire like the bars of a grate
def coal(P, k, cell, c, hm, ro, em):
    """Dark crust over orange: the toes that stood in the embers."""
    _, i, e = cracks(P, cell, 9, .45, .05); w = .11 + .10 * noise3(P, .45 / cell, 2); hot = smooth(w, w * .35, e); ha = smooth(w * 3.2, w, e); cr = ramp(['#0e0b0d', '#1c1416', '#30211f'], np.clip(.2 + .7 * i, 0, 1)); hc = ramp(['#c8340a', '#ff7a18', '#ffc04a'], np.clip(hot + .5 * (i - .5), 0, 1)); q = mix(mix(cr, X_('#5a1a0a'), ha * .8), hc, hot); e9 = X_('#ff4a10') * (ha * .22)[:, None] + hc * (hot * .80)[:, None]
    return mix(c, q, k), hm * (1 - k) - .0035 * hot * k, lerp(ro, .85, k), em * (1 - k)[:, None] + e9 * k[:, None]
def paint(P, N):
    """Midnight blue, wet and smooth. The skin gets warm along the river; the belly is honey with a fire behind it."""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; n1, n2, n3 = noise3(P, 4., 3) - .5, noise3(P, 26., 3) - .5, noise3(P, 80., 2) - .5; c = ramp(['#080b26', '#101a4a', '#1c2f7a', '#3a55b8'], np.clip(.40 + .34 * N[:, 1] + .70 * n1 + .16 * n2, 0, 1)); c = mix(c, X_('#4a2a80'), smooth(.0, .30, noise3(P + 9, 3.2, 3) - .5) * .55); gr = noise3(P, 170., 2) - .5; up9 = smooth(.15, .95, N[:, 1]); c = mix(c, X_('#5b3fb0'), up9 * smooth(-.28, .22, noise3(P + 3, 6.5, 3) - .5) * .42); c = c * (1 + .34 * gr + .16 * n3)[:, None]; hm = .0010 * n2 + .0009 * n3 + .0012 * gr; ro = np.clip(.27 + .26 * gr + .10 * n1, .14, .5); em = np.zeros((len(P), 3))
    # the hearth behind the belly
    bl, j, dn, s_, tn = hearth(P, N); ba = bars(s_, dn) * (1 - tn) * smooth(CS[LN - 6], CS[LN + 2], s_) * smooth(.95, .72, dn); hb = np.exp(-((s_ - CS[LN + 15]) / .62) ** 2); fl = np.where(tn > .02, noise3(np.c_[s_ * 1.2, dn * .8, 0 * s_ + 3], 3.2, 3), noise3(P * V(2.4, .75, 2.4) + V(0, 0, 3), 5.5, 3)); fl = lerp(noise3(P * V(2.4, .75, 2.4) + V(0, 0, 3), 5.5, 3), noise3(np.c_[s_ * 1.4, dn * .55, 0 * s_ + 3], 3.4, 3), tn); hot = np.clip(.26 + .44 * hb + .80 * (fl - .5) + .16 * dn, 0, 1); hc_ = ramp(['#2c0a04', '#6e2206', '#c25a0c', '#f59220', '#ffcf62'], hot); rim_ = bl * (1 - smooth(.0, .16, belly(P, N)[0])); c = mix(c, hc_, bl); em = em + hc_ * (bl * lerp(.46, .34, tn))[:, None]; c = mix(c, X_('#ffd46a'), rim_ * .55); em = em + X_('#ffa42e') * (rim_ * .25)[:, None]; ba = ba * bl; c = mix(c, ramp(['#141035', '#2c1c4a'], np.clip(.5 + n2, 0, 1)), ba * .92); em = em * (1 - .93 * ba)[:, None]; hm = hm + .004 * ba; ro = lerp(ro, .14, bl)
    # the river
    up = -dn; wd = np.abs(P[:, 0]) / (.030 + .16 * CR[j]); on = smooth(.55, .80, up) * (j > 14) * (j < len(CL) - 5); ri = smooth(1.02, .80, wd + .18 * n2) * on; ne = smooth(2.6, 1.0, wd) * on; m9 = noise3(P * V(1, 1, 1), 15., 3); lv = ramp(['#ffe070', '#ffb02c', '#ff6a10', '#c42a08'], np.clip(wd * .7 + 1.1 * (m9 - .5) + .1, 0, 1)); c = mix(c, X_('#4a1430'), ne * .55 * (1 - bl)); em = em + X_('#c8300c') * (ne * (1 - ri) * .20)[:, None]; bk = ne * (1 - ri) * smooth(1.5, 1.15, wd); c = mix(c, X_('#0a0a16'), bk * .8); c = mix(c, lv, ri); em = mix(em, lv * .85, ri)
    # its spring: a drop of lava between the eyes, and a thin bright thread to the nape
    dz = .035; wz = np.interp(z, [-.42, -.12, -.02, .06, .13, .185, .20], [.034, .016, .022, .046, .038, .010, 0]); sp_ = smooth(1.0, .72, x / np.maximum(wz, 1e-3)) * (z > -.45) * (z < .20) * (N[:, 1] > .05) * (y > .02); sn = smooth(2.0, 1.0, x / np.maximum(wz, 1e-3)) * (z > -.45) * (z < .215) * (N[:, 1] > .05) * (y > .02); c = mix(c, X_('#4a1430'), sn * .7 * (1 - ri)); c = mix(c, lv, sp_); em = mix(em, lv * .80, sp_); hm = hm - .003 * sp_; ri = np.maximum(ri, sn)
    # lemon spots, wet and bright, with a thin dark seat
    ds, k = cKDTree(SPQ).query(A); u = ds / SPR[k] + .22 * n1; so = smooth(1.02, .90, u) * (1 - ri) * (1 - bl); se = smooth(1.30, 1.05, u) * (1 - so) * (1 - bl) * (1 - ri); lit = np.clip(1.15 - .6 * u, 0, 1); c = mix(c, X_('#070920'), se * .75); sc_ = ramp(['#ff9e18', '#ffcf30', '#fff08a'], lit); c = mix(c, sc_, so); em = em + sc_ * (so * .62)[:, None]; hm = hm + .0045 * smooth(1.05, .7, u) * so
    # small freckles, on the crown of the head a little sky of them
    dy = np.abs(y - lipy(x))
    df, kf = FRT.query(A); fr = smooth(1.05, .80, df / FRR[kf]) * (1 - so) * (1 - se) * (1 - bl) * (1 - ri) * smooth(.045, .075, dy); c = mix(c, X_('#ffcf4a'), fr * .85); em = em + X_('#ffb428') * (fr * .55)[:, None]
    # face: soft violet muzzle, the light of the hearth leaks out at the hinge of the jaw
    fa = smooth(-.05, .14, z) * (np.linalg.norm(P - HC, axis=1) < .45); mu = fa * smooth(.05, .30, z) * smooth(.13, -.02, y); c = mix(c, X_('#3c3a86'), mu * .55 * (1 - so)); dy = np.abs(y - lipy(x)); li = smooth(.0080, .0030, dy) * fa * (x < .272) * (N[:, 2] > -.6); lp = smooth(.055, .016, dy) * (1 - li) * fa * (x < .30); hg = smooth(.17, .255, x); ro = lerp(ro, .82, smooth(.10, .05, dy) * fa * (x < .34)); hm = hm * (1 - .6 * lp); c = mix(c, X_('#0a0716'), li); c = mix(c, X_('#8a3a18'), li * hg * .4); hm = hm - .004 * li      # light only at the hinge of the jaw
    ch = fa * smooth(-.09, -.16, y); c = mix(c, X_('#e8862a'), ch * .34 * (1 - li)); em = em + X_('#ff8a1e') * (ch * .08)[:, None]; no = np.linalg.norm(np.c_[x, y, z] - np.array(K.nos[0]), axis=1); c = mix(c, X_('#070716'), smooth(.020, .012, no))
    # lids: dark and wet like the skin, the fire of the eye only touches the inner edge
    dl = np.minimum(cKDTree(catmull(LIDU, 60)).query(A)[0] - .010, cKDTree(catmull(LIDD, 60)).query(A)[0] - .007); rm = smooth(.009, .003, dl); c = mix(c, mix(X_('#0e1030'), X_('#2a3a86'), smooth(-.5, .8, N[:, 1])), rm * .9); ed_ = smooth(1.10, 1.04, np.linalg.norm(A - EC, axis=1) / ER_); c = mix(c, X_('#2a0f14'), ed_ * .9); em = em + X_('#ff7a18') * (ed_ * .06)[:, None]; so_ = smooth(1.05, .99, np.linalg.norm(A - EC, axis=1) / ER_); c = mix(c, X_('#05050e'), so_)
    # toe pads
    tp = smooth(.046, .034, cKDTree(np.array(TOES)).query(A)[0]) * smooth(.75, .1, N[:, 1]); c, hm, ro, em = coal(P, tp, .030, c, hm, ro, em); return c, hm, ro, em
K.coat('#131b48', '#131b48', '#131b48')
K.pose = dict(hips=[0, -.10, 0], spine=[0, .14, 0], chest=[-.05, .16, 0], neck=[-.02, .10, 0], head=[.05, .14, .05], faR=[0, .10, .0], tail0=[0, -.24, 0], tail1=[0, -.30, 0], tail2=[0, -.30, 0])
def ground_card(bn, bi, one, S=640, m=9):
    """The ground answers: a flat card with a soft edge, so it lies in the floor instead of on it. Picture only: the game hides the bone perch."""
    x, z = np.meshgrid(np.linspace(-1, 1, S), np.linspace(-1, 1, S)); P = np.stack([GC[0] + x * GR[0], 0 * x, GC[2] + z * GR[1]], -1).reshape(-1, 3); r = np.hypot(x, z).ravel(); n = noise3(P, 3.0, 4) - .5; c, _, _, e = p_scorch(None, np.clip(r * 1.05, 0, 1), 0 * r, P, P); a = smooth(.96, .42, r + .55 * n) * .94; g = np.linspace(-1, 1, m); gx, gz = np.meshgrid(g, g); v = np.stack([GC[0] + gx * GR[0], 0 * gx + .004, GC[2] + gz * GR[1]], -1).reshape(-1, 3)
    f = np.array([t for i in range(m - 1) for j in range(m - 1) for o in [i * m + j] for t in ([o, o + m, o + 1], [o + 1, o + m, o + m + 1])]); uv = np.stack([(gx + 1) / 2, (gz + 1) / 2], -1).reshape(-1, 2); q = lambda z_: (np.clip(z_, 0, 1).reshape(S, S, -1) * 255 + .5).astype(np.uint8); return dict(name='steam_ground', v=v, n=np.tile(V(0, 1, 0), (len(v), 1)), uv=uv, f=f, w=one(len(v), 'perch'), color=Image.fromarray(q(np.c_[srgb(c), a]), 'RGBA'), emit=Image.fromarray(q(srgb(e * a[:, None]))), rough=.9, double=False)
import kit as kit_, struct, json; K.extra = [ground_card] if os.environ.get('FLOOR') else []; _wg = kit_.write_glb
def write_glb(path, bones, parts, *a, **k):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one) for g in K.extra], *a, **k); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'][:5] == 'steam': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit_.write_glb = write_glb
from wonder import wonder
def win(A, N, q, P): bl, j, dn, s_, tn = hearth(P, N); ba = bars(s_, dn) * smooth(.95, .72, dn) * smooth(CS[LN - 6], CS[LN + 2], s_); return bl * (1 - smooth(.15, .6, tn)) * (1 - ba) * smooth(.02, .10, belly(P, N)[0]), 0, 0
wonder(K, sky='embers', window=[win], colors=['#4a1404', '#f07c14', '#ffe08a'], heart=(0, .30, .22), into='embers', shed=[('gill', .7)], flow=[('gill', .3), ('flame', .3)], trace='light', power=tuple(SUNS[0]), reach=.26)
K.alive = .12; K.save(tris=52000)
