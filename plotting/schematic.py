"""The schematic of the paper's Fig. 2: the two kinds of source, the flavor composition at the source and at Earth,
and the telescopes' sites on a globe. Not to scale.

    from plotting import schematic
    fig = schematic.draw(path)          # draws the figure and saves it to path (a PDF)

Two source icons (NGC 1068, a Seyfert galaxy; TXS 0506+056, a blazar whose jet points at the Earth), each joined by a
line to every telescope; the line to a telescope on the far side of the globe turns dotted behind the outline. Two
flavor triangles, the three benchmark compositions at the source and at Earth (data/benchmarks_at_earth.csv). An
orthographic globe with Natural Earth's 1:50m land (data/maps/ne_50m_land.geojson, public domain) and the sites of
data/maps/telescope_sites.csv, centred on 13 S, 76 E. The figure is drawn at the paper's printed width (7.0 in) with
its text at the printed size, then laid out in passes: NGC 1068's name level with the globe's top, the blazar's line of
text level with IceCube-Gen2's, the drawing spread over the width with a 0.04 in margin all round, the source triangle
(labels included) centred between the two sources' labels, and the Earth triangle level with it.
"""
import json

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.lines import Line2D
from matplotlib.path import Path as MPath
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, PathPatch, Polygon

from . import data

LAND_FILE = data.DATA / 'maps' / 'ne_50m_land.geojson'

W = 7.0                                   # the printed width [in]: the paper's two-column width
FS = 9                                    # text at its printed size [pt]; source names FS + 1, small labels FS - 2
HALO = [pe.withStroke(linewidth=2.2, foreground='w')]
SQ3 = np.sqrt(3.0)

# The paper's colours for the telescope sets (paper notebook PAL): IceCube grey, the existing set cyan, the rest blue
GREY, CYAN, BLUE = '#888888', '#88CCEE', '#4477AA'
GLOBE = dict(ocean='#e6f0f7', land='#efe5cf', coast='#b9a988', grat='#c9d8e4')   # pale, so the markers stand out
LINE_C = '#c8c8c8'                        # the neutrinos' lines

# The benchmarks at the source, marked as in the paper's Fig. 1; at Earth from data/benchmarks_at_earth.csv
BMKS = [('pion decay (1:2:0)', (1 / 3, 2 / 3, 0), 'o', '#fa8072'), ('muon damped (0:1:0)', (0, 1, 0), 's', '#ffa500'),
        ('neutron decay (1:0:0)', (1, 0, 0), '^', '#32cd32')]
EARTH = {r['source_composition']: tuple(float(r[k]) for k in ('f_e', 'f_mu', 'f_tau'))
         for r in data.rows('benchmarks_at_earth.csv')}

# The sites [deg] (data/maps/telescope_sites.csv, with their sources); IceCube-Gen2 is drawn as a ring around IceCube
COLOUR = {'IceCube': GREY, 'KM3NeT/ARCA': CYAN, 'Baikal-GVD': CYAN, 'P-ONE': BLUE, 'TRIDENT': BLUE}
SITES = [dict(name=r['telescope'], lat=float(r['latitude_deg']), lon=float(r['longitude_deg']), c=COLOUR[r['telescope']])
         for r in data.rows('maps/telescope_sites.csv')]
LABELS = {                                # text, (dx, dy [pt], ha, va) from the marker
    'KM3NeT/ARCA': ('KM3NeT/ARCA', (-7, 4, 'right', 'bottom')),
    'Baikal-GVD': ('Baikal-GVD', (7, 0, 'left', 'center')),
    'P-ONE': ('P-ONE (far side)', (-7, 0, 'right', 'center')),     # below it would cover TRIDENT's marker
    'TRIDENT': ('TRIDENT\nNEON, HUNT', (7, 0, 'left', 'center')),
    'IceCube': ('IceCube\nIceCube-Gen2', (9, 0, 'left', 'center')),
}
VIEW = (-13.0, 76.0)                      # the globe's centre (lat, lon)


