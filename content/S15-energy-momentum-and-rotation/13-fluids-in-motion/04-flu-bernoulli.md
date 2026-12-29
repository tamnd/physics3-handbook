---
title: Bernoulli's equation
---

Water that enters the narrow part of a pipe speeds up, so it gains kinetic energy. Some force must do work on it. That force comes from the water behind it, which pushes harder than the water ahead. This section turns this energy balance into one equation, and uses it for a jet from a hole and for a wing.

## Energy for each volume

Think of a small amount of water of volume $V$ and mass $m = \rho V$. By @eq:kpe-kinetic, its kinetic energy is $\frac{1}{2} m v^2$, so the kinetic energy for each cubic metre is $\frac{1}{2}\rho v^2$. In the same way, @eq:kpe-gravity gives the gravitational potential energy for each cubic metre, $\rho g h$. Here $h$ is the height above a level that you choose. Both terms are in J/m³, and a joule for each cubic metre is a newton for each square metre. So they have the unit of pressure, the pascal.

Pressure is also work for each volume. Take all the water in a pipe between place 1, where the area is $A_1$, and place 2, where it is $A_2$. In a short time, the water at place 1 moves on by a short distance $s_1$, so the volume $V = A_1 s_1$ enters the stretch there. By @eq:flu-continuity, the same volume leaves at place 2, where the water moves on by $s_2$, with $A_2 s_2 = V$. The water behind the stretch pushes at place 1 with the force $p_1 A_1$, and by @eq:wrk-along it does the work $p_1 A_1 s_1 = p_1 V$. The water ahead pushes back at place 2 and does the work $-p_2 A_2 s_2 = -p_2 V$. So the net work on the water is $(p_1 - p_2) V$.

