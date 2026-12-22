---
title: The solar constant
---

Hold a hand in the sunshine at noon on a clear summer day and you feel the power of the Sun. A square metre of ground square on to the Sun gets about $\qty{1000}{W}$ then, and the air has already taken a part. Above the air, at the mean distance of the Earth, the square metre gets $\qty{1361}{W}$. This number, measured to a few parts in ten thousand, is the start of everything we know about the Sun as a star. How was it measured, how much does it change, and how does it give the power of the whole Sun?

## Sunlight above the air

In 1838 Claude Pouillet in Paris measured the power of sunlight with a pyrheliometer. It is a flat box of water with a blackened face turned to the Sun. He timed how fast the water warmed, and from its mass and its heat capacity found the power that the face took in. The air between the Sun and the box absorbs and scatters part of the light, and more of it when the Sun is low. Pouillet measured with the Sun at different heights and worked back to the light above the air. His value, about $\qty{1230}{W/m^2}$, is 10 percent below the modern one [@dufresne2008].

The method is that of the dark-sky lab of Chapter 4. The air dims a beam by a fixed number of magnitudes for each air mass, by @eq:tel-extinction. So measurements at several air masses fall on a line. Followed back to zero air mass, the line gives the flux above the air. But the method has two weak points. The air changes during the day, mostly through its water vapour, and the line is then not straight. And the ultraviolet below about $\qty{300}{nm}$ and parts of the infrared never reach the ground, so no measurement there can see them. For a century astronomers measured the Sun from high mountains and dry deserts, and their values scattered by a few percent. The answer was to go above the air.

## A radiometer in space

Above the air, satellites have measured the light of the Sun without a break since 1978. How can a flux be measured to a part in ten thousand? The best radiometers compare the heating by sunlight with a heating by electricity, which can be measured in watts to a part in a million.

::: experiment xp:str-tim (The Total Irradiance Monitor)
The Total Irradiance Monitor (TIM) flew on the satellite SORCE from 2003 to 2020. A copy has flown on the International Space Station since 2018 as TSIS-1 [@kopp2005; @kopp2021]. In each of its four radiometers, sunlight passes through a precision aperture, a round hole of about $\qty{0.5}{cm^2}$ whose area is measured in the laboratory [@butler2008]. Behind it the light falls into a cavity, a cone blackened inside with a metallic black of nickel and phosphorus, @fig:str-tim. Its walls reflect less than 1 percent of the light, and the cone sends most of that back onto the walls. So the cavity absorbs nearly all of it. A heater on the cone keeps its temperature constant. A shutter in front opens and closes again and again. When it opens, the sunlight warms the cone, and the heater gives less electrical power to keep the temperature the same. The drop $\Delta P$ in the electrical power equals the power of the sunlight that came through the aperture of area $A$, so the flux is $\Delta P/A$.
:::

::: figure fig:str-tim {fig=a1-07-tim width=0.8}
An electrical-substitution radiometer, in a cut through its axis. Sunlight passes the shutter and a precision aperture of known area $A$ and falls into a black cone. A heater keeps the cone at a fixed temperature. When the shutter opens, the heater power drops by $\Delta P$, the power of the sunlight, and the flux is $\Delta P/A$. Drawn after the Total Irradiance Monitor [@kopp2005]; not to scale.
:::

The TIM brought a surprise. For the solar minimum of 2008 it gave $\qty{1360.8}{W/m^2} \pm \qty{0.5}{W/m^2}$, lower than the value of about $\qty{1365.4}{W/m^2}$ of the instruments before it [@kopp2011]. The difference, 0.34 percent, is nine times the uncertainty of the TIM, so something was wrong. Tests in a laboratory with a laser and a vacuum chamber found the cause. In the older radiometers the precision aperture sat far inside, behind a wider opening at the front. Light that came in through the wider opening, scattered off the walls and then went through the precision aperture added to the reading. The TIM puts the precision aperture at the front, and its reading agrees with the reference in the laboratory [@kopp2011]. Other radiometers have since moved towards the value of the TIM.

## Thirty years of sunlight

