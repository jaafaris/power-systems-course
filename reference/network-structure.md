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

# Network structure

**Reference · optional reading**

The units of [the generation reference](generation.md) are connected to the load by a network of lines, transformers and switching stations. Its structure is fixed at four levels: the interconnection, within which all machines are synchronous; the voltage classes; the topology of lines within a class; and the arrangement of breakers inside each station. Each level decides which quantities are shared, how power divides, and what is lost when an element fails.

## Synchronous interconnections

An **interconnection** is a set of generators and loads joined by AC lines. Let two of its areas have electrical frequencies $f_1$ and $f_2$. The voltage angle between them obeys

$$
\frac{d\delta}{dt}=2\pi(f_1-f_2),
$$ (eq-angle-drift)

and the power on the AC lines between them varies as $\sin\delta$ ([Lesson 1.5](../module-1/session-01/lesson-5.md)). Any lasting frequency difference makes $\delta$ grow without bound and the power reverse periodically. In a steady state all areas of an interconnection therefore have one frequency, and an imbalance anywhere is met by all machines. North America has four interconnections: Eastern, Western, Texas and Quebec {cite:p}`nercbal2021`.

Sharing one frequency has a consequence for the lines between areas. Let area $i$ change its net generation by $K_i$ (MW/Hz) for each hertz of frequency deviation, through governors and load response, which [Lesson 1.6](../module-1/session-01/lesson-6.md) derives. If area 1 loses $\Delta P$ of generation, both areas settle at the same deviation

$$
\Delta f=-\frac{\Delta P}{K_1+K_2},
$$

and area 2 increases its export by $K_2|\Delta f|$. The tie lines between them must carry the additional flow

$$
\Delta P_\text{tie}=\frac{K_2}{K_1+K_2}\,\Delta P .
$$ (eq-tie-flow)

The tie flow is not chosen. It follows from the size of the areas, and the larger the neighbor, the closer it comes to the whole loss. Suppose that $K_2=4K_1$. A loss of 2,000 MW in area 1 then sends 1,600 MW over the tie. If the AC tie cannot carry this in addition to its scheduled flow, it reaches its stability limit or is tripped by protection, and the areas separate at the moment when support is needed.

A weak tie is also poorly damped. Model each area as one rotating mass with inertia constant $H_i$ on a common power base, and the tie as a synchronizing coefficient $K_s=\partial P/\partial\delta$ (per unit per radian). The linearized swing equations are $(2H_i/\omega_0)\,\ddot\delta_i=\mp K_s(\delta_1-\delta_2)$. Subtracting them gives a harmonic oscillator for the angle difference with

$$
\omega_\text{tie}=\sqrt{\frac{\omega_0K_s}{2}\left(\frac1{H_1}+\frac1{H_2}\right)} .
$$ (eq-interarea)

For two areas with $H_1=H_2=5$ s on a 100 GVA base and a tie with $K_s=3$ GW/rad, or 0.03 pu, $\omega_\text{tie}=\sqrt{377\times0.015\times0.4}=1.50$ rad/s, or 0.24 Hz. Such **inter-area modes** are slow, and ordinary generator damping has little effect on them ([Session 23](../module-5/session-23.md)).

For these reasons large interconnections are joined either by strong AC networks or by **back-to-back HVDC** links, which rectify and invert in the same station. The converter sets its power independently of $\delta$ and $f$, so neither {eq}`eq-tie-flow` nor {eq}`eq-interarea` applies. Seven such links between the Eastern and Western Interconnections have a total capacity of 1,320 MW {cite:p}`bloom2022`. Texas has 820 MW of DC ties to the Eastern Interconnection and 400 MW of ties to Mexico {cite:p}`ercot2024ties`. All of them together are smaller than two large nuclear units. An interconnection must therefore hold its own reserves and its own rotating energy. The benefits of a large one follow from the same equations: a given loss causes a smaller $\Delta f$, and the reserve for the largest unit is shared.

## Voltage classes

