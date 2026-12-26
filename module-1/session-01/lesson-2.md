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

# 1.2 Power and energy: W, Wh and the prefixes k, M, G

**Session 1 · Lesson 2 of 8**

Which uses more electricity in a day: boiling a litre of water once, or leaving the internet router switched on? The kettle roars and steams. The router only blinks. Make your guess now, and we will calculate the answer.

## Two different questions

"How fast?" and "how much?" are different questions, and the bathtub in {numref}`fig-tub` shows the difference. A tap that is wide open fills quickly, but if you close it after a moment, there is little water in the tub. A trickle that runs all day can leave more.

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-tub
    caption: |
      The strength of the stream is like power. The water collected in the tub is like energy. A weak stream can collect more than a strong one, if it runs longer.
  image:
    alt: "Two bathtubs: a strong stream for a short time leaves little water, a trickle running all day leaves more."
---
from figures import tap_and_tub
tap_and_tub()
```

**Energy** is the "how much". It is what must be supplied to heat water, lift a weight or light a room. Its symbol is $E$ and its basic unit is the **joule** (J). A joule is small: lifting an apple by one metre takes about 1 J.

**Power** is the "how fast": the energy used each second. Its symbol is $P$ and its unit is the **watt** (W). One watt is one joule per second.

## Power from voltage and current

How does this connect to Lesson 1.1? There we called voltage a push. Now we can say exactly what the push does: a voltage of 1 V gives 1 joule of energy to each coulomb of charge that passes. So voltage counts *joules per coulomb*, and current counts *coulombs per second*. Multiply them, and the coulombs cancel:

$$
\frac{\text{joules}}{\text{coulomb}}\times\frac{\text{coulombs}}{\text{second}}=\frac{\text{joules}}{\text{second}}=\text{watts}
$$

This gives the most used formula in this course {cite:p}`openstax2022`:

$$
P=V\times I
$$

Our kettle runs on 120 V and draws 12.5 A, so

$$
P=120\ \text{V}\times12.5\ \text{A}=1{,}500\ \text{W}.
$$

Every second, the kettle turns 1,500 joules of electrical energy into heat.

**Your turn.** A phone charger takes 0.15 A from a 120 V outlet. What is its power? (Treat it as a simple heater; Session 2 explains why some devices need more care.)

```{dropdown} Solution
$$
P=V\times I=120\ \text{V}\times0.15\ \text{A}=18\ \text{W}.
$$
```

## Energy is power multiplied by time

If a device uses 1,500 joules each second, then in 10 seconds it uses ten times as much. In general, with $t$ for time,

$$
E=P\times t.
$$

How long does the kettle need for one litre of water? One litre has a mass of 1 kg. Warming 1 kg of water by 1 °C takes 4,186 J {cite:p}`openstax2022`. From 20 °C to boiling at 100 °C is a rise of 80 °C, so

$$
E=4{,}186\ \text{J per °C}\times80\ \text{°C}=334{,}880\ \text{J}.
$$

To find the time, divide both sides of $E=P\times t$ by $P$:

$$
t=\frac{E}{P}=\frac{334{,}880\ \text{J}}{1{,}500\ \text{J per second}}=223\ \text{seconds},
$$

which is a little under 4 minutes. A real kettle needs slightly longer, because it also heats itself and the air around it.

**Your turn.** You boil only half a litre, again from 20 °C. How long does the 1,500 W kettle need?

```{dropdown} Solution
Half a litre has a mass of 0.5 kg, so each degree takes half as much energy: $4{,}186\div2=2{,}093$ J.

$$
E=2{,}093\ \text{J per °C}\times80\ \text{°C}=167{,}440\ \text{J}
$$

$$
t=\frac{E}{P}=\frac{167{,}440\ \text{J}}{1{,}500\ \text{J per second}}=112\ \text{seconds}
$$

