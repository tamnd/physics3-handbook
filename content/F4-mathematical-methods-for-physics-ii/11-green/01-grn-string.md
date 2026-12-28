---
title: The point load
---

A cord under one bag is the simplest problem with a load, and it is the one that solves all the others. This section finds its shape from the forces at the bag. It then shows why the shape under any load is a sum of such shapes, and it uses that sum for the sag of a cord under its own weight and of a power line.

## The tent

Let a cord of length $L$ be stretched between two nails with the tension $F_\mathrm{T}$, and let $u(x)$ be how far it hangs below the straight line between the nails, at the distance $x$ from the left nail. A bag of weight $F$ hangs at $x = x'$. Everywhere else the cord carries no load. A piece of cord with no load has only the two pulls of the cord beyond it acting on it, and they must balance. So each piece is straight, and the cord is two straight lines from the nails to the bag (@fig:grn-forces).

The bag fixes how steep the lines are. Let the cord be at the depth $d$ under the bag. The left piece then has the slope $d/x'$ and the right piece the slope $d/(L - x')$. Each piece pulls on the bag with the tension $F_\mathrm{T}$ along itself. For small slopes the upward part of each pull is $F_\mathrm{T}$ times the slope, and the two upward parts carry the bag:
$$ F_\mathrm{T}\left(\frac{d}{x'} + \frac{d}{L - x'}\right) = F , \qquad d = \frac{F}{F_\mathrm{T}}\,\frac{x'(L - x')}{L} . $$ {#eq:grn-tent-depth}
The dip is deepest for a bag at the middle, $FL/(4F_\mathrm{T})$, and it falls to zero as the bag moves to a nail.

::: figure fig:grn-forces {fig=f4-11-forces width=1}
The forces at the bag. (a) The cord under one bag at $x'$ is two straight pieces. At the bag the two pieces pull with the tension $F_\mathrm{T}$ along themselves (accent arrows), and the weight $F$ pulls down. The upward parts of the two pulls carry the weight. (b) The slope $u'$ of the cord against $x$: it is $d/x'$ on the left and $-d/(L - x')$ on the right, and it drops by $F/F_\mathrm{T}$ at the bag.
:::

The same result comes from the equation of the cord. Take a short piece between $x$ and $x + \Delta x$ that carries the load $w\,\Delta x$, with $w$ in newtons per metre. The cord beyond its right end pulls it down with $F_\mathrm{T}\,u'(x + \Delta x)$, and the cord beyond its left end pulls it up with $F_\mathrm{T}\,u'(x)$, since $u$ is measured downward. The difference of the two pulls carries the load, and as $\Delta x$ shrinks
$$ -F_\mathrm{T}\,u'' = w(x) , \qquad u(0) = u(L) = 0 . $$ {#eq:grn-cord}
This is the steady form of the string of Chapter 6, with a load. A bag is a load with no length, $w = F\,\delta(x - x')$. Away from the bag $u'' = 0$, so the cord is straight there. Integrate @eq:grn-cord over a short interval round $x'$. The left side gives the change of the slope and the right side gives $F$:
$$ u'(x'^+) - u'(x'^-) = -\frac{F}{F_\mathrm{T}} . $$ {#eq:grn-kink}
The cord is continuous at the bag, but its slope drops by $F/F_\mathrm{T}$. This is the force balance of @fig:grn-forces again, read off the slopes.

Divide the shape by $F/F_\mathrm{T}$. What is left depends only on where the bag hangs and where you look. With $x_<$ the smaller and $x_>$ the larger of $x$ and $x'$, it is
$$ G(x, x') = \frac{x_<\,(L - x_>)}{L} , \qquad -\frac{\partial^2 G}{\partial x^2} = \delta(x - x') , \qquad G(0, x') = G(L, x') = 0 . $$ {#eq:grn-string}
It rises as $x(L - x')/L$ from the left nail, and it falls as $x'(L - x)/L$ to the right nail. The two lines meet at the height $x'(L - x')/L$ at $x = x'$, and the slope drops by $(L - x')/L + x'/L = 1$ there. This is the **response to a point load**: the shape that a unit load at $x'$ gives the cord, here in units of $F/F_\mathrm{T}$. It is the Green's function of the cord, and the shape under the bag is $u = (F/F_\mathrm{T})\,G(x, x')$ (@fig:grn-tents).