# ---------------------------------------------------------------- the globe
def land_rings():
    land = json.loads(LAND_FILE.read_text())
    for f in land['features']:
        g = f['geometry']
        for p in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']):
            for r in p:
                yield np.asarray(r, float)


def coast_mask(r):
    # the segments that are real coast: not the cut along the antimeridian, not Antarctica's edge along the pole
    a, b = r[:-1], r[1:]
    cut = (np.abs(a[:, 0]) > 179.999) & (np.abs(b[:, 0]) > 179.999)
    pole = (a[:, 1] < -89.99) & (b[:, 1] < -89.99)
    return ~(cut | pole)


def ortho(lon, lat, lon0, lat0):
    # orthographic projection on a unit disc; vis: on the near side
    lam, phi, p0 = np.radians(lon - lon0), np.radians(lat), np.radians(lat0)
    x = np.cos(phi) * np.sin(lam)
    y = np.cos(p0) * np.sin(phi) - np.sin(p0) * np.cos(phi) * np.cos(lam)
    vis = np.sin(p0) * np.sin(phi) + np.cos(p0) * np.cos(phi) * np.cos(lam) >= 0
    return x, y, vis


def site_xyz(s, lon0, lat0):
    # a site's unit vector in the globe's frame: x right, y up, z towards the viewer (z < 0: the far side)
    lam, phi, p0 = np.radians(s['lon'] - lon0), np.radians(s['lat']), np.radians(lat0)
    return np.array([np.cos(phi) * np.sin(lam),
                     np.cos(p0) * np.sin(phi) - np.sin(p0) * np.cos(phi) * np.cos(lam),
                     np.sin(p0) * np.sin(phi) + np.cos(p0) * np.cos(phi) * np.cos(lam)])


def draw_globe(ax, cx, cy, R, lon0, lat0, grat=30):
    ax.add_patch(Circle((cx, cy), R, fc=GLOBE['ocean'], ec='none', zorder=0))
    for r in land_rings():
        x, y, v = ortho(r[:, 0], r[:, 1], lon0, lat0)
        if not v.any():
            continue
        n = np.hypot(x, y)
        x = np.where(v, x, x / np.maximum(n, 1e-12))      # hidden points onto the outline: the clipped polygon
        y = np.where(v, y, y / np.maximum(n, 1e-12))
        X, Y = cx + R * x, cy + R * y
        ax.add_patch(PathPatch(MPath(np.c_[X, Y]), fc=GLOBE['land'], ec='none', zorder=1))
        seg = np.where(coast_mask(r) & v[:-1] & v[1:])[0]
        if len(seg):
            for s in np.split(seg, np.where(np.diff(seg) > 1)[0] + 1):
                idx = np.r_[s, s[-1] + 1]
                ax.plot(X[idx], Y[idx], color=GLOBE['coast'], lw=0.25, zorder=2, solid_capstyle='round')
    t = np.linspace(-180, 180, 721)
    for la in np.arange(-90 + grat, 90, grat):            # parallels
        x, y, v = ortho(t, np.full_like(t, la), lon0, lat0)
        ax.plot(np.where(v, cx + R * x, np.nan), np.where(v, cy + R * y, np.nan), color=GLOBE['grat'], lw=0.3,
                zorder=1.5)
    t = np.linspace(-90, 90, 361)
    for lo in np.arange(-180, 180, grat):                 # meridians
        x, y, v = ortho(np.full_like(t, lo), t, lon0, lat0)
        ax.plot(np.where(v, cx + R * x, np.nan), np.where(v, cy + R * y, np.nan), color=GLOBE['grat'], lw=0.3,
                zorder=1.5)
    ax.add_patch(Circle((cx, cy), R, fc='none', ec='k', lw=0.6, zorder=3))


def legend(ax, **kw):
    mk = dict(marker='o', ls='none', ms=6.5, mec='k', mew=0.6)
    handles = [Line2D([], [], mfc=GREY, label='Complete', **mk), Line2D([], [], mfc=CYAN, label='Being built', **mk),
               Line2D([], [], mfc=BLUE, label='Planned', **mk)]
    return ax.legend(handles=handles, frameon=True, edgecolor='k', fancybox=False, framealpha=1.0,
                     handletextpad=0.3, borderpad=0.4, labelspacing=0.3, **kw)


