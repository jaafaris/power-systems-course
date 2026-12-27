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

# 1.2 Which power matters

**Session 1 · Lesson 2 of 7**

The product of voltage and current in an AC circuit varies in time, and one number cannot describe it. Three quantities are used: active power $P$, reactive power $Q$ and apparent power $S$. This lesson derives them from the instantaneous power, fixes the sign convention of the course, and states what each one limits. It then applies them to the load of the test system. [Session 2](../session-02.md) and [Session 3](../session-03.md) treat the subject in depth.

## Instantaneous power

Take one phase in sinusoidal steady state, with a current that lags the voltage by the angle $\varphi$:

$$
v(t)=\sqrt2\,V\cos\omega t,\qquad i(t)=\sqrt2\,I\cos(\omega t-\varphi),
$$

where $V$ and $I$ are rms values. In this section $V$ is the voltage of the single phase. The **instantaneous power** is $p(t)=v(t)\,i(t)$, the rate at which energy passes the terminals at time $t$. With $2\cos a\cos b=\cos(a-b)+\cos(a+b)$,

$$
p(t)=VI\left[\cos\varphi+\cos(2\omega t-\varphi)\right].
$$

Expanding $\cos(2\omega t-\varphi)=\cos2\omega t\cos\varphi+\sin2\omega t\sin\varphi$ separates two parts:

$$
p(t)=\underbrace{VI\cos\varphi}_{P}\,(1+\cos2\omega t)+\underbrace{VI\sin\varphi}_{Q}\,\sin2\omega t .
$$ (eq-instantaneous-power)

The first part never changes sign and has the mean $P$. The second has zero mean. Both vary at twice the network frequency, 120 Hz in North America.

## Active and reactive power

**Active power** $P=VI\cos\varphi$ (W) is the mean of $p(t)$. It is the rate at which energy is converted to heat or mechanical work, and the energy a meter records is its integral.

**Reactive power** $Q=VI\sin\varphi$ (var) is the amplitude of the part that flows back and forth. Its physical meaning follows from an inductor, where $\varphi=90^\circ$ and $V=\omega LI$. The mean stored energy is $\overline W=\tfrac12LI^2$, because $I$ is the rms value. Then

$$
Q=VI=\omega LI^2=2\omega\overline W .
$$ (eq-q-energy)

Reactive power measures the energy that a magnetic field takes from the circuit and returns twice per cycle. A motor, a transformer or a line needs this field to work, so its $Q$ is not a waste. It does need current, and this current must be supplied from somewhere. A capacitor stores energy in its electric field with the opposite phase: it takes energy while the inductor returns it. Hence it can supply the reactive power of a nearby inductor, and the exchange need not load the line.

## Complex power and power factor

Let $\bar V=Ve^{j\theta_v}$ and $\bar I=Ie^{j\theta_i}$ be the rms phasors, with $\varphi=\theta_v-\theta_i$. The product $\bar V\bar I$ would have the angle $\theta_v+\theta_i$, which depends on the time reference. The conjugate of the current removes this dependence:

$$
\bar S=\bar V\bar I^{*}=VI\,e^{j(\theta_v-\theta_i)}=VI\cos\varphi+jVI\sin\varphi=P+jQ .
$$ (eq-complex-power)

The magnitude $S=VI=\sqrt{P^2+Q^2}$ is the **apparent power** (VA). The ratio

$$
\cos\varphi=\frac{P}{S}=\frac{P}{\sqrt{P^2+Q^2}}
$$

is the **power factor**. It is the share of the current capacity that delivers energy. The cosine does not show the sign of $\varphi$, so the word **lagging** (current behind voltage) or **leading** is added.

These definitions need sinusoidal waveforms. With harmonics from converters, $P$ remains the mean of $p(t)$, but $S^2=P^2+Q^2$ no longer holds.

## Sign convention

The course uses one rule for each type of element. For a load, $P$ and $Q$ are positive when the element absorbs them. For a generator, they are positive when it delivers them. For a bus, the net injection is generation minus load:

$$
\bar S_i=\bar S_{g,i}-\bar S_{d,i}.
$$ (eq-injection)

| Element | $P$ | $Q$ |
|---|---|---|
| Inductive load (motor), lagging | absorbed | absorbed |
| Capacitor | 0 | supplied |
| Generator with high field current (lagging) | delivered | delivered |
| Generator with low field current (leading) | delivered | absorbed |

In the test system, the injection at bus 3 is $\bar S_3=-300-j100$ MVA. Equation {eq}`eq-injection` is the left side of the power flow equations in [Session 10](../../module-3/session-10.md).

## Three-phase power

In a balanced system, the phases b and c have the same waveforms, delayed by 120° and 240°. Let $V_\text{ph}$ be the phase-to-neutral voltage. The sum of the three instantaneous powers is

$$
p_a+p_b+p_c=3V_\text{ph}I\cos\varphi+V_\text{ph}I\sum_{k=0}^{2}\cos\!\left(2\omega t-\varphi-k\,240^\circ\right).
$$

The last sum consists of three unit phasors spaced by 120° and is zero at every instant. With $V=\sqrt3\,V_\text{ph}$ between the lines,

