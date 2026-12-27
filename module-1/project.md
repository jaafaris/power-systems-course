---
jupytext:
  text_representation:
    extension: .md
    format_name: myst
kernelspec:
  display_name: Python 3
  language: python
  name: python3
---

# Module I Project: Delivering 1,350 MW

**Module I · Project · 60 minutes in class, plus self-study**

```{admonition} Before you start
:class: important
This project uses all four sessions of Module I:

- [Session 1](session-01.md): components, power, line models, power flow between buses and frequency. The two optional pages on [generation](../reference/generation.md) and [network structure](../reference/network-structure.md) add detail.
- [Session 2](session-02.md): phasors, and active and reactive power.
- [Session 3](session-03.md): three-phase systems.
- [Session 4](session-04.md): per-unit values and single-line diagrams.

It also uses calculus: derivatives, and two simple differential equations in Sections P.5 and P.6. If this is your first contact with power systems, begin with [Lesson 1.1](session-01/lesson-1.md).
```

**What does it take to deliver 1,350 MW from a plant 100 km away, and what happens when that plant is suddenly lost?**

This project answers that question for one example. The plant, about the size of one large nuclear unit, joins a grid whose load is 40 GW ({numref}`fig-single-line`). Each step of the answer raises the next question, and each question needs one new piece of theory. {numref}`fig-roadmap` shows the path.

```{code-cell} ipython3
---
tags: [hide-input]
mystnb:
  figure:
    name: fig-single-line
    caption: |
      Single-line diagram of the example, in the three-line design of Section P.4. One line stands for three phases, and squares are circuit breakers. Conclude that the plant reaches the grid only through these lines, so both the lines and the plant itself can be lost.
  image:
    alt: Plant, step-up transformer, plant bus, three parallel 345 kV lines with breakers, grid bus and grid, with their main values.
---
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({"figure.dpi": 120, "font.size": 10, "axes.grid": True,
                     "grid.alpha": 0.3, "axes.spines.top": False,
                     "axes.spines.right": False, "legend.frameon": False})
BLUE, RED, GREEN, GRAY = "#0f5c8c", "#b4431f", "#3c7a3c", "#6b7a89"

fig, ax = plt.subplots(figsize=(8.4, 3.6))
ax.axis("off")
ax.set_aspect("equal")
wire = dict(color="black", lw=1.5, zorder=1)
ax.plot([0.9, 2.05], [0, 0], **wire)                       # generator to transformer
ax.plot([2.95, 3.9], [0, 0], **wire)                       # transformer to plant bus
ax.add_patch(plt.Circle((0.5, 0), 0.42, fc="white", ec=RED, lw=2))
ax.text(0.5, 0, "G", ha="center", va="center", color=RED, weight="bold")
for x in (2.32, 2.68):
    ax.add_patch(plt.Circle((x, 0), 0.28, fill=False, ec="black", lw=1.5))
for x in (3.9, 9.1):
    ax.plot([x, x], [-1.25, 1.25], color="black", lw=5, solid_capstyle="butt")
for y in (0.9, 0, -0.9):
    ax.plot([3.9, 9.1], [y, y], color=BLUE, lw=1.8, zorder=1)
    for x in (4.3, 8.7):
        ax.add_patch(plt.Rectangle((x - 0.1, y - 0.1), 0.2, 0.2, fc="white", ec="black", zorder=3))
    ax.text(6.5, y + 0.09, "450 MW", ha="center", va="bottom", color=BLUE, fontsize=9)
ax.plot([9.1, 9.75], [0, 0], **wire)
ax.add_patch(plt.Circle((10.45, 0), 0.7, fc="#e8edf1", ec=GRAY, lw=2))
ax.text(10.45, 0, "Grid", ha="center", va="center", weight="bold")
note = dict(ha="center", va="top", fontsize=9)
ax.text(0.5, -0.62, "Plant\n1,350 MW\n22 kV, 35 kA", **note)
ax.text(2.5, -0.62, "Step-up\ntransformer\n22/345 kV", **note)
ax.text(6.5, -1.3, "Three 345 kV lines, 100 km\n$X$ = 37.8 Ω each, δ = 8.2°, loss 20 MW", **note)
ax.text(10.45, -0.85, "load 40 GW\nstored energy\n240 GW·s", **note)
ax.text(3.9, 1.35, "Bus 1", ha="center", fontsize=9)
ax.text(9.1, 1.35, "Bus 2", ha="center", fontsize=9)
ax.set(xlim=(-0.4, 11.5), ylim=(-2.1, 1.75))
plt.show()
```

```{code-cell} ipython3
---
tags: [hide-input]
mystnb:
  figure:
    name: fig-roadmap
    caption: |
      The questions of this project and the relation that answers each one. Conclude that three physical ideas carry the whole story: losses, power transfer through a reactance, and the energy stored in rotors.
  image:
    alt: Eight questions in order, each linked to its key equation.
---
steps = [
    ("P.1  What does the plant join?",       r"at least $n$ branches for $n$ buses", BLUE),
    ("P.2  Which voltage?",                  r"$P_\mathrm{loss}=P^2R/(V^2\cos^2\varphi)$", BLUE),
    ("P.3  What makes the power flow?",      r"$P=(V_1V_2/X)\,\sin\delta$", BLUE),
    ("P.4  How many lines?",                 r"N-1 with the lowest of three limits", BLUE),
    ("P.5  What if the plant trips?",        r"$2H\,\dot\nu=-\Delta p+p_g-D\nu$", RED),
    ("P.6  How low does frequency go?",      r"nadir: a race between $H$ and $T_g$", RED),
    ("P.7  Who restores the system?",        r"$\dot p_s=-k_I\,\nu$", RED),
    ("P.8  What if the plant has no rotor?", r"$(2H+K_v)\,\dot\nu=-\Delta p+p_g-(D+K_d)\nu$", GREEN)]
fig, ax = plt.subplots(figsize=(8, 5))
ax.axis("off")
for i, (question, relation, col) in enumerate(steps):
    y = -i
    ax.text(0, y, question, va="center", color="white", weight="bold",
            bbox=dict(boxstyle="round,pad=0.45", fc=col, ec=col))
    ax.annotate("", (5.75, y), (5.05, y), arrowprops=dict(arrowstyle="->", color=GRAY))
    ax.text(5.9, y, relation, va="center", fontsize=11)
    if i:
        ax.annotate("", (0.25, y + 0.3), (0.25, y + 0.7), arrowprops=dict(arrowstyle="->", color=GRAY))
ax.set(xlim=(-0.2, 10.6), ylim=(-7.6, 0.6))
plt.show()
```

```{admonition} How to use this project
:class: tip
In every section, the text before the first heading marked **Study** is the core path. Together with the short paragraph that closes each section, it fits a 60-minute class: 6, 7, 11, 11, 13, 5, 4 and 3 minutes for Sections P.1 to P.8. The Study parts hold longer derivations and side topics.
```

Voltages are line-to-line rms values and powers are three-phase totals. All symbols are listed on the [notation page](../notation.md).

## P.1 The grid the plant joins

Before choosing a line, we must know what is at its far end. What is a grid, and where in it does a 1,350 MW plant belong?

The largest unit of a grid is a **synchronous interconnection**: generators and loads joined by AC lines, so that all rotors turn at the same average electrical speed. North America has four: Eastern, Western, Texas and Quebec {cite:p}`nercbal2021`. Each one balances its own power and has its own frequency. Power crosses between them mostly through converter links, which rectify to DC and invert back to AC. A few ties use a **variable-frequency transformer** instead, a rotary transformer whose rotor turns slowly to absorb the difference in frequency. Examples are Langlois, between Quebec and New York {cite:p}`mcnabb2005`, and Laredo, between Texas and Mexico {cite:p}`fairley2007`, each for up to 100 MW. All these ties are small beside 1,350 MW, so our plant must be balanced inside its own interconnection. The [network structure page](../reference/network-structure.md) derives why a weak AC tie cannot do this job.

Inside an interconnection, the network has two forms. Transmission is **meshed**: most buses are connected by more than one path. Distribution feeders are usually operated as **radial** trees, with one path from source to load. A count explains the difference. A connected network with $n$ buses needs at least $n-1$ branches. With exactly $n-1$ it is a tree, and losing any branch splits it. To survive the loss of any one branch, every bus needs at least two. Each branch has two ends, so the network needs at least $2n/2=n$ branches. This condition is necessary but not sufficient, and it concerns connection only: the surviving paths must also be able to carry the power, and the [network structure page](../reference/network-structure.md) derives how the power divides among them.

Loops have a price beyond the extra lines. Parallel paths lower the impedance seen from a fault, so the fault current is higher (Session 16). It also arrives from both sides, so simple overcurrent relays no longer find the fault (Sessions 19 and 20). It is worth paying where one line serves a region, and usually not for a single feeder.

The two forms sit at different voltages:

