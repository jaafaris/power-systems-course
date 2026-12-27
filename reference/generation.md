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

# Generation and energy conversion

**Reference · optional reading**

A generating unit consists of a primary energy source, a **prime mover** that turns it into shaft power, and an electrical machine. Photovoltaic plants replace the last two with semiconductor junctions and a converter. To the network, a unit is described by its rated power, its fuel use as a function of output, its speed, and the rate and range over which its output can change. This lesson derives these quantities from the conversion process of each technology.

## Efficiency and heat rate

The net efficiency of a thermal unit is $\eta=P/\dot Q_f$, where $P$ is the electrical power delivered to the network and $\dot Q_f$ is the heat released by the fuel per unit time. Plant data are usually given as the **heat rate**, the fuel heat needed for one kilowatt-hour. Since 1 kWh = 3,600 kJ = 3,412 Btu,

$$
HR=\frac{\dot Q_f}{P}=\frac{3600}{\eta}\ \frac{\text{kJ}}{\text{kWh}}=\frac{3412}{\eta}\ \frac{\text{Btu}}{\text{kWh}} .
$$ (eq-heat-rate)

The fuel heat itself has two definitions. The higher heating value (HHV) includes the latent heat of the water vapor formed in combustion, and the lower heating value (LHV) does not. The two differ by roughly 2–10%, depending on the hydrogen content of the fuel. U.S. statistics use the HHV and European ones the LHV {cite:p}`eiaheatcontent`. Because $\eta_\text{HHV}=\eta_\text{LHV}\,(\text{LHV}/\text{HHV})$, the same gas-fired plant appears about 10% less efficient in a U.S. table.

| Capacity-weighted U.S. average, 2025 {cite:p}`eiaheatrate` | Heat rate (Btu/kWh) | Efficiency from {eq}`eq-heat-rate` |
|---|---|---|
| Coal, steam turbine | 10,040 | 34.0% |
| Nuclear, steam turbine | 10,443 | 32.7% |
| Natural gas, steam turbine | 10,293 | 33.2% |
| Natural gas, simple-cycle gas turbine | 10,975 | 31.1% |
| Natural gas, internal combustion engine | 8,853 | 38.5% |
| Natural gas, combined cycle | 7,535 | 45.3% |

These are full-load test values. At part load the auxiliaries and part of the losses remain, so fuel input is commonly fitted by a quadratic **input–output curve** $F(P)=F_0+F_1P+F_2P^2$ (GJ/h, with $P$ in MW). The average heat rate is $F/P$, and the **incremental heat rate** is $dF/dP=F_1+2F_2P$. The average is lowest where

$$
\frac{d}{dP}\!\left(\frac FP\right)=\frac{1}{P}\left(\frac{dF}{dP}-\frac{F}{P}\right)=0,
$$

that is, where the average and incremental values are equal, at $P=\sqrt{F_0/F_2}$. Below this point the average exceeds the incremental value. The distinction governs operation: the incremental value sets the cost of the next megawatt-hour and therefore the dispatch of units already running, while the average, through $F_0$, decides whether a unit should run at all ([Session 13](../module-3/session-13.md)). For a 500 MW unit with assumed coefficients $F_0=500$, $F_1=9$ and $F_2=0.0015$, the average is 10.75 GJ/MWh at full load and 11.80 at 200 MW, a 10% penalty. The incremental values are 10.5 and 9.6 GJ/MWh.

## The Rankine cycle

Coal, nuclear, biomass and concentrating solar plants boil water, expand the steam through a turbine and condense it. The condenser is essential. It lowers the exhaust pressure to a few kilopascals, and it returns the working fluid to liquid, whose small specific volume makes the pumping work almost negligible.

Take steady flow and neglect kinetic and potential energy. The first law for each component then gives the heat or work per kilogram as a difference of specific enthalpies $h_i$ (kJ/kg). With the state numbers of {numref}`fig-rankine`, for a cycle with one reheat:

$$
\begin{aligned}
q_\text{in}&=(h_3-h_2)+(h_5-h_4),\\
w_t&=(h_3-h_4)+(h_5-h_6),\\
w_p&=h_2-h_1\approx\frac{v_1(p_2-p_1)}{\eta_p},
\end{aligned}
$$

where $v_1$ is the specific volume of the liquid and $\eta_p$ the pump efficiency. The turbine has an isentropic efficiency $\eta_t$, so its real enthalpy drop is $\eta_t$ times the drop at constant entropy. The cycle efficiency is

