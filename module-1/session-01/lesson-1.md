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

# 1.1 Voltage, current and resistance

**Session 1 · Lesson 1 of 8**

You fill a kettle, press the switch, and a few minutes later the water boils. Nothing visible travelled along the cord. No fuel went in and no smoke came out. So what came through the wire?

By the end of this lesson you will be able to answer with three words, *voltage*, *current* and *resistance*, and with one short formula that connects them.

## Start with water

Water is easier to picture than electricity, so look first at the left side of {numref}`fig-water`.

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-water
    caption: |
      A pump, a height and a narrow pipe behave much like a source, a voltage and a resistance. In both loops, what flows out also flows back.
  image:
    alt: "Left, a water loop with pump, raised tank and narrow pipe. Right, an electric circuit with a source and a resistor."
---
from figures import water_and_circuit
water_and_circuit()
```

A pump lifts water into a high tank. The water runs down through a pipe and returns to the pump. Two things decide how much water flows each second. A *higher* tank pushes harder, so more water flows. A *narrower* pipe holds the water back, so less flows.

The right side of the figure is an electric **circuit**: a closed path that electricity can flow around. The circle is a **source**, such as a battery or a wall outlet. The zigzag is a common drawing for something that resists the flow, such as the heating wire inside a kettle. The plain lines are the connecting wires.

## Three quantities

**Current** is the flow. All matter contains tiny particles that carry *electric charge*, and in a metal wire some of them, the *electrons*, are free to move. Charge is measured in **coulombs** (C), as water is measured in litres. Current tells us how much charge passes a point each second. Its symbol is $I$ and its unit is the **ampere**, or amp (A). One ampere is one coulomb per second {cite:p}`openstax2022`. In drawings, an arrow shows the direction of the current. By an old agreement, it points the way positive charge would move. The electrons themselves are negative and move the other way, but this changes nothing in our calculations.

**Voltage** is the push. It plays the role of the tank's height. Its symbol is $V$, and its unit is the **volt**, also written V. Height is always measured between two levels, and voltage is always measured between two points. A wall outlet in the United States has 120 V between its two main contacts. That is why a bird can sit safely on a single power line: both feet are at almost the same voltage, so almost nothing pushes current through the bird.

**Resistance** is what holds the flow back, like the narrow pipe. Its symbol is $R$, and its unit is the **ohm**, written with the Greek letter Ω (omega).

**Your turn.** A current of 2 A flows for 10 seconds. How much charge passes?

```{dropdown} Solution
Two amperes means 2 coulombs every second. In 10 seconds:

$$
2\ \text{C per second}\times10\ \text{seconds}=20\ \text{C}.
$$
```

## One formula: Ohm's law

A stronger push gives more current, and a larger resistance gives less. For metal wires, at a steady temperature, the relation is as simple as it could be: current is voltage divided by resistance.

$$
I=\frac{V}{R}
$$

This is **Ohm's law** {cite:p}`openstax2022`. It also explains the ohm: a resistance of 1 Ω lets 1 V push 1 A.

Let us use it on the kettle. Suppose that its heating wire, called the *heating element*, has a resistance of 9.6 Ω. The outlet supplies 120 V. Then

$$
I=\frac{V}{R}=\frac{120\ \text{V}}{9.6\ \Omega}=12.5\ \text{A}.
$$

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-kettle
    caption: |
      The kettle as a circuit. The same 12.5 A goes out through one wire of the cord and comes back through the other.
  image:
    alt: "A 120 volt outlet connected in a loop to a 9.6 ohm heating element, with 12.5 amperes flowing out and back."
---
from figures import kettle_circuit
kettle_circuit()
```

A small remark for careful readers. The push from a wall outlet is not steady: it changes direction many times each second. For a heater, the number "120 V" is chosen so that this formula gives the same heating as a steady 120 V would. Lesson 1.4 looks at this back-and-forth push, and [Session 2](../session-02.md) treats it exactly.

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-ohm
    caption: |
      Ohm's law as a picture. For a fixed resistance, twice the voltage gives twice the current. With twice the resistance (red), every current is halved.
  image:
    alt: "Current against voltage: two straight lines through zero, the 9.6 ohm line twice as steep as the 19.2 ohm line."
---
from figures import ohm_line
ohm_line()
```

**Your turn.** A toaster is connected to 120 V and draws a current of 8 A. What is its resistance?

```{dropdown} Solution
We know $V$ and $I$ and want $R$. Start from $I=V/R$. Multiply both sides by $R$, which gives $I\times R=V$. Then divide both sides by $I$:

$$
R=\frac{V}{I}=\frac{120\ \text{V}}{8\ \text{A}}=15\ \Omega.
$$
```

The first step of that solution is worth keeping. Multiplying both sides of $I=V/R$ by $R$ gives a second form of the same law:

$$
V=I\times R
$$

Read it like this: to push a current $I$ through a resistance $R$, you need a voltage $V$.

## From a kettle to a power line

A good wire has a small resistance, but not zero. Over a long distance it adds up. Take one wire of a large power line, and assume that it has 0.04 Ω for each kilometre. This is a realistic value for a thick aluminum wire. For 100 km,

$$
R=0.04\ \Omega\text{ per km}\times100\ \text{km}=4\ \Omega.
$$

Let the wire carry 1,000 A, as much as 80 of our kettles. How much push is used up just to get the current through the wire?

$$
V=I\times R=1{,}000\ \text{A}\times4\ \Omega=4{,}000\ \text{V}
$$

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-long-wire
    caption: |
      One wire of a long power line. Even a very good wire needs 4,000 V to push 1,000 A over 100 km.
  image:
    alt: "A 100 kilometre wire with 4 ohms of resistance carrying 1,000 amperes from the plant end to the city end."
---
from figures import long_wire
long_wire()
```

The voltage used up along a wire is called its **voltage drop**. Compared with 120 V, 4,000 V is enormous: a household voltage could never push this current so far. Lines like this run at hundreds of thousands of volts, and for them 4,000 V is a small part. That is a first hint of why power lines use such high voltages. Lesson 1.3 finishes the story.

**Your turn.** The same wire carries only 250 A. What is the voltage drop?

```{dropdown} Solution
The resistance has not changed; it is still 4 Ω.

$$
V=I\times R=250\ \text{A}\times4\ \Omega=1{,}000\ \text{V}.
$$

A quarter of the current gives a quarter of the drop.
```

## "The kettle uses up the current"

Many people believe this, and it sounds reasonable: the kettle must be using *something*. But look again at {numref}`fig-kettle`. The current that returns is still 12.5 A. Charge does not disappear or pile up in the kettle, just as a water wheel does not swallow the river that turns it. If less came back than went out, charge would collect in the kettle, second after second.

What the kettle does use is the *energy* that the charge delivers on its way through. Energy is the subject of the next lesson.

## The same calculation in Python

Python is a programming language, and we will use it as a calculator that remembers its steps. You can read the code here without installing anything. The gray box is the program, and the box below it shows what it prints.

```{code-cell} ipython3
voltage = 120        # volts
resistance = 9.6     # ohms
current = voltage / resistance
print("The kettle draws", current, "A")
```

Line by line:

- `voltage = 120` stores the number 120 under the name `voltage`. Everything after the `#` is a note for people, which Python ignores.
- `resistance = 9.6` stores the second number in the same way.
- `current = voltage / resistance` divides the two numbers, since `/` means "divided by". The result is stored as `current`.
- `print(...)` shows its contents. Words in quotation marks appear exactly as written, and a name without quotation marks is replaced by its number.

To study another device, change one number and run the program again.

## What you can do now

You can say what voltage, current and resistance mean, with their units. You can find any one of them from the other two, and you can calculate the voltage that a long wire uses up.

## Practice

**1.** A lamp has a resistance of 240 Ω and is connected to 120 V. What current flows?

```{dropdown} Solution
$$
I=\frac{V}{R}=\frac{120\ \text{V}}{240\ \Omega}=0.5\ \text{A}.
$$
```

**2.** What voltage pushes 3 A through a resistance of 4 Ω?

```{dropdown} Solution
$$
V=I\times R=3\ \text{A}\times4\ \Omega=12\ \text{V}.
$$

This is the voltage of a car battery.
```

**3.** In many countries an outlet supplies 230 V. A kettle there draws 10 A. Is its resistance larger or smaller than the 9.6 Ω of our kettle?

```{dropdown} Solution
From $R=V/I$:

$$
R=\frac{230\ \text{V}}{10\ \text{A}}=23\ \Omega.
$$

It is larger. The push is stronger, so more resistance is needed to keep the current moderate.
```

**4.** An extension cord has two wires, each with a resistance of 0.05 Ω. The kettle's 12.5 A flows through both, one after the other. What is the total voltage drop in the cord?

```{dropdown} Solution
The current goes out through one wire and back through the other, so it meets both resistances:

$$
R=0.05\ \Omega+0.05\ \Omega=0.1\ \Omega.
$$

$$
V=I\times R=12.5\ \text{A}\times0.1\ \Omega=1.25\ \text{V}.
$$

That is about 1% of 120 V.
```

**5.** A power line consists of two wires, out and back. Each has 0.04 Ω per km, and the line is 50 km long. The voltage drop of both wires together must not exceed 3,000 V. What is the largest current allowed?

```{dropdown} Solution
One wire has $0.04\ \Omega\text{ per km}\times50\ \text{km}=2\ \Omega$. Both together have $2\ \Omega+2\ \Omega=4\ \Omega$. With the largest allowed drop,

$$
I=\frac{V}{R}=\frac{3{,}000\ \text{V}}{4\ \Omega}=750\ \text{A}.
$$
```

## What comes next

We know what flows and what pushes it. We do not know yet how quickly the water gets hot, or what appears on the electricity bill. [Lesson 1.2](lesson-2.md) turns volts and amperes into power and energy.
