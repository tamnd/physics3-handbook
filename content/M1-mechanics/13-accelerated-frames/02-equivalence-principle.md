---
title: The equivalence principle
---

Think of the braking bus again, this time with a floor as smooth as ice. A heavy trunk and a light bag on it slide forward side by side, with the same acceleration $-\mathbf{A}$. The inertial force $-m\mathbf{A}$ is larger on the trunk, in proportion to its mass. So every body in the frame gets the same acceleration, whatever it is made of. The forces of springs, strings, friction and electric charges do not have this property. Only one other force behaves like this: gravity. This section follows that likeness from a thought experiment to the best tests of today.

## The box of Einstein {#sec:einstein-box}

Close yourself in a box with no windows. In @fig:einstein-elevator (a) the box stands at rest on the ground. You let a ball go, and it falls to the floor with the acceleration $g$. In @fig:einstein-elevator (b) the box is far from all stars and planets, and a rocket under it speeds it up at $g$. You let the ball go. No force acts on the ball now, so it keeps the velocity that the box had at that instant. The floor speeds up toward it, and in the frame of the box the ball falls with the acceleration $g$. A light ball and a heavy ball, a ball of wood and a ball of lead, all fall in the same way in both boxes.

::: figure fig:einstein-elevator {fig=m1-13-einstein-elevator width=0.8}
Two closed boxes. (a) At rest on the Earth, in the gravity $\mathbf{g}$. (b) Far out in space, speeding up at $g$ with the acceleration $\mathbf{A}$. In each box a ball is let go, and the dots show it at steps of \qty{0.1}{s}. The patterns are the same: no experiment with falling bodies tells the two boxes apart.
:::

The equation of motion in the box shows why. In the box at rest on the Earth, the ball feels its weight $m\mathbf{g}$. In the box in space, by @eq:linear-inertial-force, it feels the inertial force $-m\mathbf{A}$. With $\mathbf{A} = -\mathbf{g}$ the two forces are the same, $m\mathbf{g}$, for every mass. A scale on the floor reads the same, and the accelerometer of a phone reads the same. In 1907 [Albert Einstein]{.idx key="Einstein, Albert"} asked if any experiment at all, with falling bodies or with light or with clocks, could tell the two boxes apart [@will2014]. His answer was no, and he made it a principle.

Now turn the idea around. Let the box fall freely near the Earth, as a lift whose cable breaks, or as the capsule of @fig:falling-frame-inertial. Its acceleration is $\mathbf{A} = \mathbf{g}$. A body of mass $m$ inside it feels gravity $m\mathbf{g}$ and the inertial force $-m\mathbf{A} = -m\mathbf{g}$. The two cancel for every body, and @eq:linear-inertial-force becomes
$$ m\mathbf{a}' = \mathbf{F}_\text{other}, $$ {#eq:falling-frame}
where $\mathbf{F}_\text{other}$ is the sum of the forces other than gravity. This is Newton's second law of an inertial frame with no gravity at all. A ball pushed gently across the capsule moves on a straight line at a constant speed, as @fig:falling-frame-inertial (b) shows.

::: figure fig:falling-frame-inertial {fig=m1-13-falling-frame-inertial width=0.85}
A capsule falls freely, and a ball inside it moves sideways. (a) In the frame of the ground, the capsule and the ball fall together with the acceleration $\mathbf{g}$, and the ball moves on a curve. (b) In the frame of the capsule, the ball moves on a straight line with the constant velocity $\mathbf{v}'$, as in an inertial frame with no gravity.
:::

So a freely falling frame is an inertial frame, and in it gravity has gone. This holds near one point only. The gravity of the Earth points to the centre of the Earth and gets weaker with height, so it is not the same in all parts of a large box. Section 13.3 finds what is left.

::: definition def:equivalence-principle (The equivalence principle)
The **equivalence principle** states that in a small region of space and for a short time, a freely falling frame is an inertial frame. No experiment inside it can detect a uniform gravity. In the same way, the inertial force in a frame with the acceleration $\mathbf{A}$ cannot be told from a uniform gravity $-\mathbf{A}$.
:::

## The tests {#sec:eotvos-tests}

Everything here rests on one fact about the world: all bodies fall with the same acceleration. If two materials fell a little differently, you could tell the two boxes apart. The weak form of the principle states only this fact, and it is a law that experiments test.

::: experiment xp:microscope (MICROSCOPE)
The satellite [MICROSCOPE]{.idx} of the French space agency CNES orbited the Earth at \qty{710}{km} from 2016 to 2018. It carried two hollow cylinders with the same axis, an inner one of a platinum alloy and an outer one of a titanium alloy, as @fig:microscope-satellite shows. Both fell around the Earth with the satellite. Electrodes held each cylinder at the centre of its cage and measured the force that they needed. If the Earth pulled one alloy a little harder than the other, the two forces would differ by a signal at a known frequency, set by the orbit and the spin of the satellite. Small thrusters cancelled the drag of the thin air on the satellite. A second pair of cylinders, both of platinum alloy, served as a control. In about three months of data with the titanium and platinum pair, the relative difference of the accelerations of the two alloys was $\eta = (-1.5 \pm 2.7) \times 10^{-15}$, with the statistical and the systematic errors added in quadrature [@touboul2022]. That is zero within its uncertainty.
:::