Half the water needs half the time. Boiling only what you need saves energy.
```

## A more practical unit: the watt-hour

Hundreds of thousands of joules for one litre of water is awkward. Electricity bills use a larger unit. A **watt-hour** (Wh) is the energy used by 1 W running for 1 hour. An hour has 3,600 seconds, so 1 Wh is 1 J per second × 3,600 seconds = 3,600 J.

A **kilowatt-hour** (kWh) is 1,000 watt-hours, or $1{,}000\times3{,}600=3{,}600{,}000$ J. For the kettle:

$$
E=\frac{334{,}880\ \text{J}}{3{,}600{,}000\ \text{J per kWh}}=0.093\ \text{kWh}
$$

Now the router. Assume that it takes 10 W and is never switched off:

$$
E=10\ \text{W}\times24\ \text{h}=240\ \text{Wh}=0.24\ \text{kWh}
$$

The quiet router uses more than twice as much energy as the roaring kettle.

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-areas
    caption: |
      Energy is the area of a rectangle: power is its height and time is its width. The kettle's rectangle is tall but extremely thin, and the router's is low but wide.
  image:
    alt: "Power against time. Left, the kettle as a thin tall bar at 7 o'clock and the router as a flat strip. Right, the router enlarged."
---
from figures import energy_areas
energy_areas()
```

**Your turn.** A 2,000 W heater runs for 3 hours. How much energy does it use, in kWh?

```{dropdown} Solution
$$
E=P\times t=2{,}000\ \text{W}\times3\ \text{h}=6{,}000\ \text{Wh}.
$$

One kWh is 1,000 Wh, so $6{,}000\div1{,}000=6$ kWh.
```

## Prefixes: k, M and G

The "kilo" in kilowatt is a **prefix**: a short word placed before a unit to multiply it. You know it from kilometre and kilogram. Power systems need two more, and each is 1,000 times the one before.

| Prefix | Letter | Multiplies by | Example |
|---|---|---|---|
| kilo | k | 1,000 | 1 kW = 1,000 W |
| mega | M | 1,000,000 | 1 MW = 1,000 kW |
| giga | G | 1,000,000,000 | 1 GW = 1,000 MW |

```{code-cell} ipython3
---
tags: [remove-input]
mystnb:
  figure:
    name: fig-stairs
    caption: |
      Each step up is a factor of 1,000. The drawing cannot show the real sizes: if the first step were 1 mm high, the last would be 1,000 km high.
  image:
    alt: "Four stairs labelled 1 watt, 1 kilowatt, 1 megawatt and 1 gigawatt, each 1,000 times the previous."
---
from figures import prefix_stairs
prefix_stairs()
```

Prefixes work with any unit. 345 kV is 345,000 V, and 1 MWh is 1,000 kWh.

**Your turn.** Write 1,350 MW in GW and in kW.

```{dropdown} Solution
A gigawatt is 1,000 MW, so divide: $1{,}350\div1{,}000=1.35$ GW.

A megawatt is 1,000 kW, so multiply: $1{,}350\times1{,}000=1{,}350{,}000$ kW.
```

## How many homes can a power plant supply?

An average home in the United States uses about 10,500 kWh of electricity per year {cite:p}`eiahomes`. A year has 365 × 24 = 8,760 hours. Since $E=P\times t$, the average power is

$$
P=\frac{E}{t}=\frac{10{,}500\ \text{kWh}}{8{,}760\ \text{h}}\approx1.2\ \text{kW}.
$$

On average, then, a home draws a little less than one kettle does, but day and night.

Now take a large power plant of 1,350 MW, which is 1,350,000 kW:

$$
\frac{1{,}350{,}000\ \text{kW}}{1.2\ \text{kW per home}}\approx1{,}100{,}000\ \text{homes}
$$

The sign ≈, used twice here, means "about equal to". The word *average* matters here. On a hot evening homes draw far more than 1.2 kW, so in those hours the same plant supplies fewer of them.

**Your turn.** A wind farm produces 240 MW on average. How many average homes is that?

```{dropdown} Solution
First use the same prefix for both numbers: $240\times1{,}000=240{,}000$ kW. Then

$$
\frac{240{,}000\ \text{kW}}{1.2\ \text{kW per home}}=200{,}000\ \text{homes}.
$$
```

