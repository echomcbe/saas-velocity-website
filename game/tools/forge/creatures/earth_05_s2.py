"""CAMELDUNE, stage 2 of Camelaya: its humps are two loose dunes that slide about when it runs, its knees are striped like sandstone. Power: the window goes right through the body now, and an hour of gold sand falls in it. Everything is in earth_05_young.py."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]; os.environ['AGE'] = '2'
GLOW = '#ffc24a'
from earth_05_young import *
K.save(res=.0062, tris=30000)
