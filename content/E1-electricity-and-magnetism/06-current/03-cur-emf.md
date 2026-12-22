---
title: Electromotive force and power
---

On a slide in a playground gravity takes a child down, but she must climb the ladder to go again. The charge in a circuit is like her. The electric field pushes it from the high potential to the low potential, and the collisions of the last section take its energy. Round a closed circuit, the electric field of charges at rest does no work (@eq:pot-loop). So this field by itself cannot keep a current going round a loop: the charge would run down to the low potential and stop. Something in the circuit must lift the charge back up. This section names that thing, shows why the voltage of a real battery falls when it gives a current, and finds where the energy goes.

## The electromotive force

Chapter 4 showed that the "1.5 V" on a cell is an energy per charge: chemical reactions in the cell push each coulomb from the negative terminal to the positive terminal and give it $\qty{1.5}{J}$. The force of the reactions on the charge is not an electric force of charges at rest, so its work round a loop need not be zero. Other sources do the same with other forces. In a solar cell the energy comes from light, in a thermocouple from heat, and in a generator from the magnetic force on the moving charges of a wire (Chapter 10).

::: definition def:cur-emf (Electromotive force)
A source moves the charge $q$ through itself from its negative terminal to its positive terminal, and its non-electric forces do the work $W_\mathrm{ne}$ on the charge. The **electromotive force** of the source, or its emf, is this work per charge,
$$ \mathcal{E} = \frac{W_\mathrm{ne}}{q} . $$ {#eq:cur-emf}
Its unit is the volt, the same as the unit of potential.
:::

The name is old, and it is not a good name: the emf is an energy per charge, not a force. It is the "push" of the source in the language of the nineteenth century. A dry cell of zinc and manganese dioxide has $\mathcal{E} = \qty{1.5}{V}$ to $\qty{1.6}{V}$ when it is new, a lithium-ion cell about $\qty{3.7}{V}$, a silicon solar cell in sunlight about $\qty{0.6}{V}$, and Ohm's thermocouple of the last section about $\qty{0.007}{V}$.

When no current flows, the charges in the cell are in equilibrium. The non-electric force on each charge is then balanced by the electric force of the charges on the two terminals. So the potential difference between the open terminals equals the emf. A good voltmeter, which takes almost no current, reads $\mathcal{E}$ on an open cell.

## Internal resistance

Now join a resistor $R$ between the terminals. A current $I$ flows through the resistor and also through the cell itself, through its chemicals and its metal parts. These parts have a resistance too. We call it the **internal resistance** $r$ of the source. A simple model of a real source is an ideal emf $\mathcal{E}$ in series with a resistor $r$, both inside one box, as in @fig:cur-battery-model.

::: figure fig:cur-battery-model {fig=e1-06-battery-model width=1 interactive=battery-load}
(a) The model of a real battery: an ideal emf $\mathcal{E}$ and an internal resistance $r$ inside the dashed box, with the terminals $a$ and $b$, joined to a load $R$. (b) The potential round the loop, from $b$ back to $b$, for $\mathcal{E} = \qty{1.5}{V}$, $r = \qty{0.5}{Ω}$ and $R = \qty{2.5}{Ω}$. The emf lifts the potential by $\mathcal{E}$, the internal resistance takes $Ir$ away, and the load takes the rest, $IR$. A moving version lets you change $R$ and $r$.
:::

::: derivation der:cur-loop (The current of a battery and a load)
Walk once round the circuit of @fig:cur-battery-model, from $b$ through the source to $a$, and back through the load to $b$. The non-electric force of the source does the work $\mathcal{E}$ on each unit of charge that goes round. The electric force of the charges on the wires and terminals does no net work round the loop, by @eq:pot-loop. In a steady current the kinetic energy of the charge does not change from one turn to the next. So the work $\mathcal{E}$ per unit charge must all go to the two resistances, where the collisions take $Ir$ and $IR$. Hence
$$ \mathcal{E} = Ir + IR , \qquad I = \frac{\mathcal{E}}{R + r} . $$ {#eq:cur-loop-current}
The potential difference between the terminals, the **terminal voltage**, is the drop across the load:
$$ V = IR = \mathcal{E} - Ir . $$ {#eq:cur-terminal}
:::

The terminal voltage is the emf less the drop in the source. It equals the emf only when $I = 0$. When the current grows, the terminal voltage falls in a straight line, as in @fig:cur-terminal-voltage. If you join the terminals with a thick wire, $R \approx 0$, the current is the largest it can be, $I = \mathcal{E}/r$, and the terminal voltage is about zero. All the energy of the source then goes into heat inside it.

::: figure fig:cur-terminal-voltage {fig=e1-06-terminal-voltage width=1}
The terminal voltage $V = \mathcal{E} - Ir$ of the battery of @fig:cur-battery-model, against its current (solid line). It starts at $\mathcal{E}$ for no current and reaches zero at the largest current $\mathcal{E}/r = \qty{3}{A}$. The dashed line is the load, $V = IR$ with $R = \qty{2.5}{Ω}$. The circuit works where the two lines cross.
:::

::: example ex:cur-battery-load (A battery and a lamp)
A battery has $\mathcal{E} = \qty{1.5}{V}$ and $r = \qty{0.5}{Ω}$. A small lamp of $R = \qty{2.5}{Ω}$ is joined to it. Find (a) the current, (b) the terminal voltage, (c) the current and the terminal voltage when a second battery is used whose internal resistance has grown to $\qty{2.5}{Ω}$ with age.

(a) By @eq:cur-loop-current, $I = \qty{1.5}{V}/(\qty{2.5}{Ω} + \qty{0.5}{Ω}) = \qty{0.50}{A}$.

(b) By @eq:cur-terminal, $V = \qty{1.5}{V} - \qty{0.50}{A} \times \qty{0.5}{Ω} = \qty{1.25}{V}$. This is also $IR = \qty{0.50}{A} \times \qty{2.5}{Ω}$, as it must be. A voltmeter across the open battery reads $\qty{1.5}{V}$, and across the battery with the lamp it reads $\qty{1.25}{V}$.

(c) Now $I = \qty{1.5}{V}/(\qty{2.5}{Ω} + \qty{2.5}{Ω}) = \qty{0.30}{A}$, and $V = IR = \qty{0.30}{A} \times \qty{2.5}{Ω} = \qty{0.75}{V}$. The emf of the old battery is still almost $\qty{1.5}{V}$, so a voltmeter on the open battery says that it is good. But with the lamp it gives only half its emf, and the lamp is dim. To test a battery, measure its voltage while it gives a current.
:::

## Electric power

A current carries energy from the source to the load. How fast?

::: derivation der:cur-power (The power of a current)
In the time $\mathrm{d}t$ the charge $\mathrm{d}q = I\,\mathrm{d}t$ goes through a part of a circuit, from the potential $V_a$ to the lower potential $V_b$. The electric force does the work $\mathrm{d}q\,(V_a - V_b)$ on it (Chapter 4). With $V = V_a - V_b$, the power that the part takes from the current is
$$ P = \frac{\mathrm{d}q\,V}{\mathrm{d}t} = IV . $$ {#eq:cur-power}
For a resistor, $V = IR$, so
$$ P = I^2 R = \frac{V^2}{R} . $$ {#eq:cur-joule}
:::

@eq:cur-power holds for any part: a resistor, a motor, a cell that is charged. @eq:cur-joule holds for a resistor only. In a resistor the work of the field does not stay as kinetic energy of the electrons. In the Drude model the electrons give it to the ions at each collision, the ions vibrate more, and the metal gets warm. This heat is **Joule heating**, after James Prescott Joule, who found in 1841 that it grows as the square of the current [@joule1841]. It warms a kettle and a toaster, it makes a lamp filament glow, and it is the loss in every wire of a power line.

::: example ex:cur-kettle (An electric kettle)
A kettle takes $\qty{2.0}{kW}$ from the mains at $\qty{230}{V}$. Find (a) its current, (b) the resistance of its element, (c) the time to heat $\qty{1.0}{kg}$ of water from $\qty{20}{°C}$ to $\qty{100}{°C}$, if all the heat goes into the water. Water needs $\qty{4.18e3}{J}$ for each kilogram and each kelvin.

(a) By @eq:cur-power, $I = P/V = \qty{2.0e3}{W}/\qty{230}{V} = \qty{8.7}{A}$.

(b) By @eq:cur-joule, $R = V^2/P = (\qty{230}{V})^2/\qty{2.0e3}{W} = \qty{26}{Ω}$.

(c) The water needs $\qty{1.0}{kg} \times \qty{4.18e3}{J/(kg K)} \times \qty{80}{K} = \qty{3.3e5}{J}$. At $\qty{2.0e3}{W}$ this takes $t = \qty{3.3e5}{J}/\qty{2.0e3}{W} = \qty{170}{s}$, about 3 minutes. A real kettle takes a little longer, because some heat warms the kettle and the air.

The voltage of the mains changes its sign 100 times each second, and $\qty{230}{V}$ is a mean value of a special kind. Chapter 11 shows that @eq:cur-joule holds with this value, so the numbers here are correct.
:::

## Power in a circuit with a source

Multiply @eq:cur-loop-current by $I$:
$$ \mathcal{E} I = I^2 r + I^2 R . $$ {#eq:cur-power-balance}
The source gives the power $\mathcal{E}I$. The part $I^2 r$ heats the source, and the part $I^2 R$ goes to the load. A battery that gives a large current gets warm. Which load takes the most power from a given source?

::: derivation der:cur-max-power (The load that takes the most power)
With @eq:cur-loop-current, the power in the load is
$$ P = I^2 R = \frac{\mathcal{E}^2 R}{(R + r)^2} . $$ {#eq:cur-load-power}
It is zero for $R = 0$, where the voltage is zero, and it goes to zero as $R$ becomes large, where the current is zero. Between these it has a largest value. The derivative is
$$ \frac{\mathrm{d}P}{\mathrm{d}R} = \mathcal{E}^2\,\frac{(R + r)^2 - 2R(R + r)}{(R + r)^4} = \mathcal{E}^2\,\frac{r - R}{(R + r)^3} , $$
which is zero for $R = r$, positive for $R < r$ and negative for $R > r$. So the load takes the most power when its resistance equals the internal resistance, and this power is
$$ P_\mathrm{max} = \frac{\mathcal{E}^2}{4r} . $$ {#eq:cur-max-power}
The efficiency, the part of the power of the source that reaches the load, is
$$ \eta = \frac{I^2 R}{\mathcal{E} I} = \frac{R}{R + r} , $$ {#eq:cur-efficiency}
which is only 50 % at $R = r$. @fig:cur-power-transfer shows the power and the efficiency for the battery of the example.
:::

::: figure fig:cur-power-transfer {fig=e1-06-power-transfer width=1}
The battery of @fig:cur-battery-model with a load $R$ of any value. (a) The power in the load, @eq:cur-load-power, has its largest value $\mathcal{E}^2/4r = \qty{1.125}{W}$ at $R = r = \qty{0.5}{Ω}$. (b) The efficiency $R/(R + r)$ is 50 % there, and it grows towards 1 as $R$ grows. The load of $\qty{2.5}{Ω}$ takes $\qty{0.625}{W}$ with an efficiency of 83 %.
:::

So there are two different aims. A power station and a battery in a phone must waste little, so they work with $R \gg r$ and a high efficiency, far from the largest power. A large power station has an internal resistance much less than the resistance of the cities that it feeds; at $R = r$ it would heat itself as much as the cities. But a weak source, such as the antenna of a radio or a small solar cell, gives so little power that the aim is to get as much of it as possible. There the load is made to match the source, $R = r$, and half the power is lost.

## Lab: the internal resistance of a cell

::: lab lab:cur-cell-resistance (The internal resistance of a cell) {kind=home kit=maker}
*Goal.* Measure the emf and the internal resistance of an AA cell, and see how the internal resistance changes with the age of the cell.

*Kit.* A new AA alkaline cell and an old one, each in a holder with wires. The multimeter of the maker kit. Three resistors of about $\qty{10}{Ω}$, $\qty{4.7}{Ω}$ and $\qty{2.2}{Ω}$ that can take at least $\qty{1}{W}$ each; a small resistor of $\qty{0.25}{W}$ gets too hot. A push switch, or a wire that you touch to a terminal by hand. There is no version of this lab for the phone kit, because a phone cannot measure a voltage. The sample record below can take its place.

*Set-up.* @fig:cur-cell-lab shows the circuit.

1. Set the multimeter to its Ω range. Touch its two probes together and note the reading, the resistance of the probes. Then measure each resistor, and subtract the reading of the probes.
2. Set the multimeter to DC volts, on the range of $\qty{2}{V}$ if it has one. Join it to the two terminals of the holder, and leave it there.
3. Join one resistor in series with the switch, between the same two terminals.

::: figure fig:cur-cell-lab {fig=e1-06-cell-lab width=1}
The circuit of the lab. The voltmeter stays across the cell. A switch joins the resistor $R$ to the cell for a few seconds. With the switch open the meter reads the emf $\mathcal{E}$, and with it closed it reads the terminal voltage $V$.
:::

*Method.*

1. With the switch open, read the voltage. This is $\mathcal{E}$.
2. Close the switch, wait about 2 seconds, read the voltage $V$, and open the switch.
3. Wait 30 seconds, so that the cell recovers. Read $\mathcal{E}$ again, and do the next resistor.
4. Do the three resistors with the new cell, then with the old cell.

*Analysis.*

1. For each resistor, the current is $I = V/R$.
2. From @eq:cur-terminal, $\mathcal{E} - V = Ir = Vr/R$, so $r = (\mathcal{E}/V - 1)R$. Compute $r$ for each resistor.
3. Plot $V$ against $I$, with the open reading as the point at $I = 0$. Fit a straight line. Its intercept is $\mathcal{E}$ and its slope is $-r$.
4. The multimeter reads to $\qty{1}{mV}$, so $\mathcal{E} - V$ has an uncertainty of about $\qty{1.4}{mV}$. Find the uncertainty that this gives in $r$ for each resistor. Which resistor gives the best value?

*A sample record.* The table gives a record for a new cell with $\mathcal{E} = \qty{1.582}{V}$. The record is computed from the model of @fig:cur-battery-model with $r = \qty{0.16}{Ω}$, and each voltage is then rounded to the nearest millivolt with a random error of about $\qty{1}{mV}$.

| $R$ (Ω) | $V$ (V) | $I$ (A) | $r = (\mathcal{E}/V - 1)R$ (Ω) |
| --- | --- | --- | --- |
| 10.0 | 1.557 | 0.156 | $0.161 \pm 0.009$ |
| 4.7 | 1.531 | 0.326 | $0.157 \pm 0.004$ |
| 2.2 | 1.474 | 0.670 | $0.161 \pm 0.002$ |

The three values agree within their uncertainties, and the smallest resistor gives the best value, because it gives the largest drop $\mathcal{E} - V$. A straight line through the four points gives $\mathcal{E} = \qty{1.582}{V}$ and $r = \qty{0.161}{Ω}$. The resistance of the holder and of its springs is part of this $r$. A cell with $r = \qty{0.16}{Ω}$ can give $\mathcal{E}/r = \qty{10}{A}$ into a short circuit.

*Your record.* Make the table for your new cell and for your old cell. Most old cells still read almost $\qty{1.5}{V}$ when open, but their internal resistance is several times larger. Does the reading with the switch closed fall slowly while you wait? Then the cell is not a fixed $\mathcal{E}$ and $r$: the chemicals near the terminals change while the current flows, and they recover when it stops.

::: safety
Close the switch for a few seconds only. Never join the terminals of a cell with a bare wire: an AA cell gives about $\qty{10}{A}$, the wire gets hot enough to burn a finger, and the cell can leak. Do not use a lithium-ion cell or a phone battery for this lab. They give much larger currents and can catch fire. Do not open a cell.
:::
:::

::: check chk:cur-emf
1. A cell reads $\qty{1.60}{V}$ when open and $\qty{1.40}{V}$ when it gives $\qty{0.50}{A}$. What is its internal resistance?
2. A lamp takes $\qty{60}{W}$ at $\qty{230}{V}$. What is its resistance when it is hot? Does it take more or less than $\qty{60}{W}$ at $\qty{115}{V}$, if its resistance stays the same?
3. A source has $\mathcal{E} = \qty{12}{V}$ and $r = \qty{2.0}{Ω}$. Which load takes the most power from it, and how much power is that?
:::
