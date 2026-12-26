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

# 1.3 Why wires waste power, and why high voltage helps

**Session 1 · Lesson 3 of 8**

Touch the cord of a kettle or a heater that has been running for a while. It may feel slightly warm. Nobody wants a warm cord. That heat was paid for, and it never reached the water.

In a kitchen this hardly matters. Over hundreds of kilometres it would be a disaster, unless we did something clever. This lesson is about the clever thing.

## The cord is a small heater

A kettle's heating element turns electrical energy into heat because current passes through a resistance. The cord has a resistance too. It is much smaller, but the same current flows through it, so it must also produce heat.

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-cord
    caption: |
      The same current passes through the kettle and through both wires of the cord. All three make heat, but only one of them heats the water.
  image:
    alt: "A circuit with an outlet, two cord wires of 0.05 ohm each, and a kettle."
---
from figures import cord_circuit
cord_circuit()
```

Let us say that each wire of an extension cord has 0.05 Ω. The current goes out through one and back through the other, so together they have $0.05+0.05=0.1$ Ω. The current is 12.5 A, as in Lesson 1.1. (The cord makes it very slightly smaller, and we ignore that.)

Two steps give the wasted power. First, Ohm's law gives the voltage used up in the cord:

$$
V_\text{cord}=I\times R=12.5\ \text{A}\times0.1\ \Omega=1.25\ \text{V}
$$

The small word below the $V$ is only a label. It reminds us that this is the voltage *of the cord*, not of the outlet. Next, power is voltage times current:

$$
P_\text{loss}=V_\text{cord}\times I=1.25\ \text{V}\times12.5\ \text{A}=15.6\ \text{W}
$$

Compared with the kettle's 1,500 W, about 1% is wasted.

## One formula instead of two steps

We can join the steps. The second step says $P_\text{loss}=V_\text{cord}\times I$. The first says that $V_\text{cord}$ is the same as $I\times R$. So write $I\times R$ in the place of $V_\text{cord}$:

$$
P_\text{loss}=(I\times R)\times I=I\times I\times R=I^2R
$$

The small 2 means "multiplied by itself": $I^2$, read "I squared", is $I\times I$. When two letters stand side by side, as in $I^2R$, they are multiplied. Test the formula on the cord:

$$
P_\text{loss}=I^2R=12.5\times12.5\times0.1=156.25\times0.1=15.6\ \text{W}
$$

It is the same answer.

The power lost as heat in the wires is called the **loss**, or resistive loss. The square is the most important thing about it. Double the current, and the loss is not twice but *four* times as large.

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-squares
    caption: |
      Each small square is the same amount of wasted power. The waste grows with the square of the current.
  image:
    alt: "One square for the current, four squares for twice the current, nine squares for three times the current."
---
from figures import current_squares
current_squares()
```

**Your turn.** A wire with a resistance of 0.5 Ω carries 10 A. What is the loss? What does it become at 30 A?

```{dropdown} Solution
At 10 A:

$$
P_\text{loss}=I^2R=10\times10\times0.5=50\ \text{W}.
$$

At 30 A:

$$
P_\text{loss}=30\times30\times0.5=450\ \text{W}.
$$

Three times the current gives $3\times3=9$ times the loss, and indeed $450\div50=9$.
```

## How to carry the same power with less current

To waste less we have two choices: less resistance or less current. Less resistance means thicker wires, which are heavy and expensive. Less current sounds impossible, since we still want to deliver the same power. But look again at the formula for power:

$$
P=V\times I
$$

The same $P$ can be made from a small $V$ and a large $I$, or from a large $V$ and a small $I$. A power of 12,000 W is 120 V times 100 A. It is also 1,200 V times 10 A.

Try both on a workshop at the end of a long cable. We send 12 kW into the cable, whose two wires together have 0.5 Ω.

*At 120 V.* Dividing both sides of $P=V\times I$ by $V$ gives the current:

$$
I=\frac{P}{V}=\frac{12{,}000\ \text{W}}{120\ \text{V}}=100\ \text{A},\qquad
P_\text{loss}=100\times100\times0.5=5{,}000\ \text{W}
$$

*At 1,200 V.* The same two steps:

$$
I=\frac{12{,}000\ \text{W}}{1{,}200\ \text{V}}=10\ \text{A},\qquad
P_\text{loss}=10\times10\times0.5=50\ \text{W}
$$

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-workshop
    caption: |
      The same cable and the same power sent. With ten times the voltage, the loss falls from 5 kW to 0.05 kW.
  image:
    alt: "Two bars of 12 kilowatts: at 120 volts 7 kilowatts arrive, at 1,200 volts 11.95 kilowatts arrive."
---
from figures import workshop_bars
workshop_bars()
```

Ten times the voltage needs one tenth of the current. One tenth of the current gives $\tfrac{1}{10}\times\tfrac{1}{10}=\tfrac{1}{100}$ of the loss. That is the clever thing.

**Your turn.** The same workshop is supplied at 240 V, which is twice 120 V. Predict the loss first, then calculate it.

```{dropdown} Solution
Prediction: twice the voltage gives half the current, and $\tfrac12\times\tfrac12=\tfrac14$ of the loss. A quarter of 5,000 W is 1,250 W.

Calculation:

$$
I=\frac{12{,}000\ \text{W}}{240\ \text{V}}=50\ \text{A},\qquad
P_\text{loss}=50\times50\times0.5=1{,}250\ \text{W}.
$$

They agree.
```

## A real distance

Return to the 100 km power line of Lesson 1.1. Each wire has 4 Ω, and we use two wires, out and back, so $R=4+4=8$ Ω. Real lines carry their wires in threes, which [Session 3](../session-03.md) explains, but the idea is the same.

We send 345 MW, about a quarter of a very large power plant, at 345 kV, a common voltage for long lines in the United States:

$$
I=\frac{345{,}000{,}000\ \text{W}}{345{,}000\ \text{V}}=1{,}000\ \text{A}
$$

$$
P_\text{loss}=I^2R=1{,}000\times1{,}000\times8=8{,}000{,}000\ \text{W}=8\ \text{MW}
$$

As a share, $8\div345=0.023$, or 2.3%. That is acceptable. Now the same power at one tenth of the voltage, 34.5 kV. The current becomes ten times as large, 10,000 A, and the loss 100 times as large:

$$
8\ \text{MW}\times100=800\ \text{MW}
$$

But we are only sending 345 MW! A line cannot waste more than it is given. The result tells us that the task is impossible: at 34.5 kV, this line cannot take in 345 MW at all. High voltage is not just a way to save a few percent. Without it, large plants could not serve distant cities.

**Your turn.** At night the city needs only half as much, and we send 172.5 MW at 345 kV through the same line. Find the current, the loss, and the share that is lost.

```{dropdown} Solution
$$
I=\frac{P}{V}=\frac{172{,}500{,}000\ \text{W}}{345{,}000\ \text{V}}=500\ \text{A}
$$

$$
P_\text{loss}=I^2R=500\times500\times8=2{,}000{,}000\ \text{W}=2\ \text{MW}
$$

The share is $2\div172.5=0.012$, or 1.2%. Half the current gives a quarter of the loss. Since we also send half as much, the *share* falls by half.
```

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-grid-loss
    caption: |
      The share of 345 MW wasted in the same 100 km line at five voltages used in North America. Each step up saves less than the one before.
  image:
    alt: "Bar chart of loss share: 14.5 percent at 138 kilovolts, falling to 0.5 percent at 765 kilovolts."
---
from figures import grid_loss_bars
grid_loss_bars()
```

Why not go higher still? The figure shows part of the answer: at some point there is little left to save. Meanwhile, higher voltage needs taller towers, longer insulators (the parts that keep the wire from touching the tower electrically) and larger equipment. Engineers choose the voltage where the two costs balance. Across the whole United States, the wires of the grid lose about 5% of the electricity they carry {cite:p}`eialosses`.

## A trap that catches many people

Ohm's law can be written $I=V/R$. Write $V/R$ in the place of $I$ in $P=V\times I$, and you get another correct formula: $P=V\times\dfrac{V}{R}=\dfrac{V\times V}{R}=\dfrac{V^2}{R}$. Someone now argues: "The voltage is squared on top. So a higher voltage gives *more* loss!" For our line they calculate

$$
\frac{V^2}{R}=\frac{345{,}000\times345{,}000}{8}\approx14{,}900{,}000{,}000\ \text{W},
$$

which is almost 15 GW, far more than the plant produces. Where is the mistake?

