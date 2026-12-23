---
title: The pressure of the air
---

Buy a sealed bag of crisps in Hanoi, take it on the bus up to Đà Lạt, and it swells like a pillow. Nothing went into the bag. The air inside is the same air, but the air outside pushes on it less. The boiling point of water hangs on this push, so we need its size at every height. The weight of the air above gives it.

## The weight of the air

The pressure is the force on a surface divided by its area (T1, @eq:gas-pressure). At sea level the air pushes on each square metre with about $\qty{101}{kN}$. The standard value, one atmosphere, is $\const{atm}$. Where does such a force come from? Think of a column of air with a base of one square metre, from the ground to the top of the air (@fig:bol-column). The air in it is at rest, so the ground must hold up its whole weight. The push of the air at the ground is that weight over the area of the base.

::: figure fig:bol-column {fig=b1-07-column width=0.7}
A column of air over one square metre of the ground. The ground holds up the weight $mg$ of all the air in the column with the force $p_0 A$. A thin layer of thickness $\mathrm{d}z$ at the height $z$ has the pressure $p$ under it and $p + \mathrm{d}p$ over it. The drawing is not to scale: most of the air lies below $\qty{10}{km}$.
:::

::: example ex:bol-air-mass (The air above one square metre)
Find the mass of the air above one square metre of the ground at sea level, where the pressure is $p_0 = \const{atm}$. How high is a column of water with the same mass?

*Estimate.* The force is about $\qty{1e5}{N}$, and $g$ is about $\qty{10}{m/s^2}$, so the mass is about $\qty{1e4}{kg}$, ten tonnes.

*Solution.* The weight of the air equals the force on the base: $mg = p_0 A$. So
$$ m = \frac{p_0 A}{g} = \frac{\qty{101325}{Pa} \times \qty{1}{m^2}}{\qty{9.80665}{m/s^2}} = \qty{10332}{kg} . $$
Water has the density $\qty{1000}{kg/m^3}$, so this mass of water over one square metre stands $\qty{10.33}{m}$ high.

*Check.* A diver feels the pressure grow by about one atmosphere for each $\qty{10}{m}$ of depth. That is the same column of water, seen from below.
:::

The weight of ten tonnes of air presses on each square metre of your skin, and you do not feel it. The air inside your body and the water in it push back with the same pressure. You feel only a change, as in your ears when a lift goes up fast.

## Thinner air above

