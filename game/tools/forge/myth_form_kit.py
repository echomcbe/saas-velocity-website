"""Shared parts of the three rough bodies for Vastaryn (step B): velvet hide, grown rims, places seen through them, the small person for scale. Metres, y up, +z to the viewer."""
import os
from water_a_kit import *
import plans
VELV, DEEP, SOFT, PALE, WARM = [X(q) for q in ('#3b2b78', '#150e36', '#6552ab', '#ddd2f4', '#ffc477')]
plans.EYES['stern'] = [(-.95, .02), (-.55, .30), (0., .36), (.55, .22), (.95, -.10), (.45, -.30), (-.15, -.34), (-.66, -.22)]      # small, long, still
def begin(name, H, hc):
    K = Sea(name); K.whole = True; K.shade = (.40, .36, .62); K.alive = .05; K.H = H; K.hc = V(*hc); K.S, K.L = 5., 6.; K.b.bone('root', None, [0, 0, 0]); K.pal('horn', ['#3a2a78', '#a795dc', '#efe7ff'], rough=.5); K.pal('pale', ['#8f7ccc', '#e6dcff'], rough=.5); return K
def tube(K, C, R, names, k=.5): # a chain in the solid, given in metres; names spread along it
    C = np.array(C, float); m = len(C) * 6; C2 = catmull(C, m); R2 = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(R)), R)
    for i in range(m - 1): K.b.cap(names[min(len(names) - 1, int(i / (m - 1) * len(names)))], C2[i], C2[i + 1], R2[i], R2[i + 1], k)
    return C2
def stern(K, at=(.118, .052, .205), look=(.80, .06, .60), size=.062, tilt=10):
    K.look('stern', at=at, look=look, size=size, top='#ffb04a', low='#fff0c0', tilt=tilt, lid=0, slit=0, lash='#140c30')
    def eye(x, y, shape, **k): c, e = hero._ep(x, y, shape, top='#ff9a3a', low='#ffe9b0', pupil='#140c30', lash='#1c1244', slit=0, iris=(.05, .02, .70), glow=.9, spark=0, edge=.04); return pupil(alive(c, e, x, y, iris=(.05, .02, .70), pupil=None, edge=.04), x, y, (.05, .02), (.10, .34), '#140c30')
    hero._ep = hero.eye_paint; hero.eye_paint = eye
def velvet(K, extra=None, tips=()):
    """calm hide: one violet, darker below, a soft light bloom on what looks up, pale only where a limb ends. tips: (point, reach)"""
    def coat(A, N, q, P, n):
        c = mix(np.tile(VELV, (len(P), 1)), DEEP, smooth(.25, -.75, N[:, 1]) * .75); c = mix(c, SOFT, smooth(.45, 1., N[:, 1]) * .45); c = c * (1 + .25 * (noise3(P, .35, 3) - .5))[:, None]
        for p, r in tips: c = mix(c, PALE, smooth(r, r * .35, np.linalg.norm(A - V(*p), axis=1)))
        g = 0 * c
        if extra: c, g = extra(A, N, q, P, c, g)
        rl = getattr(K, 'relief_', None); z = rl(q, N, P) if rl else .0 * P[:, 0]
        if os.environ.get('GREY'): c = np.tile(X('#a9a6a2'), (len(P), 1)); g = 0 * c
        return c, z, g
    K.paint(coat, mouthc='#140c30', rough=.80)
def hide(t, q, P): n = noise3(P, .35, 3) - .5; c = mix(np.tile(VELV, (len(t), 1)), SOFT, .25 * smooth(.2, .9, q) + 0 * t); return c * (1 + .25 * n)[:, None], 1., 0 * c      # for parts that are not mirrored
def rimp(t, q, P): c = mix(np.tile(VELV, (len(t), 1)), PALE, smooth(.02, .24, t) * smooth(.98, .76, t)); return c, 1., c * .10
def place(seed=1., low=0.): # day, somewhere else: sky, far mountains, meadow, a river. t runs from the middle to the rim, drawn from the flat place in the pane
    def fn(t, q, P):
        a = q * np.pi; x, y = t * np.sin(a), t * np.cos(a); sky = mix(np.tile(X('#ffdca8'), (len(t), 1)), X('#5fa6e6'), smooth(-.15, .8, y)); cl = smooth(.52, .68, noise3(np.c_[x * 1.2, y * 3.5, x * 0 + seed], 1.6, 4)); c = mix(sky, X('#fff6ea'), cl * .8 * smooth(-.1, .3, y))
        for k, (col, y0, f, h) in enumerate((('#a9b4dc', .06, 1.1, .5), ('#6f9ab4', -.10, 1.7, .36), ('#5f9f5a', -.30, 1.2, .22), ('#3f7f46', -.55, 2.2, .20))): hill = y0 + low + h * (noise3(np.c_[x * f + 3 * k + seed, 0 * x, 0 * x], 1.6, 3) - .5); c = mix(c, X(col), smooth(-.012, .012, hill - y))
        riv = np.abs(x - .25 * np.sin(y * 5 + seed) * (y + 1) + .1) - .10 * np.clip(-y, 0, None) ** 1.5; c = mix(c, X('#cfeaff'), smooth(.02, -.01, riv) * smooth(-.36, -.42, y)); c = mix(c, X('#fff3d8'), smooth(.88, 1., t) * .8); return c, 1., c * .55
    return fn
