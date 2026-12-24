"""SKY 5, stage 1. PLUMUFFIN, plain, brown, round, and in the middle of a bow.
One idea: the bow comes first. It has nothing to show yet but one single teal feather at the throat, and it bows so deeply that nobody could miss it.
Clear mark of the family: the teal at the throat (one feather), the wire with the teal disc (a short curl on the rump), the dawn in the eye.
Power: that one feather. It is lit from inside, and a breath of sunrise comes off its tip.
Child: a brown ball of down with stub wings held out to the sides, rump up, head down, one foot already behind the other."""
import os; os.environ['STAGE'] = '1'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from chicks import *
GLOW = '#5fe8dc'
G_ = globals(); K = Bird('sky_05_s1'); b, B, pal, AIR = start(K, ('#fff2dc', '#ffd9b4', '#ffb9a6', '#f0a0b4'), .28); X_, UP_ = V(1, 0, 0), V(0, 1, 0); rg = np.random.default_rng(6)
pal('dn', ['#4c3020', '#875c3a', '#b98a58'], rough=.9, fluff=.10); pal('dn_b', ['#3a2418', '#6a4529', '#956a42'], rough=.9, fluff=.08); pal('dn_u', ['#7a5436', '#bd9060', '#ecd0a2'], rough=.9, fluff=.10); pal('dn_f', ['#6c4830', '#a87c50', '#d9b17e'], rough=.9, fluff=.10)
pal('gem', ['#04303c', '#0f9a94', '#3fdccb', '#a8fff0'], barbs=.25, glow=(.20, .60), rough=.45); pal('quill_', ['#33201a', '#5a3a28', '#8a6040'], barbs=.35, rib='#a87c50', rough=.7); pal('beak', ['#1c2630', '#3c5a68', '#7fa4ae', '#c4d8d6'], horn=.8, rough=.64); pal('claw', ['#4a4450', '#2c2832'], rough=.5)
pal('wire', ['#3a2418', '#2a3a40', '#15606a', '#17b8b0'], rough=.45); pal('disc', ['#17b8b0', '#5fe8dc', '#d8fff6'], glow=(.35, .60), rough=.4); pal('mistd', ['#fff2dc', '#ffdcc0', '#ffc0b4', '#f7a8c0'], glow=(.35, .25), rough=.9)
# ---- body: rump up, head down
K.H = H = 1.62; K.hc = hc = V(0, .520, .335); K.S, K.L = .6, .4; h = K.h; K.nk = [V(0, .56, .14), hc]; K.nb = V(0, .56, .12); K.tail = [V(0, .74, -.30), V(0, .86, -.42)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .600, -.120]); B('spine', 'hips', [0, .590, -.02]); B('chest', 'spine', [0, .570, .08]); B('neck', 'chest', [0, .560, .15]); B('head', 'neck', [0, .545, .22]); B('jaw', 'head', h(0, -.038, .07)); B('tail0', 'hips', [0, .700, -.270])
b.ell('hips', [0, .610, -.130], [.262, .235, .235], .09); b.ell('spine', [0, .585, -.010], [.268, .238, .230], .09); b.ell('chest', [0, .555, .110], [.232, .215, .200], .09); b.ell('tail0', [0, .720, -.285], [.090, .080, .090], .07)
e, cc = K._e, K._c; K.nz = .45
e('head', (0, .008, -.020), (.146, .136, .144), .05); e('head', (.052, -.038, .036), (.088, .076, .090), .05); e('head', (0, .040, .046), (.108, .080, .090), .05); cc('head', (0, .000, .095), (0, -.006, .146), .048, .030, .035); e('jaw', (0, -.036, .092), (.040, .022, .050), .03)
K.eyeball((.104, .006, .090), (.74, .06, .67), 7, .0640, 1.38, [(-1.04, -.12), (-.82, .32), (-.34, .56), (.22, .62), (.74, .48), (1.05, .12), (.88, -.42), (.42, -.77), (-.16, -.83), (-.70, -.60)], sink=.0, hollow=(1.32, 1.24, .60), lift=.40, rim=(.0040, .0064), deep=1., paint=iris(['#fff0b0', '#ffd468', '#ffa048', '#f0625c', '#a03a78', '#46246c'], rim='#1a0e1e', dark='#0c0812', pupil=.49, top=.44, size=1.06, window=.62))
# ---- stub wings held out to the sides, as for a curtain call
SH, HA = V(.195, .600, .050), V(.385, .560, -.060); [B('wa' + s_, 'chest', SH * V(q, 1, 1)) for q, s_ in ((-1, 'L'), (1, 'R'))]
b.cap('waR', SH - X_ * .04, lerp(SH, HA, .7), .074, .062, .06); b.ell('waR', HA, [.082, .050, .068], .05, rot(0, 0, -16))
claws = legs(K, [V(.105, .440, -.060), V(.128, .310, .030), V(.120, .175, -.070), V(.126, .040, .000)], [.074, .046, .0215, .0190], ((-34, .118, .0170), (3, .145, .0180), (38, .114, .0170), (180, .085, .0165)), foot=.0260, thigh=([.108, .410, -.040], [.080, .090, .085], .05))
K.freeze(); claws(.9)
# ---- bill: slim already
K.loft([(.026, .104), (.027, .150), (.020, .205), (.004, .255), (-.022, .296)], [(-.012, .104), (-.012, .150), (-.015, .205), (-.022, .254), (-.026, .295)], [.034, .030, .021, .012, .0015], 'beak', 'head', n=30, ridge=.22, seg=18); K.loft([(-.008, .090), (-.011, .150), (-.015, .200), (-.0245, .280)], [(-.034, .090), (-.036, .150), (-.034, .200), (-.0275, .281)], [.034, .029, .020, .0012], 'beak', 'jaw', n=20, seg=14, ridge=-.22)
for sg in (1, -1): K.hard2([h(sg * .0165, .0135, .150), h(sg * .0170, .0125, .160), h(sg * .0155, .0105, .170)], [.0022, .0042, .0008], 'claw', 'head', mirror=False, n=10, seg=7)
# ---- the one feather: long, broad, proud, and lit from inside; two very small ones stand guard
p, n = K.hit(h(0, -.050, .020), V(0, -.72, .70), .5); FD = unit(V(.06, -.80, .60)); K.quill(p - n * .015, FD, (0, .60, .80), .225, .056, 'gem', 'neck', 'petal', bend=.16, side=.03, camber=.34, mirror=False, m=15, nx=7); TIP = p + FD * .215 + V(0, .10, .13) * .16
for sg in (1, -1): q_, n_ = K.hit(h(sg * .020, -.046, .020), V(sg * .28, -.72, .66), .5); K.quill(q_ - n_ * .010, (sg * .34, -.78, .52), (0, .60, .80), .110, .028, 'gem', 'neck', 'petal', bend=.12, side=-.05 * sg, camber=.34, mirror=False, m=10, nx=5)
# ---- on the head one hair with a bead, on the rump one wire with its first disc, and three stub feathers
p, _ = K.hit(h(0, .05, -.030), V(0, 1, 0), .5); HR = [p - V(0, .012, 0), p + V(.004, .070, -.012), p + V(.010, .125, -.050), p + V(.014, .148, -.105)]; B('veilc1', 'head', p); K.hard2(HR, [.0052, .0042, .0034, .0028], 'wire', 'veilc1', mirror=False, n=24, seg=7); AIR.bead(HR[-1] + V(.001, .000, -.014), .0165, 'disc', 'veilc1', stretch=1.4, d=V(0, -.1, -1), n=8)
R0 = V(.012, .765, -.330); th = np.linspace(rad(200), rad(200 - 400), 30); rr = np.linspace(.115, .036, 30); CC = R0 + V(.075, .145, -.085); w1 = unit(V(.75, 0, -.55)); WR = [R0 + V(0, -.03, .03), R0] + [CC + w1 * np.cos(a) * r + UP_ * np.sin(a) * r for a, r in zip(th, rr)][::2]; B('veilt1', 'tail0', R0); K.hard2(WR, np.interp(np.linspace(0, 1, len(WR)), [0, .3, 1], [.0105, .0085, .0060]), 'wire', 'veilt1', mirror=False, n=80, seg=8); AIR.bead(WR[-1], .030, 'disc', 'veilt1', stretch=1.0, n=10)
for i, a in enumerate((-30, 0, 30)): d = unit(V(np.sin(rad(a)), 1.0, -.95)); K.quill(V(0, .725, -.300), d, (0, .7, 1), (.125, .160, .125)[i], .034, 'quill_', 'tail0', 'petal', bend=.08, camber=.30, mirror=False, m=9, nx=5)
fd = unit(HA - SH); fn = V(0, .15, -1.)
for i, a in enumerate((-4, 26, 56, 84)): d = unit(fd * np.cos(rad(a)) + fn * np.sin(rad(a))); K.quill(HA + d * .050, d, (.1, 1, .1), (.110, .125, .118, .095)[i], .0260, 'quill_', 'waR', 'petal', bend=-.04, side=.05, camber=.28, m=9, nx=5)
K.lay()
# ---- a breath of sunrise from the tip of the feather
B('veil1', 'neck', TIP); AIR.band(catmull([TIP, TIP + V(-.02, -.030, .060), TIP + V(-.085, -.020, .110), TIP + V(-.150, .045, .110), TIP + V(-.170, .120, .060)], 40), V(.3, .5, .8), np.array([.010, .030, .040, .034, .010]), 'veil1', e0=.18, e1=.36, edge=.30, streaks=1., ends=(.10, .55), nx=9, m=34, pal='mistd')
# ---- down
eb = K.ball; EO = eb['c'] + eb['d'] * eb['R']; hd = lambda P: np.linalg.norm(P - hc, axis=1) < .270; BK = h(0, -.005, .130)
el = lambda P: (np.hypot((P - EO) @ eb['u'] / eb['z'] / 1.10, ((P - EO) @ eb['v'] / eb['z'] + .06) / np.where((P - EO) @ eb['v'] > 0, .98, .92)) - 1.) * eb['z']; near = lambda P: np.maximum(0, np.minimum(el(P), np.linalg.norm(P - BK, axis=1) - .034 * H))
def keep(P, N): return (el(P) > .004) & (np.linalg.norm(P - BK, axis=1) > .036 * H) & (P[:, 1] > .285) & ~((P[:, 1] < .40) & (N[:, 1] < -.75) & (P[:, 0] < .05))
def flow(P, N):
    f = np.where(hd(P)[:, None], unit3(P - h(0, .0, .17)) + V(0, .05, -.60), V(0, -.55, -1.) + N * V(.4, .2, 0)); w = (P[:, 0] > .265) & (P[:, 1] > .48) & ~hd(P); f[w] = fd + V(0, -.1, -.25); return f