```{figure} ../_static/grid-architecture.svg
:name: fig-grid-architecture
:alt: Five stages in a row. Generation, transmission, subtransmission, distribution and customer, with voltage ranges.
:width: 100%

The path of power from generator to customer, with the U.S. voltage ranges of {cite:t}`doeprimer2015`. Conclude that voltage follows the amount of power on each path: it rises where power is collected and falls as power divides.
```

| Stage | Voltage (kV) {cite:p}`doeprimer2015` | Role |
|---|---|---|
| Generation | 5–34.5 | Limited by insulation space in machine slots |
| Transmission | 115–765 | Bulk power, meshed |
| Subtransmission | 34–69 | Supply of distribution substations |
| Distribution | below 34 | Many small deliveries, mostly radial |

A 1,350 MW plant belongs at the transmission level. At a generator voltage of 22 kV, its current would be $1350/(\sqrt3\times22)=35$ kA. A step-up transformer at the plant reduces this, and the line starts from there.

### Study: substations

The step-up transformer stands in a substation, where the network changes voltage, topology or both. A substation has four jobs. Transformers connect voltage levels. Circuit breakers isolate a faulted element and leave the rest in service. Tap changers, capacitors and reactors adjust voltage and reactive power locally, for a reason that Section P.3 will give. Instrument transformers feed the relays and the control center (Sessions 18 and 28).

Lines meet at substations, so one substation fault can remove several of them. How many depends on the bus scheme; the [network structure page](../reference/network-structure.md) compares the five main schemes.

---

We now know what the plant joins: a meshed transmission network inside one synchronous interconnection, reached through a step-up transformer. We do not yet know which voltage the transformer should step up to.

## P.2 Which voltage?

U.S. transmission offers classes from 115 to 765 kV. Which one should carry 1,350 MW over 100 km?

The first consideration is loss. Take a balanced line with resistance $R$ (Ω per phase) that delivers a power $P$ (W) at line-to-line voltage $V$ (V) and power factor $\cos\varphi$. Neglect the shunt current, so that one current $I$ (A) flows along the whole line. Each phase delivers $(V/\sqrt3)I\cos\varphi$, and three phases deliver

$$
P = \sqrt3\,VI\cos\varphi
\quad\Rightarrow\quad
I=\frac{P}{\sqrt3\,V\cos\varphi}.
$$

Each phase dissipates $I^2R$, so the line loses

$$
P_\text{loss}=3I^2R=\frac{P^2R}{V^2\cos^2\varphi}.
$$ (eq-line-loss)

At fixed power and conductor, doubling the voltage divides the loss by four. A power factor of 0.9 instead of 1 raises it by $1/0.81$, or 23%, with no extra useful power. The equation omits charging current (Session 8) and corona.

To apply it we need real lines. MISO, a U.S. grid operator, publishes a typical conductor, a thermal rating and an exploratory cost for each voltage class {cite:p}`misocost2021`; we use its Iowa costs. The resistance follows from the conductor area, with an aluminum resistivity of $2.83\times10^{-8}$ Ω·m at 20 °C and a conductor at 50 °C. For the yearly cost we assume a capital charge of 10% per year, energy at 40 USD/MWh and a loss factor of 0.35, which is the mean of $I^2$ divided by its peak value.

```{code-cell} ipython3
---
tags: [hide-input]
mystnb:
  figure:
    name: fig-economic-voltage
    caption: |
      Yearly cost per kilometre of carrying 1,350 MW, with the fewest circuits that respect the thermal rating at 0.95 power factor. Conclude that 500 kV is cheapest for this plant: 230 kV needs three circuits, and 345 kV saves a little capital but loses far more energy.
  image:
    alt: Stacked bars of capital and loss cost for 230, 345 and 500 kV. The 500 kV bar is the lowest.
---
P_plant, length = 1350.0, 100.0                 # MW, km
kV      = np.array([230, 345, 500])
capex   = np.array([1.9, 3.1, 3.3]) * 1e6 / 1.609344    # USD/km (MISO, Iowa)
kcmil   = np.array([795, 2*795, 3*954])                 # aluminum per phase
rating  = np.array([657, 1792, 2598])                   # MVA
rho50   = 2.83e-8 * (1 + 0.00403 * 30)                  # ohm m at 50 C
r_km    = rho50 / (kcmil * 0.5067e-6) * 1000            # ohm/km per phase

def loss_MW(P, m=1):
    """Loss of m equal parallel circuits over the whole length, unity power factor."""
    return m * (P / m / kV)**2 * r_km * length

def cost_parts(P, m):
    """Capital and loss cost, thousand USD per km and year (assumed prices)."""
    return 0.10 * m * capex / 1e3, 8760 * 0.35 * 40 * loss_MW(P, m) / length / 1e3

m_min = np.ceil(P_plant / 0.95 / rating)
cap_c, loss_c = cost_parts(P_plant, m_min)

fig, ax = plt.subplots(figsize=(6.5, 3.4))
names = [f"{v} kV\n{int(m)} circuit{'s' if m > 1 else ''}" for v, m in zip(kV, m_min)]
ax.bar(names, cap_c, color=BLUE, width=0.55, label="Capital")
ax.bar(names, loss_c, bottom=cap_c, color=RED, width=0.55, label="Losses")
for i, tot in enumerate(cap_c + loss_c):
    ax.text(i, tot + 8, f"{tot:.0f}", ha="center")
ax.set(ylabel="Yearly cost (thousand USD/km)", ylim=(0, 540))
ax.legend()
plt.show()

for v, l, s in zip(kV, loss_MW(P_plant), rating):
    print(f"{v} kV, one circuit: I = {P_plant/np.sqrt(3)/v:.2f} kA, "
          f"loss = {l:.0f} MW ({100*l/P_plant:.1f}%), rating {s} MVA")
```

One 230 kV circuit would lose 271 MW, and its rating of 657 MVA forbids the attempt. One 345 kV circuit loses 60 MW, or 4.5%. One 500 kV circuit loses 16 MW, or 1.2%, and has the lowest total cost.

**The cost model favors 500 kV, but we will use 345 kV.** We assume that the regional grid around the plant is already a 345 kV network. A lone 500 kV line would then need transformers at its far end and spare equipment of its own, which the model does not include. Section P.4 will show what the choice costs us.

For comparison, U.S. transmission and distribution together lost about 5% of the electricity they carried in 2018–2022 {cite:p}`eialosses`.

### Study: Kelvin's law and the economic voltage

Why is there a best voltage at all? Let the investment per metre of line be $\kappa_0+\kappa_1V+3\kappa_2A$. The term $\kappa_1V$ stands for insulators, taller structures and wider clearances, and $3\kappa_2A$ is metal, with $A$ the conductor area per phase (m²). Capital costs a fraction $a$ (1/yr) of the investment each year, and one watt of peak loss costs $w$ (USD/(W·yr)). With resistivity $\rho$ (Ω·m) and unity power factor, the yearly cost per metre is

$$
\Gamma(A,V)=a(\kappa_0+\kappa_1V+3\kappa_2A)+3w\rho\,\frac{I^2}{A}.
$$

At fixed $V$, and so at fixed $I$, setting $\partial\Gamma/\partial A=3a\kappa_2-3w\rho I^2/A^2=0$ gives

$$
A^\star=I\sqrt{\frac{w\rho}{a\kappa_2}}.
$$ (eq-kelvin)

This is **Kelvin's law**: at the best size, the metal and the losses cost the same per year, and the best current density depends on prices only. The two equal terms add to $6I\sqrt{w\rho a\kappa_2}$. With $I=P/(\sqrt3V)$,

$$
\Gamma(V)=a\kappa_0+a\kappa_1V+\frac{2\sqrt3\,P\sqrt{w\rho a\kappa_2}}{V}.
$$

Insulation cost rises with $V$, and conductor and loss cost fall with it. Setting $d\Gamma/dV=0$ gives the minimum

$$
V^\star=\left(\frac{2\sqrt3\,P\sqrt{w\rho a\kappa_2}}{a\kappa_1}\right)^{1/2}\propto\sqrt P .
$$ (eq-economic-voltage)

As a grid divides its power among substations and then feeders, the economic voltage falls at every split. The voltage levels of Section P.1 are this equation applied repeatedly. The model ignores standard sizes and transformers, so it explains the trend and not the exact classes.

---

We now know that high voltage keeps the loss small. 500 kV would be cheapest, but the regional grid is 345 kV, so we use that and lose 60 MW on one circuit. But a voltage and a conductor do not push power by themselves. We still do not know what makes 1,350 MW flow from the plant to the grid.

## P.3 How does the power flow?

What must differ between the two ends of the line for 1,350 MW to flow through it?

Let the plant end be bus 1 and the grid end bus 2, with voltages $\bar V_1=V_1e^{j\delta}$ and $\bar V_2=V_2$. The angle $\delta$ (rad) is the lead of bus 1. The line is a series impedance $\bar Z=R+jX$ (Ω per phase), and we neglect its shunt capacitance until Section P.4. The phase current is $\bar I=(\bar V_1-\bar V_2)/(\sqrt3\bar Z)$, so the complex power leaving bus 1 is

