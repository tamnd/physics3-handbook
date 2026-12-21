---
title: "Lab: the field of the Earth with a phone"
---

A compass shows the direction of the horizontal part of the field of the Earth, but not its size, and not the part that points down. The [magnetic sensor]{.idx key="phone!magnetic sensor of"} of a phone measures all three parts of $\mathbf{B}$. In this lab you measure the field of the Earth where you live: its horizontal part $H$, its downward part $Z$, its size $B$, and the **dip angle** $\delta$, the angle of the field below the horizontal. Then you compare them with the model of the field of the Earth.

## The sensor and its offset

The phone measures three components of $\mathbf{B}$ along its own axes (@fig:mag-phone-axes): $x$ to the right along the screen, $y$ up along the screen, and $z$ out of the screen. The app [phyphox]{.idx} [@staacks2018] shows them in microtesla and exports them as a table. The field that the sensor measures is the field of the Earth plus the field of the phone itself: the magnets of its speaker, the steel of its case and the currents in it. This second field turns with the phone, so in the frame of the phone it is a constant offset $\mathbf{B}_0$. The method of this lab separates the two. When the phone lies flat and turns about a vertical axis, the field of the Earth turns in the frame of the phone, and the offset does not (@fig:mag-phone-offset). The points $(B_x, B_y)$ then lie on a circle, with its centre at the offset and with the radius $H$ (@fig:mag-lab-circle).

::: figure fig:mag-phone-axes {fig=e1-07-phone-axes width=0.95}
(a) The axes of the sensor of a phone: $x$ to the right along the screen, $y$ up along the screen, and $z$ out of the screen. (b) The field of the Earth at a place in the north half of the Earth, seen from the east. It points north and down, at the dip angle $\delta$ below the horizontal. Its horizontal part is $H$ and its downward part is $Z$.
:::

::: figure fig:mag-phone-offset {fig=e1-07-phone-offset width=0.9}
Why the points lie on a circle, with the model field at Hanoi and the offset of @fig:mag-lab-circle. (a) Seen from above, the phone lies flat and turns counterclockwise in four steps of $90^\circ$. The horizontal part $H$ of the field of the Earth points north each time. (b) In the frame of the phone, the field of the Earth turns clockwise, and the offset $\mathbf{B}_0$ stays the same. The sensor reads the sum of $\mathbf{B}_0$ and the field of the Earth, drawn as $\mathbf{B}$ for position 1, so the four readings lie on the circle of radius $H$ about $\mathbf{B}_0$.
:::

## The lab

::: lab lab:mag-earth-field (The field of the Earth with a phone) {kind=home kit=phone}
*Goal.* Measure $H$, $Z$, $B$ and the dip angle $\delta$ of the field of the Earth at your home, and compare them with the model [IGRF-14]{.idx} [@beggan2026].

*Kit.* A phone with a magnetic sensor and the free app phyphox; a wooden or plastic table or a floor; a book or a sheet of paper to mark the place of the phone; a computer with a spreadsheet, or only the phone.

*Steps.*

1. Find a place at least $\qty{1}{m}$ from steel and from electric devices: radiators, steel furniture, the frame of a bed, loudspeakers, a computer, cables with large currents. Outdoors on a wooden bench is best. Take the phone out of any case with a magnet or a metal plate.
2. In phyphox, open the experiment "Magnetometer". Lay the phone flat, screen up, and draw its outline on the paper so that you can put it back in the same place.
3. Start a recording. Turn the phone slowly about a vertical axis, keeping it flat and in its outline as well as you can, through two full turns in about $\qty{30}{s}$. Stop the recording and export the data.
4. Put the phone back screen up and record for $\qty{10}{s}$ without moving it. Note the average of $B_z$; call it $B_{z,\mathrm{up}}$.
5. Turn the phone over, screen down, on the same spot, and record again for $\qty{10}{s}$. Note the average of $B_z$; call it $B_{z,\mathrm{down}}$.
6. Repeat steps 2 to 5 at two other spots at least $\qty{1}{m}$ apart.

