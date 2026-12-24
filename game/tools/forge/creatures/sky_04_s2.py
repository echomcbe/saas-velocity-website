"""SKY 4, stage 2. FINLIFT, the young jumper who can already leave the water but has not yet thought about coming back.
One idea: the first pair of fins has shot out ahead of everything else. The second pair is still two short paddles, the crest is stubble, and the wave that has begun to follow him is knee-high and always topples over to the same side.
Clear mark of the family: the line of sunrise between sea-blue back and pearl belly, and the same sunrise in the eye.
Power: a small wave of sky under his tail; it breaks far too early and throws him, so he lands on his chin: there the scales are worn pale, and a little foam has stuck.
The restless one: long, thin, all elbows, banked too steeply, very sure of himself."""
import os; os.environ['STAGE'] = '2'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leafkit import regrow
regrow(globals(), 'sky_04', cuts=[
    ("# ---- the throat: he has slept on clouds", "# ---- the wave: his tail runs out into it.", """# ---- a little foam that has stuck to the chin since the last landing
rt = np.random.default_rng(5); sp = []
for i in range(13): a = rt.uniform(-1., 1.); p, n = K.hit(h(.030 * a, -.10, .20 + rt.uniform(-.055, .075)), V(.25 * a, -1, .10), .4); sp.append((p + n * rt.uniform(-.004, .010), rt.uniform(.013, .027)))
AIR.bank(sp, (.45, -.55, .70), 'jaw', 'down', seed=6, m=8, mirror=False, deep=.7, e0=.20, own=.30, dark=-.10, light=(.2, .7, .6))
# ---- a tail fin of his own, forked, the lower half longer: the wave does not carry him yet
TF = cl(-.755)
for dy, L_, w_ in ((.62, .30, .062), (-.78, .38, .068)):
    sg = np.sign(dy); d_ = unit(V(0, dy, -.80)); o_ = TF + V(0, .006 * sg, .035); q_ = np.cross(d_, X_); K.quill(o_, d_, X_, L_, w_, 'sail2', 'body3', 'petal', bend=.0, side=-.16 * sg, camber=.06, mirror=False, m=15, nx=9, th=.0024)
    for k_ in (-.55, 0., .55): K.hard2([o_ + d_ * L_ * t + q_ * (-.16 * sg * L_ * t ** 2 + k_ * w_ * np.sin(PI * min(1., .12 + t * .80)) * .9) for t in np.linspace(.0, .97 - .10 * abs(k_), 8)], np.interp(np.linspace(0, 1, 8), [0, .5, 1], [.0060, .0040, .0010]), 'ray', 'body3', mirror=False, n=20, seg=6)
"""),
    ("# ---- the shoal: silver fish leap out", "# ---- wind: from the tips of the sails", ""),
], changes=[
    ("K = Wave('sky_04')", "K = Wave('sky_04_s2')"),
    ("H = .62; hc = V(0, YC + .020, .74)", "H = .70; hc = V(0, YC + .020, .70)"),
    ("[.080, .092, .124, .172, .202, .200, .170, .114]", "[.050, .058, .084, .124, .164, .190, .180, .114]"), ("[.070, .080, .106, .142, .166, .170, .150, .104]", "[.042, .050, .070, .100, .132, .152, .150, .104]"),
    ("0, .104, 1.50,", "0, .120, 1.46,"), ("smooth(.255, .218, rp_)", "smooth(.330, .290, rp_)"), ("pupil=(.240, .240)", "pupil=(.315, .315)"),
    ("[1.62, 1.66, 1.30, .98, .76, .62, .50]", "[1.24, 1.28, .98, .70, .50, .38, .28]"), ("wing = fin(12,", "wing = fin(9,"),
    ("fin(8, lambda u: V(.095 - .02 * u", "fin(5, lambda u: V(.075 - .02 * u"), ("[.84, .82, .58, .38, .28]", "[.36, .38, .32, .24, .18]"),
    ("[.07, .22, .56, .46, .28, .16]", "[.04, .10, .21, .18, .12, .07]"), ("fin(12, lambda u: top(lerp(.735, -.30, u))", "fin(8, lambda u: top(lerp(.56, -.16, u))"),
    # the wave: half as big, and it leans to one side
    ("[.34, .62, .90, 1.10, 1.02, .78, .50, .30]", "[.20, .30, .52, .86, 1.10, 1.04, .72, .40]"),
    ("return TE + X_ * x * (1 + .05 * u_) + WF * (f_ * lerp(1., k, .6) + float(BK(x))) + WU * (u_ * k + .015 * np.sin(x * 7 + q * 5))", "return TE + .56 * (X_ * (x * (1 + .05 * u_) + .10) + WF * (f_ * lerp(1., k, .6) + float(BK(x))) + WU * (u_ * k + .015 * np.sin(x * 7 + q * 5)))"),
    ("(.012 * np.sin(PI * np.clip(tq, .02, 1.) ** .8) + .006)", "(.008 * np.sin(PI * np.clip(tq, .02, 1.) ** .8) + .004)"),
    ("for j in range(30):   # the lip", "for j in range(16):   # the lip"), ("(j + rf.uniform(.1, .9)) / 30)", "(j + rf.uniform(.1, .9)) / 16)"), ("[1., .80, .30]", "[.60, .48, .20]"),
    ("for j in range(72):", "for j in range(44):"), ("(j + rf.uniform(-.3, .3)) / 71)", "(j + rf.uniform(-.3, .3)) / 43)"), ("[1., .85, .40]", "[.58, .50, .24]"),
    ("WF * rg.uniform(.10, .30) + WU * rg.uniform(-.16, .04), rg.uniform(.035, .075)) for _ in range(9)", "WF * rg.uniform(.05, .16) + WU * rg.uniform(-.09, .03), rg.uniform(.022, .044)) for _ in range(6)"),
    ("for i in range(16): x = rg.uniform(-.9, .9); p = face(x, 1.) + WF * rg.uniform(.05, .42) + WU * rg.uniform(-.22, .16)", "for i in range(11): x = rg.uniform(-.8, .8); p = face(x, 1.) + WF * rg.uniform(.04, .24) + WU * rg.uniform(-.12, .10)"),
    ("((.0, .95, .024), (.085, .80, .020), (.17, .62, .017), (.25, .50, .014), (.34, .42, .012))", "((.0, .60, .020), (.11, .46, .016), (.22, .34, .013))"),
    ("def dawn(A, N, q, P):", "def scuff(A, N, q, P): n_ = noise3(P, 26., 2) - .5; return .75 * smooth(.62, .40, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(0, -.145, .30)) / V(.20, .16, .26), axis=1) + .3 * n_) * .7, '#ffeae2', 0.   # worn pale, landing after landing\ndef dawn(A, N, q, P):"),
    ("marks=[paint, dawn, MASK,", "marks=[paint, dawn, MASK, scuff,"),
    ("dict(body1=[-.52, .0, -.08], body0=[-.06, .05, 0], head=[.26, .16, .05], waR=[0, -.05, .06], waL=[0, -.52, -.30], pfL=[0, -.25, -.15])", "dict(body1=[-.40, .0, -.20], body0=[-.04, .06, 0], head=[.22, .18, .10], waR=[0, -.05, .16], waL=[0, -.44, -.18], pfL=[0, -.20, -.10])"),
    ("WF * .25), reach=.46", "WF * .15), reach=.30"), ("K.save(tris=30000)", "K.save(tris=24000)"),
])
