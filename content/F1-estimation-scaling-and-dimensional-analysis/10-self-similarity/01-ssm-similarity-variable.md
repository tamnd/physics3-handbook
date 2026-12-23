---
title: A problem with no scale
---

Most problems bring a size of their own: a pendulum has its length, and a steak has its thickness. The answers are then numbers times these sizes. Some problems bring no size at all, and they have a special form of solution. Its shape stays the same while it grows, and the dimensions by themselves tell you how fast it grows.

## Sugar at the bottom of a glass

A layer of sugar lies at the bottom of a tall glass of still water. The water that touches the sugar holds as much sugar as it can, the concentration $c_\mathrm{s}$. From there the sugar spreads up by diffusion, the slow mixing that the motion of the molecules makes. How fast it spreads depends on one number of the sugar and the water, the diffusion coefficient $D$, with the unit $\unit{m^2/s}$. @sec:ssm-diffusion gives its meaning.

What is the concentration $c$ at the height $x$ above the sugar at the time $t$? Take the glass so tall that the sugar does not reach the top during the time that you watch. The walls are far apart, and the water does not move, so $c/c_\mathrm{s}$ can depend only on $x$, $t$ and $D$. The list $c/c_\mathrm{s}$, $x$, $t$, $D$ has $n = 4$ quantities and $r = 2$ dimensions, length and time. So it has $k = 2$ groups, and one of them is $c/c_\mathrm{s}$ itself. The other must hold $x$ and $t$, and $D t$ is the only product of $D$ and $t$ with the dimension of a squared length. So the law is
$$ \frac{c}{c_\mathrm{s}} = F\!\left( \frac{x}{\sqrt{D t}} \right) , $$ {#eq:ssm-step-form}
with a function $F$ that the dimensions cannot give.

The group
$$ \eta = \frac{x}{\sqrt{D t}} $$ {#eq:ssm-eta}
is the **similarity variable** of the problem. The concentration depends on the height and the time only through $\eta$, and this strong statement came from the list and nothing else. The diffusion coefficient gives no length and no time by itself. A length would need a time to go with it, and the problem holds none.

## The profile keeps its shape

Take any level of the concentration, say one half of $c_\mathrm{s}$. By @eq:ssm-step-form it sits at one value $\eta_{1/2}$ of the similarity variable at all times. Its height is
$$ x_{1/2} = \eta_{1/2} \sqrt{D t} , $$ {#eq:ssm-level}
so it rises as the square root of the time, and to climb twice as high takes four times as long. Every other level moves in the same way, each with its own $\eta$. So the curve of $c$ against $x$ is the same curve at each time, stretched along $x$ by the factor $\sqrt{t}$. A solution of this kind is a **self-similar solution**. You found its law of growth without solving any equation.

The diffusion equation of @sec:ssm-diffusion gives the function. For this problem it is $F(\eta) = \operatorname{erfc}(\eta/2)$, where erfc is the complementary error function of math3:N1. We state it without proof, and @fig:ssm-profiles shows it at four times, against the height and against $\eta$.

::: figure fig:ssm-profiles {fig=f1-10-profiles width=1 interactive=ssm-collapse}
The concentration of sugar above a layer at the bottom of still water, from the solution $c/c_\mathrm{s} = \operatorname{erfc}(\eta/2)$ with $D = \qty{1e-9}{m^2/s}$. On the left it is plotted against the height at four times. On the right the same four curves are plotted against $\eta = x/\sqrt{Dt}$, and they lie on one curve.
:::

::: example ex:ssm-sugar-half (The level of one half)
The function is $\operatorname{erfc}(\eta/2)$, and $\operatorname{erfc}(0.477) = 0.5$. Take $D = \qty{1e-9}{m^2/s}$, a round value for a small molecule in water. Find the height of the level $c = c_\mathrm{s}/2$ after 1 hour and after 64 hours.

*The similarity variable.* The level of one half has $\eta_{1/2}/2 = 0.477$, so $\eta_{1/2} = 0.954$.

*After 1 hour.* $\sqrt{D t} = \sqrt{10^{-9} \times 3600}\ \unit{m} = \qty{1.90}{mm}$, so by @eq:ssm-level $x_{1/2} = 0.954 \times 1.90 = \qty{1.81}{mm}$.

*After 64 hours.* The time is 64 times longer, so the height is $\sqrt{64} = 8$ times larger, $\qty{14.5}{mm}$.

*Check.* In nearly three days the sugar climbs less than 2 cm, so diffusion in water is slow. A cup of tea is sweet in a minute only because you stir it.
:::

## Data on one curve

The right panel of @fig:ssm-profiles suggests a test for real data. Measure $c$ at many heights and times, and plot $c/c_\mathrm{s}$ against $x/\sqrt{Dt}$. If the points fall on one curve, the problem has no hidden scale, and the law of growth is $\sqrt{t}$. This test is called a *data collapse*. It needs no theory of $F$, and it works when you do not know $F$ at all.

You can also turn the test round when you do not know the exponent of the growth. Plot the data against $x/t^{\beta}$ for several values of $\beta$. Only the right exponent puts all the times on one curve. When the profiles do not collapse for any $\beta$, the problem has a scale of its own.

## When a scale comes in

The glass has a height $H$. Add it to the list, and a third group comes in: $c/c_\mathrm{s} = F(x/H, Dt/H^{2})$. Now two variables hold the place and the time, and the profile can change its shape. It does so when the sugar reaches the top. Water cannot carry sugar out through the surface, so the sugar piles up there, and the curve flattens. In the end the glass holds the same concentration everywhere.

So the self-similar solution holds only while $\sqrt{Dt}$ is much smaller than $H$. It also needs a time much longer than any time of the start, such as the time for the sugar to dissolve at the bottom. Between these two limits the problem forgets both its start and its walls. The end of this chapter returns to such intermediate times.

The method works in the same way for every problem of this kind.

- List the quantities that the answer can depend on.
- Check that the constants of the list give no length and no time of their own.
- Then the place and the time come into the answer only through one group, the similarity variable.
- Read the law of growth from that group.

::: check chk:ssm-similarity-variable
1. A level of the sugar stands 3 mm above the layer after 2 hours. When does it stand 6 mm above the layer?
2. A long cold iron bar has one end put into hot water at $t = 0$. Its thermal diffusivity is $D$. Find the similarity variable for the temperature along the bar.
3. Why does the profile stop keeping its shape when the sugar reaches the top of the glass?
:::