$$
\eta_R=\frac{w_t-w_p}{q_\text{in}} .
$$ (eq-rankine)

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-rankine
    caption: |
      Reheat Rankine cycle with 16 MPa, 540 °C steam, reheat at 4 MPa and a condenser at 5 kPa. States computed with IAPWS-95. Conclude that most heat is added far below the peak temperature, and that reheat moves the exhaust state 6 toward dry steam.
  image:
    alt: "Temperature-entropy diagram with the saturation dome and the six states of a reheat steam cycle."
---
from figures import rankine_ts
rankine_ts()
```

What limits $\eta_R$ is seen by writing it with temperatures. For an internally reversible cycle the area under the heat-addition curve is $q_\text{in}=\int T\,ds$. Define the mean temperature of heat addition $\bar T_H=q_\text{in}/\Delta s$. Heat is rejected at the constant condenser temperature $T_C$ over the same entropy change, so $q_\text{out}=T_C\,\Delta s$ and

$$
\eta_\text{rev}=1-\frac{q_\text{out}}{q_\text{in}}=1-\frac{T_C}{\bar T_H}.
$$ (eq-mean-temp)

This is the Carnot form, but with $\bar T_H$ in place of the peak temperature. Every improvement of the steam cycle raises $\bar T_H$ or lowers $T_C$: higher boiler pressure, superheat, reheat, and feedwater heating with steam extracted from the turbine, which removes the coldest part of the heat addition.

With $\eta_t=0.88$ and $\eta_p=0.85$ (assumed) and steam properties from IAPWS-95 {cite:p}`wagner2002`, the enthalpies are $h_1=137.7$, $h_2=156.7$, $h_3=3412.1$, $h_4=3059.5$, $h_5=3537.5$ and $h_6=2358.5$ kJ/kg. Then

$$
\eta_R=\frac{(352.6+1179.0)-19.0}{3255.4+478.0}=\frac{1512.6}{3733.4}=40.5\% .
$$

The pump takes only 1.2% of the turbine work. The mean temperature is $\bar T_H=562$ K, so {eq}`eq-mean-temp` gives 45.6% as the reversible value, against a Carnot limit of 62.4% between 540 °C and 32.9 °C. Without reheat the same pressures give 38.5%, and the exhaust would contain 17% liquid instead of 8%. Moisture droplets erode the last-stage blades, so reheat is a mechanical necessity at this pressure as much as a gain in efficiency.

Net plant efficiency also includes the boiler, the generator and the auxiliaries. With assumed values of 0.88, 0.985 and a 6% auxiliary load, $0.405\times0.88\times0.985\times0.94=33.0\%$, close to the U.S. coal average even without feedwater heating. Supercritical units operate above the critical pressure of 22.06 MPa, where boiling at constant temperature disappears and $\bar T_H$ is higher. State-of-the-art hard-coal plants reach 46% net on an LHV basis {cite:p}`agora2017`.

Light-water reactors cannot superheat, because the primary coolant must itself stay liquid. The AP1000 supplies steam at 523 °F (272.8 °C) and produces 1,199.5 MW from 3,415 MW of thermal power {cite:p}`ap1000dcd`, a gross efficiency of 35.1%. The Carnot limit between that temperature and 32.9 °C is only 43.9%. The remaining 2,216 MW leaves as heat, mostly through the condenser, so large steam plants need a river, a sea or cooling towers.

## The Brayton cycle

A gas turbine compresses air, burns fuel in it at nearly constant pressure and expands the products. No heat exchanger separates flame and working fluid, so the firing temperature can be far above that of steam, but the exhaust also leaves hot.

Model the fluid as an ideal gas with constant $c_p$ and $\gamma=c_p/c_v=1.4$ (the *cold-air standard*). Let state 1 be the inlet, 2 the compressor exit, 3 the turbine inlet and 4 the exhaust, and let $r_p=p_2/p_1$. For isentropic compression, $T_2/T_1=r_p^{(\gamma-1)/\gamma}\equiv\tau$, and expansion through the same pressure ratio gives $T_3/T_4=\tau$. Therefore

$$
\eta_B=1-\frac{q_\text{out}}{q_\text{in}}=1-\frac{T_4-T_1}{T_3-T_2}
=1-\frac{T_4-T_1}{\tau\,(T_4-T_1)}=1-r_p^{-(\gamma-1)/\gamma}.
$$ (eq-brayton)

The ideal efficiency depends on the pressure ratio alone. The specific work does not: $w=c_p\left[T_3(1-1/\tau)-T_1(\tau-1)\right]$, and $dw/d\tau=c_p(T_3/\tau^2-T_1)=0$ gives $\tau=\sqrt{T_3/T_1}$. A higher firing temperature therefore raises both the output per kilogram of air and the best pressure ratio.

With isentropic efficiencies $\eta_c$ and $\eta_t$ the temperatures become

$$
\begin{gathered}
T_2=T_1\left[1+\frac{\tau-1}{\eta_c}\right],\qquad T_4=T_3\left[1-\eta_t\left(1-\frac1\tau\right)\right],\\
\eta_B=\frac{(T_3-T_4)-(T_2-T_1)}{T_3-T_2}.
\end{gathered}
$$ (eq-brayton-real)

```{code-cell} ipython3
---
tags: [hide-input]
mystnb:
  figure:
    name: fig-brayton
    caption: |
      Simple-cycle gas turbine with $T_1$ = 15 °C, $T_3$ = 1,600 K, $\eta_c$ = 0.88 and $\eta_t$ = 0.90. Conclude that component losses cut the efficiency well below the ideal curve, and that maximum work occurs at a much lower pressure ratio than maximum efficiency.
  image:
    alt: "Left, ideal and real efficiency against pressure ratio. Right, specific work against pressure ratio with its maximum."