$$
p_{3\varphi}(t)=3V_\text{ph}I\cos\varphi=\sqrt3\,VI\cos\varphi=P .
$$ (eq-three-phase)

The total power is constant. The torque of a balanced three-phase generator or motor is therefore constant too, which is a main reason for using three phases. Each phase still exchanges reactive energy, but the three exchanges cancel in the sum. The total $Q=\sqrt3\,VI\sin\varphi$ keeps its meaning per phase: it states the extra current in the conductors. In an unbalanced system the 120 Hz term does not cancel, and [Session 17](../../module-4/session-17.md) treats that case.

## Why operators care about each

**$P$ sets the frequency.** An AC network stores almost no electrical energy, so generation must equal load plus losses at every moment. A difference is taken from the rotating masses and changes their speed. [Lesson 1.6](lesson-6.md) derives this.

**$Q$ sets the voltage.** Reactive power through the reactance of a line produces a voltage drop, which [Lesson 1.5](lesson-5.md) derives. It must be supplied close to where it is used. Operators therefore watch voltages and the reactive reserve of generators and capacitors ([Session 26](../../module-5/session-26.md)).

**$S$ sets the current.** Conductors and windings are limited by heating, which depends on $I$ and not on $P$. This is why transformers and generators are rated in MVA. For a given $P$ and $V$, the current is $I=P/(\sqrt3\,V\cos\varphi)$, and the loss in a series resistance $R$ is

$$
P_\text{loss}=3RI^2=\frac{R\,P^2}{V^2\cos^2\varphi}.
$$ (eq-loss-pf)

The load of the test system has $S=\sqrt{300^2+100^2}=316.2$ MVA and a power factor of 0.949 lagging. At 230 kV its current is 794 A. At unity power factor it would be 753 A. The reactive part raises the current by 5.4% and the loss by 11.1%.

## Example: the power factor rule in Ontario

The market rules of the Independent Electricity System Operator (IESO) require large customers and distributors connected to its grid to operate between 0.9 lagging and 0.9 leading, measured at the defined meter point {cite:p}`iesoappendix4`. For a load of 300 MW, the limit on reactive power is

$$
|Q|\le P\tan(\arccos0.9)=300\times0.484=145\ \text{Mvar}.
$$

The test load, with 100 Mvar, complies. At the limit, {eq}`eq-loss-pf` gives a loss that is $1/0.9^2=1.23$ times the value at unity power factor.

Generators have a matching rule. The IESO accepts a conventional synchronous unit that can run from 0.90 lagging to 0.95 leading at rated active power {cite:p}`iesoappendix4`. A 200 MW unit must then deliver up to 97 Mvar and absorb up to 66 Mvar, and it needs a rating of $200/0.9=222$ MVA. The two rules divide the reactive duty: customers limit what they draw, and generators keep a controllable range for the voltage.

## Code: waveforms and the three powers

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
```

The first cell plots {eq}`eq-instantaneous-power` for one phase with $V=I=1$, so that $S=1$.

```{code-cell} ipython3
---
mystnb:
  figure:
    name: fig-waveforms
    caption: |
      Voltage, current and instantaneous power for three power factors, with $V=I=1$ (rms). At power factor 1, voltage and current coincide. The dashed line is the mean, $P$. As the angle grows, the shaded area below zero grows: energy returns to the source, and the same current delivers less.
  image:
    alt: "Three panels with voltage, current and power over one cycle, for power factors 1, 0.9 lagging and 0 lagging."
---
V, I, f = 1.0, 1.0, 60.0
omega = 2 * np.pi * f
t = np.linspace(0, 1 / f, 400)

fig, axes = plt.subplots(1, 3, figsize=(10, 3), sharey=True)
for ax, pf in zip(axes, (1.0, 0.9, 0.0)):
    phi = np.arccos(pf)
    v = np.sqrt(2) * V * np.cos(omega * t)
    i = np.sqrt(2) * I * np.cos(omega * t - phi)
    p = v * i
    ax.plot(t * 1000, v, color="#0f5c8c", label="v(t)")
    ax.plot(t * 1000, i, color="#3c7a3c", label="i(t)")
    ax.plot(t * 1000, p, color="#b4431f", label="p(t)")
    ax.fill_between(t * 1000, p, 0, where=p < 0, color="#b4431f", alpha=0.3)
    ax.axhline(V * I * pf, color="black", ls="--", lw=1)
    ax.set(title=f"power factor {pf:g}", xlabel="Time (ms)", ylim=(-1.7, 2.5))