$$
\bar S_1=3\,\frac{\bar V_1}{\sqrt3}\,\bar I^*=\frac{V_1^2-V_1V_2e^{j\delta}}{R-jX}.
$$

Multiply numerator and denominator by $R+jX$, write $Z^2=R^2+X^2$, and separate the real and imaginary parts:

$$
\begin{aligned}
P_1&=\frac{1}{Z^2}\left[R\left(V_1^2-V_1V_2\cos\delta\right)+X\,V_1V_2\sin\delta\right],\\
Q_1&=\frac{1}{Z^2}\left[X\left(V_1^2-V_1V_2\cos\delta\right)-R\,V_1V_2\sin\delta\right].
\end{aligned}
$$ (eq-pq-general)

For our line, $R$ is about a tenth of $X$. Setting $R=0$ gives

$$
P=\frac{V_1V_2}{X}\sin\delta,\qquad Q_1=\frac{V_1^2-V_1V_2\cos\delta}{X}.
$$ (eq-pq-lossless)

Active power flows from the leading angle to the lagging one, even if the lagging bus has the higher voltage. It cannot exceed $V_1V_2/X$, reached at $\delta=90°$. Beyond that angle the balance is unstable. A small increase of $\delta$ then *reduces* the exported power, the rotor at bus 1 accelerates, and synchronism is lost (Sessions 22 and 24). Even this maximum assumes that both ends can hold their voltages.

The active power is the same at both ends, but the reactive power is not. By symmetry, the reactive power delivered to bus 2 is $Q_2=(V_1V_2\cos\delta-V_2^2)/X$, and the line absorbs the difference:

$$
Q_1-Q_2=\frac{V_1^2+V_2^2-2V_1V_2\cos\delta}{X}=\frac{|\bar V_1-\bar V_2|^2}{X}=3XI^2 .
$$ (eq-q-loss)

The reactance of our line depends on its geometry. We assume a geometric mean spacing of 10.7 m between phases and two conductors of 14.07 mm radius per phase, 0.457 m apart. Session 7 derives the formulas used here.

```{code-cell} ipython3
---
tags: [hide-input]
mystnb:
  figure:
    name: fig-power-angle
    caption: |
      Power against angle for one 100 km, 345 kV line. Conclude that angle drives active power, that 1,350 MW needs 25 degrees on a single line, and that the linear approximation is good up to about 30 degrees.
  image:
    alt: Sine-shaped power-angle curve with its tangent and a marker at 1,350 MW.
---
f0 = 60.0
w0 = 2 * np.pi * f0
spacing, radius, bundle = 10.7, 0.01407, 0.457                          # m (assumed)
ell = 2e-7 * np.log(spacing / np.sqrt(0.7788 * radius * bundle))        # H/m
cap = 2 * np.pi * 8.854e-12 / np.log(spacing / np.sqrt(radius * bundle))  # F/m
V   = 345.0                                                             # kV
X   = w0 * ell * 1000 * length                                          # ohm
R   = r_km[1] * length                                                  # ohm

angle = lambda P: np.degrees(np.arcsin(P * X / V**2))                   # degrees
q_end = lambda P: V**2 / X * (1 - np.cos(np.radians(angle(P))))         # Mvar per end

d = np.linspace(0, 180, 361)
fig, ax = plt.subplots(figsize=(6.5, 3.6))
ax.plot(d, V**2 / X * np.sin(np.radians(d)), color=BLUE, label=r"$V^2\sin\delta/X$")
ax.plot(d[d <= 60], V**2 / X * np.radians(d[d <= 60]), "--", color=RED, label=r"$V^2\delta/X$")
ax.plot(angle(P_plant), P_plant, "o", color="black")
ax.annotate(f"1,350 MW at {angle(P_plant):.1f}°", (angle(P_plant), P_plant),
            xytext=(12, -12), textcoords="offset points")
ax.axvline(90, color=GRAY, lw=0.8)
ax.set(xlabel="Angle δ (degrees)", ylabel="Active power (MW)", xlim=(0, 180), ylim=(0, 3500))
ax.legend(loc="upper right")
plt.show()

print(f"X = {X:.1f} ohm, R = {R:.2f} ohm, maximum power = {V**2/X:.0f} MW")
print(f"1,350 MW on one line: angle {angle(P_plant):.1f} degrees, "
      f"{q_end(P_plant):.0f} Mvar needed at each end")
print(f"5% voltage difference, no angle: P = 0, Q1 = {V*0.05*V/X:.0f} Mvar")
```

The plant must run 25.4° ahead of the grid, and each end must supply 304 Mvar to feed the reactance. This result assumes that *both* end voltages are held at 345 kV, and it ignores the capacitance of the line. A 5% voltage difference without an angle would move 157 Mvar and no active power at all.

This suggests that angle and voltage do separate jobs. For small $\delta$ and $V_1\approx V_2\approx V$, $\sin\delta\approx\delta$ and $\cos\delta\approx1$, and {eq}`eq-pq-lossless` becomes

$$
P\approx\frac{V^2}{X}\,\delta,\qquad Q_1\approx\frac VX\,(V_1-V_2).
$$ (eq-decoupled)

Active power follows angle and reactive power follows voltage magnitude. This **decoupling** is the basis of the DC power flow (Session 12), and the reason why turbines control active power while capacitors and excitation control voltage. The linear form overestimates $P$ by 0.5% at 10° and by 4.7% at 30°. At larger angles the cross terms also grow: $\partial P/\partial V_1=(V_2/X)\sin\delta$ is half of $V/X$ at 30°. Heavily loaded systems are therefore coupled, which matters in voltage collapse (Session 26).

### Study: when decoupling fails

The argument needed $R\ll X$. Differentiate the general equations {eq}`eq-pq-general` at $\delta=0$, $V_1=V_2=V$:

$$
\begin{bmatrix}\Delta P_1\\ \Delta Q_1\end{bmatrix}
=\frac{V}{Z^2}
\begin{bmatrix}X&R\\-R&X\end{bmatrix}
\begin{bmatrix}V\,\Delta\delta\\ \Delta V_1\end{bmatrix}.
$$ (eq-rx-jacobian)

If $R\gg X$, the off-diagonal terms win and the roles are exchanged: active power follows voltage magnitude, and reactive power follows angle with a negative sign.

```{code-cell} ipython3
---
tags: [hide-input]
mystnb:
  figure:
    name: fig-coupling
    caption: |
      Size of the direct terms (X/Z) and cross terms (R/Z) of the sensitivity matrix, for the example line and for a low-voltage cable. Conclude that decoupling holds on transmission lines and reverses once R/X exceeds 1.
  image:
    alt: Direct sensitivity falls and cross sensitivity rises with R over X, crossing at one.
---
ratio = np.logspace(-1.5, 1, 200)
fig, ax = plt.subplots(figsize=(6.5, 3.2))
ax.semilogx(ratio, 1 / np.hypot(1, ratio), color=BLUE, label="direct: P–δ, Q–V  (X/Z)")
ax.semilogx(ratio, ratio / np.hypot(1, ratio), color=RED, label="cross: P–V, Q–δ  (R/Z)")
for name, q in (("345 kV line", R / X), ("0.4 kV cable", 0.208 / 0.080)):
    ax.plot([q, q], [1 / np.hypot(1, q), q / np.hypot(1, q)], "o", color="black", ms=4)
    ax.text(q, 1.05, f"{name}\nR/X = {q:.2f}", ha="center", fontsize=8)
ax.set(xlabel="R/X", ylabel="Relative sensitivity", ylim=(0, 1.3))
ax.legend(loc="center left", fontsize=8)
plt.show()
```

The cable is a common European type from the pandapower library {cite:p}`thurner2018,pandapowerstd`, with $R/X=2.6$. A rooftop solar plant that injects active power there raises the *voltage*. Since $X/Z$ and $R/Z$ are the cosine and sine of one angle, $\arctan(R/X)$, inverter controllers can rotate their variables by this angle to restore decoupling {cite:p}`debrabandere2007`.

---

We now know what moves the power: an angle of 25.4° on one line, with the voltage held at both ends by 304 Mvar each. The mathematics allows up to 3,146 MW. What is still missing is whether a line can do this in practice, when nothing may hold the voltage at the far end and the line itself can be lost.

## P.4 How many lines?

One line can carry 1,350 MW on paper. How many are needed to carry it reliably?

A line has three limits. The **thermal limit** protects the metal and the clearance under the sagging span. It fixes the current, here 1,792 MVA {cite:p}`misocost2021`, whatever the length. The **voltage limit** keeps the drop from end to end small, because equipment is built for a band around the nominal voltage. The **stability limit** keeps a margin to the maximum power of {eq}`eq-pq-lossless`. Practice allows a 5% voltage drop and keeps a 30% margin, so $\sin\delta\le0.7$ {cite:p}`misotackett2023`. The drop and the reactance grow with length, so the last two limits fall with length.

One assumption changes here. Section P.3 held both end voltages. Now we hold only the plant end, at 1.0 pu, and assume **no reactive support at the grid end**: the line delivers active power alone, and the voltage there falls as it must. We also include the line's capacitance.