No radiometer has lasted the whole time since 1978. Each flew for some years and had its own scale, so the record of the total solar irradiance is a composite. The instruments are joined where they overlap. The level of the whole is set by the mean of the instruments, weighted by their uncertainties [@dudokdewit2017; @kopp2025tsi]. @fig:str-tsi shows the composite from 1978 to 2025.

The flux rises and falls with the eleven-year cycle of the sunspots. The mean over a year is $\qty{1361.1}{W/m^2}$ to $\qty{1361.4}{W/m^2}$ at the four minima of 1986, 1996, 2008 and 2019. At the four maxima it is $\qty{1362.0}{W/m^2}$ to $\qty{1362.4}{W/m^2}$, so it changes by about $\qty{0.9}{W/m^2}$, or 0.07 percent. So the Sun is brightest when it has the most spots. The spots are dark, but bright patches around the spot groups more than make up for them. Over a few days the flux changes more. When a large group of spots crosses the disk, the flux drops by up to a few tenths of a percent. The lowest day of the record, 29 October 2003, gave $\qty{1358.3}{W/m^2}$, $\qty{3.5}{W/m^2}$ or 0.26 percent below the mean of the year around it.

How sure is the record? The error bars of @fig:str-tsi are a few tenths of a watt per square metre in the early years, and less than a tenth after 2003. But they give only the scatter from day to day. The level is less sure. The composite of 2008 lies about $\qty{0.5}{W/m^2}$ above the TIM value. A second composite, made from other instruments at the Royal Observatory of Belgium, lies $\qty{1.6}{W/m^2}$ above this one from 2003 to 2025 [@dewitte2016]. The changes of the Sun are known far better than its level.

::: figure fig:str-tsi {fig=a1-07-tsi width=1}
The total solar irradiance from 1978 to 2025, the Community-Consensus composite of all the radiometers in space [@kopp2025tsi]. Thin grey line: the mean of each 27 days, one turn of the Sun. Thick line: the mean over a year. Points with bars: a sample of the 27-day means, one every four years, with the uncertainty from day to day ($1\sigma$). Open circle: the lowest single day, 29 October 2003. The cycles of the sunspots are numbered at their maxima of the sunspot number (source: WDC-SILSO, Royal Observatory of Belgium, Brussels) [@silso2026].
:::

## The solar constant

Which single number, then, stands for the power of sunlight? We take the flux of all the light of the Sun, measured above the air and scaled to the distance of 1 au. This is the total solar irradiance, and its mean over a solar cycle is the **solar constant**,
$$ F_\oplus = \qty{1361}{W/m^2} , $$
the value that Chapter 4 used. The IAU takes $\qty{1361}{W/m^2}$ as the nominal solar constant [@prsa2016]. Many books write $S$ for it.

The name is older than the measurements that showed the changes, and those changes are small. The Sun changes its output by about 0.1 percent over a cycle, and by a few tenths of a percent for some days. The flux that reaches the Earth changes much more, for another reason: the Earth's distance from the Sun changes. The orbit has the eccentricity 0.0167, so the distance runs from 0.9833 au in early January to 1.0167 au in early July. By @eq:tel-inverse-square the flux above the air then runs from $\qty{1361}{W/m^2} / 0.9833^2 = \qty{1408}{W/m^2}$ to $\qty{1361}{W/m^2} / 1.0167^2 = \qty{1317}{W/m^2}$. That is $\pm 3.4$ percent over the year, thirty times the change over a cycle. This is why the solar constant is given at 1 au.

## The luminosity of the Sun

