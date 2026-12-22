---
title: Force and mass
---

The first law says what a body does when the net force on it is zero. To say what a force does, we must first measure forces and masses. This section gives one way to measure each. The way is operational: it is a list of things to do in a lab, and each step can be tested.

## Force measured with a spring

You met force at school as a push or a pull (S14, Chapter 8). A push or a pull always comes from a second body: a hand, a string, the floor, the Earth. It has a size and a direction. We measure it with a spring, because a spring stretches more when it pulls harder.

Take one spring and mark its length at rest. Call the pull of this spring a unit of force when its stretch has a set value, for example \qty{5.0}{cm}. Now hang a ring from two such springs side by side, each stretched by the same \qty{5.0}{cm}. The pull on the ring is two units. With three springs it is three units. A [spring scale]{.idx} is a spring whose stretch is marked against such pulls, as in @fig:spring-scale-calibration.

::: figure fig:spring-scale-calibration {fig=m1-03-spring-scale-calibration width=1 alt="Left: a scale spring pulls a ring down against one, two and three reference springs. Right: points of stretch against force from 0 to 5 units lie on a straight line through the origin, with small error bars."}
Calibration of a spring scale. (a) The scale spring holds a ring against $n$ reference springs, each stretched by its unit length. (b) The stretch of the scale spring against $n$. The points are computed for a spring with a stretch of \qty{2.0}{cm} per unit, with an error of \qty{2}{mm} in each reading. The line through the origin fits within the bars, so this spring is linear over this range.
:::

The calibration does not depend on a law of springs. It only uses the fact that equal springs, equally stretched, pull equally. A spring that obeys Hooke's law, with a stretch in proportion to the pull, is easy to read, and Chapter 4 studies it. A spring that does not obey Hooke's law still works: you read its stretch on the curve of the calibration.

::: definition def:force (Force)
A **force** on a body is the push or the pull of a second body on it. It is a vector. Its size is the reading of a calibrated spring scale that, in its place, has the same effect on the body, and its direction is the direction of the pull of that scale.
:::

## Forces add as vectors

Two friends pull a sledge with two ropes at an angle, and the sledge moves straight ahead, between the ropes. One person in front could take their place. Two forces on one body have the same effect as one force, their vector sum. This is a fact of experiment, not a definition. To test it, pull a ring with two spring scales at an angle. Then find the one scale that holds the ring in place against both. Its reading and direction are those of the vector sum of the two pulls, within the errors of the scales. The ancient name of this rule is the parallelogram of forces, and Newton gave it as a corollary of his laws [@newton1999, Corollary 1].

