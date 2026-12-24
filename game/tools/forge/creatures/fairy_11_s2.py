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
K = Lit('fairy_11_s2'); G = Glow(K); b = K.b; B = b.bone; h = K.h; c_, e_ = K._c, K._e; rg = np.random.default_rng(112)
# ================================================================ the body: narrow, on legs that are too long for it
H = K.H = .80; K.S, K.L = .50, .20; K.alive = .05; K.shade = (.80, .66, .66); HC = K.hc = V(0, .715, .085); K.nk = [V(0, .600, .010), V(0, .650, .040)]; K.nb = K.nk[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .38, -.02]); B('spine', 'hips', [0, .46, -.04]); B('chest', 'spine', [0, .54, -.01]); B('neck', 'chest', K.nk[0]); B('head', 'neck', h(0, -.13, -.07)); B('jaw', 'head', h(0, -.10, .03))
b.ell('hips', [0, .405, -.015], [.112, .098, .105], .06); b.ell('spine', [0, .485, -.050], [.128, .130, .112], .07); b.ell('chest', [0, .562, .012], [.122, .098, .105], .06); b.cap('neck', [0, .575, .000], h(0, -.07, -.04), .082, .095, .06)
BK = [V(.075, .390, -.010), V(.140, .258, .062), V(.138, .088, -.028), V(.180, .030, .110)]; FR = [V(.100, .580, .010), V(.232, .540, .025), V(.342, .545, .085), V(.425, .588, .112)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.cap('baR', BK[0], BK[1], .066, .040, .030); b.cap('bbR', BK[1], BK[2], .036, .024, .012); b.cap('bcR', BK[2], BK[3] + V(0, .004, -.040), .024, .027, .012)
for dx, dz, r in ((-.040, -.004, .022), (.004, .026, .026), (.046, -.006, .022)): b.cap('bcR', BK[3] + V(0, .000, -.050), BK[3] + V(dx, -.006, dz), r * .95, r, .008)
b.cap('faR', FR[0], FR[1], .046, .032, .030); b.cap('fbR', FR[1], FR[2], .030, .025, .010); ax_ = unit(FR[3] - FR[2]); b.ell('fcR', lerp(FR[2], FR[3], .75), [.046, .050, .028], .012, align(ax_))
PAW = lerp(FR[2], FR[3], .85); FING = [(V(.30, 1, .10), .070), (V(.85, .55, .12), .078), (V(1, -.05, .12), .070)]
for d_, L_ in FING: b.cap('fcR', PAW, PAW + unit(d_) * L_, .0180, .0145, .006)
head_and_face(.060, 1.05)
K.claws = []; K.nos = []; K.tail = [V(0, .38, -.2), V(0, .38, -.3)]; K.nline = catmull([V(0, .54, 0), *K.nk, h(0, 0, -.03)], 60); K.bline = catmull([K.nk[0], V(0, .46, -.07), V(0, .39, -.12)], 60); K.freeze()
def body_colour(A, N, q, P, w):
    y = A[:, 1]; c = ramp(['#46301f', '#644830', '#846444', '#a48460', '#bc9e76'], (y - .05) / .65 + .14 * w + .10 * N[:, 1])
    arm = smooth(.007, -.007, field(ARMS, A) - field(BODY, A))
    bel = smooth(1.20, .75, np.linalg.norm((A - V(0, .48, .10)) / V(.10, .17, .09), axis=1) + .5 * w) * (1 - arm); c = mix(c, ramp(['#dcb084', '#f2d6ae', '#fde9ca'], (y - .34) / .28 + .2 * w), bel)
    bk = np.maximum(smooth(-.01, -.07, A[:, 2] - .09 * smooth(.07, .16, A[:, 0])), smooth(.02, -.03, q_spine(P))) * smooth(.30, .36, y); c = mix(c, ramp(['#2e2816', '#40381e', '#545028'], (y - .3) / .5 + .2 * w), bk * .9)
    paw = np.maximum(arm * smooth(.125, .075, np.linalg.norm(A - FR[3], axis=1)), smooth(.085, .040, y)); c = mix(c, ramp(['#8a4e40', '#b87460', '#d8988a'], .5 + .4 * N[:, 1] + .6 * w), paw)
    return c, paw, bel
colours()
for d_, L_ in FING:
    a_ = PAW + unit(d_) * (L_ + .010); G.tube([a_, a_ + unit(d_) * .016, a_ + unit(d_) * .028 + V(0, -.006, 0)], [.0070, .0052, .0008], 'claw', 'fcR', n=4, seg=5, mirror=True)
for dx, dz in ((-.040, -.004), (.004, .026), (.046, -.006)):
    q_ = BK[3] + V(dx, -.006, dz + .020); G.tube([q_ - V(0, 0, .006), q_ + V(dx * .1, -.004, .014), q_ + V(dx * .15, -.016, .024)], [.0080, .0060, .0008], 'claw', 'bcR', n=5, seg=5, mirror=True)
# one eye a little narrowed: a lid on his right eye only
def lid_one():
    d_ = K.dec[0]; p = catmull([(x, y, 0) for x, y in ((-1.0, .10), (-.72, .50), (-.16, .66), (.50, .52), (1.0, .26))], 14)[:, :2]; o = K.ep + (d_['u'] * p[:, :1] + d_['v'] * p[:, 1:]) * d_['z']; o = K.drop(b.arrays(), o, K.ed) + K.ed * .004; w_ = np.sin(np.pi * np.linspace(.08, .92, 14)) ** .7
    K.pal('lid', ['#9a7b58'], rough=.9); G.tube(o * V(-1, 1, 1), .0115 * w_ + .002, 'lid', 'head', seg=7)
lid_one()
# ================================================================ the pose is built in: feet wide, arms out; only the chest comes out and the head goes in
K.pose = dict(chest=[D(-7), D(2), D(-3)], neck=[D(6), 0, 0], head=[D(8), D(10), D(-7)], eaR=[D(-20), 0, D(-24)], eaL=[D(-16), 0, D(20)], faR=[0, 0, D(6)], faL=[0, 0, D(5)])
plants()
def bush():
    B('veil1', 'chest', (-.30, .66, .12))
    # ------------------------------------------------------------ tousled spines: every one its own way
    DC = V(0, .49, -.05)
    def onhead(d):
        p, n = K.hit(HC, d, .45); q = (p - HC) / H
        if q_spine(p[None])[0] > -.004 or (q[1] < .012 and q[2] > -.075) or q[1] < -.10 or np.linalg.norm(p - EC * V(np.sign(p[0]), 1, 1)) < .060 * H: return
        front = smooth(-.08, .03, q[2]); one(p, n + rg.normal(0, .32, 3), rg.uniform(.055, .100) + .015 * (1 - front), .0095, 'head', 'spG' if rg.random() < .5 else 'spA', rg.uniform(.5, 1.1))
    rows(HC, .027, .032, onhead)
    AR = ARMS
    def onback(d, gap=.006):
        p, n = K.hit(DC, d, .6); x = abs(p[0])
        if p[1] < .345 or p[2] > -.030 + .09 * smooth(.07, .13, x) * smooth(.60, .46, p[1]) or np.linalg.norm((p - HC) / H) < .232 or field(AR, p[None] * V(np.sign(p[0]) if p[0] else 1, 1, 1))[0] < gap: return None
        return p, n
    def back(d):
        q = onback(d)
        if q: one(q[0], q[1] + rg.normal(0, .40, 3), rg.uniform(.085, .165), .0110, 'spine' if q[0][1] > .44 else 'hips', 'spG' if rg.random() < .6 else 'spA', rg.uniform(.5, 1.3))
    rows(DC, .033, .037, back)
    for sg, sd in ((1, 'R'), (-1, 'L')):      # a few on the upper arms
        for i, t in enumerate(np.linspace(.05, .95, 7)):
            for j in range(3):
                c0 = lerp(FR[0], FR[1], t); o = unit(V(0, np.cos(j * .9 - .9), -.6 - np.sin(j * .5)) + rg.normal(0, .25, 3)); pp, n = K.hit(c0, o, .12); one(pp * V(sg, 1, 1), o * V(sg, 1, 1), rg.uniform(.050, .085), .0085, 'fa' + sd, 'spG', .5)
    print('spines', COUNT[0])
    # ------------------------------------------------------------ briar whips, arching out to all sides, too long for him
    def whip(root_d, pts, r, kind=None, col='rose', R=.05):
        p0, n0 = K.hit(DC, unit(V(*root_d)), .6); bone = 'chest' if p0[1] > .50 else 'spine'
        C = catmull([p0 - n0 * .01, *[V(*p) for p in pts]], 26); G.tube(C, [r, r * .75, r * .30], 'stem', bone, seg=5)
        for i in range(3, 25, 2):
            T = unit(C[min(25, i + 1)] - C[i - 1]); o = unit(np.cross(T, rg.normal(0, 1, 3))); thorn(C[i] + o * r * .5, o, -T * rg.choice((-1., 1.)), rg.uniform(.040, .062), .0085, bone, 'thorn2')
        for i in (8, 13, 18, 22):
            T = unit(C[i + 1] - C[i - 1]); o = unit(np.cross(T, V(0, 0, 1))) * (1 if rg.random() < .5 else -1); sprig(C[i], o + T * .6, V(0, .3, 1), rg.uniform(.055, .082), bone)
        e = C[-1]; T = unit(C[-1] - C[-3])
        if kind: rose(e + T * R * .15, unit(T * .5 + V(0, .5, .75)) if kind == 'open' else T + V(0, .5, .2), R, kind, col, bone, p0[0] * 20)
        else: sprig(e, T, V(0, .3, 1), .06, bone)
    whip((.6, .5, -.6), [(.215, .730, -.190), (.370, .815, -.150), (.470, .770, -.070), (.505, .670, -.030)], .014, 'bud', 'apri', .038)
    whip((.4, .9, -.4), [(.150, .880, -.190), (.250, 1.010, -.130), (.360, 1.020, -.070)], .013, 'open', 'rose', .056)
    whip((-.1, .9, -.5), [(-.020, .900, -.230), (.040, 1.050, -.190), (.130, 1.095, -.120)], .012, 'bud', 'moon', .034)
    whip((-.6, .8, -.3), [(-.190, .820, -.190), (-.330, .950, -.140), (-.450, .930, -.050), (-.490, .860, -.010)], .014)
    whip((-.7, .1, -.7), [(-.240, .520, -.210), (-.390, .470, -.130), (-.450, .360, -.060)], .012, 'bud', 'wine', .034)
    whip((.7, -.2, -.6), [(.230, .400, -.220), (.360, .420, -.180), (.450, .360, -.110)], .011, 'bud', 'rose', .034)
    # ------------------------------------------------------------ half of the buds are open: three small roses, the rest still shut
    def onstem(d, kind, col, R, out, up=(0, .5, .6)):
        p, n = K.hit(DC, unit(V(*d)), .6); c = p + n * out; bone = 'chest' if p[1] > .50 else 'spine'
        stalk(p - n * .01, c, (0, .02, 0), .010, bone, 2); rose(c, unit(n + V(*up)), R, kind, col, bone, c[0] * 30)
    onstem((-.70, .80, -.05), 'open', 'wine', .058, .250); onstem((.85, .45, -.10), 'open', 'rose', .052, .270)
    for d, col, R in (((-.35, .9, -.35), 'rose', .036), ((.8, .5, -.2), 'wine', .032), ((-.8, .1, -.45), 'apri', .034), ((.1, .5, -.85), 'apri', .040), ((-.45, -.2, -.85), 'moon', .030), ((.45, .85, -.55), 'moon', .030)): onstem(d, 'bud', col, R, .125)
    # one petal falling
    p0 = V(-.335, .600, .120); t = np.linspace(0, 1, 6); x = np.linspace(-1, 1, 5); W_ = .030 * np.interp(t, [0, .2, .6, .85, 1], [.2, .7, 1., .85, .3]); P = p0 + np.stack([x[None] * W_[:, None], -t[:, None] * .062 + .010 * x[None] ** 2, .030 * t[:, None] ** 2 + .012 * x[None] ** 2 + .018 * t[:, None] * x[None]], 2); G.sheet('roseL', P, 'veil1', V(0, .3, 1))
    spots = []
    def edge(d):
        q = onback(d)
        if q: spots.append((q[0], q[1], .060, 'spine' if q[0][1] > .44 else 'hips', 'qG' if rg.random() < .5 else 'qA', .9))
    rows(DC, .058, .062, edge); far_edge(spots)
if not GREY: bush()
finish_up(.0048, 14000, V(0, .72, -.15), .25)
