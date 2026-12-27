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

# 1.3 Impedance and component models

**Session 1 · Lesson 3 of 7**

To compute flows, each component of [Lesson 1.1](lesson-1.md) is replaced by a circuit with a few parameters. This lesson derives the circuit of the line, the transformer, the generator and the load, and the per-unit values in which they are combined. It adds the line, transformer and generator parameters to the test system.

## Impedance and admittance

For one phase in sinusoidal steady state, the **impedance** $\bar Z=R+jX$ (Ω) relates the voltage drop across an element to its current, $\Delta\bar V=\bar Z\bar I$. The resistance $R$ converts energy to heat. The reactance $X=\omega L$ represents energy stored in the magnetic field and returned. The **admittance** is the inverse,

$$
\bar Y=\frac1{\bar Z}=G+jB,\qquad G=\frac{R}{R^2+X^2},\qquad B=\frac{-X}{R^2+X^2}.
$$ (eq-admittance)

$G$ is the conductance and $B$ the susceptance, in siemens. An inductor has $B<0$ and a capacitor has $B=\omega C>0$. The network equations of [Lesson 1.4](lesson-4.md) add admittances at each bus.

## Line

Each phase conductor of a line has a resistance $r$ and a reactance $x=\omega\ell$ per kilometre (Ω/km), where $\ell$ is the inductance per length. The electric field between the conductors gives a shunt susceptance $b=\omega c$ (µS/km). In high-voltage lines $x$ is about ten times $r$ or more. [Session 7](../../module-2/session-07.md) computes these values from the geometry.

**Short-line model.** If the shunt current is small beside the load current, only $\bar Z=(r+jx)d$ remains, with $d$ the length:

$$
\bar V_1=\bar V_2+\bar Z\,\bar I .
$$

Here $\bar V$ is the phase-to-neutral voltage. This is the usual model below about 80 km {cite:p}`glover2023`.

**The π model.** For longer lines, the total $\bar Y=jb\,d$ is split into two halves at the ends ({numref}`fig-component-models`, left). The series branch carries $\bar I_2$ plus the current of the right shunt, $\bar I_2+\tfrac{\bar Y}{2}\bar V_2$. The voltage drop across $\bar Z$, and then the balance at the left end, give

$$
\begin{aligned}
\bar V_1&=\left(1+\tfrac{\bar Z\bar Y}{2}\right)\bar V_2+\bar Z\,\bar I_2,\\
\bar I_1&=\bar Y\left(1+\tfrac{\bar Z\bar Y}{4}\right)\bar V_2+\left(1+\tfrac{\bar Z\bar Y}{2}\right)\bar I_2 .
\end{aligned}
$$ (eq-pi-model)

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-component-models
    caption: |
      Equivalent circuits of one phase. Left: the π model of a line. Right: a generator as a voltage source behind its reactance, followed by the reactance of its transformer in per unit.
  image:
    alt: "Pi circuit with series impedance and two shunt halves, and a voltage source E in series with two reactances."
