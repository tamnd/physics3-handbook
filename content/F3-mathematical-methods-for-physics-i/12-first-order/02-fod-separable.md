---
title: Separable equations
---

The cooling law has the temperature on the right and the time on the left, and the two can be pulled apart. Equations of this kind are *separable*, and they are solved by two integrals. This section solves three of them: the cooling of the mug, the decay of radon and the fall of the pressure of the air with height.

## Separation of the variables

An equation is separable if its right side is a product of a function of $t$ and a function of $y$:
$$ \frac{\mathrm{d}y}{\mathrm{d}t} = g(t)\,h(y) . $$
Where $h(y) \ne 0$, divide by $h(y)$ and integrate both sides over $t$. On the left, the substitution @eq:itg-substitution turns $\int y'(t)\,\mathrm{d}t/h(y)$ into an integral over $y$:
$$ \int \frac{\mathrm{d}y}{h(y)} = \int g(t)\,\mathrm{d}t + C . $$ {#eq:fod-separation}
The two integrals give an equation between $y$ and $t$ with one constant, and the initial value fixes it. The division needs a condition: each zero of $h$, a value $y_\ast$ with $h(y_\ast) = 0$, is a constant solution $y = y_\ast$ that the division loses, and it must be added by hand.

## Cooling

For @eq:fod-cooling, $g = -1/\tau$ and $h = T - T_\mathrm{a}$, with the zero $T = T_\mathrm{a}$, the room. Away from it, @eq:fod-separation gives
$$ \int \frac{\mathrm{d}T}{T - T_\mathrm{a}} = -\int \frac{\mathrm{d}t}{\tau} , \qquad \ln\lvert T - T_\mathrm{a} \rvert = -\frac{t}{\tau} + C . $$
Take the exponential of both sides, and fix the constant with $T(0) = T_0$:
$$ T(t) = T_\mathrm{a} + (T_0 - T_\mathrm{a})\,e^{-t/\tau} . $$ {#eq:fod-cooling-solution}
The excess over the room falls by the same factor $e^{-1}$ in each time $\tau$; this approach to a steady value along an exponential is **exponential relaxation**. The formula holds for a cold drink too, with $T_0 < T_\mathrm{a}$, and for $T_0 = T_\mathrm{a}$ it gives the room line, so it covers the constant solution as well. By the uniqueness of @sec:fod-rates it is the only solution with $T(0) = T_0$.

The time constant can be read from the curve in two ways (@fig:fod-time-constant). The tangent at the start, with the slope $-(T_0 - T_\mathrm{a})/\tau$, reaches the room at $t = \tau$: if the mug kept its first rate, it would be at the room after one time constant. The curve itself is at $T_\mathrm{a} + 0.368\,(T_0 - T_\mathrm{a})$ at $t = \tau$, has lost 63.2 percent of its excess, and is at 13.5 percent after $2\tau$, 5.0 percent after $3\tau$ and 0.7 percent after $5\tau$. It never reaches the room by the law, but after $5\tau$ no kitchen thermometer could tell.

::: figure fig:fod-time-constant {fig=f3-12-time-constant width=0.8}
The coffee of @ex:fod-coffee, $T = 20 + 60\,e^{-t/\tau}$ in \unit{°C} with $\tau = \qty{24.66}{min}$, and the room (dashed). The tangent at the start (dashed) reaches the room at $t = \tau$. At $\tau$, $2\tau$ and $3\tau$ (dots) the excess over the room is 36.8, 13.5 and 5.0 percent of the \qty{60}{°C} at the start.
:::

::: example ex:fod-coffee (When is the coffee at 40 degrees?)
The mug of the opening is at \qty{80}{°C} at the start and \qty{60}{°C} after ten minutes, in a room at \qty{20}{°C}. Find its time constant, the time at which it is at \qty{40}{°C}, and its rate of cooling at the start and at \qty{40}{°C}.

*Estimate.* The excess fell from \qty{60}{°C} to \qty{40}{°C}, by the factor $2/3$, in ten minutes. To reach \qty{40}{°C} the excess must fall to \qty{20}{°C}, by the factor $1/3$. Two steps of ten minutes give $(2/3)^2 = 0.44$, three give $0.30$; so the answer is a little less than thirty minutes.

*Time constant.* By @eq:fod-cooling-solution, $40 = 60\,e^{-(\qty{10}{min})/\tau}$, so $\tau = \qty{10}{min}/\ln(60/40) = \qty{10}{min}/0.405465 = \qty{24.663}{min}$.

*Time.* The excess is \qty{20}{°C} when $e^{-t/\tau} = 1/3$, at $t = \tau\ln 3 = \qty{24.663}{min} \times 1.098612 = \qty{27.095}{min}$.

*Rates.* At the start the rate is $-60/\tau = \qty{-2.4328}{°C/min}$; at \qty{40}{°C} it is $-20/\tau = \qty{-0.8109}{°C/min}$, a third of it.

*Check.* Each ten minutes multiply the excess by $2/3$: \qty{46.67}{°C} at twenty minutes and \qty{37.78}{°C} at thirty. The value \qty{40}{°C} lies between them, nearer to thirty minutes, as the time \qty{27.1}{min} says. The answer to the question of @fig:fod-predict is that the coffee is still above \qty{40}{°C} at twenty minutes, and that it never reaches the room. Only ratios of the excess entered, so the time constant did not need the mass or the material of the mug.
:::

## Decay and the half-life

A radioactive sample with $N$ nuclei, each of which decays with the same chance $\lambda\,\mathrm{d}t$ in a short time $\mathrm{d}t$, loses $\lambda N\,\mathrm{d}t$ of them. So $\mathrm{d}N/\mathrm{d}t = -\lambda N$, the cooling law with $T_\mathrm{a} = 0$, and
$$ N(t) = N_0\,e^{-\lambda t} = N_0\,e^{-t/\tau} , \qquad \tau = \frac{1}{\lambda} . $$ {#eq:fod-decay}
The rule holds if the nuclei decay independently and the number is large, so that the random count follows its mean. The time in which half of the nuclei decay is the *half-life* $t_{1/2}$: from $e^{-t_{1/2}/\tau} = 1/2$,
$$ t_{1/2} = \tau\ln 2 = 0.693147\,\tau . $$ {#eq:fod-half-life}
The half-life does not depend on $N_0$ or on the time at which you start the clock: in each half-life, what is left halves (@fig:fod-decay). The activity, the number of decays per second, is $\lambda N$, so it falls in the same way. The time constant $\tau$ is also the mean life of a nucleus, as @ex:itg-mean-life found.

::: figure fig:fod-decay {fig=f3-12-decay width=0.8}
The fraction of radon-222 left after the time $t$, with the half-life \qty{3.8232}{d}. The dotted steps mark one, two, three and four half-lives, where the fraction is $1/2$, $1/4$, $1/8$ and $1/16$. The dot marks the fraction $0.163$ at ten days of @ex:fod-radon.
:::

::: example ex:fod-radon (Radon in a sealed flask)
Radon-222 has the half-life \qty{3.8232}{d} [@chiste2010]. A flask of air from a cellar holds radon with the activity \qty{200}{Bq/m^3} when it is sealed. Find the time constant, the decay constant per second and the activity after ten days.

*Estimate.* Ten days are about two and a half half-lives, and $2^{-2.5} = 0.18$, so about \qty{35}{Bq/m^3} is left.

*Constants.* By @eq:fod-half-life, $\tau = \qty{3.8232}{d}/0.693147 = \qty{5.5157}{d}$, and $\lambda = 1/\tau = \qty{0.18130}{d^{-1}}$. A day has \qty{86400}{s}, so $\lambda = \qty{2.0984e-6}{s^{-1}}$.

*Activity.* After ten days, $e^{-\qty{10}{d}/\tau} = e^{-1.81300} = 0.16316$, so the activity is $\qty{200}{Bq/m^3} \times 0.16316 = \qty{32.63}{Bq/m^3}$.

*Check.* Ten days are $10/3.8232 = 2.6156$ half-lives, and $2^{-2.6156} = 0.16316$, the same. After thirty days the fraction is $0.0043$: a sample of radon must be counted within days, not months.
:::

## The pressure of the air

The air at a height $z$ carries the weight of the air above it. A thin layer of thickness $\mathrm{d}z$ and density $\rho$ weighs $\rho g\,\mathrm{d}z$ per square metre, so the pressure falls across it by that much: $\mathrm{d}p/\mathrm{d}z = -\rho g$. For an ideal gas with the molar mass $M$, $\rho = pM/(RT)$, and
$$ \frac{\mathrm{d}p}{\mathrm{d}z} = -\frac{Mg}{RT}\,p . $$
If the air had one temperature $T$ at all heights, this would be the decay law in the height, with the solution
$$ p(z) = p_0\,e^{-z/H} , $$ {#eq:fod-barometric}
$$ H = \frac{RT}{Mg} . $$ {#eq:fod-scale-height}
The *scale height* $H$ is the height in which the pressure falls by the factor $e$. With $R = \const{R}$, $g = \const{g_n}$, $M = \qty{0.0289644}{kg/mol}$ for dry air and $T = \qty{288.15}{K}$, it is \qty{8.4347}{km}. The isothermal formula needs its conditions: $g$ constant, which holds to 0.6 percent over the first \qty{20}{km}; air of one composition; and, the weak point, one temperature. The real air cools by about \qty{6.5}{K} per kilometre up to \qty{11}{km} (@fig:fod-pressure b).

::: figure fig:fod-pressure {fig=f3-12-pressure width=1}
(a) The pressure of the air against the height in the U.S. Standard Atmosphere (dots), and the isothermal model @eq:fod-barometric at \qty{288.15}{K} with $H = \qty{8.435}{km}$. The dotted level is half the pressure at the ground. (b) The temperature of the standard, which falls by \qty{6.5}{K/km} to \qty{216.65}{K} at \qty{11}{km} and then stays, against the single temperature of the model (dashed).
:::

::: example ex:fod-half-pressure (Where is half the air?)
Find the height at which the pressure is half of $p_0 = \const{atm}$ from the isothermal model at \qty{288.15}{K}, and from the U.S. Standard Atmosphere [@ussa1976], whose data set `ussa1976` gives \qty{54048.3}{Pa} at \qty{5}{km} and \qty{47217.6}{Pa} at \qty{6}{km}.

*Estimate.* Half the pressure needs $z = H\ln 2 \approx 0.7\,H$, near \qty{6}{km}.

*Model.* By @eq:fod-barometric, $e^{-z/H} = 1/2$ at $z = H\ln 2 = \qty{8.4347}{km} \times 0.693147 = \qty{5.846}{km}$.

*Data.* The half pressure is $\qty{50662.5}{Pa}$, between the two rows. Within one kilometre the temperature changes little, so $\ln p$ is close to a straight line in $z$ there. The fraction of the step is $\ln(54048.3/50662.5)/\ln(54048.3/47217.6) = 0.064691/0.135115 = 0.47878$, so the height is \qty{5.479}{km}.

*Compare.* The model is \qty{0.367}{km}, or 6.7 percent, too high. The real air above the ground is colder than \qty{288.15}{K}, so it is denser and its pressure falls faster. Take instead the mean temperature of the layer from the ground to \qty{5.479}{km}, \qty{270.34}{K}: then $H = \qty{7.913}{km}$ and $H\ln 2 = \qty{5.485}{km}$, 0.1 percent above the data.

*Check.* A straight line in $p$ between the two rows, as in @exr:itg-air-half, gives \qty{5.496}{km}; the line in $\ln p$ is closer because the pressure curves. Half the mass of the air lies below about \qty{5.5}{km}.
:::

::: check chk:fod-separable
1. Separate $\mathrm{d}y/\mathrm{d}t = -2ty$ and find the solution with $y(0) = 1$.
2. A body has the time constant \qty{10}{min}. What fraction of its excess over the room is left after thirty minutes?
3. A sample has the half-life \qty{8.0}{d}. Find its time constant, and the fraction left after \qty{24}{d}.
4. Why is the scale height larger in warm air than in cold air?
:::
