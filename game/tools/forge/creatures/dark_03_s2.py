"""DARK 3, second stage. SNAGGLOOM: bark-coloured feathers have come in at random, it freezes in plain sight, and one eye always stays open to check whether it is working. Everything is in dark_03_s1.py, for both ages."""
import os
GLOW = '#8f7cff'
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dark_03_s1.py'); exec(compile(open(_p).read().replace('AGE = 1\n', 'AGE = 2\n', 1), _p, 'exec'))
