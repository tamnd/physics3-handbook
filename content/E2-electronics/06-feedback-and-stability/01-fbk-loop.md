---
title: The loop
---

A driver keeps a car in its lane by watching the road and turning the wheel against every drift. A float in a cistern closes the valve as the water rises. The op-amps of Chapter 5 hold their two inputs equal in the same way. Each of these is a loop: a part of the output goes back and corrects the input. This section draws any such loop as two blocks, writes its gain once for all, and finds what the loop buys and what it costs.

## Two blocks and a node

::: figure fig:fbk-block {fig=e2-06-block width=0.8}
A loop as two blocks and a node. The input $x_\mathrm{in}$ enters a node that takes away the signal fed back, $\beta_\mathrm{f}x_\mathrm{out}$. What is left, the error $e$, goes through the forward block of gain $A$ to the output. The feedback block takes the fraction $\beta_\mathrm{f}$ of the output back round. A signal that goes once round the loop is multiplied by $A\beta_\mathrm{f}$, the loop gain $L$.
:::

@fig:fbk-block draws a loop as two blocks and a node. The signals may be voltages, as in an op-amp, or a sound pressure, a speed or a temperature. The forward block multiplies what enters it by $A$. In an op-amp, $A$ is the open-loop gain of Chapter 5. In general it changes with the frequency, and it is a complex number, as the gain of a filter was in Chapter 2. The feedback block takes the fraction $\beta_\mathrm{f}$ of the output back to the node. The node takes the fed-back signal away from the input, and what is left is the error,
$$ e = x_\mathrm{in} - \beta_\mathrm{f}x_\mathrm{out} . $$ {#eq:fbk-error}

::: derivation der:fbk-loop (The gain of a loop) {lean="none: physics3-lean does not state the gain of a loop yet; it is asked for, with its limit 1/beta_f as the loop gain grows"}
The forward block gives $x_\mathrm{out} = Ae = A(x_\mathrm{in} - \beta_\mathrm{f}x_\mathrm{out})$. Collect the output on the left: $x_\mathrm{out}(1 + A\beta_\mathrm{f}) = Ax_\mathrm{in}$. So the closed-loop gain is
$$ G = \frac{x_\mathrm{out}}{x_\mathrm{in}} = \frac{A}{1 + L} , \qquad L = A\beta_\mathrm{f} . $$ {#eq:fbk-loop}
The error is $e = x_\mathrm{out}/A = x_\mathrm{in}/(1 + L)$. As $L$ grows, $G \to 1/\beta_\mathrm{f}$ and the error goes to zero.
:::

This is @eq:opa-loop again, now for any loop. The product $L$ is what Chapter 5 called the gain round the whole loop. To measure it, cut the loop at the node and put a small signal into the forward block. It comes back to the cut multiplied by $L$, and the node then takes it away from the input.

::: definition def:fbk-loop-gain (Loop gain)
The **loop gain** $L = A\beta_\mathrm{f}$ is the product of the gains of the blocks of a loop. It is the factor by which a signal is multiplied on one trip round it. It is a complex number that changes with the frequency.
:::

The node is what makes the loop correct itself. Suppose the output is too large. Then more of it comes back, the error shrinks, and the forward block lowers the output. This is the thermostat of Chapter 5 again, and the driver at the wheel.

::: definition def:fbk-negative (Negative feedback)
A loop has **negative feedback** when the signal that comes back opposes the change that caused it. In @fig:fbk-block this holds while $L$ is a positive number. The error is then the input divided by $1 + L$.
:::

A loop with negative feedback needs some error to work. The forward block makes its output from the error, so the error can never be zero. With $L = 1000$ it is a thousandth of the input. That is why the output of an op-amp with feedback leaves a few microvolts between its inputs, as Chapter 5 found.

## A gain that does not depend on the parts

How can a gain known only within a factor of two give a gain known to a thousandth? @eq:fbk-loop answers it in numbers.

::: example ex:fbk-gain (A gain of 100 from a gain of 100 000)
*Problem.* A forward block has $A = 10^5$, and the feedback block has $\beta_\mathrm{f} = 0.01$. Find the loop gain, the closed-loop gain and the error. Then let $A$ fall by 10 %, and then by half. How much does $G$ change?

*Solution.* The loop gain is $L = 10^5 \times 0.01 = 1000$. By @eq:fbk-loop, $G = 10^5/1001 = 99.90$, 0.1 % below the ideal $1/\beta_\mathrm{f} = 100$. The error is the input divided by 1001. With $A = 90\,000$, $L = 900$ and $G = 90\,000/901 = 99.889$. The gain has fallen by 0.011 %, a thousandth of the change of $A$. With half the forward gain, $L = 500$ and $G = 50\,000/501 = 99.80$. A factor of two in $A$ moves $G$ by 0.1 %.

*Check.* The fall of 0.011 % is $10\,\%/1001$, as @eq:fbk-desens below predicts for a small change. The price is in plain sight: a gain of $10^5$ was bought, and a gain of 100 is used. The factor 1001 that the loop throws away is what holds $G$ steady.
:::

::: derivation der:fbk-desens (How little the gain depends on the forward block)
Differentiate @eq:fbk-loop with respect to $A$: $\mathrm{d}G/\mathrm{d}A = 1/(1 + A\beta_\mathrm{f})^2$. Divide by $G = A/(1 + A\beta_\mathrm{f})$:
$$ \frac{\mathrm{d}G}{G} = \frac{1}{1 + L}\,\frac{\mathrm{d}A}{A} . $$ {#eq:fbk-desens}
In the same way $\mathrm{d}G/G = -[L/(1 + L)]\,\mathrm{d}\beta_\mathrm{f}/\beta_\mathrm{f}$, which is almost $-\mathrm{d}\beta_\mathrm{f}/\beta_\mathrm{f}$ when $L$ is large.
:::

The second half of the result matters as much as the first. A small change of the forward block reaches the gain divided by $1 + L$. A change of the feedback block comes through in full. So feedback makes the gain as good as the feedback block, and no better. Two resistors of 0.1 % give a gain known to about 0.2 %, whatever the transistors inside do. A thermostat whose thermometer reads $\qty{1}{K}$ high keeps the room $\qty{1}{K}$ too cold. Designers therefore put the cheap parts that drift into the forward block and the steady, precise parts into the feedback block. Black's amplifiers for telephone lines did this with tubes forward and resistors back [@black1934].

## Less distortion

::: figure fig:fbk-crossover {fig=e2-06-crossover width=1}
(a) An MCP6002 drives a pair of transistors, a 2N3904 and a 2N3906, that can give the current of a small speaker of $\qty{8}{Ω}$. The pair runs on $\qty{5.0}{V}$, and a capacitor of $\qty{470}{\mu F}$ keeps the mean voltage of $\qty{2.5}{V}$ out of the speaker. The feedback wire runs from the emitters of the pair to the inverting input. (b) A sine of $\qty{1.0}{V}$ at $\qty{1}{kHz}$ about $\qty{2.5}{V}$ (dashed). With the feedback taken from the output of the op-amp instead, the pair loses $\qty{0.6}{V}$ each way and gives nothing in between (ink). With the loop closed round the pair, its output follows the input to within $\qty{0.05}{V}$ (colour).
:::

An op-amp gives at most a few tens of milliamperes, and a speaker of $\qty{8}{Ω}$ needs $\qty{125}{mA}$ for an amplitude of $\qty{1}{V}$. The pair of transistors in @fig:fbk-crossover (a) gives that current. Both are emitter followers, made of the transistors of Chapter 4: the emitter follows the base. The npn transistor conducts when its base is about $\qty{0.6}{V}$ above its emitter, and pushes current into the load. The pnp transistor conducts when its base is about $\qty{0.6}{V}$ below its emitter, and pulls current out. In between, neither conducts. This model with a fixed drop of $\qty{0.6}{V}$ is rough, since a real base voltage grows slowly with the current, but it shows the effect.

Feed the pair from an op-amp wired as a follower, with the feedback taken from the op-amp's own output. The ink curve of @fig:fbk-crossover (b) shows the result. The output is the input less $\qty{0.6}{V}$ on the way up and the input plus $\qty{0.6}{V}$ on the way down. While the input is within $\qty{0.6}{V}$ of the middle, the output is nothing. Each crossing of the middle leaves the output dead for $\qty{0.2}{ms}$. This *crossover distortion* sounds harsh. It is worst for quiet sounds, which spend most of their time in the gap.

Now move the feedback wire to the emitters, as drawn in @fig:fbk-crossover (a). The loop now contains the pair. To see what that does, treat the bending of the forward block as an error $d$ added to its output: $x_\mathrm{out} = Ae + d$. With @eq:fbk-error,
$$ x_\mathrm{out} = \frac{A}{1 + L}\,x_\mathrm{in} + \frac{d}{1 + L} . $$ {#eq:fbk-distortion}
The signal keeps its gain $G$, but the added error is divided by $1 + L$. The loop sees the error at the output and corrects it, as it corrects a drift of $A$.

At $\qty{1}{kHz}$ the MCP6002 has $A = f_\mathrm{GBW}/f = 1000$, since its gain falls as $1/f$ above $\qty{2.5}{Hz}$ (@eq:opa-bandwidth), and the follower has $\beta_\mathrm{f} = 1$. So $L = 1000$, and a small bend would shrink a thousand times. The dead zone is not a small bend. Inside it the pair passes nothing, so there the forward gain, and the loop gain, are zero. The op-amp has to jump its output across the gap of $\qty{1.2}{V}$, driven by the error, and that takes time. At its slew rate of $\qty{0.6}{V/\mu s}$ the jump needs at least $\qty{2}{\mu s}$. The colour curve of @fig:fbk-crossover (b) shows what is left. The output stays within $\qty{0.05}{V}$ of the input. The error is larger than $\qty{2}{mV}$ for only about $\qty{8}{\mu s}$ at each crossing, against $\qty{0.2}{ms}$ of dead output without the loop.

## A wider band

Chapter 5 met the third gift already. By itself the MCP6002 has its corner at $\qty{2.5}{Hz}$. With $\beta_\mathrm{f} = 0.01$ the closed loop is flat up to $\qty{10}{kHz}$, by @eq:opa-bandwidth. In the language of the loop, $G$ stays near $1/\beta_\mathrm{f}$ while $\lvert L\rvert$ is much larger than 1. The band ends where $\lvert L\rvert$ has fallen to about 1. At low frequencies $L = 398\,000 \times 0.01 = 3980$, and the corner moves up by the factor $1 + L = 3981$, from $\qty{2.51}{Hz}$ to $\qty{10.0}{kHz}$. The gain falls by the same factor. Feedback trades gain for band, and the product of the two stays at $\qty{1}{MHz}$.

## What feedback costs

What does a loop pay for all this? Feedback has three costs. The first is gain: the loop throws away the factor $1 + L$, so the forward block must have far more gain than is used. The second is that the loop cannot correct what it measures with. An error of the feedback block, or noise that arrives with the input, passes through as if there were no loop. The third cost is time. A signal needs time to go round the loop, and the forward block shifts its phase, more at high frequencies. If the signal comes back late enough, it adds to the input in place of opposing it. The negative feedback has then turned positive, and the next section asks when that happens.

::: check chk:fbk-loop
1. A loop has $A = 2 \times 10^4$ and $\beta_\mathrm{f} = 0.02$. Find $L$, $G$ and the error as a fraction of the input.
2. The forward gain of question 1 falls by 1 %. By what fraction does $G$ change?
3. In the same loop the feedback fraction rises by 1 %. What happens to $G$?
4. Without feedback, a stage gives $\qty{2.0}{V}$ of output with $\qty{0.2}{V}$ of distortion. A loop with $L = 99$ is closed round it, and the input is raised so that the output is again $\qty{2.0}{V}$. How large is the distortion now?
:::
