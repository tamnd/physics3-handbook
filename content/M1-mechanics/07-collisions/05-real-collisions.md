---
title: Real collisions
---

A ball hits the floor, a bullet stops in a block of wood, a probe swings past Jupiter, a spacecraft strikes an asteroid. All four are collisions, and each one shows you something that the carts on a track do not. The ball shows how large the force of a collision is, and why we may neglect other forces during it. The bullet needs momentum for one stage of the motion and energy for the next. The probe collides with a planet without touching it. And when a spacecraft hit an asteroid in 2022, the debris pushed the asteroid more than the spacecraft itself did.

## The force of contact

A bounce is over before you can see how the ball touches the floor. A tennis ball stays on a hard floor for about \qty{5}{ms}, and a small steel ball on a steel block for some tens of microseconds [@cross1999]. During this time the force between the bodies rises from zero to a peak and falls back to zero, as @fig:contact-force-time shows. The impulse of the force is the area under the curve, and by Chapter 5 it equals the change of the momentum of each body. The mean force of the contact is the impulse divided by the contact time:
$$ \bar{F} = \frac{J}{\Delta t} = \frac{\Delta p}{\Delta t} . $$ {#eq:mean-contact-force}
The peak force is larger than the mean. If the force rises and falls like half a sine wave, the area under it is $2F_\text{max}\Delta t/\pi$, so $F_\text{max} = \pi\bar{F}/2$.

::: figure fig:contact-force-time {fig=m1-07-contact-force-time width=1}
The force of a hard floor on a tennis ball during a bounce, as a model. The force rises and falls like half a sine wave over the contact time $\Delta t = \qty{5.0}{ms}$. The shaded area is the impulse $J$. The dashed line is the mean force $\bar{F} = J/\Delta t$, and the dotted line near the axis is the weight of the ball, about 400 times smaller than the peak.
:::

::: example ex:tennis-ball-force (The force on a bouncing tennis ball)
A tennis ball of mass $m = \qty{57}{g}$ is dropped from $h = \qty{2.54}{m}$ onto concrete, as in @ex:tennis-ball-e. It bounces with $e = 0.75$, and the contact lasts $\Delta t = \qty{5.0}{ms}$. Find the impulse, the mean force and the peak force of the floor on the ball. Compare them with the weight of the ball.

*Estimate.* The ball hits at about \qty{7}{m/s} and leaves at about \qty{5}{m/s}, so its momentum changes by about $(0.06 \times 12)\,\mathrm{N\,s} = \qty{0.7}{N s}$. Over \qty{5}{ms} this is a force of about \qty{140}{N}.

*Solution.* With $g = \const{g}$, the ball hits the floor at $v_1 = \sqrt{2gh} = \qty{7.06}{m/s}$ and leaves at $e v_1$ upward. The momentum changes by
$$ J = m(1 + e)v_1 = \qty{0.704}{N s} , $$
so the mean force and the peak force are
$$ \bar{F} = \frac{J}{\Delta t} = \qty{141}{N} , \qquad F_\text{max} = \frac{\pi \bar{F}}{2} = \qty{221}{N} . $$
The weight of the ball is $mg = \qty{0.559}{N}$. The peak force is about 400 times larger.

*Check.* During the contact the weight gives the impulse $mg\,\Delta t = \qty{0.0028}{N s}$, only 0.4 percent of $J$. So it was right to treat the bounce as a collision with no external force, and to use the velocities immediately before and immediately after it.
:::

This is the reason why the laws of collisions work so well. The forces between the bodies are hundreds of times larger than gravity, friction or the push of a hand. Over the short [contact time]{.idx} the impulse of these external forces is small, so the total momentum of the bodies is nearly the same immediately before and immediately after the collision. The external forces matter again before and after.

## The ballistic pendulum

How fast does a bullet fly? In 1742 [Benjamin Robins]{.idx key="Robins, Benjamin"} answered this question with [a heavy wooden block that hung as a pendulum]{.idx key="ballistic pendulum"}. The bullet hits the block and stays in it, and the block swings up to a height $h$ that is easy to measure. @fig:ballistic-pendulum shows the two stages.

::: figure fig:ballistic-pendulum {fig=m1-07-ballistic-pendulum width=1}
The ballistic pendulum. (a) A bullet of mass $m$ at the speed $v$ hits a block of mass $M$ at rest, which hangs on two strings. (b) Immediately after the collision, before the block has moved, the block and the bullet move together at the speed $V$. (c) The block swings up until it stops at the height $h$. Momentum stays the same in the collision, from (a) to (b). Mechanical energy stays the same in the swing, from (b) to (c).
:::

Each stage keeps one quantity and loses the other. The collision is perfectly inelastic. It is so short that the block does not move during it, so the strings stay vertical, and no horizontal external force acts. So momentum stays the same, by @eq:sticky:
$$ m v = (m + M)\,V . $$
During the swing the strings pull at right angles to the path and do no work, and only gravity does work. So the mechanical energy stays the same, by Chapter 6: $\tfrac12 (m + M)V^2 = (m + M)\,g h$, and $V = \sqrt{2gh}$. Together,
$$ v = \frac{m + M}{m}\,\sqrt{2gh} . $$ {#eq:ballistic-pendulum}
The order of the stages matters. The momentum of the block and the bullet is not the same during the swing, because the strings and gravity pull on them. The kinetic energy is not the same during the collision. A student who uses the energy for both stages, $\tfrac12 m v^2 = (m + M)\,g h$, gets a speed far too small.

::: example ex:ballistic-pendulum (A ballistic pendulum in the lab)
A bullet of mass $m = \qty{10.0}{g}$ hits a block of mass $M = \qty{2.00}{kg}$ and stays in it. The block rises by $h = \qty{5.0}{cm}$. Find the speed of the bullet and the part of its kinetic energy that is left after the collision.

*Estimate.* The block swings up a few centimetres, so it moves at about \qty{1}{m/s} after the collision. The bullet is 200 times lighter, so it moved some 200 times faster.

*Solution.* With $g = \const{g}$, the block starts its swing at $V = \sqrt{2gh} = \qty{0.990}{m/s}$, and by @eq:ballistic-pendulum
$$ v = \frac{m + M}{m}\,V = \qty{199}{m/s} . $$
By @eq:sticky-energy-ratio the part of the kinetic energy that is left after the collision is
$$ \frac{m}{m + M} = 0.0050 . $$
Only 0.50 percent of the kinetic energy of the bullet is left. The rest warms and deforms the bullet and the wood.

*Check.* With only the conservation of energy we would get $v = \sqrt{2(m + M)gh/m} = \qty{14}{m/s}$, far too slow for a bullet. The answer of \qty{199}{m/s} is the speed of an air gun pellet: reasonable.
:::

## The gravity assist

A space probe that passes close to a planet does not touch it, but it collides with it all the same. The probe comes in from far away, the planet pulls it into a curved path, and the probe leaves again. Before and after, the two bodies are far apart and do not act on each other. Only the start and the end matter for the laws of momentum and energy, so this is a collision.

::: definition def:gravity-assist (Gravity assist)
A **gravity assist** is a pass of a space probe close to a planet that changes the speed and the direction of the probe in the frame of the Sun. The planet gives the probe energy, or takes energy from it, only through gravity.
:::

Look at the pass in the frame of the planet. Gravity is a conservative force, so the probe leaves with the same speed $u$ with which it came in. The collision is elastic, and the planet is so heavy that it does not move. Only the direction of the probe changes, by an angle that depends on how close the probe passes. This is the case $m_1 \ll m_2$ of @fig:velocity-diagram-cm: the centre of mass moves with the planet, and the velocity of the probe turns on a circle of radius $u$ around it.

Now look at the same pass in the frame of the Sun, in which the planet moves with the velocity $\mathbf{U}$. By @eq:cm-frame-velocity the velocity of the probe is $\mathbf{U} + \mathbf{u}$ before the pass and $\mathbf{U} + \mathbf{u}'$ after it, with $\lvert\mathbf{u}'\rvert = \lvert\mathbf{u}\rvert$. The two velocities differ in direction and also in size, as @fig:gravity-assist-frames shows. The largest gain comes when the probe meets the planet head on and is turned straight back. Then the elastic collision of @eq:elastic-1d, with $m_2 \gg m_1$, gives $v_{1\mathrm{f}} = -v_{1\mathrm{i}} + 2v_{2\mathrm{i}}$. A probe that comes in at the speed $v$ toward a planet at the speed $U$ leaves at
$$ v_\mathrm{f} = v + 2U . $$ {#eq:gravity-assist-head-on}
A tennis ball that hits a moving racket head on gains speed in the same way.

::: figure fig:gravity-assist-frames {fig=m1-07-gravity-assist-frames width=1}
A gravity assist at Jupiter. (a) In the frame of Jupiter the probe comes in and leaves at the same speed $u$, and its path turns by $90^\circ$. (b) In the frame of the Sun Jupiter moves with the velocity $\mathbf{U}$. The velocity of the probe is $\mathbf{U} + \mathbf{u}$ before the pass and $\mathbf{U} + \mathbf{u}'$ after it. The second arrow is longer: the probe has gained speed.
:::

::: example ex:jupiter-assist (A probe passes Jupiter)
Jupiter moves around the Sun at $U = \qty{13.06}{km/s}$ [@williams2024jupiter]. A probe of mass $m = \qty{1000}{kg}$ comes in at $u = \qty{10.0}{km/s}$ relative to Jupiter, at a right angle to the velocity of Jupiter. Jupiter turns its path by $90^\circ$, so that it leaves in the direction in which Jupiter moves. Find the speed of the probe relative to the Sun before and after the pass, and the energy it gains.

*Estimate.* Before the pass the two velocities are at a right angle, and after it they are in the same direction. So the speed grows from somewhat more than \qty{13}{km/s} to $(13 + 10)\,\mathrm{km/s} = \qty{23}{km/s}$.

*Solution.* Before the pass, by Pythagoras,
$$ v_\mathrm{i} = \sqrt{U^2 + u^2} = \qty{16.45}{km/s} , $$
and after it
$$ v_\mathrm{f} = U + u = \qty{23.06}{km/s} . $$
The probe gains $\qty{6.61}{km/s}$. Its kinetic energy grows by
$$ \Delta K = \tfrac12 m (v_\mathrm{f}^2 - v_\mathrm{i}^2) = \qty{1.306e11}{J} . $$

*Check.* The energy comes from Jupiter. The momentum of the probe changes by $m\,\Delta\mathbf{u}$, of size $m u\sqrt{2}$, and Jupiter, of mass $M = \qty{1.898e27}{kg}$, takes the opposite change. Its speed changes by $\Delta V = \sqrt{2}\,m u/M = \qty{7.5e-21}{m/s}$. This is far too small to measure, but the energy of Jupiter changes by $M\,\mathbf{U} \cdot \Delta\mathbf{V}$. The angle between $\mathbf{U}$ and $\Delta\mathbf{V}$ is $135^\circ$, so this change is $\qty{-1.306e11}{J}$, the energy that the probe gains. To turn by $90^\circ$ at this speed, the probe passes at about 7.3 times the radius of Jupiter from its centre, on a hyperbola (Chapter 12, @sec:conic-kinds).
:::

A probe can also lose speed in a gravity assist, if it passes in front of the planet, so that its path turns the other way. Probes to Mercury do this to fall closer to the Sun. The two [Voyager probes]{.idx key="Voyager"}, launched in 1977, used Jupiter and Saturn to reach the outer planets much sooner than their rockets could have taken them without help.

## A spacecraft hits an asteroid

On 26 September 2022 at 23:14 UTC, the spacecraft of the [Double Asteroid Redirection Test (DART)]{.idx key="DART (Double Asteroid Redirection Test)"} of NASA hit [Dimorphos]{.idx}, a small asteroid that orbits a larger asteroid, [Didymos]{.idx} [@cheng2023]. This was the first test of a way to push an asteroid off a path toward the Earth. DART had a mass of $\qty{579.4}{kg}$ and hit at $\qty{6.14}{km/s}$ relative to Dimorphos. Dimorphos is about \qty{177}{m} long, and its mass is nearly eight million times that of DART. @fig:dart-geometry shows the geometry.

::: figure fig:dart-geometry {fig=m1-07-dart-geometry width=1}
The DART impact, not to scale. Dimorphos orbits Didymos at a distance of \qty{1.206}{km}, once in 11.92 hours. DART hit Dimorphos nearly head on against its orbital motion, at $14^\circ$ to the direction of the orbit. Debris, the ejecta, flew out from the crater, back along the path of DART. The push of the impact and of the ejecta slowed Dimorphos on its orbit.
:::

If DART had only stuck in Dimorphos, the collision would have been perfectly inelastic, and @eq:sticky would give the change of velocity of Dimorphos. But the impact threw out a large cloud of rock and dust back toward the side from which DART came. By the third law the ejecta pushed Dimorphos the other way, in the direction in which DART moved. So Dimorphos got more momentum than DART brought.

::: definition def:momentum-enhancement (Momentum enhancement factor)
In a [kinetic impact]{.idx} on an asteroid, the **momentum enhancement factor** $\beta$ is the momentum that the asteroid gains divided by the momentum of the impactor. With no ejecta, $\beta = 1$.
:::

In the simplest model the [ejecta]{.idx} fly straight back along the path of the impactor. Along the direction of the orbit,
$$ M\,\Delta v_T = \beta\, m\, U_T , $$ {#eq:momentum-enhancement}
where $M$ is the mass of the asteroid and $m$ is the mass of the impactor. $U_T$ is the component of the velocity of the impactor along the orbit, and $\Delta v_T$ is the change of the orbital speed of the asteroid.

::: example ex:dart-beta (How much did the ejecta push?)
DART, of mass $m = \qty{579.4}{kg}$, hit Dimorphos with the component $U_T = \qty{5.961}{km/s}$ of its velocity against the orbit of Dimorphos. The orbital speed of Dimorphos fell by $\Delta v_T = \qty{2.70}{mm/s}$ [@cheng2023]. Dimorphos is close to an ellipsoid with the axes \qty{177}{m}, \qty{174}{m} and \qty{116}{m}. If its density is $\qty{2400}{kg/m^3}$, its volume is $\tfrac{\pi}{6} \times 177 \times 174 \times 116\,\mathrm{m^3} = \qty{1.87e6}{m^3}$ and its mass is $M = \qty{4.49e9}{kg}$. Find $\beta$.

*Estimate.* Without ejecta, Dimorphos would slow by about $\qty{600}{kg} \times \qty{6000}{m/s} / \qty{4.5e9}{kg} = \qty{0.8}{mm/s}$. The measured change is three to four times larger.

*Solution.* With no ejecta the change would be
$$ \Delta v_0 = \frac{m U_T}{M} = \qty{0.769}{mm/s} . $$
By @eq:momentum-enhancement,
$$ \beta = \frac{M\,\Delta v_T}{m U_T} = 3.51 . $$

*Check.* The full analysis of @cheng2023 takes the measured direction of the ejecta and the shapes of both asteroids into account. Its value of $\beta$ for the same density is 3.61, with an uncertainty of about 0.2. The simple model is close. The ejecta carried about two and a half times as much momentum as DART itself. The density of Dimorphos is not known well, and $\beta$ grows with it: @lab:dart and @exr:dart-density explore this.
:::

A $\beta$ much larger than 1 is good news for the [defence of the Earth]{.idx key="planetary defence"}: a spacecraft can push a loose, rubble-like asteroid much harder than its own momentum suggests. The change of \qty{2.7}{mm/s} looks tiny, but it changed the period of the orbit of Dimorphos around Didymos by more than half an hour, and telescopes on the Earth measured the change [@thomas2023]. @lab:dart uses this measurement.

::: check chk:real-collisions
1. A ball of $\qty{0.16}{kg}$ hits a bat at $\qty{40}{m/s}$ and leaves at $\qty{50}{m/s}$ the other way. The contact lasts $\qty{1.0}{ms}$. Find the mean force.
2. In the ballistic pendulum, why may we not use conservation of momentum for the swing?
3. A probe at $\qty{10}{km/s}$ meets Saturn head on, which moves at $\qty{9.7}{km/s}$, and is turned straight back. How fast does it leave, relative to the Sun?
4. If $\beta$ were 1 for DART, would the change of the orbital speed of Dimorphos be larger or smaller than the measured one, and by what factor?
:::
