"""FAIRY 11, stage 2. HEDGEBRIAR. Half of the buds have opened, the thorns point every way, and it stands in front of bigger creatures with its eyes shut.
ONE IDEA: the bush is too wild for him: lanky, long legs and paws, a narrow body, tousled spines and briar whips standing off in every
direction, both arms spread out to guard somebody behind him, chest out, head drawn in: brave and terrified.
CLEAR MARK of the family: the cream face with the large shy brown eyes (open in the model, one a little narrowed), spines turning green, the bud.
The eyes, coat painting, leaves, roses and spines are those of fairy_11.py; the shared part is that of fairy_11_s1.py."""
import sys, os, textwrap; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from lightkit2 import *
import hero as hero_
from eyes import alive
_s1 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fairy_11_s1.py')).read()
exec(compile(_s1[_s1.index('# ================================================================ SHARED (fairy_11_s2'):_s1.index('# ================================================================ SHARED END')], 'fairy_11_s1', 'exec'), globals())
ROSE = (.90, .66); SCALP = '#626438'
PETAL = [("e = hexc(warm) * (1.0 * np.clip(lamp * 1.2 - .05", "e = hexc('#ff9a08') * (1.25 * np.clip(lamp * 1.9 - .55"), ('+ c * .28', '+ c * .04'),
         ('c = mix(c, hexc(warm), np.clip(lamp * 1.2 - .25, 0, 1))', "c = mix(c * .80, hexc('#f88a10'), np.clip(lamp * 1.9 - .55, 0, 1))"),
         ('t * .8 + .14 + .2 * w) * .92', 't * .8 + .14 + .2 * w) * .58'), ('mix(c, hexc(base) * .6, ed_ * .75)', 'mix(c, hexc(base) * .4, ed_ * .80)'),
         ("['#ff7a28', '#ff9a30', '#ffbc50']", "['#ff9400', '#ffae00', '#ffd030']")]      # hearts yellow-orange, outer petals dark