{numref}`fig-loadability` shows all three. The vertical axis uses the **surge impedance loading** $P_\text{SIL}$, the load at which a line generates exactly the reactive power it absorbs ([Lesson 1.3](session-01/lesson-3.md)). The Study part derives it, together with the curves.

```{code-cell} ipython3
---
tags: [hide-input]
mystnb:
  figure:
    name: fig-loadability
    caption: |
      The three limits of the 345 kV line against length, with the usable region shaded. Markers show the load per line when one, two or three lines share 1,350 MW. Conclude that at 100 km the voltage drop is the binding limit, and that one line without support cannot carry the plant.
  image:
    alt: Thermal, voltage and stability limits against length, with markers at 100 km for one, two and three lines.
---
Zc   = np.sqrt(ell / cap)                             # ohm
beta = w0 * np.sqrt(ell * cap) * 1000                 # rad/km
SIL  = V**2 / Zc                                      # MW
volt = lambda q: 0.95**2 * np.sqrt(1 / 0.95**2 - np.cos(beta * q)**2) / np.sin(beta * q)
stab = lambda q: 0.95 * 0.7 / np.sin(beta * q)

L = np.linspace(15, 1000, 1000)                       # km
therm = np.full_like(L, rating[1] / SIL)
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(L, therm, color=RED, label="Thermal (1,792 MVA)")
ax.plot(L, volt(L), color=BLUE, label="5% voltage drop")
ax.plot(L, stab(L), color=GREEN, label="30% stability margin")
ax.fill_between(L, 0, np.minimum(np.minimum(therm, volt(L)), stab(L)), color=GRAY, alpha=0.15)
for m, mk in ((1, "s"), (2, "o"), (3, "^")):
    ax.plot(length, P_plant / m / SIL, mk, color="black", label=f"{m} line{'s' if m > 1 else ''} in service")
ax.set(xlabel="Line length (km)", ylabel="Power per line / SIL", ylim=(0, 6), xlim=(0, 1000))
ax.legend(fontsize=9)
plt.show()

limit = min(rating[1], volt(length) * SIL, stab(length) * SIL)
print(f"SIL = {SIL:.0f} MW. Limits at 100 km: thermal {rating[1]}, voltage {volt(length)*SIL:.0f}, "
      f"stability {stab(length)*SIL:.0f} MW")
print("without reactive support:\nlines   loss   angle   limit after losing one line")
for m in (1, 2, 3):
    safe = (m - 1) * limit
    print(f"  {m}   {loss_MW(P_plant, m)[1]:4.0f} MW  {angle(P_plant/m):4.1f}°  "
          f"{safe:5.0f} MW  {'secure' if safe >= P_plant else 'NOT secure'}")
s2 = np.sin(beta * length)**2                          # receiving voltage, 1,350 MW on one line
u  = P_plant / SIL
V2 = np.sqrt((1 + np.sqrt(1 - 4 * (1 - s2) * s2 * u**2)) / (2 * (1 - s2)))
print(f"all 1,350 MW on one line, no support: receiving voltage {V2:.2f} pu")

def support(v2, capacitance=True):
    """Mvar needed at the grid end to hold v2 (pu) with 1,350 MW on one line; angle in degrees."""
    b = Zc * np.sin(beta * length) if capacitance else X
    a = np.cos(beta * length) if capacitance else 1.0
    delta = np.arcsin(P_plant * b / (V * v2 * V))
    return (a * (v2 * V)**2 - V * v2 * V * np.cos(delta)) / b, np.degrees(delta)

for v2, c in ((0.95, True), (1.0, True), (1.0, False)):
    q, dl = support(v2, c)
    print(f"  hold {v2:.2f} pu, {'with' if c else 'without'} capacitance: {q:.0f} Mvar at the grid end, angle {dl:.1f}°")
print(f"capacitor rating for 0.95 pu: {support(0.95)[0] / 0.95**2:.0f} Mvar at nominal voltage")
gap = sum(cost_parts(P_plant, 3))[1] - sum(cost_parts(P_plant, 2))[1]
print(f"yearly cost of the third line: {gap * length / 1000:.0f} million USD")
three_345, two_500 = sum(cost_parts(P_plant, 3))[1], sum(cost_parts(P_plant, 2))[2]
print(f"three 345 kV lines: {three_345:.0f}, two 500 kV lines: {two_500:.0f} thousand USD/km/yr")
print(f"voltage limit of one 500 kV line, if Zc were the same: {volt(length)*500**2/Zc:.0f} MW")
```

At 100 km, one line can carry 1,003 MW before its voltage drops by 5%. The thermal and stability limits are higher. One line without support is therefore not enough, even with everything in service.

Two lines carry 675 MW each. The loss falls to 30 MW and the angle to 12.4°, and all limits are respected. But lines fail. The **N-1 criterion** says that the system must remain within its limits after the loss of any single element. The NERC planning standard applies it to the loss of a generator, a line or a transformer, among others {cite:p}`nerctpl001`. After losing one of the two lines, the other must carry 1,350 MW against a limit of 1,003 MW, and the receiving voltage would fall to 0.88 pu. Two lines alone are not secure. There are two ways to repair this.

**Design A: a third line.** Each line carries 450 MW, with a loss of 20 MW (1.5%) and an angle of 8.2°. After losing one, the other two can carry 2,006 MW, so no support is needed.

**Design B: two lines and reactive support at the grid end.** The binding limit is voltage, and reactive power raises voltage. After the loss of one line, holding 0.95 pu at the grid end takes about 150 Mvar. The angle is then 26.8°, inside the 44.4° limit, and the thermal rating is not reached, so the design is secure. Holding 1.0 pu would take 278 Mvar. The 304 Mvar of Section P.3 is this second case without the line's capacitance, which supplies the difference. The support must act at once after the outage. If it is a capacitor bank, its output falls with the square of the voltage, so 150 Mvar at 0.95 pu requires a rating of about 165 Mvar.

A planner would compare four things. *Cost:* in our model the third line costs about 18 million USD per year, so support is attractive if it costs less. *Losses:* 30 MW against 20 MW in normal operation, and 60 MW after an outage. *Margin:* A can carry 2,006 MW after an outage, while B is sized for 1,350 MW and needs more support for any growth. *Robustness:* B depends on equipment that must work when called, and while one of its lines is out for maintenance, the next outage disconnects the plant. We carry Design A through the rest of the project because it is the simpler one, not because it is always the better one.

The choice of 345 kV also has its price. If a 500 kV line had the same surge impedance, its voltage limit would be about 2,100 MW, so two lines would be secure without support. They would cost about 420 thousand USD/km per year against 600 for three lines at 345 kV, before transformers.

N-1 has a limit of its own: it assumes that outages are independent. Lines on one tower do not fail independently, so the standard treats two such circuits as a separate event {cite:p}`nerctpl001`.

### Study: where the limits come from

*Thermal.* Per metre of conductor, resistive heating and solar gain balance convection and radiation: $I^2r(\vartheta)+q_\text{sun}=q_\text{conv}(\vartheta)+q_\text{rad}(\vartheta)$. Here $r$ is the resistance (Ω/m) at conductor temperature $\vartheta$ and each $q$ is a heat flow (W/m). IEEE Std 738 gives the method for each term {cite:p}`ieee738`. The highest allowed $\vartheta$ fixes the current.

*Voltage and stability.* Now the shunt capacitance matters. Take a lossless line with inductance $\ell$ (H/m) and capacitance $c$ (F/m) per phase, and let $s$ (m) be the distance from the receiving end. The phase voltage $\bar U$ and current $\bar I$ obey

$$
\frac{d\bar U}{ds}=j\omega\ell\,\bar I,\qquad
\frac{d\bar I}{ds}=j\omega c\,\bar U
\quad\Rightarrow\quad
\frac{d^2\bar U}{ds^2}=-\beta^2\bar U,\quad \beta=\omega\sqrt{\ell c}.
$$

With values $\bar U_2,\bar I_2$ at the receiving end, the voltage at the sending end, a distance $d$ away, is

$$
\bar U_1=\bar U_2\cos\beta d+jZ_c\bar I_2\sin\beta d,\qquad Z_c=\sqrt{\ell/c}.
$$ (eq-lossless-line)

If the load is a resistance equal to the surge impedance $Z_c$, then $\bar U_1=\bar U_2e^{j\beta d}$. The magnitude is constant along the line, because the capacitance generates exactly what the inductance absorbs. This load is $P_\text{SIL}=V^2/Z_c$.

For the stability limit, solve {eq}`eq-lossless-line` for $\bar I_2$ and form $3\,\text{Re}(\bar U_2\bar I_2^*)$. The steps are those of {eq}`eq-pq-lossless`, with $X$ replaced by $Z_c\sin\beta d$:

$$
P=\frac{V_1V_2}{Z_c\sin\beta d}\,\sin\delta .
$$ (eq-long-line)

For the voltage limit, take a load of unity power factor. Then $\bar I_2$ is in phase with $\bar U_2$, the two terms of {eq}`eq-lossless-line` are perpendicular, and

