---
title: Dilation, contraction and simultaneity on one diagram
---

Chapter 3 found that each of two frames finds the clocks of the other slow. That sounded like a contradiction, and @sec:tdl-time-dilation resolved it in words: the two frames compare different pairs of events. A spacetime diagram shows the pairs. With the axes and the hyperbolas of @sec:std-moving-axes, the three effects of Chapters 2 and 3 become questions about where lines cross. This section reads them off, starting with the ship of @fig:std-opening.

## Lines of one time

The events that happen at one time in $S$ lie on a horizontal line. The events that happen at one time in $S'$ lie on a line $ct - \beta x = \text{constant}$, parallel to the $x'$ axis. Two events on one horizontal line, at different places, lie on different lines of $S'$. Along a horizontal line, $ct' = \gamma(ct - \beta x)$ falls as $x$ grows. So of two events at once in $S$, the one farther along the motion of $S'$ comes first in $S'$. That is the relativity of simultaneity of @sec:pst-simultaneity, and the lag of moving clocks is one case of it.

::: example ex:std-star (The ship and the star)
*Problem.* A ship leaves the Earth at $0.8c$ at the event $O$, the origin of the clocks of the Earth and of the ship. A star at rest 5 light years from the Earth, ahead of the ship, explodes at the event $E$, 3 years after $O$ by the clocks of the Earth. (a) Find the time and the place of $E$ in the frame of the ship. (b) Find the frame in which $O$ and $E$ happen at once. (c) In which frames does $E$ come before $O$?

*Solution.* (a) Use years and light years. At $0.8c$, $\gamma = 5/3$. The event $E$ has $x = 5$ and $ct = 3$, so by @eq:lrt-boost

$$
ct' = \tfrac{5}{3}\,(3 - 0.8 \times 5) = -\tfrac{5}{3} , \qquad x' = \tfrac{5}{3}\,(5 - 0.8 \times 3) = \tfrac{13}{3} .
$$

For the crew the star explodes 1.67 years before the departure, 4.33 light years away. On the diagram the $x'$ axis of the ship, $ct = 0.8x$, passes $x = 5$ at $ct = 4$, above $E$. So $E$ lies below the line of the time zero of the ship (@fig:std-star).

(b) The two events happen at once in the frame whose $x'$ axis passes through both $O$ and $E$. By @eq:std-axes the $x'$ axis is $ct = \beta x$, so $\beta = 3/5 = 0.6$. That frame moves from the Earth toward the star at $0.6c$.

(c) The $x'$ axis turns up as $\beta$ grows. For $\beta$ above 0.6 it passes above $E$, and $E$ comes before $O$. For $\beta$ below 0.6, and for every frame that moves away from the star, $E$ comes after $O$.

*Check.* Both frames must agree on $c^2t^2 - x^2$. In the frame of the Earth it is $3^2 - 5^2 = -16$. In the frame of the ship it is $(25 - 169)/9 = -16$. In the frame at $0.6c$, $ct' = 1.25\,(3 - 0.6 \times 5) = 0$ and $x' = 1.25\,(5 - 0.6 \times 3) = 4$, and $0 - 4^2 = -16$ again.
:::

::: figure fig:std-star {fig=r1-05-star width=1}
The ship and the star of @ex:std-star on the diagram of the Earth, in years and light years. The world line of the ship leaves $O$ at $0.8c$. The explosion $E$ at $x = 5$, $ct = 3$ lies above the $x$ axis, so for the Earth it comes after the departure $O$. It lies below the $x'$ axis of the ship, which rises with the slope $0.8$ and passes $x = 5$ at $ct = 4$, the open dot, so for the ship it comes first. The dashed line through $O$ and $E$ is the $x'$ axis of a frame at $0.6c$, in which the two happen at once. The ray of light from $O$ reaches the star at 5 years, the grey dot, after the explosion.
:::

So the order of $O$ and $E$ depends on the frame. That could seem to threaten cause and effect. But the departure cannot cause the explosion. A signal sent from $O$ at the speed of light reaches the star at $ct = 5$, two years after $E$, and the ray in @fig:std-star passes above $E$. The fifth section of the chapter shows that the order changes only for pairs of events like these, which no signal can link.

## Time dilation

Let clock A rest at the origin of $S$, and clock B at the origin of a frame $S'$ that moves at $0.6c$. They pass at the event $O$, where both read zero. Take years and light years, and the hyperbola $c^2t^2 - x^2 = 1$ through the first year of every clock that passes $O$ (@fig:std-dilation).

In the frame $S$ (panel a), A reads 1 year at the event $Q$, at $x = 0$, $ct = 1$. The events at that moment of $S$ lie on the horizontal line $ct = 1$, which touches the hyperbola at $Q$. The line crosses the world line of B at $x = 0.6$. There B reads $ct' = 1.25\,(1 - 0.6 \times 0.6) = 0.8$ year. So in $S$, B reads 0.8 year when A reads 1 year: the moving clock B runs slow by $\gamma = 1.25$. The first year of B, at the event $P$ where its world line meets the hyperbola, lies above the line.