---
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({"figure.dpi": 120, "font.size": 10, "axes.grid": True, "grid.alpha": 0.3,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})
BLUE, RED, GREEN, GRAY = "#0f5c8c", "#b4431f", "#3c7a3c", "#6b7a89"

def brayton(r, T1=288.15, T3=1600.0, eta_c=0.88, eta_t=0.90, g=1.4, cp=1.005):
    tau = r**((g - 1) / g)
    T2 = T1 * (1 + (tau - 1) / eta_c)
    T4 = T3 * (1 - eta_t * (1 - 1 / tau))
    w_t, w_c = cp * (T3 - T4), cp * (T2 - T1)
    return (w_t - w_c) / (cp * (T3 - T2)), w_t - w_c, w_c / w_t, T4

r = np.linspace(3, 45, 300)
eff, work, _, _ = brayton(r)
fig, ax = plt.subplots(1, 2, figsize=(8.6, 3.3))
ax[0].plot(r, 100 * (1 - r**(-0.4 / 1.4)), color=GRAY, ls="--", label="ideal")
ax[0].plot(r, 100 * eff, color=BLUE, label="with component losses")
ax[0].set(xlabel="Pressure ratio $r_p$", ylabel="Cycle efficiency (%)", ylim=(0, 70))
ax[0].legend(loc="lower right")
ax[1].plot(r, work, color=RED)
k = work.argmax()
ax[1].plot(r[k], work[k], "o", color=RED)
ax[1].annotate(f"maximum at $r_p$ = {r[k]:.1f}", (r[k], work[k]), xytext=(-22, -75), textcoords="offset points")
ax[1].set(xlabel="Pressure ratio $r_p$", ylabel="Net work (kJ per kg of air)", ylim=(250, 410))
plt.tight_layout()
plt.show()
```

At $r_p=18$ the numbers are $T_2=709$ K, $T_4=791$ K (517 °C), $\eta_B=43.6\%$ and a net work of 391 kJ/kg. The compressor consumes 52% of the turbine work. This large **back-work ratio** makes the machine sensitive to component efficiency and to weather. For a fixed volume flow, the mass flow is proportional to the inlet density, so to $1/T_1$, and compression work grows with $T_1$. At 35 °C the specific work falls to 362 kJ/kg and the mass flow by 6.5%, so the output drops by 13.5%, during the same hours in which air conditioning raises the load. The model overstates real efficiency, because it ignores the cooling air for the blades, pressure losses, and the higher $c_p$ of hot combustion gas. The most common open-cycle units have a net efficiency near 39.5% (LHV) {cite:p}`agora2017`.

## The combined cycle

The exhaust at 517 °C is hot enough to raise steam. In a **combined cycle** it passes through a heat-recovery steam generator (HRSG) that feeds a Rankine cycle. Let the gas turbine receive the fuel heat $\dot Q_f$ and convert the fraction $\eta_B$. The exhaust carries $(1-\eta_B)\dot Q_f$, of which the HRSG recovers the fraction $\varepsilon$ and the steam cycle converts the fraction $\eta_R$ of that:

$$
\eta_{CC}=\eta_B+(1-\eta_B)\,\varepsilon\,\eta_R .
$$ (eq-cc)

With $\eta_B=0.40$, $\varepsilon=0.80$ and $\eta_R=0.36$ (assumed), $\eta_{CC}=0.40+0.60\times0.80\times0.36=57.3\%$. Two-thirds or more of the output comes from the gas turbine. The derivative $\partial\eta_{CC}/\partial\eta_B=1-\varepsilon\eta_R=0.71$ shows that a point gained in the gas turbine is worth only 0.71 points in the plant, since it leaves less heat for the steam cycle. Gas turbines for combined cycles are therefore designed for high firing temperature and a hot exhaust rather than for the best $\eta_B$. The Bouchain plant in France recorded a net efficiency of 62.22% {cite:p}`gebouchain`. The U.S. fleet average of 45.3% is lower because it covers older and smaller units and uses the HHV.

## Hydropower

A hydro plant converts the potential energy of water. A volume flow $Q_w$ (m³/s) of density $\rho$ falling through a height $h$ releases energy at the rate $\dot m g h$ with $\dot m=\rho Q_w$, so

$$
P=\eta\,\rho\,g\,Q_w\,h .
$$ (eq-hydro)

Here $h$ is the **net head**: the difference between the reservoir and tailwater levels minus the friction loss in the penstock, which grows with $Q_w^2$. No thermal cycle is involved, so no Carnot limit applies, and $\eta$ is around 0.9. Hoover Dam's main Francis turbines are rated at 178,000 hp (132.7 MW) with an average head of 510–530 ft {cite:p}`hooverfaq`. For 520 ft (158.5 m) and an assumed $\eta=0.90$,

$$
Q_w=\frac{132.7\times10^6}{0.90\times1000\times9.81\times158.5}=95\ \text{m}^3/\text{s per unit}.
$$

The water column gives hydro units an unusual dynamic response. In a penstock of length $L$ with flow velocity $U$, Newton's law for the column reads $\rho L\,dU/dt=-\rho g(H-H_0)$, where $H$ is the head at the turbine. The gate opening $\mathcal G$ sets $U\propto\mathcal G\sqrt H$, and the power is $P\propto HU$. Linearized in per unit about rated conditions, with lower-case letters for deviations,

$$
T_w\frac{du}{dt}=-h,\qquad u=g+\tfrac12h,\qquad p=u+h,\qquad T_w=\frac{LU_0}{gH_0}.
$$

(In $T_w$, $g$ is the gravitational acceleration; elsewhere in this set it is the gate deviation.) In the Laplace domain $h=-sT_wu$. The second equation gives $u=g/(1+\tfrac12sT_w)$, and the third gives

$$
\frac{p(s)}{g(s)}=\frac{1-sT_w}{1+\tfrac12sT_w}.
$$ (eq-hydro-tf)

The right-half-plane zero means that opening the gate first *reduces* the power: the initial value of the step response is $-2$, against a final value of $+1$. The head collapses before the column accelerates. For $L=300$ m, $U_0=5$ m/s and $H_0=100$ m, the **water starting time** is $T_w=1.5$ s. The zero at $1/T_w$ limits the bandwidth of the governor, which is why hydro governors carry transient droop ([Session 25](../module-5/session-25.md)). The model assumes a rigid column and an inelastic pipe, and fails for long penstocks where pressure waves matter.

## Wind

The kinetic energy that crosses an area $A$ per unit time in air of speed $v$ is $\tfrac12\dot mv^2$ with $\dot m=\rho Av$, or $\tfrac12\rho Av^3$. A turbine captures the fraction $C_p$, the **power coefficient**:

$$
P=\tfrac12\,\rho\,A\,v^3\,C_p .
$$ (eq-wind)

An upper bound for $C_p$ follows from one-dimensional momentum theory {cite:p}`manwell2009`. Treat the rotor as a thin disc in steady, incompressible, frictionless flow without swirl. The air has speed $v$ far upstream, $v_d$ at the disc and $v_w$ far downstream. The thrust equals the loss of momentum, $F=\dot m(v-v_w)$ with $\dot m=\rho Av_d$. Bernoulli's equation holds on each side of the disc but not across it, and the difference gives the same thrust as a pressure drop, $F=\tfrac12\rho A(v^2-v_w^2)$. Equating the two,

$$
\rho Av_d(v-v_w)=\tfrac12\rho A(v-v_w)(v+v_w)\quad\Rightarrow\quad v_d=\tfrac12(v+v_w).
$$

Define the axial induction factor $a$ by $v_d=(1-a)v$, so that $v_w=(1-2a)v$. The power extracted is $Fv_d$:

$$
P=\rho Av_d^2(v-v_w)=\tfrac12\rho Av^3\,\underbrace{4a(1-a)^2}_{C_p}.
$$

Setting $dC_p/da=4(1-a)(1-3a)=0$ gives $a=\tfrac13$ and the **Betz limit**

$$
C_{p,\max}=\tfrac{16}{27}=0.593 .
$$ (eq-betz)

At the optimum the wake still moves at $v/3$. Stopping the air completely would block the flow through the disc. Real rotors lose more through swirl, blade drag and tip vortices, and $C_p$ depends on the **tip-speed ratio** $\lambda=\omega_mR_r/v$, with $R_r$ the rotor radius. The NREL 5 MW reference turbine reaches $C_p=0.482$ at $\lambda=7.55$ {cite:p}`jonkman2009`, 81% of the Betz limit. Holding $\lambda$ constant as $v$ changes requires a variable rotor speed, and hence a converter between generator and grid.

For its 126 m rotor, $A=12{,}469$ m². At the rated wind speed of 11.4 m/s and $\rho=1.225$ kg/m³, {eq}`eq-wind` gives 5.45 MW. With an assumed 92% for gearbox, generator and converter, 5.0 MW reaches the grid. At 8 m/s the output is only 1.73 MW, because of the cube. Above rated speed, blade pitch reduces $C_p$ to hold rated power. The simplified curve in {numref}`fig-wind` assumes optimal $\lambda$ up to rated speed, a cut-in speed of 3 m/s and a cut-out speed of 25 m/s.

```{code-cell} ipython3
---
tags: [hide-input]
mystnb:
  figure:
    name: fig-wind
    caption: |
      Left, the momentum-theory power coefficient. Right, the power curve of a 5 MW, 126 m turbine and a Rayleigh distribution of wind speed with a mean of 8 m/s. Conclude that the turbine spends most hours on the cubic part of the curve, below rated power.
  image:
    alt: "Left, power coefficient against induction factor with its maximum at one third. Right, turbine power and probability density against wind speed."
