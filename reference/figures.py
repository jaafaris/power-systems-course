"""Schematic diagrams for the reference pages. Each function draws one figure."""
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle, Rectangle

BLUE, RED, GREEN, GRAY = "#0f5c8c", "#b4431f", "#3c7a3c", "#6b7a89"
plt.rcParams.update({"figure.dpi": 120, "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "legend.frameon": False})


def rankine_ts():
    """T-s diagram of the reheat cycle of the generation page. Properties from IAPWS-95."""
    liquid = [(0.015, 1), (0.478, 33), (0.831, 60), (1.307, 100), (1.842, 150), (2.331, 200),
              (2.794, 250), (3.255, 300), (3.552, 330), (3.778, 350), (4.001, 365), (4.179, 372), (4.34, 373.9)]
    vapor = [(4.483, 373.9), (4.706, 372), (4.95, 365), (5.211, 350), (5.442, 330), (5.706, 300),
             (6.072, 250), (6.43, 200), (6.837, 150), (7.354, 100), (7.908, 60), (8.391, 33), (9.129, 1)]
    boiler = [(0.486, 34), (0.5, 35), (1.065, 80), (1.723, 140), (2.308, 200), (2.856, 260), (3.32, 310),
              (3.645, 340), (3.746, 347.4), (5.246, 347.4), (5.304, 350), (5.522, 365), (5.748, 390),
              (5.994, 430), (6.225, 480), (6.449, 540)]
    reheat = [(6.529, 336.6), (6.699, 380), (6.874, 430), (7.032, 480), (7.208, 540)]
    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    ax.plot(*zip(*(liquid + vapor)), color=GRAY, lw=1.2)
    ax.plot(*zip(*boiler), color=RED, lw=2, label="heat added at 16 MPa")
    ax.plot(*zip(*reheat), color=RED, lw=2, ls="--", label="reheat at 4 MPa")
    ax.plot([6.449, 6.529], [540, 336.6], color=BLUE, lw=2, label="expansion in turbine")
    ax.plot([7.208, 7.733], [540, 32.9], color=BLUE, lw=2)
    ax.plot([7.733, 0.476], [32.9, 32.9], color=GREEN, lw=2, label="heat rejected at 5 kPa")
    for (x, y), n, off in (((0.476, 32.9), "1, 2", (-6, 10)), ((6.449, 540), "3", (-10, 4)), ((6.529, 336.6), "4", (7, -10)),
                           ((7.208, 540), "5", (5, 4)), ((7.733, 32.9), "6", (2, 8))):
        ax.plot(x, y, "o", color="black", ms=4)
        ax.annotate(n, (x, y), xytext=off, textcoords="offset points", weight="bold")
    ax.text(4.4, 180, "two-phase region", ha="center", color=GRAY)
    ax.set(xlim=(0, 9.3), ylim=(0, 600), xlabel="Specific entropy $s$ (kJ/(kg·K))", ylabel="Temperature (°C)")
    ax.legend(loc="upper left", fontsize=9)
    plt.show()


def _breaker(ax, x, y, size=0.26, closed=True):
    ax.add_patch(Rectangle((x - size / 2, y - size / 2), size, size, fc=BLUE if closed else "white", ec="black", zorder=3))


def _bus(ax, x0, x1, y, label=None):
    ax.plot([x0, x1], [y, y], color="black", lw=4, solid_capstyle="butt", zorder=2)
    if label:
        ax.text(x1 + 0.1, y, label, va="center", fontsize=8)


def bus_schemes():
    fig, axes = plt.subplots(1, 5, figsize=(10.4, 3.7), gridspec_kw={"width_ratios": [3.0, 3.8, 3.2, 2.8, 3.0]})
    for ax in axes:
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_ylim(-0.6, 4.6)
    a, b, c, d, e = axes
    wire = dict(color="black", lw=1.2, zorder=1)
    # single bus
    a.set_title("Single bus", fontsize=10)
    _bus(a, 0, 2.6, 2)
    for x, up in ((0.5, 1), (1.3, 1), (2.1, 1), (0.9, -1), (1.7, -1)):
        a.plot([x, x], [2, 2 + 1.6 * up], **wire)
        _breaker(a, x, 2 + 0.7 * up)
    a.set_xlim(-0.2, 2.8)
    # double bus, single breaker
    b.set_title("Double bus,\nsingle breaker", fontsize=10)
    _bus(b, 0, 3.4, 2.6)
    _bus(b, 0, 3.4, 1.9)
    for k, x in enumerate((0.4, 1.2, 2.0)):
        b.plot([x, x], [1.9, 0], **wire)
        b.plot([x, x + 0.25, x + 0.25], [1.4, 1.4, 1.78], **wire)
        b.plot([x + 0.25, x + 0.25], [2.02, 2.6], **wire)
        b.add_patch(Arc((x + 0.25, 1.9), 0.24, 0.24, theta1=-90, theta2=90, ec="black", lw=1.2, zorder=3))   # no connection
        for px, py, on in ((x, 1.65, k % 2 == 0), (x + 0.25, 2.32, k % 2 == 1)):
            b.plot(px, py, "o", ms=5, mfc="black" if on else "white", mec="black", zorder=4)
        _breaker(b, x, 0.8)
    b.plot([3.0, 3.0], [1.9, 2.6], **wire)
    _breaker(b, 3.0, 2.25)
    b.text(3.0, 2.8, "tie", ha="center", fontsize=8)
    b.set_xlim(-0.2, 3.6)
    # ring
    c.set_title("Ring bus", fontsize=10)
    c.plot([0.5, 2.3, 2.3, 0.5, 0.5], [1.1, 1.1, 2.9, 2.9, 1.1], color="black", lw=2.5, zorder=1)
    for x, y in ((1.4, 1.1), (1.4, 2.9), (0.5, 2.0), (2.3, 2.0)):
        _breaker(c, x, y)
    for x, y, dx, dy in ((0.5, 1.1, -0.4, -0.7), (2.3, 1.1, 0.4, -0.7), (0.5, 2.9, -0.4, 0.7), (2.3, 2.9, 0.4, 0.7)):
        c.plot([x, x + dx], [y, y + dy], **wire)
    c.set_xlim(-0.2, 3.0)
    # breaker and a half
    d.set_title("Breaker-and-\na-half", fontsize=10)
    _bus(d, 0, 2.4, 3.6)
    _bus(d, 0, 2.4, 0.2)
    for x in (0.6, 1.7):
        d.plot([x, x], [0.2, 3.6], **wire)
        for y in (0.8, 1.9, 3.0):
            _breaker(d, x, y)
        for y in (1.35, 2.45):
            d.plot([x, x + 0.55], [y, y], **wire)
    d.set_xlim(-0.2, 2.6)
    # double breaker double bus
    e.set_title("Double breaker,\ndouble bus", fontsize=10)
    _bus(e, 0, 2.6, 3.6)
    _bus(e, 0, 2.6, 0.2)
    for x in (0.4, 1.1, 1.8):
        e.plot([x, x], [0.2, 3.6], **wire)
        for y in (1.0, 2.8):
            _breaker(e, x, y)
        e.plot([x, x + 0.45], [1.9, 1.9], **wire)
    e.set_xlim(-0.2, 2.8)
    plt.tight_layout()
    plt.show()


def single_line():
    fig, ax = plt.subplots(figsize=(10.2, 4.0))
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set(xlim=(-0.6, 16.0), ylim=(-1.9, 4.6))
    wire = dict(color="black", lw=1.4, zorder=1)

    def transformer(x, y):
        ax.add_patch(Rectangle((x - 0.42, y - 0.1), 0.84, 0.2, fc="white", ec="white", zorder=2))
        for dx in (-0.16, 0.16):
            ax.add_patch(Circle((x + dx, y), 0.26, fill=False, ec="black", lw=1.4, zorder=3))

    def vbus(x, y0, y1, label):
        ax.plot([x, x], [y0, y1], color="black", lw=4, solid_capstyle="butt", zorder=2)
        ax.text(x, y1 + 0.12, label, ha="center", fontsize=8.5)

    ax.plot([0.4, 3.0], [1.5, 1.5], **wire)
    ax.add_patch(Circle((0, 1.5), 0.4, fc="white", ec=RED, lw=1.8, zorder=3))
    ax.text(0, 1.5, "G", ha="center", va="center", color=RED, weight="bold", zorder=4)
    ax.text(0, 0.9, "1,500 MVA\n22 kV", ha="center", va="top", fontsize=8.5)
    _breaker(ax, 0.9, 1.5)
    transformer(1.9, 1.5)
    ax.text(1.9, 1.05, "step-up\n22/345 kV\nΔ–Y grounded", ha="center", va="top", fontsize=8.5)
    # breaker-and-a-half at the plant: two bays between horizontal buses, no circuit crosses a bus
    for y, name in ((3.6, "345 kV A"), (-0.2, "345 kV B")):
        ax.plot([3.7, 6.7], [y, y], color="black", lw=4, solid_capstyle="butt", zorder=2)
        ax.text(6.8, y, name, va="center", fontsize=8.5)
    for x in (4.4, 6.0):
        ax.plot([x, x], [-0.2, 3.6], **wire)
        for y in (0.4, 1.7, 3.0):
            _breaker(ax, x, y)
    ax.plot([3.0, 3.0, 4.4], [1.5, 2.35, 2.35], **wire)
    ax.plot([6.0, 9.0], [2.35, 2.35], **wire)
    ax.plot([6.0, 9.0], [1.05, 1.05], **wire)
    ax.plot([4.4, 3.3, 3.3, 9.0], [1.05, 1.05, -0.8, -0.8], **wire)
    for y in (2.35, 1.05, -0.8):
        ax.text(7.9, y + 0.1, "line", ha="center", fontsize=8.5, color=BLUE)
        _breaker(ax, 8.6, y)
    # receiving substation
    vbus(9.0, -1.2, 3.0, "345 kV")
    ax.plot([9.0, 11.6], [1.5, 1.5], **wire)
    _breaker(ax, 9.5, 1.5)
    transformer(10.3, 1.5)
    _breaker(ax, 11.1, 1.5)
    ax.text(10.3, 1.05, "autotransformer\n345/138 kV", ha="center", va="top", fontsize=8.5)
    vbus(11.6, 0.6, 2.6, "138 kV")
    ax.plot([11.6, 14.2], [1.5, 1.5], **wire)
    _breaker(ax, 12.1, 1.5)
    transformer(12.9, 1.5)
    _breaker(ax, 13.7, 1.5)
    ax.text(12.9, 1.05, "138/13.8 kV\nΔ–Y grounded", ha="center", va="top", fontsize=8.5)
    vbus(14.2, 0.4, 2.6, "13.8 kV")
    for y in (2.2, 1.5, 0.8):
        ax.plot([14.2, 15.0], [y, y], **wire)
        _breaker(ax, 14.65, y)
        ax.annotate("", xy=(15.6, y), xytext=(14.9, y), arrowprops=dict(arrowstyle="-|>", color="black", lw=1.4))
    ax.text(15.0, 0.4, "radial\nfeeders", ha="center", va="top", fontsize=8.5)
    ax.text(5.2, 4.1, "plant switchyard: breaker-and-a-half", ha="center", fontsize=9, color=GRAY)
    ax.text(9.0, -1.6, "bulk supply substation", ha="center", fontsize=9, color=GRAY)
    ax.text(13.6, 3.3, "distribution substation", ha="center", fontsize=9, color=GRAY)
    plt.show()