down(K, keep, lambda P, N: np.where(hd(P), lerp(.026, .062, smooth(.01, .15, near(P))), np.where((P[:, 0] > .27) & ~hd(P), .052, .080)), lambda P, N: np.where(hd(P), lerp(.0125, .0240, smooth(.01, .14, near(P))), np.where((P[:, 0] > .27) & ~hd(P), .0195, .0250)), lambda P, N: np.where(hd(P) & (near(P) < .09), 'dn_f', np.where(N[:, 1] < -.30, 'dn_u', np.where((N[:, 1] > .55) | (N[:, 2] < -.45), 'dn_b', 'dn'))),
     lambda P, N: np.where((P[:, 0] > .262) & (P[:, 1] > .48) & ~hd(P), 'waR', np.where(hd(P) & (P[:, 2] > .20), 'head', np.where(P[:, 2] > .14, 'neck', np.where(P[:, 2] > .05, 'chest', np.where((P[:, 1] < .42) & (P[:, 0] > .04), 'baR', np.where(P[:, 2] > -.06, 'spine', 'hips')))))), (0, .24, -.46), (.52, .98, .62), flow=flow, lift=lambda P, N: np.where(near(P) < .05, .14, .40), width=.36, sway=.42)
# ---- skin
def shanks(A, N, q, P): return smooth(.300, .265, A[:, 1]), ramp(['#15131c', '#235662', '#3f7c84'], np.clip(A[:, 1] / .28, 0, 1)), 0.
K.coat('#5a3a24', '#936840', '#d8b080', 'feather', .035, marks=[shanks, K.m_lid('#120a0e', .0014, .0036, .7)], sizef=lambda p: np.where(p[:, 1] < .30, .018, .028), tone=.10, gap=.2)
K.shade = (.92, .80, .84); K.lift = 0.; K.pose = dict(hips=[.02, .0, .03], neck=[-.02, .04, 0], head=[-.20, .14, .10], waR=[0, 0, .22], waL=[0, 0, -.10], baL=[.30, 0, .04], bdL=[-.10, 0, -.04]); K.alive = .05
from wonder import wonder
wonder(K, ends=[AIR.fade], into='light', trace='light', colors=['#17b8b0', '#ffdcc0', '#fffaf0'], power=tuple(p + FD * .12), reach=.26)
from solid import solid
solid(K)
K.save(tris=16000)