$$
V_1^2=V_2^2\cos^2\beta d+\left(\frac{Z_cP}{V_2}\right)^2\sin^2\beta d
\;\Rightarrow\;
P=\frac{V_2^2}{Z_c}\,\frac{\sqrt{(V_1/V_2)^2-\cos^2\beta d}}{\sin\beta d}.
$$ (eq-voltage-limit)

With support, the voltage $V_2$ is held instead, and {eq}`eq-long-line` gives $\delta$. The imaginary part of $3\bar U_2\bar I_2^*$ is the reactive power the line delivers, $Q_2=(V_1V_2\cos\delta-V_2^2\cos\beta d)/(Z_c\sin\beta d)$. If it is negative, the grid end must supply $-Q_2$.

For a short line, $Z_c\sin\beta d\to\omega\ell d=X$, and {eq}`eq-long-line` returns to {eq}`eq-pq-lossless`.

The curves go back to {cite:t}`stclair1953` and {cite:t}`dunlop1979`. MISO quotes a surge impedance loading of 390 MW for a typical 345 kV line, and our geometry gives 401 MW. MISO also places the change from voltage to stability limits near 200 miles (320 km), while our curves cross at about 565 km. A likely reason is that Dunlop and co-authors include the system at each end, whose reactance uses up part of the angle. The bare-line model is thus optimistic for long lines.

---

We now know what delivery takes: three 345 kV lines, or two lines and about 150 Mvar of support at the grid end. We continue with three, which lose 20 MW. What neither design covers is the loss of the plant itself. No line or capacitor can replace 1,350 MW that is no longer generated.

## P.5 What happens when the plant trips?

The plant trips, and demand is still 40 GW. In that first moment, before any controller reacts, where does the missing power come from?

### Where the power comes from

It comes from the rotors. A rotor with moment of inertia $J$ (kg·m²) and mechanical speed $\omega_m$ (rad/s) stores $\tfrac12J\omega_m^2$. Relative to the machine rating $S_n$ (VA), at nominal speed $\omega_{m0}$, this defines the **inertia constant**

$$
H=\frac{\tfrac12J\omega_{m0}^2}{S_n}.
$$ (eq-H)

Its unit is J/VA = s: $H$ is the time for which the stored energy could supply rated power. ERCOT, the Texas operator, reports 3.8–4.34 s for its nuclear units, 2.9–4.5 s for coal and 1.1–9 s for combined-cycle units {cite:p}`ercotinertia2018`.

### How fast frequency falls

The kinetic energy of machine $i$ changes at the rate of its mechanical input minus its electrical output:

$$
\frac{d}{dt}\left(\tfrac12J_i\omega_{m,i}^2\right)=P_{m,i}-P_{e,i}.
$$

Assume that all rotors move together at one frequency $f$, and sum over them. The network stores a negligible amount of energy, so flows between machines cancel and the outputs add up to load plus losses, $P_e$. Electrical and mechanical speed have a fixed ratio in each machine, so $\omega_{m,i}/\omega_{m0,i}=f/f_0$ for all of them. With total mechanical power $P_m$ and total stored energy $E_k=\sum H_iS_{n,i}$,

$$
\frac{d}{dt}\left[E_k\left(\frac f{f_0}\right)^2\right]=\frac{2E_k}{f_0}\,\frac f{f_0}\,\frac{df}{dt}=P_m-P_e .
$$ (eq-swing-exact)

Frequency stays within a few percent of nominal, so $f/f_0\approx1$. Right after the loss of a generation $\Delta P$, $P_m-P_e=-\Delta P$, and the initial **rate of change of frequency** (RoCoF) is

$$
\left.\frac{df}{dt}\right|_{0^+}=-\frac{f_0\,\Delta P}{2E_k}.
$$ (eq-rocof)

We assume that the remaining machines store $E_k=240$ GW·s. Frequency then starts to fall at $60\times1.35/480=0.169$ Hz/s. This is an average. Rotor angles cannot jump, but the voltage angle at the plant's bus can, and by {eq}`eq-decoupled` each machine picks up extra power in proportion to $1/X_i$, with $X_i$ its reactance to that bus. Machines near the plant slow down first.

### Where it settles

To follow the frequency further, we write {eq}`eq-swing-exact` in per unit. With $f/f_0\approx1$ it reads

$$
\frac{2E_k}{f_0}\,\frac{df}{dt}=P_m-P_e .
$$

Divide both sides by a power base $S_b$ and write $p=P/S_b$:

$$
2\,\frac{E_k}{S_b}\,\frac{1}{f_0}\frac{df}{dt}=p_m-p_e .
$$

Two definitions simplify the left side. The ratio $E_k/S_b$ is the inertia constant $H$ of the whole system, by analogy with {eq}`eq-H`. The per-unit frequency deviation is $\nu=(f-f_0)/f_0$, and since $f_0$ is constant, $d\nu/dt=(1/f_0)\,df/dt$. The result is the **aggregate swing equation**:

$$
2H\,\frac{d\nu}{dt}=p_m-p_e .
$$ (eq-swing)

We take $S_b=40$ GVA, equal to the load, so $H=240/40=6$ s.

Before the trip, $p_m=p_e=p_0$. The trip removes $\Delta p=\Delta P/S_b$ from $p_m$, and two effects then stop the fall. The first is **load damping**: motors slow down and draw less power, so $p_e=p_0+D\nu$, with $\nu<0$. NERC's worked Texas example uses 2.44% of load per hertz {cite:p}`nercbal2021`, so $D=0.0244\times60=1.46$ on a base equal to the load. The second is the **governor**, which adds a turbine power $p_g$, so $p_m=p_0-\Delta p+p_g$. The **droop** $R_g$ is the per-unit frequency change that calls for a 1 pu change in power, typically 5% {cite:p}`nercbal2021`. The governor thus asks for $-\nu/R_g$, and the turbine follows with a lag, which we represent by one time constant $T_g$ (s). Substituting both in {eq}`eq-swing`, $p_0$ cancels:

$$
2H\,\frac{d\nu}{dt}=-\Delta p+p_g-D\nu,\qquad
T_g\,\frac{dp_g}{dt}=-\frac{\nu}{R_g}-p_g .
$$ (eq-sfr)

This pair is a simplified relative of the model of {cite:t}`anderson1990`. Only units with spare capacity respond, so $1/R_g$ sums over those alone. We assume that they make up 30% of the base, which gives $1/R_g=0.3/0.05=6$.

Setting both derivatives to zero gives the steady state:

$$
\nu_\text{ss}=-\frac{\Delta p}{D+1/R_g}=-\frac{\Delta p}{K},\qquad K=D+\frac1{R_g}.
$$ (eq-steady)

For our plant, $\Delta p=1.35/40=0.0338$ and $K=7.46$. The frequency settles 0.27 Hz low, at 59.73 Hz. Governors then supply 1,086 MW and the load has shrunk by 264 MW. Inertia is absent: it sets how fast the system moves, not where it settles. The deviation is not zero, because a governor needs an error in order to act. Units share the loss in proportion to $S_{n,i}/R_{g,i}$, without communication. If they run out of reserve, only $D$ remains and the frequency falls much further.

### Why frequency is common and voltage is local

Why do we speak of one frequency, when Section P.3 gave each bus its own voltage? If two buses had steady frequencies $f_1\ne f_2$, the angle between them would grow as $d\delta/dt=2\pi(f_1-f_2)$, and the power $(V_1V_2/X)\sin\delta$ would swing forever. With a difference of only 0.01 Hz, $\delta$ makes a full turn every 100 s. A synchronous steady state therefore requires one frequency everywhere, and the slope $\partial P/\partial\delta$ enforces it: a machine that runs ahead exports more and slows down. Voltage has no such mechanism. Two buses can hold different magnitudes forever, and the reactive flow that would level them is absorbed along the way by {eq}`eq-q-loss`. **Frequency is a system quantity and voltage is a local one.** During a transient, however, regions do swing against each other (Session 23).

### A check against real grids

Is the example realistic? NERC reports the measured response of the four interconnections {cite:p}`nercbal2021`:

| System | Response (MW per 0.1 Hz) | Drop for 1,000 MW (Hz) |
|---|---|---|
| Eastern | 2,103 | 0.048 |
| Western | 1,539 | 0.065 |
| Texas | 674 | 0.148 |
| Quebec | 599 | 0.167 |
| Our example, $KS_b/f_0$ | 497 | 0.201 |

Our grid is somewhat weaker than Texas. Size helps: the same loss disturbs Texas three times as much as the Eastern Interconnection.

The slope can be checked against a real event. On 9 August 2019, a lightning strike in Great Britain was followed by the near-simultaneous loss of several generators. The system stored 210 GW·s and was secured against a loss of 1,000 MW {cite:p}`eso2019`. With $f_0=50$ Hz, {eq}`eq-rocof` gives 0.119 Hz/s for that loss. The first losses added up to 1,131 MW, which gives 0.135 Hz/s. Small embedded generators had relays set to trip at 0.125 Hz/s, and about 350 MW of them disconnected. The total reached 1,691 MW, and automatic load shedding began at 48.8 Hz. The planned loss lay just below the relay setting and the real one just above it. This is a consistency check, not a reconstruction, because the losses did not occur at one instant. It also shows the weakness of N-1: one strike, several losses.