## "My kettle uses 1.5 kW per hour"

You will hear sentences like this often. The trouble is that a kilowatt already contains "per second": it is 1,000 joules per second. Saying "kW per hour" is like saying that a car drives "100 km per hour per hour".

The two correct sentences are "the kettle's power is 1.5 kW" and "in one hour, it would use 1.5 kWh". When you are unsure, ask which question is being answered. *How fast* is kW. *How much* is kWh.

## A small table with Python

In Lesson 1.1 the program did one calculation. Here it repeats one for several devices. The lamp's 9 W is an assumed value, like the router's 10 W.

```{code-cell} ipython3
devices = [("kettle", 1500, 0.062), ("router", 10, 24), ("LED lamp", 9, 5)]

for name, power, hours in devices:
    energy = power * hours / 1000
    print(name, "uses", round(energy, 3), "kWh")
```

What is new:

- `devices = [...]` stores a **list**. Square brackets hold the list, and each pair of round brackets holds one device: its name, its power in watts, and its hours of use in a day. The kettle's 223 seconds are $223\div3{,}600=0.062$ hours.
- `for name, power, hours in devices:` means "take the devices one at a time, and call the three values `name`, `power` and `hours`". The indented lines below are repeated for each device.
- `energy = power * hours / 1000` is $E=P\times t$. The `*` means "times", and dividing by 1,000 turns Wh into kWh.
- `round(energy, 3)` rounds the number to 3 decimal places.

## What you can do now

You can tell power from energy, calculate both, change between joules, watt-hours and kilowatt-hours, and read the prefixes k, M and G without fear.

## Practice

**1.** A lamp draws 0.5 A from 120 V. What is its power?

```{dropdown} Solution
$$
P=V\times I=120\ \text{V}\times0.5\ \text{A}=60\ \text{W}.
$$
```

**2.** The same 60 W lamp is on for 5 hours. How much energy does it use, in Wh and in kWh?

```{dropdown} Solution
$$
E=P\times t=60\ \text{W}\times5\ \text{h}=300\ \text{Wh}.
$$

Divide by 1,000: 0.3 kWh.
```

**3.** Suppose that electricity costs 0.15 dollars per kWh (an assumed price). What does the router of this lesson cost in one year?

```{dropdown} Solution
In one day it uses 0.24 kWh. In a year:

$$
0.24\ \text{kWh per day}\times365\ \text{days}=87.6\ \text{kWh}.
$$

$$
87.6\ \text{kWh}\times0.15\ \text{dollars per kWh}=13.14\ \text{dollars}.
$$
```

**4.** A 1,350 MW plant runs at full power for one day. How much energy does it produce, in GWh?

```{dropdown} Solution
$$
E=P\times t=1{,}350\ \text{MW}\times24\ \text{h}=32{,}400\ \text{MWh}.
$$

A GWh is 1,000 MWh, so this is $32{,}400\div1{,}000=32.4$ GWh.
```

**5.** A battery stores 13.5 kWh. A home draws 1.2 kW on average, and then someone also switches on a 1.5 kW kettle for 6 minutes. How long would the battery last without the kettle, and how much of its energy does the kettle take?

```{dropdown} Solution
Without the kettle, divide $E=P\times t$ by $P$:

$$
t=\frac{E}{P}=\frac{13.5\ \text{kWh}}{1.2\ \text{kW}}=11.25\ \text{h}.
$$

Six minutes are $6\div60=0.1$ h. The kettle takes

$$
E=1.5\ \text{kW}\times0.1\ \text{h}=0.15\ \text{kWh}.
$$

As a share of the battery, $0.15\div13.5=0.011$, or about 1%. The kettle more than doubles the *power* for a moment, but it hardly touches the *energy*.
```

## What comes next

Wires have resistance, and now we can calculate power. Put the two together and an uncomfortable fact appears: every wire heats up and wastes some of what it carries. [Lesson 1.3](lesson-3.md) shows how much, and how high voltage saves the day.