The flow is steady, so the water between the two places looks the same after the short time as before. The energy has changed only as if the volume $V$, of mass $\rho V$, had been carried from place 1, with $v_1$ and $h_1$, to place 2, with $v_2$ and $h_2$. With no friction, the net work equals this change of kinetic and potential energy:
$$ (p_1 - p_2) V = \frac{1}{2}\rho V (v_2^2 - v_1^2) + \rho V g (h_2 - h_1) . $$
Divide by $V$, and put the terms of place 1 on the left and those of place 2 on the right. The result is **Bernoulli's equation** [@ling2016, Section 14.6]:
$$ p_1 + \frac{1}{2}\rho v_1^2 + \rho g h_1 = p_2 + \frac{1}{2}\rho v_2^2 + \rho g h_2 . $$ {#eq:flu-bernoulli}

So the sum $p + \frac{1}{2}\rho v^2 + \rho g h$ is the same at every point of one streamline, the path that a small piece of the fluid follows. Four conditions must hold: a steady flow, no friction in the fluid (no viscosity), a fluid that does not compress, and points on one streamline. The equation is the energy balance of @sec:cen-mechanical-energy, written for each cubic metre of a moving fluid [@urone2022, Section 12.2]. For a fluid at rest, $v_1 = v_2 = 0$, and it gives @eq:flu-depth again.

::: figure fig:flu-bars {fig=s15-13-bars width=0.9}
Water flows through a pipe that narrows to half its area, widens again to its first area, and climbs. At each of three places, a bar shows the three terms of Bernoulli's equation: the pressure above the pressure of the air, $\frac{1}{2}\rho v^2$ and $\rho g h$. The bars have the same height.
:::

In @fig:flu-bars, the kinetic term grows in the narrow part, and the pressure falls by the same amount. Where the pipe climbs, the potential term grows, and the pressure falls again. The sum stays the same, so the bars keep one height.

## Faster water, lower pressure

In the level pipe of @ex:flu-pipe, $h_1 = h_2$, so the terms $\rho g h$ cancel. With $v_1 = \qty{0.50}{m/s}$ and $v_2 = \qty{2.0}{m/s}$, the pressure in the narrow part is lower by
$$ p_1 - p_2 = \frac{1}{2}\rho (v_2^2 - v_1^2) = \frac{1}{2} \times \qty{1000}{kg/m^3} \times \left( (\qty{2.0}{m/s})^2 - (\qty{0.50}{m/s})^2 \right) = \qty{1875}{Pa} , $$
about \qty{1.9}{kPa}. By @eq:flu-depth, this is the pressure under a column of water $\qty{1875}{Pa} / (\qty{1000}{kg/m^3} \times \const{g}) = \qty{0.19}{m}$ high. So the water in the second tube of @fig:flu-pipe stands about 19 cm lower.

So faster water has a lower pressure, not a higher one. The water speeds up as it enters the narrow part, so a net force must push it forward, by S14's @eq:snd-second-law. That force comes from the higher pressure behind it.

## Water from a hole

::: derivation der:flu-torricelli (The speed of water from a hole)
A wide vessel, open to the air, holds a liquid of density $\rho > 0$. A small hole is at the depth $h > 0$ below the surface. The flow is steady, and the liquid does not compress and has no friction. The vessel is wide, so the surface falls slowly, and its speed is about zero.

Follow a streamline from the surface to the hole. Take the zero level at the hole, so the surface is at the height $h$. At the surface, the pressure is $p_0$, the pressure of the air, and the speed is zero. Outside the hole, the jet is in the open air, so the pressure is $p_0$ again, and the speed is $v$. By @eq:flu-bernoulli,
$$ p_0 + 0 + \rho g h = p_0 + \frac{1}{2}\rho v^2 + 0 . $$
Subtract $p_0$ from both sides, and divide by $\frac{1}{2}\rho$, which is positive:
$$ v^2 = 2 g h . $$
The speed is the positive square root (math3:S15, Chapter 2):
$$ v = \sqrt{2 g h} . $$ {#eq:flu-torricelli}
:::

This is the result of Torricelli [@urone2022, Section 12.3]. Here $h$ is the depth of the hole below the surface. The water leaves at the speed that a body reaches when it falls freely from rest through $h$, by S14's @eq:ffa-fall-speed. The density cancels, so a liquid with no friction leaves at this speed whatever its density. A larger hole gives more water each second, but not a faster jet.

::: example ex:flu-hole (A hole in a bottle)
A wide bottle of water has a small hole \qty{0.20}{m} below the surface. Find the speed of the jet.

Inputs: $h = \qty{0.20}{m}$, the depth of the hole below the surface; $g = \const{g}$.

Estimate: $2 g h$ is about $2 \times 10 \times 0.2 = 4$, so $v$ is about \qty{2}{m/s}.

*The speed.* By @eq:flu-torricelli,
$$ v = \sqrt{2 g h} = \sqrt{2 \times \const{g} \times \qty{0.20}{m}} = \qty{1.98}{m/s} . $$

Units: $\sqrt{(\mathrm{m/s^2}) \times \mathrm{m}} = \sqrt{\mathrm{m^2/s^2}} = \mathrm{m/s}$.

Check: a stone that falls from rest through \qty{0.20}{m} also reaches \qty{1.98}{m/s}. A hole at the surface, $h = 0$, gives no jet, and a hole four times as deep gives twice the speed.
:::

::: example ex:flu-jet (How far the jet goes)
The bottle of @ex:flu-hole stands on a box, and the hole is \qty{0.45}{m} above the floor. The jet leaves the hole level. How far from the hole does it reach the floor?

Inputs: $v = \qty{1.98}{m/s}$; $H = \qty{0.45}{m}$, the height of the hole above the floor; $h = \qty{0.20}{m}$; $g = \const{g}$.

Estimate: the fall takes about $\sqrt{2 \times 0.45/10}$, or \qty{0.3}{s}, so the jet goes about $2 \times 0.3 = \qty{0.6}{m}$.

*The time.* The jet leaves level, so this is a horizontal launch, as in S14's @sec:tdm-horizontal-launch. Each piece of water falls through $H$, so S14's @eq:ffa-fall-time gives
$$ t = \sqrt{\frac{2 H}{g}} = \sqrt{\frac{2 \times \qty{0.45}{m}}{\const{g}}} = \qty{0.303}{s} . $$

*The range.* By S14's @eq:tdm-range, $R = v t = \qty{1.98}{m/s} \times \qty{0.303}{s} = \qty{0.60}{m}$.

Units: $\sqrt{\mathrm{m}/(\mathrm{m/s^2})} = \mathrm{s}$, and $(\mathrm{m/s}) \times \mathrm{s} = \mathrm{m}$.

Check: with $v = \sqrt{2 g h}$ and $t = \sqrt{2H/g}$, $g$ cancels, and $R = 2\sqrt{h H} = 2\sqrt{\qty{0.20}{m} \times \qty{0.45}{m}} = \qty{0.60}{m}$. A hole on the floor, $H = 0$, gives no range.
:::

::: figure fig:flu-torricelli {fig=s15-13-torricelli width=0.8 interactive=flu-torricelli}
The bottle of @ex:flu-jet, drawn to scale. The hole is 0.20 m below the surface and 0.45 m above the floor, and the jet reaches the floor 0.60 m away.
:::

As the bottle drains, $h$ falls, so the jet slows and lands closer. In the moving version, you can watch the jet shorten as the level falls, @fig:flu-torricelli.

## The wing

A wing lifts an aircraft because it turns the air down. By the third law, S14's @eq:trd-third-law, the air then pushes the wing up [@urone2022, Section 12.2]. The flow follows the curve of the wing and leaves it turned down, @fig:flu-wing. The pressure above the wing is lower than the pressure of the air around it, and the pressure below is higher [@babinsky2003]. A popular story says that the air over the top must meet the air below at the back edge, so it must move faster. That story is false: smoke in a wind tunnel shows that the air over the top arrives first [@babinsky2003].

::: figure fig:flu-wing {fig=s15-13-wing width=0.9}
Air flows from the left past a wing. The streamlines bend over the wing and leave it turned down. The pressure is lower above the wing and higher below it, so the air pushes the wing up.
:::

::: check chk:flu-bernoulli
1. Water flows through a level pipe at \qty{1.0}{m/s}, and then at \qty{3.0}{m/s} in a narrow part. By how much is the pressure lower in the narrow part?
2. Set $v = 0$ everywhere in Bernoulli's equation. Which equation of this chapter do you get?
3. A hole is \qty{0.80}{m} below the surface of the water in a wide tank. Find the speed of the jet.
4. How much deeper must a hole be to give a jet twice as fast?
5. State the four conditions under which Bernoulli's equation holds.
:::
