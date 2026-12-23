"""WATER 12. MARLANCE the swordfish, the Silver Lance: it swims ahead of the ship and holds the storm apart.

ONE IDEA: the sail on its back is woven, wind one way and spray the other, taller than the fish itself, and one red ribbon is threaded through it like a stitch.
IMPOSSIBLE BODY: a sail of woven weather that fills although nothing blows; two curtains of sea that the lance pushes open and that never fall shut.
INVENTED OUTLINE: a leaping diagonal, a needle at one end, a crescent at the other, a great square of sail across it.
FACE: long and stern, one large clear eye under a flat silver brow, a mouth line that runs into the lance.
MOTIF: the thread. Big: the sail. Medium: the ribbon, the curtains. Small: wave stripes along the flank.
DIFFERENT from the class: the only leaping fish, side on, all straight speed; magic is cloth woven of wind. No stars, no plants.
Power: the root of the lance, it parts the sea, Wave Splitter, Sail Cut and Shock Hoop.
COLOUR: 55 cobalt, 25 silver and white, 15 cyan, one red ribbon.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from water_a_kit import *
GLOW = '#38d6f0'
K = Sea('water_12'); W = K.W; b = K.b; B = b.bone; K.lift = .35; K.shade = (.46, .56, .82); K.alive = .08
NAVY, COBALT, CYAN, SILVER, WHITE, RED = [X(q) for q in ('#0b1a4e', '#1c3fa8', '#38d6f0', '#c9d6e2', '#f4fbff', '#d8202c')]
Y = 1.5; K.H = H = .72; K.hc = V(0, Y + .01, .78); K.S, K.L = Y, 1.; K.nk = [V(0, Y, .5)]; K.nb = V(0, Y, .45); K.tail = [V(0, Y, -1.)] * 2; h = K.h
B('root', None, [0, Y, 0]); B('body1', 'root', [0, Y, .12]); B('body0', 'body1', [0, Y, .42]); B('head', 'body0', [0, Y, .60]); B('jaw', 'head', [0, Y - .07, .80]); p_ = 'body1'
BZ = [-.20, -.50, -.80, -1.08, -1.30]
for i, z in enumerate(BZ): p_ = B(f'body{i+2}', p_, [0, Y, z])
# ------------------------------------------------ the body: deep behind the head, long and tight towards the tail
SZ = [.98, .80, .55, .25, -.10, -.45, -.80, -1.10, -1.34]; HH = [.075, .150, .235, .290, .275, .215, .145, .085, .050]; WW_ = [.060, .115, .160, .185, .175, .140, .098, .060, .042]; YC = [.0, .010, .020, .020, .010, .005, .0, .0, .0]
fh, fw, fy = [PI(SZ[::-1], a[::-1]) for a in (HH, WW_, YC)]
for z in np.linspace(.97, -1.33, 58): bn = 'head' if z > .56 else 'body0' if z > .30 else 'body1' if z > -.05 else f'body{2 + int(np.clip(np.searchsorted([.35, .65, .94, 1.19], -z), 0, 4))}'; b.ell(bn, V(0, Y + float(fy(z)), z), V(float(fw(z)), float(fh(z)), .075), .030)
b.slab('body1', V(0, Y + .24, .40), V(0, Y + .20, -.60), .055, .030, V(1, 0, 0), .9, .08)      # the ridge that carries the sail
# head planes: a flat brow, a cheek, a hard gill cover
e_, c_ = K._e, K._c; e_('head', (0, .085, .02), (.120, .090, .220), .08); e_('head', (.088, -.030, -.10), (.090, .175, .150), .06); c_('head', (.110, .092, .125), (.150, .110, -.05), .020, .028, .03); e_('head', (0, -.01, .26), (.070, .068, .16), .06)
# the lance: long, straight, flat like a blade, and it grows out of the brow in one line
LZ = np.linspace(.96, 2.28, 12); LR = np.interp(LZ, [.96, 1.15, 1.6, 2.28], [.062, .042, .026, .004])
for i in range(11): b.slab('head', V(0, Y + .022 + .02 * (LZ[i] - 1), LZ[i]), V(0, Y + .022 + .02 * (LZ[i + 1] - 1), LZ[i + 1]), LR[i], LR[i + 1], V(0, 1, 0), .62, .05 if i < 2 else .01)
b.slab('jaw', V(0, Y - .062, .82), V(0, Y - .028, 1.18), .062, .012, V(0, 1, 0), .60, .03); b.cut('jaw', V(0, Y - .034, .98), np.array([.12, .0065, .17]), .008, rot(-4))
# tail: a tall thin crescent, keel fins before it
for sg in (1, -1):
    C = catmull(np.array([(0, Y, -1.26), (0, Y + sg * .20, -1.42), (0, Y + sg * .42, -1.62), (0, Y + sg * .62, -1.90)]), 12); R = np.interp(np.linspace(0, 1, 12), [0, .3, .7, 1], [.085, .100, .062, .006])
    for i in range(11): b.slab('body6', C[i], C[i + 1], R[i], R[i + 1], V(1, 0, 0), .16, .03 if i == 0 else .006)
C = catmull(np.array([(0, Y - .26, .06), (0, Y - .42, -.12), (0, Y - .50, -.36)]), 8); AR = [.09, .085, .07, .055, .04, .025, .012, .003]
for i in range(7): b.slab('body1', C[i], C[i + 1], AR[i], AR[i + 1], V(1, 0, 0), .16, .02)
b.cap('body5', V(.04, Y, -1.05), V(.085, Y, -1.28), .012, .010, .02)
K.nos = []; K.nz = .3
K.look('noble', at=(.142, .040, .110), look=(.93, .06, .34), size=.092, top='#0c3a86', low='#8ff2ff', tilt=5, lid=0, slit=0, lash='#0b1a3a')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#0f4a9c', low='#a4f4ff', pupil='#040a1c', lash='#0b1a3a', slit=0, iris=(.02, .0, .84), glow=.35, spark=0); return pupil(alive(c, e, x, y, iris=(.02, .0, .84), pupil=None), x, y, (.04, .02), (.32, .32))
hero._ep = hero.eye_paint; hero.eye_paint = eye
K.fold(.007, .009, .11); K.freeze(); A0 = K.base; K.eyeout = .003
# pectoral fins: two long blades swept back
def finblade(p, d, n_, L_, w_, n=20, m=7): d = unit(V(*d)); sd = unit(np.cross(V(*n_), d)); s = np.linspace(0, 1, n); C = V(*p) + d * (s * L_)[:, None] - sd * (.32 * L_ * s ** 2)[:, None] - V(0, .10, 0) * (s ** 2)[:, None] * L_; wd = w_ * np.interp(s, [0, .2, .6, 1], [.6, 1., .62, .02]); return C[:, None] + sd * (np.linspace(-1, 1, m)[None] * wd[:, None])[..., None]
def finp(t, q, P): ry = smooth(.72, .95, np.abs(((q * .5 + .5) * 9 + .4 * t) % 1 - .5) * 2); c = ramp(['#12235e', '#1c3fa8', '#2f8fd8', '#d8f6ff'], np.clip(t + .12 * ry, 0, 1)); return c * (1 - .20 * ry)[:, None], 1, c * .06
K.pair('pec', 'body0', (.13, Y - .10, .46)); W.sheet(finblade((.13, Y - .10, .46), (.80, -.28, -.52), (0, 1, .1), .80, .115), finp, 'pecR', 'fin', 90, mirror=True)
# ------------------------------------------------ the sail: a cloth of wind and spray, square as a ship's
Z0, Z1, HS = .46, -.86, 1.62; NS, MS = 40, 46
def sailpt(u, v):      # u: from the front edge to the back, v: from the root to the top
    z = lerp(Z0, Z1, u); y0 = Y + fh(np.clip(z, -1.3, .97)) + .015; tall = HS * (.90 + .10 * np.sin(np.pi * np.clip(u * 1.1, 0, 1))) * smooth(-.10, .16, u) * lerp(1., .72, smooth(.60, 1.05, u)); lean = -.62 * v ** 1.25 - .10 * v * u; belly = .27 * np.sin(np.pi * np.clip(v, 0, 1) ** .8) * np.sin(np.pi * np.clip(u, 0, 1)) ** .8 + .035 * np.sin(u * 17 + v * 3) * v; return np.stack([belly, y0 + tall * v + .05 * np.sin(u * 9) * v ** 3, z + lean], -1)
U_, V_ = np.meshgrid(np.linspace(0, 1, MS), np.linspace(0, 1, NS)); SG = sailpt(U_, V_)
def sailp(t, q, P):
    u = q * .5 + .5; n = noise3(np.c_[u * 3.2, t * 3.2, 0 * t], 1., 3) - .5; n2 = noise3(np.c_[u * 9, t * 9, 0 * t + 4], 1., 2) - .5; a, b_ = u * 24 + n * 1.6, t * 27 + n * 1.8 + .8 * np.sin(u * 5); fa, fb = np.abs(a % 1 - .5) * 2, np.abs(b_ % 1 - .5) * 2; over = ((np.floor(a) + np.floor(b_)) % 2) * 2 - 1; ta, tb = smooth(1., .25, fa), smooth(1., .25, fb); warp = ta * (.62 + .38 * over); weft = tb * (.62 - .38 * over); gapp = 1 - np.maximum(ta, tb)
    base = ramp(['#1736a0', '#1f62cc', '#36b4e8', '#bdf2ff', '#ffffff'], np.clip(t * .80 + .40 * n + .10 * n2, 0, 1)); c = mix(base * .62, base, np.maximum(warp, weft)); c = mix(c, X('#d6faff'), smooth(.55, 1., weft) * smooth(.30, .75, n + .5) * .55); thin = smooth(.60, .86, t + .5 * n)      # towards the top the cloth lets go into spray
    d = np.minimum((1 - t) * 1.35, np.minimum(u, 1 - u) * .85) - .07 * (n + .35) - .02 * n2; fo = lace(d, P, .060, .034, 6); al = np.maximum(smooth(-.005, .02, d) * (.88 - .34 * thin * (1 - np.maximum(warp, weft))) * (1 - .45 * gapp), fo * smooth(-.014, .004, d)); return mix(c, FOAM, fo * .95), al, c * (.12 + .20 * t)[:, None] + FOAM * (fo * .15)[:, None]
W.sheet(SG, sailp, 'root', 'water', 520)
for u in (.03, .26, .50, .74, .95): W.tube([sailpt(np.array(u), np.array(v)) for v in np.linspace(0, .93, 9)], [.020, .014, .010, .006, .002], lambda t, q, P: (ramp(['#7d93b4', '#dfeaf4', '#ffffff'], t), 1, 0 * P), 'body1' if u < .4 else 'body2' if u < .7 else 'body3', 'fin', 6, 22, 16)      # fine silver rays hold the cloth
# ------------------------------------------------ one red ribbon, stitched through the cloth, its long end flies behind
s_ = np.linspace(0, 1, 9); RL = [sailpt(np.array(.10 + .80 * q), np.array(.42 + .20 * q + .04 * np.sin(q * 6))) + V((.045 if i % 2 else -.045), 0, 0) for i, q in enumerate(s_)]; e = RL[-1]; RL = RL + [e + V(.03, .06, -.28), e + V(.16, -.04, -.62), e + V(.02, -.02, -.98), e + V(-.16, .16, -1.30), e + V(-.02, .20, -1.62)]
B('veil0', 'body3', RL[9]); B('veil1', 'veil0', RL[10]); B('veil2', 'veil1', RL[12]); rb = ['body1', 'body1', 'body2', 'body2', 'body3', 'body3', 'veil0', 'veil1', 'veil2']
def redp(t, q, P): fold = noise3(np.c_[t * 16, q * 1.2, 0 * t], 1., 2); c = ramp(['#7d0c18', '#d8202c', '#ff5a50'], np.clip(.15 + .8 * fold, 0, 1)); return mix(c, X('#ff9a86'), gauss(np.abs(q) - .88, .05) * .5), smooth(1., .97, np.abs(q)), c * .10
W.sheet(ribbon(RL, [.042, .046, .046, .048, .052, .060, .060, .045, .008], (0, 1, 0), 120, 7, .10, .05, .16, 5.), redp, rb, 'ribbon', 80)
# ------------------------------------------------ the sea parts before the lance: two thin curtains that open along both sides
def curtain(n=54, m=19):
    s, w = np.linspace(0, 1, n), np.linspace(0, 1, m); z = 2.05 - 2.35 * s; o = .02 + .60 * s ** 1.15; yb = Y - .02 - .30 * s; ht = .06 + .62 * np.sin(np.pi * np.clip(s * .92 + .04, 0, 1)) ** .9; G = np.zeros((n, m, 3)); cur = w[None] ** 2; G[..., 0] = o[:, None] + (.34 * cur * ht[:, None]); G[..., 1] = yb[:, None] + ht[:, None] * (w[None] - .28 * cur) + .02 * np.sin(s * 22)[:, None] * w[None]; G[..., 2] = z[:, None] - .30 * w[None] * ht[:, None] - .10 * cur; return G
def curp(t, q, P):
    u = q * .5 + .5; n = noise3(np.c_[t * 3 + u * .6, u * 5, 0 * t], 1., 3); th = smooth(.56, .74, noise3(np.c_[t * 4 + u * 1.2, u * 15, 0 * t + 2], 1., 2)); c = ramp(['#1650b4', '#2a9fdc', '#8fe8f8', '#f0fdff'], np.clip(.10 + .70 * u + .5 * (n - .5), 0, 1)); c = mix(c, WHITE, th * .5); d = np.minimum((1 - u) * .42, np.minimum(t * 1.2, (1 - t) * .9)) - .06 * (n - .3); fo = lace(d, P, .040, .024, 9); al = np.maximum(smooth(0, .02, d) * lerp(.42, .72, u) * smooth(0, .22, u), fo * smooth(-.012, .003, d)); return mix(c, FOAM, fo), al, c * .20 + FOAM * (fo * .2)[:, None]
K.pair('veilc', 'head', (.10, Y, 1.2)); W.sheet(curtain(), curp, 'veilcR', 'water', 220, mirror=True)
# ------------------------------------------------ the skin: cobalt above, silver below, wave stripes that light up in the hunt
def coat(A, N, q, P, Na):
    x, y, z = A.T; w1, w2, w3 = noise3(P, 3., 3) - .5, noise3(P + 5, 12., 3) - .5, noise3(P + 9, 70., 2) - .5; r = (y - Y - fy(np.clip(z, -1.3, .97))) / np.maximum(fh(np.clip(z, -1.3, .97)), .03); lance = smooth(1.02, 1.20, z); tail = smooth(-1.30, -1.42, z); line = .10 + .10 * np.sin(z * 7.) + .12 * w1; up = smooth(line - .16, line + .16, r)
    c = mix(mix(SILVER, WHITE, smooth(-.2, -.8, r + .4 * w1)), COBALT, up); c = mix(c, NAVY, smooth(.45, .95, r + .3 * w1) * .85); band = np.exp(-((r - line + .10) / .07) ** 2) * (1 - lance) * (1 - tail); c = mix(c, X('#7fb8e8'), band * .6)
    ph = z * 15.5 + 1.1 * np.sin(r * 2.6 + z * 2.) + .8 * w1; stp = smooth(.62, .90, np.sin(ph)) * smooth(-.35, .10, r) * smooth(1., .72, r) * smooth(.52, .40, z) * smooth(-1.25, -1.0, z); c = mix(c, CYAN, stp * .85)
    li, idn, e = cracks(P * V(1, 1, .6), .020, 3, .15); body = (1 - lance) * smooth(.62, .48, z); c = c * (1 + body * (.16 * (idn - .5) - .20 * li) + .12 * w2 + .08 * w3)[:, None]
    gl = np.exp(-((np.hypot((q[:, 2] + .06) / .95, q[:, 1] + .01) - .255) / .012) ** 2) * (q[:, 2] < .0) * (x > .03) * (np.abs(q[:, 1]) < .22); c = mix(c, NAVY * .7, gl * .85); c = mix(c, ramp(['#4f6da8', '#c9d6e2', '#ffffff'], np.clip((z - 1.1) / 1.1 + .3 * w2, 0, 1)), lance * .9); c = mix(c, ramp(['#1c3fa8', '#12235e', '#2f8fd8'], np.clip(np.abs(y - Y) / .62, 0, 1)), tail)
    mo = smooth(.010, .004, np.abs(y - (Y - .034 + .07 * (z - .98)))) * smooth(.80, .84, z) * smooth(1.17, 1.13, z); c = mix(c, NAVY * .5, mo); return c, -.0012 * li * body + .0006 * w3 - .003 * gl, c * .03 + CYAN * (stp * .55)[:, None]
K.paint(coat, mouthc='#1a2348', rough=.62)
K.pose = dict(root=[-.62, .0, .10], body0=[.06, -.06, 0], head=[.10, -.10, 0], body2=[.08, .08, 0], body3=[.12, .12, 0], body4=[.16, .16, 0], body5=[.16, .16, 0], body6=[.10, .16, 0], pecR=[0, 0, .25], pecL=[0, 0, -.10], veil0=[-.2, .1, 0], veil1=[.25, .1, 0])
W.rough = dict(ribbon=.8, fin=.7); W.done()
from wonder import wonder
wonder(K, trace='ripples', power=(0, Y + .03, 1.02), reach=.30)
K.save(res=.0078, tris=70000)
