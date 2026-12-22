---
title: Zero net force
---

A book lies on a table. A car drives along a level road at a steady speed. A parachutist drifts down at a steady speed under an open parachute. Far from the Sun, the space probe Voyager 1 coasts outward. Several forces act on each of these bodies, and on each of them the forces cancel. This section looks at what the forces do in each case.

## Equilibrium

A body is in **equilibrium** when the net force on it is zero. In an inertial frame, the first law then says that the velocity of the body does not change (@law:fst-first-law). So a body in equilibrium stays at rest, or it moves at a constant speed in a straight line. The law treats both cases in the same way: a velocity of zero is one constant velocity among the others.

Equilibrium does not mean that no forces act on the body. In most cases several forces act, and they are balanced, as in @sec:fst-force: their vector sum is zero. This gives a way to find a force that you cannot measure. When you know that a body is in equilibrium, add the forces that you know, and choose the missing force so that the sum is zero.

## A book on a table

A book lies at rest on a table, @fig:fst-eq-book. Two forces act on it. Its weight, the pull of the Earth, points down. The push of the table points up. The book stays at rest in the frame of the ground, and @sec:fst-frames shows that the ground is a good inertial frame for a book on a table. So the net force on the book is zero, and the push of the table is as large as the weight.

::: figure fig:fst-eq-book {fig=s14-06-eq-book width=0.8}
A book at rest on a table. (a) The book and the table. (b) The forces on the book, drawn from its centre. Look at the lengths of the two arrows: they are the same, so the forces cancel.
:::

Both forces act on one body, the book. They have the same size because the book is in equilibrium, and for no other reason. Put a second book on top, and the table pushes up harder on the first book, as hard as the two weights together. Chapter 8 treats the two forces that two bodies exert on each other, and it shows that the weight and the push of the table are not two forces of this kind. Chapter 9 explains the weight and the push of a surface.

## A car at a steady speed

A car that moves at a constant velocity is in equilibrium too. The forces on it do not vanish, they balance. The road pushes the car forward at its driving wheels, and Chapter 10 explains how. The air and the tyres that roll on the road hold the car back. The drag of the air is the push of the air against the moving car. The rolling resistance comes from the tyres, which bend a little at each turn as they roll on the road. The weight of the car pulls it down, and the road pushes it up.

The weight of a body of mass $m$ is $mg$, with $g = \const{g}$. It is in newtons when the mass is in kilograms, and Chapter 9 explains this rule.

::: example ex:fst-car (The drag on a car at a steady speed)
A car of mass $m = \qty{1300}{kg}$ drives at a steady \qty{100}{km/h} along a straight, level road. The road pushes it forward with a force of \qty{450}{N}, and the rolling resistance of its tyres is \qty{130}{N} (made-up values, close to those of a real car). Find the drag of the air on the car, and the push of the road up on it.

Frame: the road. The velocity of the car is constant relative to the road, so the net force on the car is zero, along the road and up and down, @fig:fst-eq-car.

Along the road: the forward push must balance the two forces that hold the car back. So the drag and the rolling resistance add up to \qty{450}{N}, and the drag is $\qty{450}{N} - \qty{130}{N} = \qty{320}{N}$.

Up and down: the weight of the car is $mg = \qty{1.28e4}{N}$. The road pushes up on the four tyres with a force of the same size, \qty{1.28e4}{N}.

Check: with forward as the positive direction, the forces along the road add up to $+450 - 320 - 130 = 0$ newtons.
:::

::: figure fig:fst-eq-car {fig=s14-06-eq-car width=1}
A car at a steady velocity on a level road. (a) The car and its velocity (open arrow). (b) The forces on the car, drawn from its centre. The forces along the road are drawn to scale, so compare the length of the forward push with the lengths of the two backward arrows. The up and down arrows are not drawn at the same scale.
:::

The forward push of the road is not a "force of motion" that the car needs to keep moving. If the road and the air did not hold the car back, it would keep its velocity with no forward push at all. The forward push only balances the drag and the rolling resistance. If the driver presses the pedal harder, the forward push grows, the net force points forward, and the car speeds up. The drag grows with the speed, as Chapter 11 shows, so the forces balance again at a higher speed.

## A parachutist at a steady speed

A parachutist falls fast before her parachute opens. When it opens, she slows down quickly, and after a few seconds she falls at a steady speed of a few metres per second. From then on her velocity is constant, so she is in equilibrium.

::: example ex:fst-parachute (The pull of a parachute)
A parachutist of mass $m = \qty{75}{kg}$, with her harness, falls straight down at a steady \qty{5.0}{m/s} under an open parachute (made-up values). The lines of the parachute pull her up. Find the size of this pull.

Body: the parachutist, without the parachute. Two forces act on her, @fig:fst-eq-parachute. Her weight pulls her down, and the lines of the parachute pull her up. The air also pushes up on her body, but at \qty{5.0}{m/s} this push is small, and the example leaves it out.

Equilibrium: her velocity is constant relative to the ground, so the net force on her is zero. The pull of the lines is as large as her weight:
$$ mg = \qty{736}{N}. $$

