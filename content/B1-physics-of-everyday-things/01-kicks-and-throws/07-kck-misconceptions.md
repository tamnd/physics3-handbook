---
title: Misconceptions about balls in flight
---

Everyone who has kicked or thrown a ball has ideas about its flight. Each box below names a common idea, says why it fails and points to the section that settles it.

::: misconception mis:kck-always-45 (The best angle is always 45 degrees)
"Throw at 45 degrees and the ball goes farthest." This holds only for a ball launched from the ground that lands at the same height. It also needs no air, and a speed that does not depend on the angle. A shot leaves the hand about $\qty{2}{m}$ up, and @eq:kck-best-angle then gives a best angle below $\qty{45}{°}$, near $\qty{42}{°}$ for a fixed speed. An athlete also throws more slowly at a high angle, and for Athlete 1 of @sec:kck-sports the best angle falls to about $\qty{31}{°}$. For a football the drag lowers the best angle as well, to $\qty{41.5}{°}$ (@sec:kck-flight-without-air).
:::

::: misconception mis:kck-no-spin-straight (A ball with no spin flies straight)
"With no spin there is no side force, so the ball keeps to a vertical plane." The Magnus force needs spin, but the air can push a ball sideways without it. Behind a ball with no spin the wake swings from side to side, and near the drag crisis the side forces are large. A football kicked with almost no spin over $\qty{30}{m}$ can zigzag: this is the knuckleball of @sec:kck-spinning-paths. A cricket ball with its seam tilted swings sideways for another reason, the different boundary layers on its two sides (@sec:kck-sports).
:::

::: misconception mis:kck-curve-circle (A curling ball turns at a steady rate)
"The ball bends along an arc of a circle." The circle of @sec:kck-magnus needs a constant lift coefficient. A kicked ball keeps its spin while the drag slows it, so its spin parameter, and with it $C_\mathrm{L}$, grows along the path. The path then turns more and more sharply into the spiral of @eq:kck-spiral. Over $\qty{25}{m}$ a football turns $\qty{22.5}{°}$ on the spiral, against $\qty{19.0}{°}$ on the circle (@sec:kck-spinning-paths). The extra turn comes late in the flight, near the goal.
:::

::: misconception mis:kck-drag-hurts (Drag only makes a free kick harder)
"Without the air, it would be easy to lift the ball over the wall and under the bar." With no air, the path is a parabola. At $\qty{25}{m/s}$, only a band of elevations $\qty{0.33}{°}$ wide clears a wall of $\qty{2.0}{m}$ and passes under the bar. The drag slows the ball in the second half of its flight, so the ball dips, and the band grows to $\qty{3.9}{°}$ (@sec:kck-sports). A hard kick that slows on its way can rise over the wall and still drop under the bar.
:::

::: misconception mis:kck-small-step (A computed path is right if the computer gives it)
"The computer solved the equations, so the path is exact." A step method gives an approximation, and its error depends on the step. With a step of $\qty{0.1}{s}$, the Euler method puts a free kick $\qty{0.5}{m}$ from its true place after one second, and RK4 puts it about two micrometres away (@sec:kck-spinning-paths). The test is to halve the step and compare. When the two results agree to the precision that you need, the step is small enough. The equations themselves are also a model: a computed path is only as good as the $C_\mathrm{D}$ and the $C_\mathrm{L}$ that go into it.
:::

::: misconception mis:kck-spin-falls-same (A spinning ball falls like any other ball)
"Every ball falls at $g$, whatever it does." Without air this is true. In air, a ball with backspin is held up by the Magnus force. In the lab of @sec:kck-ball-lab the throws with backspin fall at 8.85 to $\qty{9.13}{m/s^2}$ at the top of the path, and the throw with no spin falls at $\qty{9.77}{m/s^2}$, within its uncertainty of $\const{g}$. With topspin the force points down, and a tennis ball falls faster than $g$ (@sec:kck-sports).
:::
