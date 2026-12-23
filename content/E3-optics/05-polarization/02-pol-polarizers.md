---
title: Polarizers and Malus's law
---

Hold polarized sunglasses in front of a laptop screen and turn them. At one angle the screen goes dark, but not black, and the dark is often a little blue or violet. An ideal polarizer would make it black. This section describes a real sheet with two numbers and shows what they change.

## Sheets that sort light

A **polarizer** passes the part of $\mathbf{E}$ along one direction, its axis, and stops the part at a right angle to it. E1 showed how a grid of metal wires does this for microwaves, and how a stretched film dyed with iodine does it for light (@sec:emw-plane-waves). Land's film, made in 1938, is still in sunglasses, camera filters and screens [@land1951]. A wire grid with a spacing of about \qty{150}{nm} works for light too. Some projectors use one, because it does not fade in strong light.

For an ideal polarizer, linear light with the irradiance $I_0$ at the angle $\theta$ to the axis gives
$$ I = I_0\cos^2\theta , $$
which is **Malus's law** (@eq:emw-malus). Only the part $E_0\cos\theta$ of the field passes, and the irradiance goes as the square of the field. Unpolarized light loses half of its irradiance, because the mean of $\cos^2\theta$ over all angles is $\tfrac12$. The light behind the sheet is linear along the axis.

## A real sheet

A real sheet absorbs some of the light along its axis and passes some of the light across it. Two numbers describe this. $T_1$ is the fraction of the irradiance that passes for linear light along the axis, and $T_2$ is the fraction for light across it. For an ideal sheet $T_1 = 1$ and $T_2 = 0$.

Linear light at the angle $\theta$ to the axis has the part $\cos^2\theta$ of its irradiance along the axis and $\sin^2\theta$ across it (@sec:pol-states). The sheet passes the fraction $T_1$ of the first part and $T_2$ of the second, so
$$ I = I_0\left(T_1\cos^2\theta + T_2\sin^2\theta\right) . $$ {#eq:pol-malus-real}
The smallest irradiance comes at $\theta = 90^\circ$ and is not zero (@fig:pol-real-malus). The ratio $T_1/T_2$ is the extinction ratio of the sheet. Unpolarized light gives equal shares to the two directions, so a real sheet passes the fraction $(T_1 + T_2)/2$ of it.

A common grey sheet is sold as HN38, because it passes \qty{38}{\%} of unpolarized light [@hecht2017]. So $T_1 \approx 0.76$. Here we assume $T_2 = 0.001$ for green light, which gives the extinction ratio 760. Good sheets reach ratios of some thousands in the green but much less at the ends of the spectrum. The leak in the violet is the colour that you see through crossed sunglasses.

::: figure fig:pol-real-malus {fig=e3-05-real-malus width=0.8}
Malus's law for an ideal sheet and for a real sheet with $T_1 = 0.76$ and $T_2 = 0.001$, @eq:pol-malus-real, for linear light that falls on the sheet. The irradiance behind the sheet as a fraction of $I_0$ is drawn against the angle $\theta$. The inset shows the real curve near $90^\circ$ on a scale 100 times larger: the curve stops at $T_2$ and does not reach zero.
:::

## Two and three sheets

Put two equal real sheets in a row in unpolarized light, the irradiance $I_\mathrm{u}$. Behind the first sheet the light has the irradiance $T_1 I_\mathrm{u}/2$ along the axis and $T_2 I_\mathrm{u}/2$ across it. If the second sheet is parallel to the first, each part passes with its own fraction, and
$$ I_\parallel = \frac{I_\mathrm{u}}{2}\left(T_1^2 + T_2^2\right) . $$
If the second sheet is crossed, the two parts change places, and $I_\perp = I_\mathrm{u}T_1T_2$. With the numbers above, $I_\parallel = 0.289\,I_\mathrm{u}$ and $I_\perp = 0.00076\,I_\mathrm{u}$. The pair has a contrast of 380, half the extinction ratio of one sheet, and this is what the lab of this chapter measures.

::: example ex:pol-three (Three real sheets)
Unpolarized light falls on three sheets (@fig:pol-three-polarizers). The second sheet is at $45^\circ$ to the first, and the third is at $90^\circ$ to the first. What fraction of $I_\mathrm{u}$ passes for ideal sheets, and for HN38 sheets with $T_1 = 0.76$?

*Estimate.* The first and the third sheets are crossed, so without the middle sheet almost nothing passes. With it, each sheet passes about half of the light that falls on it, so roughly $\tfrac18$ passes.

*Solution.* For ideal sheets the first passes $\tfrac12 I_\mathrm{u}$, and the other two each pass $\cos^2 45^\circ = \tfrac12$ of their light, so $I = I_\mathrm{u}/8 = 0.125\,I_\mathrm{u}$. For the real sheets, neglect $T_2$ for now. Each sheet then passes $T_1 = 0.76$ times the ideal amount, so $I = 0.76^3\,I_\mathrm{u}/8 = 0.055\,I_\mathrm{u}$.

*Check.* The answer for the real sheets is less than half of the ideal answer, because three losses of \qty{24}{\%} multiply. The small leak across the axes changes the answer by a few per cent. @exr:pol-real-sheet-matrix finds $0.051\,I_\mathrm{u}$ with the matrices of @sec:pol-jones.
:::

::: figure fig:pol-three-polarizers {fig=e3-05-three-polarizers width=1}
Three polarizers in unpolarized light. (a) The first and the third sheets are crossed, and almost no light passes. (b) A third sheet at $45^\circ$ between them lets light pass again. Short lines on each sheet show its axis, and the arrows show $\mathbf{E}$ behind each sheet. The numbers give the irradiance as a fraction of $I_\mathrm{u}$ for ideal sheets.
:::

## The liquid-crystal screen

Why does a laptop screen send polarized light? Each pixel of a common liquid-crystal display (LCD) is a valve for light between two crossed polarizers (@fig:pol-lcd). Between the polarizers lies a layer of liquid crystal a few micrometres thick. Its long molecules line up along fine grooves in the glass on each side, and the two sets of grooves are at a right angle. So the molecules twist by $90^\circ$ from one side of the layer to the other.

Light that passes the first polarizer is linear along the molecules on that side. As it crosses the layer, its direction of polarization follows the twist and turns by $90^\circ$. So it leaves along the axis of the second polarizer, and the pixel is bright. A voltage of a few volts across the layer turns the molecules along the field, the twist goes, and the second polarizer stops the light. Lower voltages give the shades of grey. Schadt and Helfrich described this twisted nematic cell in 1971 [@schadt1971]. The last element of the pixel is a polarizer, so the light that reaches you is linear.

::: figure fig:pol-lcd {fig=e3-05-lcd width=1}
One pixel of a twisted nematic display, with the light from the back coming up the page. (a) No voltage: the molecules twist by $90^\circ$ across the layer, and the polarization of the light follows them. The light passes the second, crossed polarizer. (b) With a voltage: the molecules turn along the field, the polarization does not turn, and the second polarizer stops the light. The short lines on the polarizers show their axes.
:::

::: check chk:pol-polarizers
1. Linear light of \qty{10}{W/m^2} falls on an ideal polarizer at $60^\circ$ to its axis. What passes?
2. A real sheet has $T_1 = 0.80$ and $T_2 = 0.002$. Find its extinction ratio and the fraction of unpolarized light that it passes.
3. Two of the sheets of question 2 are crossed. What fraction of unpolarized light passes?
4. Why does the light of an LCD pixel leave linear, whatever the voltage on the pixel?
:::