---
from figures import component_models
component_models()
```

The real line is distributed. The exact solution has the same circuit with $\bar Z$ multiplied by $\sinh(\bar\gamma d)/(\bar\gamma d)$, where $\bar\gamma=\sqrt{(r+jx)\,jb}$. For all lines in the table below, $|\bar\gamma|\approx1.3\times10^{-3}$ per km. The lumped $\bar Z$ is then 0.3% too large at 100 km and 2.5% at 300 km. The π model is adequate up to about 250 km {cite:p}`glover2023`, and [Session 8](../../module-2/session-08.md) derives the exact form.

**Reactive balance of a line.** The shunt susceptance supplies $Q_c=b\,d\,V^2$, and the series reactance absorbs $3x\,d\,I^2$. The first depends on the voltage and is always present. The second grows with the square of the load. They are equal when

$$
b\,V^2=3x\,I^2\quad\Rightarrow\quad \frac{V}{\sqrt3\,I}=\sqrt{\frac{x}{b}}=Z_c,\qquad P_\text{SIL}=\sqrt3\,VI=\frac{V^2}{Z_c}.
$$ (eq-sil)

$Z_c$ is the **surge impedance** and $P_\text{SIL}$ the **surge impedance loading**. Below this power the line is a net source of reactive power and its voltage tends to rise. Above it the line absorbs reactive power and the voltage falls. $P_\text{SIL}$ does not depend on the length.

## Transformer

In a real transformer, a small part of the flux links only one winding. This **leakage flux** acts as a series reactance $X_T$. The winding resistance is much smaller, and the magnetizing current is usually below 1–2% of the rated current, so flow studies keep only $X_T$ and the ratio.

$X_T$ is given as a fraction of the rated impedance of the transformer. In a sample of real 230 kV transformers, the median was 0.126 per unit on their own rating {cite:p}`athari2017`. A large $X_T$ limits the fault current ([Session 16](../../module-4/session-16.md)), and a small one reduces the voltage drop. The IESO rule for generators in Lesson 1.2 assumes at most 13% {cite:p}`iesoappendix4`, because $X_T$ absorbs part of their reactive power.

## Generator

The rotating field of the rotor induces an internal voltage $\bar E$ in each phase, whose magnitude is set by the field current. The stator current produces its own field, which opposes the change. Its effect at the terminals is a reactance $X_g$. With the stator resistance neglected,

$$
\bar E=\bar V+jX_g\bar I .
$$ (eq-generator)

The value of $X_g$ depends on the time scale, because currents induced in the rotor hold its flux constant for a short time after a change. The **synchronous reactance** $X_s$ is valid in steady state and is typically above 1 per unit on the machine rating. The **transient reactance** $X'$ is valid for about the first second, and is several times smaller. Stability studies use $X'$ with a constant $|\bar E|$ ([Session 21](../../module-5/session-21.md)). [Session 5](../../module-2/session-05.md) derives both.

## Load

A load is described by how its power changes with the voltage at the bus. Let $v=V/V_0$ be the voltage relative to its nominal value. Three ideal cases follow from the element:

- **Constant impedance** (heating): $I\propto v$, so $P=P_0v^2$.
- **Constant current:** $P=P_0v$.
- **Constant power** (a regulated converter or drive): $P=P_0$, so its current *rises* as $1/v$ when the voltage falls.

A real bus is a mixture. The **ZIP model** adds the three with shares that sum to one:

$$
P=P_0\left(a_Zv^2+a_Iv+a_P\right),\qquad a_Z+a_I+a_P=1 .
$$ (eq-zip)

Its slope at $v=1$ is $2a_Z+a_I$, the percentage change of power per percent of voltage. For assumed shares of 0.4, 0.3 and 0.3, a voltage of 0.95 gives $P=0.946P_0$. The same form is used for $Q$. Power flow uses constant power by default, and [Session 9](../../module-2/session-09.md) adds motors.

## Per unit in brief

A **per-unit** value is a quantity divided by a base of the same dimension. Two bases are chosen, the three-phase power $S_b$ and the line-to-line voltage $V_b$. The others follow from the circuit laws:

$$
I_b=\frac{S_b}{\sqrt3\,V_b},\qquad Z_b=\frac{V_b/\sqrt3}{I_b}=\frac{V_b^2}{S_b},\qquad Y_b=\frac1{Z_b}.
$$ (eq-bases)

With $V_b$ in kV and $S_b$ in MVA, $Z_b$ is in Ω. The factors 3 and $\sqrt3$ cancel, so $\bar S=\bar V\bar I^*$ and $\Delta\bar V=\bar Z\bar I$ hold directly for three-phase systems.

The main benefit is at transformers. An impedance $Z$ on side 1 appears on side 2 as $Z/a^2$. If the voltage bases have the same ratio $a$, the base impedance also changes by $1/a^2$, and the per-unit value is equal on both sides. The ideal transformer disappears from the circuit, and networks with several voltages become one circuit.

Manufacturers use the rating of the machine as the base. To convert to the system base at the same voltage, note that $Z_\text{pu}=Z\,S_b/V_b^2$ is proportional to $S_b$:

$$
X_\text{new}=X_\text{old}\,\frac{S_{b,\text{new}}}{S_{b,\text{old}}} .
$$ (eq-base-change)

For the test system, assume ratings of 250 and 125 MVA for the generators at buses 1 and 2, each with a transformer of equal rating. A transformer reactance of 0.126 becomes $0.126\times100/250=0.050$ and 0.101 on the 100 MVA base. An assumed $X'=0.30$ becomes 0.12 and 0.24. [Session 4](../session-04.md) develops the method.

## Example: lines from 230 to 765 kV

The table gives typical 60 Hz values. $Z_c$ and $P_\text{SIL}$ follow from {eq}`eq-sil`, and $X$ is for 100 km on a 100 MVA base.

| Voltage (kV) | $r$ (Ω/km) | $x$ (Ω/km) | $b$ (µS/km) | $Z_c$ (Ω) | $P_\text{SIL}$ (MW) | $X$, 100 km (pu) |
|---|---|---|---|---|---|---|
| 230 {cite:p}`stolp2023` | 0.055 | 0.489 | 3.373 | 381 | 139 | 0.0924 |
| 345 {cite:p}`stolp2023` | 0.037 | 0.376 | 4.518 | 288 | 413 | 0.0316 |
| 500 {cite:p}`stolp2023` | 0.029 | 0.326 | 5.220 | 250 | 1,000 | 0.0130 |
| 735 (Hydro-Québec) {cite:p}`psb2000` | 0.011 | 0.327 | 5.055 | 254 | 2,124 | 0.0060 |
| 765 (AEP) {cite:p}`aep2006` | – | 0.316 | 5.309 | 244 | 2,397 | 0.0054 |

A report by Sandia National Laboratories lists 140, 420, 1,000 and 2,280 MW for 230, 345, 500 and 765 kV {cite:p}`ellis2012`, which agrees within 6%. The values of $x$ and $b$ change little between classes. The per-unit reactance falls by a factor of 17 from 230 to 765 kV, mostly because $Z_b$ grows with $V^2$.

## Code: from line data to per unit

```{code-cell} ipython3
import numpy as np
```

```{code-cell} ipython3
S_b, d = 100.0, 100.0                                 # MVA, km
data = {230: (0.055, 0.489, 3.373), 345: (0.037, 0.376, 4.518),
        500: (0.029, 0.326, 5.220), 735: (0.011, 0.327, 5.055)}   # r, x in Ω/km, b in µS/km

