---
title: Misconceptions
---

Each box below names a wrong idea about angular momentum, says why it seems right, and points to the section that settles it. A quick test with numbers ends each box.

::: misconception mis:amo-torque-to-spin (A spinning body needs a torque to keep spinning)
A spun wheel slows down and stops. So a turn seems to need a steady twist, as a cart seems to need a steady push. Many students also mix up force and torque [@rimoldini2005]. In fact friction at the axle and the drag of the air give a torque against the turn. With no outside net torque, $L$ stays the same, as the opening of the chapter and @sec:amo-angular-momentum show. Quick test: a wheel with $I = \qty{0.40}{kg m^2}$ turns at \qty{5.0}{rad/s} on an axle with no friction. Find $L$, and the torque that keeps it turning for a minute.
:::

::: misconception mis:amo-rigid-only (Angular momentum is conserved only for a rigid body)
The formula $L = I\omega$ needs one value of $I$, and a rigid body keeps its $I$. So the law seems to hold only while the shape stays the same. In fact @eq:amo-conservation holds for any body with no outside net torque, even while its shape changes. Then $I$ changes, and $\omega$ changes the other way. The skater, the diver and the cat of @sec:amo-conservation all change their shape. Quick test: a star turns once in 30 days. It shrinks to a hundredth of its radius with the same mass and shape, so its $I$ falls to a ten-thousandth. Find the time of one turn.
:::

::: misconception mis:amo-k-conserved (When angular momentum is conserved, so is the kinetic energy)
Both depend on $I$ and $\omega$, and both stay the same in many problems, so one seems to follow from the other. In fact $K_\text{rot} = L^2/(2I)$ by @eq:amo-krot, so with the same $L$ a smaller $I$ gives more energy. The muscles or a collision supply or take the difference (@sec:amo-spin-energy). Quick test: two wheels both have $L = \qty{6.0}{kg m^2/s}$, one with $I = \qty{0.50}{kg m^2}$ and the other with $I = \qty{2.0}{kg m^2}$. Find $K_\text{rot}$ of each.
:::

::: misconception mis:amo-line-no-l (A body that moves in a straight line has no angular momentum)
Angular momentum sounds like a turn, and a body on a straight line does not turn. In fact a body has $L = m v r_\perp$ about any point off its line (@sec:amo-angular-momentum). With no net force, $m$, $v$ and $r_\perp$ stay the same, so $L$ stays the same along the whole line. Only about a point on the line is $L$ zero. Quick test: a pellet of \qty{2.0}{g} flies at \qty{150}{m/s} at right angles to a door, and strikes it \qty{0.80}{m} from the hinges. Find its $L$ about the axis of the hinges.
:::