::: example ex:grn-quarter (A bag at a quarter)
The elastic cord of @fig:grn-opening is \qty{1.20}{m} long with the tension \qty{6.0}{N}. A bag of \qty{50}{g} hangs at $x' = \qty{30}{cm}$. How far down does the cord go under the bag, and at the middle?

*Estimate.* At the middle the bag would pull the cord down by $FL/(4F_\mathrm{T})$. The weight is $F = \qty{0.050}{kg}\times\qty{9.81}{m/s^2} = \qty{0.49}{N}$, so that is about $0.49\times 1.2/24$ metres, near \qty{25}{mm}. A bag nearer a nail pulls the cord down less, so the dip under the bag is somewhat smaller.

*Solution.* By @eq:grn-tent-depth the dip under the bag is
$$ d = \frac{\qty{0.4905}{N}}{\qty{6.0}{N}}\times\frac{\qty{0.30}{m}\times\qty{0.90}{m}}{\qty{1.20}{m}} = \qty{18.4}{mm} . $$
The middle, $x = \qty{60}{cm}$, lies to the right of the bag. There $G = x'(L - x)/L = \qty{0.15}{m}$, so the cord is $(0.4905/6.0)\times\qty{0.15}{m} = \qty{12.3}{mm}$ down.

*Check.* The left piece has the slope $\qty{18.4}{mm}/\qty{30}{cm} = 0.061$ and the right piece $0.020$. Both are small, as the model needs. Their upward pulls are $\qty{6.0}{N}\times 0.061 = \qty{0.368}{N}$ and $\qty{0.123}{N}$, which add up to the weight \qty{0.49}{N}. The left piece is steeper, so it carries three quarters of the bag. The nail nearer the bag carries more of the weight.
:::

::: figure fig:grn-tents {fig=f4-11-tents width=1 interactive=grn-loads}
The Green's function @eq:grn-string of a cord of length $L$, drawn downward as the cord hangs. (a) The tents for a unit load at $x' = L/4$, $L/2$ and $3L/4$. The corners lie on the parabola $x'(L - x')/L$ (dotted), the depth under the load. (b) The cord under bags at $L/4$ and $2L/3$ (accent) and the tent of each bag (dashed), which add up to it. In the moving figure, place up to three bags on the cord and set their masses. The cord is the sum of their tents.
:::

## Two bags and the row of kicks

Why does the tent solve the problem for two bags? Because @eq:grn-cord is linear. If $u_1$ is the shape under the load $w_1$ and $u_2$ the shape under $w_2$, then $-F_\mathrm{T}(u_1 + u_2)'' = w_1 + w_2$. The sum is zero at the nails, so it is the shape under both loads. This holds as long as the tension does not change with the load and the slopes stay small. Then each bag pulls the cord down by its own tent, whatever the other bags do.

For the two bags of @fig:grn-opening, at \qty{30}{cm} and \qty{80}{cm}, the cord at the first bag is down by its own \qty{18.4}{mm} plus $(0.4905/6.0)\times G(0.30, 0.80) = \qty{8.2}{mm}$ from the second, \qty{26.6}{mm} in all. At the second bag it is down by $\qty{21.8}{mm} + \qty{8.2}{mm} = \qty{30.0}{mm}$. Between and beyond the bags the cord is again straight, since a sum of straight pieces is straight. A load spread along the cord is no different. Cut it into short slices. The slice between $x'$ and $x' + \mathrm{d}x'$ is a bag of the weight $w(x')\,\mathrm{d}x'$, and its tent is $w(x')\,\mathrm{d}x'\,G(x, x')/F_\mathrm{T}$. The cord adds the tents of all the slices (@fig:grn-row):
$$ u(x) = \frac{1}{F_\mathrm{T}}\int_0^L G(x, x')\,w(x')\,\mathrm{d}x' . $$ {#eq:grn-string-response}
This is the row of kicks of Chapter 4, @eq:dlt-convolution, laid out along the cord in place of along time. One shape, found once, gives the answer to every load.