print(" V_b     Z_b   Z total (Ω)    R (pu)   X (pu)   B (pu)   Z_c   P_SIL")
for V_b, (r, x, b) in data.items():
    Z = (r + 1j * x) * d                              # Ω
    Y = 1j * b * 1e-6 * d                             # S
    Z_b = V_b**2 / S_b                                # Ω
    Z_pu, Y_pu = Z / Z_b, Y * Z_b
    Z_c = np.sqrt(x / (b * 1e-6))
    print(f"{V_b:4d} {Z_b:7.1f} {Z:12.1f} {Z_pu.real:9.5f} {Z_pu.imag:8.5f} {Y_pu.imag:8.4f} {Z_c:5.0f} {V_b**2 / Z_c:7.0f}")
```

The series values in ohms are similar, and the per-unit values are not. The total susceptance $B$ in per unit is the reactive power in units of 100 Mvar that the line supplies at nominal voltage: 18 Mvar at 230 kV and 273 Mvar at 735 kV for the same length. Long lines at the highest voltages therefore need shunt reactors at light load.

The second cell gives the lines of the test system a length. At 230 kV, 0.1 pu is 52.9 Ω, or 108 km. The cell finds the voltage at the sending end that keeps 1.0 pu at the receiving end while 167 MW arrive at unity power factor, for three models.

```{code-cell} ipython3
S_b, V_b, d = 100.0, 230.0, 108.0
Z_b = V_b**2 / S_b
z = (0.055 + 0.489j) / Z_b                            # pu per km
y = 3.373e-6j * Z_b                                   # pu per km
Z, Y = z * d, y * d
print(f"R = {Z.real:.4f}, X = {Z.imag:.4f}, B = {Y.imag:.4f} pu")

V_2 = 1.0
I_2 = np.conj(1.67 / V_2)
g = np.sqrt(z * y)                                    # propagation constant, 1/km
models = {"short line": V_2 + Z * I_2,
          "pi model":   (1 + Z * Y / 2) * V_2 + Z * I_2,
          "exact":      np.cosh(g * d) * V_2 + np.sqrt(z / y) * np.sinh(g * d) * I_2}
