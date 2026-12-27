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

# 1.1 Power system components

**Session 1 · Lesson 1 of 7**

A power system moves energy from generators to loads through a three-phase AC network. For analysis it is a graph: the nodes are buses, the edges are lines and transformers, and generators, loads and shunts are attached to the nodes. This lesson defines each component and the numbers that describe it, and stores a three-bus test system in tables. Each later lesson of the session adds one part to that system.

## The one-line diagram

A balanced three-phase circuit has three voltages of equal magnitude, shifted by 120°. If one phase is known, the other two follow, so one phase describes the whole circuit. The **one-line diagram** (or single-line diagram) uses this: one drawn line stands for three phase conductors. The return path is not drawn, because balanced currents sum to zero. The diagram shows the connections and the ratings.

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-symbols
    caption: |
      One-line symbols of the seven components. The breaker is filled when closed.
  image:
    alt: "Symbols of generator, transformer, line, bus, breaker, load and shunt capacitor."
---
from figures import symbols
symbols()
```

By convention, a voltage $V$ is the rms value between two phases (line-to-line), and a power is the total of the three phases. The current $I$ is the rms value in one phase conductor. The apparent power is then

$$
S=3\,\frac{V}{\sqrt3}\,I=\sqrt3\,VI,\qquad I=\frac{S}{\sqrt3\,V}.
$$ (eq-line-current)

The first form is three times the power of one phase, whose voltage to neutral is $V/\sqrt3$. The unit of $S$ is the volt-ampere (MVA in practice). [Lesson 1.2](lesson-2.md) splits it into active and reactive power, and [Session 4](../session-04.md) treats the diagram in depth.

## Bus

A **bus** is a node of the network: a set of conductors in a substation that are joined with negligible impedance and therefore have one voltage. Physically it is a set of tubes or cables.

Its model is one complex voltage and one balance equation. Let the currents leaving the bus through its $n$ branches be $\bar I_k$. Kirchhoff's current law gives $\sum_k\bar I_k=0$. Multiplying the conjugate of this sum by the common voltage gives

$$
\sum_{k=1}^{n}\sqrt3\,\bar V\,\bar I_k^{*}=\sum_{k=1}^{n}\bar S_k=0 .
$$ (eq-bus-balance)

The complex powers that leave a bus sum to zero, so active and reactive power balance separately at every bus. [Lesson 1.4](lesson-4.md) turns this balance into the network equations, and [Session 10](../../module-3/session-10.md) into the power flow problem.

A bus has a **nominal voltage**, such as 230 kV, and an allowed range around it. In Ontario, the continuous range is 220–250 kV for the 230 kV network and 490–550 kV for the 500 kV network {cite:p}`iesoappendix4`.

## Generator

A **synchronous generator** converts the mechanical power of a turbine into three-phase electrical power. Its rotor carries a DC field winding. The rotating field induces voltages in the stator, with the frequency

$$
f=\frac{p}{2}\,\frac{n}{60},
$$

where $n$ is the speed in r/min and $p$ the number of poles. At 60 Hz, a four-pole machine turns at 1,800 r/min. All synchronous generators of one network therefore run at speeds locked to one frequency.

The operator has two controls. The turbine valve or gate sets the mechanical power, and so the active power $P$. The field current sets the internal voltage, and through it the terminal voltage $V$ and the reactive power $Q$. For this reason a generator bus is specified by $P$ and $V$ in [Lesson 1.4](lesson-4.md). The dynamic response of the speed is the subject of [Lesson 1.6](lesson-6.md), and [Session 5](../../module-2/session-05.md) models the machine.

The rating is an apparent power and a voltage. For example, a published design for a CANDU nuclear unit has 817 MVA and 22 kV {cite:p}`jiang2015`. By {eq}`eq-line-current` its rated current is $817/(\sqrt3\times22)=21.4$ kA. Such a current is too large to send over a distance.

## Transformer

A **transformer** connects two buses of different voltage through a common magnetic flux. If each winding is linked by the same flux, the voltage per turn is the same in both. If the magnetizing current is also neglected, the ampere-turns cancel:

$$
\frac{V_1}{V_2}=\frac{N_1}{N_2}=a,\qquad \frac{I_1}{I_2}=\frac1a,\qquad V_1I_1=V_2I_2 .
$$ (eq-ideal-transformer)

The apparent power is the same on both sides, and the current falls by the factor by which the voltage rises. For the 817 MVA unit, stepping up from 22 to 500 kV reduces the current from 21.4 kA to 943 A. In a conductor of resistance $R$, the loss $3RI^2$ falls by the factor $(500/22)^2=517$. This is why a network has several voltage levels.

A **step-up** transformer connects a generator, and **step-down** transformers feed the lower levels. A real transformer has a series reactance, which [Lesson 1.3](lesson-3.md) adds, and some have an adjustable ratio, called a tap, to control voltage. The full model is in [Session 6](../../module-2/session-06.md).

## Line

A **line** connects two buses of the same nominal voltage. It has three phase conductors, overhead or in a cable. Its current produces a magnetic field and heat, and its voltage an electric field, so the model has a series inductance, a series resistance and a shunt capacitance. Lesson 1.3 gives the values.

Two numbers matter in the tables of a study: the series impedance, which decides how much power flows, and the rating, which is the current or the MVA the line may carry. The voltages at its ends set its flow, as [Lesson 1.5](lesson-5.md) derives.

## Load

A **load** is everything supplied from a bus. In a transmission study it is a whole substation with its feeders, not a single device. The simplest model is a constant $P$ and $Q$. Lesson 1.3 adds the dependence on voltage and Lesson 1.6 the dependence on frequency.

## Shunt

A **shunt** element is connected from a bus to ground. Capacitor and reactor banks are used to raise or lower the voltage, because they supply or absorb reactive power without a turbine. With a susceptance $B_c$ per phase, the current in each phase is $I=B_cV/\sqrt3$, and {eq}`eq-line-current` gives

$$
Q=\sqrt3\,V\,\frac{B_cV}{\sqrt3}=B_cV^2 .
$$ (eq-shunt)

A bank rated 50 Mvar supplies only $0.95^2\times50=45.1$ Mvar when the voltage is 5% low. This effect returns in the voltage stability of [Session 26](../../module-5/session-26.md).

## Breaker

A **circuit breaker** is a switch that can interrupt fault current. It carries load current when closed and opens on a command from a relay. Each line has one at each end, so a faulted line can be removed while the rest stays in service.

In the model, a breaker has no impedance. It changes the graph. A closed breaker merges two nodes into one bus, and an open one separates them. The list of breaker positions therefore decides which buses and lines exist. [Session 18](../../module-4/session-18.md) explains how relays choose which breakers to open.

## The test system

{numref}`fig-test-system` shows the system of this session. Three buses at 230 kV are joined in a triangle. Bus 1 generates 200 MW, bus 2 generates 100 MW, and bus 3 has a load of 300 MW and 100 Mvar. The voltage level is our choice. The network has no shunt yet.

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-test-system
    caption: |
      The three-bus test system. Each of the three lines has a breaker at both ends. Bus 3 has no generator, so all of its power must arrive over lines 1–3 and 2–3.
  image:
    alt: "One-line diagram: generators at bus 1 and bus 2, a load at bus 3, and three lines that form a triangle."
---
from figures import test_system
test_system()
```