The formula is right, but the voltage is wrong. The $V$ must be the voltage *used up in the wires*, and not the voltage between them. The wires use up $I\times R=1{,}000\times8=8{,}000$ V. With that number,

$$
\frac{V^2}{R}=\frac{8{,}000\times8{,}000}{8}=8{,}000{,}000\ \text{W}=8\ \text{MW},
$$

and everything agrees again. Before using a voltage in a formula, ask: *between which two points?*

## Compare the voltages with Python

```{code-cell} ipython3
power = 345e6        # watts sent into the line
resistance = 8       # ohms, both wires together

for kilovolts in [138, 230, 345, 500, 765]:
    current = power / (kilovolts * 1000)
    loss = current**2 * resistance
    share = 100 * loss / power
    print(f"{kilovolts} kV: {current:.0f} A, loss {loss / 1e6:.1f} MW, {share:.1f}%")
```

Four things are new:

- `345e6` is a short way to write 345 followed by six zeros, or 345 million.
- `for kilovolts in [...]` repeats the indented lines for each voltage in the list. Multiplying by 1,000 turns kV into V.
- `current**2` is the current squared. Two stars mean "to the power of".
- In `print(f"...")`, the letter `f` lets us put values inside the text, in curly brackets. The ending `:.1f` means "show one digit after the decimal point", and `:.0f` means "show none".

## What you can do now

You can calculate the power that a wire wastes, explain why it depends on the square of the current, and show with numbers why long lines need high voltage.

## Practice

**1.** A cable with 0.2 Ω carries 20 A. How much power is lost?

```{dropdown} Solution
$$
P_\text{loss}=I^2R=20\times20\times0.2=400\times0.2=80\ \text{W}.
$$
```

**2.** The current in a wire falls to half. What happens to the loss?

```{dropdown} Solution
It falls to $\tfrac12\times\tfrac12=\tfrac14$ of its earlier value.
```

**3.** A farm receives its power through a cable with 0.4 Ω in total. We send 4,800 W into it at 240 V. Find the current, the loss, and the share that is lost.

```{dropdown} Solution
$$
I=\frac{P}{V}=\frac{4{,}800\ \text{W}}{240\ \text{V}}=20\ \text{A}
$$

$$
P_\text{loss}=I^2R=20\times20\times0.4=160\ \text{W}
$$

The share is $160\div4{,}800=0.033$, or about 3.3%.
```

**4.** A line is changed from 115 kV to 230 kV, with the same wires and the same power sent. Before the change it lost 6 MW. How much does it lose now, and how much energy is saved in a day?

```{dropdown} Solution
The voltage is $230\div115=2$ times as high, so the current is half and the loss a quarter:

$$
6\ \text{MW}\div4=1.5\ \text{MW}.
$$

The saving is $6-1.5=4.5$ MW. Over a day:

$$
E=P\times t=4.5\ \text{MW}\times24\ \text{h}=108\ \text{MWh}.
$$
```

**5.** We must send 100 MW through a line with a total resistance of 10 Ω and lose no more than 2% of it. What is the lowest voltage that works? Hint: find the largest allowed current first. You will need a square root: $\sqrt{x}$ is the number that gives $x$ when multiplied by itself.

```{dropdown} Solution
The largest allowed loss is 2% of 100 MW:

$$
0.02\times100\ \text{MW}=2\ \text{MW}=2{,}000{,}000\ \text{W}.
$$

Divide both sides of $P_\text{loss}=I^2R$ by $R$:

$$
I^2=\frac{P_\text{loss}}{R}=\frac{2{,}000{,}000}{10}=200{,}000.
$$

The current is the number whose square is 200,000:

$$
I=\sqrt{200{,}000}=447\ \text{A}.
$$

Now the voltage, from $P=V\times I$ divided by $I$:

$$
V=\frac{P}{I}=\frac{100{,}000{,}000\ \text{W}}{447\ \text{A}}\approx224{,}000\ \text{V}=224\ \text{kV}.
$$

A 230 kV line would do.
```

## What comes next

High voltage is good for the journey, but nobody wants 345,000 V in the kitchen. We need a machine that raises the voltage at the start of the line and lowers it at the end, while losing almost nothing. It is called a transformer, and it works only with a voltage that keeps changing direction. That is the subject of [Lesson 1.4](lesson-4.md), which is in preparation.
