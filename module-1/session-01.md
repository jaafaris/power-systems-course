# 1. Power System Architecture and Operating Principles

**Module I · Session 1 · seven lessons**

This session gives the background for the rest of the course: the components of a power system, the quantities that describe them, their circuit models, and the balance of power and frequency. It assumes circuits, phasors, linear algebra, differential equations and control. It does not assume any knowledge of power systems.

Each lesson has the concepts, one example with real North American data, Python code and problems.

| Lesson | Content |
|---|---|
| [1.1 Power system components](session-01/lesson-1.md) | Generator, transformer, line, bus, load, breaker and shunt; the one-line diagram |
| [1.2 Which power matters](session-01/lesson-2.md) | Instantaneous power, $P$, $Q$ and $S$, power factor, sign convention, three-phase power |
| [1.3 Impedance and component models](session-01/lesson-3.md) | Short-line and π models, transformer and generator reactance, ZIP loads, per unit |
| [1.4 Bus and network](session-01/lesson-4.md) *(in preparation)* | The four bus variables, slack, PV and PQ buses, Kirchhoff's current law, the Y-bus |
| [1.5 Power flow between buses](session-01/lesson-5.md) *(in preparation)* | $P$–angle and $Q$–voltage relations, losses, the reason for high voltage |
| [1.6 Matching generation and load](session-01/lesson-6.md) *(in preparation)* | Power balance, inertia, swing equation, droop, load response |
| [1.7 All together](session-01/lesson-7.md) *(in preparation)* | Solution of the test system, and the later session that develops each concept |

**One test system.** All lessons use the same network of three buses at 230 kV on a 100 MVA base, joined in a triangle by lines with $X=0.1$ pu. Bus 1 generates 200 MW, bus 2 generates 100 MW, and bus 3 has a load of 300 MW and 100 Mvar. Each lesson adds one part to it. Later sessions use the IEEE 9-bus system.

[Session 2](session-02.md) treats complex power, [Session 3](session-03.md) three-phase systems and [Session 4](session-04.md) per-unit values in depth. The [Module I Project](project.md) applies the results to one design: the delivery of 1,350 MW over 100 km.

Two optional reference pages go further than the course needs: [Generation and energy conversion](../reference/generation.md) and [Network structure](../reference/network-structure.md).

Symbols follow the [notation page](../notation.md).