The three-phase apparent power of a line is $S=\sqrt3\,VI$, with $V$ line-to-line. The current is limited by heating, so capacity at a given conductor size grows with $V$, while the loss for a given power falls as $1/V^2$. The cost of insulation, towers and stations rises with $V$. Each power and distance has an economic voltage, which the [Module I Project](../module-1/project.md) derives. Networks use a small set of standard values, so that equipment is interchangeable and neighboring systems can connect.

Two voltages define a class. The **nominal voltage** names the system. The **highest voltage for equipment** ($U_m$) is the largest value that may occur in normal operation, and it sets the insulation design and the breaker rating. IEC 60038 assigns $U_m$ to nominal voltages up to 230 kV, and above that it standardizes $U_m$ itself: 362, 420, 550, 800, 1,100 and 1,200 kV {cite:p}`iec60038`. IEEE breaker ratings use the same values from 123 to 800 kV {cite:p}`ieeec3704`.

| Nominal voltage (kV) | $U_m$ (kV) | $\sqrt3\,V\times1$ kA (MVA) | Current for 100 MVA (A) | Usual role in the U.S. |
|---|---|---|---|---|
| 69 | 72.5 | 120 | 837 | Subtransmission |
| 115 | 123 | 199 | 502 | Transmission, regional |
| 138 | 145 | 239 | 418 | Transmission, regional |
| 230 | 245 | 398 | 251 | Transmission |
| 345 | 362 | 598 | 167 | Extra-high voltage |
| 500 | 550 | 866 | 115 | Extra-high voltage |
| 765 | 800 | 1,325 | 75 | Extra-high voltage |

Generators are wound for 5–34.5 kV and primary distribution runs below 34 kV {cite:p}`doeprimer2015`. The generator voltage is low because conductor and insulation share the same stator slot: thicker insulation leaves less copper and also hinders the removal of its heat. A 1,500 MVA generator at 22 kV therefore delivers 39.4 kA through an isolated-phase bus, and the **generator step-up transformer** (GSU) reduces this to 2.51 kA at 345 kV.

Classes that are superposed in one region usually differ by a factor of 2 to 3, for example 138 and 345 kV or 230 and 500 kV. The natural loading of a line grows with $V^2$ ([Lesson 1.3](../module-1/session-01/lesson-3.md)), so a step from 138 to 345 kV raises it by a factor of 6.25. A smaller step would add transformers for little gain. In North America, elements operated at 100 kV or higher belong to the **bulk electric system**, with listed exceptions such as radial lines that serve only load {cite:p}`nercbes`. This threshold decides where the mandatory reliability standards apply.

## Meshed and radial topology

Represent a network of one voltage class as a graph with $n$ buses and $b$ branches, and let $\mathbf A$ be its $n\times b$ incidence matrix, with entries $+1$ and $-1$ at the ends of each branch. Kirchhoff's current law reads $\mathbf A\,\mathbf p=\mathbf p_\text{inj}$, where $\mathbf p$ collects the branch flows and $\mathbf p_\text{inj}$ the bus injections, with losses neglected. For a connected network $\operatorname{rank}\mathbf A=n-1$, so the null space of $\mathbf A$ has dimension

$$
\mu=b-n+1 ,
$$

the number of independent loops. A **radial** network is a tree with $\mu=0$. Its flows follow from the current law alone, each branch carries the total load downstream of it, and the loss of a branch disconnects everything beyond. A **meshed** network has $\mu>0$. The current law leaves $\mu$ flows free, and Kirchhoff's voltage law fixes them through the reactances.

For a high-voltage line, resistance and small voltage differences can be neglected, and the flow is $P_{ij}\approx(V^2/X_{ij})(\delta_i-\delta_j)$ ([Lesson 1.5](../module-1/session-01/lesson-5.md); [Session 12](../module-3/session-12.md) builds the DC power flow on it). Around any loop the angle differences sum to zero:

$$
\sum_\text{loop}X_{ij}P_{ij}=0 .
$$ (eq-kvl-loop)

Power therefore divides according to reactance, and not according to ratings or contracts. Two parallel paths with reactances $X_1\le X_2$ share a transfer $P$ as

$$
P_1=\frac{X_2}{X_1+X_2}\,P,\qquad P_2=\frac{X_1}{X_1+X_2}\,P .
$$

If both have the same rating $\bar P$, path 1 reaches it first, and the largest transfer is

