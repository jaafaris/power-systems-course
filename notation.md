# Notation

One notation is used across the book. New symbols are added here when a session first needs them.

## Conventions

- A bar marks a phasor: $\bar V = V e^{j\theta}$. The same letter without a bar is its rms magnitude.
- An asterisk marks the complex conjugate.
- Session 1 uses simple two-wire circuits, where $V$ is the voltage between the two wires.
- From Session 3 on, voltages are line-to-line rms values and powers are three-phase totals, unless stated otherwise.
- Angles in equations are in radians. Text may quote degrees.
- Reactive power is positive when an inductive load absorbs it.
- $\Delta$ marks a change from an operating point. The subscript 0 marks the nominal or initial value.
- "pu" means per unit: a quantity divided by its base value (Session 4).

## Network quantities

| Symbol | Meaning | Unit |
|---|---|---|
| $V$, $\bar V$ | Line-to-line voltage, magnitude and phasor | V, kV |
| $I$, $\bar I$ | Line current, magnitude and phasor | A |
| $P$, $Q$ | Active and reactive power, three-phase | MW, Mvar |
| $\bar S$ | Complex power, $\bar S = P + jQ$ | MVA |
| $\cos\varphi$ | Power factor | – |
| $E$ | Electrical energy | J, kWh |
| $t$ | Time | s, h |
| $\theta_i$ | Voltage angle at bus $i$ | rad |
| $\delta$ | Angle difference across a line, $\delta = \theta_1 - \theta_2$ | rad |
| $R$, $X$ | Series resistance and reactance per phase | Ω |
| $\bar Z$, $Z$ | Series impedance, $\bar Z = R + jX$, and its magnitude | Ω |
| $r$, $\ell$, $c$ | Resistance, inductance and capacitance per phase and per length | Ω/m, H/m, F/m |
| $d$ | Line length | m, km |
| $s$ | Distance from the receiving end of a line | m |
| $\bar U$, $U$ | Phase (line-to-neutral) voltage, phasor and magnitude | V |
| $\beta$ | Phase constant of a line, $\beta = \omega\sqrt{\ell c}$ | rad/m |
| $Z_c$ | Surge (characteristic) impedance, $Z_c = \sqrt{\ell/c}$ | Ω |
| $P_\text{SIL}$ | Surge impedance loading, $V^2/Z_c$ | MW |
| $\rho$ | Resistivity | Ω·m |
| $A$ | Conductor cross-section per phase | m² |
| $\vartheta$ | Conductor temperature | °C |
| $q$ | Heat flow per length of conductor | W/m |

## Frequency and energy balance

| Symbol | Meaning | Unit |
|---|---|---|
| $f$, $f_0$ | Frequency and nominal frequency | Hz |
| $\omega$ | Electrical angular frequency, $2\pi f$ | rad/s |
| $\omega_m$ | Mechanical angular speed of a rotor | rad/s |
| $J$ | Moment of inertia | kg·m² |
| $E_k$ | Kinetic energy of synchronous rotors at nominal speed | GW·s |
| $S_n$ | Rated power of a machine | MVA |
| $S_b$ | Power base of the system | MVA |
| $H$ | Inertia constant, $E_k/S_b$ | s |
| $p$ | Power in per unit of $S_b$ | pu |
| $\nu$ | Frequency deviation, $(f - f_0)/f_0$ | pu |
| $D$ | Load damping, pu power per pu frequency | pu |
| $R_g$ | Governor droop, pu frequency per pu power | pu |
| $T_g$ | Time constant of the aggregate governor and turbine | s |
| $K$ | Composite stiffness, $K = D + 1/R_g$ | pu |
| $M$ | Twice the inertia constant, $M = 2H$ | s |
| $\sigma$, $\omega_n$, $\omega_r$ | Decay rate, natural and damped angular frequency of the response | 1/s, rad/s |
| $\nu_c$, $\nu_s$ | Cosine and sine amplitudes of the response | pu |
| $p_g$, $p_s$, $p_c$ | Added power from governors, AGC and converters | pu |
| $k_I$ | Integral gain of AGC | 1/s |
| $K_v$, $K_d$ | Converter gains: virtual inertia and fast droop | s, pu |

The symbol $R$ is reserved for resistance, so droop carries the subscript g. Many books write droop as $R$.

## Economics

| Symbol | Meaning | Unit |
|---|---|---|
| $a$ | Annual charge rate on invested capital | 1/yr |
| $\kappa_0$, $\kappa_1$, $\kappa_2$ | Line cost coefficients: fixed, per volt, per conductor volume | USD/m, USD/(m·V), USD/m³ |
| $\Gamma$ | Yearly cost per length of line | USD/(m·yr) |
| $w$ | Yearly cost of one watt of peak loss | USD/(W·yr) |
