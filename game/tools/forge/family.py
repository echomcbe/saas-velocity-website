"""family.py: a young creature borrows the tools of its grown one, so that a family shares its fur, eyes, ice and colours.
    from family import reader
    exec(reader('ice_01')('def eye_paint', '# ================= ice tools'))                  the lines of creatures/ice_01.py from the one that starts with the first text up to the one that starts with the second
    exec(reader('ice_01')('def lid', 'K.nline', ('.012', '.009')))                             the same with (old, new) pairs swapped in that text; an old text that is not there stops the build
Only definitions and colours are borrowed. Skeleton, proportions and pose belong to the young one. Errors show the line of the grown one's file."""
import os
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'creatures')
def reader(name):
    src = open(os.path.join(HERE, name + '.py')).read().split('\n')
    def take(a, b, *swap):
        i = next((k for k, q in enumerate(src) if q.startswith(a)), None); assert i is not None, f'{name}: no line starts with {a!r}'
        j = next((k for k in range(i + 1, len(src)) if src[k].startswith(b)), None); assert j is not None, f'{name}: after line {i + 1} no line starts with {b!r}'; t = '\n'.join(src[i:j])
        for o, n in swap: assert o in t, f'{name}, lines {i + 1} to {j}: not there: {o!r}'; t = t.replace(o, n)
        return compile('\n' * i + t, name + '.py', 'exec')
    return take
def turned(K, p, names, upto=False):
    """Where a point p of the body is after the turns K.pose of these bones (parents first), and how it is turned: (place, 3x3)."""
    import numpy as np; from scipy.spatial.transform import Rotation as Ro
    M, T, at = np.eye(3), np.zeros(3), {q[0]: np.asarray(q[2], float) for q in K.b.bones}
    for n in names: R = Ro.from_euler('xyz', K.pose.get(n, [0, 0, 0])).as_matrix(); o = M @ at[n] + T; M, T = R @ M, R @ (T - o) + o
    return M @ np.asarray(p, float) + T, M
def stand(K, leg, to, parents=(), turn=(0, 0, 0)):
    """Puts the foot of a three-bone leg on a place, whatever the body above it does: stand(K, 'fR', (.14, .105, .34), ('spine', 'chest')) turns faR, fbR and fcR so that the joint of fcR lies at `to` and the foot is as flat as it was built (plus `turn`: pitch, yaw, roll). parents: the bones above the leg that already have a turn in K.pose. Prints how far it misses."""
    import numpy as np; from scipy.optimize import least_squares; from scipy.spatial.transform import Rotation as Ro
    at = {q[0]: np.asarray(q[2], float) for q in K.b.bones}; a, b, c = (at[leg[0] + q + leg[1]] for q in 'abc'); S, M = turned(K, a, parents); to = np.asarray(to, float); r = lambda x, z=0.: Ro.from_euler('xyz', [x, 0, z]).as_matrix()
    f = lambda q: (lambda A: np.r_[S + A @ (b - a) + r(q[2]) @ A @ (c - b) - to, .002 * q])(r(q[0], q[1]) @ M); s = min((least_squares(f, g) for g in ([0, 0, 0], [.3, 0, -.4], [-.3, 0, .4])), key=lambda q: q.cost + 1e-3 * np.abs(q.x).max()); x, z, y = s.x; Mb = r(y) @ r(x, z) @ M; e = Ro.from_matrix(Ro.from_euler('xyz', turn).as_matrix() @ Mb.T).as_euler('xyz')
    K.pose[leg[0] + 'a' + leg[1]] = [float(x), 0., float(z)]; K.pose[leg[0] + 'b' + leg[1]] = [float(y), 0., 0.]; K.pose[leg[0] + 'c' + leg[1]] = [float(q) for q in e]; print('stand', leg, 'misses by %.4f m, turns %.2f %.2f %.2f' % (np.linalg.norm(f(s.x)[:3]), x, z, y))