---
area = np.pi * 63**2
def turbine(v):
    p = np.minimum(5.0, 0.5 * 1.225 * area * v**3 * 0.482 * 0.92 / 1e6)
    return np.where((v >= 3) & (v <= 25), p, 0.0)

def rayleigh(v, mean):
    return np.pi * v / (2 * mean**2) * np.exp(-np.pi / 4 * (v / mean)**2)

a = np.linspace(0, 0.5, 200)
v = np.linspace(0, 30, 30001)
fig, ax = plt.subplots(1, 2, figsize=(8.6, 3.3))
ax[0].plot(a, 4 * a * (1 - a)**2, color=BLUE)
ax[0].plot(1 / 3, 16 / 27, "o", color=BLUE)
ax[0].annotate("Betz limit 16/27", (1 / 3, 16 / 27), xytext=(-55, 7), textcoords="offset points")
ax[0].axhline(0.482, color=GRAY, ls="--", lw=1)
ax[0].text(0.27, 0.435, "NREL 5 MW, 0.482", color=GRAY)
ax[0].set(xlabel="Axial induction factor $a$", ylabel="Power coefficient $C_p$", ylim=(0, 0.68), xlim=(0, 0.5))
ax[1].plot(v, turbine(v), color=BLUE)
ax[1].set(xlabel="Wind speed $v$ (m/s)", ylabel="Output (MW)", ylim=(0, 5.6), xlim=(0, 30))
twin = ax[1].twinx()
twin.plot(v, rayleigh(v, 8), color=RED, ls="--")
twin.set_ylabel("Probability density (s/m)", color=RED)
twin.set_ylim(0, 0.14)
twin.grid(False)
plt.tight_layout()
plt.show()

