---
title: The sunlight that reaches the Earth
---

All the energy of the weather, the winds, the rivers and the plants comes from one source, the Sun. The heat that flows out from inside the Earth, about $\qty{47}{TW}$ [@davies2010], is less than a three-thousandth of the sunlight that the Earth intercepts. This section finds how much sunlight arrives at the top of the air and how a round planet shares it. Then it follows how the sunlight changes with the latitude and the season.

## The total solar irradiance

The Sun sends out its power in all directions. At the distance $d$ the power has spread over a sphere of area $4\pi d^2$. The flux thus falls as the inverse square of the distance (A1, @eq:tel-inverse-square). @fig:ebl-inverse shows the idea. Take a square metre above the air, square on to the rays, at the mean distance of the Earth. The flux of all the light of the Sun on it is the total solar irradiance, $S_0$. A1 tells how radiometers in space measure it (A1, @sec:str-solar-constant), where its mean over a solar cycle is called the solar constant.

::: figure fig:ebl-inverse {fig=b2-02-inverse width=0.8}
The light of the Sun spreads over spheres about it. At twice the distance the same power covers four times the area, so each square metre gets a quarter of the flux. The square at 1 au gets $S_0$. Not to scale.
:::

::: example ex:ebl-tsi (The total solar irradiance from the power of the Sun)
The Sun sends out the power $L_\odot = \qty{3.828e26}{W}$, the nominal value of the IAU [@prsa2016]. Find the flux at 1 au, $\qty{1.496e11}{m}$.

*Estimate.* The area of the sphere is about $12 \times (\qty{1.5e11}{m})^2 \approx \qty{2.7e23}{m^2}$. The flux is then near $\qty{3.8e26}{W}/\qty{2.7e23}{m^2} \approx \qty{1400}{W/m^2}$.

*Solution.* The sphere of radius 1 au has the area $4\pi \times (\qty{1.496e11}{m})^2 = \qty{2.812e23}{m^2}$. So
$$ S_0 = \frac{L_\odot}{4\pi d^2} = \frac{\qty{3.828e26}{W}}{\qty{2.812e23}{m^2}} = \qty{1361}{W/m^2} . $$

*Check.* The radiometers on satellites give $\qty{1360.8}{W/m^2}$ at the solar minimum of 2008 [@kopp2011]. The IAU chose its nominal power of the Sun to match a flux of $\qty{1361}{W/m^2}$, so the agreement is by design.
:::

The flux is not constant. @fig:ebl-tsi shows the record of the radiometers in space from 1990 to 2025 [@kopp2025tsi]. The mean over each year rises and falls with the eleven-year cycle of the sunspots. Its lowest value in these years is $\qty{1361.14}{W/m^2}$ in 1996, and its highest $\qty{1362.28}{W/m^2}$ in 2002. The change, $\qty{1.14}{W/m^2}$, is 0.08 percent of the mean. The Earth's orbit changes the flux far more. The distance runs from 0.983 au in early January to 1.017 au in early July. The flux at the top of the air then runs from $\qty{1408}{W/m^2}$ to $\qty{1316}{W/m^2}$, by about 3.4 percent each way. That is why $S_0$ is given at the mean distance.

::: figure fig:ebl-tsi {fig=b2-02-tsi width=1}
The total solar irradiance at 1 au from 1990 to 2025, the community composite of the radiometers in space [@kopp2025tsi]. Thin line: the mean of each month. Thick line: the mean of each year. The dashed line marks $\qty{1361}{W/m^2}$. The axis starts at $\qty{1359}{W/m^2}$, so the changes look larger than they are.
:::

## The disc and the sphere

The Earth intercepts the sunlight that falls on its disc. Seen from the Sun, the Earth of radius $R$ is a disc of area $\pi R^2$, and it takes in the power $\pi R^2 S_0$. The Earth turns, and this power is spread over its whole surface, of area $4\pi R^2$. @fig:ebl-disc shows the two areas.

::: figure fig:ebl-disc {fig=b2-02-disc width=0.8}
The Earth takes in sunlight on its disc, of area $\pi R^2$, and turns so that the light is shared over its sphere, of area $4\pi R^2$. Half of the sphere is in the dark at each moment. Not to scale.
:::