# ---------------------------------------------------------------- the source icons
def glow(ax, cx, cy, w, h, ang, color, n=14, amax=0.35, z=3):
    # a soft blob: stacked ellipses, faint and wide outside, denser inside
    for k in range(n, 0, -1):
        ax.add_patch(Ellipse((cx, cy), w * k / n, h * k / n, angle=ang, fc=color, ec='none', alpha=amax / n * 1.6,
                             zorder=z))


def spiral_galaxy(ax, cx, cy, r, incl=0.55, ang=25):
    # two logarithmic spiral arms seen at an inclination (minor / major axis = incl), turned by ang deg
    glow(ax, cx, cy, 2.3 * r, 2.3 * r * incl, ang, '#9aa4b5', n=16, amax=0.45)
    ca, sa = np.cos(np.radians(ang)), np.sin(np.radians(ang))
    for arm in (0, np.pi):
        t = np.linspace(0.0, 3.3, 300)
        rr = 0.13 * r * np.exp(0.62 * t)
        u, v = rr * np.cos(t + arm), incl * rr * np.sin(t + arm)
        X, Y = cx + ca * u - sa * v, cy + sa * u + ca * v
        for lw, a in ((5.0, 0.10), (3.0, 0.20), (1.4, 0.45)):
            ax.plot(X, Y, color='#6f7b91', lw=lw, alpha=a, solid_capstyle='round', zorder=4)
    glow(ax, cx, cy, 0.55 * r, 0.55 * r * incl, ang, '#ffcf70', n=10, amax=0.9, z=5)
    ax.add_patch(Ellipse((cx, cy), 0.13 * r, 0.13 * r, fc='#fff4d6', ec='none', zorder=6))


def blazar(ax, cx, cy, r, jet_dir):
    # an elliptical host with a bright core, a jet along jet_dir (towards the Earth) and a faint counter-jet
    glow(ax, cx, cy, 1.9 * r, 1.45 * r, 15, '#b0a79a', n=16, amax=0.5)
    d = np.asarray(jet_dir, float) / np.hypot(*jet_dir)
    nrm = np.array([-d[1], d[0]])
    base = np.array([cx, cy])
    for L, wdt, a, sgn in ((2.0 * r, 0.30 * r, 0.10, 1), (1.6 * r, 0.20 * r, 0.20, 1), (1.2 * r, 0.10 * r, 0.45, 1),
                           (0.9 * r, 0.16 * r, 0.08, -1), (0.6 * r, 0.07 * r, 0.20, -1)):
        tip = base + sgn * L * d
        ax.add_patch(Polygon([base + 0.02 * r * nrm, tip + wdt * nrm, tip - wdt * nrm, base - 0.02 * r * nrm],
                             closed=True, fc='#5b8cc0', ec='none', alpha=a, zorder=4))
    glow(ax, cx, cy, 0.5 * r, 0.5 * r, 0, '#ffcf70', n=10, amax=0.9, z=5)
    ax.add_patch(Circle((cx, cy), 0.06 * r, fc='#fff4d6', ec='none', zorder=6))


# ---------------------------------------------------------------- lines and flavor triangles
def ray(ax, S, T, G, R, Txyz, z=4.5, lw=0.5):
    """A line from the source at S to the telescope at T (inches; Txyz its unit vector in the globe's frame). To a
    telescope on the far side: solid until the globe's outline, then dotted and faint."""
    S, T, G = np.asarray(S, float), np.asarray(T, float), np.asarray(G, float)
    d = (T - S) / np.hypot(*(T - S))
    E = T
    if Txyz[2] < 0:
        q = S - G                                         # |q + t d| = R, the first root
        b = q @ d
        E = S + (-b - np.sqrt(b * b - (q @ q - R * R))) * d
        ax.plot([E[0], T[0]], [E[1], T[1]], color=LINE_C, lw=0.9 * lw, ls=(0, (1, 2)), alpha=0.9, zorder=z)
    ax.plot([S[0], E[0]], [S[1], E[1]], color=LINE_C, lw=lw, zorder=z, solid_capstyle='round')


