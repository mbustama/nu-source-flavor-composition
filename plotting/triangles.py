"""Flavor triangles: the 68% and 95% C.L. regions of the flavor composition at Earth.

A triangle is drawn with python-ternary: f_e grows toward the bottom-right corner, f_mu toward the top, f_tau toward
the bottom-left. A region is where Delta chi^2 (two parameters) lies below 2.30 (68%) or 6.18 (95%), read off a grid
of compositions (data/flavor_triangles/). Every label is placed by measuring the drawn figure, so that none touches
another label, a region's edge or the triangle.
"""
import matplotlib.tri as mtri
import numpy as np
import ternary
from matplotlib.lines import Line2D
from matplotlib.path import Path as MPath

from . import data
from .style import BMKS, BOX, FONT, HMAP, MARKS_FS, STY, TITLE

SQ3 = np.sqrt(3)
LEV = (2.30, 6.18)                     # 68% and 95% C.L. for two parameters
BENCH = data.benchmarks()              # the three source compositions, at Earth


def project(f):
    """(f_e, f_mu, f_tau) -> Cartesian coordinates in the triangle (python-ternary's orientation)."""
    f = np.atleast_2d(f)
    return f[:, 0] + 0.5 * f[:, 1], 0.5 * SQ3 * f[:, 1]


def triangle(ax, multiple=0.1, labels=True, ticks=True, tick_offset=0.022):
    """An empty flavor triangle on `ax`, white inside. labels: the axis titles on every side (True), none (False) or
    on the sides named ('l', 'r', 'b'; for a row of triangles). Returns python-ternary's axes."""
    tax = ternary.TernaryAxesSubplot(ax=ax, scale=1)
    tax.set_background_color(color='w', alpha=1.0)
    ax.axis('off')
    tax.boundary(linewidth=1.0, zorder=9)
    sides = 'lrb' if labels is True else (labels or '')
    shift = tick_offset - 0.022                       # tick labels moved out: the axis titles follow
    if 'l' in sides:
        tax.left_axis_label(r'Fraction of $\nu_\tau$, $f_{\tau, \oplus}$', fontsize=FONT['label'],
                            offset=0.18 + 1.5 * shift)
    if 'r' in sides:
        tax.right_axis_label(r'Fraction of $\nu_\mu$, $f_{\mu, \oplus}$', fontsize=FONT['label'],
                             offset=0.18 + 1.5 * shift)
    if 'b' in sides:
        tax.bottom_axis_label(r'Fraction of $\nu_e$, $f_{e, \oplus}$', fontsize=FONT['label'],
                              offset=0.08 + 6.0 * shift)
    if ticks:
        tax.ticks(axis='blr', linewidth=0.5, multiple=multiple, offset=tick_offset, clockwise=False,
                  tick_formats='%.1f', fontsize=FONT['tick'])
    ax.set_aspect('equal')
    return tax


def draw_region(ax, grid, edge, tints=None, lw=1.3, ls='-', zorder=2, levels=LEV):
    """The 68% and 95% regions of grid = (points, dchi2): filled with tints = (95% color, 68% color) and edged in
    `edge`; with tints=None, edges only (68% thick, 95% thin)."""
    pts, d2 = grid
    tri = mtri.Triangulation(*project(pts))
    if tints is not None:
        ax.tricontourf(tri, d2, levels=[-1e9, levels[-1]], colors=[tints[0]], zorder=zorder)
        if len(levels) > 1:
            ax.tricontourf(tri, d2, levels=[-1e9, levels[0]], colors=[tints[1]], zorder=zorder + 0.1)
    for lev, w in zip(levels, (lw, 0.6 * lw)):
        ax.tricontour(tri, d2, levels=[lev], colors=[edge], linewidths=w, linestyles=ls, zorder=7)


def benchmarks(ax, size=70, lw=1.0):
    """The three source compositions' markers at their position at Earth."""
    for name, m, c, _ in BMKS:
        x, y = project(BENCH[name])
        ax.scatter(x, y, marker=m, s=size, color=c, edgecolor='k', linewidths=lw, zorder=10)


def finish(tax, multiple=0.1):
    """The grid over the regions' fills, under their edges and the markers."""
    tax.gridlines(color='gray', multiple=multiple, linewidth=0.5, ls='-', alpha=0.45, zorder=6)
    tax.clear_matplotlib_ticks()
    tax._redraw_labels()


