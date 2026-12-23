"""DARK 4, second stage. MEMENTUFT: the owl mask on its wings has only one eye finished, the antennae are lopsided plumes, and it sheds dust whenever it is nervous. Everything is in dark_04_s1.py, for both ages."""
import os
GLOW = '#e08a6a'
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dark_04_s1.py'); exec(compile(open(_p).read().replace('AGE = 1\n', 'AGE = 2\n', 1), _p, 'exec'))