def tri_xy(f, x0, y0, a):
    # (f_e, f_mu, f_tau) -> inches, the paper's orientation: nu_tau bottom left, nu_e bottom right, nu_mu at the top
    f = np.asarray(f, float)
    return x0 + a * (f[..., 0] + 0.5 * f[..., 1]), y0 + a * 0.5 * SQ3 * f[..., 1]


def mini_triangle(ax, x0, y0, a, earth, title, z=6):
    # a flavor triangle of side a with its lower-left corner at (x0, y0); the benchmarks at the source or at Earth
    X, Y = tri_xy(np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float), x0, y0, a)
    ax.add_patch(Polygon(np.c_[X, Y], closed=True, fc='w', ec='k', lw=0.7, zorder=z))
    kw = dict(fontsize=FS - 2, zorder=z, path_effects=HALO)
    L = {'tau': ax.text(X[0] - 0.05, Y[0] + 0.02, r'$\nu_\tau$', ha='right', va='center', **kw),
         'e': ax.text(X[1] + 0.05, Y[1] + 0.02, r'$\nu_e$', ha='left', va='center', **kw),
         'mu': ax.text(X[2], Y[2] + 0.05, r'$\nu_\mu$', ha='center', va='bottom', **kw)}
    for name, f, m, c in BMKS:
        x, y = tri_xy(EARTH[name] if earth else f, x0, y0, a)
        ax.plot([x], [y], m, ms=4.0 if m != '^' else 4.6, mfc=c, mec='k', mew=0.6, zorder=z + 0.3, clip_on=False)
    L['title'] = ax.text(x0 + 0.5 * a, y0 - 0.06, title, ha='center', va='top', fontsize=FS, zorder=z,
                         path_effects=HALO)
    return L


# ---------------------------------------------------------------- the figure
ARROW_C = '0.3'                          # the arrows and their labels: dark grey, lighter than the black outlines


def flow_arrows(ax, xs, xe, y0, a, G, R, bend=0.15, gap=0.07, tail=0.15, dy=0.11, margin=0.15, z=7):
    """Two curved arrows between the source triangle (lower-left corner xs) and the Earth triangle (xe), both of side a
    at height y0: one bending up, source to Earth, labelled above ("Flavor prediction at
    Earth"); one bending down, Earth to source, labelled below ("Flavor inference at the source"). Light: thin, dark grey,
    small heads, a shallow bend, labels at FS - 1. Both run between the triangles' facing sides, their ends dy [in]
    above and below the triangles' mid-height, so the pair is centred on the triangles. Each label is placed by
    measurement: centred on the curve's midpoint unless its right end would come closer than `margin` [in] to the
    globe's outline (G, R), then moved left; its edge clears the curve over its whole width. The upper arrow's tail
    starts `tail` [in] from the source triangle's side, clear of the pion-decay marker on that side."""
    h = 0.5 * SQ3 * a
    ym = y0 + 0.5 * h
    r = ax.figure.canvas.get_renderer()
    inv = ax.transData.inverted()
    out = {}
    for key, sgn, text, va in (('up', 1, 'Flavor prediction at Earth', 'bottom'),
                               ('down', -1, 'Flavor inference at the source', 'top')):
        y = ym + sgn * dy
        x_src = xs + a - (y - y0) / SQ3 + (tail if sgn > 0 else gap)   # right of the source triangle's right side
        x_ear = xe + (y - y0) / SQ3 - gap                     # just left of the Earth triangle's left side
        P0, P2 = (np.array([x_src, y]), np.array([x_ear, y])) if sgn > 0 else (np.array([x_ear, y]),
                                                                                np.array([x_src, y]))
        C = 0.5 * (P0 + P2) + [0.0, sgn * bend * 2.0]              # the quadratic curve's control point
        ax.add_patch(FancyArrowPatch(path=MPath([P0, C, P2], [MPath.MOVETO, MPath.CURVE3, MPath.CURVE3]),
                                     arrowstyle='-|>', mutation_scale=6, lw=0.6, color=ARROW_C, zorder=z))
        t = ax.text(0, 0, text, ha='center', va=va, fontsize=FS - 1, color=ARROW_C, zorder=z, path_effects=HALO)
        (bx0, by0), (bx1, by1) = inv.transform(t.get_window_extent(r).get_points())
        w, hh = bx1 - bx0, by1 - by0
        xc = 0.5 * (x_src + x_ear)
        yl = ym + sgn * (dy + bend + 0.5 * hh)                # the label's centre height, roughly, for the limb test
        limb = G[0] - np.sqrt(max(R * R - (yl - G[1]) ** 2, 0.0))
        xc = min(xc, limb - margin - 0.5 * w)
        tt = np.linspace(0, 1, 401)                           # the curve, sampled
        cx = (1 - tt) ** 2 * P0[0] + 2 * tt * (1 - tt) * C[0] + tt ** 2 * P2[0]
        cy = (1 - tt) ** 2 * P0[1] + 2 * tt * (1 - tt) * C[1] + tt ** 2 * P2[1]
        under = (cx >= xc - 0.5 * w) & (cx <= xc + 0.5 * w)
        edge = cy[under].max() if sgn > 0 else cy[under].min()
        t.set_position((xc, edge + sgn * 0.04))
        out[key] = t
    return out


