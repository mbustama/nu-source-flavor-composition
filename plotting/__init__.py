"""Plotting code for the figures of "Measuring the flavor composition of high-energy astrophysical neutrino sources".

    from plotting import data, style, triangles
    from plotting import schematic                  # Fig. 2 only

data: reading the CSV files in data/; style: type, colors, legends and labels; triangles: flavor triangles;
schematic: the schematic of Fig. 2 (imported on its own: it reads its data files when imported).
Importing it loads the figures' style (plotting/matplotlibrc: Palatino through LaTeX).
"""
from . import data, style, triangles  # noqa: F401
