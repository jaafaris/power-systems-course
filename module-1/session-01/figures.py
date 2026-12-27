"""Schematic diagrams for the lessons of Session 1. Each function draws one figure."""
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

BLUE, RED, GREEN, GRAY = "#0f5c8c", "#b4431f", "#3c7a3c", "#6b7a89"
plt.rcParams.update({"figure.dpi": 120, "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "legend.frameon": False})
WIRE = dict(color="black", lw=1.4, zorder=1)


def _canvas(size, xlim, ylim):
    fig, ax = plt.subplots(figsize=size)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set(xlim=xlim, ylim=ylim)
    return ax


def _line(ax, *points, **style):
    ax.plot(*zip(*points), **{**WIRE, **style})


def _generator(ax, x, y, r=0.38):
    ax.add_patch(Circle((x, y), r, fc="white", ec=RED, lw=1.8, zorder=3))
    ax.text(x, y, "G", ha="center", va="center", color=RED, weight="bold", zorder=4)


def _breaker(ax, x, y, size=0.24):
    ax.add_patch(Rectangle((x - size / 2, y - size / 2), size, size, fc=BLUE, ec="black", zorder=3))


def _transformer(ax, x, y):
    ax.add_patch(Rectangle((x - 0.44, y - 0.1), 0.88, 0.2, fc="white", ec="white", zorder=2))
    for dx in (-0.17, 0.17):
        ax.add_patch(Circle((x + dx, y), 0.28, fill=False, ec="black", lw=1.4, zorder=3))


def _load(ax, x, y0, y1):
    ax.annotate("", xy=(x, y1), xytext=(x, y0), arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6, shrinkA=0))


def _capacitor(ax, x, y, gap=0.14, w=0.5):
    for s in (-1, 1):
        ax.plot([x - w / 2, x + w / 2], [y + s * gap / 2] * 2, color="black", lw=2.2, zorder=3)


def _ground(ax, x, y):
    for k, w in enumerate((0.44, 0.28, 0.12)):
        ax.plot([x - w / 2, x + w / 2], [y - 0.09 * k] * 2, color="black", lw=1.4)


def _box(ax, x, y, text, w=1.7, h=0.44, color=BLUE):
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec=color, lw=1.6, zorder=3))
    ax.text(x, y, text, ha="center", va="center", fontsize=9.5, color=color, zorder=4)


def symbols():
    ax = _canvas((8.8, 1.9), (-0.8, 13.4), (-1.35, 1.35))
    names = ["generator", "transformer", "line", "bus", "breaker", "load", "shunt\ncapacitor"]
    for k, name in enumerate(names):
        ax.text(2.1 * k, -0.95, name, ha="center", va="center", fontsize=9.5)
    _generator(ax, 0, 0.1)
    _line(ax, (0.38, 0.1), (0.8, 0.1))
    _line(ax, (1.3, 0.1), (2.9, 0.1))
    _transformer(ax, 2.1, 0.1)
    _line(ax, (3.5, 0.1), (4.9, 0.1))
    ax.plot([6.3, 6.3], [-0.6, 0.8], color="black", lw=4, solid_capstyle="butt")
    _line(ax, (7.7, 0.1), (9.1, 0.1))
    _breaker(ax, 8.4, 0.1)
    _load(ax, 10.5, 0.8, -0.6)
    _line(ax, (12.6, 0.8), (12.6, 0.17))
    _capacitor(ax, 12.6, 0.1)
    _line(ax, (12.6, 0.03), (12.6, -0.4))
    _ground(ax, 12.6, -0.4)
    plt.show()


