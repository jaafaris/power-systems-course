# Notation

One notation is used across the book. New symbols are added here when a session first needs them.

## Conventions

- A bar marks a phasor: $\bar V = V e^{j\theta}$. The same letter without a bar is its rms magnitude.
- An asterisk marks the complex conjugate.
- Voltages are line-to-line rms values and powers are three-phase totals, unless stated otherwise.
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
| $S$ | Apparent power, $\sqrt{P^2+Q^2}$ | MVA |
| $\varphi$, $\cos\varphi$ | Angle by which the current lags the voltage, and power factor | rad, – |
| $v(t)$, $i(t)$, $p(t)$ | Instantaneous voltage, current and power | V, A, W |
| $\bar S_{g,i}$, $\bar S_{d,i}$, $\bar S_i$ | Generation, load and net injection at bus $i$, $\bar S_i=\bar S_{g,i}-\bar S_{d,i}$ | MVA |
| $\theta_i$ | Voltage angle at bus $i$ | rad |
| $\delta$ | Angle difference across a line, $\delta = \theta_1 - \theta_2$ | rad |
| $R$, $X$ | Series resistance and reactance per phase | Ω |
| $\bar Z$, $Z$ | Series impedance, $\bar Z = R + jX$, and its magnitude | Ω |
| $r$, $\ell$, $c$ | Resistance, inductance and capacitance per phase and per length | Ω/m, H/m, F/m |
| $x$, $b$ | Series reactance $\omega\ell$ and shunt susceptance $\omega c$ per phase and per length | Ω/km, µS/km |
| $\bar\gamma$ | Propagation constant of a line, $\sqrt{(r+jx)\,jb}$ | 1/km |
| $\bar Y$, $G$, $B$ | Admittance, $\bar Y = G + jB$, conductance and susceptance | S |
| $B_c$ | Susceptance of a shunt capacitor per phase | S |
| $X_T$ | Leakage reactance of a transformer | pu, Ω |
| $\bar E$, $X_g$ | Internal voltage and reactance of a generator | pu, Ω |
| $X_s$, $X'$ | Synchronous and transient reactance | pu |
| $a_Z$, $a_I$, $a_P$ | Shares of constant impedance, current and power in the ZIP load model | – |
| $V_b$, $I_b$, $Z_b$, $Y_b$ | Base values of voltage, current, impedance and admittance | kV, kA, Ω, S |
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

## Energy conversion

These symbols are used on the optional page [Generation and energy conversion](reference/generation.md). Where a letter also appears in another table, the meaning here holds only on that page.

| Symbol | Meaning | Unit |
|---|---|---|
| $\eta$ | Efficiency | – |
| $HR$ | Heat rate, fuel heat per unit of electrical energy | kJ/kWh, Btu/kWh |
| $q$, $w$ | Heat and work per mass of working fluid | kJ/kg |
| $h_i$, $s_i$, $T_i$ | Specific enthalpy, specific entropy and temperature at state $i$ | kJ/kg, kJ/(kg·K), K |
| $r_p$ | Pressure ratio of a gas turbine | – |
| $\gamma$ | Ratio of specific heats | – |
| $\rho$ | Density of air or water | kg/m³ |
| $Q_w$, $h$ | Volume flow and net head of a hydro turbine | m³/s, m |
| $T_w$ | Water starting time | s |
| $A$, $v$ | Swept area of a rotor and wind speed | m², m/s |
| $C_p$, $a$, $\lambda$ | Power coefficient, axial induction factor, tip-speed ratio | – |
| $G$, $T_c$, $\gamma_P$ | Irradiance, cell temperature, power temperature coefficient | W/m², °C, 1/°C |
| $n_s$, $p$ | Synchronous speed and number of poles | r/min, – |
| $CF$ | Capacity factor | – |

## Economics

| Symbol | Meaning | Unit |
|---|---|---|
| $a$ | Annual charge rate on invested capital | 1/yr |
| $\kappa_0$, $\kappa_1$, $\kappa_2$ | Line cost coefficients: fixed, per volt, per conductor volume | USD/m, USD/(m·V), USD/m³ |
| $\Gamma$ | Yearly cost per length of line | USD/(m·yr) |
| $w$ | Yearly cost of one watt of peak loss | USD/(W·yr) |
