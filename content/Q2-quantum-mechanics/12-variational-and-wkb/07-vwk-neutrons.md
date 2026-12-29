---
title: Neutrons that bounce
---

A ball on a stone floor is a particle in a valley. On the left is a hard wall, the floor. On the right is an even slope, the weight. So a ball has levels, and @tbl:vwk-walls tells you how to count them. Nobody notices this with a ball. With a neutron it has been measured.

## A ball on a floor

::: example ex:vwk-neutron (The lowest bounces of a neutron)
A neutron bounces on a perfect mirror. Its potential is $U = mgz$, with the height $z$ over the mirror. Find the levels.

*Turning points.* The mirror is at $z = 0$. The neutron turns back at the height $h = E/mg$.

*Phase.* With $E = mgh$ the momentum is $p = m\sqrt{2g(h - z)}$, and
$$ \int_0^h p\,\mathrm{d}z = \tfrac23\,m\sqrt{2g}\;h^{3/2} . $$

*Rule.* One wall is hard and one is soft. So this is $(n - \frac14)\pi\hbar$, and
$$ h_n = \left[\frac{3\pi\hbar}{2m\sqrt{2g}}\left(n - \frac14\right)\right]^{2/3} . $$ {#eq:vwk-heights}

*Numbers.* $m = \qty{1.675e-27}{kg}$ and $g = \qty{9.81}{m/s^2}$. The fraction is $\qty{6.70e-8}{m^{3/2}}$, so
$$ h_n = \qty{16.5}{\micro m} \times \left(n - \tfrac14\right)^{2/3} . $$
For the first four levels this is 13.6, 24.0, 32.4 and $\qty{39.8}{\micro m}$.

*Compare.* Here an exact solution is known, with the Airy function. It gives 13.7, 24.0, 32.4 and $\qty{39.8}{\micro m}$. Even the lowest one is right to 1 percent.
:::

This answers question 6 of the prediction. There is a lowest bounce. It is $\qty{13.7}{\micro m}$ high, about the size of a cell of your body, and a neutron cannot do with less. The reason is the old bargain. A smaller space costs energy of motion, and a larger one costs height.

::: figure fig:vwk-bouncer {fig=q2-12-bouncer width=1}
A neutron over a mirror. The black line is its weight, $U = mgz$. For the first four levels you see where the neutron is likely to be. The red dots mark the heights $h_n$ of the WKB rule.
:::

@fig:vwk-bouncer shows the states. Each has $n$ humps, zero at the mirror and a tail beyond $h_n$. The levels get closer to each other with the height. A ball that is thrown higher takes longer for a bounce, and a longer period means a smaller step (@eq:vwk-spacing).

The energies are tiny. A neutron has $mg = \qty{0.103}{peV}$ for each micrometre, so the lowest level is at $\qty{1.4}{peV}$. That is a millionth of a millionth of an electronvolt. The neutron meets the mirror with $\qty{1.6}{cm/s}$, about 300 times a second.

::: note {for=history}
Why a neutron? An electron would be lighter, and its lowest bounce would be $\qty{2}{mm}$ high. But an electron has a charge. A field of $\qty{6e-11}{V/m}$ pulls it as strongly as its weight, and no box is that free of fields. An atom has no charge, but it sticks to the surface. A neutron has no charge, and it hardly feels the surface before it touches it. A heavy body does not work either. The heights go with $m^{-2/3}$. For a ball of 1 gram the lowest bounce is $\qty{2e-21}{m}$ high.
:::

## The slit

How do you see a bounce of a hundredth of a millimetre? In Grenoble a group around Valery Nesvizhevsky did it with a slit [@nesvizhevsky2002; @nesvizhevsky2005]. @fig:vwk-slit shows the plan.

::: figure fig:vwk-slit {fig=q2-12-slit width=1}
The experiment in Grenoble. The heights are drawn 1000 times too large compared with the lengths. The curves show what a small ball would do. A neutron that reaches the rough plate is thrown out of the slit and gets lost.
:::

Slow neutrons fly over a polished mirror of glass, with about $\qty{5}{m/s}$. Over the mirror hangs a second plate, at a height that can be set to a micrometre. Its lower side is rough. A neutron that comes up to it is thrown off in some direction and is lost. A detector at the end counts those that get through.

What do you expect if the plate comes down? Small balls would get fewer and fewer, but some would always be low enough to pass. For neutrons it is different. If the slit is lower than about $\qty{14}{\micro m}$, even the lowest state reaches the rough plate. Then *no* neutron comes through, although light passes the slit without trouble. This is what the group saw in 2002. In @sec:vwk-neutron-lab you look at their better data of 2005.

One question remains. The steps between the levels are only $\qty{1}{peV}$. Is there enough time for such fine steps? The neutron is over the mirror for $\qty{20}{ms}$, and it bounces about 6 times. By the rule for energy and time (@eq:cmt-energy-time) this blurs the energy by some hundredths of a peV. So the levels are sharp enough.

## Shaking the mirror

In 2018 another group in Grenoble measured the *steps* between the levels [@cronenberg2018]. They made the mirror tremble up and down. Nothing happened at most frequencies. But at $\qty{464.8}{Hz}$ and at $\qty{649.8}{Hz}$ the neutrons went over from the lowest state to a higher one, and got lost at the rough plate. Compare this with the rule.

The energy is $mgh_n$. From the state 1 to the state 3 it is
$$ \Delta E = mg\,(h_3 - h_1) = \qty{0.1025}{peV/\micro m} \times \qty{18.76}{\micro m} = \qty{1.92}{peV} , $$
and $\Delta E/h$ is $\qty{465}{Hz}$. For the state 4 the same calculation gives $\qty{649}{Hz}$. Exact levels give 463 and $\qty{647}{Hz}$. The measurement has an error of 1 to 2 Hz, so all these numbers fit.

Think about what this means. The step between two levels of a bouncing neutron has a frequency that your ear could hear. It depends on Planck's constant and on the weight at the same time. Few experiments join the two. You can even turn it round and find $g$ from the two frequencies. The group did this and got $(9.87 \pm 0.04)\ \unit{m/s^2}$. At that place in Grenoble it is $\qty{9.81}{m/s^2}$.

::: check chk:vwk-neutrons
1. By which factor does the lowest bounce change on the Moon, where $g$ is about one sixth?
2. Why is the lowest level of a neutron at $n - \frac14 = 0.75$ and not at $0.5$ as for a spring?
3. The neutron in the lowest level bounces about 300 times a second. In the second level it is 226 times. What does @eq:vwk-spacing say about the frequency for the step from level 1 to level 2? The exact value is $\qty{254}{Hz}$.
:::