::: definition def:ebl-insolation (Insolation)
The **insolation** is the power of the sunlight that falls on a square metre of level surface at the top of the air. Its mean over a day, at one latitude, is the daily insolation $\bar Q$. Its mean over the whole Earth and the year is
$$ \bar Q_\text{global} = \frac{\pi R^2 S_0}{4\pi R^2} = \frac{S_0}{4} . $$ {#eq:ebl-quarter}
:::

With $S_0 = \qty{1361}{W/m^2}$ the mean insolation is $\qty{340}{W/m^2}$. The disc of the Earth, with $R = \qty{6371}{km}$, has the area $\qty{1.275e14}{m^2}$. So the Earth takes in $\qty{1.275e14}{m^2} \times \qty{1361}{W/m^2} = \qty{1.735e17}{W}$ of sunlight. The world used about $\qty{1.9e13}{W}$ of primary energy in 2025 (@sec:enu-one-person), nine thousand times less.

The CERES project of NASA keeps a record of the sunlight that arrives at each point of the top of the air, month by month. It computes this sunlight from the measured total solar irradiance, the composite of @fig:ebl-tsi, and the position of the Sun [@ceres2026dqs]. The mean over the whole Earth from 2001 to 2022 is $\qty{340.5}{W/m^2}$ [@loeb2018]. Four times this is $\qty{1362}{W/m^2}$, close to $S_0$.

## Sunlight against latitude and season

The mean of $\qty{340}{W/m^2}$ hides large differences. A square metre of level ground gets the most when the Sun is overhead. When the Sun stands at the angle $\theta_\mathrm{z}$ from the vertical, its zenith angle, the same beam spreads over a larger area. The insolation is then $S\cos\theta_\mathrm{z}$, where $S$ is the flux at the distance of the day. At night it is zero.

The zenith angle depends on three angles. The latitude $\varphi$ fixes the place. The declination $\delta$ is the latitude where the Sun is overhead at noon. It runs from $\qty{23.44}{°}$ on 21 June to $-\qty{23.44}{°}$ on 21 December, and passes 0 at the equinoxes. The hour angle $h$ turns by $\qty{15}{°}$ an hour from noon. Spherical geometry gives
$$ \cos\theta_\mathrm{z} = \sin\varphi \sin\delta + \cos\varphi \cos\delta \cos h . $$
The Sun rises and sets where $\cos\theta_\mathrm{z} = 0$, at the hour angle $h_0$ with $\cos h_0 = -\tan\varphi\tan\delta$. The mean of $S\cos\theta_\mathrm{z}$ over the whole turn, $2\pi$ of hour angle, from sunrise to sunset is the daily insolation:
$$ \bar Q = \frac{S}{\pi} \left( h_0 \sin\varphi \sin\delta + \cos\varphi \cos\delta \sin h_0 \right) , $$ {#eq:ebl-daily}
with $h_0$ in radians. Where $\tan\varphi\tan\delta > 1$ the Sun never sets, and $h_0 = \pi$. Where $\tan\varphi\tan\delta < -1$ it never rises, and $\bar Q = 0$, the polar night.

At an equinox, $\delta = 0$, the equator gets $\bar Q = S/\pi$. For $S = S_0$ this is $\qty{433}{W/m^2}$. @fig:ebl-insolation draws @eq:ebl-daily for every latitude and day of the year.

::: figure fig:ebl-insolation {fig=b2-02-insolation width=1 interactive=ebl-latitude}
The daily insolation at the top of the air against the latitude and the month, from @eq:ebl-daily with $S_0 = \qty{1361}{W/m^2}$ and the distance of each day. Lines of equal insolation every $\qty{50}{W/m^2}$, thicker every $\qty{100}{W/m^2}$. The shaded areas get no sunlight, the polar night. The dashed line is the latitude where the Sun is overhead at noon. A model value from the geometry, not a measurement. In the moving figure a slider sets the day of the year, and the graph gives the insolation of that day against the latitude.
:::

::: example ex:ebl-solstice (The pole and the equator on 21 June)
On 21 June the declination is $\qty{23.44}{°}$, and the Earth is at 1.0162 au. Find the daily insolation at the North Pole, at the equator and in Hanoi, at $\qty{21.03}{°}$ N.

*Estimate.* At the pole the Sun circles all day at $\qty{23}{°}$ above the horizon, so the insolation is about $S \sin \qty{23}{°} \approx 0.4 S$. The equator has twelve hours of day with a high Sun, about $S/\pi \approx 0.32 S$.

*Solution.* The flux of the day is $S = \qty{1361}{W/m^2}/1.0162^2 = \qty{1318}{W/m^2}$, and $S/\pi = \qty{419.5}{W/m^2}$. At the pole $\tan\varphi\tan\delta > 1$, so $h_0 = \pi$ and @eq:ebl-daily gives
$$ \bar Q = S \sin\delta = \qty{1318}{W/m^2} \times 0.3978 = \qty{524}{W/m^2} . $$
At the equator $h_0 = \pi/2$, and $\bar Q = (S/\pi)\cos\delta = \qty{419.5}{W/m^2} \times 0.9175 = \qty{385}{W/m^2}$. In Hanoi $\cos h_0 = -\tan\qty{21.03}{°} \tan\qty{23.44}{°} = -0.1667$, so $h_0 = \qty{99.6}{°} = 1.738$ rad, a day of 13.3 hours. Then
$$ \bar Q = \qty{419.5}{W/m^2} \times (1.738 \times 0.1428 + 0.8444) = \qty{458}{W/m^2} . $$

*Check.* The pole gets more than the equator on this day, because its day lasts 24 hours. On 21 December, at 0.9837 au, the same steps give Hanoi $\qty{288}{W/m^2}$ and the pole nothing.
:::

The year evens out much of this. Over a whole year the equator gets $\qty{416}{W/m^2}$ by @eq:ebl-daily, and the CERES record, made from the same geometry, gives $\qty{415.9}{W/m^2}$ [@loeb2018]. The poles get about 0.40 of that. Summer is warm because the Sun stands high and the days are long. The distance has little to do with it: the Earth is nearest the Sun in January, in the winter of the north.

::: check chk:ebl-sunlight
1. Venus is at 0.723 au from the Sun. Find the flux of sunlight there, and the mean over the sphere of Venus.
2. The Earth takes in $\qty{1.735e17}{W}$. Find the mean power on each square metre of its surface.
3. Find the daily insolation at the equator on an equinox, with the Earth at 1 au.
4. Explain why the North Pole gets no sunlight on 21 December, in any weather.
:::