$$
P_{\max}=\bar P\,\frac{X_1+X_2}{X_2}=\bar P\left(1+\frac{X_1}{X_2}\right)\le2\bar P .
$$ (eq-mesh-limit)

The installed capacity $2\bar P$ is usable only when the reactances are equal. If the transfer must also survive the loss of either path, all of it moves to the other and the secure limit is $\bar P$, whatever the reactances. For ratings of 600 MW and $X_1/X_2=0.5$, the limits are 900 MW without and 600 MW with this condition. Unequal reactance is common where a new high-voltage line parallels an older one, and it is corrected with series capacitors or phase-shifting transformers ([Session 36](../module-7/session-36.md)).

```{code-cell} ipython3
---
tags: [hide-input]
mystnb:
  figure:
    name: fig-mesh-limit
    caption: |
      Transfer over two parallel paths of equal rating, as a share of the installed capacity. Conclude that unequal reactances leave capacity unused in normal operation, while the secure limit stays at one half.
  image:
    alt: "Usable share of installed capacity against the ratio of reactances, with a horizontal line at 50 percent for the secure limit."
---
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({"figure.dpi": 120, "font.size": 10, "axes.grid": True, "grid.alpha": 0.3,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})
BLUE, RED, GREEN, GRAY = "#0f5c8c", "#b4431f", "#3c7a3c", "#6b7a89"

ratio = np.linspace(0.1, 1, 200)
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.plot(ratio, 50 * (1 + ratio), color=BLUE)
ax.axhline(50, color=RED, ls="--")
ax.plot(0.5, 75, "o", color=BLUE)
ax.annotate("900 of 1,200 MW", (0.5, 75), xytext=(8, -14), textcoords="offset points")
ax.text(0.62, 90, "both paths in service", color=BLUE, ha="right")
ax.text(0.98, 45, "secure against the loss of either path", color=RED, ha="right")
ax.set(xlabel="Ratio of reactances $X_1/X_2$", ylabel="Usable share of $2\\bar P$ (%)", xlim=(0.1, 1), ylim=(35, 105))
plt.show()
```

Transmission is meshed because the loss of one element must not interrupt a region. A necessary condition for this is that every bus has at least two branches, which requires $b\ge n$. Distribution is mostly radial. Many feeders are built with loops but operated as trees, with a **normally open tie switch** that is closed only to restore supply after a fault. The reason is fault current. At a bus with Thévenin impedance $Z_\text{th}$ (Ω per phase), a bolted three-phase fault draws

$$
I_f=\frac{V}{\sqrt3\,|Z_\text{th}|},\qquad S_f=\sqrt3\,VI_f=\frac{V^2}{|Z_\text{th}|}.
$$ (eq-fault-level)

Each parallel path lowers $|Z_\text{th}|$ and raises the **fault level** $S_f$. A mesh also feeds a fault from both sides, so a relay that sees only the magnitude of the current cannot tell on which side the fault lies. Transmission pays for distance and differential relays with breakers at both ends of every line ([Session 20](../module-4/session-20.md)). A radial feeder needs one breaker and time-graded overcurrent relays or fuses ([Session 19](../module-4/session-19.md)).

## Substation bus schemes

A **substation** connects lines, transformers and generators, called *circuits* or *elements*, at a common node, the **bus**. A **circuit breaker** interrupts fault current. A **disconnect switch** has no interrupting rating and only isolates equipment that has already been de-energized. The *bus scheme* is the arrangement of breakers and buses, and it decides how many healthy circuits are lost together with a faulted one.

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-bus-schemes
    caption: |
      Five bus schemes. Filled squares are closed breakers, and thin lines that leave the drawing are circuits. In the double-bus scheme, dots are disconnect switches (black closed, white open), and a small arc marks a crossing without connection. Conclude that the schemes differ in how many breakers separate one circuit from another.
  image:
    alt: "Single-line sketches of the single bus, double bus with single breakers and tie, ring bus, breaker-and-a-half and double-breaker double-bus schemes."