Only a tiny share of the Sun's light reaches the Earth, because the Sun sends it out in all directions. To count all of it, draw a sphere of radius $\qty{1}{au}$ about the Sun, @fig:str-sphere. Every second all the power of the Sun crosses this sphere, and the light is nearly the same at every point of it. So by @eq:tel-luminosity the luminosity of the Sun is the solar constant times the area of the sphere:
$$ L_\odot = 4\pi\, (\qty{1}{au})^2 \, F_\oplus . $$ {#eq:str-luminosity}

::: figure fig:str-sphere {fig=a1-07-sphere width=0.8}
A sphere of radius 1 au about the Sun. Each square metre of it gets the solar constant $F_\oplus$, and its whole area $4\pi\,(\qty{1}{au})^2$ carries the luminosity of the Sun. The Earth takes in the light that falls on its disk, of area $\pi R_\oplus^2$. Not to scale.
:::

::: example ex:str-luminosity (The luminosity of the Sun from the solar constant)
The TIM gives $F_\oplus = \qty{1360.8}{W/m^2} \pm \qty{0.5}{W/m^2}$, and the astronomical unit is exactly $\const{au}$. Find the luminosity of the Sun with its uncertainty, and the part of it that the Earth takes in. Take $R_\oplus = \qty{6371}{km}$ as the mean radius of the Earth.

The area of the sphere is $4\pi \times (\const{au})^2 = \qty{2.8123e23}{m^2}$. By @eq:str-luminosity,
$$ L_\odot = \qty{2.8123e23}{m^2} \times \qty{1360.8}{W/m^2} = \qty{3.8270e26}{W} . $$
The au is exact, so the relative error of $L_\odot$ is that of $F_\oplus$, $0.5/1360.8 = 0.037$ percent, and $L_\odot = \qty{3.8270e26}{W} \pm \qty{0.0014e26}{W}$.

The Earth takes in the light that falls on its disk, $\pi R_\oplus^2 = \pi \times (\qty{6.371e6}{m})^2 = \qty{1.275e14}{m^2}$, so it gets $\qty{1.275e14}{m^2} \times \qty{1361}{W/m^2} = \qty{1.74e17}{W}$. That is $\qty{1.74e17}{W} / \qty{3.83e26}{W} = 4.5 \times 10^{-10}$ of the luminosity, half a billionth.
:::

The IAU takes $L_\odot = \qty{3.828e26}{W}$ as the nominal luminosity of the Sun [@prsa2016], within the uncertainty of the example. But a nominal value is a fixed number, not the best measurement of the day. It works as a unit: a star of "2 solar luminosities" sends out $\qty{7.656e26}{W}$. That number does not move when a new radiometer gives a slightly different flux. The IAU fixed five such values in 2015.

| Nominal value | Symbol | Value |
| --- | --- | --- |
| radius of the Sun | $R_\odot$ | $\qty{6.957e8}{m}$ |
| total solar irradiance | $F_\oplus$ | $\qty{1361}{W/m^2}$ |
| luminosity of the Sun | $L_\odot$ | $\qty{3.828e26}{W}$ |
| effective temperature of the Sun | $T_\mathrm{eff}$ | $\qty{5772}{K}$ |
| mass parameter of the Sun | $GM_\odot$ | $\qty{1.3271244e20}{m^3/s^2}$ |

The next section explains the radius, the temperature and the mass parameter.

## A dim power for its mass

The luminosity is enormous, but so is the Sun. Is it a fierce source? Divide by its mass, and each kilogram sends out
$$ \frac{L_\odot}{M_\odot} = \frac{\qty{3.828e26}{W}}{\qty{1.988e30}{kg}} = \qty{1.9e-4}{W/kg} . $$
A person at rest makes about $\qty{100}{W}$ from $\qty{70}{kg}$, or $\qty{1.4}{W/kg}$, seven thousand times as much for each kilogram. Even a heap of compost makes more heat for its mass than the Sun. So the Sun shines brightly only because it holds so much mass. It does not need a fierce source in each kilogram, but it needs one that lasts. @sec:str-energy-source asks how long each kind of source could last.

::: check chk:str-solar-constant
1. Why can no measurement on the ground give the solar constant to 0.1 percent, however good the instrument?
2. In a radiometer the heater power drops by $\qty{68.0}{mW}$ when the shutter opens, and the aperture has the area $\qty{0.500}{cm^2}$. Find the flux.
3. The older radiometers read $\qty{1365.4}{W/m^2}$. What luminosity of the Sun did they give?
4. On 4 January the Earth is at 0.9833 au. Does it get more or less sunlight than on 4 July, and by what fraction?
5. Mars is at 1.524 au from the Sun. What luminosity of the Sun would an astronomer on Mars find, and why?
:::
