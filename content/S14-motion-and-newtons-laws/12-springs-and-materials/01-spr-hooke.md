---
title: Hooke's law
---

Hang a spring from a hook and add equal loads to it, one at a time. Each new load pulls the spring a little longer, and you can measure by how much with a ruler. This section turns these measurements into a rule, finds where the rule stops, and uses it to build a forcemeter.

## Stretch and load

A spring with no load has its natural length, and it gets longer when a load hangs from it. The extension $x$ of the spring is its new length minus its natural length. In this chapter the symbol $x$ stands for this extension, not for a position.

@fig:spr-loads shows a spring of natural length \qty{10.0}{cm} with up to three loads of \qty{100}{g}. The first load stretches it by \qty{3.9}{cm}. The second load adds another \qty{3.9}{cm}, and so does the third. Equal steps of load give equal steps of extension, so the extension grows in proportion to the load.

::: figure fig:spr-loads {fig=s14-12-loads width=1}
One spring with no load and with one, two and three loads of \qty{100}{g}, drawn to scale next to a ruler. The dashed line marks the bottom of the spring with no load. Look at the gaps between the bottoms of the spring: they are all the same.
:::

Which force stretches the spring? The load hangs at rest, so the net force on it is zero (@sec:inr-equilibrium). The spring pulls up on the load as hard as the weight pulls it down. By the third law, the load pulls down on the spring with a force of the same size (@law:trd-third-law). So the force on the spring equals the weight of the load: \qty{0.981}{N} for each load of \qty{100}{g}.

## Hooke's law

The spring of @fig:spr-loads stretches by \qty{4.0}{cm} for each newton, and many springs, wires and rods behave in the same way. The rule has a name and a condition.

