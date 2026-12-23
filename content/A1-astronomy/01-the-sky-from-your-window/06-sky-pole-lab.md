---
title: "Lab: your latitude from the pole"
---

Can you check the main fact of this chapter yourself? @eq:sky-pole-altitude says that the altitude of the celestial pole is your latitude. In this lab you test it with a phone and a paper tube. In the north you measure the altitude of Polaris; in the far south you find the pole from the Southern Cross. In Vietnam the pole is low, from about $\qty{9}{°}$ at Cà Mau to $\qty{23}{°}$ at Hà Giang. The south celestial pole is below the horizon there, so the method of Crux cannot work. So in Vietnam you use the northern option, with a clear view to the north.

## Polaris is not at the pole

Polaris is $p = \qty{0.62}{°}$ from the pole in 2027. It goes around the pole once a sidereal day, so its altitude swings between $\phi - p$ and $\phi + p$. Put $\delta = \qty{90}{°} - p$ into @eq:sky-sin-h. For a small $p$, $\cos p \approx 1$ and $\sin p \approx p$, so
$$ \sin h \approx \sin\phi + p\cos\phi\cos H \approx \sin(\phi + p\cos H) . $$
The altitude of Polaris is then
$$ h_\mathrm{P} = \phi + p\cos H , $$ {#eq:sky-polaris-correction}
with $p$ in degrees and $H = \theta_\mathrm{L} - \alpha_\mathrm{P}$ the hour angle of Polaris. In 2027 the right ascension of Polaris is $\alpha_\mathrm{P} = \qty{47.19}{°}$, or 3 h 08.8 min. The error of @eq:sky-polaris-correction is less than $\qty{0.01}{°}$. @fig:sky-polaris-correction shows the correction $p\cos H$ through the night.

::: figure fig:sky-polaris-correction {fig=a1-01-polaris-correction width=0.9}
The correction $h_\mathrm{P} - \phi = p\cos H$ for Polaris, against the local sidereal time, from @eq:sky-polaris-correction. It is $+\qty{0.62}{°}$ when Polaris is above the pole, at $\theta_\mathrm{L} = \qty{3.15}{h}$, and $-\qty{0.62}{°}$ twelve sidereal hours later. It is zero at $\theta_\mathrm{L} = \qty{21.15}{h}$ and $\qty{9.15}{h}$. The dot marks 20:00 in Hanoi on 1 January 2027, $\theta_\mathrm{L} = \qty{2.79}{h}$, where the correction is $+\qty{0.617}{°}$.
:::

## The lab

::: lab lab:sky-pole-latitude (Your latitude from the pole) {kind=home kit=phone}
*Goal.* Measure the altitude of the celestial pole and compare it with your latitude from a map or from the GPS of your phone.

*Kit.* A phone with a free program that shows the tilt, such as the inclinometer of phyphox [@staacks2018]. A sheet of stiff paper rolled into a tube about $\qty{15}{cm}$ long and $\qty{1}{cm}$ wide, or a drinking straw. Tape. A red torch, a notebook and a second person. For the trails option, a tripod and a phone that can take a long series of photos.

*Set-up.* Tape the tube along the long edge of the phone, @fig:sky-lab-tube. Check the phone before you go out. Stand it on its long edge on a table, as you will hold it at the sky, and read the tilt. Turn it end for end on the same spot of the table and read the tilt again. Half the sum of the two readings is the offset of the phone, and half the difference is the slope of the table. The offset is the part that you subtract from every reading.

::: figure fig:sky-lab-tube {fig=a1-01-lab-tube width=0.9}
The tube on the phone. (a) The tube is taped along the long edge of the phone, so that the inclinometer reads the angle of the tube above the horizontal. (b) You sight Polaris through the tube with the phone on its edge, and your helper reads the angle $h$ from the screen. (c) The check on a flat table: the phone stands on its long edge, is read once, turned end for end and read again.
:::

*Northern option: Polaris.* Find Polaris from the Big Dipper or from Cassiopeia, @fig:sky-map-north. In Vietnam it is low, @fig:sky-low-pole, and you need a view to the north with no trees or houses up to about $\qty{5}{°}$ above your latitude. A beach, a field or a lake shore is best.

1. Sight Polaris through the tube, with the star in the middle of the hole. Hold the phone still against a post or a wall if you can.
2. Your helper reads the angle and writes it down, with the time. Look away from the screen between readings.
3. Make ten readings within ten minutes.

::: figure fig:sky-low-pole {fig=a1-01-low-pole width=1}
The north horizon at 20:00 on 1 January 2027, seen from Cà Mau ($\qty{9.2}{°}$ N), Ho Chi Minh City ($\qty{10.8}{°}$ N), Hanoi ($\qty{21.0}{°}$ N) and Hà Giang ($\qty{22.8}{°}$ N), from `skychart`. Polaris stands about $\qty{0.6}{°}$ above the latitude of each place, at about $\qty{9.8}{°}$, $\qty{11.4}{°}$, $\qty{21.6}{°}$ and $\qty{23.4}{°}$. Cassiopeia is high in the north-north-west at all four. Dubhe and Merak, the pointers of the Big Dipper, stand a few degrees above the horizon in the north-north-east at Hanoi and Hà Giang, and below it further south.
:::

*Southern option: Crux.* South of about $\qty{20}{°}$ S the pole is high enough to find from the Southern Cross, @fig:sky-crux. There is no bright star at the south pole, so you find the pole as a point among the stars.

1. Take the long bar of the cross, from Gacrux at the head through Acrux at the foot. Its length is $\qty{6.0}{°}$.
2. Go on from Acrux along the same line for four and a half times that length, about $\qty{27}{°}$.
3. Check the point with the two pointers, $\alpha$ and $\beta$ Centauri. A line at right angles to the middle of the gap between them meets the line from Crux near the pole.
4. Sight the point through the tube and read its altitude, ten times.

::: figure fig:sky-crux {fig=a1-01-crux width=0.9}
Finding the south celestial pole (cross). The long bar of Crux, from Gacrux through Acrux, carried on for four and a half lengths, passes $\qty{2.7}{°}$ from the pole. The line through the middle of the pointers $\alpha$ and $\beta$ Centauri at right angles to them meets it $\qty{2.9}{°}$ from the pole. Polaris Australis, $\sigma$ Octantis, of magnitude 5.5, is $\qty{1.2}{°}$ from the pole and is seen only in a dark sky.
:::

*Trails option.* Set the phone on a tripod facing the pole, with the pole and the horizon both in the frame. Take a photo every 30 s for one or two hours and stack them, or use a long exposure. The stars draw arcs of circles about the pole, @fig:sky-trails-fit. Mark three points on each of three trails, and find the centre of the circle through each three. The centre is the pole itself, so the trails need no correction for Polaris. Use two stars of known distance, such as Polaris and Kochab ($\qty{16.6}{°}$ apart), to turn pixels into degrees, and measure the height of the centre above the horizon.

::: figure fig:sky-trails-fit {fig=a1-01-trails-fit width=1}
Star trails from 20:00 to 22:00 on 1 January 2027, computed by `skychart` for a field of view of $\qty{50}{°}$ by $\qty{40}{°}$. (a) North of Hanoi. Three points on each of three trails (open circles) give three circles. Their centres fall on the pole, at $\qty{21.03}{°}$ above the horizon, $\qty{0.62}{°}$ below Polaris. (b) South of Sydney, at the same moment, 00:00 to 02:00 on 2 January there, where the centre is $\qty{33.87}{°}$ above the horizon, with Crux and the pointers to its left. A reader under clouds can measure the centres on this figure in the same way.
:::

*Analysis.*

1. Subtract the offset of the phone from each reading. Find the mean $\bar h$ and the standard deviation $s$ of the ten readings. The uncertainty of the mean is $s/\sqrt{10}$.
2. Subtract the refraction. The air lifts a star at $\qty{10}{°}$ by $\qty{0.09}{°}$ and at $\qty{21}{°}$ by $\qty{0.04}{°}$, small beside the spread of the readings.
3. For Polaris, find the local sidereal time of the readings from @eq:sky-lst, or from `skychart`, and subtract $p\cos H$ from @eq:sky-polaris-correction. The result is your latitude $\phi$.
4. Compare it with the latitude that the map or the GPS gives.

*A sample record.* The table gives ten simulated readings for Hanoi at 20:00 on 1 January 2027. They come from a model with a phone offset of $\qty{0.3}{°}$ and a random error of $\qty{0.4}{°}$ in each reading. They are not a measurement. Make your own readings and use your own numbers.

| Reading | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h$ (°) | 22.0 | 22.0 | 21.7 | 21.1 | 22.5 | 21.8 | 21.9 | 21.6 | 21.8 | 21.6 |

The check on the table gave $\qty{0.4}{°}$ and $\qty{0.2}{°}$, so the offset of the phone is $\qty{0.3}{°}$ and the table slopes by $\qty{0.1}{°}$. The mean of the readings is $\qty{21.80}{°}$, with $s = \qty{0.36}{°}$, so the mean has the uncertainty $\qty{0.36}{°}/\sqrt{10} = \qty{0.11}{°}$. Then
$$ \phi = \qty{21.80}{°} - \qty{0.30}{°} - \qty{0.04}{°} - \qty{0.62}{°} = \qty{20.84}{°} \pm \qty{0.11}{°} . $$
The map gives $\qty{21.03}{°}$ for the centre of Hanoi. The difference, $\qty{0.19}{°}$, is less than twice the uncertainty, @fig:sky-lab-results. Without the correction for Polaris the result would be $\qty{21.46}{°}$, and the difference would be four times the uncertainty.

::: figure fig:sky-lab-results {fig=a1-01-lab-results width=0.9}
Simulated results, not measurements. (a) The ten readings of the sample record (dots), their mean with its uncertainty, and the steps from the mean to the latitude: the offset of the phone, the refraction and the correction for Polaris. The result, $\qty{20.84(11)}{°}$, is within two uncertainties of the latitude of Hanoi, $\qty{21.03}{°}$ (dashed line). (b) Ten simulated reports from readers at ten places, from Cà Mau to Helsinki and Sydney, each with its uncertainty, against the latitude of the map. The southern reports from Crux have the larger error bars. The line has slope 1 and passes through zero.
:::

*Your record.* Make the same table with your own readings. If you have friends in other cities, put your results together on one plot of the measured $\phi$ against the latitude of the map, as in @fig:sky-lab-results (b). The points should lie on a line of slope 1 through zero.

*Doubts.* A hand-held tube is hard to keep on a star, and this is most of the spread. The phone reads the tilt of its own case, and the tube may not be parallel to the case. Turn the phone end for end on the tube and sight the star again: if the two means differ, the tube is not parallel, and the mean of the two cancels the error. The Crux option finds the pole only to about $\qty{3}{°}$, so it tests @eq:sky-pole-altitude only roughly; the trails do better.

::: safety
Go out with another person, to a safe open place such as a yard, a field or a beach that you know in daylight. Do not climb onto a roof, a wall or a water tank to get a better view. Keep away from roads and from the edge of water in the dark. Tell someone where you are, and observe only on land where you may be. Use a red torch and watch your step. Never sight the Sun through the tube, and never point the camera of the phone at the Sun or near it. Do not leave the tripod where people may trip over it.
:::
:::

Your measure joins a long line of measures. The navigators of the past found their latitude in the same way: from Polaris at night, or by day from the noon Sun with @eq:sky-meridian-altitude. A sextant does it to a minute of arc, and your phone to a few tenths of a degree.