::: safety
Keep strong magnets, such as neodymium magnets, at least $\qty{30}{cm}$ from the phone: a strong magnet can magnetise parts of the phone and change its offset. Small strong magnets can pinch the skin and break into sharp pieces. Keep them away from young children: two magnets that are swallowed can join through the wall of the gut and need surgery. Keep strong magnets away from people with a [pacemaker]{.idx}. Outdoors, choose a safe place away from traffic.
:::
:::

::: figure fig:mag-lab-circle {fig=e1-07-lab-circle width=0.95}
A computed example of the data of the lab, made from the model field at Hanoi, $H = \qty{38.8}{\mu T}$ and $Z = \qty{24.1}{\mu T}$, with an offset and a random scatter of $\qty{0.5}{\mu T}$ like that of a phone. It is not a measurement. (a) The points $(B_x, B_y)$ of two turns lie on a circle. Its centre, the cross, is the offset of the phone, and its radius is $H$. (b) $B_z$ against time. The phone lies screen up, and then screen down. The two levels are $B_{0z} - Z$ and $B_{0z} + Z$.
:::

## The analysis

*The horizontal part.* In the data of step 3, find the largest and smallest values of $B_x$ and of $B_y$. The centre of the circle is at their midpoints, and its radius is half their range:
$$ H \approx \frac{B_{x,\max} - B_{x,\min}}{2} \approx \frac{B_{y,\max} - B_{y,\min}}{2} . $$
The two values should agree to about $\qty{1}{\mu T}$. If they do not, the phone did not stay flat, or it moved close to a piece of steel. A plot of $B_y$ against $B_x$ shows this at once: the points should lie on a circle, as in panel (a) of @fig:mag-lab-circle. A better method fits a circle to all the points (@exr:mag-circle-fit).

*The downward part.* When the phone lies screen up, its $z$ axis points up, and it measures $B_{0z} - Z$, where $Z$ is the downward part of the field of the Earth and $B_{0z}$ is the offset. When the phone lies screen down, its $z$ axis points down, and it measures $B_{0z} + Z$ (@fig:mag-phone-flip). So
$$ Z = \frac{B_{z,\mathrm{down}} - B_{z,\mathrm{up}}}{2} , \qquad B_{0z} = \frac{B_{z,\mathrm{down}} + B_{z,\mathrm{up}}}{2} . $$
In the north half of the Earth $Z$ is positive: the field points down. In the south half it is negative.

::: figure fig:mag-phone-flip {fig=e1-07-phone-flip width=0.9}
Why turning the phone over separates $Z$ from the offset, with the numbers of @ex:mag-lab-analysis. The phone is seen from the side, with its screen as a thick line, and the arrows are the vertical parts of the fields, drawn to scale. The downward part $Z$ of the field of the Earth points down in both panels. The offset turns with the phone and points against its $z$ axis. (a) Screen up, the two point the same way, and $B_z = B_{0z} - Z = \qty{-54.1}{\mu T}$. (b) Screen down, they point opposite ways, and $B_z = B_{0z} + Z = \qty{-5.9}{\mu T}$.
:::

