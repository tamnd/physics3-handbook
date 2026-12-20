---
title: Constants and data
---

The volume takes every constant from one file, `constants.yaml` in the source of the book, and the text does not type a constant by hand. The back matter prints the table of the constants that the volume uses, from the same file. This page says where the values come from, which value of $g$ the volume uses, and the rules for numbers and for data.

## Where the constants come from

- The SI of 2019, in the 9th edition of the SI Brochure. It fixes seven constants as exact numbers, among them the speed of light $c$ and the Planck constant $h$. The second, the metre and the kilogram follow from them. A length or a time in this volume has no error from the definition of its unit.
- The CODATA adjustment of 2022, for the measured constants. In mechanics the main one is the constant of gravitation $G$. Its relative standard uncertainty is about 2 parts in 100 000, larger than that of any other constant of the volume. Chapter 11 tells how Cavendish first measured it.
- The IAU, for astronomy: the astronomical unit, fixed as an exact number of metres in 2012, and the nominal values of 2015 for the Earth and the Sun. The product $GM$ of the Earth comes from the orbits of satellites, and it is known to about 2 parts in $10^9$, far better than $G$ or $M$. So the volume uses $GM$ and not $M$ wherever it can.

Each value names its source and its version, as "CODATA 2022". When a new adjustment appears, one change to `constants.yaml` updates the whole volume, and the list of changes says so.

## The acceleration of free fall

Two values of $g$ appear in the volume. The standard value $g_\mathrm{n}$ is a convention, fixed by the General Conference on Weights and Measures in 1901. It is exact, and it defines units such as the kilogram-force. The local value of $g$ is a measurement, and it changes from place to place.

@fig:m1-g-latitude shows the largest change, with latitude. The Earth turns, and its shape is flat at the poles, so $g$ at sea level grows from the equator to the poles. The model of the Earth in the WGS 84 system, the system of satellite positions, gives $g$ at sea level at the latitude $\lambda$:

$$ g(\lambda) = g_\mathrm{e}\,\frac{1 + k\sin^2\lambda}{\sqrt{1 - e^2\sin^2\lambda}} $$

Here $g_\mathrm{e} = 9.7803253359$ m/s² is the value at the equator, $k = 0.00193185265241$, and $e^2 = 0.00669437999013$ is the square of the eccentricity of the model Earth. Chapter 11 derives the size of the change from the rotation and the shape of the Earth.

::: figure fig:m1-g-latitude {fig=m1-00-g-latitude width=0.95}
The acceleration of free fall at sea level against latitude, from the WGS 84 model of the Earth. It grows by about 0.5 percent from the equator to the poles. The curve meets the standard value $g_\mathrm{n}$ near 45 degrees. Hanoi is at 21.0 degrees, Ho Chi Minh City at 10.8 degrees and Paris at 48.9 degrees.
:::

The value also falls with height, by about 3.1 µm/s² for each metre that you go up, and it changes a little with the rocks below you. For a lab in a house these changes are smaller than the uncertainty of a phone. Use the formula for your latitude when you compare a lab with an accepted value: it gives 9.787 m/s² in Hanoi and 9.782 m/s² in Ho Chi Minh City.

A problem gives the value of $g$ that it uses. When it does not, use 9.81 m/s².

## Numbers

- Each number has its SI unit, with a space between the number and the unit: 9.81 m/s², 384 400 km. Groups of three digits have a space, not a comma.
<!-- phb:allow U008 an example of a result with its uncertainty, not the constant g_n -->
- A measured result has its standard uncertainty. The volume writes it in brackets after the last digits: 9.807(3) m/s² means 9.807 m/s² with a standard uncertainty of 0.003 m/s². The uncertainty has one or two significant digits, and the result stops at the same place.
- A worked example keeps all the digits until the end and rounds once, at the last step.
- A result is compared with an accepted value by its distance from that value in units of its uncertainty $u$, as @fig:m1-compare shows. Within 2 $u$, the two agree. Beyond 3 $u$, look for an error in the method before you claim a new result.

::: figure fig:m1-compare {fig=m1-00-compare width=1.0}
Three results of a pendulum lab in Hanoi, each with its standard uncertainty $u$, against the accepted value. Result A agrees. Result B is precise, but it lies 6 $u$ away: the method has an error to find, such as a length measured to the wrong point. Result C agrees, but its uncertainty is so large that the agreement says little.
:::

F2 Measurement and Uncertainty, read beside this volume, gives the full method: the sources of uncertainty, how they combine, and how to fit a line. At school, S23 Experiments and Data gives the first steps.

## Data

The data labs use the data of real experiments and observations. Examples are the Apollo 15 hammer and feather, the splits of a 100 m race and the first stage of the Saturn V. Others are the spin-down of the Crab pulsar, the measurements of Cavendish [@cavendish1798] and the orbit of Mars. Each data set is in the folder `data/M1/` of the source. With it are a program that fetches it from its source, a checksum and its licence. Also with it are the way to cite it and the part that the lab uses. A lab names its data set, so that you can find it.

Keep your own data in the same way. Save the raw file of each run with the date and the conditions. Do the analysis on a copy, and keep the program or the spreadsheet that did it.
