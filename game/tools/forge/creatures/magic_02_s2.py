"""SELDHORN, stage 2 of Seldiel: legs first, horns as long as its ears, half a mane. Power: the strip of dawn that flickers between its short horns. Everything is in magic_02_young.py."""
GLOW = '#ffc98a'
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]; os.environ['AGE'] = '2'
from magic_02_young import *
if __name__ == '__main__': from fairykit import follow; follow(K); K.save(tris=26000)