def case_label(ax, label):
    """The panel's label in a rounded box inside the triangle's top-left corner."""
    ax._case_label = ax.text(0.015, 0.875, label, ha='left', va='top', fontsize=FONT['text'],
                             multialignment='center', bbox=BOX, zorder=12)
    return ax._case_label


def panel(ax, getter, keys, label=None, tick=0.1, labels=True, tick_offset=0.022):
    """One triangle with the regions of the telescope sets in `keys` (keys of STY, largest region first);
    getter(key) returns the grid of each."""
    tax = triangle(ax, multiple=tick, labels=labels, tick_offset=tick_offset)
    for i, k in enumerate(keys):
        e, t = STY[k]
        draw_region(ax, getter(k), e, t, zorder=2 + 0.5 * i)
    benchmarks(ax)
    if label:
        case_label(ax, label)
    finish(tax)
    return tax


def text_polygons(ax, r, with_texts=False):
    """Every text drawn in the panel as its outline in display coordinates (a rotated text as its rotated box)."""
    out, texts = [], []
    for t in ax.texts:
        if not t.get_visible() or not t.get_text().strip():
            continue
        rot = t.get_rotation() % 360
        if min(rot, 360 - rot) < 1e-6:
            b = t.get_window_extent(r)
            out.append(np.array([[b.x0, b.y0], [b.x1, b.y0], [b.x1, b.y1], [b.x0, b.y1]]))
            texts.append(t)
            continue
        t0 = ax.text(*t.get_position(), t.get_text(), transform=t.get_transform(), fontsize=t.get_fontsize(),
                     ha=t.get_ha(), va=t.get_va(), rotation=0)
        b = t0.get_window_extent(r)
        t0.remove()
        p0 = t.get_transform().transform(t.get_position())
        c, s = np.cos(np.radians(rot)), np.sin(np.radians(rot))
        rect = np.array([[b.x0, b.y0], [b.x1, b.y0], [b.x1, b.y1], [b.x0, b.y1]]) - p0
        out.append(rect @ np.array([[c, s], [-s, c]]) + p0)
        texts.append(t)
    return (texts, out) if with_texts else out


def marks_top_right(ax, ms=7, pad_pt=3.0):
    """The source compositions' legend at the panel's top right: its right edge at the right edge of everything the
    panel draws, its top level with the panel label's box. Returns whether it touches nothing."""
    fig = ax.figure
    fs = MARKS_FS * FONT['text']
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    lab = ax._case_label
    polys = [p for t, p in zip(*text_polygons(ax, r, with_texts=True)) if t is not lab]
    xmax = np.vstack(polys)[:, 0].max()
    top = lab.get_bbox_patch().get_window_extent(r).y1
    tri = ax.transData.transform([(0, 0), (1, 0), (0.5, SQ3 / 2)])
    target = np.array([xmax, top])
    for _ in range(2):
        leg = ax.legend(handles=[Line2D([], [], ls='', marker=m, ms=ms, mfc=c, mec='k', label=lab_)
                                 for _, m, c, lab_ in BMKS],
                        loc='upper right', bbox_to_anchor=tuple(fig.transFigure.inverted().transform(target)),
                        bbox_transform=fig.transFigure, borderaxespad=0.0, fontsize=fs, borderpad=0.35,
                        labelspacing=0.3, frameon=True, edgecolor='k', fancybox=False, framealpha=1.0,
                        handletextpad=0.3)
        leg.get_frame().set_linewidth(BOX['lw'])
        fig.canvas.draw()
        b = leg.get_window_extent(r)
        target = target + np.array([xmax - b.x1, top - b.y1])
    pad = pad_pt * fig.dpi / 72
    box = MPath([[b.x0 - pad, b.y0 - pad], [b.x1, b.y0 - pad], [b.x1, b.y1], [b.x0 - pad, b.y1]])
    return not any(MPath(p).intersects_path(box, filled=True) for p in polys + [tri])


