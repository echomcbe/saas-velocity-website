"""DARK 5, second stage. ANGLIMMER: the teeth have come in before the jaw is ready for them, its fins are frayed, and the lantern is the size of a cherry and will not hold still. Everything is in dark_05_s1.py, for both ages."""
import os
GLOW = '#6fae8a'
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dark_05_s1.py'); exec(compile(open(_p).read().replace('AGE = 1\n', 'AGE = 2\n', 1), _p, 'exec'))
