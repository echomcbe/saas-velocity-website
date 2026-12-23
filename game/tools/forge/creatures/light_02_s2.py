"""LUCIOLIN, stage 2 of Luciolantern: the glass has closed round the light but is still cloudy, the leaf-thin wings are crumpled, the legs too long. Power: the small star behind the cloudy glass; it blinks short, short, and the long one falls to crumbs. Everything is in light_02_young.py."""
GLOW = '#d8f26a'
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]; os.environ['AGE'] = '2'
from light_02_young import *
if __name__ == '__main__': K.save(**SAVE)