---
from figures import bus_schemes
bus_schemes()
```

Protection opens every breaker adjacent to the faulted zone. If one of them fails to open, **breaker-failure protection** opens all breakers adjacent to the zone behind it. The schemes can therefore be compared with a graph in which nodes are circuits and buses and edges are breakers. A fault removes a node and all its edges. A stuck breaker extends the fault to the neighboring node. A circuit is lost if its node is removed or left without any closed breaker. The code applies this rule to six circuits.

```{code-cell} ipython3
---
tags: [hide-input]
---
def schemes(n):
    c = [f"c{k}" for k in range(n)]
    return {
        "single bus": [("A", x) for x in c],
        "double bus, single breaker": [("A" if k % 2 == 0 else "B", x) for k, x in enumerate(c)] + [("A", "B")],
        "ring": [(c[k], c[(k + 1) % n]) for k in range(n)],
        "breaker-and-a-half": [e for k in range(0, n, 2) for e in (("A", c[k]), (c[k], c[k + 1]), (c[k + 1], "B"))],
        "double breaker, double bus": [e for x in c for e in (("A", x), (x, "B"))]}

def lost(edges, fault, stuck=None, out=None):
    live = [e for e in edges if e != out]
    dead = {fault}
    if stuck in live and fault in stuck:
        dead |= set(stuck)
    closed = [e for e in live if not dead & set(e)]
    circuits = {x for e in edges for x in e if x[0] == "c"}
    return sum(x in dead or all(x not in e for e in closed) for x in circuits)

n = 6
print(f"{'circuits lost out of 6':28}{'breakers':>9}{'bus':>6}{'line+stuck':>12}{'breaker out':>13}{'out+line':>10}")
for name, edges in schemes(n).items():
    nodes = {x for e in edges for x in e}
    buses = [x for x in nodes if x[0] != "c"]
    lines = [x for x in nodes if x[0] == "c"]
    bus = max((lost(edges, b) for b in buses), default=1)          # a ring section is part of its circuit
    stuck = max(lost(edges, x, stuck=e) for x in lines for e in edges if x in e)
    out = max(sum(all(x not in e for e in edges if e != o) for x in lines) for o in edges)
    both = max(lost(edges, x, out=o) for x in lines for o in edges)
    print(f"{name:28}{len(edges):9d}{bus:6d}{stuck:12d}{out:13d}{both:10d}")
```

The columns give the worst case for a bus fault, a line fault with a stuck breaker, a breaker taken out for maintenance, and a line fault during that maintenance. The faulted line itself is counted.

The **single bus** uses $N$ breakers for $N$ circuits and has two single points of failure: a bus fault, or a breaker that fails to clear a line fault, removes the whole station. The **double bus with single breakers** adds a tie breaker and a second bus, to which circuits can be transferred by disconnects. With the circuits divided between the buses, half of them are lost instead of all, unless the tie breaker itself fails to open. Each circuit still has only one breaker. The **ring bus** gives every circuit two breakers with only $N$ in total, because each breaker is shared by two neighbors. Any breaker can be maintained without an outage. The ring is then open, however, and a further line fault can isolate a neighbor or split the station into two parts. The **breaker-and-a-half** scheme places three breakers and two circuits in each bay between two buses, 1.5 breakers per circuit. A bus fault removes no circuit, and a stuck middle breaker removes two. The **double-breaker double-bus** scheme limits every single contingency in the table to the faulted circuit at a cost of two breakers per circuit.

Utility practice follows this order. PG&E specifies ring buses for three to six elements at new distribution substations. For new transmission substations from 60 to 500 kV it requires breaker-and-a-half, with "ring, expandable to breaker-and-a-half" allowed up to four initial elements. It also requires that sources and loads be mixed in each bay, so that a stuck middle breaker does not remove two sources {cite:p}`pgebus`. A fault-tree study by Idaho National Laboratory found that, with three or more circuits, the rate of complete station failure is at least five orders of magnitude higher for the single bus than for the ring, breaker-and-a-half and double-breaker schemes, and that it rises steadily with the number of circuits only for the single bus and its main-and-transfer variant {cite:p}`otani2022`. The study counts only the loss of the entire station, so it does not measure the splitting of an open ring.

## Main equipment

**Circuit breakers** are specified by the rated maximum voltage, the continuous current, the short-circuit current and the interrupting time. For 362 kV, IEEE C37.04 lists 2,000–4,000 A continuous, 40, 50 or 63 kA short-circuit current and interrupting times of 33 or 50 ms, which are two or three cycles at 60 Hz {cite:p}`ieeec3704`. By {eq}`eq-fault-level`, 63 kA at 345 kV corresponds to 37.6 GVA. This is a ceiling for the growth of a meshed network: when the fault level approaches it, buses must be split or reactors added.

The breaker must also withstand the first current peak. For a fault at voltage zero in a circuit with ratio $X/R$, the current is $i(t)=\sqrt2\,I_f\left(e^{-\omega tR/X}-\cos\omega t\right)$, since the inductance prevents a jump and a decaying DC component starts at $\sqrt2I_f$. Its peak lies very near $\omega t=\pi$:

$$
\frac{i_\text{peak}}{I_f}\approx\sqrt2\left(1+e^{-\pi R/X}\right).
$$ (eq-peak-factor)

The standard assumes $X/R=17$ at 60 Hz, for which {eq}`eq-peak-factor` gives 2.59. This is the origin of the tabulated factor of 2.6 for the closing and latching current: 164 kA peak for a 63 kA breaker. Generator terminals have a much higher $X/R$, and the DC component there needs separate evaluation ([Session 16](../module-4/session-16.md)).

```{code-cell} ipython3
---
tags: [hide-input]
mystnb:
  figure:
    name: fig-asymmetry
    caption: |
      Fault current with full DC offset for $X/R$ = 17 at 60 Hz, in multiples of the rms symmetrical current. Conclude that the first peak reaches 2.59 times the rms value, and that the DC component is still present when a two-cycle breaker interrupts.
  image:
    alt: "Offset sinusoidal fault current with decaying DC component, first peak marked at 2.59."