::: law law:weak-equivalence (The weak equivalence principle) {evidence=xp:microscope lean="none: an empirical law; the evidence is the experiment xp:microscope and the data lab lab:equivalence-tests"}
At the same place, all bodies on which no force other than gravity acts fall with the same acceleration, whatever their mass and their composition.
:::

::: figure fig:microscope-satellite {fig=m1-13-microscope-satellite width=0.8}
The test of MICROSCOPE [@touboul2022]. (a) The orbit at \qty{710}{km} above the ground, to scale, with the acceleration of free fall $\mathbf{g}$ at the satellite. (b) A cut along the axis of the two test masses: a cylinder of platinum alloy inside a cylinder of titanium alloy. The drawing is not to scale.
:::

The tests measure the relative difference of the accelerations $a_1$ and $a_2$ of two bodies at the same place,
$$ \eta = \frac{2(a_1 - a_2)}{a_1 + a_2}, $$ {#eq:eotvos-parameter}
called the [Eötvös parameter]{.idx}. In Chapter 11 the same fact appeared as the equality of the gravitational mass and the inertial mass. The ratio of the two is the same for all bodies, and $\eta$ measures the difference of this ratio between the two bodies. @fig:equivalence-tests plots the bounds on $\eta$ from 1687 to 2022.

::: figure fig:equivalence-tests {fig=m1-13-equivalence-tests width=1.0}
The bound on $|\eta|$ against the year of the test, on a log scale. Newton compared pendulums of gold, silver, lead, glass, sand, salt, wood, water and wheat [@newton1687]. Eötvös, Pekár and Fekete used a torsion balance [@eotvos1922], and so did Roll, Krotkov and Dicke [@roll1964], Braginsky and Panov [@braginsky1972], and the Eöt-Wash group [@schlamminger2008]. Lunar laser ranging compares the fall of the Earth and of the Moon toward the Sun [@williams2012]. MICROSCOPE flew in space [@touboul2017; @touboul2022]. For a test that measured $\eta$ with the standard uncertainty $\sigma$, the point is $|\eta| + 2\sigma$; for a test that gave only a bound, the point is that bound. The data are in the data set `equivalence-tests`.
:::

In 335 years the bound fell by a factor of about $10^{11}$. Newton could see a difference of one part in a thousand in the periods of his pendulums. MICROSCOPE could see one of a few parts in $10^{15}$. No test has found a difference.

::: estimate est:microscope (The signal that MICROSCOPE looked for)
At the height of \qty{710}{km}, the acceleration of free fall is $g_\mathrm{orb} = \qty{7.9}{m/s^2}$, by the law of gravitation of Chapter 11. A difference at the level $\eta = \qty{1e-15}{}$ gives the two cylinders the difference of acceleration
$$ \Delta a = \eta\, g_\mathrm{orb} \sim \qty{8e-15}{m/s^2}. $$
If no force held the cylinders, this difference would move one cylinder by $\tfrac12\Delta a\,t^2$ relative to the other. In a quarter of an orbit, $t = \qty{1.5e3}{s}$, that is
$$ \tfrac12 \Delta a\, t^2 \sim \qty{1e-8}{m}, $$
about one hundred times the size of an atom. The electrodes of MICROSCOPE measured the force, not the motion, but the estimate shows how small the signal was.
:::

Two remarks show what the tests mean. First, the principle is not only about ordinary matter. The Earth has a core of iron and the Moon has little iron. The energy that binds the Earth by its own gravity is a larger fraction of its mass than that of the Moon. [Lunar laser ranging]{.idx key="lunar laser ranging"} finds that both fall toward the Sun at the same rate to about $10^{-13}$ [@williams2012]. So gravitational binding energy falls in the same way as other mass. Second, a theory that unites gravity with the other forces might break the principle at some level. That is one reason the tests go on. A failure at any level would be a discovery.

## The step to general relativity

If gravity can be removed at each point by a choice of frame, perhaps gravity is not a force at all. Einstein took this step. In [general relativity]{.idx}, which Volume R2 develops, a freely falling body follows the straightest possible path in a curved spacetime, and the freely falling frames are the local inertial frames. The box of @fig:einstein-elevator also predicts new effects. In the box that speeds up, a beam of light sent across the box curves toward the floor, so gravity bends light. A clock at the top of the box runs faster than one on the floor, so clocks run at different rates at different heights. Section 13.7 meets this in the clocks of GPS satellites.

What no choice of frame can remove is the change of gravity from point to point. Two balls that fall side by side toward the centre of the Earth come closer together, and two balls one above the other move apart. In general relativity this is the curvature of spacetime. In Newtonian mechanics it is the tidal force, and the next section computes it.

::: check chk:equivalence-principle
1. An astronaut in a closed cabin feels her normal weight. Can she tell if the cabin stands on the Earth or speeds up at $g$ far from all stars, by watching falling bodies? By watching the drift of a dropped ball over a long time across a large cabin?
2. A torsion balance test gives $\eta = (2 \pm 3) \times 10^{-13}$. Is this a violation of the equivalence principle? What bound on $|\eta|$ does it give, at about 95 percent?
3. A ball of lead and a ball of wood are dropped together from \qty{50}{m}. If $\eta$ were $10^{-3}$, about the bound of Newton, how far apart would they land in height?
4. Why does a candle flame in a freely falling box become a sphere?
:::
