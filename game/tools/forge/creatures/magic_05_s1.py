"""SPIRLIT, stage 1 of Spiralore: a button of pearl with one lit window. Power: the window. Everything is in magic_05_young.py."""
GLOW = '#f1c55b'
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]; os.environ['AGE'] = '1'
from magic_05_young import *
if __name__ == '__main__': K.save(tris=18000)
