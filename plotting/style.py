"""The figures' style: fonts sized for print, colors, legends, labels and axes.

Type is sized for the printed page: a figure drawn `width` inches wide and printed at one column (3.4 in) or across
the page (7.0 in) gets axis labels of 10 pt, tick labels of 8 pt and other text of 9 pt. Labels and legends are placed
by measuring the drawn figure, so that none touches a curve or another label.
"""
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.rc_file(Path(__file__).resolve().parent / 'matplotlibrc')     # Palatino through LaTeX
import matplotlib.pyplot as plt                                           # noqa: E402
import matplotlib.ticker as mticker                                       # noqa: E402
from matplotlib.legend_handler import HandlerBase                         # noqa: E402
from matplotlib.lines import Line2D                                       # noqa: E402
from matplotlib.path import Path as MPath                                 # noqa: E402
from matplotlib.patches import Patch, Polygon, Rectangle                  # noqa: E402
from matplotlib.transforms import Bbox                                    # noqa: E402

# ------------------------------------------------------------------------------------------------------------------
# Type sized for print
FIG_DESIGN_W = 10.0          # the width (inches) at which the full-width flavor-triangle figures are drawn
FONT = dict(label=15.0, tick=10.0, text=15.0)    # the flavor triangles' current type, set per figure by set_fonts()
MARKS_FS = 0.8               # the source compositions' legend and the C.L. note, as a fraction of other text


def fonts(width, column):
    """Font sizes for a figure drawn `width` inches wide and printed at one column ('one') or the page ('two')."""
    k = (3.4 if column == 'one' else 7.0) / width
    return dict(label=10 / k, tick=8 / k, text=9 / k)


def set_fonts(width, column):
    """Set the flavor triangles' type for the next figure (see fonts()) and return it."""
    FONT.update(fonts(width, column))
    return dict(FONT)


def plot_rc(width, column='two'):
    """A matplotlib rc context with type sized for print, and the sizes themselves (for line plots)."""
    F = fonts(width, column)
    return plt.rc_context({'axes.labelsize': F['label'], 'xtick.labelsize': F['tick'], 'ytick.labelsize': F['tick'],
                           'legend.fontsize': 0.9 * F['text'], 'legend.title_fontsize': 0.9 * F['text']}), F


# ------------------------------------------------------------------------------------------------------------------
# Colors
def mix(color, strength):
    """The hex color `color` at `strength` (0-1) over white."""
    c = 1 - (1 - np.array([int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)])) * strength
    return '#%02x%02x%02x' % tuple((c * 255).round().astype(int))


# The telescope sets, from Paul Tol's colorblind-safe palettes; more telescopes, darker. Each region: its edge, its 95%
# fill (light) and its 68% fill (dark).
PAL = {'IceCube': '#888888', 'existing': '#88CCEE', 'all eight': '#4477AA', 'lower': '#332288'}
STY = {k: (c, (mix(c, 0.40), mix(c, 0.75))) for k, c in PAL.items()}
LAB = {'IceCube': 'IceCube', 'existing': 'IceCube + KM3NeT/ARCA + Baikal-GVD',
       'all eight': '+ P-ONE, TRIDENT, NEON, HUNT, IceCube-Gen2',
       # the water telescopes' shower thresholds in the "lower thresholds" runs (horizontal showers): each published one
       # (6.9-20 TeV) times 0.33, HUNT's kept at 10 TeV
       'lower': r'+ lower shower detection thresholds (2.3--10~TeV)'}
# The telescope sets' file names in data/flavor_triangles/
TEL = {'IceCube': 'icecube', 'existing': 'icecube_arca_gvd', 'all eight': 'all_eight'}
BEST = '#AA4499'             # the water telescopes with IceCube's shower turn-on (Paul Tol's purple)
# The three source compositions: (name in data/benchmarks_at_earth.csv, marker, color, label)
BMKS = [('pion decay (1:2:0)', 'o', '#fa8072', r'$\pi$ decay, $(1:2:0)_{\rm S}$'),
        ('muon damped (0:1:0)', 's', '#ffa500', r'$\mu$-damped, $(0:1:0)_{\rm S}$'),
        ('neutron decay (1:0:0)', '^', '#32cd32', r'$n$ decay, $(1:0:0)_{\rm S}$')]
