"""Reading the data behind the figures (the CSV files in data/).

Every CSV file starts with a few lines beginning with '#' that say what the file holds, followed by a header row and
the data. `table()` reads any of them into a dictionary of columns; the other functions are shortcuts for the files the
notebooks use most.
"""
import csv
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent          # the repository's top folder
DATA = ROOT / 'data'
FIGURES = ROOT / 'figures'


def table(relpath):
    """Read data/<relpath> into {column name: numpy array}; numeric columns as floats (empty cells as NaN)."""
    with open(DATA / relpath, newline='') as f:
        rows = [r for r in csv.reader(line for line in f if not line.startswith('#'))]
    header, body = rows[0], rows[1:]
    out = {}
    for i, name in enumerate(header):
        col = [r[i] for r in body]
        try:
            out[name] = np.array([float(v) if v != '' else np.nan for v in col])
        except ValueError:
            out[name] = np.array(col)
    return out


def rows(relpath):
    """Read data/<relpath> as a list of dictionaries, one per row (values as strings)."""
    with open(DATA / relpath, newline='') as f:
        return list(csv.DictReader(line for line in f if not line.startswith('#')))


def triangle(source, telescopes, thresholds='published', truth='pion-decay', spectrum='power-law', ec_TeV=None,
             b_gauss=None):
    """The Delta chi^2 grid of one flavor triangle: (points, dchi2), points an (n, 3) array of (f_e, f_mu, f_tau).

    source:      e.g. 'ngc1068', 'txs_steady', 'txs_flare', 'txs_flare_x10_1d', 'seyferts', 'flare_population'
    telescopes:  e.g. 'icecube', 'icecube_arca_gvd' (the existing telescopes), 'all_eight'
    thresholds:  'published', 'lower-4.1TeV', 'lower-2.3TeV', 'lower-1.4TeV' or 'icecube-turnon'
    truth:       the true composition at the source, 'pion-decay', 'muon-damped' or 'neutron-decay'
    spectrum:    NGC 1068's spectrum: 'power-law', 'cutoff', 'disk-corona' or 'torus-wind'
    ec_TeV:      for a source whose pions and muons cool, the critical energy in TeV (3.2 or 32)
    b_gauss:     for the 2014-15 flare cooled in a magnetic field, the field in gauss (1e4, 1e5 or 1e6)
    data/flavor_triangles/index.csv lists every file and what it holds.
    """
    if telescopes == 'icecube' and thresholds.startswith('lower'):
        thresholds = 'published'                     # the water telescopes' thresholds do not change IceCube
    parts = [source, telescopes, thresholds]
    if truth != 'pion-decay':
        parts.append(f'true-{truth}')
    if spectrum != 'power-law':
        parts.append(f'spectrum-{spectrum}')
    if b_gauss is not None:
        parts.append(f'B-1e{int(round(np.log10(b_gauss)))}G')
    elif ec_TeV is not None:
        parts.append(f'Ec-{ec_TeV:.2g}TeV')
    t = table('flavor_triangles/' + '__'.join(parts) + '.csv')
    return np.c_[t['f_e'], t['f_mu'], t['f_tau']], t['delta_chi2']


def icecube_diffuse():
    """IceCube's measured flavor composition of the diffuse flux (MESE, 2026), as triangle() returns a grid: (points,
    ts), with ts = -2 Delta ln L. data/icecube_diffuse_flavor/icecube_mese_2026.csv says where it comes from."""
    t = table('icecube_diffuse_flavor/icecube_mese_2026.csv')
    return np.c_[t['f_e'], t['f_mu'], t['f_tau']], t['ts']


def true_path(source, ec_TeV):
    """The true flavor composition at Earth of a cooled source, from low to high energy: an (n, 3) array."""
    t = table(f'flavor_triangles/{source}__true_path__Ec-{ec_TeV:.2g}TeV.csv')
    return np.c_[t['f_e'], t['f_mu'], t['f_tau']]


def benchmarks():
    """The flavor composition at Earth of pion decay, muon damping and neutron decay at the source: {name: (3,)}."""
    return {r['source_composition']: np.array([float(r[k]) for k in ('f_e', 'f_mu', 'f_tau')])
            for r in rows('benchmarks_at_earth.csv')}
