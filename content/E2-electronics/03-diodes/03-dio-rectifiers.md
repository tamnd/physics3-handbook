---
title: Rectifiers
---

We now have a valve for current. Can a valve make a steady voltage out of a sine? Not at once. A diode in the path of a sine lets through the half-cycles of one sign and blocks the others. What comes out has one sign but is far from steady. A **rectifier** is a circuit of diodes that turns an AC voltage into one of a single sign, and a capacitor then fills the gaps. This section builds the three common rectifiers, adds the capacitor, and finds the ripple that is left. On the way it finds something that the simple picture hides: the diodes carry their current in short, strong pulses.

The examples use a small transformer that gives $\qty{9.0}{V}$ rms from the mains, as in E1. Its output is a sine of amplitude $V_\mathrm{p} = \sqrt{2} \times \qty{9.0}{V} = \qty{12.7}{V}$ at $\qty{50}{Hz}$. The diodes are rectifier diodes, larger than the 1N4148. We give each a fixed drop of $V_\mathrm{F} = \qty{1.0}{V}$, a round value for the large currents of a rectifier. A transformer joined to the mains is not a home lab, and the lab of this chapter shows rectifiers at a few volts.

## Half-wave

::: figure fig:dio-half-wave {fig=e2-03-half-wave width=1}
The half-wave rectifier. (a) A source of a sine of amplitude $V_\mathrm{p}$, the secondary of a transformer, in series with one diode and a load resistor $R_\mathrm{L}$. (b) The voltage of the source, thin, and the voltage of the load, thick, over $\qty{40}{ms}$, with the fixed drop of $\qty{1.0}{V}$. The load gets the positive half-cycles, lower by $V_\mathrm{F}$, and nothing during the negative ones.
:::

The simplest rectifier is one diode in series with the load (@fig:dio-half-wave (a)). While the source is more than $V_\mathrm{F}$ positive, the diode conducts, and the load gets the source less the drop. While the source is negative, the diode blocks, and the load gets nothing (@fig:dio-half-wave (b)). The output has one sign and a mean that is not zero. A DC meter reads the mean, which for an ideal diode is $V_\mathrm{p}/\pi$: here about $\qty{4}{V}$ from a source of $\qty{9.0}{V}$ rms.

The *half-wave rectifier* throws away half of every cycle, and what it keeps comes in bumps fifty times a second. Its diode must also stand the full reverse voltage. In each negative half-cycle the whole of the source, $V_\mathrm{p}$, lies across the diode in reverse. With a capacitor across the load, as below, it becomes nearly $2V_\mathrm{p}$. The data sheet gives the largest reverse voltage, $\qty{75}{V}$ for the 1N4148, and a rectifier diode needs a margin above the peak.

## Full-wave and the bridge

To use both halves of the cycle, the negative half must be turned over. A *bridge rectifier* does it with four diodes (@fig:dio-bridge). In the positive half-cycle, the current leaves the top of the source and goes through one diode to the top of the load. It goes down through the load and back through a second diode. In the negative half-cycle the other two diodes conduct, and the current goes through the load in the same direction as before. So the load gets $\lvert v\rvert$, the size of the source voltage, less two drops, because the current passes two diodes in each half-cycle.

::: figure fig:dio-bridge {fig=e2-03-bridge width=1}
The bridge rectifier: four diodes, a source $v$ and a load $R_\mathrm{L}$. (a) While the top of the source is positive, two diodes conduct, drawn thick, and the current goes down through the load. (b) While the bottom is positive, the other two diodes conduct, and the current still goes down through the load. In each half-cycle the current passes two diodes, and the two that do not conduct each stand the voltage $V_\mathrm{p}$ in reverse.
:::

::: figure fig:dio-rectified {fig=e2-03-rectified width=1}
The output of a bridge rectifier, with no capacitor, over $\qty{40}{ms}$. (a) The source, of amplitude $\qty{12.7}{V}$ at $\qty{50}{Hz}$. (b) The load voltage, $\lvert v\rvert - 2V_\mathrm{F}$ while the source is above $2V_\mathrm{F}$ in size, and zero near each crossing: a bump every $\qty{10}{ms}$, with the peak $\qty{10.7}{V}$. The dashed line is $\lvert v\rvert$.
:::

The output of the bridge is a train of bumps, now a hundred a second (@fig:dio-rectified). Its mean is about twice that of the half-wave rectifier, and the gaps between the bumps are short, only near the zero crossings. An older design, the *full-wave rectifier* with a centre tap, gets the same result with two diodes. Its transformer has a tap at the middle of the secondary. Each diode serves one half of the secondary, and only one drop is lost. But each half of the winding works only half of the time. Most rectifiers today are bridges, and a bridge of four diodes is sold as one part with four leads.

## The smoothing capacitor

A train of bumps is still not a steady voltage. Put a large capacitor across the load. Near each peak the diodes conduct and charge the capacitor to the peak. Then the source falls away, the diodes block, and only the capacitor feeds the load until the next peak (@fig:dio-ripple (a)). The capacitor discharges a little between peaks. The output is a steady voltage with a small sawtooth on it, the **ripple voltage**, or simply the ripple.

