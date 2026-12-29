---
title: From forcing to warming
---

Section 4 found the push. A doubling of carbon dioxide cuts the output of the planet by about $\qty{3.7}{W/m^2}$ at first. Now the planet replies. It warms, and a warmer planet sends out more. This section finds how far it must warm to close the gap. It holds the air as it is first, and then adds the changes that the warming brings. Then it asks how fast the warming comes, and compares the answer with the thermometers.

## The Planck response

Chapter 2 found the slope of the output of a black body, $4\sigma T_\mathrm{e}^3 = \qty{3.78}{W/(m^2 K)}$ at $\qty{255.4}{K}$ (@eq:ebl-lambda). It is the first part of the reply.

::: definition def:ghg-planck-response (Planck response)
The **Planck response** $\lambda_\mathrm{P}$ of a planet is the rise of the infrared it sends to space for each kelvin of warming. It is counted with the surface and the whole air warmed by the same amount, and nothing else changed. Its unit is $\mathrm{W/(m^2 K)}$.
:::

In the model of Section 4 the whole profile of @eq:ghg-profile moves to warmer values by the same amount. The emission height stays where it is, and the output is $\sigma T^4$ of the air there. So $\lambda_\mathrm{P} = 4\sigma T_\mathrm{e}^3 = \qty{3.78}{W/(m^2 K)}$. With no other change, a doubling needs the warming
$$ \Delta T = \frac{\Delta F}{\lambda_\mathrm{P}} = \frac{\qty{3.7}{W/m^2}}{\qty{3.78}{W/(m^2 K)}} = \qty{0.98}{K} . $$
This is the warming $\Gamma\Delta z = \qty{6.5}{K/km} \times \qty{0.151}{km} = \qty{0.98}{K}$ that brought the emission height back to $T_\mathrm{e}$ in @der:ghg-lift. Without feedbacks, a doubling warms the Earth by about $\qty{1}{K}$.

The IPCC's report of 2021 finds the Planck response from computations with the real air, its clouds and its spectrum. It gives $\qty{3.22}{W/(m^2 K)}$, with a 90 percent range of 3.0 to 3.4 [@forster2021, p. 978]. Each range of the report holds the true value with a chance of at least 90 percent. The report counts a reply that cools the planet as negative, and so writes $-3.22$. This book keeps the sign of Chapter 2, in which a larger $\lambda$ means a larger output for each kelvin.

The real value is smaller than $\qty{3.78}{W/(m^2 K)}$, and the report gives a rough reason [@forster2021, p. 968]. The surface sends up $\qty{398}{W/m^2}$ of infrared and the top of the air sends $\qty{239}{W/m^2}$ to space [@forster2021, p. 934]. The difference, $G = \qty{159}{W/m^2}$, is the greenhouse effect. Its share of the infrared of the surface is $\tilde g = 159/398 = 0.40$. If the share stays the same as the planet warms, the output is $(1 - \tilde g)\,\sigma T_\mathrm{s}^4$. At $T_\mathrm{s} = \qty{288}{K}$, $4\sigma T_\mathrm{s}^3 = 4 \times \const{sigma} \times (\qty{288}{K})^3 = \qty{5.42}{W/(m^2 K)}$, and the slope of the output is
$$ \lambda_\mathrm{P} \approx (1 - \tilde g)\,4\sigma T_\mathrm{s}^3 = 0.60 \times \qty{5.42}{W/(m^2 K)} = \qty{3.25}{W/(m^2 K)} , $$
which the report rounds to 3.3. A warmer surface sends out more, but the air takes in part of it, so less of the extra reaches space. With $\lambda_\mathrm{P} = \qty{3.22}{W/(m^2 K)}$ and the ERF of $\qty{3.93}{W/m^2}$ of Section 4, a doubling with no feedbacks warms the Earth by $3.93/3.22 = \qty{1.22}{K}$.

## Feedbacks

As the planet warms, its air, ice and clouds do not stay the same. Each change alters the infrared that leaves or the sunlight that is absorbed. A **feedback** is such a change, caused by the warming, that changes the net flow out for each kelvin. A positive feedback adds to the warming.

::: definition def:ghg-climate-feedback-parameter (Climate feedback parameter)
The **climate feedback parameter** $\lambda_\mathrm{c}$ is the rise of the net flow of energy out of a planet for each kelvin its surface warms. The net flow out is the infrared out less the sunlight absorbed. It counts the Planck response and all the feedbacks. Each positive feedback makes it smaller than $\lambda_\mathrm{P}$.
:::

