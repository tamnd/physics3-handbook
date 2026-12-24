---
title: The Gibbs energy and enthalpy
---

Put an ice cube on a plate in the kitchen. It melts, and nobody helps it. Look at its energy, though, and it goes uphill: every gram must take in \qty{333}{J} before it is water. Put the plate in the freezer, and the water goes downhill again and freezes, also by itself. The substance is the same, and so are the two energies. Only the temperature is different. A ball that rolled uphill on warm days would surprise us. Why does the ice do it?

## Work in the open air

The ice stands in the open. So do most things that happen in a kitchen, a cell or a leaf. Their temperature is that of the room, and their pressure is that of the air. When the volume of such a system grows by $\Delta V$, it has to push the air away, and the work $p\,\Delta V$ goes there. Only the rest is useful:
$$ W_\mathrm{use} = W_\mathrm{out} - p\,\Delta V \le -\Delta F - p\,\Delta V = -\Delta\left(F + pV\right) . $$
In the last step the pressure is fixed, so it can go inside the change. We met this move in @sec:cal-cp-cv, where it turned $U$ into the enthalpy $H = U + pV$.

::: definition def:fre-gibbs (Gibbs energy)
The **Gibbs energy** $G$ of a system is its enthalpy less its temperature times its entropy,
$$ G = H - TS = U + pV - TS . $$ {#eq:fre-gibbs}
It is a function of state, measured in joules. It is also called the Gibbs free energy.
:::

Let a system start and end at the temperature $T$ and the pressure $p$ of its surroundings, and trade heat with nothing else. The useful work that it gives is at most the fall of its Gibbs energy:
$$ W_\mathrm{use} \le -\Delta G . $$ {#eq:fre-work-g}
This is the rule for a cell. Its useful work is the electrical work that it does in a wire. We come back to it later in the chapter.

If no useful work is done, the rule says that the Gibbs energy can only fall. A process at a fixed temperature and pressure runs by itself only if
$$ \Delta G = \Delta H - T\,\Delta S \le 0 , $$ {#eq:fre-dg-rule}
and at the lowest $G$ nothing more happens. The first term is the heat that the process takes in. The second is the price that the room pays for the entropy of the system. The sign of the sum decides.

## Ice or water

Melting takes in heat, so $\Delta H$ is positive and speaks against it. It also gives the molecules more freedom, so $\Delta S$ is positive and speaks for it. The temperature decides how much this counts (@fig:fre-ice-water).

::: example ex:fre-ice (Three temperatures)
A kilogram of ice takes in \qty{333.4}{kJ} as it melts, and its entropy grows by \qty{1.2207}{kJ/K} [@feistel2006]. Take both as fixed near \qty{0}{°C}. Find $\Delta G$ of melting at \qty{-10}{°C}, \qty{0}{°C} and \qty{10}{°C}.

*Solve.* At \qty{263.15}{K} the second term is $263.15 \times 1.2207 = \qty{321.2}{kJ}$, so $\Delta G = \qty{+12.2}{kJ}$. At \qty{273.15}{K} it is \qty{333.4}{kJ}, so $\Delta G = 0$. At \qty{283.15}{K} it is \qty{345.6}{kJ}, so $\Delta G = \qty{-12.2}{kJ}$.

*Check.* In the freezer melting would raise $G$, so it is the freezing that runs. In the kitchen melting lowers $G$, and the ice melts. At \qty{0}{°C} the two states have the same $G$, and ice and water can lie side by side for hours. This is what a melting point is. The heat capacities of ice and water differ, so the true value at \qty{-10}{°C} is about three hundredths smaller.
:::

::: figure fig:fre-ice-water {fig=t1-10-ice-water width=0.9}
The Gibbs energy of a kilogram of ice and of a kilogram of water at the pressure of the air, against the temperature. Both are counted from their common value at \qty{0}{°C}. The slope of each line is minus the entropy, so the line of the water falls faster. The lower line wins, and it is drawn strong.
:::

The figure shows the same as two lines. Each falls as the temperature rises, and the line of the water falls faster, since water has more entropy. The lines cross once. To the left of the crossing the ice is lower, and to the right the water is. So the ice cube does go downhill in the kitchen. The hill is that of $G$, and warming the room tilts it.

## Four energies, one family

Two steps have led from one energy to another. Adding $pV$ makes a quantity fit for a fixed pressure, and taking away $TS$ makes it fit for a fixed temperature. You can do neither, one or both, and that gives four energies. Their changes follow from $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$ as in @der:fre-df. For the Gibbs energy, add $\mathrm{d}(pV) = p\,\mathrm{d}V + V\,\mathrm{d}p$ to @eq:fre-df:
$$ \mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p . $$ {#eq:fre-dg}

| Energy | Its change | Its variables | What its fall gives |
| --- | --- | --- | --- |
| $U$ | $T\,\mathrm{d}S - p\,\mathrm{d}V$ | $S$, $V$ | the work with no heat |
| $H = U + pV$ | $T\,\mathrm{d}S + V\,\mathrm{d}p$ | $S$, $p$ | the heat given out at a fixed $p$ |
| $F = U - TS$ | $-S\,\mathrm{d}T - p\,\mathrm{d}V$ | $T$, $V$ | the most work at a fixed $T$ |
| $G = H - TS$ | $-S\,\mathrm{d}T + V\,\mathrm{d}p$ | $T$, $p$ | the most useful work at a fixed $T$ and $p$ |

Each of the four is called a **thermodynamic potential**. The name comes from mechanics, where the slope of the potential energy gives the force. Here the slopes give $T$, $p$, $S$ and $V$. That works only if each potential is written in its own two variables. Take the energy of an ideal gas as a function of its temperature, $U = C_VT$. It says nothing about the volume, so nobody can find the pressure from it. As a function of $S$ and $V$ it holds everything, as @exr:ent-energy-of-s showed.

You need not learn the four lines by heart. The square of @fig:fre-square holds them. Each potential stands on a side, between its two variables. For the number that goes with the step of a variable, walk along the diagonal to the opposite corner. If you walk along an arrow, the sign is plus, and if you walk against it, the sign is minus.

::: figure fig:fre-square {fig=t1-10-square width=0.6 interactive=fre-square}
The square of the four potentials. $G$ stands between its variables $T$ and $p$. From $T$ the diagonal leads against the arrow to $S$, which gives $-S\,\mathrm{d}T$. From $p$ it leads along the arrow to $V$, which gives $+V\,\mathrm{d}p$.
:::

## A variable for a slope

It looks like a trick that taking away the product $TS$ should turn a function of $S$ into a function of $T$. But a picture shows why it works, and that nothing gets lost on the way.

Draw the energy of a mole of nitrogen against its entropy at a fixed volume (@fig:fre-legendre). By @eq:ent-fundamental the slope of the curve is the temperature. We cannot buy an instrument that sets the entropy of a gas. A thermostat sets the temperature, so we want to name a point of the curve by its slope. The slope is not enough to draw the curve, though. We must also know how high each tangent lies.

::: derivation der:fre-legendre (The Legendre transform)
Let $f(x)$ be a curve whose slope $m = \mathrm{d}f/\mathrm{d}x$ grows with $x$. Then each slope belongs to one point.

1. The tangent at $x$ has the slope $m$. On the way back from $x$ to zero it falls by $mx$, so it meets the vertical axis at the height
$$ g = f - mx . $$ {#eq:fre-legendre}
2. Move to a point close by. Then $\mathrm{d}g = \mathrm{d}f - m\,\mathrm{d}x - x\,\mathrm{d}m$, and $\mathrm{d}f = m\,\mathrm{d}x$. So
$$ \mathrm{d}g = -x\,\mathrm{d}m . $$

The height $g$ is thus a function of $m$, and its slope gives back $-x$. This $g(m)$ is the Legendre transform of $f(x)$.
:::

::: lean der:fre-legendre
Lean checks this derivation near a slope $m$ of the curve. The point $x(m)$ with this slope must have a derivative, which is an assumption here. Then the tangent meets the vertical axis at $f - mx$, and the derivative of $g(m) = f - mx$ is $-x$.
:::

Now read $U$ for $f$ and $S$ for $x$. The slope is $T$, and the height where the tangent meets the axis is $U - TS$. So $F$ is what the tangents of $U$ cut off on the axis. In @fig:fre-legendre the tangent at \qty{400}{K} touches the curve at \qty{8.31}{kJ} and meets the axis at \qty{5.92}{kJ}.

::: figure fig:fre-legendre {fig=t1-10-legendre width=1 interactive=fre-legendre}
From $U$ to $F$ for a mole of nitrogen at a fixed volume. The entropy is counted from the state at \qty{300}{K}. (a) The energy against the entropy, with the tangents for \qty{200}{K}, \qty{300}{K} and \qty{400}{K}. (b) The heights at which the tangents meet the axis, against their slopes. This is the curve $F(T)$.
:::

If you have all the tangents, you have the curve, since it is the edge that they leave free. So $F(T)$ holds what $U(S)$ held. Do the same to $F$, and $U$ comes back. The step from $U$ to $H$ is one more transform, from the variable $V$ to the slope $-p$, and $G$ takes both steps. Mechanics uses the transform to pass from velocities to momenta. Its mathematics, with the exact condition on the curve, is in Math 3.0 (math3:N2).

::: check chk:fre-gibbs
1. A reaction at \qty{298}{K} has $\Delta H = \qty{-50}{kJ}$ and $\Delta S = \qty{-100}{J/K}$. Does it run by itself? At which temperature does this change?
2. Which potential fits each case? (a) A reaction in a sealed steel pot in a water bath. (b) A reaction in an open beaker in the same bath. (c) A gas that is squeezed in a cylinder with insulation all round.
3. Read $\mathrm{d}H$ from the square of @fig:fre-square.
4. The Gibbs energy of water at \qty{25}{°C} is measured against the pressure. What is the slope of the line?
5. At the pressure of the air and \qty{110}{°C}, which has the lower $G$, a kilogram of water or a kilogram of steam?
:::