---
xr, w = 17, 2 * np.pi * 60
t = np.linspace(0, 0.1, 4000)
dc = np.sqrt(2) * np.exp(-w * t / xr)
i = dc - np.sqrt(2) * np.cos(w * t)
fig, ax = plt.subplots(figsize=(7.0, 3.2))
ax.plot(1e3 * t, i, color=BLUE)
ax.plot(1e3 * t, dc, color=RED, ls="--", lw=1.2, label="DC component")
k = i.argmax()
ax.plot(1e3 * t[k], i[k], "o", color=BLUE)
ax.annotate(f"{i[k]:.2f}", (1e3 * t[k], i[k]), xytext=(7, 0), textcoords="offset points")
ax.axvline(33.3, color=GRAY, lw=1, ls=":")
ax.text(34, -1.45, "two cycles", color=GRAY)
ax.set(xlabel="Time after fault (ms)", ylabel="$i(t)/I_f$", xlim=(0, 100), ylim=(-1.7, 3))
ax.legend(loc="upper right")
plt.show()
```

**Power transformers** connect the voltage classes. The leakage reactance, in per unit of the transformer's own rating, is the main parameter for the network. It limits fault current but causes a voltage drop under load. Consider the 1,500 MVA, 22/345 kV GSU with an assumed reactance of 0.12 pu and a generator with an assumed subtransient reactance of 0.25 pu on the same base. For a fault at the 345 kV bus the unit contributes $1/(0.25+0.12)=2.70$ pu, or $2.70\times2.51=6.8$ kA. A GSU is connected Δ–Y, with the Δ on the generator side. The grounded Y provides a source of ground-fault current for the transmission relays, and the Δ blocks zero-sequence current from the generator ([Session 17](../module-4/session-17.md)).

Between transmission classes with a ratio of up to about 3, an **autotransformer** is used. Its series winding carries the high-side current $I_H$ and has the voltage $V_H-V_L$, so the power transformed by induction is

$$
\frac{S_\text{ind}}{S}=\frac{(V_H-V_L)I_H}{V_HI_H}=1-\frac{V_L}{V_H}.
$$ (eq-auto)

For 345/138 kV this is 0.60. Core and windings are sized for 60% of the throughput, and the rest passes by conduction. The advantage disappears as the ratio grows, and for 138/13.8 kV it would be only 10%. The price is a metallic connection between the two systems. An **on-load tap changer** varies the ratio in small steps to regulate voltage. Cooling classes name the rating stages: ONAN for natural circulation of oil and air, ONAF with fans, and OFAF with oil pumps and fans.

The remaining equipment is defined by its task. **Current and voltage transformers** scale the quantities for relays and meters. **Surge arresters** clamp overvoltages from lightning and switching below the insulation level. **Shunt capacitors** supply reactive power at heavy load, **shunt reactors** absorb the charging of lightly loaded lines, and **static var compensators** (SVC, STATCOM) do both continuously.

## Single-line diagrams

A balanced three-phase system is fully described by one phase, so it is drawn with one line per circuit. The **single-line diagram** shows buses, breakers, transformers with their connections, and ratings. It omits the return path and, unless needed, the disconnects. It is the source for the impedance diagram of [Session 4](../module-1/session-04.md) and for the one-line displays in a control room.

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-sld
    caption: |
      Single-line diagram from a generating unit to radial feeders. Squares are breakers and paired circles are transformers. Conclude that redundancy decreases along the path: two breakers per circuit at the plant, a single bus at the distribution substation, one path per feeder.
  image:
    alt: "Generator, step-up transformer, breaker-and-a-half switchyard at 345 kV, three lines, 345/138 kV autotransformer, 138/13.8 kV transformer and three radial feeders."
---
from figures import single_line
single_line()
```