The $\lambda_\mathrm{c} = 4\sigma T_\mathrm{e}^3$ of Chapter 2 was only the Planck response of a black body. The report of 2021 gives four feedbacks [@forster2021, p. 978]. @fig:ghg-feedbacks shows them with their ranges.

*Water vapour and the lapse rate.* Warm air can hold more water vapour. By the law of Magnus (B1, @eq:wth-magnus), the pressure of saturated vapour near $\qty{15}{°C}$ rises by $17.625 \times 243.04/(258.04)^2 = 0.064$, that is 6.4 percent, for each kelvin. The relative humidity of the air changes little as it warms, so the water vapour grows almost as fast. Water vapour takes in infrared over most of the spectrum, so its bands send out from higher, colder air. This is a strong positive feedback. In the tropics the upper air warms more than the ground, as rising moist air gives up heat when its vapour condenses. The warmer upper air sends out more, which takes back part of the feedback of water vapour. The two are tied, and the report gives them together: $\qty{1.30}{W/(m^2 K)}$, with a 90 percent range of 1.1 to 1.5.

*Ice and snow.* As the planet warms, snow and sea ice shrink. The darker ground and sea below take in more sunlight. The report gives $\qty{0.35}{W/(m^2 K)}$, with a 90 percent range of 0.10 to 0.60.

*Clouds.* Clouds reflect sunlight and send out infrared from their cold tops, and both change as the planet warms. As the surface warms, high clouds rise, and their tops keep nearly the same temperature. So they send out hardly more infrared while the ground below them warms, and that is a positive feedback [@forster2021, p. 972]. Low clouds over the warm oceans thin out. The report gives $\qty{0.42}{W/(m^2 K)}$, with a 90 percent range of $-0.10$ to 0.94. It is the least certain of the feedbacks.

*Plants and chemistry.* Changes of the plants, the dust and the gases other than carbon dioxide add $\qty{-0.01}{W/(m^2 K)}$, with a 90 percent range of $-0.27$ to 0.25.