def regions_bottom(fig, handles, y, x0=0.02, x1=0.98, ncol=1, title=None, expand=True, title_fs=None, **extra):
    """The telescopes' legend under the panels, its top at y (figure coordinates): across the figure's width, or at
    its own width, centred, when a label would spill out of that box or into its neighbor. title='': no title."""
    kw = dict(handler_map=HMAP, title=TITLE if title is None else title, ncol=ncol, fontsize=FONT['text'],
              title_fontsize=FONT['text'] if title_fs is None else title_fs, frameon=True, edgecolor='k',
              fancybox=False, framealpha=1.0, handlelength=2.0, handleheight=1.2)
    kw.update(extra)                                  # e.g. tighter spacing (Fig. 1's one-row legend)
    if expand:
        leg = fig.legend(handles=handles, loc='upper left', bbox_to_anchor=(x0, y, x1 - x0, 0), mode='expand', **kw)
        fig.canvas.draw()
        r = fig.canvas.get_renderer()
        frame = leg.get_frame().get_window_extent(r)
        tb = [t.get_window_extent(r) for t in leg.get_texts()]
        if all(b.x1 <= frame.x1 for b in tb) and not any(a.overlaps(b) for n, a in enumerate(tb) for b in tb[n + 1:]):
            return leg
        leg.remove()
    return fig.legend(handles=handles, loc='upper center', bbox_to_anchor=(0.5 * (x0 + x1), y), **kw)


def legends_below(fig, axs, handles, y, ncol=2, gap_pt=10.0):
    """For triangles too small to hold the compositions' legend: the telescopes' legend and, to its right with tops
    aligned, the compositions' legend, the pair centred under the panels; y: top, in display units."""
    r = fig.canvas.get_renderer()
    inv = fig.transFigure.inverted()
    kw = dict(bbox_transform=fig.transFigure, borderaxespad=0.0, frameon=True, edgecolor='k', fancybox=False,
              framealpha=1.0, fontsize=FONT['text'])
    marks = [Line2D([], [], ls='', marker=m, ms=8, mfc=c, mec='k', label=lab) for _, m, c, lab in BMKS]
    gap = gap_pt * fig.dpi / 72
    tri = [a.transData.transform([(0, 0), (1, 0)]) for a in axs]
    xc = 0.5 * (min(t[:, 0].min() for t in tri) + max(t[:, 0].max() for t in tri))
    x = xc
    for _ in range(2):
        leg = fig.legend(handles=handles, handler_map=HMAP, title=TITLE, title_fontsize=FONT['text'], ncol=ncol,
                         loc='upper left', bbox_to_anchor=tuple(inv.transform((x, y))), handlelength=2.0,
                         handleheight=1.2, **kw)
        fig.canvas.draw()
        b = leg.get_window_extent(r)
        mk = fig.legend(handles=marks, loc='upper left', bbox_to_anchor=tuple(inv.transform((b.x1 + gap, b.y1))),
                        handletextpad=0.3, **kw)
        fig.canvas.draw()
        bm = mk.get_window_extent(r)
        shift = xc - 0.5 * (b.x0 + bm.x1)
        if abs(shift) < 0.5:
            return leg, mk
        leg.remove()
        mk.remove()
        x = x + shift
    return leg, mk


def marks_between(fig, ax_l, ax_r, top, ms=7):
    """The source compositions' legend (no title) between two neighboring triangles of a row: its centre midway
    between their apexes, its top at `top` (display units). Returns it and whether it clears every text and the
    outline of both triangles (by measurement)."""
    r = fig.canvas.get_renderer()
    inv = fig.transFigure.inverted()
    xc = 0.5 * (ax_l.transData.transform((0.5, SQ3 / 2))[0] + ax_r.transData.transform((0.5, SQ3 / 2))[0])
    leg = fig.legend(handles=[Line2D([], [], ls='', marker=m, ms=ms, mfc=c, mec='k', label=lab_)
                              for _, m, c, lab_ in BMKS],
                     loc='upper center', bbox_to_anchor=tuple(inv.transform((xc, top))),
                     bbox_transform=fig.transFigure, borderaxespad=0.0, fontsize=MARKS_FS * FONT['text'],
                     borderpad=0.35, labelspacing=0.3, frameon=True, edgecolor='k', fancybox=False, framealpha=1.0,
                     handletextpad=0.3)
    leg.get_frame().set_linewidth(BOX['lw'])
    fig.canvas.draw()
    b = leg.get_window_extent(r)
    box = MPath([[b.x0, b.y0], [b.x1, b.y0], [b.x1, b.y1], [b.x0, b.y1]])
    shapes = [MPath(p) for a in (ax_l, ax_r) for p in text_polygons(a, r)]
    shapes += [MPath(a.transData.transform([(0, 0), (1, 0), (0.5, SQ3 / 2), (0, 0)])) for a in (ax_l, ax_r)]
    return leg, not any(box.intersects_path(s, filled=True) for s in shapes)