# The sources (and the diffuse flux), single telescopes (Okabe & Ito's colorblind-safe set), event types (Tol's)
SRCCOL = {'ngc1068': '#882255', 'txs_steady': '#44AA99', 'txs_flare': '#999933', 'diffuse': 'k'}
DETCOL = {'IceCube': '#000000', 'KM3NeT/ARCA': '#0072B2', 'Baikal-GVD': '#56B4E9', 'P-ONE': '#009E73',
          'TRIDENT': '#E69F00', 'NEON': '#CC79A7', 'HUNT': '#D55E00', 'IceCube-Gen2': '#999999'}
TELESCOPES = list(DETCOL)
TOPCOL = {'tracks': '#004488', 'showers': '#BB5566', 'double_cascades': '#DDAA33'}
BOX = dict(boxstyle='round,pad=0.35', fc='w', ec='k', lw=0.8)        # every label box: rounded, black edge
TITLE = r'High-energy $\nu$ seen by'
LEV2 = [(2.30, r'68\%'), (6.18, r'95\%')]                             # C.L.s for two parameters
LEV1 = [(1.0, r'68\%'), (3.84, r'95\%')]                              # and for one


# ------------------------------------------------------------------------------------------------------------------
# Legend entries for the regions: the box cut along its diagonal, the 95% shade below-left, the 68% shade above-right
class SplitPatch(Patch):
    def __init__(self, light, dark, edge, label, ls='-'):
        super().__init__(facecolor=dark, edgecolor=edge, label=label)
        self.light, self.dark, self.edge, self.ls_ = light, dark, edge, ls


class HandlerSplit(HandlerBase):
    def create_artists(self, legend, h, xd, yd, width, height, fontsize, trans):
        x0, y0 = -xd, -yd
        lo = Polygon([[x0, y0], [x0 + width, y0], [x0, y0 + height]], closed=True, fc=h.light, ec='none',
                     transform=trans)
        hi = Polygon([[x0 + width, y0], [x0 + width, y0 + height], [x0, y0 + height]], closed=True, fc=h.dark,
                     ec='none', transform=trans)
        box = Rectangle((x0, y0), width, height, fc='none', ec=h.edge, lw=1.3, ls=h.ls_, transform=trans)
        return [lo, hi, box]


HMAP = {SplitPatch: HandlerSplit()}


def split(key, label=None):
    """The legend entry of a telescope set's region (key in STY)."""
    e, (l95, l68) = STY[key]
    return SplitPatch(l95, l68, e, label or LAB[key])


# ------------------------------------------------------------------------------------------------------------------
# Axes and labels
def decades(ax, axis='both'):
    """Label every decade of a log axis as 10^n, with unlabeled minor ticks between."""
    for a in {'both': (ax.xaxis, ax.yaxis), 'x': (ax.xaxis,), 'y': (ax.yaxis,)}[axis]:
        a.set_major_locator(mticker.LogLocator(base=10, numticks=30))
        a.set_major_formatter(mticker.LogFormatterMathtext())
        a.set_minor_locator(mticker.LogLocator(base=10, subs=np.arange(2, 10), numticks=30))
        a.set_minor_formatter(mticker.NullFormatter())


def plain_ticks(axis, values):
    """Ticks at the given values, labeled as plain numbers (for short log axes)."""
    axis.set_major_locator(mticker.FixedLocator(values))
    axis.set_major_formatter(mticker.FixedFormatter([f'{v:g}' for v in values]))
    axis.set_minor_formatter(mticker.NullFormatter())


def box_label(ax, text, fs, x=0.04, y=0.95, ha='left', va='top'):
    """A panel label in a rounded box, in axes coordinates."""
    return ax.text(x, y, text, transform=ax.transAxes, ha=ha, va=va, bbox=BOX, zorder=12, fontsize=fs,
                   multialignment='center')


def cl_lines(ax, levels, fs):
    """Dotted horizontal lines at the C.L.s; their labels are placed by cl_labels() once the figure is complete."""
    for v, _ in levels:
        ax.axhline(v, color='0.45', lw=0.9, ls=':', zorder=1)
    ax._cl = (levels, 0.75 * fs)


