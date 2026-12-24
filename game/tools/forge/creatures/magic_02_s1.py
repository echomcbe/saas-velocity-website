"""SELDEW, stage 1 of Seldiel: a damp plum calf with two crystal buds. Power: the one drop of dew between the buds, with the dawn in it. Everything is in magic_02_young.py."""
GLOW = '#ffc98a'
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]; os.environ['AGE'] = '1'
from magic_02_young import *
if __name__ == '__main__': from fairykit import follow; follow(K); K.save(tris=24000)
