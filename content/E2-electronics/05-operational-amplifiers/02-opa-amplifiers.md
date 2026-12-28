---
title: Amplifiers
---

With the two golden rules, the gain of an op-amp circuit takes a few lines to find. Hold the two inputs at the same voltage, let no current into them, and apply Kirchhoff's current law at the inverting input. This section does that for five circuits: the inverting and the non-inverting amplifier, the follower, the summing amplifier and the difference amplifier. It then runs them on one supply of $\qty{5}{V}$ from USB, as the labs of this volume do.

## The inverting amplifier

::: figure fig:opa-inverting {fig=e2-05-inverting width=0.8}
The inverting amplifier. The non-inverting input is grounded, so feedback holds the inverting input at $\qty{0}{V}$, a virtual ground. The input voltage drives the current $v_\mathrm{in}/R_\mathrm{in}$ into that node. The current cannot enter the op-amp, so it goes on through $R_\mathrm{f}$, and the output falls to $-R_\mathrm{f}v_\mathrm{in}/R_\mathrm{in}$. The numbers are those of @ex:opa-minus-ten: $\qty{0.20}{V}$ in gives $\qty{20}{\mu A}$ and $\qty{-2.0}{V}$ out.
:::

In @fig:opa-inverting the non-inverting input is grounded. By the first rule, the inverting input is a virtual ground. So the whole input voltage lies across $R_\mathrm{in}$, and a current $v_\mathrm{in}/R_\mathrm{in}$ flows into the node. By the second rule, none of it enters the op-amp. It flows on through $R_\mathrm{f}$ to the output, whose voltage is therefore $0 - R_\mathrm{f}v_\mathrm{in}/R_\mathrm{in}$. The gain is
$$ G = \frac{v_\mathrm{out}}{v_\mathrm{in}} = -\frac{R_\mathrm{f}}{R_\mathrm{in}} . $$ {#eq:opa-inverting}

::: definition def:opa-inverting (Inverting amplifier)
An **inverting amplifier** is an op-amp with its non-inverting input at the ground. A resistor $R_\mathrm{in}$ joins the input to the inverting input, and a resistor $R_\mathrm{f}$ joins the output back to it. Its gain is $-R_\mathrm{f}/R_\mathrm{in}$, and its input resistance is $R_\mathrm{in}$.
:::

The minus sign means that the output is upside down: a positive input gives a negative output. The gain can be less than 1, which the non-inverting amplifier cannot do. The input resistance is $R_\mathrm{in}$, because the source sees a resistor to a node at zero volts. That sets a limit on the design. A source with a Thévenin resistance $R_\mathrm{Th}$ adds it to $R_\mathrm{in}$, and lowers the gain to $-R_\mathrm{f}/(R_\mathrm{in} + R_\mathrm{Th})$. So $R_\mathrm{in}$ should be large beside the source, and $R_\mathrm{f}$ then larger still. Resistors above a few megaohms bring their own troubles, as leakage across the board and noise. Most inverting amplifiers use values from $\qty{1}{kΩ}$ to $\qty{1}{MΩ}$.

## The non-inverting amplifier and the follower

::: figure fig:opa-noninverting {fig=e2-05-noninverting width=1}
(a) The non-inverting amplifier: the signal goes to the non-inverting input, and the divider of $R_\mathrm{f}$ and $R_\mathrm{g}$ feeds the output back. Its gain is $1 + R_\mathrm{f}/R_\mathrm{g}$. (b) The follower: the output is joined straight to the inverting input, and the gain is 1. In both, the source sees the input of the op-amp, $\qty{1e13}{Ω}$ for the MCP6002.
:::

The circuit of @fig:opa-noninverting (a) is the one of @sec:opa-ideal. The rules give its gain in one line. The inverting input follows the input, $v_- = v_\mathrm{in}$, and the divider makes $v_- = v_\mathrm{out}R_\mathrm{g}/(R_\mathrm{f} + R_\mathrm{g})$. So
$$ G = 1 + \frac{R_\mathrm{f}}{R_\mathrm{g}} , $$ {#eq:opa-noninverting}
which is the limit $1/\beta_\mathrm{f}$ of @eq:opa-loop.

::: definition def:opa-noninverting (Non-inverting amplifier)
A **non-inverting amplifier** is an op-amp with the signal at its non-inverting input. A divider of $R_\mathrm{f}$ and $R_\mathrm{g}$ runs from its output to the ground, and its middle feeds the inverting input. Its gain is $1 + R_\mathrm{f}/R_\mathrm{g}$, at least 1, and the output has the sign of the input.
:::

The non-inverting amplifier takes no current from its source. The MCP6002 gives its input as $\qty{1e13}{Ω}$ in parallel with a few picofarads [@microchip2020mcp6002]. Even a source of $\qty{1}{MΩ}$ loses only a ten-millionth of its voltage. So this amplifier suits a source that cannot give current, as a sensor with a large Thévenin resistance.

Take $R_\mathrm{f} = 0$ and leave out $R_\mathrm{g}$, as in @fig:opa-noninverting (b). The output then equals the input, $G = 1$. This circuit is the follower.

::: definition def:opa-follower (Voltage follower)
A **voltage follower** is an op-amp with its output joined to its inverting input and the signal at its non-inverting input. Its gain is 1. Its input takes almost no current, and its output can give the current of the op-amp, milliamperes for the MCP6002.
:::

What use is a gain of 1? The follower changes the resistance that the next stage sees, not the voltage. By @eq:ckt-meter-reading, a voltmeter of $\qty{10}{MΩ}$ on a source of $\qty{1}{MΩ}$ reads 9 % low. A follower between them takes about $\qty{1}{pA}$ from the source, so the source keeps its voltage to $\qty{1}{\mu V}$. Its output then drives the meter with no loss, since the output resistance of the follower is a small fraction of an ohm. The cost is the offset of the op-amp, up to $\qty{4.5}{mV}$, which now adds to the reading.

::: figure fig:opa-buffer {fig=e2-05-buffer width=1}
A reference at half the supply. (a) Two resistors of $\qty{100}{kΩ}$ divide $\qty{5.0}{V}$. With no load the middle is at $\qty{2.50}{V}$. The divider has a Thévenin resistance of $\qty{50}{kΩ}$, so a load of $\qty{10}{kΩ}$ pulls it down to $\qty{0.42}{V}$. (b) A follower between the divider and the load. The divider sees no current and stays at $\qty{2.50}{V}$, and the output of the op-amp gives the $\qty{0.25}{mA}$ of the load.
:::

@fig:opa-buffer shows the same idea with a divider. Two resistors of $\qty{100}{kΩ}$ make $\qty{2.50}{V}$ from $\qty{5.0}{V}$, with a Thévenin resistance of $\qty{50}{kΩ}$. A load of $\qty{10}{kΩ}$ pulls the middle down to $\qty{2.5}{V} \times \qty{10}{kΩ}/\qty{60}{kΩ} = \qty{0.42}{V}$. With a follower in between, the divider stays at $\qty{2.50}{V}$, and the op-amp gives the load its current from the supply. Large resistors in the divider waste little current, $\qty{25}{\mu A}$ here, and the follower makes up for their large resistance.

## One supply of 5 V

The circuits so far had a ground between the supplies, so the output could go both above and below it. Many op-amp circuits run on two supplies, as $\qty{+5}{V}$ and $\qty{-5}{V}$. The labs of this volume have one supply, the $\qty{5}{V}$ of a USB port, and the MCP6002 is made for that. Its output reaches from $\qty{0.025}{V}$ to $\qty{4.975}{V}$, and its inputs work from $\qty{-0.3}{V}$ to $\qty{5.3}{V}$. A sine from a sound card, though, swings above and below the ground.

The usual answer is a new zero. A reference $V_\mathrm{ref}$ at half the supply, $\qty{2.5}{V}$, takes the place of the ground in every circuit of the section. Each signal is then counted from $V_\mathrm{ref}$, and the output can swing $\qty{2.475}{V}$ each way. Two capacitors let the signal in and out, so that the source and the load do not see the $\qty{2.5}{V}$. These are the coupling capacitors of Chapter 4.

::: figure fig:opa-single-supply {fig=e2-05-single-supply width=1}
The inverting amplifier of @ex:opa-minus-ten on the $\qty{5.0}{V}$ of USB. Two resistors of $\qty{100}{kΩ}$ make the reference $V_\mathrm{ref} = \qty{2.5}{V}$, and $\qty{10}{\mu F}$ across the lower one keeps the noise of the supply out of it. The non-inverting input sits at $V_\mathrm{ref}$, so feedback holds the inverting input there too. A capacitor of $\qty{10}{\mu F}$ couples the source in through $R_\mathrm{in} = \qty{10}{kΩ}$. It is usually electrolytic, with its plus side towards the op-amp, which holds that side at $\qty{2.5}{V}$; the source sits at $\qty{0}{V}$ on average. The resistor $R_\mathrm{f} = \qty{100}{kΩ}$ sets the gain to $-10$. A capacitor of $\qty{0.1}{\mu F}$ at the supply pin follows the data sheet [@microchip2020mcp6002].
:::

@fig:opa-single-supply shows the inverting amplifier built this way. The non-inverting input takes no current, so the divider can feed it straight, without a follower. The capacitor across the lower resistor makes a low-pass with the $\qty{50}{kΩ}$ of the divider. Its corner is $1/(2\pi \times \qty{50}{kΩ} \times \qty{10}{\mu F}) = \qty{0.32}{Hz}$, so the ripple of the supply hardly reaches the reference. Where the reference must also feed a load, the other half of the chip makes it stiff as in @fig:opa-buffer (b).

::: example ex:opa-minus-ten (An inverting amplifier of gain $-10$)
*Problem.* The line output of a sound card gives a sine of $\qty{0.20}{V}$ in amplitude. Amplify it ten times with the circuit of @fig:opa-single-supply, with an input resistance of $\qty{10}{kΩ}$. Find the output, the current in the resistors, and the largest input before the output clips. Find the lowest frequency that passes the input capacitor with little loss.

*Solution.* $R_\mathrm{in} = \qty{10}{kΩ}$ sets the input resistance, and @eq:opa-inverting with $G = -10$ needs $R_\mathrm{f} = \qty{100}{kΩ}$. The output is $V_\mathrm{ref}$ minus ten times the input: $\qty{2.5}{V} \mp \qty{2.0}{V}$, from $\qty{0.5}{V}$ to $\qty{4.5}{V}$. The peak current is $\qty{0.20}{V}/\qty{10}{kΩ} = \qty{20}{\mu A}$ in both resistors. The output can move $\qty{2.475}{V}$ from $V_\mathrm{ref}$, so the input may reach $\qty{0.2475}{V}$ in amplitude. The input capacitor and $R_\mathrm{in}$ form a high-pass. Its corner is $1/(2\pi \times \qty{10}{kΩ} \times \qty{10}{\mu F}) = \qty{1.6}{Hz}$, well below the sounds of interest.

*Check.* A sound card at full volume can give about $\qty{1}{V}$, four times too much. Start with the volume low. With resistors of 1 %, the gain lies between $-9.8$ and $-10.2$.
:::

::: figure fig:opa-inverting-wave {fig=e2-05-inverting-wave width=1}
The output of the amplifier of @fig:opa-single-supply over two periods of $\qty{1}{kHz}$, measured from the ground. (a) An input of $\qty{0.20}{V}$ in amplitude: the output is upside down, ten times as large, and centred on $V_\mathrm{ref} = \qty{2.5}{V}$. (b) An input of $\qty{0.30}{V}$ asks for $\qty{3.0}{V}$. The output stops $\qty{25}{mV}$ from each supply, and the tops of the sine are cut flat.
:::

@fig:opa-inverting-wave shows both cases. In (b) the amplifier is asked for more than the supply holds. While the output is stuck at a supply, the loop is broken, and the golden rules fail. The inverting input then leaves $V_\mathrm{ref}$ and follows part of the input. A flat top on a sine is the sign of a stage asked for more than its supply.

## The summing amplifier

::: figure fig:opa-summing {fig=e2-05-summing width=0.8}
The summing amplifier. Each input drives its own current into the virtual ground, $v_1/R_1$ and $v_2/R_2$, and their sum flows through $R_\mathrm{f}$. The output is $-R_\mathrm{f}(v_1/R_1 + v_2/R_2)$. Since the node stays at zero, one input does not reach the other.
:::

Add a second input resistor to the inverting amplifier, as in @fig:opa-summing. Each input drives its own current into the virtual ground. The node stays at zero volts, so each current depends on its own input only. The sum flows through $R_\mathrm{f}$, and the output is
$$ v_\mathrm{out} = -R_\mathrm{f}\left(\frac{v_1}{R_1} + \frac{v_2}{R_2}\right) . $$ {#eq:opa-summing}
With equal resistors, the output is the sum of the inputs, upside down. With different ones, each input has its own weight.

This is the circuit of a mixing desk. Take a microphone stage that gives $\qty{0.10}{V}$ and a phone that gives $\qty{1.0}{V}$, and mix them at equal loudness into $\qty{1.0}{V}$ each. $R_\mathrm{f} = \qty{10}{kΩ}$ with $R_1 = \qty{1.0}{kΩ}$ gives the microphone a gain of $-10$, and $R_2 = \qty{10}{kΩ}$ gives the phone $-1$. Turning one input down does not change the other, because the node between them does not move. Two sources joined through two resistors to one point, with no op-amp, would load each other.

## The difference amplifier

::: figure fig:opa-difference {fig=e2-05-difference width=0.8}
The difference amplifier. $v_1$ drives the inverting input through $R_1$, with $R_2$ for feedback; $v_2$ reaches the non-inverting input through a divider of $R_1$ and $R_2$. With the two pairs equal, the output is $(R_2/R_1)(v_2 - v_1)$, and a voltage common to both inputs gives nothing.
:::

Sometimes the signal is the difference of two voltages, neither of them at the ground. The bridge of @eq:ckt-bridge is an example. Its two middle points sit near half the supply, and the signal is their small difference. The circuit of @fig:opa-difference takes the difference. The divider gives the non-inverting input $v_+ = v_2R_2/(R_1 + R_2)$, and the first rule puts the inverting input there too. The current from $v_1$ through $R_1$ goes on through $R_2$. Solving for the output gives
$$ v_\mathrm{out} = \frac{R_2}{R_1}\,(v_2 - v_1) . $$ {#eq:opa-difference}
A voltage common to both inputs cancels. The two inputs load their sources differently, though. $v_2$ always sees $R_1 + R_2$. With $v_2$ at the ground, $v_1$ sees only $R_1$, since the inverting input is then a virtual ground.

The cancelling depends on the match of the two pairs. Suppose all four resistors are $\qty{10}{kΩ}$ with a tolerance of 1 %. In the worst case, a voltage common to both inputs then reaches the output multiplied by 0.02. The bridge has $\qty{2.5}{V}$ on both inputs, so up to $\qty{50}{mV}$ of error appears at the output. A signal of a few millivolts would be lost in it. For such signals, matched resistors on one chip are sold, and three op-amps can be combined into an instrumentation amplifier [@horowitz2015, Chapter 5].

::: check chk:opa-amplifiers
1. Design an inverting amplifier of gain $-4.7$ with an input resistance of $\qty{22}{kΩ}$. What is the gain from a source of $\qty{2.2}{kΩ}$?
2. A non-inverting amplifier has $R_\mathrm{f} = \qty{39}{kΩ}$ and $R_\mathrm{g} = \qty{10}{kΩ}$. Find its gain and the largest input amplitude about $V_\mathrm{ref}$ on $\qty{5.0}{V}$.
3. Three inputs of $\qty{30}{kΩ}$ feed a summing amplifier with $R_\mathrm{f} = \qty{10}{kΩ}$. What does it compute?
4. In @fig:opa-difference, $R_1 = \qty{10}{kΩ}$ and $R_2 = \qty{100}{kΩ}$. Find the output for $v_1 = \qty{2.50}{V}$ and $v_2 = \qty{2.51}{V}$, with $V_\mathrm{ref}$ in place of the ground.
:::
