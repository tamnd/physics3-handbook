---
title: "Lab: the Earth and the Sun from shadows"
---

Can a stick and a pinhole measure the Earth and the Sun? This lab does two measurements with things from home on one sunny day. In the first part you find the local noon from the shadow of a stick and read the shortest shadow. With @eq:ems-noon-zenith and @eq:ems-circumference it gives the circumference of the Earth from one city. In the second part you make a pinhole image of the Sun. It gives the angular size of the Sun, the ratio of its diameter to its distance (@eq:ems-small-angle).

## Getting the stick upright

A shadow measures the angle of the Sun only if the stick is vertical and the ground is level. A tilt of $\qty{1}{°}$ toward the north or the south changes the angle of the Sun from the zenith by nearly $\qty{1}{°}$. That changes the circumference by about 3 percent. So the set-up matters more than the tape.

A plumb line, a small weight on a thread, hangs along the vertical. Hold it beside the stick from two directions at right angles, from the east and from the south. Adjust the stick until it is parallel to the thread both times. A level on a flat board, or a glass of water, tells whether the ground is level. A floor of tiles or a concrete yard is better than grass. Instead of the length of the stick you can use the height of the tip above the board, measured along the plumb line. Then a small tilt of the stick does not matter. @fig:ems-lab-setup shows the two parts of the lab.

::: figure fig:ems-lab-setup {fig=a1-02-lab-setup width=1}
The set-up of the lab. (a) The shadow part: a stick on a level board, with the height $L$ of its tip measured along a plumb line. The shadow of the tip is marked every 10 min, with the length $s$ of the shadow from the foot of the plumb line to each mark. (b) The pinhole part: a sheet of foil with a pinhole on a box, the image of the Sun on a white card at the distance $x$ behind the hole, in the shade. The observer has the back to the Sun. Not to scale.
:::

## The pinhole and the size of the Sun