K = Lit('fairy_11_s2'); G = Glow(K); b = K.b; B = b.bone; h = K.h; c_, e_ = K._c, K._e; rg = np.random.default_rng(112)
# ================================================================ the body: narrow, on legs that are too long for it
H = K.H = .80; K.S, K.L = .45, .20; K.alive = .05; K.shade = (.80, .66, .66); HC = K.hc = V(0, .590, .140); K.nk = [V(0, .485, .045), V(0, .525, .085)]; K.nb = K.nk[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .30, -.03]); B('spine', 'hips', [0, .37, -.03]); B('chest', 'spine', [0, .44, .01]); B('neck', 'chest', K.nk[0]); B('head', 'neck', h(0, -.13, -.07)); B('jaw', 'head', h(0, -.10, .03))
b.ell('hips', [0, .315, -.035], [.135, .115, .140], .09); b.ell('spine', [0, .375, -.005], [.158, .145, .145], .09); b.ell('chest', [0, .465, .012], [.140, .112, .112], .08); b.cap('neck', [0, .475, .035], h(0, -.07, -.04), .105, .112, .07)
BK = [V(.090, .305, -.030), V(.158, .205, .062), V(.140, .072, -.040), V(.170, .026, .122)]; FR = [V(.108, .475, .045), V(.190, .434, .072), V(.262, .392, .122), V(.300, .370, .150)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.ell('baR', [.100, .290, -.020], [.078, .090, .098], .050); b.cap('baR', BK[0], BK[1], .080, .052, .035); b.cap('bbR', BK[1], BK[2], .048, .028, .016); b.cap('bcR', BK[2], BK[3] + V(0, .002, -.030), .028, .025, .014)
for dx, dz, r in ((-.026, -.006, .017), (.002, .016, .019), (.030, -.006, .017)): b.cap('bcR', BK[3] + V(0, .000, -.040), BK[3] + V(dx, -.006, dz), r, r, .008)
b.cap('faR', FR[0], FR[1], .058, .046, .032); b.cap('fbR', FR[1], FR[2], .045, .038, .012); ax_ = unit(FR[3] - FR[2]); PAW = lerp(FR[2], FR[3], .80); b.ell('fcR', PAW, [.042, .042, .040], .012)
TOES = [unit(ax_ + V(0, q, .25)) for q in (.55, .05, -.45, -.95)]
for d_ in TOES: q = PAW + d_ * .030; b.cap('fcR', q, q + d_ * .010, .0140, .0125, .006)
MUZZLE = .012
head_and_face(.060, 1.05)
K.claws = []; K.nos = []; K.tail = [V(0, .30, -.2), V(0, .30, -.3)]; K.nline = catmull([V(0, .42, 0), *K.nk, h(0, 0, -.03)], 60); K.bline = catmull([K.nk[0], V(0, .37, -.06), V(0, .31, -.10)], 60); K.freeze()
def body_colour(A, N, q, P, w):
    y = A[:, 1]; c = ramp(['#46301f', '#644830', '#846444', '#a48460', '#bc9e76'], (y - .02) / .55 + .14 * w + .10 * N[:, 1])
    arm = smooth(.007, -.007, field(ARMS, A) - field(BODY, A))
    bel = smooth(1.20, .75, np.linalg.norm((A - V(0, .36, .12)) / V(.12, .16, .10), axis=1) + .5 * w) * (1 - arm); c = mix(c, ramp(['#dcb084', '#f2d6ae', '#fde9ca'], (y - .22) / .26 + .2 * w), bel)
    bk = np.maximum(smooth(-.01, -.08, A[:, 2] - .09 * smooth(.08, .17, A[:, 0])), smooth(.02, -.03, q_spine(P))) * smooth(.18, .24, y); c = mix(c, ramp(['#2e2816', '#40381e', '#545028'], (y - .2) / .45 + .2 * w), bk * .9)
    paw = np.maximum(arm * smooth(.058, .044, np.linalg.norm(A - PAW - ax_ * .012, axis=1)), smooth(.075, .035, y)); c = mix(c, ramp(['#8a4e40', '#b87460', '#d8988a'], .5 + .4 * N[:, 1] + .6 * w), paw)
    return c, paw, bel
colours()
for d_ in TOES:
    a_ = PAW + d_ * .048; G.tube([a_ - d_ * .006, a_ + d_ * .008, a_ + d_ * .019 + V(0, -.007, 0)], [.0068, .0050, .0007], 'claw', 'fcR', n=4, seg=5, mirror=True)
for dx, dz in ((-.026, -.006), (.002, .016), (.030, -.006)):
    q_ = BK[3] + V(dx, -.006, dz + .014); G.tube([q_ - V(0, 0, .006), q_ + V(dx * .1, -.003, .012), q_ + V(dx * .15, -.014, .020)], [.0064, .0048, .0007], 'claw', 'bcR', n=5, seg=5, mirror=True)
# one eye a little narrowed: a lid on his right eye only
def lid_one():
    d_ = K.dec[0]; p = catmull([(x, y, 0) for x, y in ((-1.0, .10), (-.72, .64), (-.16, .82), (.50, .68), (1.0, .34))], 14)[:, :2]; o = K.ep + (d_['u'] * p[:, :1] + d_['v'] * p[:, 1:]) * d_['z']; o = K.drop(b.arrays(), o, K.ed) + K.ed * .004; w_ = np.sin(np.pi * np.linspace(.08, .92, 14)) ** .7
    K.pal('lid', ['#9a7b58'], rough=.9); G.tube(o * V(-1, 1, 1), .0085 * w_ + .0015, 'lid', 'head', seg=7)
lid_one()
# ================================================================ the pose is built in: feet wide, arms out; only the chest comes out and the head goes in
K.pose = dict(chest=[D(5), D(2), D(-3)], neck=[D(3), 0, 0], head=[D(-5), D(12), D(-7)], eaR=[D(-20), 0, D(-24)], eaL=[D(-16), 0, D(20)])
# the heart of the rose that sits crooked over his ear shines: its warm light lies on the ear and cheek under it
def LIGHT(c, P):
    at = K.hit(HC, unit(V(-.136, -.056, .134)), .45)[0]
    k = np.clip(1.3 * np.exp(-(np.linalg.norm((P - at) * V(1, 1.15, 1), axis=1) / .074) ** 2), 0, 1)
    return mix(c, np.clip(c * V(1.10, .64, .30) + V(.42, .10, .0), 0, 1), k), .55 * k
plants()
def bush():
    B('veil1', 'chest', (-.30, .52, .12))
    DC = V(0, .37, -.05)
    def bone_at(p): return 'chest' if p[1] > .43 else 'spine' if p[1] > .33 else 'hips'
    def onhead(d):
        p, n = K.hit(HC, d, .45); q = (p - HC) / H
        if q_spine(p[None])[0] > -.030 or (q[1] < .012 and q[2] > -.075) or q[1] < -.10 or np.linalg.norm(p - EC * V(np.sign(p[0]), 1, 1)) < .060 * H: return
        front = smooth(-.08, .03, q[2])
        for k_ in range(2 if front < .5 else 1): one(p + rg.normal(0, .006, 3), n + rg.normal(0, .34, 3), rg.uniform(.062, .115) + .020 * (1 - front), .0102, 'head', 'hdG' if rg.random() < .5 else 'hdA', rg.uniform(.5, 1.2))
    rows(HC, .031, .037, onhead)
    def onedge(d):
        p, n = K.hit(HC, d, .45); q = (p - HC) / H; v = q_spine(p[None])[0]
        if v > .003 or v <= -.030 or (q[1] < .012 and q[2] > -.075) or q[1] < -.10 or np.linalg.norm(p - EC * V(np.sign(p[0]), 1, 1)) < .054 * H: return
        soft(p, n + rg.normal(0, .10, 3), rg.uniform(.024, .034) + .6 * max(0., -v), .0072, 'head')
    rows(HC, .017, .019, onedge)
    AR = ARMS
    def onback(d, gap=.004):
        p, n = K.hit(DC, d, .6); x = abs(p[0])
        if p[1] < .235 or p[2] > -.012 + .105 * smooth(.08, .15, x) or np.linalg.norm((p - HC) / H) < .225 or field(AR, p[None] * V(np.sign(p[0]) if p[0] else 1, 1, 1))[0] < gap: return None
        return p, n
    def tuft(d):
        q = onback(d)
        if not q: return
        p, n = q; side = smooth(.07, .14, abs(p[0])) + smooth(.46, .54, p[1]); side = min(side, 1.); way = n + rg.normal(0, .55, 3) + V(np.sign(p[0]) * .9 * smooth(.08, .15, abs(p[0])), 0, 0)
        for k_ in range(4): one(p + rg.normal(0, .007, 3), way + rg.normal(0, .28, 3), rg.uniform(.075, .140) * (1 + .40 * side), .0105, bone_at(p), 'spG' if rg.random() < .6 else 'spA', rg.uniform(.6, 1.2) + .8 * side)
    rows(DC, .042, .046, tuft)
    for sg, sd in ((1, 'R'), (-1, 'L')):      # the coat runs out over the shoulders
        for j in range(16):
            o = unit(V(rg.uniform(-.1, .7), rg.uniform(.5, 1), rg.uniform(-1., -.1))); pp, n = K.hit(lerp(FR[0], FR[1], rg.uniform(0, .8)), o, .12); one(pp * V(sg, 1, 1), (o + rg.normal(0, .2, 3)) * V(sg, 1, 1), rg.uniform(.060, .105), .0090, 'fa' + sd, 'spG', .5)
    print('spines', COUNT[0])
    # ------------------------------------------------------------ briar whips, thick where they leave the coat
    def whip(root_d, pts, r, kind=None, col='rose', R=.05, up=None):
        p0, n0 = K.hit(DC, unit(V(*root_d)), .6); bone = bone_at(p0)
        C = catmull([p0 - n0 * .02, p0 + n0 * .08, *[V(*p) for p in pts]], 28); G.tube(C, [r, r * .52, r * .26], 'stem', bone, seg=6)
        for i in range(4, 27, 2):
            T = unit(C[min(27, i + 1)] - C[i - 1]); o = unit(np.cross(T, rg.normal(0, 1, 3))); thorn(C[i] + o * r * .4, o, -T * rg.choice((-1., 1.)), rg.uniform(.042, .066), .0095, bone, 'thorn2')
        for i in (11, 17, 23):
            T = unit(C[i + 1] - C[i - 1]); o = unit(np.cross(T, V(0, 0, 1))) * (1 if rg.random() < .5 else -1); sprig(C[i], o + T * .6, V(0, .3, 1), rg.uniform(.052, .078), bone)
        e = C[-1]; T = unit(C[-1] - C[-3])
        if kind: rose(e + T * R * .1, V(*up) if up else T + V(0, .5, .3), R, kind, col, bone, p0[0] * 20)
        else: sprig(e, T, V(0, .3, 1), .06, bone)
    # three open roses to the front: one high, one crooked over his ear, one low and far out
    whip((.5, .8, -.5), [(.200, .810, -.150), (.290, .870, -.060), (.305, .865, .000)], .024, 'open', 'rose', .062, (.25, .45, .85))
    whip((-.4, .9, -.3), [(-.150, .760, -.110), (-.230, .780, .040), (-.165, .728, .140)], .022, 'open', 'wine', .058, (-.50, .50, .72))
    whip((.9, -.1, -.45), [(.330, .320, -.100), (.420, .310, -.020), (.445, .325, .040)], .021, 'open', 'rose', .052, (.45, .35, .82))
    whip((-.7, .5, -.6), [(-.310, .650, -.160), (-.450, .680, -.090), (-.500, .640, -.040)], .021, 'bud', 'apri', .038)
    whip((.1, .9, -.6), [(-.010, .790, -.220), (.040, .930, -.170), (.110, .975, -.110)], .022, 'bud', 'moon', .036)
    whip((.8, .5, -.5), [(.330, .590, -.170), (.450, .640, -.110), (.500, .590, -.060)], .020, 'bud', 'wine', .034)
    whip((-.9, -.1, -.5), [(-.310, .320, -.150), (-.430, .310, -.080), (-.460, .260, -.020)], .019, 'bud', 'rose', .034)
    for d, col, R in (((-.35, .9, -.45), 'rose', .032), ((-.75, .25, -.6), 'apri', .032), ((.45, .35, -.85), 'moon', .030), ((.1, .75, -.8), 'wine', .032)):
        p, n = K.hit(DC, unit(V(*d)), .6); c = p + n * .135; stalk(p - n * .01, c, (0, .02, 0), .011, bone_at(p), 1); rose(c, unit(n + V(0, .5, .6)), R, 'bud', col, bone_at(p), c[0] * 30)
    # one petal falling
    p0 = V(-.335, .490, .130); t = np.linspace(0, 1, 6); x = np.linspace(-1, 1, 5); W_ = .030 * np.interp(t, [0, .2, .6, .85, 1], [.2, .7, 1., .85, .3]); P = p0 + np.stack([x[None] * W_[:, None], -t[:, None] * .062 + .010 * x[None] ** 2, .030 * t[:, None] ** 2 + .012 * x[None] ** 2 + .018 * t[:, None] * x[None]], 2); G.sheet('roseL', P, 'veil1', V(0, .3, 1))
    spots = []
    def edge(d):
        q = onback(d)
        if q: spots.append((q[0], q[1], .066, bone_at(q[0]), 'qG' if rg.random() < .5 else 'qA', .9))
    rows(DC, .103, .114, edge); far_edge(spots)
if not GREY: bush()
finish_up(.0048, 14000, V(0, .60, -.14), .25)