---

We now know where the missing power comes from: first from the rotors, then from governors and load. We also know both ends of the event: frequency starts to fall at 0.169 Hz/s and settles near 59.73 Hz. What is missing is the path between them. The governors are slow, so frequency can pass well below its final value, and load shedding depends on that lowest point.

## P.6 Watching it happen

How low does the frequency go before the governors catch it?

The initial slope depends on inertia and the response on the lag $T_g$, so the lowest point, the **nadir**, is a race between them. We assume $T_g=8$ s and solve the equations twice: with 240 GW·s, and with half of it. For scale, the lowest value recorded in Texas up to 2017 was 130 GW·s, and ERCOT treats 100 GW·s as critical for its own system {cite:p}`ercotinertia2018`.

The simulation keeps the factor $f/f_0$ of {eq}`eq-swing-exact` and gives the governors a deadband of 36 mHz, the value in NERC's example {cite:p}`nercbal2021`. The dashed curves are the analytical solution without these two details, derived below.

```{code-cell} ipython3
---
tags: [hide-input]
mystnb:
  figure:
    name: fig-frequency
    caption: |
      Frequency after the loss of the 1,350 MW plant. Solid: simulation. Dashed: analytical solution of the linear model. Conclude that halving the stored energy doubles the initial slope and deepens the nadir, but leaves the steady state unchanged.
  image:
    alt: Frequency against time for high and low inertia, with nadirs marked and a common steady state.
---
from scipy.integrate import solve_ivp

Sb, Tg, D, invR = 40_000.0, 8.0, 1.46, 6.0          # MVA, s, pu, pu
dp = P_plant / Sb

def analytic(Ek, D=D, invR=invR, dp=dp, Tg=Tg):
    """Return RoCoF (Hz/s), nadir time (s), nadir (Hz), steady state (Hz), f(t)."""
    M, K = 2 * Ek * 1000 / Sb, D + invR
    sig = (M + D * Tg) / (2 * M * Tg)
    wr = np.sqrt(complex(K / (M * Tg) - sig**2))    # imaginary if overdamped
    nu_c = dp / K
    nu_s = (sig * nu_c - dp / M) / wr
    f = lambda t: f0 * (1 - dp / K + np.real(
        np.exp(-sig * t) * (nu_c * np.cos(wr * t) + nu_s * np.sin(wr * t))))
    if wr.imag == 0:                                # oscillatory: nadir formula
        tn = np.arctan2(wr.real * Tg, sig * Tg - 1) / wr.real
    else:                                           # overdamped: search
        t = np.linspace(0, 60, 60001)
        tn = t[f(t).argmin()]
    return -f0 * dp / M, tn, f(tn), f0 * (1 - dp / K), f

def simulate(Ek, deadband=0.036, t_end=40):
    M, db = 2 * Ek * 1000 / Sb, deadband / f0
    def rhs(t, z):
        nu, pg = z
        err = np.sign(nu) * max(abs(nu) - db, 0.0)
        return [(-dp + pg - D * nu) / (M * (1 + nu)), (-invR * err - pg) / Tg]
    return solve_ivp(rhs, (0, t_end), [0, 0], max_step=0.02, rtol=1e-8, atol=1e-10)

fig, ax = plt.subplots(figsize=(7.5, 4.2))
rows = []
for Ek, col in ((240, BLUE), (120, RED)):
    rocof, tn, fn, fss, f_lin = analytic(Ek)
    sol = simulate(Ek)
    fsim = f0 * (1 + sol.y[0])
    i = fsim.argmin()
    ax.plot(sol.t, fsim, color=col, label=f"$E_k$ = {Ek} GW·s ($H$ = {Ek*1000/Sb:.0f} s)")
    ax.plot(sol.t, f_lin(sol.t), "--", color=col, lw=1)
    ax.plot(sol.t[i], fsim[i], "v", color=col, ms=8)
    ax.annotate(f"nadir {fsim[i]:.2f} Hz", (sol.t[i], fsim[i]), xytext=(8, -12),
                textcoords="offset points", color=col)
    slope = (fsim[1] - fsim[0]) / (sol.t[1] - sol.t[0])
    rows.append((Ek, rocof, slope, tn, sol.t[i], fn, fsim[i], fss, fsim[-1]))
ax.axhline(fss, color=GRAY, lw=0.8, ls=":")
ax.text(40, fss + 0.012, "steady state, linear model", color=GRAY, ha="right")
ax.set(xlabel="Time after the trip (s)", ylabel="Frequency (Hz)", xlim=(0, 40), ylim=(59.25, 60.03))
ax.legend(loc="upper right")
plt.show()

print("  Ek   |  RoCoF (Hz/s)   | nadir time (s) |    nadir (Hz)     | steady state (Hz)")
print(" GW s  | formula    sim  | formula   sim  | formula     sim   | formula     sim")
for q in rows:
    print("{:5d}  | {:6.3f}  {:6.3f}  | {:5.2f}   {:5.2f}  | {:.3f}   {:.3f}  | {:.3f}   {:.3f}".format(*q))
```

With 240 GW·s, the simulated frequency reaches 59.46 Hz after 6.5 s. With 120 GW·s it falls twice as fast and reaches 59.34 Hz after 4.1 s. Texas begins to shed load at 59.3 Hz {cite:p}`ercotinertia2018`, so on that standard both cases pass, the second only just.

The simulated nadir is about 0.02 Hz below the formula, because governors wait for the deadband. For the same reason it settles at 59.70 Hz instead of 59.73 Hz. The model has one governor type, unlimited reserve and no protection (Session 25 goes further).

### Study: the nadir

Write $M=2H$. Differentiate the first equation of {eq}`eq-sfr`, multiply by $T_g$, and use the second to eliminate $p_g$:

$$
MT_g\ddot\nu+(M+DT_g)\dot\nu+K\nu=-\Delta p .
$$ (eq-second-order)

This is a damped oscillator with $\sigma=(M+DT_g)/(2MT_g)$, $\omega_n^2=K/(MT_g)$ and $\omega_r=\sqrt{\omega_n^2-\sigma^2}$. The initial conditions are $\nu(0)=0$ and $\dot\nu(0)=-\Delta p/M$. For $\omega_n>\sigma$,

$$
\nu(t)=\nu_\text{ss}+e^{-\sigma t}\left(\nu_c\cos\omega_rt+\nu_s\sin\omega_rt\right),\quad
\nu_c=\frac{\Delta p}K,\quad
\nu_s=\frac{\sigma\nu_c-\Delta p/M}{\omega_r}.
$$ (eq-y)

In the derivative, the cosine coefficient is $\omega_r\nu_s-\sigma\nu_c=-\Delta p/M$. The sine coefficient is $-(\omega_r\nu_c+\sigma\nu_s)$. Using $\omega_r^2+\sigma^2=\omega_n^2$ and $\omega_n^2\nu_c=\Delta p/(MT_g)$, it equals $-(\Delta p/M)(1-\sigma T_g)/(\omega_rT_g)$. Therefore

$$
\dot\nu(t)=-\frac{\Delta p}{M}\,e^{-\sigma t}\left[\cos\omega_rt+\frac{1-\sigma T_g}{\omega_rT_g}\sin\omega_rt\right],
$$

and the nadir is at the first positive solution of

$$
\tan\omega_rt_n=\frac{\omega_rT_g}{\sigma T_g-1}.
$$ (eq-nadir)

If $T_g\to0$, governors act instantly, {eq}`eq-sfr` becomes first order and there is no nadir below the steady state. If $T_g\to\infty$, no response arrives and the frequency settles at $-\Delta p/D$, here 1.4 Hz low.

---

We now know the whole path: a fall, a nadir of 59.46 Hz after 6.5 s, and a recovery to 59.70 Hz, slightly below the formula because of the governor deadband. There it stays. The governors have stopped the fall but not repaired it: frequency is still low, and their reserve is in use. What is missing is the control that finishes the job.

## P.7 Who restores the system?

Thirty seconds after the trip, the grid is stable at 59.70 Hz. Who brings it back to 60 Hz, and is it safe in the meantime?

Control works in layers, and each layer corrects what the faster one leaves behind. NERC gives these typical times {cite:p}`nercbal2021`:

| Layer | Typical time | In our event | What it leaves behind |
|---|---|---|---|
| Inertia | 0–12 s | Limits the slope to 0.169 Hz/s | A falling frequency |
| Primary (governors, load) | 10–60 s | Stops the fall at 59.46 Hz, settles at 59.70 Hz | An offset |
| Secondary (AGC) | 1–10 min | Replaces 1,350 MW, returns to 60 Hz | Reserves in use, output not economic |
| Tertiary (reserves, dispatch) | 10 min to hours | Restores reserves with the cheapest units | – |

