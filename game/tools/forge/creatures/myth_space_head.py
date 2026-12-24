"""VASTARYN, the head alone (face draft). A skull of its own: a closed face like a shield, narrow and still. The rim of the shield is the brow; it runs back into two horns like scythes whose points never touch.
Four eyes on one line: two look near, two look far. No lips, no nostrils."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import myth_form_kit as mf
from myth_form_kit import *
mf.VELV, mf.DEEP, mf.SOFT = X('#40346c'), X('#221a48'), X('#7466a8')
K = begin('myth_space_head', 2.0, (0, 2.5, 1.0)); K.L = K.S = 2.; W, b, B, h, e, c = K.W, K.b, K.b.bone, K.h, K._e, K._c; H = K.H; K.shade = (.46, .42, .66)
K.nb = V(0, .8, -1.2); K.nk = [V(0, 1.6, -.4)]
NK = [(0, -.10, -1.9), (0, .55, -1.45), (0, 1.45, -.75), (0, 2.25, -.05), h(0, .06, -.16)]
B('neck0', 'root', NK[0]); B('neck1', 'neck0', NK[1]); B('neck2', 'neck1', NK[2]); B('head', 'neck2', h(0, .02, -.16)); B('jaw', 'head', h(0, -.10, .02))
tube(K, NK, [.44, .36, .29, .25, .27], ['neck0', 'neck1', 'neck2', 'head'], .12); b.cap('neck1', V(.13, .30, -1.25), h(.085, -.06, -.10), .20, .10, .14); b.cap('neck1', V(0, .25, -1.10), h(0, -.10, -.02), .17, .07, .12)
# the skull: high round brain case, then one long still plane from the crown to the chin
e('head', (0, .11, -.10), (.135, .150, .23), .10); c('head', (0, .13, .06), (0, -.15, .25), .120, .074, .10); c('head', (0, -.12, .24), (0, -.262, .312), .070, .022, .07); e('head', (0, .22, -.02), (.085, .070, .16), .08)
RM = catmull(np.array([(.118, .172, .10), (.158, .070, .115), (.146, -.045, .150), (.090, -.165, .225), (.034, -.255, .295), (.0, -.300, .328)]), 22); RW = np.interp(np.linspace(0, 1, 22), [0, .3, .7, 1], [.034, .026, .022, .012])
for i in range(21): c('head', RM[i], RM[i + 1], RW[i], RW[i + 1], .034)      # the rim of the shield, one unbroken line from the brow to the chin
c('head', (.030, .115, .235), (.118, .165, .10), .020, .032, .035); HR = catmull(np.array([(.030, .118, .238), (.085, .150, .175), (.128, .190, .06), (.158, .270, -.10), (.205, .410, -.26), (.250, .560, -.35)]), 24); HW = np.interp(np.linspace(0, 1, 24), [0, .35, .7, 1], [.016, .036, .050, .044])
for i in range(23): c('head', HR[i], HR[i + 1], HW[i], HW[i + 1], .045)      # brow: from the middle outwards and back into the horn
c('head', (0, .285, .02), (0, .10, .245), .016, .014, .035); c('head', (0, .10, .245), (0, -.285, .345), .014, .007, .030)      # the keel, one line
e('jaw', (0, -.165, .155), (.058, .070, .120), .012); c('jaw', (0, -.17, .15), (0, -.250, .245), .046, .020, .012); e('head', (.095, -.03, .0), (.055, .115, .12), .07)
K.nz = .37; K.mz = (.1, .3); K.eyeout = .010; K.nos = []
plans.EYES['tear'] = [(-1., -.03), (-.60, .27), (-.10, .40), (.45, .33), (1.04, .10), (.52, -.20), (-.02, -.31), (-.60, -.22)]
K.look('tear', at=(.074, .022, .240), look=(.52, .06, .85), size=.088, tilt=27, lid=.009, slit=0, top='#ff9a3a', low='#ffe9b0'); K.look('tear', at=(.142, .108, .135), look=(.74, .10, .66), size=.044, tilt=36, lid=.006, slit=9, top='#ff9a3a', low='#ffe9b0')
def eye(x, y, shape, **k):
    far = k.get('slit') == 9; c_, m = hero._ep(x, y, shape, top='#b04a10' if not far else '#d88a3a', low='#f6b850' if not far else '#fff4d8', pupil='#120a2a', lash='#241a52', slit=0, iris=(.04, .02, .74), glow=.40 if not far else .8, spark=0, edge=.05); return pupil(alive(c_, m, x, y, iris=(.04, .02, .74), pupil=None, edge=.05), x, y, (.04, .02), (.17, .36) if not far else (.05, .30), '#120a2a')
hero._ep = hero.eye_paint; hero.eye_paint = eye; K.freeze()
# two scythes: the brow goes on into them
K.pal('horn', ['#3b2b78', '#8d7bd0', '#e9e0ff'], rough=.45)
K.horn([(.158, .270, -.10), (.205, .410, -.26), (.262, .600, -.37), (.318, .900, -.42), (.290, 1.200, -.30), (.170, 1.440, -.04)], [.040, .058, .080, .072, .044, .002], 'horn', ridge=0, flat=.42)
K.horn([(.135, -.045, .06), (.190, -.100, -.12), (.245, -.110, -.36), (.255, -.020, -.60), (.215, .130, -.78)], [.022, .040, .040, .026, .002], 'horn', ridge=0, flat=.5)
def nap(A, N, q, P, c, g):
    ax = np.abs(q[:, 0]); fl = noise3(np.c_[P[:, 0] * 110, P[:, 1] * 16 + P[:, 2] * 12, P[:, 2] * 90], 1., 3) - .5; ov = noise3(P, 1.6, 3) - .5; c = c * (1 + .26 * fl + .20 * ov)[:, None]; c = mix(c, X('#8f80c0'), smooth(.55, .85, fl + .5) * .16)      # nap
    rm = np.minimum(np.abs(ax - np.interp(-q[:, 1], [-.17, -.07, .045, .165, .255, .30], [.122, .160, .148, .092, .036, .008])), 9) ; fr = smooth(.02, .10, q[:, 2]) * smooth(.19, .15, q[:, 1]) * smooth(-.33, -.30, q[:, 1]); c = mix(c, X('#b0a4d6'), smooth(.026, .004, rm) * fr * .60)
    c = mix(c, X('#2a1f52'), np.exp(-((ax - .080) / .055) ** 2 - ((q[:, 1] - .035) / .065) ** 2) * smooth(.12, .2, q[:, 2]) * .55)      # the hollow the eyes lie in
    k = np.exp(-(ax / .030) ** 2) * smooth(-.30, .10, q[:, 1]) * smooth(-.05, .10, q[:, 1] + .3); cel = cracks(P, .034, 5, .3); st = smooth(.80, .93, cel[2]) * (cel[1] > .72) * np.exp(-(ax / .055) ** 2) * smooth(.05, .16, q[:, 1]); c = mix(c, X('#f4ecff'), st); g = g + X('#d8ccff') * st[:, None] * .9
    lgt = smooth(.1, -.75, N[:, 2]) * smooth(.25, -.35, q[:, 2]); c = mix(c, X('#c8a878'), lgt * .28); g = g + X('#ffcf90') * (lgt * .10)[:, None]; return c, g      # the day of the other land lies on neck and cheek
b.ell('neck1', (0, .55, -1.45), (.30, .52, .42), .2, rot(-38)) if 0 else None
T = catmull(np.array(NK), 60); tg = unit3(np.gradient(T, axis=0)); bk = np.stack([0 * tg[:, 0], tg[:, 2], -tg[:, 1]], 1); bk = bk * np.sign(bk[30, 1] + 1e-9)
def fold(t, q, P): c = mix(mix(np.tile(mf.DEEP, (len(t), 1)), mf.VELV, smooth(0, .5, t)), X('#b0a4d6'), smooth(.72, .98, t) * .8); c = c * (1 + .3 * (noise3(np.c_[P[:, 0] * 60, P[:, 1] * 60, P[:, 2] * 60], 1., 2) - .5))[:, None]; return c, 1., c * .04
u = np.linspace(0, 1, 60); hv = .34 * smooth(1.0, .80, u) * smooth(-.02, .25, u) + .02; sv = np.linspace(0, 1, 9); R_ = np.interp(u, np.linspace(0, 1, 5), [.44, .36, .29, .27, .29])
W.sheet(np.stack([T + bk * (R_ * .92 + hv * a_)[:, None] - tg * (.40 * hv * a_ ** 1.5)[:, None] + V(1, 0, 0) * (.085 * a_ ** 1.6 * np.sin(u * 21 + a_ * 1.2) * smooth(1., .85, u))[:, None] for a_ in sv]), fold, ['neck0', 'neck1', 'neck2', 'head'], 'fold', 160)
velvet(K, extra=nap); K.pose = dict(neck2=[0, .10, 0], head=[-.12, -.10, .03]); W.rough = {}; W.done(); K.save(res=.012, tris=70000)
