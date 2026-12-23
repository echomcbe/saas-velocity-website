"""DARK 1, second stage. NOCTHARN: long legs, a mantle that stands up in tufts, horns like a thin new moon, and half of the moons on its side lit. Everything is in dark_01_s1.py, for both ages."""
import os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dark_01_s1.py'); exec(compile(open(_p).read().replace('AGE = 1\n', 'AGE = 2\n', 1), _p, 'exec'))
GLOW = '#6a70c8'