The missing job belongs to **automatic generation control** (AGC). It adds a power $p_s$ to the right side of the swing equation and integrates the error, $dp_s/dt=-k_I\nu$ with $k_I>0$ (1/s). In a steady state $dp_s/dt=0$, so $\nu$ must be zero. Droop cannot do this, because its output exists only while the error does.

Whether the grid is safe in the meantime is a question about its **operating state**. {cite:t}`dyliacco1967` organized control around such states, and {cite:t}`fink1978` defined control objectives for different levels of emergency. The common scheme asks two things: are all limits respected now, and would they still be after a credible outage?

| State | Now? | After an outage? | In our example |
|---|---|---|---|
| Normal | Yes | Yes | Three lines, or two with support, and the plant in service |
| Alert | Yes | No | Two lines without support, or reserve used up after the trip |
| Emergency | No | – | One line without support carrying 1,350 MW at 0.88 pu |
| In extremis | No, breaking up | – | Load shedding, islands |
| Restorative | Partly | – | Reconnecting load and generators |

After the trip, the system is in the alert state. Nothing is overloaded, but a second large loss would find little reserve. Rebuilding that reserve is the job of the tertiary layer (Sessions 13 and 25).

### Study: why the layers are separated in time

If AGC were as fast as the governors, the two loops could excite each other. With a clear separation, each can be designed as if the faster ones had settled (Session 25).

---

We now know how the system recovers: inertia buys seconds, governors buy minutes, and AGC and dispatch restore the normal state. Every step began with energy stored in rotors. What is still open is what happens when the plants have no rotors.

## P.8 What if the plant is wind, solar or batteries?

Suppose the 1,350 MW come from wind, solar or batteries behind power converters. Which parts of the story change?

The delivery does not. Losses, the angle, the three limits and N-1 depend on the lines, so the choice between a third line and about 150 Mvar of support stays the same. The support must be at the grid end, so the plant's own converters cannot provide it, but a battery placed there could. What changes is the event. A converter imposes no relation between grid frequency and stored energy, so such a plant adds nothing to $E_k$. One plant matters little: at $H=4$ s and 1,500 MVA, a synchronous unit of this size stores 6 GW·s, 2.5% of our 240. But when inverters replace much of the fleet, $E_k$ falls while the largest loss stays the same. This is the 120 GW·s case of Section P.6.

The converter's response is a control law, and it can be chosen. Let a battery change its power by $p_c=-K_v\,d\nu/dt-K_d\,\nu$, with gains $K_v$ (s) and $K_d$ (pu). Adding $p_c$ to {eq}`eq-sfr` and collecting terms gives

$$
(2H+K_v)\frac{d\nu}{dt}=-\Delta p+p_g-(D+K_d)\nu .
$$ (eq-converter)

$K_v$ acts as inertia, often called virtual inertia. $K_d$ acts as load damping, which is a droop without the turbine lag $T_g$.

```{code-cell} ipython3
---
tags: [hide-input]
mystnb:
  figure:
    name: fig-inertia-sweep
    caption: |
      Nadir after the loss of the plant against stored energy, from the analytical solution. Conclude that low inertia is harmful because the response is slow: at 120 GW·s, a fast droop of 3 pu raises the nadir more than doubling the inertia does.
  image:
    alt: Nadir rises with stored energy, and a fast converter droop raises it further.
---
E = np.linspace(80, 400, 100)
fig, ax = plt.subplots(figsize=(6.5, 3.4))
ax.plot(E, [analytic(e)[2] for e in E], color=BLUE, label="Governors only")
ax.plot(E, [analytic(e, D=D + 3)[2] for e in E], color=GREEN, label="With fast droop (3 pu)")
ax.axhline(59.3, color=RED, lw=1, ls="--")
ax.text(400, 59.31, "load shedding in Texas, 59.3 Hz", color=RED, ha="right", fontsize=8)
ax.set(xlabel="Stored energy (GW·s)", ylabel="Nadir (Hz)", ylim=(59.2, 59.9))
ax.legend(loc="upper left", fontsize=9)
plt.show()

for label, e, extra in (("240 GW s", 240, 0), ("120 GW s", 120, 0), ("120 GW s + fast droop", 120, 3)):
    fn = analytic(e, D=D + extra)[2]
    print(f"{label:22s} nadir {fn:.2f} Hz, converter power at the nadir {extra*(1 - fn/f0)*Sb:.0f} MW")
```

In the linear model, the nadir is 59.48 Hz at 240 GW·s and 59.36 Hz at 120 GW·s. A fast droop of 3 pu raises the second to 59.65 Hz. It is not free: the converters supply about 690 MW at the nadir and must have held it in reserve.

The analogy has limits. A real controller must first measure the frequency, and a derivative must be filtered against noise, so its response is delayed. A converter also has a hard current limit, beyond which {eq}`eq-converter` no longer holds. How the converter synchronizes matters too. A **grid-following** inverter measures the grid angle and injects a chosen current, so it needs a voltage to follow. A **grid-forming** inverter sets the magnitude and angle of its own voltage behind an impedance. {eq}`eq-pq-lossless` then applies to it as to a machine, and a change of grid angle changes its power at once. {cite:t}`matevosyan2019` and {cite:t}`milano2018` review both, and Session 37 studies them.

### Study: three further consequences

- **Stability.** Converters add fast dynamics that the classical categories did not cover. The current classification adds resonance stability and converter-driven stability {cite:p}`hatziargyriou2021`.
- **Protection.** Because its current is limited, an inverter feeds much less fault current than its voltage and impedance suggest, and overcurrent relays may not operate (Session 39).
- **Location.** Many small plants connect to feeders with high $R/X$, where by {eq}`eq-rx-jacobian` their active power moves the voltage.

---

We now know what a plant without a rotor changes: not the lines, but the seconds after the trip. The energy that rotors gave for free must be replaced by fast control and reserved power. With this, the opening question can be answered.

## The answer

Delivering 1,350 MW over 100 km at 345 kV so that any one line can fail takes three lines, or two lines and about 150 Mvar of reactive support at the grid end. Three lines lose 20 MW, hold an angle of 8.2° and can still carry 2,006 MW after losing one. Two lines lose 30 MW, and without support the remaining one could carry only 1,003 MW. When the plant is lost, the rotors of the 40 GW grid supply the difference, and frequency falls at 0.169 Hz/s. Governors stop it at 59.46 Hz after 6.5 s and hold it at 59.70 Hz, and AGC returns it to 60 Hz within minutes. With half the stored energy, the same loss reaches 59.34 Hz, close to load shedding, unless converters respond quickly. Delivery is a matter of voltage, reactance and spare capacity in lines or reactive support; survival is a matter of stored energy, fast response and reserve.

## Common misconceptions

1. **"High voltage means high loss, because $P=V^2/R$."** In $V^2/R$, the voltage is the one *across* the resistance, which for a line is the small drop $RI$. At fixed delivered power, a higher line voltage lowers the loss.
2. **"Power flows from high voltage to low voltage."** On an inductive line this is true for reactive power. Active power flows from the leading angle to the lagging one.
3. **"Two lines carry twice the power of one."** Not securely. In our example, two lines may carry only what one can carry alone: 1,003 MW, or 1,350 MW with 150 Mvar of support.
4. **"The rating of a line is its capacity."** At 100 km, our line without support reaches its voltage limit at 1,003 MW, far below its rating of 1,792 MVA.
5. **"Inertia keeps the frequency at its nominal value."** Inertia sets only the slope. Governors stop the fall and AGC restores the value.
6. **"Droop is a defect of governors."** Droop lets many units share a loss without communication. The price is a steady offset.

## Summary of key equations

| Question | Equation | Main condition |
|---|---|---|
| Which voltage? | $P_\text{loss}=P^2R/(V^2\cos^2\varphi)$ | No charging current, no corona |
| | $V^\star\propto\sqrt P$ | Cost linear in $V$ and $A$ |
| What moves power? | $P=(V_1V_2/X)\sin\delta\approx V^2\delta/X$ | $R\ll X$; small $\delta$ |
| | $Q_1=(V_1^2-V_1V_2\cos\delta)/X\approx V(V_1-V_2)/X$ | $R\ll X$; small $\delta$ |
| How many lines? | $P=V_1V_2\sin\delta/(Z_c\sin\beta d)$ | Lossless line |
| | $P=(V_2^2/Z_c)\sqrt{(V_1/V_2)^2-\cos^2\beta d}\,/\sin\beta d$ | No support at the receiving end |
| How fast does $f$ fall? | $2H\,d\nu/dt=p_m-p_e$; at first, $df/dt=-f_0\Delta P/(2E_k)$ | One frequency; before any control |
| Where does it settle? | $\nu_\text{ss}=-\Delta p/(D+1/R_g)$ | Sufficient reserve |
| When is the nadir? | $\tan\omega_rt_n=\omega_rT_g/(\sigma T_g-1)$ | One lag, $\omega_n>\sigma$ |

## Problems

### Conceptual

**1.** A grid has 10 buses. What is the smallest number of lines that can keep every bus connected after the loss of any one line? Give a network that reaches this number, and one with the same number of lines that fails.