Protection is added to the diagram with the device numbers of IEEE C37.2 {cite:p}`ieeec372`: 52 for an AC circuit breaker, 21 for a distance relay, 50 and 51 for instantaneous and time overcurrent relays, and 87 for a differential relay, with a suffix for the protected object, such as 87T for a transformer. Consider a fault on one of the three lines in {numref}`fig-sld`. The 21 or 87L relays at both ends trip two breakers at the plant and one at the receiving station. A relay time of one cycle (assumed) and a two-cycle breaker clear the fault in 50 ms. The other two lines take over the flow in proportion to their susceptances, which is the situation that the [Module I Project](../module-1/project.md) analyzes when it designs this corridor for 1,350 MW.

## Problems

**1.** Area 1 has $K_1=1{,}500$ MW/Hz and area 2 has $K_2=6{,}000$ MW/Hz. They are joined by an AC tie that carries 500 MW from area 2 to area 1 and separates at 1,800 MW. Find the largest loss of generation in area 1 that does not separate the areas, considering steady-state flows only. What is $\Delta f$ in that case, and what would it be after separation?

```{dropdown} Solution
By {eq}`eq-tie-flow`, the added flow is $0.8\,\Delta P$. The margin is $1800-500=1300$ MW, so $\Delta P=1300/0.8=1{,}625$ MW. The deviation is $-1625/7500=-0.217$ Hz.

If the tie opens, area 1 loses the 500 MW import as well. Its imbalance becomes $1625+500=2{,}125$ MW and is met by $K_1$ alone: $-2125/1500=-1.42$ Hz, below typical settings for underfrequency load shedding. The transient swing of $\delta$ would open the tie at a smaller loss than the static calculation shows.
```

**2.** Derive {eq}`eq-interarea` and find the factor by which $K_s$ must grow to double the inter-area frequency.

```{dropdown} Solution
In per unit on a common base, with $\omega_0$ in rad/s,

$$
\frac{2H_1}{\omega_0}\ddot\delta_1=-K_s(\delta_1-\delta_2),\qquad
\frac{2H_2}{\omega_0}\ddot\delta_2=+K_s(\delta_1-\delta_2).
$$

Divide each equation by its coefficient and subtract. With $\delta=\delta_1-\delta_2$,

$$
\ddot\delta=-\frac{\omega_0K_s}{2}\left(\frac1{H_1}+\frac1{H_2}\right)\delta ,
$$

a harmonic oscillator with the stated frequency. Since $\omega_\text{tie}\propto\sqrt{K_s}$, the coefficient must be four times as large: four times as many equal tie lines. The model has no damping and treats each area as rigid.
```

