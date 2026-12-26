---
title: "Lab: the field at home against IGRF"
---

A phone has a magnetometer chip that reads the field along three axes, and a compass app is built on it. So a phone can test @eq:lgd-igrf at your own place. Hanoi is the example here: the model gives a field of \qty{45.7}{\mu T}, and the dipole by itself gives \qty{31.4}{\mu T}. These are \qty{0.1}{\mu T} below the values of @sec:lgd-earth because the lab puts the city on the true, flattened Earth, and the maps put it on a sphere. A phone that reads to about a microtesla can tell the two apart.

## The model at the place

Hanoi lies at \qty{21.03}{°} N, \qty{105.85}{°} E. For a date late in 2026 the coefficients of 2025 move by their rates of change times $1.9$ years. @eq:lgd-igrf to degree 13 then gives, at the epoch 2026.9,
$$ X = \qty{38.77}{\mu T} , \qquad Y = \qty{-1.17}{\mu T} , \qquad Z = \qty{24.17}{\mu T} , $$ {#eq:lgd-lab-model}
so $H = \qty{38.79}{\mu T}$, $F = \qty{45.70}{\mu T}$, $D = \qty{-1.73}{°}$ and $I = \qty{31.93}{°}$. These are on the true, flattened shape of the Earth, at the height of the city. On the sphere $r = a$ of the maps, $Z$ would come out \qty{0.35}{\mu T} larger. Most of the difference comes from latitude. The angle at the centre of the Earth is \qty{0.13}{°} less than the latitude on a map, and $Z$ grows fast with latitude here.

The phone reads the field in its own axes (@fig:lgd-lab-setup). Hold the phone upright in front of you. Then $x$ points to the right edge of the screen, $y$ to its top, and $z$ out of the screen toward you. Lying flat with the screen up and its top to the north, the phone reads $(Y, X, -Z)$. The chip also adds an offset of its own. Magnets and steel parts inside the phone, and the calibration of the system, leave a few microtesla on each axis. This offset moves with the phone.

Three positions remove the offset. In A the phone lies screen up with its top to the north. In B it is turned half round on the spot, top to the south. Its $x$ and $y$ readings change sign, while the offset stays. In C it lies screen down with its top to the north, so $x$ and $z$ change sign. Then
$$ X = \tfrac{1}{2}(y_\mathrm{A} - y_\mathrm{B}) , \qquad Y = \tfrac{1}{2}(x_\mathrm{A} - x_\mathrm{B}) , \qquad Z = \tfrac{1}{2}(z_\mathrm{C} - z_\mathrm{A}) , $$ {#eq:lgd-lab-flips}
and the half sums give the offsets.

## The lab

::: lab lab:lgd-home-field (The field at home against the model) {kind=home kit=phone}
*Goal.* Measure the three parts of the field of the Earth at one place with a phone, free of the offset of the chip. Compare $F$, $H$, $Z$ and $I$ with @eq:lgd-lab-model, or with the model at your own place.

*Kit.* A phone with phyphox [@staacks2018] or another app that shows and records the three readings of the magnetometer in microtesla. A wooden stool or a plastic table, a stiff flat board about \qty{30}{cm} long, and a ruler or a book with a straight edge. A map on a phone or a computer that shows a straight street or wall near you.

*Set-up.* Work outdoors, in a park or a yard, at least \qty{5}{m} from cars, motorbikes, steel gates and lamp posts. Floors and walls of reinforced concrete, steel desks and radiators bend the field indoors by several microtesla. Take the phone out of any case that has a magnet, a metal plate or a stand. Put the board on the stool, and tape the ruler to it as a fence along one edge (@fig:lgd-lab-setup). Turn the board until the fence runs north and south. Line it up with a straight street or wall whose direction you read on the map; this is good to about \qty{2}{°}. Do not use the compass of the phone, since it reads the magnetometer that you want to test.

*Steps.*

1. Before you start, write down your prediction. Will the field at your place be closer to the model or to the dipole of @ex:lgd-earth-dipole?
2. Lay the phone on the board with its long edge against the fence. If its camera bulges at the back, rest the phone on a card with a hole for the camera. Check with the accelerometer that the parts of gravity along $x$ and $y$ are below \qty{0.17}{m/s^2}. That keeps the tilt under \qty{1}{°}.
3. Position A: screen up, top to the north. Record for \qty{10}{s} with your hands away, and note the mean of $x$, $y$ and $z$.
4. Position B: turn the phone half round against the same fence, screen up and top to the south. Record and note the means.
5. Position C: turn it over about its long axis, screen down and top to the north, still against the fence. Record and note the means.
6. Move the board \qty{30}{cm} to one side and repeat A. If the reading changes by more than \qty{0.5}{\mu T}, something nearby bends the field: move farther from it.
7. Work out $X$, $Y$ and $Z$ with @eq:lgd-lab-flips, and from them $H$, $F$, $D$ and $I$.

::: safety
Choose a place away from traffic, and do not stand in a road to line up the board.
:::
:::

::: figure fig:lgd-lab-setup {fig=f4-09-lab-setup width=1}
The set-up of the lab, seen from above. (a) The phone flat on a board, with a ruler as a fence along the north-south line. Its axes are $x$ to the right edge, $y$ to the top and $z$ out of the screen. (b) The three positions: A screen up with the top to the north, B turned half round, C turned over. The signs show which readings change between them.
:::

## Results

This page has no measured data set. The readings below are a sample made from the model with an offset of the chip of $(3.0, -1.5, 4.7)$ in microtesla. They also carry a tilt and a disturbance of the size a real run meets. A real run gives its own numbers.

| Position | $x$ ($\unit{\mu T}$) | $y$ ($\unit{\mu T}$) | $z$ ($\unit{\mu T}$) |
| --- | --- | --- | --- |
| A, screen up, top north | 2.0 | 36.7 | -20.2 |
| B, screen up, top south | 4.0 | -39.7 | -20.0 |
| C, screen down, top north | 4.2 | 36.5 | 29.6 |

@eq:lgd-lab-flips gives $X = \qty{38.2}{\mu T}$, $Y = \qty{-1.0}{\mu T}$ and $Z = \qty{24.9}{\mu T}$. So $H = \qty{38.21}{\mu T}$, $F = \qty{45.61}{\mu T}$, $I = \qty{33.09}{°}$ and $D = \qty{-1.5}{°}$. The half sums give the offset $(3.0, -1.5, 4.7)$ back. The readings of C along $x$ and $y$, $4.2$ and $36.5$, check the other two: they should be $-Y + 3.0 = 4.0$ and $X - 1.5 = 36.7$.

The strength agrees with the model to \qty{0.09}{\mu T}, or \qty{0.2}{\%} (@fig:lgd-lab-result). The parts do less well: $H$ is low by \qty{0.58}{\mu T} and $Z$ high by \qty{0.73}{\mu T}, so the inclination is high by \qty{1.2}{°}. The dipole by itself would give $F = \qty{31.4}{\mu T}$ and $I = \qty{22.5}{°}$, far outside these differences.

::: figure fig:lgd-lab-result {fig=f4-09-lab-result width=0.8}
The field in Hanoi from the sample readings of the lab, not from a measurement, against the model. For $H$, $Z$ and $F$ the dot is the sample, with a bar of \qty{0.7}{\mu T}. The accent mark is IGRF-14 to degree 13 at the epoch 2026.9, and the open mark is the dipole by itself. The phone sees the higher degrees: the dipole misses $F$ by \qty{14.3}{\mu T}.
:::

## What the lab shows

Why does $F$ agree better than its parts? A tilt of the board turns the frame of the phone, and a turn keeps the length of a vector. So a tilt of \qty{1}{°} moves $H$ and $Z$ by up to $F\sin\qty{1}{°} = \qty{0.8}{\mu T}$ in opposite senses but does not change $F$. The sample has exactly this pattern: $H$ low and $Z$ high, with $F$ right. The line to the north does not enter $H$, $Z$ or $F$ at all. It enters only $D$, and there an error of \qty{2}{°} in the line is an error of \qty{2}{°} in $D$. The model puts $D$ at \qty{-1.73}{°}, inside that error, so this set-up cannot measure the declination of Hanoi.

The flips cannot remove everything. They remove an offset that turns with the phone, but not an error in the scale of the chip. A scale off by \qty{1}{\%} moves $F$ by \qty{0.46}{\mu T}, and only a known field can find it. The system may also change its calibration while the phone turns, so a reading that jumps between positions should be taken again. The ground adds its own small field. Rocks and buried pipes give a few hundred nanotesla in most places, from degrees far above 13. A phone good to a microtesla tests the model to degree 13. It shows plainly that the field of the Earth is not a dipole.

::: check chk:lgd-compass-lab
1. In position A a phone reads $y = \qty{30.0}{\mu T}$, and in B it reads $y = \qty{-34.0}{\mu T}$. Find $X$ and the offset along $y$.
2. Why does a tilt of the board change $H$ and $Z$ but not $F$?
3. Why must the compass app not be used to line up the board?
:::