def cl_labels(fig, xfs=(0.985, 0.85, 0.7, 0.55, 0.4, 0.25, 0.1)):
    """Each C.L. line's label just above it, at the rightmost of a few positions `xfs` (right ends, in axes fractions)
    where it touches no curve, marker, other label or the axes' edge (by measurement)."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    pad = 2.0 * fig.dpi / 72
    for ax in fig.axes:
        if not hasattr(ax, '_cl'):
            continue
        levels, fs = ax._cl
        A = ax.get_window_extent(r)
        obs = []
        for ln in ax.lines:
            xy = ln.get_transform().transform(ln.get_xydata())
            if len(xy) == 0 or (len(xy) == 2 and np.allclose(xy[:, 1], xy[0, 1])):
                continue                                           # the C.L. lines themselves
            if ln.get_linestyle() in ('None', '', ' ', 'none'):
                h = 0.5 * ln.get_markersize() * fig.dpi / 72
                obs += [Bbox([[x - h, y - h], [x + h, y + h]]) for x, y in xy]
            else:
                obs.append(MPath(xy))
        obs += [t.get_window_extent(r) for t in ax.texts]
        for v, lab in levels:
            for xf in xfs:
                t = ax.text(xf, v, lab, transform=ax.get_yaxis_transform(), ha='right', va='bottom', fontsize=fs,
                            color='0.35')
                b = t.get_window_extent(r)
                bb = Bbox([[b.x0 - pad, b.y0 - pad], [b.x1 + pad, b.y1 + pad]])
                inside = A.x0 < bb.x0 and bb.x1 < A.x1 and A.y0 < bb.y0 and bb.y1 < A.y1
                hit = any((o.intersects_bbox(bb, filled=False) if isinstance(o, MPath) else bb.overlaps(o))
                          for o in obs)
                if inside and not hit:
                    obs.append(bb)
                    break
                t.remove()


def _extents(r, artists):
    return [a.get_window_extent(r) for a in artists if a.get_visible() and a.get_text()]


def shared_labels(fig, axes, xlabel=None, ylabel=None, pad_pt=4.0):
    """One x label under the lowest tick labels of `axes` and one y label left of the leftmost (each axis's own
    labels removed)."""
    axes = list(np.ravel(axes))
    for ax in axes:
        if xlabel:
            ax.set_xlabel('')
        if ylabel:
            ax.set_ylabel('')
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    inv = fig.transFigure.inverted()
    pad = pad_pt * fig.dpi / 72
    boxes = [ax.get_window_extent(r) for ax in axes]
    out = []
    if xlabel:
        y = min([b.y0 for b in boxes] + [e.y0 for ax in axes for e in _extents(r, ax.get_xticklabels())]) - pad
        xc = 0.5 * (min(b.x0 for b in boxes) + max(b.x1 for b in boxes))
        out.append(fig.text(*inv.transform((xc, y)), xlabel, ha='center', va='top',
                            fontsize=plt.rcParams['axes.labelsize']))
    if ylabel:
        x = min([b.x0 for b in boxes] + [e.x0 for ax in axes for e in _extents(r, ax.get_yticklabels())]) - pad
        yc = 0.5 * (min(b.y0 for b in boxes) + max(b.y1 for b in boxes))
        out.append(fig.text(*inv.transform((x, yc)), ylabel, ha='right', va='center', rotation=90,
                            fontsize=plt.rcParams['axes.labelsize']))
    return out


def _hide(axis, values):
    f0 = axis.get_major_formatter()
    axis.set_major_formatter(mticker.FuncFormatter(
        lambda v, p, f0=f0, vs=tuple(values): '' if any(np.isclose(v, w, rtol=1e-6, atol=1e-12) for w in vs)
        else f0(v, p)))


def tidy_joins(fig, axes_row=None, axes_col=None):
    """Where two neighboring panels' tick labels collide, drop the left panel's x label (or the lower panel's y
    label) there."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    for pairs, which, idx in ((zip(axes_row[:-1], axes_row[1:]) if axes_row is not None else [], 'x', 0),
                              (zip(axes_col[:-1], axes_col[1:]) if axes_col is not None else [], 'y', 1)):
        for a, b in pairs:
            la = a.get_xticklabels() if which == 'x' else b.get_yticklabels()
            lb = b.get_xticklabels() if which == 'x' else a.get_yticklabels()
            eb = _extents(r, lb)
            vals = [t.get_position()[idx] for t in la if t.get_visible() and t.get_text()
                    and any(t.get_window_extent(r).overlaps(e) for e in eb)]
            if vals:
                _hide((a.xaxis if which == 'x' else b.yaxis), vals)


