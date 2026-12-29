---
title: The shape of a resonance
---

The frequency of the push is a knob that you can turn. Turn it slowly, and look at the probability of state 2 at the end of each push. Most of the time nothing happens. Then a peak comes up, and it goes down again. How wide is this peak, and who decides it?

## A map of all pushes

The Rabi formula @eq:tdp-rabi has two numbers that you can choose: the detuning $\delta$ and the time $t$. So you can draw the probability as a map, @fig:tdp-map. Go upward in the middle of the map. There $\delta = 0$, and the state goes to and fro between 0 and 1. To the left and to the right of the middle it goes to and fro faster, but with less swing.

::: figure fig:tdp-map {fig=q2-13-map width=1}
The probability of state 2 for a push with a fixed strength. To the right goes the detuning, upward the time. White means 0, and dark means 1. The dashed line is the time of a push that turns the state over at resonance.
:::

An experiment that turns the knob walks along a level line on this map. Rabi's molecules all spent about the same time in the loop. So his curve is a level cut through the map.

## Long and gentle

Choose the push so that it turns the state over exactly once at resonance, $\Omega t = \pi$. Then the peak has the height 1. @fig:tdp-peaks (a) shows it for three times. Half height is reached where
$$ \Delta f \cdot t = 0.80 , $$ {#eq:tdp-width}
and $\Delta f$ is the full width at half height, in hertz. The number 0.80 comes from solving $P_2 = \frac12$ with a computer. The rule is simple: *twice the time, half the width*.

This is no accident of spins. A push that lasts for a time $t$ is a piece of a wave, and a short piece of a wave has no sharp frequency. You met this in @sec:cmt-energy-time. Suppose that the push lasts for 1000 periods. Then the peak is about one part in a thousand wide, whatever the nucleus is. How well you can find the *middle* of the peak is another matter. The clocks of @sec:tdp-pulses find it much better than that.

::: figure fig:tdp-peaks {fig=q2-13-peaks width=1}
The probability of state 2 against the detuning. (a) Three pushes that turn the state over once. Each one lasts twice as long as the one before and is half as strong. (b) Two pushes that last equally long. The red one is three times as strong and turns the state over three times.
:::

Is a stronger push better? It is not. Look at @fig:tdp-peaks (b). The strong push has a peak that is no higher, because 1 is the largest probability. But the push also reaches states far from the middle. The fraction $\Omega^2/(\Omega^2 + \delta^2)$ is still $\frac12$ at $\delta = \Omega$. So the whole pattern is at least as wide as the push is strong. If you want to know a frequency well, push *gently and for a long time*. That was the fourth question at the start.

::: example ex:tdp-width (How narrow is the peak?)
Protons are in a field of $\qty{1.00}{T}$, where the resonance is at $\qty{42.58}{MHz}$. The push lasts $\qty{1.00}{ms}$ and turns them over once. (a) How wide is the peak? (b) How strong is the turning field? (c) The push lasts one second. What changes?

*(a)* $\Delta f = 0.80/\qty{1.00}{ms} = \qty{0.80}{kHz}$. Compared with the frequency this is 2 parts in 100 000.

*(b)* The push makes half a turn in $\qty{1.00}{ms}$, so $\Omega/2\pi = \qty{500}{Hz}$. The field is $\qty{500}{Hz}/(\qty{42.58}{MHz/T}) = \qty{11.7}{\micro T}$.

*(c)* The peak is $\qty{0.80}{Hz}$ wide, and the field must be only $\qty{11.7}{nT}$. But now the strong field has to be the same everywhere, to 1 part in 50 million. Otherwise the protons at different places have different resonances, and the peak gets wide again.
:::

## The nucleus of lithium

You can now read the curve at the start of the chapter. A pair of spin states in a field, and a push that fits their distance: this is **magnetic resonance**. Rabi's group kept the frequency of the push fixed at $\qty{5.585}{MHz}$ and changed the steady field. Only the detuning counts, so this is as good as the other way round. In their experiment a turned nucleus is lost, and the resonance is a dip.

::: figure fig:tdp-measured {fig=q2-13-measured width=1}
The beam of lithium chloride near the resonance of lithium 7. Points: read from Figure 4 of the paper [@rabi1939]. The line only guides the eye. The arrow shows the full width at half depth.
:::

*The place.* The lowest point in @fig:tdp-measured is at $\qty{0.3383}{T}$. So the nucleus has
$$ \frac{|\gamma|}{2\pi} = \frac{\qty{5.585}{MHz}}{\qty{0.3383}{T}} = \qty{16.5}{MHz/T} . $$
A proton has $\qty{42.6}{MHz/T}$. Each nucleus has its own number, as each person has a fingerprint. The nucleus of lithium 7 has spin $\frac32$ and four levels in the field, not two. But their distances are all equal, so one frequency fits all three steps.

*The width.* The dip is $\qty{3.1}{mT}$ wide, or $\qty{51}{kHz}$. The loop is $\qty{4}{cm}$ long [@rabi1939]. The speed of the molecules is our estimate: in a beam from an oven near $\qty{1050}{K}$, lithium chloride has a mean speed of about $\qty{850}{m/s}$. The way through the loop takes $\qty{47}{\micro s}$, and @eq:tdp-width promises $\qty{17}{kHz}$. The real dip is three times as wide. The formula holds for one speed, one field and a push that turns over once. In the real beam the molecules have many speeds, the steady field is not the same everywhere, and the push may be stronger than needed. Each of these makes a dip wider, and none makes it narrower.

*The rest.* Far from the dip all points lie near 100 percent. A push with the wrong rhythm does nothing to the nuclei, even though it lasts for hundreds of periods.

In 1939 the group measured lithium 6, lithium 7 and fluorine 19 in this way. The same method gives you the frequency of any two levels that are coupled by a field. The next section shows how it became a clock.

::: check chk:tdp-resonance
1. A push lasts $\qty{20}{\micro s}$ and turns the state over once. How wide is the resonance?
2. You make the push of question 1 twice as strong. What is the probability of state 2 in the middle of the pattern?
3. One group keeps the frequency fixed and changes the field. Another group keeps the field fixed and changes the frequency. Why do they see the same resonance?
:::