for mean in (7, 8, 9):
    print(f"mean wind speed {mean} m/s: capacity factor {np.trapezoid(turbine(v) * rayleigh(v, mean), v) / 5:.3f}")
```

## Photovoltaics

A PV cell is a large p–n junction. Photons with energy above the band gap create electron–hole pairs, which the junction field separates into a photocurrent $I_L$ proportional to irradiance. The terminal characteristic is that of a current source in parallel with a diode:

$$
I=I_L-I_0\left[\exp\!\left(\frac{V+IR_s}{n_dN_sV_T}\right)-1\right]-\frac{V+IR_s}{R_{sh}},\qquad V_T=\frac{kT_c}{q},
$$

with saturation current $I_0$, ideality factor $n_d$, $N_s$ cells in series, and series and shunt resistances $R_s$ and $R_{sh}$. The product $VI$ has a single maximum, which the inverter tracks (*maximum power point tracking*). Irradiance changes mainly the current. Temperature changes mainly the voltage: $I_0$ grows exponentially with the cell temperature $T_c$, so the open-circuit voltage falls. Modules are rated at **standard test conditions** (STC): irradiance $G=1000$ W/m², cell temperature 25 °C and the AM1.5 spectrum. For energy studies the characteristic is reduced to

$$
P=P_\text{STC}\,\frac{G}{1000}\left[1+\gamma_P(T_c-25)\right],\qquad
T_c\approx T_a+\frac{T_\text{NOCT}-20}{800}\,G ,
$$ (eq-pv)

where $T_a$ is the air temperature and $T_\text{NOCT}$ the *nominal operating cell temperature*, measured at 800 W/m², 20 °C air and 1 m/s wind. The second relation assumes that heat loss is proportional to $T_c-T_a$. PVWatts uses $\gamma_P=-0.47\%$/°C for standard and $-0.35\%$/°C for premium crystalline modules {cite:p}`pvwatts2014`. At $G=1000$ W/m², $T_a=35$ °C and $T_\text{NOCT}=45$ °C, the cell reaches 66 °C and the output of a premium module falls to 85.6% of its rating. The array is usually rated above the inverter, 1.1 times by default in PVWatts, so the AC output is clipped in the best hours in exchange for more energy in the others.

## Synchronous speed

In a **synchronous generator** the rotor carries a DC field winding with $p$ poles. Each pair of poles that passes a stator coil induces one electrical cycle, so one revolution produces $p/2$ cycles. At $n_s$ revolutions per minute the frequency is $f=(p/2)(n_s/60)$, and

$$
n_s=\frac{120f}{p}.
$$ (eq-sync-speed)

The number of poles is an integer and even, so only discrete speeds are possible: 3,600, 1,800, 1,200, … r/min at 60 Hz. The prime mover decides which is chosen. Steam and gas turbines are most compact at high speed, and fossil units use two poles. The limit is the centrifugal stress in the rotor, of the order of $\rho v_t^2$, where $v_t=\pi D_rn_s/60$ is the surface speed for rotor diameter $D_r$. A two-pole rotor of 1.1 m (assumed) already runs at 207 m/s. The large flow of low-temperature steam in a nuclear plant needs long last-stage blades, whose tips would be too fast at 3,600 r/min. The AP1000 turbine runs at 1,800 r/min {cite:p}`ap1000dcd` and drives a four-pole generator. Hydro turbines turn slowly, at a speed fixed by head and flow. A 180 r/min unit needs 40 poles and has a wide salient-pole rotor. [Session 5](../module-2/session-05.md) develops the machine model.

All synchronous units in one network turn at the same electrical speed, and their kinetic energy responds to any imbalance without control action ([Lesson 1.6](../module-1/session-01/lesson-6.md)). PV plants and variable-speed wind turbines connect through converters. Equation {eq}`eq-sync-speed` does not apply to them, and they add no such energy unless their control provides it.

## Capacity factor

The **capacity factor** over a period $T$ is the energy produced divided by the energy at rated power, $CF=\frac{1}{P_nT}\int_0^TP\,dt$. For wind, with a probability density $f(v)$ of wind speed, it becomes

$$
CF=\frac{1}{P_n}\int_0^\infty P(v)f(v)\,dv ,\qquad f(v)=\frac{\pi v}{2\bar v^2}\,e^{-\frac{\pi}{4}(v/\bar v)^2},
$$

where the Rayleigh density depends only on the mean speed $\bar v$. The code above gives 0.33, 0.42 and 0.49 for mean speeds of 7, 8 and 9 m/s, before wake losses and outages.

| | Nuclear | Combined cycle | Coal | Hydro | Wind | PV | Simple-cycle gas turbine |
|---|---|---|---|---|---|---|---|
| U.S. capacity factor, 2025 (%) {cite:p}`eiacf` | 91.1 | 58.7 | 48.8 | 34.4 | 33.8 | 24.0 | 13.6 |

A low value has three different causes. For wind and PV it is the resource. For hydro it is mostly the volume of water, since the turbines are sized for more flow than the river supplies on average. For simple-cycle gas turbines it is economic: the heat rate is high, so they run only when cheaper units are exhausted.

## Ramping and minimum load

A committed thermal unit must respect

$$
P_{\min}\le P(t)\le P_n,\qquad |P(t+\Delta t)-P(t)|\le R\,\Delta t ,
$$

where $R$ is the **ramp rate**. Both limits are physical. The ramp rate is set by thick-walled parts such as the steam drum, headers and turbine rotor. A temperature difference $\Delta T$ through a constrained wall causes a thermal stress $\sigma=E_Y\alpha_T\Delta T/(1-\nu_P)$, with Young's modulus $E_Y$, expansion coefficient $\alpha_T$ and Poisson's ratio $\nu_P$. For steel with 200 GPa, $12\times10^{-6}$ /K and 0.3 (typical), 50 K gives 171 MPa. Repeated cycles of this size consume fatigue life. The **minimum load** of a coal unit is set by flame stability in the furnace, and that of a gas turbine by its emission limits, since the premixed flame becomes too lean and CO rises.

| Most common designs {cite:p}`agora2017` | Minimum load (% of rating) | Ramp rate (%/min) | Hot start | Cold start |
|---|---|---|---|---|
| Open-cycle gas turbine | 40–50 | 8–12 | 5–11 min | 5–11 min |
| Combined cycle | 40–50 | 2–4 | 60–90 min | 3–4 h |
| Hard coal | 25–40 | 1.5–4 | 2.5–3 h | 5–10 h |
| Lignite | 50–60 | 1–2 | 4–6 h | 8–10 h |

The two limits act on different time scales. Suppose that sunset removes 3,000 MW of PV output in one hour, or 50 MW/min, and that combined-cycle units with $R=3\%$/min and $P_{\min}=45\%$ must replace it. The rate alone needs $50/0.03=1{,}667$ MW of rated capacity on line. The range needs far more: starting from minimum load, each unit offers 55% of its rating, so $3000/0.55=5{,}455$ MW must be on line, producing 2,455 MW before the ramp begins. Over an hour the range binds, and the minimum output of these units may itself force PV curtailment at noon. For a change within ten minutes the rate binds, since $10\times3\%=30\%$ is less than 55%. Open-cycle units avoid the conflict by starting from standstill, at the price of the higher heat rate in the first table.

## Problems

**1.** A combined-cycle plant has a net efficiency of 60% on an LHV basis. The fuel has LHV/HHV = 0.90. Find its heat rate in Btu/kWh on both bases, and the fuel cost per MWh at 4 USD per million Btu (HHV).

```{dropdown} Solution
LHV basis: $3412/0.60=5{,}687$ Btu/kWh.