# ---------------------------------------------------------------- the figure
def build(gx=4.40, src_dx=0.0, ngc_y=2.50, txs_y=1.00, tri_s=(1.338, 1.40), Y0=0.33, H=2.86, tri_a=0.55,
          view=VIEW):
    """The figure for one layout (inches); returns it with the extents that the next pass aligns and trims."""
    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(Y0, Y0 + H)
    ax.set_aspect('equal')
    ax.axis('off')

    lat0, lon0 = view
    G, R = np.array([gx, 1.78]), 1.25
    draw_globe(ax, G[0], G[1], R, lon0, lat0)
    P = {}
    for s in SITES:
        v = site_xyz(s, lon0, lat0)
        P[s['name']] = (G + R * v[:2], v)

    ngc_xy = np.array([0.75 + src_dx, ngc_y])
    txs_xy = np.array([0.75 + src_dx, txs_y])
    r_txs = 0.30
    jet = (G - txs_xy) / np.hypot(*(G - txs_xy))
    starts = [ngc_xy + [0.46, -0.03], txs_xy + 2.0 * r_txs * jet]   # NGC 1068 beside its disc; TXS at its jet's tip
    for S in starts:                                      # each source reaches every telescope
        for k in ('Baikal-GVD', 'P-ONE', 'KM3NeT/ARCA', 'TRIDENT', 'IceCube'):
            ray(ax, S, P[k][0], G, R, P[k][1])

    LS = mini_triangle(ax, tri_s[0] + src_dx, tri_s[1], tri_a, False, r'$f_{\alpha,{\rm S}}$')   # at the sources
    mini_triangle(ax, G[0] - 0.5 * tri_a, tri_s[1], tri_a, True, r'$f_{\alpha,\oplus}$')         # at Earth
    flow_arrows(ax, tri_s[0] + src_dx, G[0] - 0.5 * tri_a, tri_s[1], tri_a, G, R)

    for s in SITES:                                       # telescopes
        (x, y), v = P[s['name']]
        if v[2] < 0:                                      # on the far side: open
            ax.plot([x], [y], 'o', ms=6.5, mfc='w', mec=s['c'], mew=1.0, ls='none', zorder=5)
            continue
        ax.plot([x], [y], 'o', ms=6.5, mfc=s['c'], mec='k', mew=0.6, zorder=5)
        if s['name'] == 'IceCube':                        # IceCube-Gen2: a ring in the planned colour
            ax.plot([x], [y], 'o', ms=11, mfc='none', mec=BLUE, mew=1.6, zorder=4.9)
    T = {}
    for k, (text, off) in LABELS.items():
        # a white halo only behind the labels
        T[k] = ax.annotate(text, P[k][0], xytext=off[:2], textcoords='offset points', ha=off[2], va=off[3],
                           fontsize=FS, color='k', path_effects=HALO, zorder=8)

    # sources: name, typical neutrino energy (small), icon, kind
    spiral_galaxy(ax, *ngc_xy, 0.42)
    T['ngc'] = ax.text(ngc_xy[0], ngc_xy[1] + 0.47, 'NGC 1068', ha='center', va='bottom', fontsize=FS + 1)
    ax.text(ngc_xy[0], ngc_xy[1] + 0.33, r'TeV $\nu$', ha='center', va='bottom', fontsize=FS - 2)
    T['seyfert'] = ax.text(ngc_xy[0], ngc_xy[1] - 0.33, 'Seyfert galaxy, steady', ha='center', va='top',
                           fontsize=FS - 1)
    blazar(ax, *txs_xy, r_txs, G - txs_xy)
    T['txs'] = ax.text(txs_xy[0], txs_xy[1] + 0.39, 'TXS 0506+056', ha='center', va='bottom', fontsize=FS + 1)
    ax.text(txs_xy[0], txs_xy[1] + 0.25, r'$\sim$100 TeV $\nu$', ha='center', va='bottom', fontsize=FS - 2)
    T['blazar'] = ax.text(txs_xy[0], txs_xy[1] - 0.27, 'Blazar, steady and flaring', ha='center', va='top',
                          fontsize=FS - 1)

    leg = legend(ax, loc='center', bbox_to_anchor=(G[0] + np.sqrt(1 - 0.5 ** 2) * R, G[1] - 0.50 * R),
                 bbox_transform=ax.transData, fontsize=FS - 1)    # centred on the globe's outline
    leg.set_zorder(10)

    fig.canvas.draw()                                     # extents, in inches
    rnd = fig.canvas.get_renderer()
    inv = ax.transData.inverted()

    def ext(a):
        b = a.get_window_extent(rnd)
        (x0, y0), (x1, y1) = inv.transform([[b.x0, b.y0], [b.x1, b.y1]])
        return x0, y0, x1, y1

    arts = list(ax.texts) + [leg] + list(ax.lines) + [p for p in ax.patches if p.get_alpha() != 0]
    E = np.array([ext(a) for a in arts])
    info = dict(left=E[:, 0].min(), right=E[:, 2].max(), bottom=E[:, 1].min(), top=E[:, 3].max(),
                ngc_top=ext(T['ngc'])[3], ice_bottom=ext(T['IceCube'])[1], blazar_bottom=ext(T['blazar'])[1],
                globe_top=G[1] + R, gap_top=ext(T['seyfert'])[1], gap_bottom=ext(T['txs'])[3],
                tri_top=ext(LS['mu'])[3], tri_bottom=ext(LS['title'])[1])
    return fig, info


def draw(path=None, margin=0.04):
    """Lay the figure out in four passes; save it to path if given; return the figure."""
    fig, a = build()                                      # 1: measure
    plt.close(fig)
    kw = dict(gx=4.40 + (W - margin) - a['right'], src_dx=margin - a['left'],
              ngc_y=2.50 + a['globe_top'] - a['ngc_top'], txs_y=1.00 + a['ice_bottom'] - a['blazar_bottom'])
    fig, b = build(**kw)                                  # 2: align the source labels, spread over the width
    plt.close(fig)
    y0 = 1.40 + 0.5 * (b['gap_top'] + b['gap_bottom']) - 0.5 * (b['tri_top'] + b['tri_bottom'])
    kw['tri_s'] = (1.338, y0)
    fig, b = build(**kw)                                  # 3: centre the triangles between the sources' labels
    plt.close(fig)
    kw.update(Y0=b['bottom'] - margin, H=b['top'] - b['bottom'] + 2 * margin)
    fig, c = build(**kw)                                  # 4: trim the height to the drawing
    if path is not None:
        fig.savefig(path, facecolor='w')
    return fig
