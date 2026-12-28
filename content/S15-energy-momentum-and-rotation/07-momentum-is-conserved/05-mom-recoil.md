---
title: Recoil and explosions
---

Stand on ice and throw a heavy ball forward, and you slide backward, although nothing outside pushes you.

## A push from rest

Take the skater and the ball as the system. During the short throw their weights and the push of the ice balance, and the ice gives almost no friction. So the system is closed along the ice (@sec:mom-two-carts), and its total momentum stays zero, as it was before the throw. With $v_1 = v_2 = 0$, @eq:mom-conservation gives
$$ 0 = m_1 v_1' + m_2 v_2' , \quad \text{so} \quad v_1' = -\frac{m_2}{m_1}\, v_2' . $$ {#eq:mom-recoil}
The motion back of a body that pushes another body away is **recoil**. The minus sign gives the opposite direction, and a heavy body recoils slowly, as a gun does when it fires a bullet.

::: example ex:mom-skater (A skater throws a ball)
A skater of \qty{50}{kg} at rest on ice throws a ball of \qty{2.0}{kg} forward at \qty{10}{m/s}, @fig:mom-skater. Find her velocity and the kinetic energy of each body, with positive in the direction of the throw.

Inputs: $m_1 = \qty{50}{kg}$ (the skater); $m_2 = \qty{2.0}{kg}$ (the ball); $v_2' = \qty{10}{m/s}$; both at rest at first.

Estimate: she is 25 times heavier than the ball, so she moves back 25 times more slowly.

*The recoil.* The ball gets the momentum $m_2 v_2' = \qty{20}{kg m/s}$, so by @eq:mom-recoil the skater moves at
$$ v_1' = -\frac{\qty{20}{kg m/s}}{\qty{50}{kg}} = \qty{-0.40}{m/s} . $$

*The kinetic energy.* By @eq:kpe-kinetic, the ball gets $\tfrac12 \times \qty{2.0}{kg} \times (\qty{10}{m/s})^2 = \qty{100}{J}$ and the skater gets $\tfrac12 \times \qty{50}{kg} \times (\qty{0.40}{m/s})^2 = \qty{4.0}{J}$.

Units: $\mathrm{kg\,m/s} \div \mathrm{kg} = \mathrm{m/s}$, and $\mathrm{kg} \times (\mathrm{m/s})^2 = \mathrm{J}$.

Check: $\qty{50}{kg} \times (\qty{-0.40}{m/s}) + \qty{20}{kg m/s} = 0$, the total before the throw. The momenta have the same size, but the light ball gets 25 times more kinetic energy.
:::

::: figure fig:mom-skater {fig=s15-07-skater width=1}
The skater and the ball of @ex:mom-skater, with positive to the right, (a) before and (b) after the throw. Look at the two momentum arrows, which have the same length and opposite directions.
:::

## Explosions

A firework that bursts is an explosion: a body at rest breaks into parts. If the parts form a closed system for the short burst, their total momentum stays zero. So if the body breaks into two parts, they get momenta of the same size in opposite directions, and the lighter part moves faster, @fig:mom-explosion. The kinetic energy comes from chemical energy, as the \qty{104}{J} of the throw came from the muscles of the skater, or from a spring (@eq:kpe-spring). So an explosion is a sticky collision run backward (@sec:mom-sticky), in which internal energy becomes kinetic energy.

::: figure fig:mom-explosion {fig=s15-07-explosion width=0.8}
A squeezed spring pushes apart two carts of masses $2m$ and $m$ at rest. The momentum arrows have the same length, so the total momentum stays zero.
:::

A rocket uses recoil all the time, with the gas of its engine in place of the ball. The engine pushes hot gas out of the back, and the gas carries momentum backward, so the rocket gets the same momentum forward. It pushes on its own gas, not on the air, so it works in empty space too, @sec:trd-walking.

## DART and Dimorphos

Recoil can also make a hit stronger. In 2022 the DART spacecraft of NASA hit Dimorphos, a small moon of the asteroid Didymos, @fig:mom-dart. DART had a mass of \qty{579.4}{kg} and hit at \qty{6.14}{km/s}, at \qty{14}{°} to the track of Dimorphos [@cheng2023]. By @eq:fan-components, its momentum along the track was $\qty{579.4}{kg} \times \qty{6140}{m/s} \times \cos\qty{14}{°} = \qty{3.45e6}{kg m/s}$.

The mass of Dimorphos has not been measured, but its size and an assumed density of \qty{2400}{kg/m^3} give about \qty{4.5e9}{kg}. If DART stuck and nothing flew off, @eq:mom-sticky would give, in the frame where Dimorphos was at rest,
$$ \Delta v = \frac{\qty{3.45e6}{kg m/s}}{\qty{4.5e9}{kg} + \qty{579.4}{kg}} = \qty{0.77}{mm/s} . $$

::: figure fig:mom-dart {fig=s15-07-dart width=1}
DART and Dimorphos, not to scale. (a) DART hits Dimorphos nearly head on. (b) The ejecta carry momentum backward, so Dimorphos gets more momentum than DART brought.
:::

The orbital period of Dimorphos fell from \qty{11.92}{h} to \qty{11.37}{h}, 33 minutes shorter [@thomas2023]. From this, @cheng2023 find a change of velocity of \qty{2.70}{mm/s} along the track, about 3.5 times the estimate. The extra came from recoil. The hit threw rock and dust, the ejecta, back along the path of DART, so Dimorphos got extra momentum forward. In this simple picture the ejecta carried about 2.5 times the momentum of DART. A fuller calculation by @cheng2023 gives 3.61 in place of 3.5. The value depends on the assumed density of Dimorphos, from 2.2 to 4.9 for densities from 1500 to \qty{3300}{kg/m^3}.

::: check chk:mom-recoil
1. A rifle of \qty{4.0}{kg} fires a bullet of \qty{0.010}{kg} at \qty{400}{m/s}. Find the recoil velocity of the rifle.
2. Two skaters at rest push apart. Skater A of \qty{60}{kg} moves off at \qty{1.0}{m/s}. Find the velocity of skater B of \qty{40}{kg}, and the kinetic energy of each.
3. Say why a rocket can speed up where there is no air.
4. A firework at rest bursts into two pieces. A piece of \qty{0.20}{kg} flies east at \qty{30}{m/s}. Find the velocity of the other piece, of \qty{0.30}{kg}.
5. Take the density of Dimorphos as \qty{1500}{kg/m^3}. Find the change of velocity without ejecta, and the factor of the measured change.
:::