axes[0].set_ylabel("Value (V = I = 1)")
fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=3, frameon=False)
fig.tight_layout(rect=(0, 0.08, 1, 1))
plt.show()
```

The second cell computes $P$ and $Q$ in two ways. $P$ is the mean of $v\,i$. $Q$ is the mean of $v_{90}\,i$, where $v_{90}$ is the voltage delayed by a quarter cycle, because the mean of $2\sin\omega t\cos(\omega t-\varphi)$ is $\sin\varphi$. The phasor formula {eq}`eq-complex-power` must give the same numbers.

```{code-cell} ipython3
V, I, omega = 120.0, 10.0, 2 * np.pi * 60
t = np.arange(1000) / 1000 / 60                       # one cycle
print("  phi     P (W)   Q (var)  S (VA)    pf   from phasors")
for phi_deg in (0.0, 25.84, 90.0, -25.84):
    phi = np.radians(phi_deg)
    i = np.sqrt(2) * I * np.cos(omega * t - phi)
    P = np.mean(np.sqrt(2) * V * np.cos(omega * t) * i)
    Q = np.mean(np.sqrt(2) * V * np.sin(omega * t) * i)
    S = np.hypot(P, Q)
    S_ph = V * np.conj(I * np.exp(-1j * phi))
    print(f"{phi_deg:6.2f} {P:8.1f} {Q:8.1f} {S:8.1f} {P / S:6.3f}   {S_ph:.1f}")
```

$S$ stays at 1,200 VA in every row because $V$ and $I$ do not change. The last row has a leading current: $Q$ is negative while the power factor is again 0.900, which shows why lagging or leading must be stated.

The third cell applies the three-phase formulas to bus 3 and checks {eq}`eq-three-phase`.

```{code-cell} ipython3
P, Q, V = 300.0, 100.0, 230.0                         # MW, Mvar, kV line-to-line
S = abs(P + 1j * Q)
I = S / (np.sqrt(3) * V)                              # kA
phi = np.arctan2(Q, P)
wt = np.linspace(0, 2 * np.pi, 7)
p = sum(2 * V / np.sqrt(3) * np.cos(wt - k * 2 * np.pi / 3) * I * np.cos(wt - phi - k * 2 * np.pi / 3)
        for k in range(3))
print(f"S = {S:.1f} MVA, power factor = {P / S:.3f}, I = {1000 * I:.0f} A")
print("p_a + p_b + p_c =", p.round(6), "MW")
```

The total is 300 MW at every instant, although the power of each phase oscillates.

**Change to try.** In the last cell, set $Q=0$, which corresponds to a 100 Mvar capacitor bank at bus 3. Expect 300 MVA, a power factor of 1 and 753 A. The sum of the three powers does not change.

## Problems

**1.** A single-phase load draws 10 A at 120 V with a power factor of 0.8 lagging. Find $P$, $Q$ and the largest and smallest values of $p(t)$.

```{dropdown} Solution
$S=1{,}200$ VA, $P=960$ W and $Q=1200\times0.6=720$ var. From $p=VI[\cos\varphi+\cos(2\omega t-\varphi)]$, the extremes are $P\pm S$: 2,160 W and −240 W. The power is negative during part of each cycle although the load is passive, because its field returns energy.
```

**2.** Find the reactive power that a capacitor bank must supply to raise the test load from 0.949 to 0.98 lagging, and the reduction of the loss in the lines that feed it.

```{dropdown} Solution
At 0.98, $Q=300\tan(\arccos0.98)=60.9$ Mvar, so the bank supplies $100-60.9=39.1$ Mvar. By {eq}`eq-loss-pf` the loss changes by the factor $(0.9487/0.98)^2=0.937$, a reduction of 6.3% at constant voltage.
```

**3.** A generator delivers 200 MW and absorbs 50 Mvar. Write its complex power in the generator convention, state whether it runs lagging or leading, and check it against the IESO range of the example.

```{dropdown} Solution
$\bar S_g=200-j50$ MVA. It absorbs reactive power, so it runs leading, with a power factor of $200/\sqrt{200^2+50^2}=0.970$. The unit must be able to go down to 0.95 leading, which is −65.7 Mvar. The point is inside the range.
```

**4.** A transformer is rated 125 MVA. How much active power can it carry at power factors of 1, 0.9 and 0.8? A load of 110 MW with a power factor of 0.8 lagging is connected. Find the smallest capacitor bank on the load side that removes the overload.

```{dropdown} Solution
The limits are 125, 112.5 and 100 MW. The load has $S=110/0.8=137.5$ MVA and $Q=82.5$ Mvar, so the transformer is overloaded by 10%. At 110 MW it can carry at most $Q=\sqrt{125^2-110^2}=59.4$ Mvar. The bank must supply $82.5-59.4=23.1$ Mvar.
```

**5.** *(Code)* Remove the current of phase c (set it to zero) in the third code cell, keep the other two, and find the range of $p(t)$. Explain the result.

````{dropdown} Solution
```python
wt = np.linspace(0, 2 * np.pi, 2001)
p = sum(2 * V / np.sqrt(3) * np.cos(wt - k * 2 * np.pi / 3) * I * np.cos(wt - phi - k * 2 * np.pi / 3)
        for k in range(2))
print(p.mean().round(1), p.min().round(1), p.max().round(1))    # mean 200, range 94.6 to 305.4
```

The mean is two thirds of 300 MW. The double-frequency terms of two phases do not cancel. Their sum has the amplitude of one phase, $S/3=105.4$ MVA, so $p$ moves between $200\pm105.4$ MW. An unbalanced load gives a pulsating torque in the generators.
````