```{dropdown} Solution 1
Every bus needs at least two lines and each line has two ends, so at least $2\times10/2=10$ lines are needed. A ring of 10 buses reaches this number: after one loss it is a chain, which is still connected.

A ring of 9 buses with the tenth bus attached by one line also has 10 lines. It fails when that single line is lost.
```

**2.** Where the plant's 345 kV line meets a 500 kV substation, a colleague says: "Active power must flow from 500 kV to 345 kV, because 500 is higher." Explain the error.

```{dropdown} Solution 2
Voltages on the two sides of a transformer must be compared after dividing by the turns ratio, so nominal values say nothing about direction. Even then, {eq}`eq-pq-lossless` shows that the direction of active power is the sign of $\delta$. The plant's side leads in angle, so power flows up to 500 kV. A difference in corrected magnitudes drives reactive power.
```

**3.** Frequency has settled at 59.70 Hz after the trip. An operator proposes to connect synchronous condensers, which add inertia but have no turbine, to bring it back to 60 Hz. Will it work?

```{dropdown} Solution 3
No. By {eq}`eq-steady`, the deviation depends on the lost power, $D$ and $1/R_g$, and inertia is absent. The condensers would make the *next* event slower and its nadir less deep. Restoring 60 Hz requires more generation or less load, which is the task of AGC and reserves.
```

**4.** On a low-voltage feeder with $R/X=2.6$, an inverter uses the transmission rule "raise the angle to send more active power". What does {eq}`eq-rx-jacobian` predict?

```{dropdown} Solution 4
With $\Delta V_1=0$, $\Delta P_1=(V^2X/Z^2)\Delta\delta$ and $\Delta Q_1=-(V^2R/Z^2)\Delta\delta$. The reactive change is 2.6 times the active change and has the opposite sign. The inverter sends some active power but mostly absorbs reactive power. To change $P$ alone, it must adjust voltage magnitude and angle together.
```

### Analytical

**5.** What is the greatest distance over which three 345 kV lines can deliver the 1,350 MW and still meet the 5% voltage limit after losing one of them, with no reactive support at the grid end? Use $Z_c=297$ Ω and $\beta=1.273\times10^{-3}$ rad/km.

```{dropdown} Solution 5
Each of the two remaining lines carries 675 MW. Write {eq}`eq-voltage-limit` as $u=PZ_c/V_2^2$ with $V_2=0.95V_1=327.75$ kV, so $u=675\times297/327.75^2=1.866$. Squaring and using $\cos^2=1-\sin^2$ gives

$$u^2\sin^2\beta d=\frac1{0.95^2}-1+\sin^2\beta d
\;\Rightarrow\;
\sin^2\beta d=\frac{0.1080}{u^2-1}=0.0435 .$$

Then $\beta d=0.210$ rad and $d=165$ km. Beyond this distance the plant needs reactive support, a fourth line or a higher voltage.
```

**6.** Using {eq}`eq-kelvin` and {eq}`eq-economic-voltage`, find how the best conductor area at fixed voltage, and the economic voltage, change when (a) the energy price doubles and (b) the power doubles.

```{dropdown} Solution 6
(a) The price enters through $w$. At fixed voltage, $A^\star\propto\sqrt w$ rises by 1.41. The voltage $V^\star\propto w^{1/4}$ rises by only 1.19.

(b) At fixed voltage, $A^\star\propto I$ doubles. The voltage $V^\star\propto\sqrt P$ rises by 1.41.

The economic voltage is more sensitive to power than to price, so voltage classes remain useful for decades while prices change.
```

**7.** For the Great Britain event of Section P.5 (50 Hz, 210 GW·s), find the largest sudden loss that keeps the initial slope at or below 0.125 Hz/s. What stored energy would have kept it there for a loss of 1,131 MW?

```{dropdown} Solution 7
From {eq}`eq-rocof`, $\Delta P=2E_k|df/dt|/f_0=2\times210\times0.125/50=1.05$ GW. The secured loss of 1,000 MW left a margin of only 50 MW.

For 1,131 MW, $E_k=f_0\Delta P/(2|df/dt|)=50\times1.131/0.25=226$ GW·s, about 8% more than was available.
```

**8.** Two areas are joined by one tie line. On their own bases, the northern area has 30 GW, $R_g=0.05$ and $D=1$, and the southern area has 20 GW, $R_g=0.04$ and $D=1$. The plant, in the north, is lost. Find the steady-state frequency deviation (60 Hz) and the change of the tie flow before AGC acts.

```{dropdown} Solution 8
The stiffness of each area in GW per pu frequency is $30(1+20)=630$ and $20(1+25)=520$. Both areas have the same steady frequency, so the stiffnesses add:

$$\nu_\text{ss}=-\frac{1.35}{630+520}=-1.174\times10^{-3}\ \text{pu}=-0.070\ \text{Hz}.$$

The south responds with $520\times1.174\times10^{-3}=0.610$ GW, all of which flows north. The tie flow rises by 610 MW. The south helps without being asked, because it sees the same frequency. AGC must later return this flow to schedule.
```

**9.** Show that a line with $R=0$ and $V_1=V_2=V$ absorbs $Q_\text{abs}\approx XP^2/V^2$ for small $\delta$. Use it to compare the reactive power absorbed by one, two and three parallel lines that share 1,350 MW.

```{dropdown} Solution 9
Put $V_1=V_2=V$ in {eq}`eq-q-loss`: $Q_\text{abs}=2V^2(1-\cos\delta)/X\approx V^2\delta^2/X$. With $\delta\approx PX/V^2$, this is $XP^2/V^2$: the loss equation {eq}`eq-line-loss` with $X$ in place of $R$.

With $m$ lines, each carries $P/m$, so the total is $m\,X(P/m)^2/V^2=XP^2/(mV^2)$. For $X=37.8$ Ω, $XP^2/V^2=579$ Mvar for one line, 290 Mvar for two and 193 Mvar for three. The exact value for one line is $2\times304=609$ Mvar, because 25° is no longer a small angle. This is the need of the reactance alone, with both ends held at 345 kV. The support in Section P.4 is smaller, because it covers one end only, includes the line's capacitance and accepts 0.95 pu.
```

### Computational

**10.** For the system of Section P.6, find the smallest stored energy that keeps the nadir at or above 59.3 Hz according to the linear model.

````{dropdown} Solution 10
```python
from scipy.optimize import brentq
E_min = brentq(lambda e: analytic(e)[2] - 59.3, 60, 240)
print(f"{E_min:.0f} GW s")
```

The result is 85 GW·s. The governor deadband lowers the nadir by about 0.02 Hz, so the true requirement is higher. It is valid only for this loss and this governor response.
````

**11.** Repeat the simulation at 120 GW·s, but let the governor response saturate at a reserve of 900 MW. Explain the result.

````{dropdown} Solution 11
```python
def simulate_reserve(Ek, reserve_MW, t_end=120):
    M, lim = 2 * Ek * 1000 / Sb, reserve_MW / Sb
    def rhs(t, z):
        nu, pg = z
        return [(-dp + min(pg, lim) - D * nu) / (M * (1 + nu)), (-invR * nu - pg) / Tg]
    return solve_ivp(rhs, (0, t_end), [0, 0], max_step=0.05)

sol = simulate_reserve(120, 900)
print(f"final {f0 * (1 + sol.y[0][-1]):.2f} Hz")
```

The frequency settles at 59.54 Hz instead of 59.73 Hz. The steady state needs 1,086 MW from the governors, but only 900 MW exist. Load damping must cover the other 450 MW, so $\nu=-450/(40000\times1.46)=-0.0077$ pu, or $-0.46$ Hz. Droop no longer matters once the reserve is exhausted.
````

**12.** A 400 V feeder has $r=0.208$ Ω/km and $x=0.080$ Ω/km and is 300 m long. The load is 50 kW and 10 kvar. Compute the receiving-end voltage exactly, and compare it with the transmission approximation $\Delta V\approx XQ/V$ and with $\Delta V\approx(RP+XQ)/V$.

````{dropdown} Solution 12
```python
Z_f = 0.3 * (0.208 + 0.080j)
S_f = 50e3 + 10e3j
U2 = 400 + 0j
for _ in range(50):                      # fixed-point iteration
    U2 = 400 - Z_f * np.conj(S_f / U2)
print(f"exact drop         {400 - abs(U2):.2f} V")
print(f"X Q / V            {Z_f.imag * 10e3 / 400:.2f} V")
print(f"(R P + X Q) / V    {(Z_f.real * 50e3 + Z_f.imag * 10e3) / 400:.2f} V")
```

The exact drop is 8.59 V, or 2.1%. The transmission approximation gives 0.60 V and misses 93% of it. Adding the $RP$ term gives 8.40 V, an error of 2%. On this feeder, active power causes the voltage drop.
````

## Further reading

{cite:t}`glover2023` treat lines and power flow at greater length, and {cite:t}`kundur2022` and {cite:t}`machowski2020` frequency and stability. Full details of all sources are on the [references page](../references.md).
