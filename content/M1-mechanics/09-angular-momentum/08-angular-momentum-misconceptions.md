---
title: Misconceptions about angular momentum
---

You can see that a ball moves fast, but you cannot see its angular momentum. It is a vector, it depends on a point, and its changes often go in a direction that surprises us. So it is easy to know the correct formulas and to hold one of the ideas below at the same time. Each box names the idea, says why it fails and points to the place where the text settles it.

::: misconception mis:l-needs-turning (A body must turn to have angular momentum)
"The puck slides on a straight line, so it has no angular momentum." Angular momentum about a point $O$ is $\mathbf{r}\times\mathbf{p}$, and a straight path does not make it zero. A puck that passes $O$ at the distance $d$ has $L = d\,p$, and this value stays the same along the whole line (@fig:l-straight-line). At the nearest point, a puck on a straight line and a puck on a circle of radius $d$ have the same angular momentum about $O$, as @fig:misconception-l-needs-motion shows. The link fails the other way too. A [falling cat]{.idx} starts with no angular momentum and turns over all the same. It changes its shape, and its total angular momentum stays zero (@fig:cat-righting). @sec:angular-momentum-of-a-particle gives the definition.
:::

::: figure fig:misconception-l-needs-motion {fig=m1-09-misconception-l-needs-motion width=1}
Two pucks of the same mass and speed, at the moment when each is nearest to the point $O$. (a) One slides on a straight line. (b) The other moves on a circle about $O$. Both have the lever arm $d$, so both have $L = d\,p$ about $O$. Only the second one turns about $O$.
:::

::: figure fig:cat-righting {fig=m1-09-cat-righting width=1}
A cat that falls upside down turns over with zero angular momentum, in a schematic of two halves. (a) It starts upside down. (b) It pulls in its front legs and stretches its back legs. The front half turns through a large angle, and the back half turns a little the other way. (c) It then stretches its front legs and pulls in its back legs, and the back half catches up. At each moment the two parts have equal and opposite angular momenta.
:::

::: misconception mis:l-same-every-point (A body has one angular momentum)
"The angular momentum of the ball is $\qty{5.5}{kg m^2/s}$." This sentence is not complete until it names the point. In @exr:l-two-points the same ball has $\qty{5.5}{kg m^2/s}$ about the origin and $\qty{4.0}{kg m^2/s}$ about another point. A body has one momentum, but its angular momentum changes with the point, as a torque does. Only a system with zero total momentum has the same angular momentum about every point. The angular momentum theorem holds when the torque and the angular momentum are about the same point. @sec:conservation-of-angular-momentum splits $\mathbf{L}$ into the orbital and the spin parts.
:::

::: misconception mis:gyroscope-defies-gravity (A gyroscope cancels gravity)
"The spin holds the wheel up, so the string carries less weight." It does not. The centre of the precessing wheel moves on a level circle, so the net vertical force on the wheel is zero, and the string pulls up with the full weight $Mg$. A spring scale on the string reads the same value as for the wheel that hangs at rest with no spin. The spin changes what the torque does. Without spin, the torque of the weight turns the wheel down, and it swings on the string. With a fast spin, the same torque turns the large $\mathbf{L}$ sideways, and the axle moves on a level circle. @sec:precession gives the rate.
:::

::: misconception mis:skater-energy-conserved (The energy of a spinning skater is conserved)
"No torque acts on the skater, so nothing about her turn changes." Her angular momentum stays the same, but her kinetic energy does not. With $L$ fixed, $K = L^2/(2I)$, so $K$ grows when she pulls in her arms. In @ex:skater-energy it grows from $\qty{155}{J}$ to $\qty{453}{J}$. Her muscles do this work, because her hands move inward while they pull inward. A zero external torque keeps $\mathbf{L}$ constant, and it says nothing about the internal work. @sec:angular-momentum-and-energy treats the energy.
:::

::: misconception mis:coriolis-sink (The turn of the Earth sets the swirl in a sink)
"In the north the water goes down the drain counterclockwise, and in the south clockwise." The Earth's turn does push moving water sideways, but in a [sink]{.idx} the push is much too weak. At the latitude of $\qty{45}{°}$, the part of the Earth's turn about the vertical is about $\qty{5e-5}{rad/s}$. Water in a basin keeps small currents from the tap for many minutes, of perhaps $\qty{1}{mm/s}$ at $\qty{0.1}{m}$ from the drain. That is a turn of $\qty{1e-2}{rad/s}$, two hundred times larger. As the water moves in to the drain, its angular momentum stays nearly constant (@sec:conservation-of-angular-momentum), so this small turn grows into the swirl. The way you filled the basin sets the direction. The Earth decides only in a wide tank left still for a day [@shapiro1962; @trefethen1965], and in storms hundreds of kilometres across. Chapter 13 derives this sideways force, the Coriolis force.
:::
