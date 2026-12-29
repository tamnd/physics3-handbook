---
title: Tunnelling rates again
---

In Chapter 3 you cut a hill into slices and found $T \approx e^{-G}$ (@eq:tnl-gamow). For a square barrier there was a factor in front, up to 4. For a smooth hill we promised that 1 is a good value, and gave no reason. Now you can see where such a factor comes from. It has nothing to do with the inside of the hill. It is made at the two edges.

## Two kinds of edges

Take a particle with the energy $E$ from the left. Close to the first edge there is a wave that comes in, a wave that goes back, and a tail. How large is the tail? This depends on the form of the edge.

::: derivation der:vwk-edges (What an edge lets in)
*A sharp edge.* The potential jumps from below $E$ to above $E$. On the left the wave number is $k$, on the right the tail has the constant $\kappa$. The value and the slope must fit at the edge, as in Chapter 3. For an incoming wave of the height 1 the tail starts with the height
$$ t = \frac{2k}{k + i\kappa} , \qquad |t|^2 = \frac{4k^2}{k^2 + \kappa^2} . $$

*Take out the general part.* By @eq:vwk-wkb the height of the wave is $C/\sqrt{k}$, with $k = p/\hbar$. By @eq:vwk-tail the height of the tail is $D/\sqrt{\kappa}$. The number that counts is $s = |D|^2/|C|^2$. This is $|t|^2\kappa/k$, so
$$ s = \frac{4k\kappa}{k^2 + \kappa^2} . $$ {#eq:vwk-sharp}

*A soft edge.* Close to a soft turning point the wave is the curve of @fig:vwk-turning. It is the same for all slopes, so $s$ is a fixed number. Far to the left the curve is $2 \times \frac{1}{\sqrt{k}}\sin(\dots)$ if the tail far to the right is $\frac{1}{\sqrt{\kappa}}\,e^{-\int\kappa\,\mathrm{d}x}$ (math3:N4). A sine of the height 2 is made of two waves of the height 1, one to the right and one to the left. So the incoming wave and the tail have the same number in front:
$$ s = 1 . $$

*The way out.* At the second edge the tail turns into a wave that leaves. The same calculation gives the same $s$, with the $k$ and the $\kappa$ of that edge.
:::

Both edges and the way between them multiply. This is the tunnelling rate with its right front factor:
$$ T \approx s_1\,s_2\,e^{-G} , \qquad s = \begin{cases} 1 & \text{soft edge} \\ 4k\kappa/(k^2 + \kappa^2) & \text{sharp edge} \end{cases} $$ {#eq:vwk-tunnel}

For a sharp edge of the height $U$, counted from the floor in front of it, $k^2$ goes with $E$ and $\kappa^2$ with $U - E$. Then $s = 4\sqrt{\varepsilon(1 - \varepsilon)}$ with $\varepsilon = E/U$. Two equal edges give $16\,\varepsilon(1 - \varepsilon)$, and this is the factor of @eq:tnl-thick.

::: figure fig:vwk-edges {fig=q2-12-edges width=1}
The factor $s$ of one edge. (a) The two kinds of edges. (b) For a sharp edge $s$ depends on how high the energy lies on the edge. It is never above 2. For a soft edge $s = 1$.
:::

@fig:vwk-edges shows that an edge never does much. If the energy is between 7 and 93 percent of the height, $s$ lies between 1 and 2. This is why the exponent was enough in Chapter 3.

::: example ex:vwk-triangle (A barrier with one sharp edge)
Electrons of $\qty{1.0}{eV}$ meet a barrier that jumps to $\qty{2.0}{eV}$ and then falls by $\qty{2.0}{eV}$ in each nanometre. A metal in a strong field looks like this. Which part gets through?

*Exponent.* The barrier ends where $U = E$, after $\qty{0.5}{nm}$. The area under $\kappa$ is $\frac23$ of the width times the largest value:
$$ G = 2 \times \tfrac23 \times \qty{0.5}{nm} \times \qty{5.123}{nm^{-1}} = 3.42 , \qquad e^{-G} = 0.033 . $$

*Edges.* The first one is sharp with $\varepsilon = \frac12$, so $s_1 = 2$. The second one is a slope, so $s_2 = 1$.

*Result.* $T \approx 2 \times 1 \times 0.033 = 0.066$. A computer finds 0.064.

*Read it.* Without the edges the result is wrong by a factor of 2. With the edges the error is 2 percent.
:::

## Sharp or soft?

In the prediction you compared two barriers of the same height and width. The sharp one has the better edges. But the soft one has less inside. Take the two barriers of @ex:tnl-round. The round hill has $G = 11.4$ and the front factor 1. The box has $G = 14.5$ and the front factor 4. Then
$$ \frac{T_\mathrm{round}}{T_\mathrm{box}} = \frac{1}{4}\,e^{14.5 - 11.4} \approx 5.5 . $$
From the exponents you would expect 22. So the soft barrier lets more through, but not by as much as it seemed in Chapter 3. For a thicker barrier its lead grows without limit, because the exponent grows and the edges stay as they are.

## Close to the top

There is one more place where @eq:vwk-tunnel fails. If the energy comes close to the top of a smooth hill, the two turning points move together. There is no room for a tail between them, and $e^{-G}$ goes to 1. But at the top about half of the particles are reflected. A better formula for a round top is
$$ T \approx \frac{1}{1 + e^{G}} . $$ {#eq:vwk-top}
For large $G$ it is the same as $e^{-G}$. At the top $G = 0$, and $T = \frac12$. Above the top $G$ is negative, and $T$ goes to 1. For a hill in the form of a parabola this formula is exact.

::: figure fig:vwk-hill-rates {fig=q2-12-hill-rates width=1}
Electrons at a smooth hill with a height of $\qty{2.0}{eV}$. (a) The hill. (b) Its transmission against the energy. Black: computer. Red: @eq:vwk-top. Dashed: $e^{-G}$, which is too high near the top.
:::

@fig:vwk-hill-rates shows both rules for a smooth hill. Below the top the difference between them is small. Near the top only the second one makes sense.

## Thorium once more

A nucleus has one sharp edge on the inside and the long slope of the electric repulsion on the outside. So one factor $s$ was missing in @eq:tnl-alpha-life. For thorium the hill is $\qty{28.4}{MeV}$ high at the edge, and $Q$ is $\qty{4.08}{MeV}$. This gives $\varepsilon = 0.144$ and
$$ s = 4\sqrt{0.144 \times 0.856} = 1.40 . $$
The alpha particle gets out 1.4 times as often, and the half-life falls from 55 to 39 billion years. The measured one is 14 billion years.

So the better formula moves in the right direction, and it still is not right. It cannot be. We do not know the edge of the nucleus well enough. If the radius $r_1$ is larger by only $\qty{0.25}{fm}$, the half-life falls to about a third, and the gap is closed. And we do not know how often four nucleons join into an alpha particle at the edge. For polonium 210 the rule of @tbl:tnl-alpha was too fast by a factor of 9. With $s$ this factor is 15. The front factor of a rule is worth a look when the exponent is known. Here the exponent is not known well enough. $G$ is about 90, and an error of 1 in $G$ changes the rate by a factor $e = 2.7$. This is more than $s$ does.

::: check chk:vwk-tunnel
1. A square barrier has the height $U_0$. Compare the front factors for $E = \frac12U_0$ and for $E = \frac{1}{10}U_0$.
2. Why can a soft slope let more particles through than a sharp wall, although the factor $s$ of a sharp edge may be larger?
3. A particle has exactly the energy of the top of a smooth hill. What would a marble do, and what does @eq:vwk-top say?
:::
