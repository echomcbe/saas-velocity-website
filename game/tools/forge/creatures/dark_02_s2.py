"""DARK 2, second stage. RUBISTRIN: the cloak drags behind it, the collar will only stand up on one side, and the first red hairs have come through on its chest. Everything is in dark_02_s1.py, for both ages."""
import os
GLOW = '#c03050'
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dark_02_s1.py'); exec(compile(open(_p).read().replace('AGE = 1\n', 'AGE = 2\n', 1), _p, 'exec'))
