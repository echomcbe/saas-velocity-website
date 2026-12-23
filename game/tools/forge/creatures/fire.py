"""FIRE. THE TYRANT SUN. An ancient obsidian dragon with a furnace inside it: ember-veined tattered wings, a wildfire mane and a crown of horns.
fire.py out.glb [tex]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import beastlib as L; from beastlib import *
import kit as _kit, forge as _forge, functools
_kit.write_glb = functools.partial(_forge.write_glb, quality=74)
name = 'fire'; out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
K = L.init(name); X = hexc; r_ = K.r
GLOW = '#c8300a'  # backdrop light
# materials: 1 claw, 2 fang, 3 orange flame, 4 ember eye, 5 wing finger, 6 faceted face and spine plate, 7 horn, 8 crimson flame, 9 gold-hot flame
# ================= body: a heavy crouched reptile, built muscle by muscle (rest pose: symmetrical, standing)
b = K.b; UP = V(0, 1, 0); B = b.bone
b_c = lambda bn, a, c, ra, rb=None, k=.05: b.cap(bn, a, c, ra, rb, k)
b_e = lambda bn, c, rr, k=.05, R=None: b.ell(bn, c, rr, k, R)
NK = [V(0, 1.28, .58), V(0, 1.64, 1.05), V(0, 2.14, 1.16), V(0, 2.44, 1.52)]                     # neck S
T = [V(0, 1.02, -.78), V(0, .82, -1.32), V(0, .52, -1.90), V(0, .30, -2.52), V(0, .20, -3.14), V(0, .26, -3.70)]  # tail
SH, EL, WR, FT = V(.30, 1.20, .50), V(.66, .72, .34), V(.60, .24, .66), V(.62, .085, .74)
HP, KN, HK, HF = V(.27, 1.02, -.52), V(.60, .72, -.10), V(.55, .32, -.72), V(.60, .085, -.44)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.02, -.50]); B('spine', 'hips', [0, 1.06, -.06]); B('chest', 'spine', [0, 1.12, .32]); B('neck', 'chest', NK[0]); pp = 'hips'
for i in range(5): pp = B(f'tail{i}', pp, T[i])
for q_s, c_ in ((-1, 'L'), (1, 'R')):
    m_ = V(q_s, 1, 1); B('fa' + c_, 'chest', SH * m_); B('fb' + c_, 'fa' + c_, EL * m_); B('fc' + c_, 'fb' + c_, WR * m_); B('ba' + c_, 'hips', HP * m_); B('bb' + c_, 'ba' + c_, KN * m_); B('bc' + c_, 'bb' + c_, HK * m_)
# trunk: huge deep chest, heavy belly, crocodile hips
b_e('chest', [0, 1.10, .40], [.40, .46, .46], .12); b_e('chest', [0, .91, .55], [.25, .29, .30], .10); b_c('spine', [0, 1.02, .22], [0, .99, -.36], .355, .30, .14); b_e('spine', [0, .90, -.05], [.30, .27, .42], .12); b_e('hips', [0, 1.02, -.52], [.37, .30, .36], .11)
b_e('chest', [.20, 1.40, .42], [.17, .19, .26], .07, rot(-20, 0, 22))        # shoulder hump
b_e('chest', [.17, .98, .74], [.17, .22, .14], .045, rot(8, 25, 0))           # pectoral slab
b_e('hips', [.24, 1.17, -.52], [.11, .11, .24], .06)
for i in range(10): z_ = .50 - i * .125; b_e('chest' if i < 3 else 'spine' if i < 7 else 'hips', [0, float(np.interp(z_, [-.6, -.1, .4, .6], [1.30, 1.35, 1.57, 1.55])), z_], [.050, .055, .085], .06)
# neck: a tree trunk at the shoulders, thinner behind the skull
b.chain(['neck'] * 3, NK, [.340, .265, .225, .205], .07); b_c('chest', [0, 1.14, .48], [0, 1.48, .86], .37, .26, .11)
b_c('neck', [.20, 1.42, .48], [.075, 1.88, 1.05], .120, .085, .07)               # great neck cords
b_c('neck', [.09, 1.36, .86], [.075, 1.94, 1.25], .085, .060, .05); b_c('neck', [.075, 1.94, 1.23], [.085, 2.36, 1.60], .062, .065, .045)
# tail: as thick as the hips at the root
b.chain([f'tail{min(i, 4)}' for i in range(6)], [V(0, 1.04, -.62)] + T[1:], [.285, .215, .150, .102, .064, .030], .09)
b_c('tail0', [.13, .96, -.70], [.05, .74, -1.40], .13, .075, .07)
# forelegs: massive, bent, elbows thrown out
b_e('chest', [.36, 1.22, .46], [.14, .22, .19], .06, rot(-22, 0, 30))         # deltoid
b_c('faR', SH, EL, .165, .098, .05); b_e('faR', lerp(SH, EL, .45) + V(.03, .0, -.07), [.095, .17, .11], .035, rot(20, 0, 38)); b_e('faR', lerp(SH, EL, .40) + V(.03, .02, .07), [.080, .15, .085], .030, rot(20, 0, 38))
b_e('fbR', EL + V(.01, 0, -.035), [.085, .085, .095], .025); b_c('fbR', EL, WR, .095, .066, .03); b_e('fbR', lerp(EL, WR, .28) + V(.012, 0, .01), [.110, .165, .112], .035, rot(-40, 0, -6)); b_e('fcR', WR, [.082, .074, .082], .022); b_c('fcR', WR, FT + V(0, .02, 0), .072, .082, .025)
# hind legs: folded and coiled
b_e('baR', lerp(HP, KN, .36) + V(.0, .0, -.02), [.175, .30, .215], .06, rot(-46, 0, 16)); b_e('baR', lerp(HP, KN, .55) + V(.02, -.02, -.10), [.11, .22, .12], .035, rot(-55, 0, 12))
b_c('baR', HP, KN, .20, .105, .06); b_e('bbR', KN, [.092, .095, .092], .025); b_c('bbR', KN, HK, .092, .060, .03); b_e('bbR', lerp(KN, HK, .26) + V(0, -.01, -.035), [.098, .11, .17], .03, rot(-34, 0, 0)); b_e('bcR', HK, [.068, .072, .072], .018); b_c('bcR', HK, HF + V(0, .02, 0), .062, .074, .022)
# feet: four long reptile fingers and a thumb, each with a hooked talon
TALON = []
def foot(bn, c_, spec):
    for ang, L_, rad in spec:
        d = V(np.sin(ang), 0, np.cos(ang)); a0 = c_ + d * .02 + V(0, .012, 0); k1 = c_ + d * L_ * .52 + V(0, .040, 0); k2 = c_ + d * L_ * .90 + V(0, -.028, 0)
        b_c(bn, a0, k1, rad, rad * .80, .022); b_c(bn, k1, k2, rad * .84, rad * .62, .012); b_e(bn, k1, [rad * .92] * 3, .010); TALON.append((bn, k2, d, rad))
foot('fcR', FT, ((-.75, .23, .043), (-.20, .30, .050), (.33, .30, .050), (.95, .24, .043), (-2.35, .15, .040)))
foot('bcR', HF, ((-.60, .24, .048), (-.05, .32, .056), (.52, .29, .052), (1.10, .20, .042), (-2.75, .16, .042)))
for bn, k2, d, rad in TALON:
    K.hard([k2 - d * .02 + V(0, .008, 0), k2 + d * rad * 1.5 + V(0, .022, 0), k2 + d * rad * 2.6 + V(0, -.012, 0), k2 + d * rad * 2.9 + V(0, -.068, 0)], [rad * .66, rad * .50, rad * .28, .002], 1, bn, n=12, seg=9)
# ---- wing arms
wa = V(.24, 1.52, .36); el = wa + V(.98, .98, -.30); wr = el + V(.84, 1.08, .40)
wingb(wa, el, wr)
b_e('chest', wa + V(.02, -.06, -.03), [.14, .16, .22], .08, rot(-24, 0, 36)); b_c('waR', wa - V(.02, .06, 0), el, .185, .098, .06); b_e('waR', lerp(wa, el, .34), [.14, .40, .16], .04, rot(-13, 0, -36)); b_e('wbR', el, [.112] * 3, .03); b_c('wbR', el, wr, .106, .070, .03); b_e('wbR', lerp(el, wr, .28), [.112, .29, .118], .035, rot(19, 0, -27)); b_e('wcR', wr, [.095] * 3, .025)
# ================= head: a skull that could swallow a horse
H = 1.52; K.H = H; K.hc = NK[3] + V(0, .11, .24); h = K.h
b.bone('head', 'neck', h(0, -.07, -.10)); b.bone('jaw', 'head', h(0, -.10, -.01))
E = lambda bn, c, rr, k=.03, R=None: b.ell(bn, h(*c), np.array(rr) * H, k * H, R)
C = lambda bn, a, c, ra, rb, k=.03: b.cap(bn, h(*a), h(*c), ra * H, rb * H, k * H)
E('head', (0, .0, -.02), (.178, .150, .205), .08)
C('head', (0, .000, .12), (0, -.030, .640), .104, .050, .045)
C('head', (.056, -.038, .12), (.033, -.058, .640), .062, .028, .025)
C('head', (.036, .072, .22), (.165, .095, .09), .036, .050, .035)
C('head', (.040, .045, .24), (.030, .000, .56), .034, .022, .025)
E('head', (.128, -.050, .02), (.078, .100, .130), .045)
E('head', (.036, .000, .630), (.032, .030, .042), .018)
b.cut('head', h(.054, .002, .655), np.array([.016, .010, .030]) * H, .007 * H, rot(0, 30, 0))
C('jaw', (.108, -.130, .03), (.032, -.300, .520), .060, .022, .028); C('jaw', (0, -.185, .04), (0, -.325, .530), .068, .026, .035); E('jaw', (.095, -.140, .02), (.066, .094, .095), .028)
C('neck', (.07, -.14, -.05), (.08, -.26, -.20), .060, .080, .06)
# ================= face armour: faceted obsidian, hard planes
P_ = lambda pts: np.array([h(*p) for p in pts])
def plate_(pts, bone='head', sym=False, mirror=True): K.hull(P_(pts), bone, mirror, sym)
def blade_(pts, wid, th, bone='head', up=(0, 1, 0), mirror=True, n=8, mat_glow=0): K.blade([h(*p) for p in pts], np.array(wid) * H, th * H, bone, up, n, mirror, jit=.04)
plate_([(0, .150, .14), (.066, .120, .17), (0, .105, .31), (.046, .060, .33), (0, .072, .46), (.030, .030, .48), (0, .045, .52), (.040, .050, .16), (.030, .000, .42)], sym=True)   # bridge keel
plate_([(0, .045, .50), (.040, .030, .52), (0, .058, .600), (.036, .018, .640), (0, .012, .700), (.022, -.012, .670), (0, -.085, .712), (.020, -.020, .62), (0, -.01, .52)], sym=True)   # hooked beak
blade_([(0, .040, .545), (0, .105, .535), (0, .155, .490), (0, .190, .425)], (.022, .026, .016, .002), .016, up=(0, 0, 1), mirror=False)   # nose horn
plate_([(.040, .026, .500), (.066, .000, .505), (.052, -.050, .640), (.088, -.040, .420), (.100, -.070, .300), (.078, .040, .300), (.046, .034, .340), (.066, -.058, .50)])
plate_([(.092, .026, .310), (.128, -.015, .265), (.122, -.078, .240), (.156, -.065, .100), (.148, -.012, .120), (.092, -.052, .310)])
# brow: heavy hood over the eye running back into a blade
plate_([(.018, .090, .335), (.016, .128, .250), (.064, .082, .330), (.095, .142, .215), (.148, .085, .240), (.185, .150, .110), (.212, .085, .130), (.142, .072, .180), (.050, .062, .27)])
blade_([(.150, .108, .160), (.215, .140, .030), (.255, .185, -.110), (.270, .265, -.255)], (.040, .044, .028, .003), .019)
# cheek blades in three ranks
blade_([(.120, -.050, .250), (.195, -.042, .095), (.262, -.045, -.070), (.330, -.005, -.260)], (.020, .048, .038, .002), .020)
blade_([(.135, -.095, .150), (.192, -.130, .015), (.245, -.158, -.110), (.320, -.150, -.290)], (.024, .044, .030, .002), .018)
blade_([(.125, -.125, .065), (.158, -.200, -.020), (.185, -.262, -.110), (.245, -.300, -.250)], (.024, .034, .022, .002), .015)
plate_([(.140, .070, .120), (.190, .105, .035), (.205, .025, .015), (.180, -.015, .100), (.165, .095, -.050), (.190, -.010, -.070), (.100, .130, .045)])
# lower jaw armour, chin spikes, jaw frill
plate_([(.100, -.095, .045), (.126, -.150, .030), (.084, -.205, .190), (.074, -.258, .200), (.046, -.318, .500), (.040, -.350, .480), (.020, -.378, .535), (.080, -.165, .060), (.056, -.305, .34)], 'jaw')
blade_([(0, -.350, .500), (0, -.400, .440), (0, -.450, .365), (0, -.480, .260)], (.028, .030, .018, .002), .020, 'jaw', up=(0, 0, 1), mirror=False)
blade_([(.040, -.320, .340), (.052, -.385, .270), (.062, -.420, .190), (.070, -.430, .100)], (.022, .024, .014, .002), .012, 'jaw', up=(0, 0, 1))
blade_([(.080, -.215, .060), (.122, -.272, -.040), (.150, -.300, -.150), (.195, -.295, -.280)], (.024, .032, .020, .002), .012, 'jaw')
# ---- eyes: burning slivers in black sockets
def on_head(d, off=0.):
    p, nn = K.on(h(0, 0, 0), V(*d), .6); return p + nn * off * H
ea, em_, eb = on_head((.36, -.035, .90), .010), on_head((.55, .085, .80), .022), on_head((.80, .210, .55), .014)
K.hard([ea, lerp(ea, em_, .55), em_, eb, eb + (eb - em_) * .25], np.array([.002, .012, .015, .009, .001]) * H, 4, 'head', n=16, seg=10, up=(0, 0, 1))
pm = lerp(ea, em_, .9) + unit(V(.55, .05, .83)) * .013 * H
K.hard([pm + V(.002, .015, 0) * H, pm + V(0, .0, .003) * H, pm - V(.002, .015, 0) * H], np.array([.001, .0036, .001]) * H, 6, 'head', n=8, seg=6, up=(0, 0, 1))
EC = [ea, em_, eb]
# ---- rows of teeth seated in the gums
def tooth(z, x, yc, ln, rad, low, bn, lean=.0):
    d_ = V(0, 1 if low else -1, 0); p, _ = K.on(h(x, yc, z), d_, .3); s_ = d_[1]
    K.hard([p - d_ * .022 * H, p + V(.012 * (x > .03), s_ * ln * .52, -lean * .3 + .006) * H, p + V(.006 * (x > .03), s_ * ln, -lean) * H], np.array([rad, rad * .64, .0007]) * H, 2, bn, n=12, seg=8, up=(0, 0, 1))
up_y = lambda z: -.040 - .020 * (z - .12) / .52; lo_y = lambda z: -.150 - .165 * (z - .08) / .44
for z, ln, rd in ((.625, .085, .014), (.570, .175, .024), (.505, .068, .013), (.450, .055, .012), (.390, .108, .018), (.330, .066, .013), (.275, .070, .013), (.220, .052, .011), (.170, .040, .009)):
    tooth(z, float(np.interp(z, [.12, .64], [.085, .030])), up_y(z), ln, rd, False, 'head', .02)
for z, ln, rd in ((.515, .120, .018), (.455, .058, .011), (.400, .048, .010), (.345, .085, .014), (.285, .052, .011), (.230, .060, .012), (.175, .042, .009), (.125, .030, .008)):
    tooth(z, float(np.interp(z, [.08, .52], [.078, .024])), lo_y(z), ln, rd, True, 'jaw', .015)
tooth(.630, .006, up_y(.63), .05, .010, False, 'head'); tooth(.535, .008, lo_y(.53), .05, .010, True, 'jaw')
# fire in the throat: a licking tongue of flame
K.hard([h(0, -.150, .02), h(0, -.190, .15), h(0, -.235, .28), h(0, -.225, .40), h(0, -.175, .49)], np.array([.052, .042, .028, .012, .001]) * H, 9, 'jaw', False, n=24, seg=8, up=(0, 1, 0))
# ================= crown of horns: one great pair, then smaller and smaller
def horn_(pts, rad, ridge=.06, rn=13, flat=.72, mat=7, bone='head', n=56):
    v, f, s = sweep([h(*p) for p in pts], np.array(rad) * H, n=n, seg=12, up=(1, 0, 0), ridge=ridge, rn=rn); K.parts.append((flatten((v, f, s), flat), mat, bone, True))
horn_([(.085, .105, -.020), (.190, .235, -.200), (.295, .285, -.470), (.400, .345, -.740), (.485, .490, -.960), (.530, .720, -1.050), (.515, .930, -.980)], (.094, .092, .078, .062, .042, .022, .001), .065, 15, n=60)
horn_([(.140, .040, -.050), (.285, .075, -.190), (.430, .050, -.360), (.560, .090, -.520), (.615, .210, -.660)], (.058, .052, .036, .019, .001), .06, 10, n=34)
for a_, m_, e_, r0 in (((.150, -.030, -.040), (.300, -.085, -.200), (.400, -.065, -.390), .036), ((.140, -.095, -.010), (.270, -.180, -.130), (.355, -.185, -.300), .030), ((.130, -.150, .030), (.225, -.255, -.050), (.290, -.285, -.190), .024),
                      ((.050, .135, -.070), (.080, .220, -.180), (.105, .330, -.310), .032), ((.110, -.240, .180), (.160, -.330, .110), (.195, -.385, -.010), .019)):
    horn_([a_, m_, e_], (r0, r0 * .62, .001), .05, 5, n=20)
# ================= fire mane: crown of the head down the back of the neck
def tongue(root, o, L_, w, bone, mat, lift=.3, wave=.10, ph=0., mirror=True, thin=None, n=28, spread=.10, tipup=.20):
    o = unit(o); root = np.asarray(root, float); d = unit(V(0, lift, -1) + o * spread * 2); a = unit(np.cross(V(1, 0, 0), d))
    P = [root - o * .03, root + o * .08 * L_ + d * .16 * L_, root + o * .11 * L_ + d * .43 * L_ + a * wave * L_ * np.cos(ph), root + o * .12 * L_ + d * .71 * L_ - a * wave * L_ * np.cos(ph) * .8, root + o * .13 * L_ + d * .93 * L_, root + o * .15 * L_ + d * 1.04 * L_ + UP * tipup * L_]
    fin(P, np.array([.40, 1., .76, .42, .17, .008]) * w, bone, mat, .22, tuple(unit(V(1, 0, 0) if thin is None else thin)), mirror, n, 10)
AX = catmull([NK[0] + V(0, -.04, -.04), NK[1], NK[2], K.hc + V(0, -.02, -.14)], 60)
bone_at = lambda t: 'chest' if t < .16 else 'neck' if t < .88 else 'head'
def dorsal(t):
    d = AX[min(59, int(t * 59) + 1)] - AX[max(0, int(t * 59) - 1)]; o = unit(np.cross(d, V(1, 0, 0))); return o if o[2] < 0 else -o
def fang_spine(p, o, k, bn, mirror=False, x=0.):
    """A tall obsidian blade standing out of the spine and raked back."""
    d = unit(o); bk = unit(V(0, 0, -1) - d * d[2] * -1 * 0) ; bk = unit(V(0, -.15, -1) - d * np.dot(d, V(0, -.15, -1)))
    K.blade([p - d * .09 * k + V(x, 0, 0) - bk * .09 * k, p + d * .10 * k + V(x, 0, 0) - bk * .02 * k, p + d * .23 * k + V(x * 1.4, 0, 0) + bk * .09 * k, p + d * .34 * k + V(x * 1.9, 0, 0) + bk * .27 * k], np.array([.080, .072, .038, .002]) * k, .030 * k, bn, tuple(bk), 7, mirror, jit=.05)
# the whole back of the neck: blade spines with dark flame licking back between them
for i, t in enumerate(np.linspace(.96, .10, 10)):
    o = dorsal(t); p, _ = K.on(AX[int(t * 59)], o, .7); k = float(np.interp(t, [.1, .45, .96], [1.75, 1.38, .80])) * (1.0, .86, 1.08, .80, 1.0)[i % 5]
    fang_spine(p, o, k, bone_at(t))
    ro2 = unit(o + V(.75, .1, 0)); p3, _ = K.on(AX[int((t - .05) * 59)], ro2, .7); fang_spine(p3, ro2 + V(0, .15, 0), k * .62, bone_at(t), True)
    if i % 1 == 0:
        ln = (.66, .98, 1.22, 1.14, 1.34, 1.18, 1.26, 1.04, .96, .80)[i]; tongue(p - o * .03, o, ln, .095 if i % 2 else .118, bone_at(t), 8, .28, .14 if i % 2 else -.12, i * 2.3, False, V(1, 0, 0), n=26, spread=.20)
        ro_ = unit(o * .5 + V(.95, 0, 0)); p2, _ = K.on(AX[int((t - .04) * 59)], ro_, .7); tongue(p2 - ro_ * .02, ro_, ln * .76, .074, bone_at(t), 8 if i % 3 else 3, .20, .15, i * 3.1, True, V(1, 0, 0), n=18, spread=.08)
def spine_bone(z): return 'chest' if z > .14 else 'spine' if z > -.28 else 'hips' if z > T[0][2] else 'tail%d' % max(0, min(4, sum(z < q[2] for q in T) - 1))
for z, k in zip((.44, .24, .02, -.20, -.42, -.64, -.86), (1.90, 1.80, 1.45, 1.15, 1.08, 1.12, 1.02)):
    p = K.top(V(0, 1.15, z), UP, .6); fang_spine(p, V(0, 1, 0), k, spine_bone(z)); p2 = K.top(V(.11 * k, 1.12, z - .09), UP, .6); fang_spine(p2, V(.45, 1, 0), k * .52, spine_bone(z), True)
tz = [-q[2] for q in T]; ty = lambda z: float(np.interp(-z, tz, [q[1] for q in T]))
for i, z in enumerate(np.linspace(-1.05, -3.55, 14)[[0,1,2,3,4,5,6,7,8,9,11,13]]):
    p = K.top(V(0, ty(z), z), UP, .35); fang_spine(p, V(0, 1, 0), (.98, .82, .92, .74, .76, .60, .66, .50, .52, .40, .40, .30)[i], spine_bone(z))
# tail end: a long obsidian blade with two swept barbs
tp = T[5]; td = unit(unit(T[5] - T[4]) + V(0, .05, -.35)); side_ = V(1, 0, 0); nu = unit(np.cross(td, side_)); nu = nu if nu[1] > 0 else -nu
tb = lambda pts, wid, th, mir=False: K.blade([tp + td * a_ + nu * b__ + side_ * c_ for a_, b__, c_ in pts], np.array(wid), th, 'tail4', tuple(nu), 9, mir, jit=.03)
tb([(-.14, 0, 0), (.06, .01, 0), (.28, .0, 0), (.52, -.01, 0), (.78, .06, 0)], [.040, .110, .085, .056, .002], .022)
tb([(-.04, .03, 0), (.04, .13, 0), (.00, .22, 0), (-.14, .29, 0)], [.050, .046, .028, .002], .016)
tb([(-.04, -.03, 0), (.04, -.12, 0), (.02, -.19, 0), (-.08, -.25, 0)], [.040, .036, .020, .002], .014)
# ---- elbow and hock spurs
for q_, bn, dr in ((EL, 'fbR', V(.45, .25, -1)), (KN, 'bbR', V(.55, .45, .35)), (HK, 'bcR', V(.3, .2, -1))):
    d = unit(dr)
    for j, (ln, w) in enumerate(((.34, .048), (.22, .034))):
        p, nn = K.on(q_ + V(0, -.05 * j, 0), d + V(0, -.3 * j, 0), .5); K.blade([p - d * .05, p + d * ln * .35 + V(0, .02, 0), p + d * ln * .70 + V(0, .06, 0), p + d * ln + V(0, .14, 0)], np.array([w, w * .8, w * .45, .002]), .014, bn, (0, 1, 0), 6, True, jit=.04)
# ================= wings: fingers, claw and tattered membrane
t1 = wr + V(1.70, 1.00, -.42); t2 = wr + V(2.45, -.35, -.78); t3 = wr + V(2.00, -1.90, -1.02); t4 = wr + V(.98, -3.00, -1.04)
F = [[wr, lerp(wr, t1, .5) + V(.02, .36, .06), t1],
     [wr, lerp(wr, t2, .5) + V(.04, .52, .04), t2],
     [wr, lerp(wr, t3, .5) + V(.16, .46, -.04), t3],
     [wr, lerp(wr, t4, .5) + V(.24, .22, -.16), t4],
     [el, el + V(.10, -1.10, -.66), el + V(-.06, -2.38, -1.22)],
     [wa + V(-.02, -.02, -.08), V(.32, 1.40, -.20), V(.20, 1.26, -.74)]]
a0, a1, a2, a3 = lerp(wa, el, .24), el.copy(), lerp(el, wr, .46), lerp(el, wr, .86)
F2 = [[a0, a0 + V(-.22, .42, -.16), a0 + V(-.30, .66, -.50)], [a1, a1 + V(-.30, .72, -.14), a1 + V(-.34, 1.26, -.66)], [a2, a2 + V(-.14, .66, -.14), a2 + V(-.10, 1.22, -.66)], [a3, a3 + V(.06, .34, -.10), a3 + V(.18, .62, -.42)]]
WB2 = ['waR', 'wbR', 'wbR', 'wbR']
WB = ['wcR', 'wcR', 'wcR', 'wcR', 'wbR', 'chest']
for q in F[:4]:
    K.hard(q, np.array([.082, .046, .006]), 5, 'wcR', n=32, seg=8)
    d = unit(q[2] - q[1]); K.hard([q[2] - d * .03, q[2] + d * .06, q[2] + d * .12 + V(0, -.05, 0)], [.010, .007, .0008], 1, 'wcR', n=10, seg=8)
K.hard([wr, wr + V(.01, .14, .09), wr + V(-.02, .20, .22), wr + V(-.04, .17, .31)], [.085, .066, .034, .001], 7, 'wcR', n=20, seg=10, up=(1, 0, 0))
K.hard([el, el + V(.07, .07, -.09), el + V(.12, .10, -.22)], [.072, .044, .001], 7, 'wbR', n=14, seg=10)
for i in range(5): t = .14 + i * .17; p = lerp(wa, el, t); K.hard([p, p + V(-.02, .19, -.05), p + V(-.05, .26 - .012 * i, -.20)], np.array([.032, .020, .001]) * (1.15 - .1 * i), 7, 'waR', n=10, seg=8)
K.fil[:] = [np.vstack([lerp(q[:-1], q[1:], k_) for k_ in np.linspace(0, 1, 6)]) if len(q) > 1 else q for q in K.fil]
for q, bn_ in zip(F2, WB2): K.hard([q[0]] + [q[0] + (x_ - q[0]) * .62 for x_ in q[1:]], np.array([.040, .024, .002]), 7, bn_, n=20, seg=8, up=(1, 0, 0))
K.sheets.append(1)  # tells the kit there is a membrane; my_sheets builds it
HOLES = [(.30, .80), (1.45, .72), (1.62, .84), (2.55, .66), (3.35, .78), (4.40, .62)]  # (panel, t) of tears
def my_sheets(paint, bn, bi, pair, Sz):
    U, J = 54, 13; groups = ((F, WB, (.24, .24, .24, .24, .14)), (F2, WB2, (.34, .34, .34))); n = sum(len(g_[0]) - 1 for g_ in groups); t = np.linspace(0, 1, U); v, uv, w, f = [], [], [], []; i = 0
    for F_, WB_, sc in groups:
        F_ = [[q[0]] + [q[0] + (np.asarray(x_) - q[0]) * (.62 if len(WB_) == 4 else 1.) for x_ in q[1:]] for q in F_]
        C = [catmull(c, U) for c in F_]
        for gi in range(len(F_) - 1):
            for j in range(J + 1):
                k = j / J; p = lerp(C[gi], C[gi + 1], k); bow = np.sin(np.pi * k); p = p + (p[0] - p) * (bow * sc[gi] * smooth(.25, 1., t))[:, None]; p = p + V(.05, -.08, -.03) * (bow * np.sin(np.pi * np.clip(t * .9, 0, 1)) * np.linalg.norm(C[gi] - C[gi + 1], axis=1))[:, None]
                v.append(p); uv.append(np.stack([np.full(U, .005 + (i + k) / n * .99), .005 + t * .99], 1)); m = np.zeros((U, len(bn)), np.float32); m[:, bi[WB_[gi]]] += 1 - k; m[:, bi[WB_[gi + 1]]] += k; w.append(m)
            base = i * (J + 1) * U
            for j in range(J):
                for g in range(U - 1): o = base + j * U + g; f += [[o, o + U, o + 1], [o + U, o + U + 1, o + 1]]
            i += 1
    v, uv, w, f = np.vstack(v), np.vstack(uv), np.vstack(w), np.array(f); attr = np.c_[v, (uv[:, 0] - .005) / .99 * n, (uv[:, 1] - .005) / .99]
    O, MK = raster(uv, f.astype(np.int64), attr.astype(np.float32), Sz); m = MK.astype(bool); q = O[m].astype(float); P, u, tt = q[:, :3], q[:, 3], q[:, 4]
    col, em, ro, hm, al = paint(P, u, tt)
    def img(a_, lin=False): z = np.zeros((Sz, Sz, a_.shape[1])); z[m] = a_; z = np.dstack([bleed(z[..., c], MK) for c in range(a_.shape[1])]); return Image.fromarray(((z if lin else srgb(z)).clip(0, 1) * 255 + .5).astype(np.uint8))
    A_ = np.zeros((Sz, Sz)); A_[m] = al; A_ = bleed(A_, MK); colim = img(col); colim.putalpha(Image.fromarray((A_ * 255).astype(np.uint8)))
    H_ = np.zeros((Sz, Sz)); H_[m] = hm; nm = Image.fromarray(((bleed(height_normal(H_, O[..., :3], O[..., :3], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8))
    nr = normals(v, f); Lw = v * V(-1, 1, 1); wl = np.zeros_like(w)
    for i, b_ in enumerate(bn): wl[:, pair(b_, 'L')] += w[:, i]
    return dict(name='membrane', v=np.vstack([v, Lw]), n=np.vstack([nr, nr * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([f, f[:, ::-1] + len(v)]), w=np.vstack([w, wl]), color=colim, orm=img(np.stack([np.ones(len(ro)), ro, np.zeros(len(ro))], 1), True), normal=nm, emit=img(em), double=True)
K._sheets = my_sheets
# ================= paint
q_ = lambda P: np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1)
HEART = V(0, .94, .84)
def fire_col(t):
    """0 white-gold core to 1 black crimson."""
    stops = ((0, '#ffd860'), (.14, '#ffa40c'), (.34, '#ff4a00'), (.56, '#cc1400'), (.78, '#6e0404'), (1, '#140103'))
    c = np.tile(X(stops[0][1]), (len(t), 1))
    for (a, _), (b_, col) in zip(stops, stops[1:]): c = mix(c, X(col), smooth(a, b_, t))
    return c
def wing_paint(P, u, t):
    n1, n2, n3 = noise3(P, 5., 4), noise3(P, 40., 3), noise3(P, 14., 3); k = u % 1.; k_ = np.abs(k - .5) * 2   # 1 at a finger bone, 0 mid panel
    # branching veins: ridged noise, warped, running out from the bones
    warp = np.stack([noise3(P + o, 4., 3) for o in (0., 9., 21.)], 1) - .5; Q = P + warp * .22
    vein = lambda f_, wd: smooth(wd, 0, np.abs(noise3(Q * V(1, 1, 1), f_, 2) - .5))
    v1, v2 = vein(4.5, .030), vein(12., .040)
    n5 = noise3(P, 7., 3); a_ = u * 2.6 + (n5 - .5) * 1.3 + (n3 - .5) * .35
    main = smooth(.085, .012, np.abs((a_ % 1.) - .5) * (.35 + t))
    br = smooth(.075, .012, np.abs(((a_ * 1.7 - t * 4.2 + (n1 - .5) * 1.8) % 1.) - .5)) * smooth(.20, .02, np.abs((a_ % 1.) - .5) - .12)
    v1 = main * (.55 + .45 * smooth(.35, .65, n3)); v2 = br * smooth(.35, .6, noise3(P + 5, 9., 2)); ribs_ = smooth(.05, .0, np.abs(noise3(Q, 15., 2) - .5)) * smooth(.45, .9, t)
    # ragged burning hem and torn holes
    hem = .965 - .10 * smooth(.5, .72, n3) - .06 * smooth(.45, .8, noise3(P, 33., 2)) - .05 * (1 - k_) * n1 * (u < 5)
    d = hem - t
    for hu, ht in HOLES: d = np.minimum(d, np.hypot((u - hu) / 2.2, (t - ht) * .9) - (.030 + .10 * (n3 - .5) + .05 * (noise3(P, 30., 2) - .5)))
    al = (d > 0).astype(float)
    hot = smooth(.030, .002, d); warm = smooth(.17, .01, d)
    heat = np.clip(v1 * smooth(.02, .7, t) * .72 + v2 * smooth(.2, .85, t) * .50 + ribs_ * .30 + smooth(.45, 1.0, t + (n1 - .5) * .5) * .30 + warm * .42 + hot * .9, 0, 1)
    col = fire_col(np.clip(.95 - heat * .82, 0, 1)); g = smooth(.04, .55, heat)
    skin = mix(X('#1d1112'), X('#3c0c08'), smooth(.1, .8, t) * (.4 + .8 * n1)); skin = mix(skin, X('#0c0809'), smooth(.55, .7, n3) * .5); skin = skin * (.8 + .4 * n2)[:, None]
    c = mix(skin, col * .10, g)
    return c, col * (g * (.25 + .75 * heat))[:, None], np.clip(.86 + .14 * n2, 0, 1), v1 * .004 + v2 * .002 + (n2 - .5) * .0008, al
def flow(p, n): leg_ = smooth(.80, .45, p[:, 1]) * (p[:, 2] > -1.0); nk = smooth(.55, .85, p[:, 2]) * smooth(1.25, 1.45, p[:, 1]); return np.c_[np.sign(p[:, 0]) * .10, -.20 - 1.6 * leg_ - 1.2 * nk, -np.ones(len(p)) * (1 - .8 * leg_) + .5 * nk]
# underside line, chin to belly, that the molten ventral plates follow
BL = catmull([h(0, -.24, .26), h(0, -.19, -.02), V(0, 2.04, 1.40), V(0, 1.76, 1.30), V(0, 1.48, 1.20), V(0, 1.08, .92), V(0, .66, .70), V(0, .63, .30), V(0, .68, -.10), V(0, .74, -.50), V(0, .72, -.95)], 320)
BS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(BL, axis=0), axis=1))]; BT = cKDTree(BL)
JOINTS = ((V(0, 1.38, .72), .34, 0), (SH + V(.02, -.06, .02), .27, 1), (EL, .19, 2), (KN, .21, 3), (HP + V(.06, -.08, .06), .26, 4), (V(.24, 1.45, .34), .24, 5), (NK[2], .22, 6), (V(.05, 2.36, 1.56), .22, 7), (HK, .13, 8))
def skin_paint(P, N):
    q = q_(P); x, y, z = q[:, 0], q[:, 1], q[:, 2]; n1, n2, n4 = noise3(P, 3.5, 3), noise3(P, 48., 3), noise3(P, 13., 3); hd = (q - K.hc) / K.H
    ih = smooth(.50, .36, np.linalg.norm(hd * V(1, 1.0, .62) - V(0, 0, .09), axis=1))
    wg = smooth(.42, .56, x) * smooth(1.45, 1.6, y)   # wing arm
    # living hide: scales of mixed size, leathery folds at every bend
    size = lambda p: np.interp(p[:, 1], [.0, .45, 1.0, 1.6, 2.4], [.026, .040, .060, .048, .030]) * np.clip(.35 + 1.45 * noise3(p, 6., 2), .7, 1.55)
    sh, sid, gap = scales(P, N, size, flow, 1 - .55 * ih, amp=.13, keel=.12)
    big = lambda p: np.full(len(p), .125) * np.clip(.5 + noise3(p, 3., 2), .8, 1.3)
    back = smooth(.15, .75, N[:, 1] + (n1 - .5) * .6) * (1 - ih) * (1 - wg) * (y > .55)
    sh2, sid2, gap2 = scales(P, N, big, flow, back, amp=.085, keel=.30, seed=11)
    sh = sh * (1 - back * .6) + sh2
    fold = np.zeros(len(P)); crease = np.zeros(len(P))
    for c_, R_, i in JOINTS:
        dv = q - c_; d = np.linalg.norm(dv, axis=1); w_ = np.exp(-(d / R_) ** 2) * (d < 2.2 * R_); ax = dv[:, 1] * .8 + dv[:, 2] * (.6 if i % 2 else -.6)
        ph = ax / .048 + (noise3(P, 9., 3) - .5) * 3.4; v_ = np.abs((ph % 1.) - .5) * 2; fold += (smooth(.0, .55, v_) - .6) * w_; crease = np.maximum(crease, smooth(.28, .02, v_) * w_)
    fold = fold * (1 - ih); crease = crease * (1 - ih)
    warts = (noise3(P, 30., 2) - .5) * .0045
    relief = sh * (1 - .55 * crease) + fold * .013 + warts + (n2 - .5) * .0014
    c = mix(X('#3b3638'), X('#232129'), smooth(-.1, .9, N[:, 1])); c = mix(c, X('#241516'), smooth(.52, .74, n1) * .7); c = mix(c, X('#46403d'), smooth(.52, .75, n4) * .7)
    for c_, R_, i in JOINTS: c = mix(c, X('#330f0e'), np.exp(-(np.linalg.norm(q - c_, axis=1) / (R_ * .85)) ** 2) * .5)
    c = c * (.66 + .8 * sid)[:, None]; c = mix(c, X('#857d7c'), smooth(.010, .028, sh) * .55); c = c * (1 - .55 * gap)[:, None] * (1 - .5 * crease)[:, None] * (1 - .25 * gap2)[:, None]; c = mix(c, X('#3c0b08'), crease * .6)
    # ventral plates: big overlapping shields from chin to belly with fire in the seams of throat and chest
    _, bi_ = BT.query(q); s_ = BS[bi_]; dv = q - BL[bi_]
    wid = np.interp(s_, [BS[0], .3, .9, 1.3, 1.9, BS[-1]], [.050, .085, .130, .210, .170, .080])
    vent = smooth(1.15, .80, x / wid) * smooth(.12, -.30, N[:, 1] - N[:, 2] * .80) * smooth(.34, .22, np.linalg.norm(dv, axis=1)) * (1 - ih) * (1 - wg)
    fr_ = ((s_ + x * .45 + .045 * np.sin(s_ * 11.) + (noise3(P, 7., 3) - .5) * .11) / .098) % 1.; seam = np.maximum(smooth(.15, .03, fr_), smooth(.93, .99, fr_)); plate_h = smooth(.04, .30, fr_) * (1 - .55 * fr_) * .020
    relief = relief * (1 - vent) + (plate_h + warts + (n2 - .5) * .002) * vent; c = mix(c, mix(X('#1a1213'), X('#453029'), fr_) * (.6 + .8 * n4)[:, None], vent)
    # molten heart: only throat, chest seams, a little between the ribs and deep cracks near them
    dh = np.linalg.norm((q - HEART) * V(1.1, .90, .80), axis=1); core = np.exp(-(dh / .36) ** 2)
    along = np.exp(-((s_ - 1.15) / .75) ** 2)
    ventg = vent * seam * np.clip(along * 1.35 - .05, 0, 1) * np.clip(noise3(P + 2, 9., 3) * 3.2 - .9, .12, 1.3) + vent * core * .22
    ck, _, _ = cracks(P, .14, 3, .55, .048); reach = np.clip(1.05 - dh / 1.15, 0, 1)
    veins = ck * smooth(.46, .66, noise3(P + 7, 3.0, 2) + reach * .20) * reach ** 1.5 * .85 * (1 - wg)
    glint = gap * core * .9
    heat = np.clip(ventg + veins + glint + core * seam * .2 * vent, 0, 1) * (1 - ih)
    # mouth: wet black gums, furnace deep in the throat
    mz, my, mx = hd[:, 2], hd[:, 1], hd[:, 0]; mid = np.interp(mz, [.0, .10, .30, .60], [-.110, -.125, -.180, -.215]); inside = ih * (mz > -.02) * (mz < .60) * (mx < .11) * smooth(.135, .085, np.abs(my - mid)) * smooth(.10, .55, N[:, 1] * np.sign(mid - my) + .35 * (mz < .12))
    ridge_ = np.abs(((mz * 17 + n4) % 1.) - .5)
    c = mix(c, X('#2a060a') * (.6 + ridge_)[:, None], inside); relief = relief * (1 - inside) + ridge_ * .006 * inside; deep = inside * smooth(.62, .02, mz); heat = np.maximum(heat, deep ** .75 * 1.0)
    # wrinkled lips and crow's feet round the eyes
    lips = ih * smooth(.035, .010, np.abs(my - np.interp(mz, [.08, .64], [-.050, -.070]))) * (mz > .08) * (mx > .03)
    de = np.linalg.norm(q - EC[1], axis=1) / K.H; eyew = smooth(.20, .09, de) * ih
    wr_ = np.abs(((mz * 30 + n4 * 1.6) % 1.) - .5) * 2; er_ = np.abs(((de * 34 + n4 * 2) % 1.) - .5) * 2
    relief = relief + (smooth(.0, .5, wr_) - .7) * .006 * lips + (smooth(.0, .5, er_) - .7) * .005 * eyew
    c = c * (1 - .45 * lips * smooth(.35, .05, wr_) - .45 * eyew * smooth(.35, .05, er_))[:, None]
    face = ck * ih * smooth(.22, .03, mz) * smooth(.02, -.12, my) * .35; heat = np.maximum(heat, face * (1 - inside))
    d = np.full(len(P), 9.)
    for a_, b_ in ((EC[0], EC[1]), (EC[1], EC[2])): d = np.minimum(d, seg_d(q, a_, b_)[1])
    sock = smooth(.066 * H, .040 * H, d); c = mix(c, X('#020102'), sock); heat = heat * (1 - sock); relief = relief * (1 - sock)
    hot = fire_col(np.clip(.84 - heat * .80, 0, 1)); g = smooth(.04, .34, heat)
    c = mix(c, hot * .18, g); ro = np.clip(.74 + .2 * (n4 - .5) + .1 * gap, .6, .92); ro = np.where(inside > .5, .30, ro)
    # furnace light baked onto the hide around it, so the body keeps its form in the dark
    face_l = spill(P, N, [(h(0, -.20, .55), .55, 1.0), (h(.75, .35, .75), .80, .8)]) * ih
    bounce = face_l * 2.4 + spill(P, N, [((0, .90, 1.02), .50, 1.0), ((0, 1.80, 1.45), .30, .7), ((.9, 1.9, -.5), .85, .55), ((-.9, 1.9, -.5), .85, .55)])
    return c, relief, ro, hot * (g * (.18 + .82 * heat) * 1.0)[:, None] + (c + .012) * X('#ff7a40') * (bounce * .40 * (1 - g))[:, None]
def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 9., 3), noise3(P, 70., 3); O = np.zeros((len(P), 3)); q = q_(P)
    if k in (3, 8, 9):  # flames: black albedo, the colour is all light, streaked along the flow
        st = noise3(P * V(6, 2.2, .8), 5.5, 3); st2 = noise3(P * V(3, 1.6, 1.0) + 11, 4., 2)
        t = np.clip({8: .34, 3: .14, 9: .0}[k] + s * {8: .72, 3: .72, 9: .60}[k] + (st - .5) * 1.0 + (st2 - .5) * .4, 0, 1)
        rim = smooth(.86, .45, np.abs(N[:, 0])); root = smooth(.22, .0, s)
        body = fire_col(np.clip(.66 + s * .22 + (st - .5) * .9 + (st2 - .5) * .3 - (k == 3) * .10, 0, 1)); hot = fire_col(np.clip(.08 + s * .60 + (st - .5) * .4 + (k == 8) * .12, 0, 1))
        if k == 9: body = fire_col(np.clip(.28 + s * .55 + (st - .5) * .8, 0, 1))
        lit = np.maximum(rim * (1 - .5 * s), root * .7)
        col = mix(body * .9, hot, lit); return col * .03, n * 0, n * 0 + .98, col * .95
    if k == 4:  # eye
        t = np.clip(.02 + np.abs(P[:, 1] - np.interp(q[:, 0], [EC[0][0], EC[1][0], EC[2][0]], [EC[0][1], EC[1][1], EC[2][1]])) / .018 * .30, 0, 1); col = fire_col(t); return col * .2, n * 0, n * 0 + .2, col * 1.5
    if k == 2:  # fangs: old bone, scorched at the root
        c = mix(X('#24100a'), X('#a89478'), smooth(.0, .5, s)); c = mix(c, X('#efe2c6'), smooth(.5, 1., s)); lit = fire_col(np.full(len(P), .30)) * (smooth(.95, .05, s) * .55 * smooth(.62, .25, ((q - K.hc) / K.H)[:, 2]) + .03)[:, None]; return c * (.9 + .2 * n)[:, None], (n2 - .5) * .0004, n * 0 + .24, lit
    if k == 1:  # claws: black with a hot tip
        c = mix(X('#0c080a'), X('#3a2418'), smooth(.2, 1., s)); return c, (n2 - .5) * .0005, n * 0 + .2, fire_col(np.clip(1 - s * .5, 0, 1)) * (smooth(.75, 1., s) * .35)[:, None]
    if k == 5:  # wing finger bones: obsidian with an ember seam
        ck = cracks(P, .09, 4, .4, .07)[0] * smooth(.4, .6, n); c = mix(X('#0d090b'), X('#2a140e'), n); c = mix(c, X('#4a0c02'), ck); return c, -ck * .002 + np.sin(s * 70) * .0015, n * 0 + .3, fire_col(np.full(len(P), .40)) * (ck * .7)[:, None]
    if k == 7:  # horns: polished obsidian, bronze growth rings, tips still cooling from the forge
        sw = s + .030 * np.sin(s * 23) + (noise3(P, 17., 2) - .5) * .05; c = mix(X('#171113'), X('#35231b'), n) * (.6 + .8 * noise3(P * V(3, 3, 1), 30., 2))[:, None]; ringg = smooth(.55, .96, np.sin(sw * 90) * .5 + .5) * smooth(.75, .2, s) * smooth(.3, .6, n); c = mix(c, X('#6a4c34'), ringg * .6)
        tip = smooth(.56, .99, s + (noise3(P, 22., 2) - .5) * .22); col = fire_col(np.clip(.90 - tip * .72, 0, 1)); vein = cracks(P, .07, 9, .5, .06)[0] * smooth(.35, .7, s); g = np.maximum(tip, vein * .8)
        c = mix(c, col * .15, g); return c, np.sin(sw * 90) * .003 * (1 - tip) + (n2 - .5) * .0005, np.clip(.34 + .2 * n, .25, .6), col * (g ** 2 * .90)[:, None]
    # 6: face and spine plates: black volcanic glass, worn bronze on the edges, glowing fractures
    hd = (q - K.hc) / K.H; ih = np.linalg.norm(hd * V(1, 1, .62) - V(0, 0, .09), axis=1) < .56
    edge = smooth(.0034, .0012, ed + (n2 - .5) * .0016); wide_ = smooth(.009, .002, ed + (n - .5) * .006)
    c = mix(X('#171417'), X('#2a2224'), smooth(.4, .7, n)); gold = mix(X('#2a170c'), X('#6e4a26'), smooth(.3, .72, noise3(P, 24., 3)))
    c = mix(c, gold, edge * np.where(ih, .50, .25))
    ck, cid, _ = cracks(P, .13, 17, .75, .040); ck = ck * smooth(.54, .68, noise3(P + 3, 4.5, 2)) * (1 - edge); grv = noise3(P * V(5, 5, 1.1), 14., 3); c = c * (.55 + .9 * grv)[:, None]; c = mix(c, X('#24100f'), smooth(.4, .7, noise3(P + 8, 5., 3)) * .6)
    pd = np.linalg.norm(q - EC[1], axis=1); ring = smooth(.080 * H, .046 * H, pd); c = mix(c, X('#030204'), ring); ck = ck * (1 - ring); edge = edge * (1 - ring)
    col = fire_col(np.full(len(P), .36)); c = mix(c, col * .12, ck)
    fl = spill(P, N, [(h(0, -.22, .50), .60, 1.0), (h(.75, .35, .75), .85, .9)]) * ih; lit_ = (c + .030) * X('#ff9458') * (fl * 1.35)[:, None]
    return c, -ck * .003 + edge * .001 + (n2 - .5) * .0022 + (noise3(P, 28., 3) - .5) * .005 + (grv - .5) * .009, np.clip(.62 + .2 * n - .15 * edge, .4, .85), col * (ck * .85)[:, None] + lit_
def sheet_paint(*a): return None
L.finish(out, skin_paint, hard_paint, wing_paint, {}, tex, res=.0110, tris=42000)