HHV basis: $\eta_\text{HHV}=0.60\times0.90=0.54$, so $HR=3412/0.54=6{,}319$ Btu/kWh.

Fuel is priced on the HHV: $6{,}319$ Btu/kWh = 6.319 million Btu/MWh, which costs $6.319\times4=25.3$ USD/MWh. Using the LHV heat rate with an HHV price would understate the cost by 10%.
```

**2.** For the reheat cycle of this lesson, find the steam flow and the condenser heat for a net plant output of 600 MW, with a generator efficiency of 0.985 and a 6% auxiliary load. What cooling-water flow limits its temperature rise to 10 K ($c=4.186$ kJ/(kg·K))?

```{dropdown} Solution
Net cycle work is 1512.6 kJ/kg, so the net output per kilogram is $1512.6\times0.985\times0.94=1400.5$ kJ/kg and

$$
\dot m=\frac{600{,}000}{1400.5}=428\ \text{kg/s}.
$$

The condenser removes $h_6-h_1=2358.5-137.7=2220.8$ kJ/kg, or $428.4\times2220.8=951$ MW. The cooling-water flow is

$$
\dot m_c=\frac{951{,}000}{4.186\times10}=22{,}700\ \text{kg/s},
$$

about 23 m³/s, 53 times the steam flow.
```

**3.** Show that a gas turbine with component efficiencies $\eta_c$ and $\eta_t$ delivers maximum specific work at $\tau=\sqrt{\eta_c\eta_tT_3/T_1}$. Evaluate $r_p$ for the data of {numref}`fig-brayton`.

```{dropdown} Solution
The net work is