*The size and the dip.* The size of the field and the dip angle are
$$ B = \sqrt{H^2 + Z^2} , \qquad \tan\delta = \frac{Z}{H} . $$ {#eq:mag-dip}

*The uncertainty.* Take the mean of your three spots, and the half range of the three as the uncertainty. Steel in the walls and floors of a building can change the field by several microtesla, so the spread between spots is often larger than the noise of the sensor. Compute $B$ and $\delta$ at each spot from the $H$ and $Z$ of that spot, and then take their mean and half range. In this way the link between the errors of $H$ and $Z$, which come from the same sensor, is kept. The spread does not show the errors that are the same at all spots. An error in the scale of the sensor, the same on its three axes, changes $H$, $Z$ and $B$ by the same fraction, but not $\delta$, because $\tan\delta = Z/H$. A table that slopes by $1^\circ$ can change $\delta$ by up to $1^\circ$, so check it with a spirit level or with the phyphox experiment "Inclination".

::: example ex:mag-lab-analysis (An analysis with the numbers of @fig:mag-lab-circle)
The computed data of @fig:mag-lab-circle have $B_x$ from $\qty{-13.1}{\mu T}$ to $\qty{66.0}{\mu T}$ and $B_y$ from $\qty{-47.8}{\mu T}$ to $\qty{31.5}{\mu T}$, and the two levels of $B_z$ are $B_{z,\mathrm{up}} = \qty{-54.1}{\mu T}$ and $B_{z,\mathrm{down}} = \qty{-5.9}{\mu T}$. Find $H$, $Z$, $B$, $\delta$ and the offset.

From $B_x$, $H = (\qty{66.0}{\mu T} + \qty{13.1}{\mu T})/2 = \qty{39.55}{\mu T}$, and from $B_y$, $H = (\qty{31.5}{\mu T} + \qty{47.8}{\mu T})/2 = \qty{39.65}{\mu T}$, so $H = \qty{39.6}{\mu T}$. The offset has $B_{0x} = (\qty{66.0}{\mu T} - \qty{13.1}{\mu T})/2 = \qty{26.5}{\mu T}$ and $B_{0y} = (\qty{31.5}{\mu T} - \qty{47.8}{\mu T})/2 = \qty{-8.2}{\mu T}$, as large as the field of the Earth. Then $Z = (\qty{-5.9}{\mu T} + \qty{54.1}{\mu T})/2 = \qty{24.1}{\mu T}$ and $B_{0z} = (\qty{-5.9}{\mu T} - \qty{54.1}{\mu T})/2 = \qty{-30.0}{\mu T}$. By @eq:mag-dip, $B = \sqrt{(\qty{39.6}{\mu T})^2 + (\qty{24.1}{\mu T})^2} = \qty{46.4}{\mu T}$ and $\delta = \arctan(24.1/39.6) = 31.3^\circ$.

At Hanoi the model (`data/E1/igrf-site`) gives $\qty{38.79}{\mu T}$ for $H$, $\qty{24.11}{\mu T}$ for $Z$, $\qty{45.68}{\mu T}$ for $B$ and $31.86^\circ$ for $\delta$. The scatter of the points puts the extremes a little too far out, so $H$ comes out about $\qty{0.8}{\mu T}$ too large, and $\delta$ half a degree too small. A fit of a circle to all 600 points (@exr:mag-circle-fit) uses every point and not only the four extremes, and it gives $\qty{38.8}{\mu T}$ for $H$.
:::

## The comparison

Find the model values for your place in the table `data/E1/igrf-site/extract/sites.csv`, for 14 cities, or in the calculator of the NOAA National Centers for Environmental Information, which uses the same model. A careful measurement outdoors agrees with the model to about $\qty{1}{\mu T}$ and $1^\circ$. Indoors the difference is often larger, because of the steel of the building. The model gives the main field of the Earth, which comes from currents in the liquid iron of its core. It leaves out the fields of magnetic rocks of the crust and of currents high above the Earth, which add up to a few hundred nanotesla at most places. A difference much larger than this is the field of something near you.

The dip angle depends on the latitude. Near the [magnetic equator]{.idx} the field is horizontal, $\delta \approx 0$. Near the magnetic poles it points nearly straight down or up. In Hanoi it is about $32^\circ$, in London about $67^\circ$. A magnet at the centre of the Earth, a dipole, would give a dip that depends only on the magnetic latitude $\lambda_\mathrm{m}$, the latitude measured from the equator of the dipole (@fig:mag-igrf-dip). The 14 cities lie near this curve, but some lie more than $10^\circ$ from it. The field of the Earth is mostly a dipole, but not only a dipole: the flow of the liquid iron in the core adds fields of smaller scale. The same flow makes the field change slowly from year to year, so the model is renewed every five years. @exr:mag-igrf-dip finds the curve of the dipole and compares it with the table.

::: figure fig:mag-igrf-dip {fig=e1-07-igrf-dip width=0.75}
The dip angle $\delta$ of the model field IGRF-14 at the 14 cities of the table `data/E1/igrf-site`, against the magnetic latitude $\lambda_\mathrm{m}$ of each city. The dashed curve is the dip of the field of a dipole at the centre of the Earth. The cities lie near the curve, but up to $14^\circ$ from it, at Nairobi.
:::

## A second measurement: the field of a magnet

A Hall sensor on a small board measures fields from about $\qty{1}{mT}$ to $\qty{100}{mT}$, the fields near a magnet. A common sensor, the SS49E, has three pins: the supply of $\qty{5}{V}$, the ground, and an output that is about $\qty{2.5}{V}$ in zero field. A field $B$ at a right angle to the face of the sensor changes the output by $\Delta V = S_\mathrm{H}B$, where the sensitivity $S_\mathrm{H}$ is about $\qty{14}{mV/mT}$. The sign of $\Delta V$ gives the direction of the field. The field of the Earth gives less than $\qty{1}{mV}$. An Arduino reads the output in steps of $\qty{4.9}{mV}$, which is too coarse for weak fields, so a multimeter that shows steps of $\qty{1}{mV}$ at $\qty{2.5}{V}$ is better. A simple meter on its $\qty{20}{V}$ range shows steps of only $\qty{10}{mV}$.

Fix the sensor on a ruler with tape, and put a small disc magnet on the ruler, on the axis of the sensor. Note the output $V_0$ with the magnet more than $\qty{30}{cm}$ away. Then read the output $V$ with the magnet at the distances $z$ from $\qty{15}{mm}$ to $\qty{60}{mm}$, in steps of $\qty{5}{mm}$, and compute $\Delta V = V - V_0$. Keep the phone far away, as the safety box of the lab says. @fig:mag-hall-sensor shows the result of such a measurement, computed for a disc of neodymium magnet $\qty{10}{mm}$ across and $\qty{3}{mm}$ thick.

::: figure fig:mag-hall-sensor {fig=e1-07-hall-sensor width=0.95}
A computed example of the measurement with a Hall sensor, with a random scatter like that of a multimeter and an uncertainty of $\qty{0.5}{mm}$ in the distance. It is not a measurement. (a) The change $\Delta V$ of the output against the distance $z$ from the face of the magnet, on logarithmic scales. The solid curve is the field of the disc. Far from the magnet the points become parallel to the dashed line, which falls as $1/z^3$ like the field of a dipole. (b) $\Delta V$ against the field $B_\mathrm{model}$ that the model of the disc gives at each distance. The points lie on a line through the origin, and its slope is the sensitivity of the sensor.
:::

Two things show in the data. First, the field falls fast with the distance: from $\qty{15}{mm}$ to $\qty{60}{mm}$ it falls by a factor of about 46. Far from the magnet it falls nearly as $1/z^3$, as the field of a dipole does. A step of two in the distance, from $\qty{30}{mm}$ to $\qty{60}{mm}$, divides the field by 7.3, close to the $2^3 = 8$ of a pure $1/z^3$ law. Chapter 8 shows why. Second, near the magnet the uncertainty of the distance matters more than the noise of the meter, because the field changes fast there. The fit of panel (b) weights each point by its uncertainty and gives $S_\mathrm{H} = \qty{13.3(4)}{mV/mT}$, inside the range from $\qty{10}{mV/mT}$ to $\qty{17.5}{mV/mT}$ that the data sheet gives. This is only the random part of the uncertainty. The model field is in proportion to the remanence $B_\mathrm{r}$ of the magnet, a measure of the strength of its material (Chapter 9). For the common grade N42, $B_\mathrm{r}$ lies between $\qty{1.28}{T}$ and $\qty{1.32}{T}$, and this adds about $\qty{0.2}{mV/mT}$. The zero of $z$ matters more. The Hall element lies inside the case of the sensor, and an error of $\qty{0.5}{mm}$ in all the distances changes $S_\mathrm{H}$ by about $\qty{0.8}{mV/mT}$. Together the three parts give about $\qty{0.9}{mV/mT}$. With $S_\mathrm{H}$ known, the sensor is a calibrated meter of the field.