::: figure fig:grn-row {fig=f4-11-row width=1}
A load spread evenly along the cord, as a row of point loads. (a) The load cut into eight slices, each a small bag at its centre, and the tent of each slice (thin). (b) The sum of the eight tents (accent dots at the corners) against the parabola $wx(L - x)/2F_\mathrm{T}$ of @eq:grn-sag (thin). The corners lie deeper than the parabola, all by the same $wh^2/8F_\mathrm{T}$ for slices of the width $h = L/8$, which is $1/64$ of the sag at the middle. Slices half as wide make that gap four times smaller.
:::

For a load that is the same everywhere, $w(x') = w$, the integral splits at $x' = x$. To the left of $x$ the tent is $x'(L - x)/L$, and to the right it is $x(L - x')/L$:
$$ u(x) = \frac{w}{F_\mathrm{T}L}\left[(L - x)\int_0^x x'\,\mathrm{d}x' + x\int_x^L (L - x')\,\mathrm{d}x'\right] = \frac{w\,x(L - x)}{2F_\mathrm{T}} . $$ {#eq:grn-sag}
It is a parabola with the sag $wL^2/(8F_\mathrm{T})$ at the middle. Put it into @eq:grn-cord, and $-F_\mathrm{T}u'' = w$, as it must be. The elastic cord itself weighs about \qty{4}{g} per metre, so $w = \qty{0.039}{N/m}$ and its sag is $\qty{0.039}{N/m}\times(\qty{1.20}{m})^2/(8\times\qty{6.0}{N}) = \qty{1.2}{mm}$. That is small next to the \qty{18}{mm} of one bag, and the cord's own weight can be left out.

::: example ex:grn-power-line (The sag of a power line)
A high-voltage line hangs between two towers \qty{300}{m} apart. Its conductor is of the common kind called Drake, steel wires inside aluminium wires, with the mass \qty{1.628}{kg} per metre. It is strung with the tension \qty{28}{kN}, a fifth of the tension that breaks it. How far does it sag at the middle of the span?

*Estimate.* The whole span weighs about $1.6\times 10\times 300 = \qty{4800}{N}$. Hung as one bag at the middle, that weight would pull the middle down by $\qty{4800}{N}\times\qty{300}{m}/(4\times\qty{28}{kN}) \approx \qty{13}{m}$, by @eq:grn-tent-depth. The real weight is spread along the span, and the parts near the towers pull the middle down less, so the sag is smaller, perhaps half.

*Solution.* The load is $w = \qty{1.628}{kg/m}\times\qty{9.81}{m/s^2} = \qty{15.97}{N/m}$. By @eq:grn-sag the sag is
$$ \frac{wL^2}{8F_\mathrm{T}} = \frac{\qty{15.97}{N/m}\times(\qty{300}{m})^2}{8\times\qty{28000}{N}} = \qty{6.42}{m} . $$
That is half of the estimate: a weight spread along the span pulls the middle down half as far as the same weight all at the middle.

*Check.* At the towers the line has the slope $4s/L = 0.086$, still small, so the parabola holds. The exact shape of a hanging cable is the catenary, whose sag is $(F_\mathrm{T}/w)\bigl(\cosh(wL/2F_\mathrm{T}) - 1\bigr) = \qty{6.421}{m}$. That is only \qty{4}{mm} more than the parabola (@fig:grn-sag). On a hot day the metal is longer, the tension lower, and the line sags more.
:::

::: figure fig:grn-sag {fig=f4-11-sag width=1}
The power line of @ex:grn-power-line. (a) The span of \qty{300}{m} drawn to scale, with a sag of \qty{6.42}{m} at the middle: the line looks almost straight. (b) The same line with the height drawn twenty times larger: the parabola of @eq:grn-sag (accent) and the catenary (dashed), \qty{4}{mm} apart at the middle, too close to tell apart.
:::

::: check chk:grn-string
1. A bag of \qty{100}{g} hangs at the middle of the cord of @ex:grn-quarter. How far down does the middle go? Are the slopes still small?
2. Why is the cord straight between two bags, even though both bags pull on it?
3. A cord \qty{1.20}{m} long with the tension \qty{6.0}{N} carries an even load, and its middle sags by \qty{5.0}{mm}. What is the load in grams per metre?
:::
