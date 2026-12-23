---
title: The microwave oven
---

A microwave oven boils a cup of water in two minutes, while a block of ice in it thaws slowly. The oven heats the water in the food, not the air around it. In this section we follow the waves from their source into the metal box. We see why they leave hot and cold spots, why the oven has a turntable and how the waves heat water. The hot spots then give a way to measure the speed of light.

## Waves in a metal box

The waves come from a magnetron. In it, electrons from a hot cathode circle in a magnetic field past small cavities in the anode, which resonate at $\qty{2.45}{GHz}$ [@vollmer2004]. A metal tube, the waveguide, carries the waves into the cooking box (@fig:cok-oven). The walls of the box are metal and reflect the waves. The door has a metal grid with small holes, which keeps the waves in and lets you see the food. In air the wavelength is
$$ \lambda = \frac{\const[4]{c}}{\qty{2.45e9}{Hz}} = \qty{12.24}{cm} . $$

::: figure fig:cok-oven {fig=b1-06-oven width=0.85}
A microwave oven in section, not to scale. The magnetron at the side sends the waves through the waveguide into the metal box. The food sits on a glass turntable, and the door has a metal grid.
:::

## Standing waves and hot spots

A wave that meets a metal wall is reflected, and the wave going back adds to the wave coming in. Take two waves of the same amplitude $E_0$ running both ways along $x$, with the wall at $x = 0$. Their sum is
$$ E = E_0\sin(\omega t + 2\pi x/\lambda) - E_0\sin(\omega t - 2\pi x/\lambda) = 2E_0\sin(2\pi x/\lambda)\cos\omega t , $$ {#eq:cok-standing}
with $\omega = 2\pi f$. This wave does not run. At $x = 0$, $\lambda/2$, $\lambda$ and so on the field is always zero, and these points are the nodes. The heating goes with the square of the field, so it is largest midway between the nodes. Along a standing wave the hot spots are $\lambda/2 = \qty{6.12}{cm}$ apart (@fig:cok-wave).

::: figure fig:cok-wave {fig=b1-06-wave width=0.85}
The standing wave of @eq:cok-standing near a metal wall at $x = 0$. (a) The field $E/E_0$ at three moments. (b) The mean of $E^2$, which sets the heating. Its peaks, the hot spots, are $\lambda/2$ apart.
:::

In a box the waves run in all three directions and cross at angles. Each pattern of standing waves that fits the box is a mode. Vollmer lists the modes of a box of $\qty{29}{cm} \times \qty{29}{cm} \times \qty{19}{cm}$ whose wavelength is near $\qty{12.25}{cm}$ [@vollmer2004]. Two of them have 2 and 4 half waves across the floor and 1 from the floor to the top. @fig:cok-hotspots shows the heating of these two modes in the plane of a plate. It has 16 hot spots, and the closest ones are $\qty{5.7}{cm}$ apart. In a box the spots are near $\lambda/2$ apart but not exactly.

::: figure fig:cok-hotspots {fig=b1-06-hotspots width=1 interactive=cok-microwave}
The heating in the plane of the plate of a model oven, $\qty{29}{cm}$ wide, from two of its modes added together. Darker is hotter. (a) Without the turntable: 16 hot spots, the closest $\qty{5.7}{cm}$ apart. (b) With the turntable: each part of the food runs round a circle, and the heating is the mean along that circle. The dashed circle is the edge of the turntable. The model is ours, after Vollmer [@vollmer2004]. In the moving figure, the reader turns the turntable on and sets the angle that it has turned, and the heating that the food has had changes. The pattern repeats after a quarter turn, so $\qty{90}{°}$ already gives the rings of (b).
:::

The turntable carries each part of the food round a circle through the hot and the cold spots, so food on one circle heats alike. It cannot even out the circles. In the model the middle of the plate stays cold, so food heats best in a ring. Some ovens stir the waves instead with a turning metal fan [@vollmer2004].

## Dielectric heating

A water molecule is an electric dipole, with a positive end and a negative end. The field of the wave turns each molecule towards its own direction, 2.45 billion times a second. In liquid water the molecules bump into their neighbours, so they lag behind the field, and the work of the field ends as heat. This is **dielectric heating**. The power that it gives each unit of volume is
$$ p = \omega\varepsilon_0\varepsilon''E^2 , $$ {#eq:cok-dielectric}
where $E$ is the root mean square of the field in the food and $\varepsilon_0$ is the vacuum permittivity [@vollmer2004]. The number $\varepsilon''$ is the loss part of the relative permittivity, and it measures the lag. The other part, $\varepsilon'$, is the usual relative permittivity, which slows the wave in the food. For water at $\qty{23}{°C}$ and $\qty{2450}{MHz}$, Gezahegn and his colleagues measured $\varepsilon' = 78.0$ and $\varepsilon'' = 9.3$ [@gezahegn2021].

In ice the molecules are held in a crystal and can hardly turn. At $\qty{2.45}{GHz}$ its $\varepsilon''$ is three to four orders of magnitude below that of liquid water [@vollmer2004]. This is why an oven defrosts in short bursts. The parts that have melted take up the waves, and in the pauses their heat melts the ice next to them. Salt adds a second way to take up the waves. Its ions move back and forth in the field and collide, so salty food heats faster than pure water [@vollmer2004].

::: example ex:cok-mug-water (A mug of water in the oven)
A mug holds $\qty{0.25}{kg}$ of water at $\qty{23}{°C}$. The water takes up $\qty{700}{W}$, a model value, for $\qty{60}{s}$. How much does it warm, and what field heats it?

*Estimate.* About $\qty{40}{kJ}$ into a quarter of a kilogram of water gives some tens of kelvins.

*Solution.* The energy is $\qty{700}{W} \times \qty{60}{s} = \qty{4.2e4}{J}$, so by @eq:cok-heat $\Delta T = \qty{4.2e4}{J}/(\qty{0.25}{kg} \times \qty{4184}{J/(kg K)}) = \qty{40.2}{K}$. The water fills $\qty{2.5e-4}{m^3}$, so $p = \qty{700}{W}/\qty{2.5e-4}{m^3} = \qty{2.8e6}{W/m^3}$. With $\omega = 2\pi \times \qty{2.45e9}{Hz} = \qty{1.539e10}{s^{-1}}$, @eq:cok-dielectric gives
$$ E^2 = \frac{p}{\omega\varepsilon_0\varepsilon''} = \frac{\qty{2.8e6}{W/m^3}}{\qty{1.539e10}{s^{-1}} \times \const[4]{epsilon_0} \times 9.3} = \qty{2.21e6}{V^2/m^2} , $$
so $E = \qty{1490}{V/m}$.

*Check.* A field of $\qty{1.5}{kV/m}$ is far below the $\qty{3e6}{V/m}$ at which dry air breaks down and sparks [@purcell2013]. The water warms by $\qty{0.67}{K}$ each second, and in two minutes it would boil.
:::

## How far the waves reach

The waves lose power as they go into water. In water at $\qty{23}{°C}$ the power falls to $1/e$ of its value at the surface within $\qty{19}{mm}$, and at $\qty{120}{°C}$ within $\qty{118}{mm}$ [@gezahegn2021]. Near $\qty{20}{GHz}$, where $\varepsilon''$ of water is largest, the waves would heat only a thin skin of the food [@vollmer2004]. At $\qty{2.45}{GHz}$ they heat a layer a few centimetres thick.

Food thicker than this layer warms at its centre by conduction. By @eq:cok-diffusion-time a layer of $\qty{2}{cm}$ of food has the diffusion time $(\qty{0.02}{m})^2/(\qty{1.4e-7}{m^2/s}) = \qty{2860}{s}$. The slowest unevenness across it dies away with the time constant $L^2/(\pi^2 D) = \qty{290}{s}$, about 5 minutes. This is why recipes for the microwave oven ask for a few minutes of standing time. The surface does not brown either. It stays wet and near $\qty{100}{°C}$, and only a grill can dry it into a crust (@sec:cok-surface).

## The speed of light from a bar of chocolate

The hot spots give a way to measure the speed of light. Take out the turntable, put a bar of chocolate on a plate, and heat it until it melts in spots. If the spots are $\lambda/2$ apart, then $\lambda = 2\ell$, where $\ell$ is the distance between two spots next to each other. The speed of the waves is then
$$ v = \lambda f = 2\ell f . $$ {#eq:cok-chocolate}
With $\ell = \qty{6.1}{cm}$ and the frequency of $\qty{2.45}{GHz}$ on the label of the oven, $v = 2 \times \qty{0.061}{m} \times \qty{2.45e9}{Hz} = \qty{2.99e8}{m/s}$. The method carries an error of its own. In the model oven of @fig:cok-hotspots the closest spots are $\qty{5.7}{cm}$ apart, which would give $\qty{2.79e8}{m/s}$, 7 percent low. The lab of @sec:cok-egg-lab measures $v$ on five bars.

::: check chk:cok-microwave
1. Large ovens in food factories also use $\qty{915}{MHz}$ [@gezahegn2021]. What is the wavelength in air?
2. Why does a mug of water heat faster than a block of ice of the same mass in the same oven?
3. The melted spots on a bar of chocolate are $\qty{6.4}{cm}$ apart, and the label gives $\qty{2.45}{GHz}$. What speed does @eq:cok-chocolate give?
:::
