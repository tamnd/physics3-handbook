---
title: The inside of the Earth
---

No borehole has gone deeper than about \qty{12}{km} straight down, 0.2 percent of the way to the centre. Yet the density at the centre is known to a few percent. It comes from the travel times of seismic waves through the Earth. Two more numbers hold it in place: the mass of the Earth and its moment of inertia. You can check both with the integrals of this chapter. We compute them from the standard model of the inside of the Earth. Then we ask what the moment of inertia by itself says about the core.

## Mass and moment of inertia from a profile

The Earth is close to a ball whose density depends only on the distance from the centre. Such a body is described by its **density profile**: the density $\rho(r)$ as a function of the distance $r$ from the centre, for a body built of spherical shells, each of one density. The profile turns a triple integral into one integral. The shell between $r$ and $r + \mathrm{d}r$ has the volume $4\pi r^2\,\mathrm{d}r$ of @eq:mul-shell-element and the mass $\mathrm{d}m = 4\pi r^2\rho(r)\,\mathrm{d}r$. The sum of all the shells is the mass, in kilograms,
$$ M = \int_0^R 4\pi r^2 \rho(r)\,\mathrm{d}r . $$ {#eq:mul-profile-mass}
By the check of @ex:mul-ball-inertia, each thin shell adds $\tfrac23 r^2\,\mathrm{d}m$ to the moment of inertia about an axis through the centre. In $\unit{kg m^2}$, the sum is
$$ I = \frac{8\pi}{3} \int_0^R r^4 \rho(r)\,\mathrm{d}r . $$ {#eq:mul-profile-inertia}
The two integrals weigh the same profile differently. The mass weighs each depth with $r^2$, and the moment of inertia with $r^4$. When the mass lies near the centre, $I$ is small for its $M$. So the factor $\beta = I/(MR^2)$ of @eq:mul-inertia-factor measures how much the mass is packed towards the centre. A uniform ball has $\beta = \tfrac25$, and a ball with more mass near the centre has less.

## The Preliminary Reference Earth Model

In 1981 Adam Dziewonski and Don Anderson fitted one profile to three kinds of data [@dziewonski1981]. These were the travel times of seismic waves from thousands of earthquakes, the frequencies at which the whole Earth rings after a large one, and the mass and the moment of inertia of the Earth. Their Preliminary Reference Earth Model, PREM, is still the standard. It divides the Earth into shells with sharp boundaries, where the waves reflect. In each shell the density is a polynomial of degree at most three in $r/R$, with $R = \qty{6371}{km}$. The data set `prem` holds the coefficients, typed from Table 1 of the paper, and a table of the density every \qty{10}{km}. @fig:mul-prem-density shows the profile, and the table groups its thirteen shells into the main layers.

| Layer | $r$ (km) | $\rho$ at the bottom ($\unit{kg/m^3}$) | $\rho$ at the top ($\unit{kg/m^3}$) | share of $M$ | share of $I$ |
| --- | --- | --- | --- | --- | --- |
| inner core | 0 to 1221.5 | 13088.5 | 12763.6 | 1.6 % | 0.1 % |
| outer core | 1221.5 to 3480 | 12166.3 | 9903.4 | 30.8 % | 11.3 % |
| lower mantle | 3480 to 5701 | 5566.5 | 4380.7 | 49.2 % | 55.5 % |
| transition zone | 5701 to 6151 | 3992.1 | 3435.8 | 12.4 % | 21.6 % |
| upper mantle | 6151 to 6346.6 | 3359.5 | 3380.7 | 5.4 % | 10.5 % |
| crust and ocean | 6346.6 to 6371 | 2900 | 1020 | 0.5 % | 1.0 % |

::: figure fig:mul-prem-density {fig=f3-04-prem-density width=1}
The density of the Earth against the distance from the centre in PREM [@dziewonski1981], from \qty{13088.5}{kg/m^3} at the centre to \qty{1020}{kg/m^3} in the ocean. The inner and outer core, the lower mantle, the transition zone, the upper mantle and the crust are shaded in greys. The largest jump is at the boundary of the core, $r = \qty{3480}{km}$, from \qty{9903}{kg/m^3} to \qty{5566}{kg/m^3} (accent). The dashed line is the mean density of PREM, \qty{5514}{kg/m^3}.
:::

::: example ex:mul-earth-mass (The mass of the Earth from PREM)
Compute the mass of the inner core of PREM, where the density is $\rho_\mathrm{c} - \rho_2 (r/R)^2$ with $\rho_\mathrm{c} = \qty{13088.5}{kg/m^3}$ and $\rho_2 = \qty{8838.1}{kg/m^3}$, out to $r_\mathrm{ic} = \qty{1221.5}{km}$, with $R = \qty{6371}{km}$. Then compare the mass of the whole model with the mass from the pull of the Earth.

*Inner core.* By @eq:mul-profile-mass, with $r = R\xi$,
$$ m_\mathrm{ic} = 4\pi R^3 \int_0^{r_\mathrm{ic}/R} \left(\rho_\mathrm{c} - \rho_2\xi^2\right)\xi^2\,\mathrm{d}\xi = 4\pi R^3 \left( \frac{\rho_\mathrm{c}}{3}\left(\frac{r_\mathrm{ic}}{R}\right)^3 - \frac{\rho_2}{5}\left(\frac{r_\mathrm{ic}}{R}\right)^5 \right) = \qty{9.843e22}{kg} . $$

*The whole Earth.* Each shell is a polynomial, and each term $\xi^k$ of it integrates to $\xi^{k+3}/(k+3)$ in the same way. The script of the data set `prem` adds the thirteen shells and gives $M = \qty{5.9732e24}{kg}$ for the mass and $I = \qty{8.0202e37}{kg m^2}$ for the moment of inertia. The inner core, with 0.7 percent of the volume, has 1.6 percent of the mass, and @fig:mul-prem-mass shows how the mass and the moment of inertia build up from the centre.

*Compare.* The orbits of satellites give the product of $G$ and the mass of the Earth to nine digits, and $\const{GM_E}/\const{G} = \qty{5.9722e24}{kg}$. The weight at the surface gives a rougher value: $g R^2/\const{G} = \qty{5.966e24}{kg}$.

*Check.* PREM and the satellites agree to 0.02 percent. The value from $g$ is 0.1 percent low, because $g = \const{g}$ is rounded and includes the effect of the rotation of the Earth. On the ground $g$ changes from \qty{9.780}{m/s^2} at the equator to \qty{9.832}{m/s^2} at the poles. All three agree on the mass to the third digit, which is what the mean density of @ex:mul-ball-volume used.
:::

This agreement is not an independent test of PREM. Its authors fitted the model to the mass and the moment of inertia, together with the seismic data. It does show that one profile can carry the seismic travel times, the mass and the moment of inertia at once. It also tests our integrals: 13 polynomials, integrated shell by shell, give back a number measured by satellites.

::: figure fig:mul-prem-mass {fig=f3-04-prem-mass width=1}
(a) The mass inside the radius $r$, as a fraction of $M$, from PREM (solid) and for a uniform ball (dashed, $(r/R)^3$). At the boundary of the core, $r = 0.546\,R$, PREM has 32.5 percent of the mass inside and the uniform ball 16.3 percent (accent marks). (b) The integrands of @eq:mul-profile-mass and @eq:mul-profile-inertia, $4\pi r^2\rho$ and $\tfrac{8\pi}{3} r^4\rho$, each divided by its integral, against $r/R$. The core gives 32 percent of the mass but only 11 percent of the moment of inertia (grey).
:::

## The factor 0.3307

The moment of inertia of PREM is $I = \qty{8.0202e37}{kg m^2}$, and its factor is $I/(MR^2) = 0.3308$. A uniform Earth would have 0.4. The moment of inertia of the real Earth is measured in two steps, without any model of its inside. The first step uses the orbits of satellites, which show how flattened the mass of the Earth is. Take the moments of inertia about the polar axis and about an axis in the equator. Their difference, divided by $Ma^2$ with the equatorial radius $a$, is the number $J_2 = 1.0826 \times 10^{-3}$ [@petit2010]. The second step uses the slow turning of the axis of the Earth in space, once in about 25,800 years [@capitaine2003]. The Sun and the Moon cause it, because they pull on the bulge at the equator. This turning measures the same difference divided by the polar moment of inertia itself, $H = 0.0032738$ [@chen2015]. Divide the first by the second, and the polar moment of inertia divided by $M a^2$ is left: $J_2/H = 0.3307$. Averaged over three axes and referred to the mean radius, the measured factor is again $0.3307$ [@chen2015; @yoder1995].

So the real Earth is far from a uniform ball, and PREM agrees with the measurement to 0.03 percent. @fig:mul-inertia-factor places the Earth on the scale of factors. A factor below 0.4 can come only from mass that is packed towards the centre. How much mass is packed there, and how?

::: figure fig:mul-inertia-factor {fig=f3-04-inertia-factor width=0.9}
The moment of inertia factor $I/(MR^2)$ on a scale from 0 to 0.7. A thin shell has 0.667, a uniform ball 0.400, the two-layer model of @ex:mul-two-layer 0.3307, PREM 0.3308, and the measured Earth 0.3307 (accent, with its uncertainty smaller than the mark). A point mass at the centre would have 0.
:::

## A core from one number

Try the simplest Earth that has a core. Inside the radius $r_\mathrm{c}$ the density is $\rho_\mathrm{c}$ everywhere, and in the mantle outside it is $\rho_\mathrm{m}$ everywhere. Seismic waves fix the radius of the core. P waves slow down and bend where they enter the liquid outer core. This leaves a shadow zone from about \qty{104}{\degree} to \qty{140}{\degree} from the earthquake, and S waves do not cross the outer core at all. With the mean density $\bar\rho$ and the excess $\Delta\rho = \rho_\mathrm{c} - \rho_\mathrm{m}$ of the core, @eq:mul-profile-mass and @eq:mul-profile-inertia give, for the two layers,
$$ M = \frac{4\pi}{3}R^3\left(\rho_\mathrm{m} + \Delta\rho\left(\frac{r_\mathrm{c}}{R}\right)^3\right) , \qquad I = \frac{8\pi}{15}R^5\left(\rho_\mathrm{m} + \Delta\rho\left(\frac{r_\mathrm{c}}{R}\right)^5\right) . $$
The first bracket is the mean density. Divide the second equation by $MR^2$, and the factor is
$$ \beta = \frac25\,\frac{\rho_\mathrm{m} + \Delta\rho\,(r_\mathrm{c}/R)^5}{\bar\rho} . $$ {#eq:mul-two-layer}
Two numbers, the mean density and the factor, fix the two densities (@fig:mul-earth-layers).

::: example ex:mul-two-layer (The density of the core from the moment of inertia)
Take the radius of the core $r_\mathrm{c} = \qty{3480}{km}$ from seismology, the radius $R = \const{R_E_mean}$, the mean density $\bar\rho = \qty{5513}{kg/m^3}$ and the measured factor $\beta = 0.3307$. Find the densities of a uniform core and a uniform mantle.

*Estimate.* The core has 16 percent of the volume. To pull the factor from 0.4 to 0.33, it must hold a large share of the mass, so it must be about twice as dense as the mantle.

*Solve.* Put $\rho_\mathrm{m} = \bar\rho - \Delta\rho\,(r_\mathrm{c}/R)^3$ into @eq:mul-two-layer and solve for the excess:
$$ \Delta\rho = \bar\rho\,\frac{1 - 5\beta/2}{(r_\mathrm{c}/R)^3 - (r_\mathrm{c}/R)^5} = \qty{8.35e3}{kg/m^3} . $$
Then $\rho_\mathrm{m} = \bar\rho - \Delta\rho\,(r_\mathrm{c}/R)^3 = \qty{4152}{kg/m^3}$, and $\rho_\mathrm{c} = \rho_\mathrm{m} + \Delta\rho = \qty{12505}{kg/m^3}$.

*Check.* The core is 3.0 times as dense as the mantle, and it holds $(r_\mathrm{c}/R)^3 \rho_\mathrm{c}/\bar\rho = 0.370$ of the mass. The mean densities of PREM are \qty{10987}{kg/m^3} for the core and \qty{4449}{kg/m^3} for the mantle and the crust. The two-layer model puts too much mass in the core and too little in the mantle, by 14 percent and 7 percent.
:::

Why is the simple model wrong in that direction? In PREM the mantle is not uniform. Its rock is squeezed by the weight above it, and its density grows from about \qty{3400}{kg/m^3} under the crust to \qty{5566}{kg/m^3} at the core. That puts part of the mass of the mantle far down, near the core, where it adds little to $I$. The two-layer model has no such freedom, so it moves the extra mass into the core. You can test this. Put the mean densities of PREM into the two layers of the simple model, and they give $\beta = 0.346$, well above the measured value. The change of density inside the layers is worth the missing 0.015, almost all of it from the mantle. So the moment of inertia by itself does not fix the profile. It fixes one weighted mean of it, and seismology supplies the rest.

The core itself is mostly iron. Iron at the surface has a density of \qty{7870}{kg/m^3}. The core is denser still, from \qty{9900}{kg/m^3} to \qty{13000}{kg/m^3}, because the pressure there, more than a million times that of the air, squeezes it. The outer core is about 10 percent less dense than pure iron at the same pressure and temperature, and the inner core a few percent less. That deficit points to lighter elements dissolved in the iron [@hirose2013].

::: figure fig:mul-earth-layers {fig=f3-04-earth-layers width=1 interactive=earth-layers}
The two-layer Earth at a fixed mass. (a) The density against $r/R$ for a core of radius \qty{3480}{km} and the density \qty{12505}{kg/m^3}, with the mantle density \qty{4152}{kg/m^3} that keeps the mass (solid), beside PREM (grey). (b) The factor $I/(MR^2)$ against the density of the core, for the core radius \qty{3480}{km}. The curve crosses the measured 0.3307 (accent line) at \qty{12505}{kg/m^3}; with no core it is 0.4. On the site sliders set the radius and the density of the core, the mantle density follows to keep the mass, and the readout gives the factor next to 0.3307.
:::

## What the profile hides

The calculation treats the Earth as a stack of spherical shells. The real Earth is flattened by its rotation: its polar radius is \qty{21}{km} shorter than its equatorial radius. Its moments of inertia about the polar axis and an equatorial axis differ by 0.3 percent. That difference gave us $J_2$ and $H$ above, and without it the axis would not turn slowly in space at all. PREM averages over all directions, so it cannot see the continents, the cold slabs that sink into the mantle, or the hot plumes that rise under Hawaii and Iceland. Those change the density by less than one percent from place to place in most of the mantle. They change the mass and the factor much less, because they average out over a shell. Since 1981 later models have refined the details of the upper mantle and the inner core, but the mass and the factor of the whole Earth have stayed the same.

::: check chk:mul-earth
1. A planet has the density profile $\rho = \rho_0 (1 - r/R)$, densest at the centre and zero at the surface. Find its mass and its factor $I/(MR^2)$. Is it more or less packed towards the centre than the Earth?
2. From the table of PREM, the core holds 32 percent of the mass of the Earth but 11 percent of its moment of inertia. Explain the difference with the weights $r^2$ and $r^4$ of the two integrals.
3. Repeat @ex:mul-two-layer with a core radius of \qty{3000}{km}. How dense would the core have to be? Is that more or less plausible than for \qty{3480}{km}?
:::