**3.** Three buses are joined in a triangle by lines of equal reactance. A power $P$ is injected at bus 1 and withdrawn at bus 3. Find all flows from {eq}`eq-kvl-loop`. Each line is rated at 400 MW. What is the largest transfer, and what is it if the transfer must survive the loss of any one line?

```{dropdown} Solution
Let $x$ be the flow on the direct line 1–3. The path 1–2–3 carries $P-x$ on both of its lines. The loop equation gives $Xx-2X(P-x)=0$, so $x=\tfrac23P$ and the other path carries $\tfrac13P$.

The direct line limits the transfer: $\tfrac23P=400$ gives $P=600$ MW, although 800 MW of capacity leaves bus 1.

After the loss of the direct line, the path 1–2–3 carries all of $P$. After the loss of 1–2 or 2–3, the direct line does. In each case $P\le400$ MW.
```

**4.** A 345 kV bus has a fault level of 20 GVA. A second system, which alone would give 18 GVA at this bus, is to be connected. Can 50 kA or 63 kA breakers be used?

```{dropdown} Solution
In the Thévenin model the two sources feed the fault in parallel, so the admittances and hence the fault levels add (equal $X/R$ assumed): $S_f=38$ GVA. Then

$$
I_f=\frac{38{,}000}{\sqrt3\times345}=63.6\ \text{kA}.
$$

This exceeds even the 63 kA rating. The present 20 GVA corresponds to 33.5 kA. The options are to split the bus, to add a series reactor, or to connect at a different bus. A reactor that limits the new contribution to 16 GVA must raise its impedance from $345^2/18{,}000=6.61$ Ω to $345^2/16{,}000=7.44$ Ω, so 0.83 Ω per phase would give 36 GVA, or 60.2 kA.
```

**5.** Eight circuits are to be connected. Compare a ring, breaker-and-a-half and double-breaker double-bus by the number of breakers. For the ring, one breaker is out for maintenance and a line fault occurs. In how many of the possible cases is at least one healthy circuit isolated or the station split?

```{dropdown} Solution
The breakers number 8, 12 and 16.

With one breaker out, the ring becomes a chain of eight circuits, $c_1$ to $c_8$. A fault on an end circuit ($c_1$ or $c_8$) leaves the other seven connected. A fault on $c_2$ or $c_7$ isolates one healthy end circuit. A fault on $c_3$ to $c_6$ splits the station into two groups of at least two circuits. So 6 of the 8 possible line faults have consequences beyond the faulted line. For four circuits it is 2 of 4. This growth is the reason for limiting rings to about six elements.
```

**6.** A 500 MVA transformer connects 345 and 138 kV. Find the inductively transformed power for an autotransformer, and the currents in the series and common windings at full load. Repeat the first part for 230/138 kV and 138/13.8 kV.

```{dropdown} Solution
By {eq}`eq-auto`, $S_\text{ind}=500\times(1-138/345)=300$ MVA.

$I_H=500/(\sqrt3\times345)=837$ A flows in the series winding. $I_L=500/(\sqrt3\times138)=2{,}092$ A leaves at the low side. The common winding carries the difference, $2092-837=1{,}255$ A. Check: $\sqrt3\times138\times1.255=300$ MVA, equal to the series winding, $\sqrt3\times(345-138)\times0.837=300$ MVA.

For 230/138 kV: $1-0.60=0.40$, or 200 MVA. For 138/13.8 kV: 0.90, or 450 MVA. In the last case the saving no longer justifies the loss of galvanic isolation.
```

**7.** A breaker with a rating of 50 kA is applied at a bus where the symmetrical fault current is 47 kA and $X/R=45$. Is its closing and latching rating sufficient at 60 Hz?

```{dropdown} Solution
The rated peak is $2.6\times50=130$ kA. By {eq}`eq-peak-factor`,

$$
i_\text{peak}=\sqrt2\times47\times\left(1+e^{-\pi/45}\right)=66.5\times1.933=128.5\ \text{kA}.
$$

The peak is within the rating, but the margin is only 1%, while the symmetrical current has a margin of 6%. The slower decay also leaves a larger DC component at the instant of contact separation, which must be checked separately. The time constant is $45/377=119$ ms, against 45 ms for $X/R=17$.
```
