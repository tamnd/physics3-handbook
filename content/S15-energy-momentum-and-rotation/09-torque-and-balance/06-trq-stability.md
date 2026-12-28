---
title: Toppling
---

A tall bookcase, a bus in a sharp bend and a person on a bus that brakes can all tip over. @sec:cmo-balance gave the rule in words: a body tips when the vertical line through its centre of gravity leaves its base. @ex:cmo-box used it to find the tilt at which a cabinet tips. Torques now show why the rule works.

## Why a body tips

Tilt a box about one bottom edge and let go, @fig:trq-box-tip. The floor now touches the box only along that edge, so its normal force and its friction act there. With the axis on the edge, these two forces have no torque, and only the weight is left. While the line of the weight falls inside the base, its torque turns the box back onto its base. Once the line passes the edge, the torque of the same weight turns the box over. In between, the line passes through the edge, the weight has no lever arm, and the box balances on its edge.

The **tipping angle** of a body is the angle of tilt at which the line of its weight passes through the edge of its base. In this section $\theta$ is this angle. For a uniform box, with its centre of gravity at its middle,
$$ \tan\theta = \frac{\text{half the width}}{\text{height of the centre of gravity}} . $$
A wide base and a low centre of gravity give a large tipping angle.

::: figure fig:trq-box-tip {fig=s15-09-box-tip width=0.9}
(a) A box tilted to its tipping angle, with the line of its weight through the edge. (b) The same box pushed level at its top edge, at the moment it starts to tip. Look at the lever arms about the edge.
:::

::: example ex:trq-box-tip (A box that tips)
A uniform box \qty{0.40}{m} wide and \qty{1.0}{m} high, of mass \qty{20}{kg}, stands on a level floor. (a) Find its tipping angle. (b) A level push at its top edge tips it. Find the least push, if the box does not slide. (c) Find the least coefficient of static friction that stops it from sliding first.

Inputs: $w = \qty{0.40}{m}$; $h = \qty{1.0}{m}$; $m = \qty{20}{kg}$; $g = \const{g}$.

Estimate: the box is two and a half times as high as it is wide, so it tips at about \qty{20}{°}. The weight, about \qty{200}{N}, has a fifth of the lever arm of the push, so the push is about \qty{40}{N}.

*(a) The tipping angle.* The centre of gravity is \qty{0.20}{m} in from the side and \qty{0.50}{m} up, so
$$ \tan\theta = \frac{\qty{0.20}{m}}{\qty{0.50}{m}} = 0.40 , \qquad \theta = \qty{21.8}{°} , $$
about \qty{22}{°}.

*(b) The push.* Put the axis on the bottom edge toward which the box is pushed, since it tips about this edge. As the box starts to tip, the floor pushes only at that edge. The push $F$ has the lever arm $h = \qty{1.0}{m}$, and the weight $F_g = m g = \qty{196.2}{N}$ has the lever arm $w/2 = \qty{0.20}{m}$. The two torques balance when
$$ F = \frac{\qty{196.2}{N} \times \qty{0.20}{m}}{\qty{1.0}{m}} = \qty{39}{N} . $$

*(c) Sliding.* Until the box tips, friction balances the push of \qty{39.2}{N}. By @eq:frc-static this needs $\mu_s F_g \ge \qty{39.2}{N}$, so $\mu_s \ge 0.20$.

Units: $\mathrm{N\,m} \div \mathrm{m} = \mathrm{N}$, and $\tan\theta$ and $\mu_s$ have no unit.

Check: a cube of the same mass and height tips at \qty{45}{°} and needs a push of \qty{98}{N}. On ice, with $\mu_s$ well under 0.20, the box slides before it tips.
:::

## A bus on a tilt table

A bus that rolls over can hurt many people, so in Great Britain the law sets a test. A double-deck bus is loaded with weights in the places of the driver and of a full upper deck. It must not tip over on a platform tilted to \qty{28}{°} to either side [@ukpsv1981, regulation 6], @fig:trq-bus-tilt. Only the upper deck is loaded, since that puts the centre of gravity as high as it can go.

Take the left and right wheels \qty{2.0}{m} apart. The line of the weight passes through the lower wheels when $\tan\qty{28}{°} = \qty{1.0}{m}/H$, where $H$ is the height of the centre of gravity. So the centre of gravity must lie lower than
$$ H = \frac{\qty{1.0}{m}}{\tan\qty{28}{°}} = \qty{1.9}{m} . $$
In this simple model the bus is rigid. On a real bus the springs and tyres on the low side squeeze, so the body leans a little further. The centre of gravity must then lie a little lower still.

::: figure fig:trq-bus-tilt {fig=s15-09-bus-tilt width=0.8}
A double-deck bus seen from behind on a tilted platform, with its centre of gravity and the line of its weight. Look at where the line meets the platform: inside the lower wheels.
:::

## A wide stance

On a bus that brakes or turns, your base is the patch of floor under and between your feet. Set your feet apart in the direction of the jolt, and the line of your weight must travel further before it leaves the base. Bend your knees, and your centre of gravity drops, which raises the tipping angle again. A judo player stands wide and low for the same reason. To throw an opponent, a judo player first pulls the line of the opponent's weight beyond the toes, and then the opponent's own weight turns the body over.

::: check chk:trq-stability
1. A uniform crate is \qty{0.60}{m} wide and \qty{1.2}{m} high. Find its tipping angle.
2. A box is tilted onto one bottom edge. Why do the normal force and the friction of the floor have no torque about that edge?
3. A uniform cabinet of \qty{30}{kg} is \qty{0.50}{m} wide and \qty{1.5}{m} high. Find the least level push at its top edge that tips it, if it does not slide.
4. Why does the tilt test load the upper deck of the bus and not the lower deck?
5. Why does a person who stands on a moving bus keep the feet apart and the knees bent?
:::
