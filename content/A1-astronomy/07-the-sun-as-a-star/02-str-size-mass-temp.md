---
title: Size, mass and temperature
---

How large is the Sun, how much matter does it hold, and how hot is its surface? The luminosity of @sec:str-solar-constant needed only one flux and one distance. The radius, the mass and the temperature need little more. Each comes from a tool of an earlier chapter: an angle on the sky, the orbit of the Earth, and the law of a black body. With the astronomical unit in metres, all three turn into SI units.

## The radius

The disk of the Sun covers about half a degree, as the pinhole lab of @sec:ems-shadow-lab showed. At the mean distance of 1 au its angular diameter is $\qty{31.97}{′}$, so its angular radius is $s_\odot = \qty{959.2}{″}$. The Earth's orbit is not exactly a circle, so the angle changes over the year. It is $\qty{32.52}{′}$ at perihelion in early January, and $\qty{31.45}{′}$ at aphelion in early July. The angle is small, so @eq:ems-small-angle turns it into a length, @fig:str-radius:
$$ R_\odot = s_\odot \, d , $$ {#eq:str-radius}
with $s_\odot$ in radians and $d$ the distance of the Sun.

::: figure fig:str-radius {fig=a1-07-radius width=0.8}
The radius of the Sun from its angle. Seen from the Earth at the distance $d$, the radius $R_\odot$ covers the angular radius $s_\odot$, and $R_\odot = s_\odot d$ for a small angle. Not to scale: at 1 au the angle is $\qty{0.27}{°}$.
:::

::: example ex:str-radius (The radius of the Sun)
At the mean distance $d = \const{au}$ the Sun has the angular radius $s_\odot = \qty{959.2}{″}$. Find its radius in metres, in radii of the Earth and in radii of Jupiter. Take $R_\oplus = \qty{6378}{km}$ and $\qty{71492}{km}$ for the radius of Jupiter at its equator.

One arcsecond is $\pi/648000$ radian, so $s_\odot = 959.2 \times \pi/648000 = \qty{4.650e-3}{rad}$. By @eq:str-radius,
$$ R_\odot = \qty{4.650e-3}{rad} \times \const{au} = \qty{6.956e8}{m} . $$
That is $\qty{6.956e8}{m} / \qty{6.378e6}{m} = 109$ radii of the Earth, and $\qty{6.956e8}{m} / \qty{7.149e7}{m} = 9.73$ radii of Jupiter. A row of 109 Earths would reach across the disk of the Sun.
:::

The IAU takes $R_\odot = \qty{6.957e8}{m}$ as the nominal radius of the Sun [@prsa2016]. It rests on measurements of the edge of the disk and on the oscillations of the Sun. These give $\qty{695658}{km} \pm \qty{140}{km}$ for the radius where the light leaves [@haberreiter2008]. But where is the edge of a ball of gas? It has no hard surface. Its edge looks sharp only because the gas turns from opaque to clear within a few hundred kilometres, less than $\qty{0.5}{″}$ at our distance. The radius is the place where the light we see comes from, and a later section of this chapter looks at that layer.

@fig:str-planets puts the Sun beside the planets at one scale. Jupiter, the largest planet, would fit across the Sun about ten times, and the Earth is a dot.

::: figure fig:str-planets {fig=a1-07-planets width=1}
The Sun and the eight planets to one scale, by their radii at the equator. Only the edge of the Sun fits on the page; its full disk would be 7.3 times as tall as the strip. The spacing of the planets is not to scale: at this scale the Earth would be about 27 m from the Sun.
:::

## The mass

To weigh the Sun, we watch the Earth go around it. It goes once around in one sidereal year, $T = \qty{365.256}{d}$, on a nearly round orbit of radius $a = \qty{1}{au}$. The mass of the Earth is three millionths of the mass of the Sun, so by @eq:kep-mass the orbit weighs the Sun by itself:
$$ G M_\odot = \frac{4\pi^2 a^3}{T^2} = \frac{4\pi^2 \times (\const{au})^3}{(\qty{3.15581e7}{s})^2} = \qty{1.3271e20}{m^3/s^2} . $$
The orbits of the planets and of spacecraft give the product $GM_\odot$ to ten figures, $\qty{1.32712440e20}{m^3/s^2}$, and the IAU uses this value as nominal [@prsa2016]. The constant $G$ is known only to 22 parts in a million [@mohr2025], so the mass in kilograms is known to the same fraction:
$$ M_\odot = \frac{\qty{1.32712440e20}{m^3/s^2}}{\const{G}} = \qty{1.98841e30}{kg} . $$

That is 332 946 masses of the Earth, and 1048 masses of Jupiter. All eight planets together hold 0.134 percent of the mass of the Sun, and Jupiter has more than two thirds of that. So the Sun is 99.87 percent of the matter of the Solar System. Each planet moves in its gravity, and each is a small correction.

## The mean density

Its mean density gives a first hint of what the Sun is made of: rock, liquid or gas.

::: example ex:str-density (The mean density of the Sun)
Find the mean density of the Sun from $M_\odot = \qty{1.988e30}{kg}$ and $R_\odot = \qty{6.957e8}{m}$, and compare it with water, $\qty{1000}{kg/m^3}$, and the Earth, $\qty{5514}{kg/m^3}$.

The volume is $V = \frac{4}{3}\pi R_\odot^3 = \frac{4}{3}\pi \times (\qty{6.957e8}{m})^3 = \qty{1.410e27}{m^3}$, 1.30 million times the volume of the Earth. The mean density is
$$ \rho = \frac{M_\odot}{V} = \frac{\qty{1.988e30}{kg}}{\qty{1.410e27}{m^3}} = \qty{1410}{kg/m^3} . $$
The Sun is 1.41 times as dense as water, about as dense as honey, and a quarter as dense as the Earth.
:::

The mean density of the Sun is close to that of Jupiter, $\qty{1326}{kg/m^3}$, and far below that of the Earth. Yet the Sun is not a liquid. It is a gas all the way down, hot enough that its atoms have lost most of their electrons. Nor is its density uniform. Near the centre the gas is denser than lead, and at the visible edge it is thousands of times thinner than our air. A later section of this chapter finds how the weight of the gas squeezes it towards the centre.

## The temperature of the surface

No thermometer can reach the surface of the Sun, but the light that leaves it tells us how hot it is. This light leaves a sphere of radius $R_\odot$, with the area $4\pi R_\odot^2$. Divide the luminosity by this area and we get the power that leaves each square metre of the surface. A black body at the temperature $T$ sends out $\sigma T^4$ from each square metre, by @eq:bbr-stefan. So we look for the temperature at which a black sphere of the size of the Sun sends out the luminosity of the Sun. This is the **effective temperature** $T_\mathrm{eff}$ of a star, defined by
$$ L = 4\pi R^2 \sigma T_\mathrm{eff}^4 . $$ {#eq:str-luminosity-radius}
For given $L$ and $R$ the right side grows with $T_\mathrm{eff}$ and passes each value once, so there is one positive temperature that fits:
$$ T_\mathrm{eff} = \left( \frac{L}{4\pi R^2 \sigma} \right)^{1/4} . $$ {#eq:str-teff}

::: example ex:str-teff (The effective temperature of the Sun)
Find the effective temperature of the Sun from $L_\odot = \qty{3.828e26}{W}$ and $R_\odot = \qty{6.957e8}{m}$. The luminosity is known to 0.04 percent and the radius to 0.02 percent. Find also how well $T_\mathrm{eff}$ is known.

The flux at the surface is $L_\odot/(4\pi R_\odot^2) = \qty{3.828e26}{W} / (4\pi \times (\qty{6.957e8}{m})^2) = \qty{6.294e7}{W/m^2}$. By @eq:str-teff,
$$ T_\mathrm{eff} = \left( \frac{\qty{6.294e7}{W/m^2}}{\const{sigma}} \right)^{1/4} = \qty{5772}{K} . $$
The fourth root divides a relative error by 4. Because the radius enters as $R^2$ under the root, its relative error is only halved. So $L$ adds $0.04/4 = 0.01$ percent to the error of $T_\mathrm{eff}$, and $R$ adds $0.02/2 = 0.01$ percent. The two errors are independent, so they add in quadrature, to 0.014 percent, or $\qty{0.8}{K}$.
:::

Q1 found the same temperature from the solar constant, in @ex:bbr-sun-temperature. The IAU takes $T_\mathrm{eff} = \qty{5772}{K}$ as the nominal temperature of the Sun [@prsa2016]. Each square metre of the Sun sends out $\qty{63}{MW}$, the power of a small power station, from an area the size of a desk.

The effective temperature is a definition, not a thermometer reading. It says how hot a black body would have to be to send out the same power from the same area. The Sun need not be a black body, and @fig:str-spectrum shows how close it comes. It sets the spectrum of sunlight above the air beside the curve of a black body at $\qty{5772}{K}$, scaled to the distance of the Earth. The two agree in their overall shape and in the area under them, which is the solar constant. They differ in detail. Below about $\qty{400}{nm}$ the Sun sends out less than the curve, and its spectrum has many narrow dips, the absorption lines that Chapter 5 explains.

::: figure fig:str-spectrum {fig=a1-07-spectrum width=1}
The spectrum of sunlight above the air, from the standard spectrum ASTM E-490 [@astm2000]. Dashed: the curve of a black sphere of the radius of the Sun at $\qty{5772}{K}$, seen from $\qty{1}{au}$. The plot shows 0.2 to $\qty{2.5}{\micro m}$. The whole measured spectrum, out to the far infrared, has the area $\qty{1366}{W/m^2}$, the older value of the solar constant to which it was scaled. The curve has the area $\sigma T_\mathrm{eff}^4 (R_\odot/\qty{1}{au})^2 = \qty{1361}{W/m^2}$. The numbers at the top give the share of the measured power in each band. It is 8 percent in the ultraviolet, 39 percent in the visible light from 0.4 to $\qty{0.7}{\micro m}$, and 53 percent in the infrared.
:::

Wien's law puts the peak of the curve of $\qty{5772}{K}$ at $\lambda = \qty{2.898e-3}{m K} / \qty{5772}{K} = \qty{502}{nm}$, in the blue-green. Why, then, is the Sun not green? The eye sees the sum of all the colours. The light of the Sun spreads over the whole visible range, from violet to red, with no colour far above the others. Above the air this sum looks white. The temperature of $\qty{5772}{K}$ is that of one layer of the surface. The Sun is hotter inside, and @sec:str-energy-source asks what keeps it hot.

::: check chk:str-size-mass-temp
1. The Moon and the Sun have nearly the same angular size. The Sun is 389 times as far away. How many times as large is its radius?
2. In July the Earth is 1.7 percent farther from the Sun than at its mean distance. Is the disk of the Sun larger or smaller then, and by what fraction?
3. Why does the mass of the Sun in kilograms have a larger relative error than the product $GM_\odot$?
4. A star has the same radius as the Sun and twice its effective temperature. How many times as luminous is it?
5. A star has the luminosity of the Sun and twice its radius. Find its effective temperature.
:::
