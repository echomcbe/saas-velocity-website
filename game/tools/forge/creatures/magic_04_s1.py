"""NAPLET, stage 1 of Napestry: a tiny calf in stripes of light and small stars. Power: the first ring at her nose. Everything is in magic_04_young.py."""
GLOW = '#c98be0'
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]; os.environ['AGE'] = '1'
from magic_04_young import *
if __name__ == '__main__': from fairykit import follow; follow(K); K.save(tris=24000)