Climb a little, and part of the air is now below you, so the pressure falls as you go up. How fast it falls depends on how much air a thin layer holds. Take the layer of @fig:bol-column, of thickness $\mathrm{d}z$ and density $\rho$. Its weight per square metre is $\rho g\,\mathrm{d}z$. The pressure under the layer must hold up this weight as well as the pressure over it, so
$$ \frac{\mathrm{d}p}{\mathrm{d}z} = -\rho g . $$ {#eq:bol-hydrostatic}
In water $\rho$ hardly changes, and the pressure grows in proportion to the depth. Air is different, because it is a gas. Squeeze it, and it gets denser. Near the ground the air is close to an ideal gas, with $\rho = pM/(RT)$ (T1, @eq:gas-density), where $M = \qty{0.0289644}{kg/mol}$ is the molar mass of dry air. Then @eq:bol-hydrostatic becomes
$$ \frac{\mathrm{d}p}{\mathrm{d}z} = -\frac{Mg}{RT}\,p . $$
The pressure falls by the same fraction in each metre, as long as $T$ stays the same. If the air had one temperature at all heights, the solution would be
$$ p = p_0\,e^{-z/H} , $$ {#eq:bol-isothermal}
with the *scale height*
$$ H = \frac{RT}{Mg} . $$ {#eq:bol-scale-height}
F3 solves this equation by separating the variables (@eq:fod-barometric). At $T = \qty{288.15}{K}$, with $R = \const{R}$ and $g = \const{g_n}$, the scale height is $\qty{8435}{m}$. Each $\qty{8.4}{km}$ up, the pressure falls by the factor $e = 2.72$.

The scale height has a picture. Put $\rho_0 = p_0 M/(RT)$ into @eq:bol-scale-height, and it becomes $H = p_0/(\rho_0 g)$. So $H$ is the height that the air would have if it kept the density of the ground all the way up. At $\qty{1.225}{kg/m^3}$ this is $\qty{10332}{kg}$ over $\qty{1.225}{kg/m^3}$, again $\qty{8435}{m}$. @eq:bol-isothermal holds when $g$ is constant, the air has one composition and one temperature. The first two hold well below $\qty{20}{km}$; the third does not.

## The standard atmosphere

Anyone who has ridden up to Đà Lạt knows that the air gets colder as you climb. On average it cools by $\qty{6.5}{K}$ in each kilometre, up to about $\qty{11}{km}$. Cold air is denser, so its pressure falls faster than @eq:bol-isothermal says. The U.S. Standard Atmosphere of 1976 fixes this mean: the temperature is $T = T_0 - Lz$ with $T_0 = \qty{288.15}{K}$ and $L = \qty{0.0065}{K/m}$ [@ussa1976]. Put this $T$ into the equation for $\mathrm{d}p/\mathrm{d}z$ and solve it. Below $\qty{11}{km}$ the result is
$$ p = p_0\left(1 - \frac{Lz}{T_0}\right)^{gM/(RL)} , $$ {#eq:bol-standard}
with the exponent $gM/(RL) = 5.2558$. The standard measures $z$ as a geopotential height, which is $z^2/r_0$ less than the height on a map, with $r_0 = \qty{6357}{km}$. On Fansipan the difference is $\qty{1.6}{m}$. @fig:bol-pressure-height compares the two models.

::: figure fig:bol-pressure-height {fig=b1-07-pressure-height width=0.85}
The pressure of the air against the height. The solid curve is the U.S. Standard Atmosphere of 1976 (@eq:bol-standard) [@ussa1976], and the dashed curve is the isothermal model at $\qty{288.15}{K}$ (@eq:bol-isothermal). The dots mark Hanoi, Đà Lạt, Fansipan and Everest on the standard curve. On Everest the isothermal model is $\qty{4.0}{kPa}$ too high.
:::

::: example ex:bol-fansipan-pressure (The pressure on Fansipan)
Find the pressure on the top of Fansipan, at $\qty{3143}{m}$, from the isothermal model at $\qty{288.15}{K}$ and from the standard atmosphere.

*Estimate.* The height is about $0.37\,H$. The pressure falls to about $e^{-0.37} \approx 0.7$ of its value at sea level, near $\qty{70}{kPa}$.

*Isothermal.* By @eq:bol-isothermal,
$$ p = \qty{101.325}{kPa} \times e^{-3143/8435} = \qty{101.325}{kPa} \times 0.6889 = \qty{69.80}{kPa} . $$

*Standard.* The geopotential height is $\qty{3141.4}{m}$. By @eq:bol-standard,
$$ p = \qty{101.325}{kPa} \times \left(1 - \frac{0.0065 \times 3141.4}{288.15}\right)^{5.2558} = \qty{101.325}{kPa} \times 0.6796 = \qty{68.86}{kPa} . $$

*Check.* The isothermal model is $\qty{0.94}{kPa}$, or 1.4 percent, too high. Its air is warmer than the real air at the height of Fansipan, which is $\qty{267.7}{K}$ in the standard. The map height of $\qty{3143}{m}$ in place of the geopotential height gives $\qty{68.84}{kPa}$, which differs only in the fourth digit.
:::

The standard atmosphere is a mean over the year and over the middle latitudes. The weather moves the pressure at one place up and down by a few kilopascals. The air over the tropics is also warmer than the standard. On the top of Everest, West and his team measured $\qty{33.7}{kPa}$ in October 1981 [@west1983]. The standard gives $\qty{31.50}{kPa}$ at $\qty{8849}{m}$, 6.5 percent less.

## A barometer in your phone

Many phones carry a small barometer, and an app such as phyphox shows its reading [@staacks2018]. Near the ground the air has the density $\qty{1.225}{kg/m^3}$, so by @eq:bol-hydrostatic the pressure falls by $\rho g = \qty{12.0}{Pa}$ for each metre up. Barometer chips of this kind resolve small changes well. One such chip, the BMP280, reads a change of pressure to within $\qty{12}{Pa}$, the pressure of one metre of air [@bosch2021bmp280]. So a phone can tell the floors of a house apart.

A phone reads the pressure of the air where it is, and the weather changes this pressure from day to day. So the phone cannot give the height from one reading. It can give the change of height over a few minutes, and the pressure itself, which @sec:bol-boiling-point needs for the boiling point.

::: check chk:bol-pressure
1. A swimming pool has water to a depth of $\qty{2.0}{m}$. How much higher is the pressure at its bottom than at its surface?
2. By @eq:bol-scale-height, is the scale height larger in the warm air of Hanoi in summer or in the cold air over Siberia in winter? Why?
3. A phone reads $\qty{100.80}{kPa}$ on the ground floor and $\qty{100.68}{kPa}$ on the top floor of a house. How high is the top floor?
:::
