---
title: Building a Green's function
---

The tent came from two straight lines, each zero at one nail, joined under the bag with a corner. Nothing in that argument needs the lines to be straight. Any linear equation of second order with a condition at each end has two solutions with no load, one that meets the left condition and one that meets the right. Join them at the load with the right corner, and you have its Green's function. This section turns that into a recipe, uses it for a heated wire that loses heat to the air, and finds that the response does not change when the load and the place you look swap over.

## The recipe

Write the equation in the form of Chapter 8, with a load $f(x)$:
$$ -\bigl(p(x)\,u'\bigr)' + q(x)\,u = f(x) , \qquad a < x < b , $$ {#eq:grn-general}
with one condition at $x = a$ and one at $x = b$, say $u = 0$ or $u' = 0$. The cord is the case $p = F_\mathrm{T}$ and $q = 0$. The Green's function $G(x, x')$ is the answer to the unit point load, $f = \delta(x - x')$, with the same two conditions.

Away from $x'$ the load is zero, so $G$ solves the equation with no load on each side. Let $u_1$ be a solution with no load that meets the condition at $a$, and $u_2$ one that meets the condition at $b$. To the left of the load $G$ must be a multiple of $u_1$, since nothing else meets the left condition, and to the right a multiple of $u_2$. Two conditions fix the two multiples. First, $G$ is continuous at $x'$, or the term $(pu')'$ would hold the derivative of a step, a delta in $u'$, and the load has no such part. Second, integrate @eq:grn-general over a short interval round $x'$. The term $qu$ is finite and gives nothing, and the load gives $1$:
$$ p(x')\bigl[G'(x'^+) - G'(x'^-)\bigr] = -1 . $$ {#eq:grn-jump}
This is the corner of the cord, @eq:grn-kink, with the tension replaced by $p$. Try $G = c\,u_2(x')\,u_1(x)$ on the left and $G = c\,u_1(x')\,u_2(x)$ on the right. Both are $c\,u_1(x')\,u_2(x')$ at $x = x'$, so $G$ is continuous for any $c$. The jump condition then sets $c = 1/C$, with
$$ G(x, x') = \frac{u_1(x_<)\,u_2(x_>)}{C} , \qquad C = p\,\bigl(u_1'u_2 - u_1u_2'\bigr) . $$ {#eq:grn-recipe}
The number $C$ looks as if it depends on where it is taken, but it does not. Its derivative is $(pu_1')'u_2 - u_1(pu_2')'$, since the two terms $pu_1'u_2'$ cancel. With no load $(pu')' = qu$ for both solutions, so the derivative is $qu_1u_2 - u_1qu_2 = 0$. So $C$ is one number for the whole interval, and you may work it out wherever it is easiest (@fig:grn-recipe).

The recipe fails when $C = 0$. Then $u_1$ and $u_2$ are the same solution up to a factor, one free shape that meets both end conditions at once, and no point load can be carried. A cord tied at both ends to rings that slide on smooth poles has the free shape $u = 1$: under a bag the rings just slide down. A wire with both ends wrapped against heat and no loss to the air has $\theta = 1$: the heater puts heat in, nothing takes it out, and no steady state exists.

::: figure fig:grn-recipe {fig=f4-11-recipe width=1}
The recipe @eq:grn-recipe for the heated wire of @ex:grn-wire, with $mL = 4.24$. (a) The solution $u_1 = \sinh mx$, zero at the left end, and the solution $u_2 = \sinh m(L - x)$, zero at the right end, each scaled to $1$ at its far end (dashed). (b) The Green's function for a load at $x' = L/3$: a multiple of $u_1$ on the left, a multiple of $u_2$ on the right, equal at $x'$, with its slope dropping by $1/p$ there (accent).
:::

For the cord the recipe gives the tent again. With $u_1 = x$ and $u_2 = L - x$, $C = F_\mathrm{T}\bigl[(L - x) + x\bigr] = F_\mathrm{T}L$, the same at every $x$. So $G = x_<(L - x_>)/(F_\mathrm{T}L)$, which is @eq:grn-string divided by $F_\mathrm{T}$. Here $G$ is in metres per newton, the dip for each newton of load.

## A wire that loses heat

A copper wire is clamped between two heavy brass blocks \qty{30}{cm} apart, which stay at the temperature of the room. A small heater clipped onto the wire puts \qty{0.20}{W} into it at one point. The heat flows along the wire toward the blocks, and on its way it leaks from the surface into the still air. Let $\theta(x)$ be how far the wire is above the room. In the steady state the heat into a short piece $\Delta x$ along the wire, $kA\,\theta''\,\Delta x$, must leave through its surface, $hP\,\theta\,\Delta x$, or come from the heater. Here $k$ is the conductivity of the copper, $A$ the area of the cross section, $P$ its perimeter, and $h$ the heat lost per area of surface for each kelvin above the room. So
$$ -kA\,\theta'' + hP\,\theta = Q\,\delta(x - x') , \qquad \theta(0) = \theta(L) = 0 . $$ {#eq:grn-wire}
This is @eq:grn-general with $p = kA$ and $q = hP$. With no load $\theta'' = m^2\theta$, with $m^2 = hP/(kA)$. The solution that is zero at the left block is $u_1 = \sinh mx$, and the one that is zero at the right block is $u_2 = \sinh m(L - x)$. At $x = 0$, where $u_1 = 0$ and $u_1' = m$, the constant is $C = kA\,m\sinh mL$. By @eq:grn-recipe
$$ G(x, x') = \frac{\sinh mx_<\,\sinh m(L - x_>)}{kA\,m\sinh mL} , $$ {#eq:grn-wire-green}
in kelvin per watt, and the heater raises the wire by $\theta = Q\,G(x, x')$.

The length $1/m$ is how far the heat gets along the wire before the air has taken most of it. Far from both blocks the two sines become exponentials, and $G$ falls by a factor $e$ for each length $1/m$ from the heater. Without the air, $m = 0$, and @eq:grn-wire-green becomes the tent of the cord with $kA$ in place of $F_\mathrm{T}$: the temperature then falls in a straight line from the heater to each block.

::: example ex:grn-wire (A heater on a copper wire)
The wire is \qty{1.0}{mm} across, with $k = \qty{400}{W/(m K)}$, and the still air takes about $h = \qty{20}{W/(m^2 K)}$ from it. The heater, \qty{0.20}{W}, sits at the middle, \qty{15}{cm} from each block. How hot does the wire get under the heater?

*Estimate.* Each half of the wire carries \qty{0.10}{W} away from the heater. If the air took nothing, the half would need the slope $\theta' = \qty{0.10}{W}/(kA)$, with $kA = \qty{400}{W/(m K)}\times\qty{7.85e-7}{m^2} = \qty{3.14e-4}{W m/K}$. That is \qty{318}{K/m}, and over \qty{15}{cm} it would make the heater \qty{48}{K} hot. The air takes heat all along the way, so the real rise is smaller.

*Solution.* The perimeter is $P = \pi\times\qty{1.0}{mm} = \qty{3.14e-3}{m}$, so
$$ m^2 = \frac{hP}{kA} = \frac{\qty{20}{W/(m^2 K)}\times\qty{3.14e-3}{m}}{\qty{3.14e-4}{W m/K}} = \qty{200}{m^{-2}} , \qquad \frac{1}{m} = \qty{7.1}{cm} . $$
Then $mL = 4.24$. At $x = x' = L/2$, @eq:grn-wire-green gives $G = \sinh^2(mL/2)/(kA\,m\sinh mL) = \tanh(mL/2)/(2kA\,m) = \qty{109}{K/W}$, and
$$ \theta = \qty{0.20}{W}\times\qty{109}{K/W} = \qty{21.9}{K} . $$

*Check.* The blocks are two lengths $1/m$ from the heater. On a wire with no ends the rise would be $Q/(2kA\,m) = \qty{22.5}{K}$, and the blocks pull it down a little, by the factor $\tanh(mL/2) = 0.972$. The heat adds up as well. The slope at each block is $\theta'(0) = Q\,m\sinh(mL/2)/(kA\,m\sinh mL)$, so the two blocks take $2kA\,\theta'(0) = \qty{0.047}{W}$, and the air takes the other \qty{0.153}{W}.
:::

::: figure fig:grn-wire {fig=f4-11-wire width=1}
The wire of @ex:grn-wire, \qty{30}{cm} long between two blocks at the temperature of the room, with the heater of \qty{0.20}{W}. (a) The rise $\theta$ along the wire for the heater at the middle (accent), \qty{21.9}{K} under it, and the straight lines that the wire would follow with no air (dashed), \qty{47.7}{K} under it. (b) The rise for the heater at \qty{5}{cm} (accent) and at \qty{15}{cm} (dashed). With the heater at \qty{5}{cm} the point at \qty{15}{cm} rises by \qty{4.08}{K}. With the heater at \qty{15}{cm} the point at \qty{5}{cm} rises by the same \qty{4.08}{K} (dots).
:::

## Swapping the load and the look

Move the heater to $x' = \qty{5}{cm}$, near the left block. The wire under it rises by \qty{17.0}{K}, and the point at \qty{15}{cm} by \qty{4.08}{K}. Now put the heater at \qty{15}{cm} and read the point at \qty{5}{cm}. It rises by \qty{4.08}{K} again, to three figures (@fig:grn-wire). That is not a coincidence of the numbers. In @eq:grn-recipe, swapping $x$ and $x'$ leaves $x_<$ and $x_>$ as they were, so
$$ G(x, x') = G(x', x) . $$ {#eq:grn-reciprocity}
The response at $x$ to a load at $x'$ equals the response at $x'$ to the same load at $x$. This is the **reciprocity of response**. The cord shows it too. A bag at a quarter pulls the middle down by \qty{12.3}{mm}, and the same bag at the middle pulls the quarter down by \qty{12.3}{mm} (@fig:grn-reciprocity). The two shapes differ, yet the two readings agree.

The symmetry is not an accident of the formula, either. It comes from the form @eq:grn-general, the form of Chapter 8. Write $\mathcal{L}u = -(pu')' + qu$ as there, and take the responses $G_1(x) = G(x, x_1)$ and $G_2(x) = G(x, x_2)$ to loads at two points, so that $\mathcal{L}G_1 = \delta(x - x_1)$ and $\mathcal{L}G_2 = \delta(x - x_2)$. Both meet the end conditions of the problem, so the end values in Green's identity @eq:stl-green vanish, and the identity says $\int_a^b (G_2\,\mathcal{L}G_1 - G_1\,\mathcal{L}G_2)\,\mathrm{d}x = 0$. Each delta picks out one value:
$$ \int_a^b \bigl[G_2\,\delta(x - x_1) - G_1\,\delta(x - x_2)\bigr]\,\mathrm{d}x = G(x_1, x_2) - G(x_2, x_1) = 0 . $$
So any equation of the form @eq:grn-general, with the same kind of condition on both functions at each end, has a symmetric Green's function. In the language of F3, Chapter 11, $\mathcal{L}$ is a symmetric matrix and $G$ is its inverse, and the inverse of a symmetric matrix is symmetric. Maxwell found the rule for the frames of bridges in 1864: a load at one joint moves a second joint as much as the same load at the second joint moves the first [@maxwell1864]. Engineers use it to save work. To learn how much a load placed anywhere on a beam bends it at one point B, they need not move the load along the beam. They put one load at B and measure the shape of the whole beam.

The rule holds when the equation has the form @eq:grn-general as it stands. Let the wire itself move along its length at the speed $v$, as it does when it is drawn through a mill. Each piece then carries its heat with it, and the equation gains the term $\rho c A v\,\theta'$, where $\rho c$ is the heat needed to warm a cubic metre of copper by one kelvin. Every equation of second order can still be brought to the form of Chapter 8: here the factor $\mu(x) = e^{-\rho c v x/k}$ makes $-kA\theta'' + \rho c A v\,\theta'$ into $-(kA\mu\theta')'/\mu$. But the factor multiplies the load as well, and what comes out symmetric is $G(x, x')/\mu(x')$, not $G$. A heater upstream then warms a point downstream more than the other way round, by the factor $\mu(x')/\mu(x) = e^{\rho c v(x - x')/k}$.

::: figure fig:grn-reciprocity {fig=f4-11-reciprocity width=1}
Reciprocity on the cord of @fig:grn-opening, with the dips ten times deeper than they are. (a) A bag of \qty{50}{g} at the quarter A: the cord is down by \qty{18.4}{mm} at A and \qty{12.3}{mm} at the middle B. (b) The same bag at B: the cord is down by \qty{24.5}{mm} at B and by the same \qty{12.3}{mm} at A (accent dots).
:::

::: check chk:grn-construction
1. Use the recipe @eq:grn-recipe with $u_1 = x$ and $u_2 = L - x$ for $-u'' = f$, with $u = 0$ at both ends. Work out $C$ at $x = 0$ and at $x = L$.
2. In @eq:grn-wire, what are the units of $p$, of $q$ and of $G$?
3. The heater of @ex:grn-wire at \qty{5}{cm} raises the point at \qty{10}{cm} by \qty{8.37}{K}. How far does the same heater at \qty{10}{cm} raise the point at \qty{5}{cm}?
:::