In the frame $S'$ (panel b), B reads 1 year at $P$, at $x = 0.75$, $ct = 1.25$. The events at that moment of $S'$ lie on the line through $P$ parallel to the $x'$ axis. By @der:std-tangent that line touches the hyperbola at $P$. It is the line $ct - 0.6x = 1.25 - 0.45 = 0.8$, and it crosses the world line of A at $ct = 0.8$. So in $S'$, A reads 0.8 year when B reads 1 year: the moving clock A runs slow by the same factor.

Both statements are true, and they do not clash. Frame $S$ pairs the reading 1 of A with the event of B on the horizontal line. Frame $S'$ pairs the reading 1 of B with the event of A on its own tilted line. The two frames ask about different pairs of events, because their lines of one time differ. Draw panel (b) on the diagram of $S'$, with the axes of $S'$ upright, and it becomes panel (a) with the names A and B swapped.

::: figure fig:std-dilation {fig=r1-05-dilation width=1}
Time dilation both ways, for clock A at rest in $S$ and clock B at rest in a frame $S'$ at $0.6c$, in years and light years. The hyperbola passes the first year of each clock, $Q$ for A and $P$ for B. (a) The line of one time of $S$ through $Q$ is horizontal. It crosses the world line of B where B reads 0.8 year. (b) The line of one time of $S'$ through $P$ touches the hyperbola there. It crosses the world line of A where A reads 0.8 year.
:::

## Length contraction

Let a rod of one light year rest in $S'$, from $x' = 0$ to $x' = 1$ (@fig:std-contraction a). Its rear end has the $ct'$ axis as its world line. Its front end has the parallel line through the first light year of the $x'$ axis, the event $R$ at $x = 1.25$, $ct = 0.75$ on the hyperbola $x^2 - c^2t^2 = 1$. The two world lines bound a strip, the history of the rod. To measure the rod, $S$ marks both ends at one of its times, along the $x$ axis. The front line is $x - 0.6\,ct = 1.25 - 0.45 = 0.8$, so it crosses the $x$ axis at $x = 0.8$. In $S$ the rod is 0.8 light year long, shorter by $\gamma = 1.25$.

Now let a rod of one light year rest in $S$, from $x = 0$ to $x = 1$ (panel b). Its world lines are upright, and the line $x = 1$ touches the hyperbola $x^2 - c^2t^2 = 1$ at its first light year. To measure the rod, $S'$ marks both ends at one of its times, along its $x'$ axis, $ct = 0.6x$. The front end crosses that axis at $x = 1$, $ct = 0.6$, where $x' = 1.25\,(1 - 0.6 \times 0.6) = 0.8$. In $S'$ this rod is 0.8 light year long. The crossing lies inside the hyperbola, short of the first light year of $x'$. Each frame finds the rods of the other short, for the same reason as the clocks.

Panel (a) also shows the lag. Put a clock at each end of the rod of $S'$, set to one time by Einstein's rule in $S'$. When the rear clock reads zero at $O$, frame $S$ reads the front clock at the same time, at the event $x = 0.8$ on the $x$ axis. There the front clock reads $ct' = 1.25\,(0 - 0.6 \times 0.8) = -0.6$ year. The front clock lags behind the rear one by $L_0 v/c^2 = 0.6$ year, as @eq:pst-lag states.

::: figure fig:std-contraction {fig=r1-05-contraction width=1}
Length contraction both ways at $0.6c$, in light years. (a) A rod of one light year at rest in $S'$ sweeps out the shaded strip between its two world lines, parallel to the $ct'$ axis. Its front end passes $R$, the first light year of the $x'$ axis. Along the $x$ axis the strip is 0.8 light year wide. (b) A rod of one light year at rest in $S$ sweeps out an upright strip. Along the $x'$ axis it reaches only 0.8 light year of $S'$, inside the hyperbola.
:::

::: check chk:std-reading
1. Two events have $ct = \qty{2}{m}$, one at $x = 0$ and one at $x = \qty{3}{m}$. Find the difference of their times $ct'$ in a frame at $0.5c$. Which comes first in that frame?
2. Clock B moves at $0.8c$ past clock A, and both read zero as they pass. In the frame of A, what does B read when A reads 1 year? In the frame of B, what does A read when B reads 1 year?
3. A rod of one light year rests in a frame that moves at $0.8c$. How long is it in $S$? Find the event on the diagram of $S$ where its front end crosses the $x$ axis.
4. In @ex:std-star, find the time of $E$ in a frame that moves at $0.5c$ from the Earth toward the star.
:::
