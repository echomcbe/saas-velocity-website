"""leafkit.py: young stages out of the grown one's own file.
regrow(globals(), 'leaf_03', [(old, new), ...], cuts=[(first words, words where it ends, new text), ...]) runs the whole file of the grown creature with these places changed.
Every place must be found exactly once (or n times with (old, new, n)), so a later change of the grown one can never slip by unseen."""
import os
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'creatures')
def regrow(g, file, changes=(), cuts=()):
    p = os.path.join(HERE, file + '.py'); s = open(p).read()
    for a, z, new in cuts:
        assert s.count(a) == 1, f'regrow {file}: {s.count(a)} x {a[:90]}'
        i = s.index(a); assert z in s[i:], f'regrow {file}: no end {z[:90]}'; s = s[:i] + new + s[s.index(z, i + 1):]
    for c in changes:
        a, b, n = (*c, 1)[:3]; assert s.count(a) == n, f'regrow {file}: {s.count(a)} x {a[:90]}'; s = s.replace(a, b)
    exec(compile(s, f'{file} regrown', 'exec'), g)
