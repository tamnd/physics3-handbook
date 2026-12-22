---
title: The Coriolis force
---

Hang a heavy ball on a long wire and let it swing along a line that you marked on the floor. Come back an hour later. Unless you live at the equator, the ball no longer swings along that line, though you see nothing that pushed it aside. What turned it is the Coriolis force $-2m\boldsymbol{\Omega} \times \mathbf{v}'$ of Section 13.4, which acts on a body that moves over the ground. It is small: at most $2\Omega v' = \qty{1.46e-4}{m/s^2}$ for each metre per second of the speed. In daily life the friction of the road, the push of a hand or the wind hides it. But it acts all the time and always to one side. Over a long fall, a long flight or a slow swing, it adds up. This section finds its direction on the ground and follows it in a falling stone, in the winds, in a sink, in the flight of a shell and in the pendulum of Foucault.

## The Coriolis force on the ground {#sec:coriolis-ground}

At a point on the ground at the latitude $\lambda$, take the axis $x$ to the east, $y$ to the north and $z$ up. @fig:coriolis-local-axes shows that the axis of the Earth lies in the plane of $y$ and $z$. It points north and up at the angle $\lambda$ above the horizon, so

$$ \boldsymbol{\Omega} = \Omega\,(0,\ \cos\lambda,\ \sin\lambda). $$

::: figure fig:coriolis-local-axes {fig=m1-13-coriolis-local-axes width=0.6}
The local axes at a point at the latitude $\lambda$: $x$ east, into the page, $y$ north and $z$ up. The angular velocity $\boldsymbol{\Omega}$ of the Earth is parallel to the axis through the poles. At the point it has the part $\Omega\cos\lambda$ along $y$ and the part $\Omega\sin\lambda$ along $z$.
:::

Write the velocity in the frame of the ground as $\mathbf{v}' = (v'_x, v'_y, v'_z)$. The cross product gives the Coriolis acceleration:

$$ -2\boldsymbol{\Omega} \times \mathbf{v}' = 2\Omega\,\left(v'_y\sin\lambda - v'_z\cos\lambda,\ \ -v'_x\sin\lambda,\ \ v'_x\cos\lambda\right). $$ {#eq:coriolis-local}

Read the three parts one by one.

- A body that moves over the ground, with $v'_z = 0$, feels the horizontal acceleration $2\Omega\sin\lambda$ times its speed, at right angles to its velocity. In the northern half of the Earth, where $\sin\lambda > 0$, it points to the right of the motion. In the southern half it points to the left. At the equator it is zero.
- A body that falls, with $v'_z < 0$, feels an acceleration to the east, of the size $2\Omega\cos\lambda\,|v'_z|$. A body that rises is pushed to the west.
- A body that moves to the east is pushed up, and a body that moves to the west is pushed down. A ship that sails east weighs a little less than a ship that sails west. [Eötvös]{.idx key="Eötvös effect"} explained this effect in measurements of gravity at sea, early in the twentieth century.

The vertical part only changes the weight a little. The horizontal parts change the paths.

::: example ex:car-coriolis (The Coriolis force on a car)
A car drives north at $v' = \qty{30}{m/s}$ on a straight level road at the latitude $\lambda = 45^\circ$. Find the horizontal Coriolis acceleration and its direction. Take $\Omega = \qty{7.292e-5}{rad/s}$.

*Solution.* The car moves along $y$, so by @eq:coriolis-local the horizontal acceleration is along $x$, to the east:

$$ a_\text{Cor} = 2\Omega v'\sin\lambda = \qty{3.09e-3}{m/s^2}. $$

That is $3.15 \times 10^{-4}$ of $g$, to the right of the motion. The road must push the car to the west with a force of friction $m a_\text{Cor}$ to keep it on the straight line.

*Check.* With no friction, on ice, the car would move on a circle to the right with the radius $v'^2/a_\text{Cor} = \qty{291}{km}$. The bend is far smaller than the bends of any road. @fig:car-coriolis shows the two cases.
:::

::: figure fig:car-coriolis {fig=m1-13-car-coriolis width=1.0 alt="Two panels seen from above, north up and east to the right. Left: a car on a straight road that runs north, with its velocity v prime up the page. On the car, the Coriolis force m a Cor points east, to the right, and the friction of the road, of the same size, points west; a Cor is 3.09 times 10 to the minus 3 metres per second squared. Right: on ice the car would turn to the right on a circle of radius 291 kilometres, clockwise, drawn to scale with a bar of 100 kilometres; the straight road is a dashed line along the start of the circle."}
The car of @ex:car-coriolis, which drives north at 30 m/s at the latitude $45^\circ$, seen from above. (a) On the road, the Coriolis force $m a_\text{Cor}$ points east. The friction of the road points west and has the same size. The arrows are not to scale: $a_\text{Cor} = \qty{3.09e-3}{m/s^2}$. (b) On ice, with no friction, the car would turn to the right on a circle of radius 291 km, drawn to scale.
:::

