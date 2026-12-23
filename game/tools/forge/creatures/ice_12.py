"""ICE 12. CLIORIEL, the Lantern Heart.
ONE IDEA: one drop of living glass with a lamp for a heart. A small head that looks out of it with two dark points, clear as water round the heart, violet where it runs out into the tail.
CANNOT BE: you look right through its body, and the only thing in there is a heart that glows.
Power: the coral heart, its light runs through the glass and up into six arms that sleep folded inside the head, Sudden Arms and Light Under the Ice.
ANIMAL: sea angel (Clione). Two broad rowing wings, a clear pointed body, two small feelers, six hidden arms.
ITS RING: a fine ring of frost grown at the collar.
MOTIF: the drop (body, heart, eyes, wings). FLOW: from the heart outward.
COLOUR: crystal aqua and white, violet at the edges, and one strong coral.
DIFFERS: the smallest of the class; the only clear one; one single form without neck or waist; tiny dark eyes in a small head, no mouth, no claws, no fur."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_12'); S = K.film; b = K.b; B = b.bone; tn = K.tint; K.alive = .02; K.shade = (.74, .74, .95)
tn('heart', ['#f0203c', '#fb3a40', '#ff5a48', '#ffb48c'], glow=.70, rough=.5); tn('arm', ['#ffd9d0', '#ffa294', '#ff8574'], glow=.08, rough=.6); tn('feel', ['#eefaff', '#cfe6fb', '#a58cf0', '#ff7f72'], glow=(.02, .35)); tn('frost', ['#a9b8f8', '#e6f4ff', '#ffffff'], glow=(.05, .30)); tn('lid', ['#8a9be6', '#cfe2fb', '#e9f6ff', '#f2faff'])
L = line([(0, 2.020, -.060), (0, 1.840, -.005), (0, 1.620, .030), (0, 1.400, .040), (0, 1.170, .030), (.015, .940, .000), (.075, .720, -.030), (.170, .520, -.050), (.290, .370, -.030), (.430, .315, .020), (.545, .385, .070), (.560, .500, .080), (.480, .545, .070)], 121); tq = np.linspace(0, 1, 121)
MR = pch([0, .014, .042, .080, .120, .170, .240, .320, .400, .490, .590, .690, .800, .910, 1], [.004, .084, .150, .176, .176, .196, .254, .306, .300, .240, .160, .098, .056, .028, .003])(tq)
H = .80; hc = V(0, 1.820, .000); K.H, K.hc, K.S, K.L = H, hc, 1.2, .3; h = K.h; HC = V(0, 1.215, .034); K.nk = [L[40], hc]; K.nb = L[40]; K.tail = [L[60], L[80]]
B('root', None, [0, 0, 0]); B('chest', 'root', HC); B('neck', 'chest', L[34]); B('head', 'neck', L[18]); B('jaw', 'head', h(0, -.08, .06)); B('heart', 'chest', HC); TB = [f'tail{i}' for i in range(6)]; TJ = [62, 72, 82, 92, 102, 111]
for i, j in enumerate(TJ): B(TB[i], TB[i - 1] if i else 'chest', L[j])
# ================================================================ the milky core of the drop: it carries the face and ends in a point above the heart
CR = MR - .012; CR = np.where(tq > .075, CR * np.clip(1 - (np.clip(tq - .075, 0, 1) / .100) ** 1.8, .02, 1), CR)
for j in range(2, 20, 2): b.cap('head' if j < 30 else 'neck', L[j], L[j + 2], float(max(CR[j], .006)), float(max(CR[j + 2], .006)), .03)
LID = [(-1.0, -.16), (-.82, .30), (-.40, .64), (.14, .74), (.66, .58), (1.02, .20), (.98, -.28), (.62, -.70), (.06, -.88), (-.52, -.74), (-.90, -.46)]
def deep(x, y):
    """One dark point of polar water; at its foot lies the light of its own heart."""
    dx, dy = x, y; r = np.hypot(dx, dy) / .98; c = R3(['#070a22', '#0b1236', '#18256e', '#4a4fc4', '#ff7f6e'], np.clip(.42 * r * r + .75 * smooth(.05, -1., dy) * smooth(.35, .95, r), 0, 1)); e_ = c * (.35 * smooth(-.1, -.95, dy) * smooth(.45, .9, r))[..., None]
    return alive(c, e_, x, y, iris=(.0, .0, .98), pupil=(.66, .66), calm=.3, shadow=.3, top=.95, light=(-.30, .32))
LID = [(np.cos(q) * 1.0, np.sin(q) * 1.0) for q in np.linspace(PI, -PI, 13)[:-1]]
K.eyeball((.108, .006, .160), (.56, .02, .83), 0, .0680, 1.06, LID, sink=-.022, hollow=(.9, .9, .05), lift=.05, rim=(.0035, .0035), paint=deep); K.freeze()
# ================================================================ the heart, a drop of its own with two chambers
Beast.ball(K, HC, .150, 'heart', 'heart', mirror=False); (v, f, sx), *w_ = K.parts[-1]; q = (v - HC) / .150; w = smooth(-1., .4, q[:, 1]); q = np.stack([q[:, 0] * (.30 + .66 * w), q[:, 1] * 1.25 + .55 * np.abs(q[:, 0]) ** 1.3 * w - .20, q[:, 2] * (.35 + .45 * w)], 1); K.parts[-1] = ((HC + q * .150, f, sx), *w_)
for i, (x0, z0) in enumerate(((.030, .060), (.075, .010), (.040, -.060))):      # six arms sleep folded under the head, seen through the ice
    C = line([L[33] + V(x0 * .3, 0, z0 * .3), L[29] + V(x0 * 1.1, 0, z0), L[24] + V(x0 * 1.35, 0, z0 * 1.4), L[20] + V(x0 * .9, .0, z0 * .9)], 14); K.rope(C, [.003, .016, .020, .014, .008], 'arm', 'neck', seg=8, mirror=True)
# ================================================================ glass: one skin from crown to tail
def glass(t, x):
    a = np.abs(x); th = nz(t, np.cos(x * PI), 2.4, 1.2, 3, 3) - .5; c = R3(['#f4fdff', '#eefaff', '#d6f1fd', '#bfe6fb', '#a9c4fa', '#9f8cf2', '#8468e6', '#b9a2ff'], np.clip(t * 1.05 + .10 * th, 0, 1)); hp = np.exp(-((t - .370) / .125) ** 2); c = mix(c, hexc('#ff7566'), .60 * hp); fr = np.abs(nz(t, np.cos(x * PI) + .3 * np.sin(x * PI), 9, 5, 21, 4) - .5) * 2; fern = smooth(.09, .0, fr) * (smooth(.30, .22, t) * smooth(.05, .12, t) * .0 + smooth(.62, .85, t) * .5)
    sh = bump(x + .20 + .10 * (t - .4), .030) * smooth(.17, .23, t) * smooth(.62, .46, t) + .55 * bump(x + .30 + .10 * (t - .4), .013) * smooth(.20, .26, t) * smooth(.58, .44, t) + .5 * bump(x - .42, .03) * smooth(.16, .26, t) * smooth(.66, .5, t); c = mix(c, V(1, 1, 1), np.clip(.9 * sh + fern, 0, 1))
    al = .07 + .30 * smooth(.10, .18, t) * smooth(.27, .19, t) + .10 * hp + .40 * smooth(.52, .84, t) + .62 * sh + .3 * fern + .06 * th; return c, np.clip(al, 0, .95), c * (.03 + .16 * hp + .05 * smooth(.6, .9, t))[..., None]
S.tex('glass', 1280, 512, glass, rough=.5); names = ['head', 'neck', 'chest', *TB]; ctr = np.array([11, 22, 45, *[j + 4 for j in TJ]]) / 120.; m = 81; jj = np.linspace(0, 1, m); C = np.stack([np.interp(jj, tq, L[:, k]) for k in range(3)], 1); R_ = np.interp(jj, tq, MR); T = unit3(np.gradient(C, axis=0)); F_ = unit3(np.cross(X_, T)); F_ = F_ * np.sign(F_[30] @ V(0, 0, 1)); a = np.linspace(-PI, PI, 37); tt, xx = np.meshgrid(jj, a / TAU + .5, indexing='ij'); N = F_[:, None] * np.cos(a)[None, :, None] + X_ * np.sin(a)[None, :, None]
wt = [(q, np.tile(np.interp(jj, ctr, np.eye(len(ctr))[i])[:, None], (1, 37))) for i, q in enumerate(names)]; S.grid('glass', C[:, None] + N * R_[:, None, None], N, tt, xx, wt)
def inner(t, x): c, al, e_ = glass(t, x); return c, np.clip(.05 + .22 * smooth(.26, .32, t) * smooth(.60, .52, t) + .35 * smooth(.55, .8, t), 0, 1), e_
S.tex('inner', 256, 64, inner, rough=.5); s0 = 20; S.grid('inner', C[s0:, None] + N[s0:] * (R_[s0:] * .84)[:, None, None], N[s0:], tt[s0:], xx[s0:], [(q, w[s0:]) for q, w in wt])
S.tex('glow', 128, 128, halo('#ff8a74', '#ff5a50', .30, .40)); S.card('glow', HC + V(0, 0, -.06), .380, 'heart')
# ================================================================ two broad wings in one slow stroke
def petal(t, x):
    w = pch([0, .05, .20, .42, .64, .84, .95, 1], [.46, .56, .82, .98, .92, .62, .30, .0])(np.clip(t, 0, 1)); d = w - np.abs(x); th = nz(t, x, 2.5, 3, 5, 3) - .5; hot = smooth(.52, .0, t + .20 * np.abs(x) + .10 * th); c = R3(['#ffd2c8', '#e4f6ff', '#bfe9fb', '#b4cdfb', '#b7a4f8'], t + .12 * th); c = mix(c, hexc('#ff7566'), .88 * hot); rb = np.max([bump(x / np.maximum(w, .05) - q0 * smooth(0, .45, t), .055) for q0 in (-.72, -.38, 0, .38, .72)], 0) * smooth(.95, .35, t); fr = np.abs(nz(t, x, 8, 8, 21, 4) - .5) * 2; fern = smooth(.12, .0, fr) * smooth(.34, .03, d); c = mix(c, V(1, 1, 1), np.clip(.38 * rb + .75 * fern, 0, 1)); e1 = smooth(.13, .02, d); c = mix(c, hexc('#9d86f2'), .75 * e1); fin = smooth(.032, .008, d); c = mix(c, V(1, 1, 1), .7 * fin)
    al = smooth(-.004, .012, d) * np.clip(.34 + .34 * hot + .14 * rb + .30 * fern + .40 * e1 + .12 * th, 0, .97) * smooth(0, .05, t); return c, al, c * (.05 + .34 * hot + .10 * fern)[..., None]
S.tex('petal', 1024, 640, petal, rough=.6)
for sd, s_, pts in (('R', 1, [(.225, 1.440, .010), (.50, 1.620, -.120), (.84, 1.900, -.180), (1.20, 2.060, -.080), (1.46, 2.020, .160)]), ('L', -1, [(.225, 1.440, .010), (.52, 1.400, -.020), (.86, 1.260, .080), (1.12, 1.020, .240), (1.22, .760, .420)])):
    W_ = line([V(*p) * V(s_, 1, 1) for p in pts], 24); nm = [f'w{q}{sd}' for q in 'abc']; [B(q, 'chest' if i == 0 else nm[i - 1], W_[[0, 8, 16][i]]) for i, q in enumerate(nm)]; u = np.tile(np.linspace(0, 1, 24)[:, None], (1, 9)); ww = [(nm[0], smooth(.46, .20, u)), (nm[1], smooth(.20, .46, u) * smooth(.80, .54, u)), (nm[2], smooth(.54, .80, u))]
    for off in (0., .022): S.ribbon('petal', W_ + V(0, 0, off), V(-.22 * s_, .92, .32), [.24, .33, .40, .40, .32], ww, n=9, cup=.30, wave=.04)
# ================================================================ two feelers that grow out of the brow, and the fine ring of frost at the collar
C = line([h(.075, .150, .040), h(.120, .300, .075), h(.190, .430, .070), h(.290, .500, .010), h(.360, .465, -.060)], 22); K.pair('fe', 'head', C[0]); K.rope(C, [.034, .022, .014, .010, .009, .012, .003], 'feel', 'feR', seg=9, mirror=True)
jc = 22; ax = unit(-T[int(jc / 120. * 80)]); c0 = L[jc]; r0 = float(MR[jc]) + .001; B('ring0', 'neck', c0); Q = align(ax); circ = lambda g, r: c0 + (Q[:, 0] * np.cos(g) + Q[:, 2] * np.sin(g)) * r; K.rope(np.stack([circ(g, r0) for g in np.linspace(0, TAU, 73)]), .0050, 'frost', 'ring0', seg=7, up=ax, t=np.full(73, .7))
for i in range(120): g = TAU * i / 120; d = unit(circ(g, 1.) - c0); K.quill(circ(g, r0 - .001), d * (.9 if i % 2 else .35) - ax * (.35 if i % 2 else 1.), ax, (.044 if i % 10 == 0 else .024) * (1 + .3 * np.sin(i * 2.4)), .0036, 'frost', 'ring0', 'shard', camber=.4, m=5, nx=3, mirror=False)
# ================================================================ coat and pose
def m_lamp(A, N, q, P): d = HC - P; r = np.linalg.norm(d, axis=1); return smooth(.52, .12, r) * np.clip((N * d).sum(1) / r + .55, 0, 1), '#ff7566', .40
def m_ice(A, N, q, P): fr = np.abs(noise3(P * V(1, .8, 1), 9., 4) - .5) * 2; return smooth(.07, .0, fr) * .55 * smooth(.10, -.02, q[:, 2]), '#ffffff', .05
K.coat('#cfeafc', '#e2f5ff', '#f4fbff', 'slick', .05, .3, tone=.06, gap=.05, marks=[K.m_head('#a99cf4', (0, .22, -.08), (.16, .12, .18), .7), K.m_head('#b9e4fa', (.22, .0, -.02), (.08, .22, .20), .5), m_ice, m_lamp])
K.lift = .40; K.pose = dict(root=[-.04, .16, -.16], head=[.05, .06, .12], feL=[0, 0, .12], feR=[.08, 0, 0])
K.extra = dict(whole=True, lid='#a9bdf2')
from wonder import wonder
wonder(K, trace='frost', power=tuple(HC), reach=.30)
K.save(res=.0060, tris=20000)
