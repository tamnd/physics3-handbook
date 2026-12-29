---
title: Continuity
---

Put a thumb over the end of a garden hose, and the water shoots further. The hose still carries about the same water each second, but that water must now leave through a smaller gap, so it leaves faster. This section turns this idea into an equation.

## The same volume each second

Look at water that flows through a pipe with no leaks. A cross section is a flat cut across the pipe, with the area $A$. In a time $t$, water at the speed $v$ fills a length $v t$ of the pipe, so the volume that passes is $A v t$. The volume that passes each second is the volume flow rate [@ling2016, Section 14.5]:
$$ Q = A v . $$
Its unit is m³/s, but taps and pumps often give $Q$ in litres per minute, where a litre is $10^{-3}\,\mathrm{m^3}$.

Water hardly compresses. So the water that enters a length of pipe each second must leave it in that second, since it can neither pile up nor leak. Then $Q$ is the same at every cross section. For two cross sections 1 and 2 of one pipe, this gives the **continuity equation** [@urone2022, Section 12.1]:
$$ A_1 v_1 = A_2 v_2 . $$ {#eq:flu-continuity}

It holds for a steady flow of a liquid of one density, in a pipe with no leaks. The speed $v$ is the mean speed across the section, since water near the wall moves more slowly. Where the pipe is narrow, the water moves fast, and where it is wide, the water moves slowly. A gas is easy to squeeze, so the equation holds for a gas only while its density stays nearly the same.

The hose of the opening works in this way. Cover three quarters of the end, and the gap has a quarter of the area. If the flow stays about the same, the water leaves four times as fast. A faster jet flies further, as a ball thrown faster does.

::: example ex:flu-pipe (A pipe that narrows)
A level pipe narrows from \qty{2.0}{cm} across to \qty{1.0}{cm} across. Water flows at \qty{0.50}{m/s} in the wide part. Find the speed in the narrow part and the volume flow rate.

Inputs: $d_1 = \qty{0.020}{m}$; $d_2 = \qty{0.010}{m}$; $v_1 = \qty{0.50}{m/s}$. A round cross section of diameter $d$ has the area $A = \pi d^2/4$ (math3:S12).

Estimate: half the diameter gives a quarter of the area, so the water moves four times as fast, at about \qty{2}{m/s}. $A_1$ is about \qty{3e-4}{m^2}, so $Q$ is about \qty{1.5e-4}{m^3/s}, or 9 litres each minute.

*The areas.*
$$ A_1 = \frac{\pi \times (\qty{0.020}{m})^2}{4} = \qty{3.14e-4}{m^2} , \qquad A_2 = \frac{\pi \times (\qty{0.010}{m})^2}{4} = \qty{7.85e-5}{m^2} . $$

*The speed.* By @eq:flu-continuity,
$$ v_2 = \frac{A_1 v_1}{A_2} = \frac{\qty{3.14e-4}{m^2} \times \qty{0.50}{m/s}}{\qty{7.85e-5}{m^2}} = \qty{2.0}{m/s} . $$

*The flow rate.* $Q = A_1 v_1 = \qty{3.14e-4}{m^2} \times \qty{0.50}{m/s} = \qty{1.57e-4}{m^3/s}$. A cubic metre is 1000 litres and a minute is 60 seconds, so $Q = 1.57 \times 10^{-4} \times 1000 \times 60$ litres each minute, or \qty{9.42}{L/min}.

Units: $\mathrm{m^2} \times \mathrm{m/s} = \mathrm{m^3/s}$.

Check: in the narrow part, $A_2 v_2 = \qty{7.85e-5}{m^2} \times \qty{2.0}{m/s} = \qty{1.57e-4}{m^3/s}$, the same flow rate. If the pipe kept its width, $d_2 = d_1$ would give $v_2 = v_1$.
:::

::: figure fig:flu-pipe {fig=s15-13-pipe width=0.9 interactive=flu-pipe}
The pipe of @ex:flu-pipe, not to scale. The water moves four times as fast in the narrow part, where the area is a quarter as large. In each open tube on top, the water stands at a height set by the pressure in the pipe below it.
:::

The tubes of @fig:flu-pipe show that the pressure in the narrow part is lower; @sec:flu-bernoulli explains why. In the moving version, you can narrow the pipe and watch the speed and the water in the tubes change.

## The stream from a tap

Open a tap a little, and watch the stream: it is widest at the tap and grows thinner as it falls. The water speeds up as it falls, as any falling body does. By @eq:flu-continuity, faster water fills a smaller area.

Take a stream \qty{1.0}{cm} across that leaves the tap at \qty{0.50}{m/s}. After a fall of $h = \qty{0.10}{m}$, S14's @eq:acc-v2 with the acceleration $g$ gives
$$ v^2 = v_0^2 + 2 g h = (\qty{0.50}{m/s})^2 + 2 \times \const{g} \times \qty{0.10}{m} = \qty{2.21}{m^2/s^2} , $$
so $v = \qty{1.49}{m/s}$. The water moves about three times as fast, so the area is about a third as large: $A/A_0 = v_0/v = 0.34$. The area grows as the square of the width, so the width is $\qty{1.0}{cm} \times \sqrt{0.50/1.49} = \qty{0.58}{cm}$, @fig:flu-tap. The stream narrows fast near the tap, where the water is slow, and more slowly further down.

::: figure fig:flu-tap {fig=s15-13-tap width=0.55}
The stream from a tap, drawn to scale. It leaves the tap 1.0 cm across at 0.50 m/s. After a fall of 10 cm, it moves at 1.49 m/s and is 0.58 cm across.
:::

This answers the question of the opening. The stream narrows because the water speeds up, and the same volume passes each level each second. A jet of water thrown straight up slows down as it rises, so it grows wider.

::: check chk:flu-continuity
1. Water flows at \qty{0.80}{m/s} in a pipe with a cross section of \qty{5.0}{cm^2}. The pipe narrows to \qty{2.0}{cm^2}. Find the speed in the narrow part.
2. Find the volume flow rate of question 1 in m³/s and in litres each minute.
3. A pipe widens to three times its diameter. How does the speed of the water change?
4. A tap fills a bucket of 10 litres in \qty{40}{s}. Find the volume flow rate in m³/s.
5. Why does the stream from a tap grow thinner as it falls?
:::