::: definition def:net-force (Net force)
The **net force** on a body is the vector sum of all the forces that other bodies exert on it:
$$ \mathbf{F}_\text{net} = \mathbf{F}_1 + \mathbf{F}_2 + \cdots + \mathbf{F}_n = \sum_{i=1}^{n} \mathbf{F}_i. $$ {#eq:net-force}
:::

You add forces as you add displacements (Chapter 2 of this volume): add the $x$ components, add the $y$ components, and build the sum from them. @fig:force-sum shows three forces on one ring and their sum. A body on which the net force is zero is in equilibrium, even though each separate force may be large. Chapter 10 studies bodies in equilibrium.

::: figure fig:force-sum {fig=m1-03-force-sum width=1 alt="Left: three arrows from one point, of 4.0 newtons along x, 3.0 newtons along y, and 2.0 newtons down and to the left. Right: the same arrows placed head to tail, with the sum drawn from the first tail to the last head, 3.0 newtons at 31.5 degrees above the x axis."}
The sum of three forces on a ring. (a) The forces $\mathbf{F}_1$ (\qty{4.0}{N} along $x$), $\mathbf{F}_2$ (\qty{3.0}{N} along $y$) and $\mathbf{F}_3$ (\qty{2.0}{N} at \qty{225}{\degree}). (b) Head to tail, the sum $\mathbf{F}_\text{net}$ goes from the first tail to the last head (@ex:three-forces).
:::

::: example ex:three-forces (The sum of three forces)
The ring of @fig:force-sum has the three forces of the caption on it. The components of the net force are the sums of the components of the forces:
$$ F_{\text{net},x} = F_{1x} + F_{2x} + F_{3x}, \qquad F_{\text{net},y} = F_{1y} + F_{2y} + F_{3y}. $$
So $F_{\text{net},x} = \qty{4.0}{N} + 0 + \qty{2.0}{N}\cos 225^\circ = \qty{4.0}{N} - \qty{1.41}{N} = \qty{2.59}{N}$, and $F_{\text{net},y} = 0 + \qty{3.0}{N} + \qty{2.0}{N}\sin 225^\circ = \qty{3.0}{N} - \qty{1.41}{N} = \qty{1.59}{N}$. With the components before rounding, the size is $\sqrt{(\qty{2.586}{N})^2 + (\qty{1.586}{N})^2} = \qty{3.03}{N}$, and the direction is $\arctan(1.586/2.586) = 31.5^\circ$ above the $x$ axis. A fourth force of \qty{3.03}{N} at $211.5^\circ$ holds the ring in equilibrium.
:::

## Mass measured by acceleration

Hit a football and a bowling ball with the same kick, and the football flies off while the bowling ball hardly moves. The bowling ball has more inertia. Mass is the measure of this inertia, and we measure it with one force and two accelerations.

Pull a standard cart with a spring that has a set stretch, so that the force is the same each time. Measure the acceleration $a_0$ of the cart. Now pull a second cart with the same spring at the same stretch, and measure its acceleration $a$. @fig:mass-by-acceleration shows the two runs. The experiment shows that the ratio $a_0/a$ does not depend on the size of the force: pull with two springs, and both accelerations double. So the ratio is a property of the two carts.

::: figure fig:mass-by-acceleration {fig=m1-03-mass-by-acceleration width=1 alt="Two rows. In each row a hand pulls a cart with a spring of the same stretch. The top cart is the standard of 1.00 kilogram and has an acceleration arrow of 0.60 metres per second squared. The bottom cart is larger and has a shorter arrow of 0.40 metres per second squared."}
Mass by acceleration. The same spring at the same stretch pulls a standard cart of \qty{1.00}{kg} and an unknown cart. The standard cart speeds up at \qty{0.60}{m/s^2}, the unknown cart at \qty{0.40}{m/s^2}, so the unknown mass is $1.00 \times 0.60/0.40 = \qty{1.50}{kg}$.
:::

::: definition def:mass (Mass)
The **mass** $m$ of a body is the measure of its inertia. When one force gives a standard body of mass $m_0$ the acceleration $a_0$, and gives the body the acceleration $a$, the mass of the body is
$$ m = m_0\,\frac{a_0}{a}. $$ {#eq:mass-ratio}
:::

Two more facts of experiment make mass a useful quantity. First, masses add: two carts tied together have the mass $m_1 + m_2$. Second, the mass of a body does not change when it moves at the speeds of this volume. At speeds near the speed of light the simple rule of @eq:mass-ratio fails, and shelf R treats that case.

The mass of @eq:mass-ratio is the [inertial mass]{.idx}. A balance compares a different property: the pull of the Earth on two bodies, the [gravitational mass]{.idx}. All experiments find the two masses equal, to about one part in $10^{15}$ in the best tests. Chapter 11 compares the two masses, and Chapter 13 gives the tests and what they mean for frames.

## The kilogram

The standard body of @eq:mass-ratio needs a mass of one unit. From 1889 to 2019 the [kilogram]{.idx} was the mass of one metal cylinder of platinum and iridium, kept near Paris. Its copies drifted against it by about 50 micrograms in a century, and nobody could say which of them had changed. Since 20 May 2019 the kilogram has been defined by a fixed value of the [Planck constant]{.idx} $h$ [@bipm2019]. In that definition the metre and the second are fixed too, so a mass can be measured in any lab that can measure lengths, times and electric quantities with enough care.

The [Kibble balance]{.idx} turns $h$ into a mass, as @fig:kibble-balance shows. In the first mode a coil in the field of a magnet carries a current $I$. The magnetic force on the coil holds the weight $mg$ of the mass on the other side. In the second mode the coil moves through the same field at a speed $v$, and a voltage $U$ appears across it. The field and the length of the wire cancel between the two modes, and
<!-- phb:allow U003 U is a voltage and I a current here, not an energy and a moment of inertia -->
$$ mgv = UI. $$ {#eq:kibble}
The voltage and the current are measured against two quantum effects, the Josephson effect and the quantum Hall effect, whose constants contain $h$. The best balances reach about 1 part in $10^8$ [@robinson2016]. Chapter 7 of volume E1 explains the magnetic force on the coil.

::: figure fig:kibble-balance {fig=m1-03-kibble-balance width=0.8 alt="A beam balance. On one side hangs a test mass. On the other side hangs a coil of wire inside a ring magnet. Arrows show the weight mg down, the magnetic force up, and in a second drawing the coil moving at speed v with a voltage U across it."}
The Kibble balance, not to scale. (a) Weighing mode: the magnetic force on a coil with the current $I$ holds the weight $mg$. (b) Moving mode: the coil moves at the speed $v$, and the voltage $U$ appears. The two modes together give $mgv = UI$.
:::

::: check chk:force-and-mass
1. A spring stretches \qty{3.0}{cm} under one unit of force. If it is linear, what is its stretch under 2.5 units?
2. One spring gives a \qty{2.0}{kg} cart an acceleration of \qty{0.90}{m/s^2}. The same spring at the same stretch gives a second cart \qty{0.30}{m/s^2}. What is the mass of the second cart?
3. Two forces of \qty{5.0}{N} act on one body, one along $+x$ and one at \qty{120}{\degree} to it. What are the size and the direction of the net force?
:::
