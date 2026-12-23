---
title: "Lab: heat in a rod"
---

The rod of the opening gave its diffusivity through the slope of four parallel lines (@sec:sep-ends). That rod had perfect foam. A real one loses heat through its foam, so its top settles below \qty{70}{°C} and its gaps fall faster than the handbook predicts. Can one run of twenty minutes give both the diffusivity and the loss? The modes say yes, because the loss adds the same rate to every mode and bends the steady line.

## The model with a loss

The foam lets through a heat flow that grows with the excess of the rod over the room, $T - T_\mathrm{a}$. Per unit of heat capacity this adds a term $-\beta\,(T - T_\mathrm{a})$ to the heat equation, where $\beta$ is a rate in $\unit{s^{-1}}$. Measure the temperature from the room, $u = T - T_\mathrm{a}$, so that
$$ \frac{\partial u}{\partial t} = D\,\frac{\partial^2 u}{\partial x^2} - \beta u , \qquad u(0, t) = U , \qquad \frac{\partial u}{\partial x}(L, t) = 0 , $$
with $U = T_\mathrm{w} - T_\mathrm{a}$ for the water at $x = 0$ and the insulated top at $x = L$.

The steady part solves $Du'' = \beta u$, so it is a sum of $e^{mx}$ and $e^{-mx}$ with $m = \sqrt{\beta/D}$. The flat top picks the combination that is level at $x = L$:
$$ u_\mathrm{s}(x) = U\,\frac{\cosh\bigl(m(L - x)\bigr)}{\cosh mL} . $$ {#eq:sep-lab-steady}
The rest, $u - u_\mathrm{s}$, is zero at the water and level at the top, as in @eq:sep-quarter. Its modes are the same quarter waves $\sin\kappa_n x$. Separation gives each one the rate $D\kappa_n^2 + \beta$, so the loss adds $\beta$ to every rate. Once the higher modes have gone, each sensor follows
$$ T_i(t) = S_i - A_i\,e^{-\lambda t} , \qquad \lambda = D\kappa_1^2 + \beta = D\bigl(\kappa_1^2 + m^2\bigr) , $$ {#eq:sep-lab-rate}
with $\kappa_1 = \pi/(2L)$. The run then gives two numbers. The common rate $\lambda$ comes from the late readings, and $m$ from the shape of the four steady values $S_i$. Together they give $D = \lambda/(\kappa_1^2 + m^2)$ and $\beta = m^2 D$. Without the loss, the rate by itself would give $D = \lambda/\kappa_1^2$, which is too large.

## The lab

::: lab lab:sep-heated-rod (The diffusivity of aluminium from a heated rod) {kind=home kit=maker}
*Goal.* Stand one end of an aluminium rod in hot water, and log four sensors along it every second for twenty minutes. Fit the rate and the steady profile of @eq:sep-lab-rate and @eq:sep-lab-steady, and find the diffusivity $D$ and the loss rate $\beta$. Compare $D$ with the handbook value $\qty{9.79e-5}{m^2/s}$ of @ex:sep-aluminium.

*Kit.* An Arduino Uno or a similar board, with its cable and a computer. Four DS18B20 sensors in the small TO-92 case and a resistor of \qty{4.7}{k\Omega}. An aluminium rod about \qty{10}{mm} across and \qty{35}{cm} long. Foam pipe insulation that fits the rod, tape and a little thermal paste. A pan of water on a hob, or a large mug topped up from a kettle, and a kitchen thermometer.

*Set-up.* The four sensors share one data wire, the 1-Wire bus of the board, with the resistor pulling it up to \qty{5}{V} (@fig:sep-lab-setup). Each sensor has its own serial number, so the sketch can start all four at once and then read them in turn. At 12 bits a conversion takes up to \qty{750}{ms}, and the reading comes in steps of \qty{0.0625}{°C} [@maxim2019ds18b20]. Mark the water line on the rod \qty{30}{cm} below its top. Tape the sensors at \qty{7.5}{cm}, \qty{15}{cm}, \qty{22.5}{cm} and \qty{30}{cm} above the mark, with paste under each. Wrap the rod in the foam from the mark up, over the sensors and the top end.

*Steps.*

1. Before you start, write down your prediction. With perfect foam the gaps fall by $e$ in $\tau_1 = \qty{372.58}{s}$ (@sec:sep-ends). Will a real rod be faster or slower, and will its top reach \qty{70}{°C}?
2. Heat the water to \qty{70}{°C} and check it with the thermometer. Start the log with the rod in the air for one minute. These readings give the offsets of the sensors.
3. At $t = 0$ stand the rod in the water up to the mark. Keep the water within \qty{1}{K} of \qty{70}{°C}, and log the four sensors every second for \qty{20}{min}.
4. Average each sensor over the minute in the air. Take the mean of the four as the room $T_\mathrm{a}$, and subtract from each sensor its own excess over that mean.
5. For $t \ge \qty{300}{s}$, fit $S_i - A_i e^{-\lambda t}$ to the four sensors at once, with their own $S_i$ and $A_i$ and one common $\lambda$. A spreadsheet solver or a few lines of Python will do it.
6. Fit @eq:sep-lab-steady to the four values $S_i - T_\mathrm{a}$, for $U$ and $m$. Check that $T_\mathrm{a} + U$ is near the temperature of the water.
7. Compute $D = \lambda/(\kappa_1^2 + m^2)$ and $\beta = m^2 D$, and compare $D$ with the handbook value. Compute also $\lambda/\kappa_1^2$, the diffusivity that ignores the loss.

::: safety
Water at \qty{70}{°C} scalds the skin within seconds. Stand the pan firmly on the hob with its handle turned in, and hold the rod by the foam. Keep the board, its cable and the computer away from the water, and dry the rod before it goes near them. The metal end stays hot for some minutes after it leaves the water.
:::
:::

::: figure fig:sep-lab-setup {fig=f4-07-lab-setup width=1}
The wiring of the lab. The four sensors share the ground, the supply of \qty{5}{V} and one data wire to pin 2 of the board. A resistor of \qty{4.7}{k\Omega} pulls the data wire up to \qty{5}{V}. The sensors sit on the rod of @fig:sep-opening at the four heights shown.
:::

## Results

This page has no measured data set. The readings below come from the model of the previous part with $D = \qty{9.79e-5}{m^2/s}$, $\beta = \qty{9.0e-4}{s^{-1}}$, the room at \qty{20}{°C} and the water at \qty{70}{°C}. Each sensor has its own offset of a few tenths of a kelvin, a lag of \qty{3}{s} and a noise of \qty{0.03}{K}. It reads in steps of \qty{0.0625}{°C}. A real run gives its own numbers, and the next section says where they can differ.

In the air the four sensors read on average \qty{20.195}{°C}, \qty{19.690}{°C}, \qty{20.115}{°C} and \qty{19.745}{°C}, from the lowest to the top. The room is their mean, $T_\mathrm{a} = \qty{19.936}{°C}$, and each sensor is corrected by its difference from it. Every two minutes the corrected readings are these:

| $t$ (s) | \qty{7.5}{cm} | \qty{15}{cm} | \qty{22.5}{cm} | \qty{30}{cm} |
| --- | --- | --- | --- | --- |
| 0 | 19.93 | 19.93 | 19.95 | 19.94 |
| 120 | 49.93 | 35.31 | 27.01 | 24.38 |
| 240 | 55.12 | 43.75 | 36.70 | 34.32 |
| 360 | 57.80 | 48.87 | 43.26 | 41.38 |
| 480 | 59.55 | 52.12 | 47.63 | 45.94 |
| 600 | 60.87 | 54.25 | 50.32 | 49.00 |
| 720 | 61.55 | 55.75 | 52.13 | 51.00 |
| 840 | 62.12 | 56.56 | 53.26 | 52.19 |
| 960 | 62.37 | 57.18 | 54.07 | 53.07 |
| 1080 | 62.55 | 57.50 | 54.57 | 53.57 |
| 1200 | 62.74 | 57.81 | 54.88 | 53.94 |

The fit of step 5 uses 3604 readings and gives $\lambda = \qty{3.5864e-3}{s^{-1}}$ to within \qty{0.0019e-3}{s^{-1}}, so the gaps fall by $e$ in \qty{278.83}{s}. The readings scatter about the fit by \qty{0.035}{K}, the noise and the steps together. The steady values are $S_i = \qty{62.959}{°C}$, \qty{58.227}{°C}, \qty{55.487}{°C} and \qty{54.589}{°C}, each to \qty{0.003}{K}. The top settles more than \qty{15}{K} below the water (@fig:sep-lab-readings).

::: figure fig:sep-lab-readings {fig=f4-07-lab-readings width=1}
The run of the lab, from the model with a loss, not from a measurement. (a) The four corrected readings every \qty{30}{s} (dots) and the fit of step 5 for $t \ge \qty{300}{s}$, with the top sensor in accent. The thin line at \qty{70}{°C} is the water. (b) The gaps $S_i - T_i$ on a log scale. After \qty{300}{s} they are four parallel lines with the slope $-\lambda$, steeper than the slope $-1/\tau_1$ of perfect foam (dashed).
:::

Step 6 fits the cosh of @eq:sep-lab-steady to the four steady values. It gives $U = \qty{49.984(4)}{K}$ and $m = \qty{3.0303(6)}{m^{-1}}$, with $\chi^2 = 1.52$ for two degrees of freedom (@fig:sep-lab-steady). Then $T_\mathrm{a} + U = \qty{69.92}{°C}$, the water to within the offsets. With $\kappa_1 = \pi/(\qty{0.60}{m}) = \qty{5.2360}{m^{-1}}$, step 7 gives
$$ D = \frac{\lambda}{\kappa_1^2 + m^2} = \frac{\qty{3.5864e-3}{s^{-1}}}{\qty{27.416}{m^{-2}} + \qty{9.183}{m^{-2}}} = \qty{9.799e-5}{m^2/s} , \qquad \beta = m^2 D = \qty{9.00e-4}{s^{-1}} . $$
The fit returns the handbook value to \qty{0.1}{\%}, with a statistical uncertainty of \qty{0.005e-5}{m^2/s}. The rate by itself gives $\lambda/\kappa_1^2 = \qty{1.308e-4}{m^2/s}$, which is \qty{34}{\%} too large.

::: figure fig:sep-lab-steady {fig=f4-07-lab-steady width=0.8}
The steady excess $S_i - T_\mathrm{a}$ of the four sensors (dots) against their height, with the fitted cosh of @eq:sep-lab-steady (accent). With perfect foam the whole rod would settle at the water, \qty{50}{K} above the room (dashed). The loss bends the profile down by $1/\cosh mL = 0.693$ at the top.
:::

## What the lab shows

The loss is not a small correction. With $\beta = \qty{9.0e-4}{s^{-1}}$ it adds a third to the rate of the first mode, and it holds the top \qty{15}{K} below the water. A rod of \qty{10}{mm} has a heat capacity of $\rho c_p A = \qty{190}{J/(m.K)}$ per metre. So the foam passes $\beta\rho c_p A = \qty{0.171}{W/(m.K)}$, a heat flow per metre of rod and per kelvin of excess. A sleeve \qty{2}{cm} thick with a conductivity of \qty{0.035}{W/(m.K)} passes $2\pi \times \qty{0.035}{W/(m.K)}/\ln 5 = \qty{0.137}{W/(m.K)}$, about as much. The two fits keep the loss apart from the diffusion. The bend of the steady line gives the ratio $\beta/D$, and the common rate then gives $D$ itself.

The statistics are the smallest error. The marks on the rod matter more. $D$ goes as $L^{1.5}$ near these values, so a water line \qty{5}{mm} off moves $D$ by about \qty{2.5}{\%}. The diffusivity of an alloy may differ from that of pure aluminium by \qty{10}{\%} or more, as the notes of this chapter say. The offsets of up to \qty{0.5}{°C} [@maxim2019ds18b20] cancel in step 4, since the room enters only as a common level. The lag of a few seconds delays each curve without changing its slope, so it moves the $A_i$ by about \qty{1}{\%} and leaves $\lambda$ as it is. Water that drifts by \qty{1}{K} moves the late readings by up to \qty{1}{K}, much more than the noise, so a steady bath matters most.

Why fit only after \qty{300}{s}? By then the second mode, with the rate $D\kappa_2^2 + \beta = \qty{0.0251}{s^{-1}}$, has fallen by the factor $e^{-7.5}$, below \qty{0.1}{\%}. Earlier readings would mix two rates into one. The fit uses the separation of the chapter twice, once in time through the rates and once in space through the steady shape.

::: check chk:sep-rod-lab
1. The fit gives $\lambda = \qty{3.0e-3}{s^{-1}}$ and $m = \qty{2.0}{m^{-1}}$ on a rod \qty{30}{cm} long. Find $D$ and $\beta$.
2. Why does an offset that is the same for all four sensors not change $D$?
3. A run with perfect foam gives a top that settles at \qty{70}{°C}. What value of $m$ does the fit of step 6 return?
:::
