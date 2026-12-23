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
