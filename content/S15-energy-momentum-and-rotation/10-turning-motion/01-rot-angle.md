---
title: Angles in radians
---

A bicycle computer counts the turns of the front wheel with a small magnet on one spoke. In each turn, the bicycle rolls forward by the distance round the tyre. From the count and the size of the wheel, the computer finds the distance and the speed. To go from an angle to a distance, we need a measure of angle that fits lengths, and this section builds it.

## The radian

Turn a radius of a circle about its centre, @fig:rot-radian. Its end moves along the circle and traces an arc. Twice the angle gives twice the arc, so the length of the arc can measure the angle. A larger circle gives a longer arc for the same angle, though, so we divide the arc by the radius.

Let an angle with its corner at the centre of a circle of radius $r$ cut off an arc of length $s$. The angle in radians is the arc divided by the radius [@urone2022, Section 6.1; @ling2016, Section 10.1]:
$$ \theta = \frac{s}{r} . $$ {#eq:rot-radian}
This holds when the corner of the angle is at the centre, and when $s$ is measured along the circle, not along a straight line. The unit of this measure is the **radian** (rad). One radian is the angle whose arc is as long as the radius (math3:S19, Chapter 6).

Lay a piece of string as long as the radius along the circle, and it marks an angle of \qty{1}{rad}, a little less than \qty{60}{°}. In the moving version of the figure, you can turn the radius and watch the arc and the angle change, in radians and in degrees.

::: figure fig:rot-radian {fig=s15-10-radian width=0.45 interactive=rot-radian}
A circle with one radius turned through one radian. Look at the arc in colour: it is as long as the radius.
:::

An arc and a radius are both lengths, so their ratio has no unit, and an angle in radians is a pure number. The word rad only says that the number is an angle in radians. For a given angle, the arc and the radius grow in the same proportion, so a radian has the same size on every circle.

## Degrees, radians and turns

How many radians make a full turn? In a full turn, the arc is the whole circumference of the circle, $2\pi r$ from geometry. By @eq:rot-radian, the angle of a full turn is $2\pi r / r = 2\pi$ in radians. A full turn is also \qty{360}{°}, or one revolution (rev), so
$$ 2\pi\ \mathrm{rad} = \qty{360}{°} , \qquad \qty{1}{rad} \approx \qty{57.3}{°} . $$ {#eq:rot-turn}
The second relation comes from the first: divide \qty{360}{°} by $2\pi$, which is about 6.28.

@fig:rot-dial (a) shows a dial with both scales. Half a turn is $\pi\ \mathrm{rad}$, a quarter turn is $\pi/2\ \mathrm{rad}$, and \qty{45}{°} is $\pi/4\ \mathrm{rad}$. A full turn is a little more than six radians, so a radian is a little less than a sixth of a turn.

To change a unit, multiply by a factor equal to one, as in @sec:msr-units. From @eq:rot-turn, the factor from degrees to radians is
$$ \frac{2\pi\ \mathrm{rad}}{\qty{360}{°}} = 1 . $$
To change turns to radians, multiply the number of turns by $2\pi\ \mathrm{rad}$. In this chapter, you change angles by hand with $\pi$, so the mode of your calculator does not matter. The mode matters only for the sine or the cosine of an angle. Then set the calculator to the unit of that angle.

::: example ex:rot-convert (Degrees and turns to radians)
A door opens through \qty{45}{°}, and a bicycle wheel makes 2.5 turns. Give each angle in radians, and find each one on @fig:rot-dial.

Inputs: an angle of \qty{45}{°}, and 2.5 turns of $2\pi\ \mathrm{rad}$ each.

Estimate: one radian is about \qty{57}{°}, so \qty{45}{°} is a little less than one radian, about \qty{0.8}{rad}. One turn is a little more than \qty{6}{rad}, so 2.5 turns are about \qty{15}{rad}.

*The angle in degrees.* Multiply by the factor from @eq:rot-turn:
$$ \theta_1 = \qty{45}{°} \times \frac{2\pi\ \mathrm{rad}}{\qty{360}{°}} = \frac{\pi}{4}\ \mathrm{rad} = \qty{0.785}{rad} . $$

*The angle in turns.* Each turn is $2\pi\ \mathrm{rad}$:
$$ \theta_2 = 2.5 \times 2\pi\ \mathrm{rad} = 5\pi\ \mathrm{rad} = \qty{15.7}{rad} . $$
So \qty{45}{°} is $\pi/4\ \mathrm{rad}$, or \qty{0.785}{rad}, and 2.5 turns are $5\pi\ \mathrm{rad}$, or \qty{15.7}{rad}.

Units: in the factor, the degrees above and below cancel, and rad is left.

Check: both values are close to the estimates. The same factor turns \qty{360}{°} into $2\pi\ \mathrm{rad}$, as it must, and no turn gives \qty{0}{rad}. On the dial, $\pi/4$ is the first mark after zero. The angle $5\pi$ is two full turns and half a turn more, so the spiral of @fig:rot-dial (b) ends at the mark $\pi$.
:::

::: figure fig:rot-dial {fig=s15-10-dial width=0.85}
(a) A dial with degrees outside and radians inside; the shaded angle is \qty{45}{°}, or $\pi/4$ rad. (b) A spiral of 2.5 turns, an angle of $5\pi$ rad.
:::

## Arc length

Every point of a turning body moves along an arc, and @eq:rot-radian gives its length. Multiply both sides by $r$:
$$ s = r\theta . $$ {#eq:rot-arc}
The angle must be in radians here, since the radian comes from this ratio. With the angle in degrees, the number would be 57.3 times too large. The unit rad drops out of the product, so a radius in metres gives an arc in metres.

Look again at the door of Chapter 9 from above, opened through a quarter turn, @fig:rot-door. A quarter turn is $\pi/2 = 1.571$ in radians. The handle, \qty{0.75}{m} from the hinge, moves along an arc of
$$ s = r\theta = \qty{0.75}{m} \times 1.571 = \qty{1.18}{m} . $$
The middle of the door, \qty{0.40}{m} from the hinge, moves only $\qty{0.40}{m} \times 1.571 = \qty{0.63}{m}$. The door is a rigid body, so all its points turn through the same angle. Their arcs grow in proportion to their distance from the axis, and the hinge itself does not move.

::: figure fig:rot-door {fig=s15-10-door width=0.55}
A door seen from above, opened through a quarter turn about its hinge. The handle and the middle of the door turn through the same angle, but the handle moves along the longer arc.
:::

The same rule gives the distance of the bicycle computer. A wheel \qty{0.67}{m} across has a radius of \qty{0.335}{m}. In one turn, a point on its tyre moves $\qty{0.335}{m} \times 2\pi = \qty{2.10}{m}$, the circumference. If the tyre does not slip, the bicycle rolls forward by this distance in each turn. In 2.5 turns, or \qty{15.7}{rad}, it rolls $\qty{0.335}{m} \times 15.7 = \qty{5.26}{m}$.

## The angle of a turning body

To say how far a body has turned, we need one number for the whole body. Draw a line on the body from the axis outward, as a spoke on a wheel. When a rigid body turns about a fixed axis, every such line turns through the same angle. The angle through which a body turns about an axis is its **angular displacement** $\Delta\theta$, in radians. It is the turning partner of a displacement $\Delta x$ along a line.

An angular displacement can be larger than one turn. A wheel that makes 2.5 turns has $\Delta\theta = 5\pi\ \mathrm{rad}$, and the count does not start again at each full turn. This is how a bicycle computer counts, too.

An angular displacement also has a sign, as a torque has in @sec:trq-turning-effect. Choose the side from which you look along the axis, and name it. Seen from that side, a counterclockwise turn is positive and a clockwise turn is negative. The door of @fig:rot-door turns counterclockwise seen from above, so $\Delta\theta = +\pi/2\ \mathrm{rad}$. When it closes again, it turns through $-\pi/2\ \mathrm{rad}$, and its total angular displacement is zero.

So the angle belongs to the whole body, while the arc belongs to each point and grows with its distance from the axis. @sec:rot-angular-velocity divides the angular displacement by the time it takes, and finds how fast the body turns.

::: check chk:rot-angle
1. Change \qty{60}{°} to radians, as a multiple of $\pi$ and as a decimal.
2. Change \qty{3.0}{rad} to degrees.
3. A drill bit makes 4 full turns. Find its angular displacement in radians.
4. A point on a disc is \qty{0.20}{m} from the axis, and the disc turns through \qty{2.0}{rad}. Find the length of the arc of the point. Then find the distance from the axis of a point that moves twice as far.
5. Seen from above, a turntable turns through a quarter turn clockwise. Give its angular displacement, with its sign, in radians.
:::
