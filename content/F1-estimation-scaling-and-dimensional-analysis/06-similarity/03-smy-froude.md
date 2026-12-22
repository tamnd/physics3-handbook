---
title: The Froude number
---

A ship makes waves, and gravity pulls the raised water back down. So the list for a ship has $g$ in it, and with $v$ and $L$ it gives a second group. For a body of length $L$ at the speed $v$ under the acceleration of gravity $g$, the **Froude number** is
$$ \mathrm{Fr} = \frac{v^{2}}{gL} . $$ {#eq:smy-fr}
Naval architects often use the square root, $v/\sqrt{gL}$, under the same name. The two forms carry the same information, but a value must always say which form it uses. This book uses @eq:smy-fr.

## What the number compares

The force of inertia on a unit volume of water is of order $\rho v^{2}/L$, as in @sec:smy-reynolds. Gravity on the same volume is $\rho g$. Their ratio is $v^{2}/(gL)$, so $\mathrm{Fr}$ is the order of the ratio of inertia to gravity.

The condition is a free surface, or some other way for gravity to change the motion. In a full closed pipe, gravity only adds the weight of the water to the pressure, and the pattern of the flow does not change. Then $g$ is not on the list, and $\mathrm{Fr}$ has no role. The same holds for a submarine far below the surface.

## The hull speed

A ship at the speed $v$ makes a wave at its bow that moves with it, at the speed $v$. Deep water carries a gravity wave of the speed $v$ when its length is $2\pi v^{2}/g$, by @eq:dan-water without the ripple term. As the ship goes faster, its bow wave gets longer. At one speed the length of the wave equals the length of the hull (@fig:smy-hull-wave).

::: figure fig:smy-hull-wave {fig=f1-06-hull-wave width=1}
A ship at its hull speed. The bow and the stern are on two crests of one wave, with a trough between them. Not to scale in height.
:::

That speed is the hull speed:
$$ v_\text{hull} = \sqrt{\frac{gL}{2\pi}} , \qquad \mathrm{Fr} = \frac{1}{2\pi} = 0.159 . $$ {#eq:smy-hull}
Above it, the stern sinks into the trough behind the bow wave, and the ship must climb its own wave. The drag rises fast. A ship that floats on its volume seldom goes faster than its hull speed. A boat that rises onto the surface and planes can pass it.

::: example ex:smy-hull (The hull speed of the container ship)
Find the hull speed of the ship of 300 m of this chapter in metres per second and in knots, where one knot is 1852 m per hour. Compare it with the speed of 12 m/s.

*Hull speed.* $v_\text{hull} = \sqrt{9.80665 \times 300/(2\pi)} = \qty{21.6}{m/s}$, which is 42.1 knots.

*A rule of sailors.* Sailors write the hull speed as $1.34\sqrt{L}$ knots with $L$ in feet. With 984 feet, it gives 42.0 knots. The factor 1.34 is $\sqrt{g/(2\pi)}$ in these units, and the two forms are one law.

*The ship.* At 12 m/s, $\mathrm{Fr} = 12^{2}/(9.80665 \times 300) = 0.0489$, or $0.221$ in the form of the naval architects. It sails at a little more than half its hull speed, and its bow wave is less than a third of its length.
:::

## Walking is a pendulum upside down

Gravity also sets the motion of an animal that walks. In a walk, the foot on the ground is a pivot, and the hip passes over it on an arc of radius $L$, the length of the leg. The body is then a pendulum upside down (@fig:smy-walk-pendulum).

::: figure fig:smy-walk-pendulum {fig=f1-06-walk-pendulum width=0.5}
A walker as a pendulum upside down. The hip moves on an arc of radius $L$ about the foot. Not to scale.
:::

On an arc of radius $L$ at the speed $v$, the hip needs the acceleration $v^{2}/L$ towards the foot. At the top of the arc only gravity pulls the body towards the foot, and it gives at most $g$. So a walk of this kind is possible only when
$$ \frac{v^{2}}{gL} \le 1 . $$ {#eq:smy-walk-limit}
At a higher speed the body leaves the ground, and the walk becomes a run. The limit holds for a straight leg and a hip that moves on a circle. Real people change to a run sooner, near $\mathrm{Fr} = 0.5$. Animals of many sizes, from small birds to horses, change gait at similar values of $\mathrm{Fr}$, a result that Alexander uses to compare the gaits of animals [@alexander2003].

If the change from a walk to a run comes at one value of $\mathrm{Fr}$, then in a weaker gravity it must come at a lower speed, as $\sqrt{g}$. Kram, Domingo and Ferris tested this [@kram1997]. Nine people walked on a treadmill while a set of straps pulled them up with a constant force, to simulate a smaller $g$. @fig:smy-walk-run shows their results.

::: figure fig:smy-walk-run {fig=f1-06-walk-run width=1 interactive=smy-walk-run}
The speed of the change from a walk to a run against the acceleration of gravity. Dots: the means of the nine people in simulated gravity. Hollow dot: the mean of eight people in the gravity of the Moon, with a bar of one standard deviation. Curves: @eq:smy-fr with the mean leg of the nine people.
:::

::: example ex:smy-walk-run (A walk and a run on the Earth and on the Moon)
The mean leg of the nine people was $L = \qty{0.89}{m}$, measured from the floor to the hip joint. (a) Find the speed of the change at $\mathrm{Fr} = 0.5$ for $g = \qty{9.81}{m/s^2}$. The measured mean was 1.98 m/s. (b) Predict the speed on the Moon, with $g = \qty{1.62}{m/s^2}$.

*On the Earth.* $v = \sqrt{0.5 \times 9.81 \times 0.89} = \qty{2.09}{m/s}$. The measured speed gives $\mathrm{Fr} = 1.98^{2}/(9.81 \times 0.89) = 0.45$, close to 0.5.

*On the Moon.* $v = \sqrt{0.5 \times 1.62 \times 0.89} = \qty{0.85}{m/s}$.

*The test.* In the simulated gravity, the measured $\mathrm{Fr}$ stays between 0.45 and 0.56 down to 0.4 of the gravity of the Earth [@kram1997]. Below that it rises, to 0.83 at 0.2 and 1.13 at 0.1. De Witt and colleagues measured eight people in the true gravity of the Moon, in an aircraft on a curved path [@dewitt2014]. The mean speed of the change was $\qty{1.42}{m/s}$, with a standard deviation of $\qty{0.24}{m/s}$. That is 1.67 times the prediction.

*Meaning.* The law of one $\mathrm{Fr}$ at the change of gait holds from the Earth down to about 0.4 of its gravity, and fails below that. A failure of a law of similarity means that the list left out a quantity.
:::

Kram and his colleagues note that in low gravity, a leg would swing forward more slowly if it were a passive pendulum [@kram1997]. People then swing the leg with their muscles. The force of the muscles is not on the list $v$, $g$, $L$, and in low gravity it changes the result. The astronauts of Apollo on the Moon often used a third gait, a kind of hop that studies call loping [@carr2009].

::: check chk:smy-froude
1. A child has a leg of 0.50 m. At what speed does the child change from a walk to a run, at $\mathrm{Fr} = 0.5$ and $g = \const{g_n}$?
2. A toy boat is 0.30 m long. Find its hull speed.
3. Water flows through a full pipe that goes up a hill. Why is $\mathrm{Fr}$ not one of the groups of the flow?
:::
