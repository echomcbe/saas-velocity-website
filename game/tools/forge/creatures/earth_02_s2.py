"""ANKYLOCK, stage 2 of Ankylade: its tiles have set hard and nobody had a plan. Power: it has begun to build, a crooked wall and half a tower on its own back, held together by the first turquoise light. Everything is in earth_02_young.py."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]; os.environ['AGE'] = '2'
GLOW = '#3fe0cf'
from earth_02_young import *
K.save(res=.0065, tris=32000)