$$
\begin{gathered}
\frac{w}{c_p}=\eta_tT_3\left(1-\frac1\tau\right)-\frac{T_1}{\eta_c}(\tau-1),\\
\frac{d}{d\tau}\left(\frac{w}{c_p}\right)=\frac{\eta_tT_3}{\tau^2}-\frac{T_1}{\eta_c}=0
\ \Rightarrow\ \tau^2=\frac{\eta_c\eta_tT_3}{T_1}.
\end{gathered}
$$

The second derivative, $-2\eta_tT_3/\tau^3$, is negative, so this is a maximum. Numerically $\tau^2=0.88\times0.90\times1600/288.15=4.398$, $\tau=2.097$ and $r_p=\tau^{1.4/0.4}=2.097^{3.5}=13.4$, as marked in the figure.
```

**4.** A hydro plant has a gross head of 120 m. The penstock friction loss is $k_fQ_w^2$, and it equals 6 m at 50 m³/s. Take a constant $\eta=0.90$. Find the output at 50 m³/s, and the flow at which the output would be largest.

```{dropdown} Solution
At 50 m³/s, $h=120-6=114$ m and $P=0.90\times1000\times9.81\times50\times114=50.3$ MW.

With $P\propto Q_w(H_g-k_fQ_w^2)$, setting the derivative to zero gives $H_g=3k_fQ_w^2$: the output peaks when friction takes one third of the gross head. Here $k_f=6/2500=0.0024$ m/(m³/s)², so $Q_w=\sqrt{120/(3\times0.0024)}=129$ m³/s. Penstocks are never operated near this point, since a third of the energy would be lost. Friction of a few percent is a normal economic choice.
```

**5.** Derive the step response of {eq}`eq-hydro-tf` and find the time at which the power returns to its initial value, for $T_w=1.5$ s.

```{dropdown} Solution
Partial fractions of the step response:

