---
title: A very large gain
---

An operational amplifier, or op-amp, has a gain so large that it is not even known well. This section starts from that gain and finds where the output is not stuck at a supply. It shows that feedback makes the size of the gain almost irrelevant. From that come two rules that make the design of op-amp circuits a matter of a few lines. The numbers are those of the MCP6002 [@microchip2020mcp6002].

## The open-loop gain

::: figure fig:opa-model {fig=e2-05-model width=0.9}
(a) The symbol of an op-amp. The inverting input carries a minus sign and the non-inverting input a plus sign; the output leaves at the tip. The supply pins, here $\qty{5.0}{V}$ and the ground, are often left out of drawings. (b) Its model: no current flows into the inputs, and the output is a source of $A_0(v_+ - v_-)$, held between the two supplies.
:::

An op-amp has two inputs, one output and two supply pins, as in @fig:opa-model. The input marked $+$ is the *non-inverting* input, and the one marked $-$ the *inverting* input. Their voltages are $v_+$ and $v_-$, measured from the ground, as is the output $v_\mathrm{out}$. The op-amp amplifies the difference of its inputs:
$$ v_\mathrm{out} = A_0\,(v_+ - v_-) , $$ {#eq:opa-open}
where $A_0$ is the *open-loop gain*, the gain with nothing connected around the chip. The output cannot leave the range of the supplies. The MCP6002 on $\qty{5.0}{V}$ reaches to within $\qty{25}{mV}$ of each supply with a load of $\qty{10}{kΩ}$, so from $\qty{0.025}{V}$ to $\qty{4.975}{V}$.

::: definition def:opa-op-amp (Operational amplifier)
An **operational amplifier** is an amplifier with two inputs and one output. Its output is the difference of the input voltages times a huge gain $A_0$, within the range of its supplies. Its inputs take almost no current.
:::

How large is $A_0$? The data sheet of the MCP6002 gives 112 dB as the typical value, which is $10^{112/20} = 398\,000$. It promises at least 88 dB, or $25\,100$. So two chips from the same reel can differ by a factor of 16. The gain also changes with the temperature, and later in the chapter it falls with the frequency.

::: figure fig:opa-open-loop {fig=e2-05-open-loop width=0.9}
The output of an MCP6002 on $\qty{5.0}{V}$ against the difference of its inputs, with no feedback. The steep line is the typical chip, $A_0 = 398\,000$: the output crosses from one supply to the other in $\qty{12}{\mu V}$. The less steep line is a chip with the least gain of the data sheet, $25\,100$, which needs $\qty{0.20}{mV}$. Both are drawn through the middle of the supply at zero difference, as for a chip with no offset. A real chip has an offset of up to $\qty{4.5}{mV}$, far off the axis, so its line may cross anywhere in that range [@microchip2020mcp6002].
:::

@fig:opa-open-loop plots @eq:opa-open with the limits of the supply. To take the output across its whole range of $\qty{4.95}{V}$, the typical chip needs a difference of $\qty{4.95}{V}/398\,000 = \qty{12}{\mu V}$ at its inputs. Outside this narrow window, the output sits at one supply or the other. The window is far narrower than any error of the chip. The data sheet allows the inputs an offset voltage of up to $\qty{4.5}{mV}$. That is a difference that the chip adds to its inputs by itself, 360 times the width of the window. So you cannot even say where the window lies, within a few millivolts.

An op-amp with nothing around it is therefore not a useful amplifier. Its output jumps from one supply to the other as the difference of the inputs changes sign. That makes it a comparator, a part that says which of two voltages is larger, and Chapter 6 uses it as one. To amplify, the circuit must hold the inputs inside the window, and keep them there while the input signal changes.

## Feedback

::: figure fig:opa-loop {fig=e2-05-loop width=1}
(a) The non-inverting amplifier of @fig:opa-predict. The divider of $R_\mathrm{f}$ and $R_\mathrm{g}$ feeds the fraction $\beta_\mathrm{f} = R_\mathrm{g}/(R_\mathrm{f} + R_\mathrm{g})$ of the output back to the inverting input. (b) The same circuit as a loop. The op-amp amplifies the difference of the input and the fed-back voltage by $A_0$. The divider takes the fraction $\beta_\mathrm{f}$ of the output back round.
:::

@fig:opa-loop (a) joins the output to the inverting input through a divider. The input signal goes to the non-inverting input. The divider gives the inverting input a fixed fraction of the output,
$$ v_- = \beta_\mathrm{f}\,v_\mathrm{out} , \qquad \beta_\mathrm{f} = \frac{R_\mathrm{g}}{R_\mathrm{f} + R_\mathrm{g}} , $$ {#eq:opa-beta}
since the input takes no current. $\beta_\mathrm{f}$ is the feedback fraction, a number between 0 and 1.

::: derivation der:opa-loop (The gain of an op-amp with feedback) {lean="none: physics3-lean does not state the gain of a loop with feedback yet; it is asked for, with its limit as the open-loop gain grows"}
Put $v_+ = v_\mathrm{in}$ and $v_- = \beta_\mathrm{f}v_\mathrm{out}$ into @eq:opa-open: $v_\mathrm{out} = A_0(v_\mathrm{in} - \beta_\mathrm{f}v_\mathrm{out})$. Collect $v_\mathrm{out}$ on the left. The closed-loop gain is
$$ G = \frac{v_\mathrm{out}}{v_\mathrm{in}} = \frac{A_0}{1 + A_0\beta_\mathrm{f}} = \frac{1}{\beta_\mathrm{f}}\cdot\frac{1}{1 + 1/(A_0\beta_\mathrm{f})} . $$ {#eq:opa-loop}
When $A_0\beta_\mathrm{f}$ is large, the last factor is close to 1, and $G \to 1/\beta_\mathrm{f}$ as $A_0 \to \infty$. The relative error of the gain is about $1/(A_0\beta_\mathrm{f})$.
:::

The result says that the gain is set by the divider, not by the chip. The product $A_0\beta_\mathrm{f}$ is the gain round the whole loop, and Chapter 6 calls it the loop gain. When it is large, the closed-loop gain is $1/\beta_\mathrm{f}$, a ratio of two resistors. The open-loop gain enters only through the small correction $1/(A_0\beta_\mathrm{f})$.

Why does the output settle? Suppose the output is too high. Then the divider raises $v_-$ above $v_+$, the difference turns negative, and the output falls. If it is too low, the same argument raises it. The output comes to rest only where $v_-$ almost equals $v_+$. A thermostat works the same way: it turns the heater on below the set temperature and off above it. This is negative feedback, because the fed-back voltage goes to the inverting input and opposes the change. The same divider on the non-inverting input would push the output further the way it went, to a supply.

::: example ex:opa-sixteen (Sixteen times less gain)
*Problem.* The amplifier of @fig:opa-predict has $R_\mathrm{f} = \qty{100}{kΩ}$ and $R_\mathrm{g} = \qty{10}{kΩ}$, with $\qty{0.20}{V}$ at its input. Find the output with the typical MCP6002 and with a chip of the least open-loop gain. Find the difference of the inputs in each case. How much can the offset of the chip move the output?

*Solution.* The divider gives $\beta_\mathrm{f} = \qty{10}{kΩ}/\qty{110}{kΩ} = 1/11$. For the typical chip, $A_0\beta_\mathrm{f} = 398\,000/11 = 36\,200$. By @eq:opa-loop, $G = 11/(1 + 1/36\,200) = 10.9997$, and the output is $\qty{2.19994}{V}$. For the chip with the least gain, $A_0\beta_\mathrm{f} = 25\,100/11 = 2280$, and $G = 11/(1 + 1/2280) = 10.9952$. Its output is $\qty{2.1990}{V}$. A factor of 16 in $A_0$ changes the output by $\qty{0.9}{mV}$, or 0.04 %. The difference of the inputs is $v_\mathrm{out}/A_0$: $\qty{5.5}{\mu V}$ for the typical chip and $\qty{88}{\mu V}$ for the other. These numbers compare the gains only. The offset of up to $\qty{4.5}{mV}$ acts like a small source in series with the input. The gain of 11 makes it up to $11 \times \qty{4.5}{mV} = \qty{50}{mV}$ at the output. It is the same for every input, so it shifts the output and does not change the gain.

*Check.* A voltmeter that shows $\qty{2.20}{V}$ with two decimals cannot tell the two gains apart, since $\qty{0.9}{mV}$ is below its last digit. It can tell the two offsets apart, which may move the output by up to $\qty{50}{mV}$. Read the output at two known inputs, such as $\qty{0.10}{V}$ and $\qty{0.30}{V}$. The slope of the line is the gain, and the offset hides in its intercept. The resistors matter far more than the gain of the chip. Two resistors of 1 % can change $1 + R_\mathrm{f}/R_\mathrm{g}$ by up to 1.8 %, forty times more.
:::

::: figure fig:opa-gain-vs-a {fig=e2-05-gain-vs-a width=0.9 interactive=opa-golden-rules}
The closed-loop gain of the amplifier of @fig:opa-loop, with $\beta_\mathrm{f} = 1/11$, against its open-loop gain $A_0$ on a log scale. The dashed line is $1/\beta_\mathrm{f} = 11$. The gain is half its ideal value where $A_0\beta_\mathrm{f} = 1$, at $A_0 = 11$, and within 1 % of it from $A_0 = 1100$ up. The shaded band is the range of the MCP6002, from $25\,100$ to $398\,000$, where the curve is flat.
:::

@fig:opa-gain-vs-a shows the whole story. Below $A_0 = 11$ the loop does little, and the gain follows $A_0$. Above $A_0 = 1000$ or so, the gain hardly moves from 11. The op-amp works far up on the flat part. A huge gain known only within a factor of 16 has become a gain of 11 known as well as two resistors.

## The golden rules

::: figure fig:opa-rules {fig=e2-05-rules width=0.8}
The golden rules at work in the amplifier of @fig:opa-predict, with the typical chip and no offset. The inverting input sits $\qty{5.5}{\mu V}$ below the non-inverting input, far less than a voltmeter can read. A real chip adds its offset, up to $\qty{4.5}{mV}$, so the two inputs are equal to within the offset. The inputs take about $\qty{1}{pA}$, so all of the current of the divider, $\qty{20}{\mu A}$, flows through both resistors.
:::

@ex:opa-sixteen found that the finite gain leaves a small difference between the inputs. The output stays inside its range of a few volts. So, with feedback, the gain leaves a difference of at most the swing of the output divided by $A_0$. That is a few microvolts for the typical chip and up to $\qty{0.2}{mV}$ for the worst. The offset adds up to $\qty{4.5}{mV}$, so the inputs agree to within the offset, a few millivolts. Most signals are far larger. And the inputs of the MCP6002 take about $\qty{1}{pA}$, a twenty-millionth of the $\qty{20}{\mu A}$ in the divider. These two facts, shown in @fig:opa-rules, are all that most designs need.

::: definition def:opa-rules (Golden rules of an op-amp)
The **golden rules of op-amps** hold for an op-amp with negative feedback whose output is inside its range. (1) The output does whatever it takes to make the voltages of the two inputs equal, to within the offset. (2) The inputs draw no current.
:::

The first rule says what the output does, not what joins the inputs. Nothing joins them. No current flows from one input to the other, and they are two separate pins. If you cut the feedback, the rule is gone, and the two inputs can differ by volts. The rule holds only while the loop works.

When does the loop work? Three conditions must hold. The feedback must go to the inverting input. The output must stay inside its range, from $\qty{0.025}{V}$ to $\qty{4.975}{V}$ here, and the inputs inside theirs. The MCP6002 allows its inputs from $\qty{0.3}{V}$ below the ground to $\qty{0.3}{V}$ above the supply. And the signal must be slow enough for the chip to follow. The open-loop gain falls at high frequencies, and the output has a top speed. Later in the chapter the data sheet gives both limits. Ask the amplifier of @fig:opa-predict for an output of $\qty{5.5}{V}$, from an input of $\qty{0.5}{V}$. The output stops at $\qty{4.975}{V}$, the loop gives up, and the inputs differ by $\qty{0.5}{V} - \qty{4.975}{V}/11 = \qty{48}{mV}$.

## The virtual ground

Join the non-inverting input to the ground and put a resistor from the output to the inverting input. The first golden rule now holds the inverting input at the ground as well, to within the offset. Yet no wire joins it to the ground. The inverting input is then a virtual ground.

::: definition def:opa-virtual-ground (Virtual ground)
A **virtual ground** is an input of an op-amp that feedback holds at the potential of the ground with no connection to it. The voltage of the node is zero, but a current that flows into it cannot go to the ground. It goes on through the feedback path.
:::

A virtual ground behaves like a ground for voltages and like an open circuit for currents. A current that arrives at the node has only one way to leave: through the feedback resistor to the output. That fact makes three circuits of this chapter. The inverting amplifier turns an input voltage into a current and back into a voltage. The summing amplifier adds currents at the node. The amplifier for a photodiode turns its current straight into a voltage. On one supply of $\qty{5}{V}$, the "ground" of these circuits is a reference at half the supply, as the next section shows.

::: check chk:opa-ideal
1. An op-amp has $A_0 = 200\,000$ and swings its output over $\qty{4.9}{V}$. How wide is the window of its input difference?
2. A non-inverting amplifier has $R_\mathrm{f} = \qty{47}{kΩ}$ and $R_\mathrm{g} = \qty{4.7}{kΩ}$. Find $\beta_\mathrm{f}$ and the ideal gain. By what fraction does $A_0 = 25\,100$ lower the gain?
3. Someone joins the divider of @fig:opa-loop to the non-inverting input and the signal to the inverting input. What does the output do?
4. In which of these cases do the golden rules hold? (a) An op-amp with no feedback. (b) The amplifier of @fig:opa-predict with $\qty{0.30}{V}$ at its input. (c) The same with $\qty{0.60}{V}$.
:::