::: figure fig:dio-ripple {fig=e2-03-ripple width=1}
A bridge rectifier from $\qty{9.0}{V}$ rms with $C = \qty{1000}{\mu F}$ and a steady load current of $\qty{100}{mA}$, computed step by step with the fixed drop of $\qty{1.0}{V}$. (a) The voltage of the capacitor, thick, over the bumps $\lvert v\rvert - 2V_\mathrm{F}$, thin: it charges to $\qty{10.7}{V}$ at each peak and falls by $\qty{0.88}{V}$ before the next. (b) The current through the diodes: a pulse of about $\qty{1.2}{ms}$ near each peak, and nothing between pulses. With a source that has no resistance of its own, the pulse reaches $\qty{1.6}{A}$.
:::

How large is the ripple? A simple estimate is enough to design with.

::: derivation der:dio-ripple (The ripple of a rectifier with a large capacitor) {lean="none: physics3-lean does not state the ripple of a rectifier yet; it is asked for"}
Take the load current $I$ to be steady, and the capacitor $C$ to be so large that the ripple is small next to the peak. Then the diodes conduct only for a short time near each peak. The capacitor feeds the load for almost the whole time $1/f_\mathrm{r}$ between peaks, where $f_\mathrm{r}$ is the frequency of the peaks. A steady current $I$ out of a capacitor lowers its voltage at the rate $\mathrm{d}V/\mathrm{d}t = -I/C$. Over the time $1/f_\mathrm{r}$ the voltage falls by
$$ \Delta V = \frac{I}{f_\mathrm{r}C} . $$ {#eq:dio-ripple}
For a bridge or a full-wave rectifier $f_\mathrm{r}$ is twice the frequency of the mains, $\qty{100}{Hz}$ from $\qty{50}{Hz}$. For a half-wave rectifier it is the frequency of the mains, and the ripple is twice as large.
:::

With a resistor $R_\mathrm{L}$ as the load in place of a steady current, the capacitor discharges along the exponential of E1, @eq:cur-rc-discharge. When the time constant $R_\mathrm{L}C$ is long next to $1/f_\mathrm{r}$, the exponential over that time is close to its tangent, and @eq:dio-ripple holds with $I = V_\mathrm{p}/R_\mathrm{L}$. The estimate grows more exact as $C$ grows. For a small capacitor it fails, because the diodes then conduct for a large part of each cycle.

::: example ex:dio-ripple (A rectifier for 100 mA)
*Problem.* A bridge rectifier on the transformer of $\qty{9.0}{V}$ rms at $\qty{50}{Hz}$ has a capacitor of $\qty{1000}{\mu F}$ and feeds a steady $\qty{100}{mA}$. Find the peak of the output, the ripple and the lowest voltage.

*Solution.* The peak is $V_\mathrm{p} - 2V_\mathrm{F} = \qty{12.73}{V} - \qty{2.0}{V} = \qty{10.7}{V}$. The peaks come at $f_\mathrm{r} = \qty{100}{Hz}$, so by @eq:dio-ripple
$$ \Delta V = \frac{\qty{0.100}{A}}{\qty{100}{Hz} \times \qty{1000e-6}{F}} = \qty{1.0}{V} , $$
and the lowest voltage is about $\qty{10.7}{V} - \qty{1.0}{V} = \qty{9.7}{V}$.

*Check.* The step-by-step computation of @fig:dio-ripple gives a ripple of $\qty{0.88}{V}$. The estimate is 14 percent high because the capacitor recharges for $\qty{1.2}{ms}$ of each $\qty{10}{ms}$ and discharges for only $\qty{8.8}{ms}$. The estimate errs on the safe side. Ten times the capacitance would give a tenth of the ripple, and a capacitor of $\qty{10000}{\mu F}$ is a can several centimetres long.
:::

A ripple of $\qty{1}{V}$ on $\qty{10}{V}$ is too much for most circuits. A designer has three ways to make it smaller: a larger capacitor, a smaller current, or a regulator after the capacitor. The regulator holds the output steady while its input moves. The phone charger of the next section takes a fourth way.

## Pulses of current

Look again at @fig:dio-ripple (b). The diodes conduct only while the source is above the voltage of the capacitor, for about $\qty{1.2}{ms}$ near each peak. In that time they must put back all the charge that the load took in $\qty{10}{ms}$, $\qty{0.100}{A} \times \qty{10}{ms} = \qty{1.0}{mC}$. So the mean current during a pulse is about $\qty{1.0}{mC}/\qty{1.2}{ms} = \qty{0.8}{A}$, eight times the current of the load, and the peak is higher still. The larger the capacitor, the smaller the ripple, the shorter the pulses, and the larger their peak.

These pulses matter in three ways. The diodes must be rated for the peak current, not only for the mean. The transformer must carry them. The same charge in a shorter pulse means a larger rms current, and the winding heats with the square of the current. And the mains itself sees the pulses. A current that flows in short pulses at each peak is far from a sine. Chapter 2 tells what that means: it is rich in harmonics at $\qty{150}{Hz}$, $\qty{250}{Hz}$ and above. A large building full of rectifiers distorts the voltage of its own mains. For that reason a mains supply of more than $\qty{75}{W}$ sold in Europe must draw a current close to a sine.

::: check chk:dio-rectifiers
1. A half-wave rectifier with an ideal diode is fed with $\qty{6.0}{V}$ rms. Find the peak of the output and the mean that a DC meter reads.
2. A bridge rectifier with a capacitor feeds $\qty{50}{mA}$ from a source at $\qty{60}{Hz}$. What capacitance keeps the ripple below $\qty{0.5}{V}$?
3. Why does the ripple of a half-wave rectifier, with the same capacitor and load, come out twice that of a bridge?
4. A bridge feeds a load through a capacitor, and you double the capacitance. What happens to the ripple, to the length of the pulses of current, and to their peak?
:::