$$
\frac{1-sT_w}{s\,(1+\tfrac12sT_w)}=\frac1s-\frac{\tfrac32T_w}{1+\tfrac12sT_w}
=\frac1s-\frac{3}{s+2/T_w}
\ \Rightarrow\ p(t)=1-3e^{-2t/T_w}.
$$

Check: $p(0^+)=-2$ and $p(\infty)=1$. The power returns to zero deviation when $e^{-2t/T_w}=\tfrac13$, so $t=\tfrac12T_w\ln3=0.549\,T_w=0.82$ s. A real gate does not move in a step, so the dip is smaller, but its sign is the same.
```

**6.** A turbine has a rotor of 150 m and $C_p=0.46$ up to rated power, with 92% conversion efficiency and $\rho=1.225$ kg/m³. Find the rated wind speed for a rating of 4.5 MW. How does it change if the rating is raised to 6 MW, and what happens to the capacity factor?

```{dropdown} Solution
$A=\pi\times75^2=17{,}671$ m². Solving {eq}`eq-wind` for $v$ with the conversion efficiency included,

$$
v_r=\left(\frac{4.5\times10^6}{\tfrac12\times1.225\times17{,}671\times0.46\times0.92}\right)^{1/3}=\left(982.4\right)^{1/3}=9.94\ \text{m/s}.
$$

For 6 MW, $v_r=9.94\times(6/4.5)^{1/3}=10.94$ m/s. The energy rises, because more is captured between 9.94 m/s and cut-out, but by less than the rating does. The capacity factor therefore falls. A low *specific power* (here 255 W/m² against 340 W/m²) gives a high capacity factor.
```

**7.** A system must cover a net-load rise of 2,400 MW in 30 minutes. Combined-cycle units have $R=3\%$/min and $P_{\min}=45\%$, and all start at minimum load. Find the capacity needed on line. Which limit binds, and at what duration do both bind together?

```{dropdown} Solution
The usable change per unit of rating is the smaller of $R\,\Delta t$ and $1-P_{\min}/P_n$. For 30 min these are $0.90$ and $0.55$, so the range binds and $2400/0.55=4{,}364$ MW is needed.

Both limits bind at $\Delta t=0.55/0.03=18.3$ min. For shorter ramps the rate binds, and for longer ones the range does, unless further units are started. A hot start of a combined-cycle unit takes 60–90 min, too long to help here.
```