def legend(where, **kw):
    """A legend of an axes or a figure in a box with a black border."""
    return where.legend(**{**dict(frameon=True, edgecolor='k', fancybox=False, framealpha=1.0), **kw})


def legend_below(fig, handles, ncol, pad_pt=6.0, span=False, **kw):
    """A boxed legend centred under everything drawn so far; span=True: the box exactly as wide as the panels, from
    the left edge of the leftmost to the right edge of the rightmost, its columns spread across it."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    inv = fig.transFigure.inverted()
    ys = [ax.get_tightbbox(r).y0 for ax in fig.axes] + [t.get_window_extent(r).y0 for t in fig.texts]
    xs = [ax.get_window_extent(r) for ax in fig.axes]
    x0, x1 = min(b.x0 for b in xs), max(b.x1 for b in xs)
    y = min(ys) - pad_pt * fig.dpi / 72
    box = dict(bbox_transform=fig.transFigure, ncol=ncol, frameon=True, edgecolor='k', fancybox=False, framealpha=1.0)
    if span:
        (fx0, fy), (fx1, _) = inv.transform([(x0, y), (x1, y)])
        return fig.legend(handles=handles, loc='upper left', bbox_to_anchor=(fx0, fy, fx1 - fx0, 0.0), mode='expand',
                          borderaxespad=0.0, **box, **kw)
    return fig.legend(handles=handles, loc='upper center', bbox_to_anchor=tuple(inv.transform((0.5 * (x0 + x1), y))),
                      **box, **kw)


def shared_xlabel(fig, axes, text):
    """One x-axis label for a row of panels: centred under them, axes.labelpad below the lowest tick label."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    inv = fig.transFigure.inverted()
    y = min(ax.get_tightbbox(r).y0 for ax in axes) - plt.rcParams['axes.labelpad'] * fig.dpi / 72
    xs = [ax.get_window_extent(r) for ax in axes]
    (xc, yc) = inv.transform((0.5 * (min(b.x0 for b in xs) + max(b.x1 for b in xs)), y))
    return fig.text(xc, yc, text, ha='center', va='top', fontsize=plt.rcParams['axes.labelsize'])



def at_design_width(draw, design_w):
    """Redraw a figure on the canvas whose saved width equals its design width.

    draw(width) makes the figure on a canvas that wide. Text and its margins are fixed in inches, so the saved (tight)
    width grows linearly with the canvas width: two trial drawings fix the canvas on which the saved width equals the
    design width, and the type prints at the size plot_rc() sets.
    """
    pad = 2 * plt.rcParams['savefig.pad_inches']

    def saved_w(w):
        fig = draw(w)
        fig.canvas.draw()
        t = fig.get_tightbbox(fig.canvas.get_renderer()).width + pad
        plt.close(fig)
        return t

    w0, w1 = design_w, 1.1 * design_w
    t0, t1 = saved_w(w0), saved_w(w1)
    return draw(w0 + (design_w - t0) * (w1 - w0) / (t1 - t0))

def top_line(fig, axes, text, fs, pad_pt=6.0):
    """A line of text centred over the panels, just above their column titles."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    inv = fig.transFigure.inverted()
    boxes = [ax.get_window_extent(r) for ax in np.ravel(axes) if ax.axison]
    tops = [ax.title.get_window_extent(r).y1 for ax in np.ravel(axes) if ax.get_title()]
    x0, x1 = min(b.x0 for b in boxes), max(b.x1 for b in boxes)
    y = max([b.y1 for b in boxes] + tops) + pad_pt * fig.dpi / 72
    return fig.text(*inv.transform((0.5 * (x0 + x1), y)), text, ha='center', va='bottom', fontsize=fs)


def chain_colors(n):
    """Telescopes added one at a time: IceCube grey, then from the existing telescopes' cyan to the darkest blue."""
    from matplotlib.colors import LinearSegmentedColormap
    cm = LinearSegmentedColormap.from_list('chain', [PAL['existing'], PAL['all eight'], PAL['lower']])
    return [PAL['IceCube']] + [cm(k / (n - 2)) for k in range(n - 1)]


def save(fig, path):
    """Save a figure as PDF (tight bounding box, white background), creating its folder."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, bbox_inches='tight', facecolor='w')
    return path


__all__ = [n for n in dir() if not n.startswith('_')] + ['Line2D', 'Patch']