## Example: from Darlington to a customer in Oshawa

The table follows one path in Ontario, with the current that carries 100 MVA at each level, from {eq}`eq-line-current`.

| Stage | Voltage (kV) | Current for 100 MVA |
|---|---|---|
| Generator (CANDU design value) {cite:p}`jiang2015` | 22 | 2,624 A |
| Transmission from Darlington {cite:p}`iesosmr2024` | 500 | 115 A |
| Clarington TS, two 750 MVA autotransformers {cite:p}`hydroonegtaeast2020` | 500/230 | 251 A at 230 kV |
| Enfield TS, 125 MVA units {cite:p}`hydroonegtaeast2020` | 230/44 | 1,312 A at 44 kV |
| Municipal substation, Oshawa {cite:p}`opucn2007` | 44/13.8 | 4,184 A at 13.8 kV |
| Pole-mounted transformer {cite:p}`hydroottawafacts` | 120/240 V | – |

TS means transformer station. The current is smallest where the distance is longest. At 13.8 kV no single feeder could carry 4,184 A, so the power is divided: Oshawa had 46 feeders at 13.8 kV from eight substations in 2007 {cite:p}`opucn2007`. The network is meshed, so the table shows a path of equipment. The energy itself cannot be traced to one plant.

## Code: the test system as tables

Power system programs store the network as tables, one per component type. A line refers to its buses by number, which is enough to rebuild the graph.

```{code-cell} ipython3
import numpy as np
import pandas as pd
```