Each positive feedback is taken from the Planck response:
$$ \lambda_\mathrm{c} = \lambda_\mathrm{P} - \sum_i f_i = (3.22 - 1.30 - 0.35 - 0.42 + 0.01)\ \mathrm{W/(m^2 K)} = \qty{1.16}{W/(m^2 K)} , $$ {#eq:ghg-feedback-sum}
where $f_i$ are the feedbacks. The report gives this sum, with a 90 percent range of 0.51 to 1.81 [@forster2021, p. 978]. The feedbacks take away almost two thirds of the Planck response.

::: figure fig:ghg-feedbacks {fig=b2-03-feedbacks width=1}
The parts of the climate feedback parameter from the report of 2021, in the sign of this book [@forster2021]. A bar to the right makes the planet send out more for each kelvin of warming, and so cools it. A bar to the left is a positive feedback. The thin lines are the 90 percent ranges. The last bar is the sum, $\lambda_\mathrm{c}$. Look at how the bar of the clouds has the widest range.
:::

## The equilibrium warming

Let a forcing $\Delta F$ stay in place. The planet warms until its extra output, $\lambda_\mathrm{c}\Delta T$, matches the forcing. Then the net flow is back to zero, and
$$ \Delta T_\infty = \frac{\Delta F}{\lambda_\mathrm{c}} . $$ {#eq:ghg-equilibrium}
This holds if $\lambda_\mathrm{c}$ stays the same over the whole warming, so that the output grows in a straight line with $\Delta T$.

::: definition def:ghg-equilibrium-climate-sensitivity (Equilibrium climate sensitivity)
The **equilibrium climate sensitivity** (ECS) is the warming of the mean surface after a doubling of carbon dioxide, once the Earth is back in balance. By @eq:ghg-equilibrium it is the forcing of a doubling divided by $\lambda_\mathrm{c}$ [@forster2021, p. 933].
:::

With the ERF of a doubling and the sum of the feedbacks, the ECS is $\qty{3.93}{W/m^2}/\qty{1.16}{W/(m^2 K)} = \qty{3.39}{K}$. The feedbacks make the warming almost three times the $\qty{1.22}{K}$ of the Planck response by itself. A small change of $\lambda_\mathrm{c}$ near 1 gives a large change of the warming, since $\Delta T_\infty$ grows as $1/\lambda_\mathrm{c}$. This is why the range of the clouds matters so much (@exr:ghg-clouds).

The report does not rest only on this sum. From the forcing and the feedbacks it finds a median of $\qty{3.4}{K}$, likely between $\qty{2.5}{K}$ and $\qty{5.1}{K}$ [@forster2021, p. 994]. It then joins this with the warming measured since 1850, the climates of the distant past, and tests of the climate models against the present. The best estimate of all the lines together is $\qty{3}{K}$. The ECS is likely between $\qty{2.5}{K}$ and $\qty{4}{K}$, and between $\qty{2}{K}$ and $\qty{5}{K}$ with a chance of 90 percent [@forster2021, p. 926].

## How fast the planet warms

Chapter 2 gave the warming of a mixed layer of ocean with the climate heat capacity $c_\mathrm{a}$ (@eq:ebl-warming). With the feedbacks, the gap between the forcing and the extra output drives the warming:
$$ c_\mathrm{a}\,\frac{\mathrm{d}\Delta T}{\mathrm{d}t} = \Delta F - \lambda_\mathrm{c}\,\Delta T . $$ {#eq:ghg-response}
For a step of $\Delta F$, the solution is @eq:ebl-relax with $\tau = c_\mathrm{a}/\lambda_\mathrm{c}$ (math3:N4). The real forcing is not a step. It grows year by year, and a volcano can cut it for a year or two. Then take short steps of time $\Delta t$, and at each step add $(\Delta F - \lambda_\mathrm{c}\Delta T)\,\Delta t/c_\mathrm{a}$ to $\Delta T$.

::: example ex:ghg-slower (A slower planet)
A mixed layer of $\qty{70}{m}$ has $c_\mathrm{a} = \qty{2.93e8}{J/(m^2 K)}$ (@eq:ebl-ca). Carbon dioxide doubles at once, with the ERF of $\qty{3.93}{W/m^2}$, and $\lambda_\mathrm{c} = \qty{1.16}{W/(m^2 K)}$. Find the relaxation time and the warming after 10 years.

*Estimate.* $\lambda_\mathrm{c}$ is about a third of the $\qty{3.78}{W/(m^2 K)}$ of Chapter 2, so $\tau$ is about three times the $\qty{2.46}{yr}$ found there, near $\qty{7}{yr}$.

*Solution.* The relaxation time is
$$ \tau = \frac{c_\mathrm{a}}{\lambda_\mathrm{c}} = \frac{\qty{2.93e8}{J/(m^2 K)}}{\qty{1.16}{W/(m^2 K)}} = \qty{2.53e8}{s} = \qty{8.0}{yr} . $$
The end is the ECS, $\Delta T_\infty = \qty{3.39}{K}$. After 10 years, by @eq:ebl-relax,
$$ \Delta T = \qty{3.39}{K} \times \left(1 - e^{-10/8.0}\right) = \qty{3.39}{K} \times 0.713 = \qty{2.42}{K} . $$

*Check.* The first rate of warming, $\Delta F/c_\mathrm{a}$, does not depend on $\lambda_\mathrm{c}$. It is $\qty{3.93}{W/m^2}/\qty{2.93e8}{J/(m^2 K)} = \qty{1.34e-8}{K/s}$, or $\qty{0.423}{K}$ a year. Ten years at this rate would give $\qty{4.23}{K}$, more than the end, so the curve must bend well before then.
:::

The feedbacks make the warming larger and slower together. Both come from the same smaller $\lambda_\mathrm{c}$.

## The warming measured

NASA's Goddard Institute for Space Studies joins the thermometers of weather stations on land with the temperature of the sea surface, from ships and buoys. The result, GISTEMP, is the mean temperature of the surface of the globe each month since 1880 [@gistemp2026; @lenssen2024]. @fig:ghg-gistemp shows its yearly means, counted from the mean of 1880 to 1900. The mean of 2010 to 2019 was $\qty{1.03}{K}$ above it, and the single year 2019 $\qty{1.20}{K}$. The warmest year of the record up to 2025 was 2024, at $\qty{1.50}{K}$. The uncertainty of a yearly mean, as a 95 percent range, was $\qty{0.11}{K}$ in 1880 and $\qty{0.04}{K}$ in 2019 [@lenssen2024].

The data of the report of 2021 give the total forcing of each year, natural and human [@smith2021]. Over 2010 to 2019 its mean was $\qty{2.42}{W/m^2}$ above the mean of 1880 to 1900. In balance, by @eq:ghg-equilibrium, this forcing would give $\qty{2.42}{W/m^2}/\qty{1.16}{W/(m^2 K)} = \qty{2.09}{K}$. The planet had warmed by $\qty{1.03}{K}$, half of that. The present warming and the equilibrium warming are not the same thing.

The gap shows in the flow of energy. At $\qty{1.03}{K}$ the planet sends out $\qty{1.16}{W/(m^2 K)} \times \qty{1.03}{K} = \qty{1.19}{W/m^2}$ more than in 1880 to 1900. So $\qty{2.42}{W/m^2} - \qty{1.19}{W/m^2} = \qty{1.23}{W/m^2}$ should still flow in. Chapter 2 found $\qty{1.05}{W/m^2}$ from CERES over 2001 to 2022, and $\qty{1.33}{W/m^2}$ over 2012 to 2022 (@sec:ebl-imbalance). From the heat stored, the report of 2021 gives $\qty{0.79}{W/m^2}$ for 2006 to 2018, with 91 percent of it in the ocean [@forster2021, p. 925]. The rough sum lands close to the measured gap of about $\qty{1}{W/m^2}$. The ocean is still taking up heat, and the warming is not yet complete.

::: figure fig:ghg-gistemp {fig=b2-03-gistemp width=1}
The yearly mean temperature of the surface of the globe from GISTEMP, 1880 to 2025, counted from the mean of 1880 to 1900 [@gistemp2026]. The grey band is the 95 percent range of each year up to 2020 [@lenssen2024]. The lines are the model of @eq:ghg-response with a mixed layer of $\qty{70}{m}$, driven by the forcings of the report of 2021 [@smith2021]. The dashed line has only $\lambda_\mathrm{c} = \qty{1.16}{W/(m^2 K)}$. The solid line adds the uptake of the deep ocean, $\kappa_\mathrm{o} = \qty{0.84}{W/(m^2 K)}$. Look at how the dashed line runs too warm after 2000, and how both lines dip after the eruption of Pinatubo in 1991.
:::

Step @eq:ghg-response from 1750 with the forcing of each year and the mixed layer of $\qty{70}{m}$. With $\lambda_\mathrm{c} = \qty{1.16}{W/(m^2 K)}$ the model gives $\qty{1.69}{K}$ for 2010 to 2019, too warm (@fig:ghg-gistemp). It leaves out the deep ocean. Below the mixed layer lies cold water that takes up heat over centuries. While it is still cold, it draws heat from the mixed layer at a rate close to $\kappa_\mathrm{o}\Delta T$. The report writes $\kappa$ for it, the heat uptake efficiency of the ocean times an efficacy, and gives $\kappa_\mathrm{o} = \qty{0.84}{W/(m^2 K)}$, with a standard deviation of $\qty{0.38}{W/(m^2 K)}$ [@forster2021, p. 995]. In the model the deep ocean then acts like a larger $\lambda$:
$$ c_\mathrm{a}\,\frac{\mathrm{d}\Delta T}{\mathrm{d}t} = \Delta F - (\lambda_\mathrm{c} + \kappa_\mathrm{o})\,\Delta T . $$ {#eq:ghg-deep-ocean}
With $\lambda_\mathrm{c} + \kappa_\mathrm{o} = \qty{2.00}{W/(m^2 K)}$ the model gives $\qty{1.08}{K}$ for 2010 to 2019, close to the $\qty{1.03}{K}$ measured. This holds only while the deep ocean has hardly warmed, for decades to a century. Over many centuries it warms too, $\kappa_\mathrm{o}\Delta T$ falls away, and the planet moves on towards the equilibrium of @eq:ghg-equilibrium.

If carbon dioxide grows by 1 percent a year, it doubles in 70 years. The warming at that moment is the **transient climate response** (TCR) [@forster2021, p. 933]. The report estimates it with the simple form $\Delta F/(\lambda_\mathrm{c} + \kappa_\mathrm{o})$ of @eq:ghg-deep-ocean [@forster2021, p. 994], which gives $\qty{3.93}{W/m^2}/\qty{2.00}{W/(m^2 K)} = \qty{1.97}{K}$. Its best estimate from all the lines of evidence is $\qty{1.8}{K}$, likely between $\qty{1.4}{K}$ and $\qty{2.2}{K}$ [@forster2021, p. 927]. The warming that we feel now is set by $\lambda_\mathrm{c} + \kappa_\mathrm{o}$. The warming that the planet will reach is set by $\lambda_\mathrm{c}$ only.

::: check chk:ghg-warming
1. A forcing of $\qty{2.0}{W/m^2}$ stays in place on a planet with $\lambda_\mathrm{c} = \qty{1.0}{W/(m^2 K)}$. What is the equilibrium warming?
2. Does the feedback of water vapour make $\lambda_\mathrm{c}$ larger or smaller than the Planck response?
3. Why was the warming of 2010 to 2019 smaller than the equilibrium warming of the forcing of those years?
4. If $\lambda_\mathrm{c}$ fell from 1.16 to $\qty{1.00}{W/(m^2 K)}$, by what share would the ECS grow?
:::
