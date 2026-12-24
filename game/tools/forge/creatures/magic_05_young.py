"""The young ones of SPIRALORE: Spirlit (stage 1) and Spirome (stage 2). One body plan, AGE says which.

The mark that goes through all three: a pearl spiral with lit rooms, and in every room one sign of light. It counts the years: one room, three rooms, twenty-seven.
Spirlit: a button of pearl, rounder than high, with exactly one lit window. Behind it shines the first sign it ever kept, and that is the spiral itself. Two huge lamp
eyes, a hood like a cap that is too small, and instead of long arms a beard of tiny ones that try to curl and only just manage.
Spirome: it builds too fast. The shell leans to one side, its three shelves are crooked, the next room is already begun in lines of light. It has found its first scroll and
got it tangled round its arms, and the hood will not quite close, because it wants to go on reading.
Power: Spirlit, the one window. Spirome, the room of light that it is drawing on its back."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit, forge, math
from forge import _prim as kit_prim, _fieldn as forge_fieldn
from numba import njit, prange
pi = np.pi; AGE = int(os.environ.get('AGE', 1)); ag = lambda a, c: (a, c)[AGE - 1]; rgn = np.random.default_rng(8)
G_ = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'magic_05.py')).read()   # the grown one: her young borrow her tools
def borrow(a, z, *swap):
    i = G_.index(a); s = G_[i:G_.index(z, i)]
    for p, q in swap: assert p in s, p; s = s.replace(p, q)
    exec(compile(s, 'magic_05:' + a[:20], 'exec'), globals())
borrow('# Which muscles matter', "GLOW = '#f1c55b'")
K = Beast(f'magic_05_s{AGE}'); b = K.b; B = b.bone; H = K.H = ag(.54, .60); K.lift = ag(.16, .24)
borrow('VE = lambda', '# ------------------------------------------------------------------ the spiral'); K.pal('scroll', ['#f6e7c4', '#efdcb4'], rough=.85)
# ------------------------------------------------------------------ the spiral: the same rule as the grown one, with other numbers
C0, R0, GR, AL0 = ag(V(0, .70, -.12), V(0, 1.02, -.17)), ag(.42, .62), np.log(3.) / (2 * pi), np.radians(-72.); TM = ag(1.75, 2.1) * 2 * pi; WF = ag(.62, .47)
LEAN = lambda th: ag(0., .20) * R0 * (1 - np.exp(-.55 * th)) * np.exp(-GR * th * .45)               # Spirome's shell slides off to one side
SKEW = lambda th: ag(0., .17) * np.sin(th * 3.1 + .6) * smooth(.6, 1.4, th) * smooth(5.2, 4.2, th)  # and its shelves hang crooked
borrow('rout = lambda th', 'NR, TH0, DT, UA', ('.395 * R0', 'WF * R0'), ('smooth(.0, 1.2, th); ro', 'smooth(.0, 1.2, th) + SKEW(th) * np.cos(ph); ro'), ('r = m + hh * np.cos(ph) * k', 'r = (m + hh * np.cos(ph) * k) * (1 + ag(0., .022) * np.sin(3 * th))'), ('np.stack([x,', 'np.stack([x + LEAN(th),'))
NR, TH0, DT, UA = ag(1, 3), np.radians(ag(128., 104.)), np.radians(ag(52., 41.)), ag(.10, .12); PA, PB = np.radians(ag(44., 50.)), np.radians(ag(136., 130.))
borrow('arch = lambda u', '# inside of the mouth', ('.012, .32, .5, .68, 1', '.012, .22, .31, .40, .5, .60, .69, .78, 1'), ('TM, 14)', 'TM, 72)'))
borrow('# inside of the mouth', '# frames of the chambers', ('.0088 * (1', ag('.0105 * (1', '.0095 * (1')))
borrow('# frames of the chambers', '# the next turn', ('.0070 * big', ag('.0095 * big', '.0085 * big')))
if AGE == 2:   # the fourth room, begun before the third one is straight
    borrow("B('veil0'", 'NW = 8', ('np.radians(246.)', 'np.radians(112.)'), ('[.20, .33, .46, .56, .60]', '[.13, .21, .25, .27, .30]'), ('+ .035', '+ .026'), ('.0140', '.0110'), ('.0078', '.0070'), ('aa[:78]', 'aa[:60]'), ('np.linspace(0, 1, 78)', 'np.linspace(0, 1, 60)'))
    NW = 2; borrow('for i in range(NW + 1):', '# what settles', ('.0100', '.0085'), ("(7, 3, 6, 5, 0, 2, 4, 3)", "(5, 7, 6)"))
if AGE == 2: K.ball(C0, .040 * R0 / .92, 'lamp', 'hips', False)
# ------------------------------------------------------------------ head
HM = R0 * (1 - .955 / 3) / 2
borrow('AP = S(0., 0., 1, 1.)', "b.ell('chest', AP", ('FW * .22 + V(0, .03, 0)', ag('FW * .150 + V(0, .030, 0)', 'FW * .180 + V(0, .030, 0)')))
b.ell('chest', AP - FW * .02, [WF * R0 * .985, HM * 1.0, .150 * R0], .05, Rm)
if AGE == 1:   # a round head that is all forehead and eyes, bigger than the door it came out of
    e_('head', (0, .045, .010), (.400, .365, .330), .10); e_('head', (0, -.085, .130), (.300, .215, .235), .09); e_('head', (.215, .020, .150), (.195, .215, .175), .07)
    e_('head', (0, .285, -.070), (.330, .150, .300), .06); c_('head', (0, .392, .110), (.235, .318, .075), .044, .038, .05); c_('head', (.235, .318, .075), (.372, .130, -.060), .038, .034, .05)   # the cap, too small, pushed back
    b.chain(['jaw', 'jaw'], [h(0, -.24, -.02), h(0, -.345, .150)], [.105 * H, .066 * H], .05); b.cut('jaw', h(0, -.352, .175), [.036 * H, .036 * H, .08 * H], .010, rot(23))
else:          # the head has grown, the hood has not decided yet: its visor stands open like the cover of a book
    e_('head', (0, .015, .0), (.385, .335, .330), .10); e_('head', (0, -.055, .185), (.285, .230, .205), .09); e_('head', (.275, .015, .145), (.170, .195, .180), .07)
    b.slab('head', h(0, .270, -.34), h(0, .330, .06), .300 * H, .325 * H, unit(V(0, 1, -.10)), .30, .08 * H); b.slab('head', h(0, .335, .06), h(0, .440, .270), .315 * H, .200 * H, unit(V(0, 1, -.50)), .24, .06 * H)
    c_('head', (.360, .060, -.150), (.372, .225, -.020), .044, .042, .06); c_('head', (.372, .225, -.020), (.250, .400, .215), .042, .036, .05); c_('head', (.250, .400, .215), (0, .482, .330), .036, .040, .05)
    b.chain(['jaw', 'jaw', 'jaw'], [h(0, -.25, -.04), h(0, -.35, .10), h(0, -.41, .24)], [.130 * H, .096 * H, .076 * H], .05); b.cut('jaw', h(0, -.420, .27), [.042 * H, .042 * H, .10 * H], .012, rot(23))
EA, EL, EZ, ET_ = ag((V(.232, .040, .300), (.52, .07, .85), .172, 5.), (V(.318, .010, .270), (.70, .06, .71), .132, 5.))
borrow('ed = unit(V(*EL))', 'ALM = [')
ALM = ag([(-.98, .02), (-.78, .50), (-.10, .80), (.60, .68), (.98, .12), (.84, -.46), (.30, -.78), (-.32, -.78), (-.84, -.48)], [(-1.08, -.10), (-.77, .32), (-.09, .52), (.57, .42), (1.07, -.02), (.84, -.45), (.28, -.76), (-.32, -.76), (-.86, -.51)])
borrow('BALL = lambda x, y', 'K.decal(tuple(EA)', ('[(-1.20, .30), (-.66, .74), (0, .88), (.66, .76), (1.22, .26)]', ag('[(-1.05, .52), (-.60, .90), (0, 1.04), (.60, .92), (1.10, .46)]', '[(-1.05, .46), (-.60, .82), (0, .95), (.60, .84), (1.10, .40)]')),
       ('[.0070, .0190, .0290, .0320, .0290, .0190, .0080]', ag('[.0050, .0120, .0165, .0180, .0165, .0120, .0055]', '[.0055, .0140, .0200, .0215, .0200, .0140, .0060]')), ('* H * .74', ag('* H * .82', '* H * .78')))
borrow('K.decal(tuple(EA)', "K.dec[-1]['o'] = EO", ('iris=(-.02, -.15, .66)', ag('iris=(-.02, -.06, .80)', 'iris=(-.02, -.10, .73)'))); K.dec[-1]['o'] = EO
borrow('import hero', '# arms: eight', ('(.74 * ir)', ag('(.44 * ir)', '(.58 * ir)')), ('wv = .13', ag('wv = .36', 'wv = .23')), ('smooth(.08, .42, y)', ag('smooth(.34, .72, y)', 'smooth(.22, .56, y)')))
# ------------------------------------------------------------------ arms: short and thick, they only just curl
if AGE == 2:
    borrow('ARM = []', 'SM = [((', ('V(0, .055, 0)', 'V(0, -.035, 0)'), ('L * H * 1.12', 'L * H * .80'), ('r0 * H', 'r0 * H * 1.05'), ('.0085 * H', '.0095 * H'), ('* .05, C[9]', '* .04, C[9]'))
    borrow('SM = [((', 'K.freeze()', ('in enumerate(SM)', 'in enumerate([q for q in SM if q[0][1] < .02])'), ('V(0, .055, 0)', 'V(0, -.035, 0)'), ('n, L * H, tn', 'n, L * H * .72, tn'), ('* H, .0072 * H', '* H * 1.0, .0080 * H'), ('* .04, C[7]', '* .03, C[7]'))
else:          # a beard of tiny arms under the eyes; every one of them tries to be a spiral
    borrow('ARM = []', 'for sg, S_ in ((1, [')
    for sg in (1, -1):
        for i, (p, d, n, L, tn, r0) in enumerate((((.200, -.150, .330), (.60, -.46, .62), (.45, .85, .20), .44, 1.15, .036), ((.150, -.205, .320), (.42, -.78, .48), (.70, .50, .40), .50, 1.25, .038), ((.090, -.225, .330), (.16, -.90, .42), (.30, .25, .90), .52, 1.30, .038), ((.040, -.170, .365), (.10, -.55, .82), (.15, .80, .60), .40, 1.20, .034))):
            mx = V(sg, 1, 1); L = L * (1 if sg > 0 else (1.10, .88, 1.08, .90)[i]); C, R = arm(h(*(V(*p) * mx)), V(*d) * mx, V(*n) * mx, L * H, tn, r0 * H, .0085 * H, .35, .42); nm = 'RL'[sg < 0]; ii = [0, 14, 32, 54, 78]
            for j, q in enumerate(ii): B(f't{i}{"abcde"[j]}{nm}', f't{i}{"abcde"[j-1]}{nm}' if j else 'neck', C[q])
            ARM.append((C, R, i, nm, 'arm')); b.cap('head', C[0] - unit(C[4] - C[0]) * .025, C[7], R[0] * 1.45, R[7] * 1.25, .016)
    for k, (x, y, L) in enumerate(((-.165, -.115, .26), (-.080, -.120, .24), (0., -.105, .22), (.080, -.120, .25), (.160, -.115, .24), (-.045, -.235, .36), (.045, -.240, .32), (-.215, -.215, .30), (.215, -.215, .28))): d = V(x * 2.4, -.62 + 1.6 * (y + .12), .78); C, R = arm(h(x, y, .345), d, V(x * 2, .8, .45), L * H, 1.15, .0195 * H, .0050 * H, .40, .46, m=44, lean=.02); ARM.append((C, R, None, None, 'arm2')); b.cap('head', C[0] - unit(C[3] - C[0]) * .015, C[5], R[0] * 1.6, R[5] * 1.35, .010)
    K.ball(C0, 1., 'shell', 'hips', False, sq=(.105, .098, .098), R=np.eye(3))   # the eye of the spiral: one round pearl
borrow('K.freeze()', '# ------------------------------------------------------------------ pose', ('.017 if pal', ag('.0125 if pal', '.0145 if pal')), ('else .012)', ag('else .0090)', 'else .0105)')))
if AGE == 2:   # its first scroll: a long strip of paper, once round the arms, the end hangs down and is still rolled up
    P9 = catmull([h(-.66, .04, .34), h(-.58, -.10, .56), h(-.28, -.24, .72), h(.04, -.17, .80), h(.34, -.07, .72), h(.54, -.15, .52), h(.55, -.38, .44), h(.47, -.62, .50), h(.49, -.88, .55)], 90)
    s9 = np.linspace(0, 1, 90); T9 = unit3(np.gradient(P9, axis=0)); u9 = V(.05, 1, .10) * smooth(.80, .55, s9)[:, None] + V(.75, .25, -.62) * smooth(.55, .80, s9)[:, None]; D9 = unit3(u9 - T9 * (u9 * T9).sum(1, keepdims=True)); N9 = np.cross(T9, D9)
    q9 = np.linspace(0, 1, 46); a9 = q9 * 2.6 * 2 * pi; r9 = .050 * H * (1 - .72 * q9); O9 = P9[-1] + N9[-1] * .050 * H; R9 = O9 - N9[-1] * (r9 * np.cos(a9))[:, None] + T9[-1] * (r9 * np.sin(a9))[:, None]   # the roll
    C9 = np.vstack([P9, R9[1:]]); E9 = np.vstack([D9, np.repeat(D9[-1:], 45, 0)]); w9 = .078 * H * np.interp(np.linspace(0, 1, len(C9)), [0, .02, 1], [.82, 1., 1.]); m9 = len(C9); n9 = 5; X9 = np.linspace(-1, 1, n9)
    v9 = (C9[:, None] + E9[:, None] * (w9[:, None] * X9)[..., None] + np.vstack([N9, np.repeat(N9[-1:], 45, 0)])[:, None] * (.010 * H * X9 ** 2 * np.r_[np.ones(90), np.zeros(45)][:, None])[..., None]).reshape(-1, 3); f9 = np.array([z for i in range(m9 - 1) for j in range(n9 - 1) for z in ([i * n9 + j, i * n9 + n9 + j, i * n9 + j + 1], [i * n9 + j + 1, i * n9 + n9 + j, i * n9 + n9 + j + 1])]); l9 = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C9, axis=0), axis=1))]; LS = l9[-1]
    hardpart(np.vstack([v9, v9]), np.vstack([f9, f9[:, ::-1] + len(v9)]), np.tile(np.repeat(l9 / LS, n9), 2), np.tile(np.tile(X9 * .5 + .5, m9), 2), 'scroll', 'neck')
borrow('BN = lambda:', '# ------------------------------------------------------------------ colour', ("get('TI', 4)), RY, -4)", ag("get('TI', -5)), RY, 7)", "get('TI', 8)), RY, -8)")))
# ------------------------------------------------------------------ colour
borrow('def onskin(pts)', 'MK = [m_face', ('> .050 for j', ag('> .040 for j', '> .045 for j')), *ag((), (('[-.12, -.05, .10, .165, .185, .205, .215]', '[-.12, -.05, .10, .190, .255, .300, .320]'),)), ('smooth(.150, .085, d)', ag('smooth(.225, .140, d)', 'smooth(.185, .110, d)')))
borrow('MK = [m_face', 'HALF = .5', ("'#5a3aa4', '#7a4fc0', '#c08ad4'", ag("'#7a55c8', '#9a72dc', '#e0b4e6'", "'#6a47b6', '#8a60ce', '#d09edd'")), ('th / .185', ag('th / .46', 'th / .30')), ('alg = smooth(', 'alg = 0. * smooth('), ("['#4a2f8c', '#6d47b6', '#9d6bd0', '#d79fdc']", ag("['#7a55c8', '#a27ae0', '#dba6e6', '#ffd9ee']", "['#5d3ea6', '#8059c6', '#b583d8', '#ecbfe6']")), ("['#6d47b6', '#a26fd2', '#dca9de', '#f3dcf2']", ag("['#8f68d4', '#bb8ce4', '#eebfe8', '#fff0f8']", "['#7e57c4', '#b07dda', '#e4b4e2', '#f9e6f5']")))
HALF = .5; hard0 = hard
def hard(k, P, sv, N, ed_):
    c, hm, r, e = hard0(k, P, sv, N, ed_)
    if k != 8 or AGE == 1: return c, hm, r, e
    i = np.floor(sv / 2 + 1e-4).astype(int); z = i == K.pi['scroll']
    if z.any():   # warm paper, soft lines of writing, every hand's breadth one large sign that glows
        s = np.clip(sv[z] - 2 * i[z], 0, 1) / .995 * LS / (.078 * H); x = np.clip(K.sidev[z], 0, 1) * 2 - 1; pap = mix(hexc('#f8ecd0'), hexc('#e2c690'), smooth(.70, 1., np.abs(x)) * .8 + .25 * (noise3(P[z], 24., 3) - .5)); row = np.floor((x + 1) * 3.5); wd = noise3(np.c_[s * .9, row * 7.3, 0 * s], 3.2, 1); ln = smooth(.30, .16, np.abs((x + 1) * 3.5 - row - .5)) * smooth(.40, .46, wd) * smooth(.90, .80, np.abs(x))
        ce = np.floor(s / 3.6); u = (s / 3.6 - ce - .5) * 3.6; k9 = ce.astype(int) % 3; rr = np.hypot(u, x); an = np.arctan2(u, x); sd = np.choose(k9, [np.abs(rr - .44) - .075, np.maximum(rr - .54, .44 - np.hypot(u - .26, x)), (rr - np.interp(np.abs(((an / (pi / 4)) % 1) - .5) * 2, [0, 1], [.28, .62])) * .7]); sd = np.minimum(sd, np.where(k9 == 0, rr - .12, 9.)); near = smooth(1.0, .85, rr / .86); big = smooth(.03, -.03, sd)
        cc = mix(pap, hexc('#7a5aa8'), ln * (1 - near) * .55); halo = smooth(.45, .0, sd) * near; cc = mix(cc, hexc('#d9baff'), halo * .45); c[z] = mix(cc, hexc('#5a22c8'), big); e[z] = pap * .07 + hexc('#7a35ff') * (big * .55 + halo ** 2 * .10)[:, None]; r[z] = .86; hm[z] = 0.
    return c, hm, r, e
K._hard = hard
borrow('base_skin = K._skin', 'from wonder import wonder')
from wonder import wonder
if AGE == 1: PWR = S(room(0, .5), (PA + PB) / 2, 1., -.10); wonder(K, colors=['#140b3a', '#7a4fe0', '#ffe39a'], shed=['frame'], flow=[('arm', .3)], into='light', trace='light', power=tuple(float(q) for q in PWR), reach=.13)
else: PWR = PL(np.radians(72.), .52); wonder(K, colors=['#140b3a', '#7a4fe0', '#ffe39a'], ends=[('next', .55)], flow=['arm'], into='light', trace='light', power=tuple(float(q) for q in PWR), reach=.17)
