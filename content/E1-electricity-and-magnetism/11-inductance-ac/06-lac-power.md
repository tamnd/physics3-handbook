---
title: Power in AC circuits
---

A lamp and the motor of a fan both take energy from the mains, but the current of the motor does not keep in step with the voltage. In this section we find the mean power of an AC circuit, and see why a part of the current can flow to and fro and deliver no energy. Then we return to the transformer and see why the grid carries its power at high voltage.

## The mean power and the RMS value

The power that a part of a circuit takes at each moment is $p = VI$, as for a steady current (Chapter 6). In a resistor, with $I = I_0\cos(\omega t)$ and $V = RI$,
$$ p = RI_0^2\cos^2(\omega t) = \frac{RI_0^2}{2}\left(1 + \cos 2\omega t\right) . $$
The power swings between zero and $RI_0^2$ at twice the frequency of the source, and it is never negative, @fig:lac-power-curves (a). The mean of $\cos 2\omega t$ over a period is zero, so the mean of $\cos^2$ is one half (math3:N1, Chapter 10), and the mean power is
$$ P = \frac12 RI_0^2 . $$
A steady current $I$ gives the power $RI^2$. So an alternating current heats a resistor as a steady current of $I_0/\sqrt{2}$ does. This is the **RMS value** of the current, the square root of the mean of its square:
$$ I_\mathrm{rms} = \sqrt{\overline{I^2}} = \frac{I_0}{\sqrt{2}} , \qquad V_\mathrm{rms} = \frac{V_0}{\sqrt{2}} . $$ {#eq:lac-rms}
The bar means the mean over a period. The factor $\sqrt{2}$ holds for a sine wave only. @fig:lac-rms draws the rule. With RMS values, the power of a resistor has the form it has for a steady current: $P = V_\mathrm{rms}I_\mathrm{rms} = RI_\mathrm{rms}^2$.

::: figure fig:lac-rms {fig=e1-11-rms width=0.8}
The RMS value of a sine wave, drawn in three steps. The voltage $V/V_0 = \cos(\omega t)$ (colour) is squared to $\cos^2(\omega t)$ (solid), which is never negative. Its mean over a period is $1/2$ (dotted). The square root of the mean is $1/\sqrt{2} = 0.707$ (dashed).
:::

The voltages and the currents of the mains are given as RMS values, and a multimeter on its AC range shows the RMS value of a sine wave. The mains of $\qty{230}{V}$ has the amplitude $\sqrt{2}\times\qty{230}{V} = \qty{325}{V}$, and its voltage passes through zero a hundred times a second.

## A coil and a capacitor take no mean power

In a coil the voltage is a quarter of a period ahead of the current: with $I = I_0\cos(\omega t)$, $V = -\omega LI_0\sin(\omega t)$. Then
$$ p = VI = -\omega LI_0^2\sin(\omega t)\cos(\omega t) = -\frac{\omega LI_0^2}{2}\sin 2\omega t . $$
This is positive for one quarter of a period and negative for the next, and its mean is zero, @fig:lac-power-curves (b). While the size of the current grows, the coil takes energy and stores it in its field, $\tfrac12 LI^2$ (@sec:lac-energy). While the current falls, the coil gives the energy back to the source. A capacitor does the same with the energy of its electric field. An ideal coil or capacitor takes no mean power, although a current flows through it.

::: figure fig:lac-power-curves {fig=e1-11-power-curves width=1}
The power $p = VI$ of one part at each moment (colour), over $V_0I_0$, against $t/T$, with the voltage (solid) and the current (dashed). The dotted line is the mean power. (a) A resistor: the power is never negative, and its mean is $1/2$. (b) A coil: the power is positive and negative in turn, and its mean is zero. (c) A current that lags the voltage by $\varphi = 60^\circ$: the mean is $\tfrac12\cos\varphi = 1/4$.
:::

## The power factor

::: derivation der:lac-power (The mean power of an AC circuit)
Let the source have $V = V_0\cos(\omega t)$ and drive the current $I = I_0\cos(\omega t - \varphi)$. With $\cos\alpha\cos\beta = \tfrac12[\cos(\alpha - \beta) + \cos(\alpha + \beta)]$,
$$ p = V_0I_0\cos(\omega t)\cos(\omega t - \varphi) = \frac{V_0I_0}{2}\left[\cos\varphi + \cos(2\omega t - \varphi)\right] . $$
The second term has the mean zero. So the mean power is
$$ P = \frac{V_0I_0}{2}\cos\varphi = V_\mathrm{rms}I_\mathrm{rms}\cos\varphi . $$ {#eq:lac-power}
:::

The factor $\cos\varphi$ is the **power factor** of the circuit. It is 1 for a resistor and 0 for an ideal coil or capacitor. For the series RLC circuit, @eq:lac-z-size gives $\cos\varphi = R/|Z|$. With $V_\mathrm{rms} = |Z|I_\mathrm{rms}$, @eq:lac-power becomes $P = RI_\mathrm{rms}^2$: all of the mean power goes into the resistor.

Take the circuit of @ex:lac-driven. At resonance, $I_\mathrm{rms} = \qty{0.10}{A}/\sqrt{2}$ and $P = RI_\mathrm{rms}^2 = \qty{50}{mW}$. At $\qty{2.00}{kHz}$ the power factor is $R/|Z| = 0.212$ and the current amplitude is $\qty{21.2}{mA}$, so $P = \tfrac12 R I_0^2 = \qty{2.25}{mW}$. Half of the peak power, $\qty{25}{mW}$, comes at the half-power points of @eq:lac-half-power, as their name says.

Engineers draw the power factor as a right triangle, @fig:lac-power-triangle. The long side is $V_\mathrm{rms}I_\mathrm{rms}$, the apparent power, in volt-amperes. The side along it at the angle $\varphi$ is the mean power $P$, in watts. The third side, $V_\mathrm{rms}I_\mathrm{rms}\sin\varphi$, is the reactive power. It measures the energy that swings to and fro between the source and the coils and capacitors. A power company must carry the whole current, so it often charges large users for a low power factor.

::: figure fig:lac-power-triangle {fig=e1-11-power-triangle width=0.7}
The power triangle of the motor of @ex:lac-motor. The long side is the apparent power $V_\mathrm{rms}I_\mathrm{rms} = \qty{1875}{V.A}$. The side along it at the angle $\varphi = 36.9^\circ$ is the mean power, $\qty{1500}{W}$. The third side is the reactive power, $\qty{1125}{V.A}$. A capacitor in parallel takes a reactive power of the opposite sign, and cancels it.
:::

::: example ex:lac-motor (The power factor of a motor)
A motor takes a mean power of $\qty{1.50}{kW}$ from the mains at $\qty{230}{V}$ and $\qty{50}{Hz}$. Its power factor is 0.80, with the current behind the voltage. Find the current, and compare it with the current of a heater of the same power. What capacitor in parallel with the motor brings the power factor to 1?

Estimate first: a heater of $\qty{1.5}{kW}$ takes about $\qty{1500}{W}/\qty{230}{V}$, near $\qty{6.5}{A}$, and the motor takes more by the factor $1/0.80$.

@eq:lac-power gives
$$ I_\mathrm{rms} = \frac{P}{V_\mathrm{rms}\cos\varphi} = \frac{\qty{1500}{W}}{\qty{230}{V}\times0.80} = \qty{8.15}{A} . $$
The heater takes $\qty{1500}{W}/\qty{230}{V} = \qty{6.52}{A}$. The wires carry 25 percent more current for the motor, and they lose $1.25^2 = 1.56$ times the power to heat.

Split the phasor of the current of the motor into a part in step with the voltage and a part a quarter period behind it. With $\cos\varphi = 0.80$, $\sin\varphi = 0.60$, so the parts are $\qty{8.15}{A}\times0.80 = \qty{6.52}{A}$ and $\qty{8.15}{A}\times0.60 = \qty{4.89}{A}$. A capacitor takes a current a quarter period ahead of the voltage. If its current is also $\qty{4.89}{A}$, it cancels the second part, and the mains carries only $\qty{6.52}{A}$. So the capacitor needs
$$ X_C = \frac{\qty{230}{V}}{\qty{4.89}{A}} = \qty{47.0}{\Omega} , $$
$$ C = \frac{1}{2\pi fX_C} = \frac{1}{2\pi\times\qty{50}{Hz}\times\qty{47.0}{\Omega}} = \qty{67.7}{\mu F} . $$
The motor still takes $\qty{8.15}{A}$, but now $\qty{4.89}{A}$ of it swings between the motor and the capacitor, and not along the wires from the mains.
:::

## The transformer again

The ideal transformer of @eq:lac-transformer gives $V_2/V_1 = N_2/N_1$. It loses no energy, so the mean power that goes into the primary comes out of the secondary, $V_1I_1 = V_2I_2$ in RMS values. So the currents go the other way:
$$ \frac{I_2}{I_1} = \frac{N_1}{N_2} . $$ {#eq:lac-transformer-current}
A transformer that raises the voltage ten times lowers the current ten times. A real transformer loses some power in four ways. The current heats the copper of the windings, $RI^2$ in each. The changing flux drives eddy currents round the iron core (Chapter 10), and these heat it. The core is a stack of thin sheets with an insulating coat, so that the eddy currents meet a long path of high resistance. The magnetization of the iron lags behind the field (Chapter 9), and each cycle of the field turns some energy into heat in the iron. Last, some of the flux of the primary misses the secondary. This leakage flux lowers the ratio $V_2/V_1$ below $N_2/N_1$, as the lab of @sec:lac-transformer-lab shows.

The grid uses transformers to carry power at high voltage, @fig:lac-transmission (a).

::: example ex:lac-line (Why the grid uses high voltage)
A power station sends $\qty{10}{MW}$ into a line with a total resistance of $\qty{5.0}{\Omega}$, with the current in step with the voltage. Find the power lost in the line when the RMS voltage is $\qty{10}{kV}$, and when it is $\qty{400}{kV}$.

At $\qty{10}{kV}$ the current is $P/V = \qty{10}{MW}/\qty{10}{kV} = \qty{1000}{A}$, and the line loses
$$ RI^2 = \qty{5.0}{\Omega}\times(\qty{1000}{A})^2 = \qty{5.0}{MW} , $$
half of the power. At $\qty{400}{kV}$ the current is $\qty{25}{A}$, and the line loses
$$ RI^2 = \qty{5.0}{\Omega}\times(\qty{25}{A})^2 = \qty{3.1}{kW} , $$
three parts in ten thousand. For a fixed power, the current is inversely proportional to the voltage, and the loss is inversely proportional to its square.
:::

::: figure fig:lac-transmission {fig=e1-11-transmission width=1}
(a) The grid. A transformer raises the voltage of the generator to $\qty{400}{kV}$ for the long line, and transformers near the town lower it in steps to the voltage of the houses. (b) The fraction of the power lost in a line of $\qty{5.0}{\Omega}$ that carries $\qty{10}{MW}$, against the RMS voltage of the line, on log scales. The line has the slope $-2$. The dots are the two voltages of @ex:lac-line.
:::

A transformer works only with a changing current, and this is one reason the grid uses alternating current.

::: check chk:lac-power
1. A heater takes $\qty{2.0}{kW}$ from the mains at $\qty{230}{V}$. Find the RMS value and the amplitude of its current.
2. An ideal coil is joined to an alternating source, and a current of $\qty{1.0}{A}$ RMS flows. Why does the coil take no mean power?
3. A circuit takes $\qty{2.0}{A}$ RMS at $\qty{120}{V}$ RMS, with a power factor of 0.50. Find the mean power, and the reactive power.
:::