How can a small hole measure the Sun? A small hole in a dark sheet makes an image of the Sun on a card behind it, @fig:ems-pinhole. Each point of the Sun sends a narrow beam through the hole. The beams of all the points make a disc on the card, upside down. The two triangles, from the Sun to the hole and from the hole to the image, have the same angle at the hole. So the diameter $d$ of the image over its distance $x$ from the hole equals the diameter of the Sun over its distance. This ratio is the angular size $\theta_\odot$:
$$ \frac{d}{x} = \frac{D_\odot}{d_\odot} = \theta_\odot . $$ {#eq:ems-pinhole}
The hole has its own size $a$, and each point of the Sun makes a spot about the size of the hole. So the image is larger by about $a$: $d = \theta_\odot x + a$. Images at several distances remove $a$: the slope of $d$ against $x$ is $\theta_\odot$.

::: figure fig:ems-pinhole {fig=a1-02-pinhole width=0.9}
The pinhole image of the Sun. Rays from the top and the bottom of the Sun cross at the hole and make an image of diameter $d$ on a card at the distance $x$. The two triangles are similar, so $d/x = D_\odot/d_\odot$. A hole of size $a$ blurs the edge and adds about $a$ to $d$. Not to scale.
:::

## The lab

::: lab lab:ems-shadows (The Earth and the Sun from shadows) {kind=home kit=kitchen}
*Goal.* Find the circumference of the Earth from the shortest shadow of a stick and the declination of the Sun, and the angular size of the Sun from a pinhole image.

*Kit.* A straight stick about $\qty{1}{m}$ long, or a broom handle. A plumb line: a nut or a washer on a thread. A small level, or a flat dish of water. A tape measure. A board or a flat floor in the Sun, chalk or tape to mark the shadow, and a watch. For the pinhole: a sheet of kitchen foil, a pin, a cardboard box or a stiff card, a white card and a ruler with millimetres. A second person helps.

*Set-up.* Choose a sunny day and a place in the Sun from one hour before noon to one hour after. Find the time of the local noon for your city from `skychart`, which prints it with the declination of the Sun, or from @fig:ems-shadow-day. Set the stick upright on the board with the plumb line, as above. Measure the height $L$ of the tip above the board along the thread, three times.

*Shadow part.*

1. From about 45 minutes before the local noon to 45 minutes after, mark the shadow of the tip every 10 minutes and write down the time.
2. Measure the distance $s$ from the foot of the plumb line to each mark, to the millimetre. The edge of the shadow is soft, because the Sun is not a point: mark the middle of the soft edge.
3. Check that the shortest marks point north. The marks of equal length before and after noon lie on either side of the north-south line (@sec:ems-size-of-earth).

*Pinhole part.* Pierce the foil with the pin, a round hole about $\qty{1}{mm}$ across, and tape it over a hole cut in the box. Stand with your back to the Sun and let the light pass through the pinhole onto the white card in the shade of the box. Measure the diameter of the image at six distances $x$ from $\qty{0.5}{m}$ to $\qty{3}{m}$. Measure across the image in two directions, and take the mean of the two.

*Analysis.*

1. Plot $s$ against the time. Fit a parabola $s = s_0 + k(t - t_0)^2$ to the marks, or draw a smooth curve by eye. Its lowest point gives the shortest shadow $s_0$ and the time $t_0$ of the local noon.
2. The angle of the Sun from the zenith at noon is $z = \arctan(s_0/L)$. The uncertainty $u_s$ of $s_0$ gives the uncertainty $u_z = u_s\cos^2 z/L$ in radians.
3. Take the declination $\delta_\odot$ of the Sun at your noon from `skychart`. The Sun was overhead at the latitude $\delta_\odot$. On a map, measure the distance along a meridian from your parallel to the parallel $\delta_\odot$.
4. Find $C$ from @eq:ems-circumference, with $\Delta\theta = z$, and its uncertainty $u_C = C\,u_z/z$.
5. For the pinhole, plot $d$ against $x$ and fit a straight line. The slope is $\theta_\odot$, and the intercept is about the size of the hole.

*A sample record.* The tables give simulated readings for Hanoi on 15 October 2027. They come from a model of the shadow of a stick with $L = \qty{1.000}{m}$ for the Sun of `skychart`. Each mark has a random error of 3 mm. The images have a random error of 0.3 mm. They are not a measurement. Make your own readings and use your own numbers.

| Time | 11:00 | 11:10 | 11:20 | 11:30 | 11:40 | 11:50 | 12:00 | 12:10 | 12:20 | 12:30 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $s$ (m) | 0.605 | 0.588 | 0.574 | 0.571 | 0.569 | 0.564 | 0.569 | 0.583 | 0.595 | 0.619 |

The parabola fitted to the ten marks, @fig:ems-shadow-readings, has its lowest point at 11:42, the time $t_0$. There $s_0 = \qty{0.5647}{m}$, with the uncertainty $\qty{0.0013}{m}$ from the scatter of the marks about the curve. `skychart` gives the local noon at 11:42:28 and the declination $\delta_\odot = -\qty{8.421}{°}$. Then
$$ z = \arctan 0.5647 = \qty{29.455}{°} , \qquad u_z = \frac{\qty{0.0013}{m} \times \cos^2\qty{29.455}{°}}{\qty{1.000}{m}} = \qty{0.00099}{rad} = \qty{0.057}{°} . $$
The Sun stood overhead at $\qty{8.421}{°}$ S. Along a meridian, the parallel of Hanoi, $\qty{21.03}{°}$ N, is $\qty{3257}{km}$ from that parallel. So
$$ C = \frac{\qty{360}{°}}{\qty{29.455}{°}} \times \qty{3257}{km} = \qty{39810}{km} , \qquad u_C = \qty{39810}{km} \times \frac{\qty{0.057}{°}}{\qty{29.455}{°}} = \qty{77}{km} . $$
The circumference through the poles is $\qty{40008}{km}$. The difference, 0.5 percent, is nearly all the flattening of the Earth: without any error the method gives $\qty{39820}{km}$ between these two parallels (@sec:ems-size-of-earth). The latitude of Hanoi follows too, $z + \delta_\odot = \qty{21.03}{°}$.

::: figure fig:ems-shadow-readings {fig=a1-02-shadow-readings width=0.9}
Simulated readings, not measurements. The length of the shadow of a stick $\qty{1.000}{m}$ tall in Hanoi on 15 October 2027, every 10 minutes from 11:00 to 12:30 (dots with bars of 3 mm). The line is the parabola fitted to them. Its lowest point, $s_0 = \qty{0.5647}{m}$ at 11:42, gives the local noon and the shortest shadow. The dashed line is the length of the shadow for the Sun of `skychart`.
:::

| $x$ (m) | 0.50 | 1.00 | 1.50 | 2.00 | 2.50 | 3.00 |
| --- | --- | --- | --- | --- | --- | --- |
| $d$ (mm) | 5.7 | 10.6 | 15.3 | 19.2 | 24.1 | 28.6 |

The straight line through the six points, @fig:ems-pinhole-readings, has the slope $\qty{9.08}{mm/m}$, with the uncertainty $\qty{0.12}{mm/m}$ from the scatter. Its intercept is $\qty{1.4}{mm}$, about the size of the hole. So
$$ \theta_\odot = \qty{0.00908}{rad} = \qty{0.520}{°} \pm \qty{0.007}{°} . $$
JPL Horizons gives $\qty{0.534}{°}$ for that day. The result is 2.6 percent low, two uncertainties away. On the same day the Sun is $\qty{0.997}{au}$ away, so its diameter is $D_\odot = \theta_\odot d_\odot = \qty{1.35e6}{km}$, against $\qty{1.39e6}{km}$.

::: figure fig:ems-pinhole-readings {fig=a1-02-pinhole-readings width=0.9}
Simulated readings, not measurements. The diameter of the pinhole image of the Sun against the distance from the hole (dots), and the straight line fitted to them, with the slope $\qty{9.08(12)}{mm/m}$ and the intercept $\qty{1.4}{mm}$. The dashed line has the slope of the true angular size of the Sun on 15 October 2027, $\qty{0.534}{°}$, and passes through $\qty{1.0}{mm}$ at $x = 0$, the size of the hole of the model.
:::

*Your record.* Make the same tables with your own readings. If friends in other cities do the lab on the same day, plot all your circumferences with their uncertainties, as in @fig:ems-lab-results. Two of you can also do it as Eratosthenes did, from the difference of your two angles and the distance between your parallels. Then you need no declination.

::: figure fig:ems-lab-results {fig=a1-02-lab-results width=0.9}
Simulated results, not measurements. The circumference of the Earth from ten readers in ten cities of Vietnam, from Hà Giang to Cần Thơ, on 15 October 2027. Each has a random error of $\qty{0.15}{°}$ in the angle of the Sun, and a bar for the uncertainty that it gives. The solid line is the circumference through the poles, $\qty{40008}{km}$; the dashed line, $\qty{39815}{km}$, is the mean of what the method gives without error. Between the parallel $\qty{8.42}{°}$ S and the parallels of Vietnam it gives $\qty{39810}{km}$ to $\qty{39822}{km}$, because the Earth is flattened. Readers in the south have the larger bars, because their angle $z$ is smaller.
:::

*Doubts.* The largest errors come from a stick that is not vertical, from ground that is not level, and from the soft edge of the shadow. Each of the first two moves $z$ by its own tilt. The soft edge is about $\qty{0.5}{°}$ wide seen from the tip, the angular size of the Sun: mark its middle the same way every time. For the pinhole, the edge of the image is soft too, and the eye tends to measure only the bright middle. So the measured image comes out too small. The simulated readings have random errors only, so their result is 2.6 percent low by chance. Real readings also come out low from the bright middle. A larger card, a darker place for the card and a finer hole help.

::: safety
Never look at the Sun, not even at sunrise or sunset, when it seems dim. Do not look at the Sun through the pinhole, through the box or through a phone, binoculars or any lens. Look only at the image on the card, with your back to the Sun. The stick is safe to watch, but the shadow, not the Sun, is what you read. Work in the shade between readings, wear a hat, and drink water: near noon the Sun in Vietnam is strong. Do not leave the stick where people may trip over it.
:::
:::

Eratosthenes had no tape and no watch, and his stadion is uncertain. With a stick, a thread and a map you can now do better than he could. The error that remains is the shape of the Earth.