def lay(K, names, joints, way, parents=()):
    """Turns a chain of bones (tail, trunk) so that it lies on a path: names of the bones, their joints in the built body plus the end point, the points of the path, and the bones above that already have a turn. The path starts where the first joint is after those turns. Returns how much of the path was used, in metres."""
    import numpy as np; from scipy.spatial.transform import Rotation as Ro
    J = [np.asarray(q, float) for q in joints]; o, M = turned(K, J[0], parents); W = np.asarray(way, float); W = np.concatenate([np.linspace(a, b, 40) for a, b in zip(W[:-1], W[1:])]); acc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(W, axis=0), axis=1))]; k = 0
    for i, n in enumerate(names):
        L = np.linalg.norm(J[i + 1] - J[i]); far = np.nonzero(np.linalg.norm(W[k:] - o, axis=1) >= L)[0]; k = k + far[0] if len(far) else len(W) - 1; e = W[k] - o if len(far) else W[-1] - W[-20]; w = e / (np.linalg.norm(e) + 1e-9); u = M @ (J[i + 1] - J[i]); u = u / np.linalg.norm(u); x = np.cross(u, w); s, c = np.linalg.norm(x), u @ w; R = Ro.from_rotvec(x / (s + 1e-9) * np.arctan2(s, c)); K.pose[n] = [float(q) for q in R.as_euler('xyz')]; M = R.as_matrix() @ M; o = o + w * L
    print('lay', names[0], 'length %.3f, path used %.3f of %.3f' % (sum(np.linalg.norm(b - a) for a, b in zip(J[:-1], J[1:])), acc[k], acc[-1])); return acc[k]
def settle(K, at, look, size, turn=.65):
    """Put a planned eye onto the face as it really is: `at` goes to the surface, `look` is turned part of the way (turn) to where the face itself points there. An eye that looks forward on a cheek that points sideways dips under the skin at its inner corner. Returns at, look (head units, like K.look wants them)."""
    import numpy as np; A = K.b.arrays(); H = K.H; L = np.asarray(look, float); L = L / np.linalg.norm(L); a = np.asarray(at, float); from plans import field
    for _ in range(3):
        u = np.cross([0, 1., 0], L); u /= np.linalg.norm(u); v = np.cross(L, u); X, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1, 1, 9), np.linspace(-.8, .8, 7))]; z = size * H; q = K.h(*a) + (u * X[:, None] + v * Y[:, None]) * z; t = np.linspace(.22, -.22, 260) * H; dep = np.array([next((s_ for s_, f in zip(t, field(A, p + L * t[:, None])) if f < 0), -.22 * H) for p in q]) / z
        M = np.c_[np.ones(len(X)), X, Y]; c = np.linalg.lstsq(M, dep, rcond=None)[0]; mid = np.median(dep[(np.abs(X) < .4) & (np.abs(Y) < .4)]); a = a + L * mid * size; n = L - c[1] * u - c[2] * v; n /= np.linalg.norm(n); L1 = L * (1 - turn) + n * turn if _ == 0 else L; L = L1 / np.linalg.norm(L1)
    print('settle: at', a.round(4), 'look', L.round(3), 'slope left', c[1:].round(2)); return tuple(float(q) for q in a), L
def ball_socket(K, at, look, size, tilt=0., ahead=.20):
    """Call this instead of a hand-made socket, right before K.look with the same at, look, size (head units). First everything that stands in front of the eye goes away, then a round ball of flesh fills the hole and stands a little ahead of the face, so that the whole drawn eye lies on one convex surface. On a hollow surface the simplified skin cuts through the eye and shows as torn rims or a half covered eye. ahead: how far the ball stands out, in eye half-widths."""
    import numpy as np; from plans import rot
    L = np.asarray(look, float); L = L / np.linalg.norm(L); a, H = np.asarray(at, float), K.H; yw = np.degrees(np.arctan2(L[0], L[2])); s = size; R = rot(-np.degrees(np.arcsin(L[1])), yw, 0) @ rot(0, 0, tilt)
    K.b.cut('head', K.h(*(a + L * s * .50)), np.array([1.60, 1.42, .60]) * s * H, .030 * H, R); K.b.ell('head', K.h(*(a + L * s * (ahead - .62))), np.array([1.50, 1.40, .62]) * s * H, .010 * H, R)
    f = K._eyes
    def lifted(*q, **k): o = f(*q, **k); o['v'] = o['v'] + o['n'] * .0014; return o
    K._eyes = lifted
