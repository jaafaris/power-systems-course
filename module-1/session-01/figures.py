"""Diagrams for the lessons of Session 1. Each function draws one figure."""
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

BLUE, RED, GREEN, GRAY = "#0f5c8c", "#b4431f", "#3c7a3c", "#6b7a89"
LIGHT = "#d6e6f0"
plt.rcParams.update({"figure.dpi": 120, "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False})


def canvas(width, height, xlim, ylim):
    fig, ax = plt.subplots(figsize=(width, height))
    ax.set(xlim=xlim, ylim=ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    return ax


def arrow(ax, start, end, color=BLUE, lw=2.0, style="-|>"):
    ax.annotate("", xy=end, xytext=start, zorder=4,
                arrowprops=dict(arrowstyle=style, color=color, lw=lw, mutation_scale=14))


def zigzag(ax, x, y, length, vertical=True, color=RED):
    """A resistor centred at (x, y)."""
    n, h = 7, 0.16
    t = [-length / 2] + [-length / 2 + length * (k + 0.5) / n for k in range(n)] + [length / 2]
    s = [0] + [h if k % 2 == 0 else -h for k in range(n)] + [0]
    xs, ys = (s, t) if vertical else (t, s)
    ax.add_patch(Rectangle((x - 0.2, y - length / 2) if vertical else (x - length / 2, y - 0.2),
                           0.4 if vertical else length, length if vertical else 0.4,
                           fc="white", ec="none", zorder=2))
    ax.plot([x + v for v in xs], [y + v for v in ys], color=color, lw=2, zorder=3)


def loop(ax, x0, x1, y0, y1):
    ax.plot([x0, x1, x1, x0, x0], [y1, y1, y0, y0, y1], color="black", lw=1.8, zorder=1)


def source(ax, x, y, label):
    ax.add_patch(Circle((x, y), 0.42, fc="white", ec=BLUE, lw=2, zorder=3))
    ax.text(x, y, label, ha="center", va="center", color=BLUE, zorder=5)


def water_and_circuit():
    ax = canvas(8.4, 3.7, (0, 11.6), (-0.6, 4.4))
    # water loop
    for x, y, w, h in ((0.5, 2.7, 1.8, 0.8), (0.5, 0.2, 4.2, 0.5)):
        ax.add_patch(Rectangle((x, y), w, h, fc=LIGHT, ec="black", lw=1.5))
    ax.plot([2.3, 4.0, 4.0], [2.95, 2.95, 0.7], color=BLUE, lw=9, solid_joinstyle="miter")
    ax.plot([4.0, 4.0], [2.3, 1.4], color="white", lw=11, solid_capstyle="butt")
    ax.plot([4.0, 4.0], [2.4, 1.3], color=BLUE, lw=3)
    ax.plot([1.0, 1.0], [0.7, 2.7], color=BLUE, lw=9)
    ax.add_patch(Circle((1.0, 1.7), 0.36, fc="white", ec="black", lw=1.5, zorder=3))
    ax.text(1.0, 1.7, "pump", ha="center", va="center", fontsize=8, zorder=5)
    arrow(ax, (1.75, 0.8), (1.75, 2.6), GRAY, 1.5, "<|-|>")
    ax.text(1.9, 1.7, "height", va="center", color=GRAY)
    ax.text(4.25, 1.85, "narrow\npipe", va="center", color=RED)
    ax.text(3.15, 3.2, "flow", ha="center", color=BLUE)
    ax.text(2.6, 4.0, "Water", ha="center", weight="bold")
    # circuit
    loop(ax, 7.2, 10.2, 0.45, 2.95)
    source(ax, 7.2, 1.7, "+\n–")
    zigzag(ax, 10.2, 1.7, 1.3)
    arrow(ax, (8.2, 2.95), (9.2, 2.95))
    arrow(ax, (9.2, 0.45), (8.2, 0.45))
    ax.text(8.7, 3.15, "current", ha="center", color=BLUE)
    ax.text(7.75, 1.7, "voltage", va="center", color=GRAY)
    ax.text(10.5, 1.7, "resistance", va="center", color=RED, fontsize=9)
    ax.text(8.7, 4.0, "Electricity", ha="center", weight="bold")
    plt.show()


def kettle_circuit():
    ax = canvas(6.6, 3.0, (-1.8, 6.4), (-0.5, 3.3))
    loop(ax, 0, 4, 0.2, 2.6)
    source(ax, 0, 1.4, "120 V")
    zigzag(ax, 4, 1.4, 1.3)
    arrow(ax, (1.4, 2.6), (2.6, 2.6))
    arrow(ax, (2.6, 0.2), (1.4, 0.2))
    ax.text(2, 2.8, "12.5 A out", ha="center", color=BLUE)
    ax.text(2, 0.38, "12.5 A back", ha="center", color=BLUE)
    ax.text(-0.6, 1.4, "outlet", ha="right", va="center")
    ax.text(4.35, 1.4, "heating element\n9.6 Ω", va="center", color=RED)
    plt.show()


def ohm_line():
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.plot([0, 150], [0, 150 / 9.6], color=BLUE, lw=2)
    ax.plot([0, 150], [0, 150 / 19.2], color=RED, lw=2)
    for v in (60, 120):
        ax.plot(v, v / 9.6, "o", color=BLUE)
        ax.annotate(f"{v} V gives {v / 9.6:.2f} A" if v == 60 else f"{v} V gives {v / 9.6:.1f} A",
                    (v, v / 9.6), xytext=(-8, 6), textcoords="offset points", ha="right", color=BLUE)
    ax.text(152, 150 / 9.6, "9.6 Ω", color=BLUE, va="center")
    ax.text(152, 150 / 19.2, "19.2 Ω", color=RED, va="center")
    ax.set(xlim=(0, 172), ylim=(0, 17), xlabel="Voltage (V)", ylabel="Current (A)")
    ax.grid(alpha=0.3)
    plt.show()


def long_wire():
    ax = canvas(8.0, 2.3, (0, 11), (0, 3.1))
    ax.plot([1.2, 9.8], [1.4, 1.4], color="black", lw=2, zorder=1)
    zigzag(ax, 5.5, 1.4, 2.0, vertical=False)
    arrow(ax, (2.2, 1.4), (3.4, 1.4))
    ax.text(2.8, 1.62, "1,000 A", ha="center", color=BLUE)
    ax.text(5.5, 1.75, "4 Ω in total", ha="center", color=RED)
    arrow(ax, (1.2, 0.75), (9.8, 0.75), GRAY, 1.3, "<|-|>")
    ax.text(5.5, 0.3, "100 km, uses up 4,000 V", ha="center", color=GRAY)
    ax.text(1.2, 2.3, "plant end", ha="center")
    ax.text(9.8, 2.3, "city end", ha="center")
    for x in (1.2, 9.8):
        ax.plot(x, 1.4, "o", color="black", ms=7)
    plt.show()


def tap_and_tub():
    ax = canvas(7.2, 2.9, (0, 10), (0, 4))
    for x0, stream, level, top, bottom in ((0.8, 7, 0.45, "wide open, short time", "high power, little energy"),
                                           (5.8, 2, 1.2, "a trickle, all day", "low power, more energy")):
        ax.add_patch(Rectangle((x0 + 0.05, 0.7), 3.3, level, fc=LIGHT, ec="none"))
        ax.plot([x0, x0, x0 + 3.4, x0 + 3.4], [2.1, 0.7, 0.7, 2.1], color="black", lw=2)
        ax.plot([x0 + 0.3, x0 + 1.7, x0 + 1.7], [3.1, 3.1, 2.7], color=GRAY, lw=8, solid_joinstyle="miter")
        ax.plot([x0 + 1.7, x0 + 1.7], [2.65, 0.7 + level], color=BLUE, lw=stream, solid_capstyle="butt")
        ax.text(x0 + 1.7, 3.5, top, ha="center", color=BLUE)
        ax.text(x0 + 1.7, 0.2, bottom, ha="center")
    plt.show()


def energy_areas():
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.2, 3.2))
    a.bar(7, 1500, width=0.062, align="edge", color=RED, ec=RED, lw=0.8)
    a.annotate("kettle: 0.093 kWh", (7.1, 1200), xytext=(9.5, 1200), va="center", color=RED,
               arrowprops=dict(arrowstyle="-", color=RED))
    a.bar(0, 10, width=24, align="edge", color=BLUE)
    a.set(xlim=(0, 24), ylim=(0, 1600), title="Same scale for both", ylabel="Power (W)")
    b.bar(0, 10, width=24, align="edge", color=BLUE)
    b.text(12, 5, "router: 10 W × 24 h = 0.24 kWh", ha="center", va="center", color="white")
    b.set(xlim=(0, 24), ylim=(0, 16), title="Zoom on the router")
    for ax in (a, b):
        ax.set_xlabel("Time (hours)")
        ax.set_xticks(range(0, 25, 6))
    plt.tight_layout()
    plt.show()


def prefix_stairs():
    ax = canvas(8.2, 3.7, (0, 12.2), (-0.1, 5.4))
    steps = (("1 W", "a small LED lamp uses\na few of these"), ("1 kW", "a kettle uses 1.5"),
             ("1 MW", "about 830 homes,\non average"), ("1 GW", "a large\npower plant"))
    for k, (name, text) in enumerate(steps):
        x, h = 0.2 + 3 * k, 0.7 + 0.85 * k
        ax.add_patch(Rectangle((x, 0), 2.8, h, fc=LIGHT, ec=BLUE, lw=1.5))
        ax.text(x + 1.4, h / 2 + (0.2 if k else 0), name, ha="center", va="center", color=BLUE, weight="bold", fontsize=12)
        ax.text(x + 1.4, h + 0.12, text, ha="center", va="bottom", fontsize=9)
        if k:
            ax.text(x + 1.4, 0.25, f"= 1,000 × {steps[k - 1][0]}", ha="center", color=RED, fontsize=9)
    plt.show()


def cord_circuit():
    ax = canvas(7.4, 3.2, (-1.9, 7.6), (-0.8, 3.4))
    loop(ax, 0, 5, 0.2, 2.6)
    source(ax, 0, 1.4, "120 V")
    zigzag(ax, 5, 1.4, 1.3, color=GREEN)
    for y in (2.6, 0.2):
        zigzag(ax, 2.5, y, 1.3, vertical=False)
    ax.text(2.5, 2.9, "cord, one wire: 0.05 Ω", ha="center", color=RED)
    ax.text(2.5, -0.35, "cord, other wire: 0.05 Ω", ha="center", color=RED)
    ax.text(2.5, 1.4, "12.5 A\neverywhere", ha="center", va="center", color=BLUE)
    arrow(ax, (0.6, 2.6), (1.5, 2.6))
    arrow(ax, (1.5, 0.2), (0.6, 0.2))
    ax.text(5.35, 1.4, "kettle:\nthe heat you want", va="center", color=GREEN)
    ax.text(-0.6, 1.4, "outlet", ha="right", va="center")
    plt.show()


def current_squares():
    ax = canvas(7.4, 3.2, (0, 10.4), (-0.7, 3.8))
    x = 0.4
    for n, text in ((1, "1 × the current\n1 × the waste"), (2, "2 × the current\n4 × the waste"),
                    (3, "3 × the current\n9 × the waste")):
        for i in range(n):
            for j in range(n):
                ax.add_patch(Rectangle((x + 0.8 * i, 0.4 + 0.8 * j), 0.8, 0.8, fc=RED, alpha=0.75, ec="white", lw=2))
        ax.text(x + 0.4 * n, 0.2, text, ha="center", va="top")
        x += 0.8 * n + 2.0
    plt.show()


def workshop_bars():
    fig, ax = plt.subplots(figsize=(7.6, 2.4))
    for y, loss, label in ((1, 5.0, "120 V, 100 A"), (0, 0.05, "1,200 V, 10 A")):
        ax.barh(y, 12 - loss, color=GREEN, height=0.55)
        ax.barh(y, loss, left=12 - loss, color=RED, height=0.55)
        ax.text((12 - loss) / 2, y, f"{12 - loss:g} kW arrives", ha="center", va="center", color="white")
    ax.text(9.5, 1, "5 kW wasted", ha="center", va="center", color="white")
    ax.text(12.15, 0, "0.05 kW wasted", va="center", color=RED)
    ax.set(yticks=(0, 1), yticklabels=("1,200 V, 10 A", "120 V, 100 A"), xlim=(0, 15),
           xticks=range(0, 13, 2), xlabel="Power (kW), 12 kW sent in both cases")
    plt.show()


def grid_loss_bars():
    volts = (138, 230, 345, 500, 765)
    share = [100 * (345e6 / (v * 1e3))**2 * 8 / 345e6 for v in volts]
    fig, ax = plt.subplots(figsize=(7.0, 3.2))
    ax.bar([str(v) for v in volts], share, color=[RED] + [BLUE] * 4, width=0.6)
    for k, s in enumerate(share):
        ax.text(k, s + 0.3, f"{s:.1f}%", ha="center")
    ax.set(ylim=(0, 17), xlabel="Voltage of the line (kV)", ylabel="Share of the power wasted (%)")
    plt.show()