Check: the speed is not in the answer. At any steady speed, the pull of the lines balances the weight.
:::

::: figure fig:fst-eq-parachute {fig=s14-06-eq-parachute width=1}
A parachutist at a steady speed. (a) The parachute, its lines and the parachutist, with her velocity (open arrow). (b) The forces on the parachutist, drawn from her centre: the pull of the lines up and her weight down, with the same length.
:::

The example does not say why she falls at \qty{5.0}{m/s} and not at some other steady speed. The air pushes up on the parachute, and this push grows with the speed. Chapter 11 shows how the speed settles at the value where this push balances the weight of the parachutist and the parachute together.

## Voyager 1 far from the Sun

Voyager 1 is a space probe that moves away from the Sun, far beyond the planets. From 1990 to 2025 its distance from the Sun grew from \qty{40}{au} to \qty{166}{au}, where 1 au, the astronomical unit, is \const{au}, about the distance of the Earth from the Sun. Far from the Sun, the forces on the probe are small.

@fig:fst-voyager-speed shows the speed of Voyager 1 relative to the Sun on the first day of each year from 1990 to 2025. JPL computes these speeds from a path that it fitted to the tracking of the probe, with the pulls of the Sun and the planets [@horizons2026]. On a scale that starts at zero, panel (a), the graph is almost a flat line. In 35 years the speed fell from \qty{17.896}{km/s} to \qty{16.921}{km/s}, by 5.4 percent. From 2015 to 2025 it fell by \qty{0.098}{km/s}, 0.6 percent.

::: figure fig:fst-voyager-speed {fig=s14-06-voyager-speed width=1}
The speed of Voyager 1 relative to the Sun on the first day of each year, from the JPL Horizons system [@horizons2026]. (a) On a scale from zero: the line is almost flat. (b) The same speeds on a larger scale. Look at how the drop from one year to the next gets smaller as the years go by.
:::

So Voyager 1 is close to equilibrium, but it is not in equilibrium. The Sun still pulls it back, @fig:fst-voyager-coast. Panel (b) of @fig:fst-voyager-speed shows the effect. From 1990 to 1991 the speed fell by \qty{0.100}{km/s}. From 2015 to 2025 it fell by about \qty{0.01}{km/s} in each year, ten times less, because the pull of the Sun gets weaker as the probe gets farther away. In these ten years the speed fell by about 0.06 percent in each year. The other planets and the stars pull on the probe much less than the Sun.

::: figure fig:fst-voyager-coast {fig=s14-06-voyager-coast width=1}
Voyager 1 far from the Sun (not to scale). Its velocity (open arrow) points away from the Sun, and the pull of the Sun points back toward it. The pull is small, so the probe is close to equilibrium.
:::

The drops in panel (b) are not all the same from one year to the next. The planets, mostly Jupiter, pull on the Sun, so the Sun moves a little: in these years, at \qty{9}{m/s} to \qty{16}{m/s} about the centre of the solar system. The frame of the Sun is therefore not quite an inertial frame, and the speed relative to the Sun shows this small motion as a wiggle.

::: example ex:fst-voyager (A light-year at the speed of Voyager 1)
From 2015 to 2025 the speed of Voyager 1 relative to the Sun stayed close to $v = \qty{16.96}{km/s}$: the eleven speeds of the data set have this mean, and half their range is \qty{0.049}{km/s}. At this speed, how long does the probe take to travel one light-year?

Distance: one light-year is the distance that light travels in one year, $c \times \qty{1}{yr}$, with $c = \const{c}$.

Time: at a steady speed the time is the distance divided by the speed,
$$ t = \frac{c \times \qty{1}{yr}}{v} = \frac{\const{c}}{\qty{1.696e4}{m/s}} \times \qty{1}{yr} = \qty{1.77e4}{yr}. $$

That is about 17 700 years, if the speed stays as it is. The speed still falls a little, so the real time is a little longer. The spread of the speeds, \qty{0.049}{km/s}, changes the time by about 50 years.

Check: in one year the probe goes $v \times \qty{1}{yr} = \qty{5.35e11}{m}$, which is \qty{3.58}{au}. The data set shows that its distance from the Sun grew by \qty{3.57}{au} in each year from 2015 to 2025.
:::

## Two kinds of equilibrium, one rule

The book is at rest, and the car, the parachutist and Voyager 1 move. For the first law there is no difference. In each case the frame is a good inertial frame, the net force is zero, or close to zero for Voyager 1, and the velocity stays the same. In each case you find a missing force from the rule that the forces add up to zero.

::: check chk:fst-equilibrium
1. A lamp hangs at rest from the ceiling on a cord. Name the two forces on the lamp, and compare their sizes.
2. At the top of its flight, a ball thrown straight up is at rest for an instant. Is it in equilibrium there? Give a reason.
3. A cyclist rides at a steady \qty{20}{km/h} along a straight, level road. Is the net force on her zero? Is the forward push of the road on her bicycle zero?
4. From the data of @fig:fst-voyager-speed, is Voyager 1 in equilibrium relative to the Sun? Say what the data show.
:::