def boxed_text(fig, xy, text, ha, va, rotation=0):
    """A heading in a rounded box with a black edge, at the display point xy."""
    return fig.text(*fig.transFigure.inverted().transform(xy), text, ha=ha, va=va, rotation=rotation,
                    fontsize=FONT['text'], bbox=BOX, multialignment='center')


def cl_note(ax, text=r'Regions at 68\% and 95\% C.L.', pad=0.03, halo=False):
    """A plain-text note in the triangle's bottom-right corner: its bottom just above the base, its right end a margin
    left of the triangle's right side at the text's top; halo: a white outline, where it lies over the regions.
    Returns whether it lies inside the triangle."""
    import matplotlib.patheffects as pe
    fig = ax.figure
    t = ax.text(1 - pad, pad, text, ha='right', va='bottom', fontsize=MARKS_FS * FONT['text'], zorder=11,
                path_effects=[pe.withStroke(linewidth=2.5, foreground='w')] if halo else None)
    for _ in range(4):
        fig.canvas.draw()
        b = t.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted())
        x, y = t.get_position()
        t.set_position((x + (1 - b.y1 / SQ3 - pad - b.x1), y + (pad - b.y0)))
    fig.canvas.draw()
    b = t.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted())
    return b.y0 >= 0 and b.x0 >= b.y1 / SQ3 and b.x1 <= 1 - b.y1 / SQ3


def titles_clear_ticks(tax, gap_pt=2.0, step_pt=1.0):
    """Each axis title moved straight out from its side until it is a gap clear of every tick label. python-ternary
    redraws its titles at every draw from its own record, so the record is what changes (in axes coordinates
    x = a + b/2, y = b sqrt(3)/2 for the record's position (a, b, c))."""
    ax = tax.get_axes()
    fig = ax.figure
    tri = ax.transData.transform([(0, 0), (1, 0), (0.5, SQ3 / 2)])
    centre = tri.mean(axis=0)
    for side, (m, n) in {'bottom': (0, 1), 'left': (0, 2), 'right': (1, 2)}.items():
        if side not in tax._labels:
            continue
        d = tri[n] - tri[m]
        nrm = np.array([d[1], -d[0]]) / np.hypot(*d)
        nrm = nrm if np.dot(nrm, 0.5 * (tri[m] + tri[n]) - centre) > 0 else -nrm      # outward
        for _ in range(200):
            fig.canvas.draw()
            r = fig.canvas.get_renderer()
            label, pos, rot, kw = tax._labels[side]
            texts, polys = text_polygons(ax, r, with_texts=True)
            k = [q for q, t in enumerate(texts) if t.get_text() == label][0]
            near = MPath(polys[k] - nrm * gap_pt * fig.dpi / 72)
            ticks = [MPath(p) for p, t in zip(polys, texts) if t.get_text().replace('.', '').isdigit()]
            if not any(near.intersects_path(p, filled=True) for p in ticks):
                break
            x, y = ax.transAxes.inverted().transform(ax.transAxes.transform(texts[k].get_position()) +
                                                     nrm * step_pt * fig.dpi / 72)
            b = y / (SQ3 / 2)
            tax._labels[side] = (label, (x - b / 2, b, 1 - x - b / 2), rot, kw)
            tax._redraw_labels()


def panels_apart(fig, axs):
    """Whether no text of one triangle touches another triangle or its texts."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    shapes = []
    for ax in axs:
        tri = ax.transData.transform([(0, 0), (1, 0), (0.5, SQ3 / 2)])
        shapes.append([MPath(p) for p in text_polygons(ax, r)] + [MPath(tri)])
    return not any(p.intersects_path(q, filled=True) for m, a in enumerate(shapes) for b in shapes[m + 1:]
                   for p in a for q in b)


def texts_apart(ax):
    """Whether no two texts of one triangle touch."""
    fig = ax.figure
    fig.canvas.draw()
    p = [MPath(x) for x in text_polygons(ax, fig.canvas.get_renderer())]
    return not any(p[m].intersects_path(p[n], filled=True) for m in range(len(p)) for n in range(m + 1, len(p)))