for name, V_1 in models.items():
    print(f"{name:10s}  V_1 = {abs(V_1):.4f} pu, angle = {np.degrees(np.angle(V_1)):.2f} deg")
```

The reactance is 0.0998 pu, which the test system rounds to 0.1. The π model agrees with the exact line to 0.0002 pu. The short-line model is 1% too high, because it misses the reactive power that the line supplies. [Lesson 1.5](lesson-5.md) relates the angle of about 9.4° to the active power. Until [Lesson 1.7](lesson-7.md), the session neglects $R=0.011$ and $B=0.193$ so that results can be checked by hand.

**Change to try.** Set $d=400$ km. Expect a short-line voltage of about 1.23 pu, 1.13 for the π model and 1.11 for the exact line.

## Problems

**1.** A 345 kV line is 150 km long. Use the table to find $R$, $X$ and $B$ in per unit on 100 MVA, and the reactive power it supplies at nominal voltage.

```{dropdown} Solution
$Z_b=345^2/100=1190.25$ Ω. $R=0.037\times150/1190.25=0.00466$, $X=0.376\times150/1190.25=0.0474$ and $B=4.518\times10^{-6}\times150\times1190.25=0.807$ pu. At 1.0 pu the line supplies 80.7 Mvar.
```

**2.** The 230 kV line of the test system (108 km) carries 300 MW at nominal voltage and unity power factor. Find the reactive power that the line supplies, the reactive power that it absorbs, and the net value. Compare the load with $P_\text{SIL}$.

```{dropdown} Solution
In per unit, $I=3.0$. The series reactance absorbs $XI^2=0.0998\times9=0.898$, or 89.8 Mvar. The susceptance supplies $BV^2=0.193$, or 19.3 Mvar. The net absorption is 70.5 Mvar. The load is $300/139=2.2$ times $P_\text{SIL}$, and the ratio of the two parts is $89.8/19.3\approx(300/139)^2$.
```

**3.** The generator at bus 1 (250 MVA) delivers 200 MW and 50 Mvar at its terminals at 1.0 pu. Find $\bar E$ with $X_s=1.8$ and with $X'=0.30$ pu on the machine rating. Both values are assumed.

```{dropdown} Solution
On 100 MVA the reactances are 0.72 and 0.12, and $\bar I=(2.0+j0.5)^*=2.0-j0.5$. By {eq}`eq-generator`:

$\bar E_s=1+j0.72(2.0-j0.5)=1.36+j1.44=1.98\angle46.6^\circ$

$\bar E'=1+j0.12(2.0-j0.5)=1.06+j0.24=1.09\angle12.8^\circ$

In steady state the field current must hold an internal voltage near twice the terminal voltage.
```

**4.** The voltage at bus 3 falls to 0.95 pu. Find the active power and the current of the 300 MW load at unity power factor for constant impedance, constant current and constant power. What does the current of the third case do to the voltage?

```{dropdown} Solution
The powers are $300\times0.9025=270.8$, $300\times0.95=285$ and 300 MW. The currents $I=P/V$ are 2.85, 3.00 and 3.16 pu. With constant power, the current rises by 5.3% as the voltage falls. The voltage drop and the reactive absorption $XI^2$ of the lines grow, which lowers the voltage further. This feedback leads to voltage instability ([Session 26](../../module-5/session-26.md)).
```

**5.** *(Code)* For the 735 kV line of the table, plot or print the error of the lumped $\bar Z$ against the exact value $\bar Z\sinh(\bar\gamma d)/(\bar\gamma d)$ for lengths of 100 to 600 km. At what length does it reach 1%?

````{dropdown} Solution
```python
z, y = 0.011 + 0.327j, 5.055e-6j                      # Ω/km, S/km
g = np.sqrt(z * y)
d = np.arange(1, 601)
error = 1 / np.abs(np.sinh(g * d) / (g * d)) - 1
print(d[error >= 0.01][0], "km")
for k in (100, 300, 600):
    print(k, "km:", round(100 * error[k - 1], 2), "%")
```

The result is 0.28% at 100 km, 2.5% at 300 km and 10.7% at 600 km, and 1% is reached at 190 km. The error grows with $d^2$, because $\sinh(u)/u\approx1+u^2/6$ and $u^2\approx-xb\,d^2$.
````