## A falling stone {#sec:falling-body}

Now you can answer the Predict question at the start of the chapter. A stone falls from rest from the height $H$. Its vertical velocity is $v'_z = -g t$, as in Chapter 1. The Coriolis force changes this velocity only a little, so take $v'_z = -gt$ in @eq:coriolis-local. The acceleration to the east is $2\Omega g t\cos\lambda$. Integrate twice from rest: the stone moves to the east by $\tfrac13\Omega g t^3\cos\lambda$. It falls for the time $t = \sqrt{2H/g}$, so it lands to the east of the point straight below the release, by

$$ x = \tfrac13\Omega g t^3\cos\lambda = \tfrac13\Omega\sqrt{8H^3/g}\,\cos\lambda. $$ {#eq:eastward-deflection}

::: example ex:tower-drop (A stone dropped from a tower 100 m tall)
A stone falls from rest from the top of a tower of height $H = \qty{100}{m}$. Find the deflection at the equator and at the latitude $45^\circ$. Neglect the air, and take $g = \const{g}$ and $\Omega = \qty{7.292e-5}{rad/s}$.

*Solution.* The time of the fall is

$$ t = \sqrt{\frac{2H}{g}} = \qty{4.515}{s}. $$

At the equator, $\cos\lambda = 1$, and @eq:eastward-deflection gives

$$ x = \tfrac13\Omega g t^3 = \qty{22.0}{mm}, $$

to the east. At $45^\circ$ the deflection is smaller by the factor $\cos 45^\circ$: 15.5 mm.

*Check.* In the frame of the stars, the top of the tower is 100 m farther from the axis of the Earth than its foot, so it moves to the east faster by $\Omega H = \qty{7.29}{mm/s}$. The stone starts with the speed of the top, so it must get ahead of the foot. The answer to the Predict is: to the east, by about 2.2 cm.
:::

The check of the example gives the direction but not the exact number. In the frame of the stars, gravity points to the centre of the Earth, so it gives no torque about the axis, and the stone keeps its angular momentum about the axis (Chapter 9). As it falls, it comes nearer to the axis, so it must turn faster, as a skater who pulls in her arms turns faster. It turns faster than the tower, and it gets ahead to the east. This argument, done with care, gives @eq:eastward-deflection again. @fig:coriolis-falling-body shows the two views.

::: figure fig:coriolis-falling-body {fig=m1-13-coriolis-falling-body width=1.0}
A stone falls from a tower on the equator. (a) In the frame of the ground, the Coriolis force pushes it to the east, and it lands to the east of the foot of the plumb line. (b) In the frame of the stars, seen from above the North Pole, the tower turns with the Earth. The stone keeps its angular momentum, turns faster than the tower as it falls, and gets ahead. Not to scale: the deflection is 2.2 cm for a tower of 100 m.
:::

[Ferdinand Reich]{.idx key="Reich, Ferdinand"} measured the effect in 1831. He dropped balls 158.5 m down a mine shaft in Freiberg, in Saxony, at the latitude $50.9^\circ$. @eq:eastward-deflection gives 27.6 mm there. The single drops scattered by centimetres, because of the air in the shaft, so he took the mean of many drops. The mean was about 28 mm to the east. A second, much smaller effect moves the stone a little to the south in the northern half of the Earth. It is of the order of $\Omega^2$, and we neglect it.

## Winds around a low {#sec:winds}

Air flows from high pressure toward [low pressure]{.idx key="wind!around a low"}. In the northern half of the Earth the Coriolis force turns it to the right. So the air does not flow straight into a low. It turns to the right of its path and goes around the low anticlockwise, seen from above, as in @fig:coriolis-winds. In the southern half the air goes around a low clockwise. That is the turn of each storm on a weather map.

::: figure fig:coriolis-winds {fig=m1-13-coriolis-winds width=1.0}
Air flows toward a low in the northern half of the Earth. (a) With no rotation, the air would flow straight in, along the push of the pressure (grey arrows). (b) The Coriolis force turns each stream to the right. The air goes around the low anticlockwise and slowly spirals in. Close to the ground, friction lets it spiral in faster. The lines of constant pressure are circles.
:::

When does the Coriolis force matter? Compare it with the acceleration that a flow needs to turn. Air at the speed $v$ on a curve of the size $L$ needs the acceleration $v^2/L$. The Coriolis force gives $2\Omega v\sin\lambda$. The ratio is

$$ \frac{v^2/L}{2\Omega v\sin\lambda} = \frac{v}{2\Omega L\sin\lambda}, $$ {#eq:rossby-number}

the [Rossby number]{.idx}. For the wind around a low at $45^\circ$, with $v = \qty{10}{m/s}$ and $L = \qty{1000}{km}$, the ratio is 0.097. The Coriolis force is ten times larger than the acceleration of the turn of the flow. So the wind cannot flow into the low: it blows almost along the lines of constant pressure, with the push of the pressure toward the low balanced by the Coriolis force away from it. This balance holds for most of the winds above the ground and for the large currents of the ocean.

## The sink myth {#sec:sink-myth}

You may have heard that the water in a [sink]{.idx} drains anticlockwise in the northern half of the Earth and clockwise in the southern half. Apply @eq:rossby-number to a sink. The water moves at about $v = \qty{0.1}{m/s}$ over the size $L = \qty{0.3}{m}$, so the ratio is about 3200 at $45^\circ$. The Coriolis acceleration is about $\qty{1e-5}{m/s^2}$. The water in a sink still moves from the filling, the basin is not round, and the plug hole is not at the centre. Each of these gives accelerations hundreds or thousands of times larger. @fig:sink-myth-numbers compares the sizes. The sense of the turn in a sink comes from the way you filled it, and it can be either one.

::: figure fig:sink-myth-numbers {fig=m1-13-sink-myth-numbers width=1.0}
Accelerations in a sink and in the weather, on a log scale, in m/s². For the sink, water at 0.1 m/s across 0.3 m; for the weather, wind at 10 m/s around a low 1000 km across; both at the latitude $45^\circ$. In the sink, the acceleration $v^2/L$ of the turn of the flow is 3200 times the Coriolis acceleration. In the weather, the Coriolis acceleration is ten times $v^2/L$.
:::

The effect is real, but you must work to see it. In 1962 Ascher Shapiro at MIT filled a round tank about 1.8 m across and let the water settle for a day. Then he opened a small hole at the centre. Toward the end of the drain, the water turned anticlockwise, each time [@shapiro1962]. In 1965 a group in Sydney did the same experiment and found the clockwise turn of the southern half of the Earth [@trefethen1965]. The day of rest let the motions of the filling die out, and the slow drain gave the Coriolis force time to act.

## Long-range shells {#sec:long-range-shells}

A shell from a [long-range gun]{.idx key="shell, long-range"} flies for about a minute over tens of kilometres. The Coriolis force acts on it all that time. The horizontal velocity of hundreds of metres per second gives a sideways push, by @eq:coriolis-local. The vertical velocity gives a push to the west on the way up and to the east on the way down. For a shell that flies for 60 s over 20 km, these add up to tens of metres, and @exr:cannon-ball finds 44 m. Gunners must aim for it.

## The Foucault pendulum {#sec:foucault}

In 1851 Léon Foucault hung a ball of 28 kg on a wire 67 m long from the dome of the [Panthéon]{.idx} in Paris. It swung with a period of 16.4 s, and in an hour its plane of swing turned by about $11^\circ$, clockwise seen from above. A **Foucault pendulum** is a long pendulum that can swing in any vertical plane. Its plane of swing turns slowly relative to the ground, because the ground turns.

Start at the North Pole. In the frame of the stars, the forces on the ball, its weight and the pull of the wire, both lie in the plane of swing. So nothing turns the plane: it stays fixed relative to the stars, and the Earth turns under it. In the frame of the ground the plane turns clockwise, once in a sidereal day, at $15.04^\circ$ an hour. At the equator the axis of the Earth is horizontal. The horizontal part of the Coriolis force in @eq:coriolis-local is zero there, and the plane does not turn. At the latitude $\lambda$, only the vertical part $\Omega\sin\lambda$ of the rotation acts on the horizontal swing. The plane turns clockwise in the north and anticlockwise in the south, at the rate

$$ \Omega\sin\lambda. $$ {#eq:foucault-rate}

The equations of the swing show this in detail. For small swings, the ball moves in the horizontal plane, and by @eq:coriolis-local

$$ \ddot x = -\omega_0^2 x + 2\Omega\sin\lambda\,\dot y, \qquad \ddot y = -\omega_0^2 y - 2\Omega\sin\lambda\,\dot x, $$ {#eq:foucault-equations}

with $\omega_0 = \sqrt{g/L}$, where $L$ is the length of the wire, as for any pendulum (Chapter 6). In a frame that turns at the rate $\Omega\sin\lambda$ with the plane, the two Coriolis terms cancel, and the ball swings as an ordinary pendulum, along a line through the centre. @exr:foucault-equations shows this. @fig:foucault-path shows the path from the simulation `foucault`, which integrates @eq:foucault-equations for the pendulum of the Panthéon.

::: figure fig:foucault-path {fig=m1-13-foucault-path width=1.0 interactive=foucault-pendulum alt="Two panels. Left: the path of the bob seen from above over 8 periods, with the rotation of the Earth made 200 times larger. The bob swings through the centre and back, and each swing is turned a little clockwise from the one before, so the path is a star of thin petals with a sharp point at each end, inside a circle of radius 3 m. Right: the angle of the plane of the swing against the time over 24 hours. A dashed line for the pole rises to 361 degrees, the dots for Paris lie on a line that rises to 272 degrees, and the line for the equator stays at zero."}
The swing of the pendulum of the Panthéon, 67 m long at the latitude $48.85^\circ$, seen from above in the frame of the ground, from the simulation `foucault`. (a) The path over 8 periods of 16.42 s, with the rotation of the Earth made 200 times larger so that the turn shows. The ball stops at each end of its swing, so the path has a sharp point there. With the true rotation the plane turns by only $0.05^\circ$ in each period. (b) The angle of the plane of swing over 24 h with the true rotation. The points of the simulation lie on the line of $11.33^\circ$ an hour, between the pole ($15.04^\circ$ an hour) and the equator (0).
:::

::: example ex:foucault-paris (The pendulum in Paris)
Find the rate at which the plane of the pendulum of the Panthéon turns, at the latitude $\lambda = 48.85^\circ$. How long does it take to turn once? By how much does the plane turn in one period of 16.42 s, and how far does the end of a swing of 3 m move?

*Solution.* At the pole the plane turns once in a sidereal day of 86164 s, at $\qty{15.041}{°/h}$. By @eq:foucault-rate the rate in Paris is

$$ \Omega\sin\lambda = \qty{15.041}{°/h} \times \sin 48.85^\circ = \qty{11.33}{°/h}. $$

A full turn takes $360/11.33 = 31.8$ hours. In one period the plane turns by $0.0517^\circ$, and the end of a swing of 3 m moves by $\qty{2.7}{mm}$ along its arc.

*Check.* A full turn of the plane at the latitude $\lambda$ takes a sidereal day divided by $\sin\lambda$: a sidereal day at the poles, longer at all other latitudes, and without end at the equator. Foucault put a ring of sand at the ends of the swing. A pin under the ball cut the sand at each pass, and in each period the cut moved by about 3 mm.
:::

@fig:foucault-rate-vs-latitude shows @eq:foucault-rate for all latitudes. In Hanoi, at $21.03^\circ$, the plane turns at $5.40^\circ$ an hour and takes 66.7 hours to turn once. In Ho Chi Minh City, at $10.78^\circ$, it turns at $2.81^\circ$ an hour, once in about 128 hours. In Sydney, at $33.9^\circ$ south, it turns anticlockwise at $8.39^\circ$ an hour.

::: figure fig:foucault-rate-vs-latitude {fig=m1-13-foucault-rate-vs-latitude width=0.7}
The rate at which the plane of a Foucault pendulum turns, $\Omega\sin\lambda$ in degrees an hour, against the latitude. It is $15.04^\circ$ an hour at the poles and zero at the equator. A positive rate is clockwise seen from above. The points mark Paris, Hanoi, Ho Chi Minh City and Sydney.
:::

The simulation `foucault` lets you set the latitude, the length and the swing, and turn the Coriolis term off. @exr:foucault-no-coriolis asks what is left then.

::: simulation sim:foucault (The Foucault pendulum) {sim=foucault}
The program integrates @eq:foucault-equations by the Runge-Kutta method of order 4 and writes the path of the ball and the angle of the plane of swing. Its test is that the plane turns at $\Omega\sin\lambda$: $11.33^\circ$ an hour in Paris, $15.04^\circ$ at the pole, 0 at the equator, and the opposite sense in the south. You set the latitude, the length of the wire, the size of the swing and a factor that makes the rotation of the Earth larger.
:::

::: check chk:coriolis-force
1. A train runs south at 40 m/s at the latitude $30^\circ$ north. Which way does the Coriolis force push it, and how large is the acceleration?
2. A stone is dropped from a tower at the North Pole. To first order in $\Omega$, where does it land?
3. In which direction do the winds go around a low over Australia?
4. A Foucault pendulum hangs at the equator. Why does its plane not turn?
:::