def ground(seed=1.): # another land seen from above: sea, beach, green
    def fn(t, q, P):
        a = q * np.pi; x, y = t * np.sin(a), t * np.cos(a); n = noise3(np.c_[x, y, 0 * x + seed], 1.5, 4); c = mix(np.tile(X('#2f8fcf'), (len(t), 1)), X('#8fdcf0'), smooth(.40, .50, n)); c = mix(c, X('#f6e2b0'), smooth(.50, .52, n)); c = mix(c, X('#58a552'), smooth(.545, .57, n)); c = mix(c, X('#fff3d8'), smooth(.85, 1., t) * .8); return c, 1., c * .55
    return fn
def frame(nrm, up=(0, 1, 0)): z = unit(V(*nrm)); x = np.cross(V(*up), z); x = unit(x if np.linalg.norm(x) > .05 else V(1, 0, 0)); return x, np.cross(z, x), z
def loop(C, R, nrm, flat=1., a0=0., n=72, up=(0, 1, 0)): x, y, z = frame(nrm, up); a = a0 + np.linspace(0, TAU, n); return V(*C) + (x * np.sin(a)[:, None] + y * np.cos(a)[:, None] * flat) * R
def pane(K, C, R, nrm, paint, bone, flat=1., mirror=False, up=(0, 1, 0)):
    x, y, z = frame(nrm, up); s = np.linspace(0, 1, 12)[:, None]; a = np.linspace(-np.pi, np.pi, 61)[None]; P = V(*C) + (x * (np.sin(a) * s)[..., None] + y * (np.cos(a) * s * flat)[..., None]) * R; K.W.sheet(P, paint, bone, 'place', 420, mirror=mirror)
def rim(K, C, R, r, nrm, bone, a0, flat=1., mirror=False, up=(0, 1, 0)): # it leaves the body thick at a0 and grows thinner on both ways round until its tips meet
    L = loop(C, R, nrm, flat, a0, 73, up); w = np.abs(np.linspace(-1, 1, 25)); K.W.tube(L, list(r * (.30 + .70 * w ** 1.6)), rimp, bone, 'rim', 12, 72, 60, mirror=mirror)
def lit(t, q, P): c = np.tile(X('#fff0cc'), (len(t), 1)); return c, 1., c * 1.2
def collar(K, C, d, nrm, r, bone): # the light where the body goes through the opening: an ellipse in the plane of the pane
    x, y, z = frame(nrm); d = unit(V(*d)); a = np.linspace(0, TAU, 49); u, v = frame(d)[:2]; Q = V(*C) + (u * np.cos(a)[:, None] + v * np.sin(a)[:, None]) * r; Q = Q - d * (((Q - V(*C)) @ z) / (d @ z))[:, None] + z * .06; K.W.tube(Q, [.13, .13], lit, bone, 'place', 8, 48, 12)
def person(K, at):
    x, z = at; K.b.bone('yard', 'root', V(x, 0, z)); K.W.tube([(x, .0, z), (x, .5, z), (x, 1.1, z), (x, 1.42, z)], [.24, .22, .20, .09], lambda t, q, P: (np.tile(X('#ffe2a0'), (len(t), 1)), 1., np.tile(X('#ffe2a0'), (len(t), 1)) * .4), 'yard', 'man', 8, 10, 12, up=(0, 0, 1)); v, f, u = orb((x, 1.62, z), .19, 8, 10); K.W.blobs(v, f, u, lambda t, q, P: (np.tile(X('#ffe2a0'), (len(t), 1)), 1., np.tile(X('#ffe2a0'), (len(t), 1)) * .4), 'yard', 'man', 12)
def ready(K, pose, tris=30000): K.pose = pose; K.W.rough = dict(place=1., rim=.5, hide=.8, man=1.); K.W.done(); K.save(res=.075, tris=tris)