```{code-cell} ipython3
bus  = pd.DataFrame({"V_kV": [230, 230, 230]}, index=[1, 2, 3])
line = pd.DataFrame({"i": [1, 1, 2], "j": [2, 3, 3], "X_pu": [0.1, 0.1, 0.1],
                     "closed": [True, True, True]})
gen  = pd.DataFrame({"bus": [1, 2], "P": [200.0, 100.0]})        # MW
load = pd.DataFrame({"bus": [3], "P": [300.0], "Q": [100.0]})    # MW, Mvar

# net active power injected at each bus: generation minus load
P_g = gen.groupby("bus")["P"].sum().reindex(bus.index, fill_value=0)
P_d = load.groupby("bus")["P"].sum().reindex(bus.index, fill_value=0)
bus["P_inj"] = P_g - P_d

# number of closed lines at each bus
in_service = line[line["closed"]]
bus["lines"] = [((in_service["i"] == k) | (in_service["j"] == k)).sum()
                for k in bus.index]

print(bus)
print("sum of injections:", bus["P_inj"].sum(), "MW")
```

The column `P_inj` is the net injection, positive when a bus sends power into the network: +200, +100 and −300 MW. The sum is zero because the lines have no loss in this model. Every bus has two lines. The column `X_pu` is the reactance in per unit, which Lesson 1.3 defines.

The next cell computes the currents of the Ontario table.

```{code-cell} ipython3
S = 100                                              # MVA
for V in (22, 500, 230, 44, 13.8):                   # kV
    I = S / (np.sqrt(3) * V) * 1000                  # A
    print(f"{V:6.1f} kV  {I:7.1f} A")
```

**Change to try.** Open line 1–3 by setting its `closed` value to `False`. Expect the line counts 1, 2 and 1, with the injections unchanged. The load is still connected, but all 300 MW must now arrive over line 2–3.

## Problems

**1.** A 750 MVA autotransformer connects 500 and 230 kV. Find the rated line current on each side and check that the ratio agrees with {eq}`eq-ideal-transformer`.

```{dropdown} Solution
By {eq}`eq-line-current`, $I_{500}=750/(\sqrt3\times500)=866$ A and $I_{230}=750/(\sqrt3\times230)=1{,}883$ A. The ratio is $1883/866=2.17=500/230$, as required for equal apparent power on both sides.
```

**2.** Bus 1 of the test system sends 33 MW over line 1–2. Use {eq}`eq-bus-balance` to find the flow on line 1–3, and then the flow on line 2–3. Neglect losses.

```{dropdown} Solution
At bus 1 the generator brings in 200 MW, so the lines must take out 200 MW: $P_{13}=200-33=167$ MW. Bus 2 receives 33 MW from bus 1 and 100 MW from its generator, so $P_{23}=133$ MW. Check at bus 3: $167+133=300$ MW, equal to the load. The balance alone does not give the 33 MW. That value follows from the line reactances (Lesson 1.5).
```

**3.** A capacitor bank supplies 50 Mvar at 230 kV. Find its susceptance per phase, and its output at 220 kV, the lower end of the continuous range in Ontario.

```{dropdown} Solution
By {eq}`eq-shunt`, $B_c=50/230^2=9.45\times10^{-4}$ S. At 220 kV, $Q=9.45\times10^{-4}\times220^2=45.7$ Mvar, a loss of 8.5% for a voltage drop of 4.3%.
```

**4.** A fault occurs on line 1–3 of the test system. Which breakers must open? What is lost? What would be lost if the breaker at the bus 3 end failed to open, so that every breaker at bus 3 had to open?

```{dropdown} Solution
The two breakers at the ends of line 1–3 open. Only the line is lost, and the load stays connected through line 2–3.

If the breaker at bus 3 fails, current still reaches the fault from bus 2 through line 2–3 and bus 3. The breaker of line 2–3 at bus 3 must open as well. Bus 3 is then isolated and the whole load of 300 MW is lost.
```

**5.** *(Code)* Write a function that decides from the `line` table whether all buses are connected. Test it with line 1–3 open, and with lines 1–3 and 2–3 open.

````{dropdown} Solution
Start from one bus and add the neighbors of every bus already reached, until nothing changes.

```python
def connected(bus, line):
    reached = {bus.index[0]}
    closed = line[line["closed"]]
    while True:
        new = set(closed.loc[closed["i"].isin(reached), "j"]) | set(closed.loc[closed["j"].isin(reached), "i"])
        if new <= reached:
            return reached == set(bus.index)
        reached |= new

line["closed"] = [True, False, True];  print(connected(bus, line))    # True
line["closed"] = [True, False, False]; print(connected(bus, line))    # False
```

With both lines open, bus 3 is an island without a generator, so its load is lost. An isolated bus also makes the network equations singular, so programs test for it first.
````