def test_system():
    ax = _canvas((7.4, 4.3), (-2.9, 10.9), (-2.1, 5.6))
    bus = dict(color="black", lw=4.5, solid_capstyle="butt", zorder=2)
    ax.plot([1, 1], [1.9, 4.6], **bus)
    ax.plot([7, 7], [1.9, 4.6], **bus)
    ax.plot([2.4, 5.6], [0, 0], **bus)
    for x, y, t in ((1, 4.95, "bus 1"), (7, 4.95, "bus 2")):
        ax.text(x, y, t, ha="center", weight="bold")
    ax.text(5.8, 0, "bus 3", va="center", weight="bold")
    _line(ax, (1, 4.0), (7, 4.0))
    _line(ax, (1, 2.4), (3.0, 2.4), (3.0, 0))
    _line(ax, (7, 2.4), (5.0, 2.4), (5.0, 0))
    for x, y in ((1.5, 4.0), (6.5, 4.0), (1.5, 2.4), (6.5, 2.4), (3.0, 0.45), (5.0, 0.45)):
        _breaker(ax, x, y)
    ax.text(4, 4.2, "line 1–2", ha="center", color=BLUE)
    ax.text(2.8, 1.45, "line 1–3", ha="right", color=BLUE)
    ax.text(5.2, 1.45, "line 2–3", color=BLUE)
    _line(ax, (-0.5, 3.2), (1, 3.2))
    _generator(ax, -0.9, 3.2)
    ax.text(-0.9, 2.55, "200 MW", ha="center", color=RED)
    _line(ax, (7, 3.2), (8.5, 3.2))
    _generator(ax, 8.9, 3.2)
    ax.text(8.9, 2.55, "100 MW", ha="center", color=RED)
    _load(ax, 4, 0, -1.2)
    ax.text(4, -1.85, "300 MW, 100 Mvar", ha="center", color=GREEN)
    plt.show()


def component_models():
    ax = _canvas((8.8, 3.1), (-0.4, 14.2), (-1.0, 4.1))
    # pi model
    ax.text(3.3, 3.75, "line: π model", ha="center", weight="bold")
    _line(ax, (0, 2.4), (6.6, 2.4))
    _line(ax, (0, 0), (6.6, 0))
    _box(ax, 3.3, 2.4, r"$\bar Z=R+jX$", w=2.3, h=0.62)
    for x in (1.2, 5.4):
        _line(ax, (x, 2.4), (x, 0))
        _box(ax, x, 1.2, r"$\bar Y/2$", w=1.05, h=0.62)
        ax.plot([x, x], [2.4, 0], "o", color="black", ms=3.5)
    for x, k in ((0, 1), (6.6, 2)):
        ax.plot([x, x], [2.4, 0], "o", mfc="white", mec="black", ms=5, zorder=3)
        ax.text(x, 1.2, rf"$\bar V_{k}$", ha="center", va="center")
    ax.annotate("", xy=(0.85, 2.4), xytext=(0.35, 2.4), arrowprops=dict(arrowstyle="-|>", color="black"))
    ax.annotate("", xy=(6.3, 2.4), xytext=(5.8, 2.4), arrowprops=dict(arrowstyle="-|>", color="black"))
    ax.text(0.6, 2.75, r"$\bar I_1$", ha="center")
    ax.text(6.05, 2.75, r"$\bar I_2$", ha="center")
    # generator and transformer
    ax.text(11.1, 3.75, "generator and transformer", ha="center", weight="bold")
    _line(ax, (8.9, 0.8), (8.9, 2.4), (13.6, 2.4))
    _line(ax, (8.9, 0.8), (8.9, 0), (13.6, 0))
    ax.add_patch(Circle((8.9, 1.2), 0.42, fc="white", ec=RED, lw=1.8, zorder=3))
    ax.text(8.9, 1.2, "~", ha="center", va="center", color=RED, fontsize=15, zorder=4)
    ax.text(8.3, 1.2, r"$\bar E$", ha="right", va="center", color=RED)
    _box(ax, 10.3, 2.4, r"$jX_g$", w=1.15, h=0.62)
    _box(ax, 12.3, 2.4, r"$jX_T$", w=1.15, h=0.62)
    ax.plot([11.3, 13.6], [2.4, 2.4], "o", mfc="white", mec="black", ms=5, zorder=3)
    ax.plot([13.6], [0], "o", mfc="white", mec="black", ms=5, zorder=3)
    ax.text(11.3, 1.95, "terminals", ha="center", va="top", fontsize=9)
    ax.text(13.6, 1.2, r"$\bar V$", ha="center", va="center")
    ax.text(13.6, 2.95, "network bus", ha="center", fontsize=9)
    plt.show()
