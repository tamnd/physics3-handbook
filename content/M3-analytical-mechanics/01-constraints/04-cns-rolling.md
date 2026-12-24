---
title: "Rolling: a constraint on velocities"
---

Roll a coin on a table, steering it with a finger, and bring it back to where it started, facing the same way. Look at the mark on its rim. It may be at the top, or it may not. It depends on the path. Rolling ties the velocities of the coin together, but it does not tie its positions. This section finds what that means for the count of the previous sections.

## A wheel on a line

Start with a wheel that rolls along a straight line, as in M1 (@sec:rolling). Let $x$ be the position of its centre and $\phi$ the angle through which it has turned. [[rolling-without-slipping|Rolling without slipping]] gives $v_\mathrm{cm} = \omega R$ (@eq:rolling-condition), which in these coordinates reads

$$
\dot x = R\dot\phi .
$$ {#eq:cns-wheel}

This is a constraint on velocities. But you can integrate it at once: $x - R\phi$ has zero rate of change, so $x - R\phi = \text{const}$. That is an equation between the coordinates, a holonomic constraint in disguise. The wheel has one degree of freedom, and $x$ by itself fixes it: ten turns always carry the centre ten rims along.

## A coin on a table

Now let the wheel roll on a plane, and steer it. Think of a coin held upright by a finger, or a single wheel such as that of a unicycle. Four numbers fix it (@fig:cns-coin): the position $(x, y)$ of the point of contact, the heading $\psi$ of the coin, and the angle $\phi$ through which it has turned on its axle. When it rolls without slipping, the point of contact moves along the heading at the speed $R\dot\phi$:

$$
\dot x = R\dot\phi\cos\psi , \qquad \dot y = R\dot\phi\sin\psi .
$$ {#eq:cns-coin}

::: figure fig:cns-coin {fig=m3-01-coin width=0.75}
A coin rolling upright on a table. Its point of contact is at $(x, y)$, it faces along the heading $\psi$, and it has turned through the angle $\phi$ about its own axle, shown by a mark on its rim. Rolling ties the velocity of the contact point to $\dot\phi$ and $\psi$.
:::

Try to integrate @eq:cns-coin as you did @eq:cns-wheel. It fails, because $\cos\psi$ and $\sin\psi$ change as the coin steers. The test of @fig:cns-two-paths shows why it must fail. Roll a coin of radius \qty{11.6}{mm} from A to B, \qty{0.30}{m} apart, along two paths. On path 1 it rolls straight. On path 2 it rolls the same line, but on the way it runs once round a circle of radius \qty{5.0}{cm} and then goes on.

::: figure fig:cns-two-paths {fig=m3-01-two-paths interactive=cns-coin width=0.9}
Two paths of a rolling coin, seen from above, from A to B. Path 1 is straight. Path 2 adds a loop of radius \qty{5.0}{cm}. The coin ends at the same point and with the same heading on both paths. Yet it has turned 4.12 times on path 1 and 8.43 times on path 2, so the mark on its rim ends in a different place.
:::

Both paths end at B, with the coin facing the same way. On path 1 the coin rolls \qty{0.30}{m} and turns through $\phi = 0.30/0.0116 = 25.9$ radians, 4.12 turns. On path 2 it rolls a further \qty{0.314}{m} round the circle, so $\phi = 52.9$ radians, 8.43 turns. Same $x$, $y$ and $\psi$; different $\phi$. In the moving version of @fig:cns-two-paths, sliders set the radius of the loop and the number of times that the coin runs round it, and the mark on the rim moves with them.

So no equation $f(x, y, \psi, \phi) = 0$ can hold for the coin. With loops of the right size it can reach any value of $\phi$ at any $(x, y, \psi)$. Its configuration space has all four dimensions, and the coin can reach every point of it. Yet at each instant it can move in only two ways: it can roll forward or back, and it can turn on the spot. A constraint on the velocities that cannot be integrated to an equation between the coordinates is a **nonholonomic constraint**.

## Coordinates against velocities

The coin needs four coordinates, but it has only two independent velocities, $\dot\phi$ and $\dot\psi$. Which number is its count of degrees of freedom? Books differ. This book keeps the count of @sec:cns-degrees-of-freedom, the number of coordinates that the system can reach freely, which is four for the coin. It names the other count the number of independent velocities, two for the coin.

For a holonomic system the two counts agree. For a nonholonomic one they do not, and that changes the method. The constraints of @eq:cns-coin cannot be used to remove a coordinate. They must be carried along as equations between the velocities. Chapter 2 does that with Lagrange multipliers.

## Parking a car

How can a car park sideways in a gap if its wheels never slide? A car shows the same thing as the coin, on a larger scale. Fix its position by the point $(x, y)$ at the middle of its rear axle, and its heading by $\psi$. Its rear wheels roll and do not slide sideways, so the rear axle moves only along the heading:

$$
\dot x\sin\psi - \dot y\cos\psi = 0 .
$$ {#eq:cns-no-sideslip}

The car cannot move sideways. Yet everyone who parallel parks moves a car sideways into a gap. The trick is a short series of moves (@fig:cns-parking). Back up on an arc with the wheels turned one way, then back up on an arc with them turned the other way, then pull forward. Each move obeys @eq:cns-no-sideslip; the sum of the moves is a step sideways. So @eq:cns-no-sideslip is not an equation between $x$, $y$ and $\psi$. It is nonholonomic, and the car can reach every position and heading in the plane, which is why parking works at all.

::: figure fig:cns-parking {fig=m3-01-parking width=1}
Parallel parking. Each move obeys the constraint that the rear axle moves only along the heading of the car. Two arcs in reverse, turned opposite ways, end with the car parallel to where it began, but shifted sideways into the gap.
:::

A single constraint on the velocities of two coordinates, $a(x, y)\,\dot x + b(x, y)\,\dot y = 0$, is always holonomic. It says $\mathrm{d}y/\mathrm{d}x = -a/b$, a first-order differential equation whose solutions are a family of curves $g(x, y) = \text{const}$ (math3:N4). So a nonholonomic constraint needs at least three coordinates, as the car has. The coin has four, and two constraints.

::: check chk:cns-rolling
1. A bicycle wheel of radius \qty{0.35}{m} rolls \qty{22}{m} along a straight road. How many turns does it make? Does the answer depend on anything but the distance?
2. A coin rolls once round a closed path and comes back facing the same way. Must the mark on its rim be back in its starting place?
3. An ice skate can glide along its blade and turn, but not slide sideways. Give its coordinates in the plane, its constraint, and its number of independent velocities.
4. Why can a single constraint on the velocities of a system with two coordinates never be nonholonomic?
:::