::: law law:spr-hooke (Hooke's law) {evidence=lab:spr-wire-modulus lean="none: an empirical law with a limit; the evidence is the loaded spring of this section, the wire of the lab and every spring that is used to measure a force"}
Below the limit of proportionality, the force that stretches a spring is proportional to its extension.
:::

**Hooke's law** in symbols is

$$ F = k x , $$ {#eq:spr-hooke}

where $F$ is the size of the force on the spring and $x$ is its extension. The number $k$ is the **spring constant** of the spring. It is the force for each metre of extension, so its unit is the newton per metre, N/m. A stiff spring has a large $k$ and needs a large force for a small extension, while a soft spring has a small $k$. The spring of @fig:spr-loads has $k = \qty{25}{N/m}$: a force of \qty{1}{N} stretches it by \qty{4}{cm}.

The law also works when you press a spring. Then $x$ is how much shorter the spring gets, and the spring pushes back. In both cases the force of the spring on the body at its end points back toward the natural length. This is the push of the spring in @sec:wgt-normal, where the atoms of a table act like small, stiff springs.

Robert Hooke found the rule about 1660. In 1676 he printed it as a puzzle of mixed letters, "ceiiinosssttuu", a common way at the time to claim an idea before publishing it. Two years later he gave the answer in Latin: "ut tensio, sic vis", "as the stretch, so the force" [@hooke1678, p. 1]. He hung a coil of wire on a nail and put weights in a pan at its lower end. If one ounce stretched the coil by one line, a twelfth of an inch, then two ounces stretched it by two lines. Hooke's word "tensio" means the stretch, not the tension of @sec:spr-tension.

## The graph and its limits

Plot the force on the spring up the page against its extension across. @eq:spr-hooke then gives a straight line through the origin, and its slope is the spring constant $k$, @fig:spr-hooke-graph. A stiff spring gives a steep line, and a soft spring gives a gentle one. This is how you find $k$ from many readings, with a line of best fit through the origin, as in the lab of @sec:drg-cases-lab.

::: figure fig:spr-hooke-graph {fig=s14-12-hooke-graph width=0.9 interactive=spr-hooke}
The force on the spring of @fig:spr-loads against its extension. The dots mark one to seven loads of \qty{100}{g}. The line is straight up to P, the limit of proportionality, and bends after it. E is the elastic limit. The dashed line shows the spring as seven loads are taken off. Look at where it meets the extension axis.
:::

The straight line does not go on for ever. Past a point P, the line bends and the spring stretches more for each new newton than before. The largest force for which the extension is proportional to the force is the **limit of proportionality** [@ling2016, Section 12.4]. Hooke's law holds only below it. For the spring of the figure it is \qty{5.5}{N}, between the weights of five and six loads.

A little past P lies a second point, E. Up to E, the spring goes back to its natural length when you take the load off. The largest force for which a body still returns to its natural length is the **elastic limit**. Past it the spring keeps a permanent stretch. The elastic limit of this spring is \qty{6.0}{N}, so six loads still leave it as good as new. Seven loads take it past E, and when they come off, it stays about \qty{5.6}{cm} longer than before. A spring that has been pulled past its elastic limit is damaged, and its old spring constant no longer fits.

The moving version of @fig:spr-hooke-graph lets you add loads one at a time and watch the spring and the point on the graph move.

## A forcemeter

A forcemeter, or spring balance, is a spring in a tube with a scale beside it, @fig:spr-forcemeter. Chapter 6 used it to measure forces (@sec:inr-force). Why does its scale have equal steps? Hooke's law gives the answer. The spring of a forcemeter for up to \qty{10}{N} has $k = \qty{100}{N/m}$, so each newton stretches it by \qty{1}{cm}. The marks for 1, 2, 3 newtons and so on are then equal steps of \qty{1}{cm} apart. A bag of \qty{0.50}{kg} pulls the pointer to \qty{4.9}{N}.

::: figure fig:spr-forcemeter {fig=s14-12-forcemeter width=0.9}
(a) A forcemeter with its case cut open to show the spring, and a scale of equal steps from 0 to \qty{10}{N}. (b) The same forcemeter with a bag on its hook. Look at the pointer: the spring is longer, and the pointer has moved down the scale.
:::

The scale holds only up to the limit of proportionality of the spring. Never hang a load past the last mark, because the spring could pass its elastic limit and then every reading would be wrong.

## A spring constant from two loads

You often know the loads and the lengths of a spring, but not its natural length. The difference of two readings then gives the spring constant, because the natural length drops out.

::: example ex:spr-k (A spring constant from two loads)
A spring hangs from a hook. With a load of \qty{0.200}{kg} it is \qty{15.0}{cm} long, and with a load of \qty{0.500}{kg} it is \qty{21.0}{cm} long, @fig:spr-k-example. Both loads are below its limit of proportionality. Find its spring constant and its natural length.

Inputs: $m_1 = \qty{0.200}{kg}$, $L_1 = \qty{0.150}{m}$, $m_2 = \qty{0.500}{kg}$, $L_2 = \qty{0.210}{m}$, $g = \const{g}$.

Estimate: the extra \qty{0.3}{kg} weighs about \qty{3}{N} and adds \qty{6}{cm} of length. That is about \qty{0.5}{N} for each centimetre, or \qty{50}{N} for each metre.

The extra load adds the extra weight $(m_2 - m_1) g = \qty{2.943}{N}$, and the spring gets longer by $L_2 - L_1 = \qty{0.060}{m}$. By @eq:spr-hooke the extra force divided by the extra extension is $k$:
$$ k = \frac{(m_2 - m_1) g}{L_2 - L_1} = \qty{49.05}{N/m} \approx \qty{49}{N/m} . $$

The first load, of weight $m_1 g = \qty{1.962}{N}$, gives the extension $x_1 = m_1 g / k = \qty{0.0400}{m}$. So the natural length is
$$ L_1 - x_1 = \qty{0.110}{m} = \qty{11.0}{cm} . $$

Units: newtons divided by metres give N/m.

Check: the result lies close to the estimate. The second load gives the extension $m_2 g / k = \qty{0.100}{m}$, and $\qty{11.0}{cm} + \qty{10.0}{cm} = \qty{21.0}{cm}$, the second length.
:::

::: figure fig:spr-k-example {fig=s14-12-k-example width=0.9}
The spring of @ex:spr-k with its two loads, next to a ruler. (a) The load of \qty{0.200}{kg}. (b) The load of \qty{0.500}{kg}. The dashed line marks the bottom of the spring with no load. Look at the extra length that the extra load gives.
:::

::: check chk:spr-hooke
1. A spring has $k = \qty{40}{N/m}$. Find its extension under a force of \qty{2.0}{N}.
2. A spring stretches by \qty{3.0}{cm} under a force of \qty{6.0}{N}. Find its spring constant.
3. Spring A has $k = \qty{20}{N/m}$ and spring B has $k = \qty{80}{N/m}$. Which one is stiffer, and how many times as far does the other one stretch under the same force?
4. A spring is loaded past its elastic limit and then unloaded. What do you see?
5. The spring of a forcemeter has $k = \qty{50}{N/m}$. How far apart are the marks for each newton on its scale?
:::
