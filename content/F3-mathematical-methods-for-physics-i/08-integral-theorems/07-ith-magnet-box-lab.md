---
title: "Lab: the flux out of a box"
---

@sec:ith-no-monopoles says that the flux of the magnetic field out of each closed surface is zero, and the model of @fig:ith-opening shows it for a magnet in a box. This lab makes the same sum from readings. Lay a phone flat on a face of the box, and its magnetometer reads the field along the axis out of the screen, the component along the outward normal. Read it on a grid on each face and add up the field times the area of each cell, as in @sec:ith-gauss-theorem (@fig:ith-lab-setup).

::: figure fig:ith-lab-setup {fig=f3-08-lab-setup width=1}
(a) A closed cardboard box of side \qty{10}{cm} with a disc magnet inside, taped on a cork off the centre and tilted by about 30°. Each face carries a grid of 5 by 5 points, the centres of cells of \qty{2}{cm}. The phone lies flat on the top face, screen up, with the mark of its sensor (accent) on a grid point. (b) Finding the sensor: the size of the field of the magnet, held flat \qty{4}{cm} from the sensor, as it moves along the phone. In the model of a point dipole the size peaks at \qty{781}{\mu T} over the sensor and falls to half \qty{26.9}{mm} to each side. The field of the Earth adds up to \qty{50}{\mu T} to a real reading; the middle of the two half points (accent) marks the sensor.
:::

::: lab lab:ith-magnet-box (The flux of a magnet out of a box) {kind=home kit=phone}
*Goal.* Measure the flux of the field of a magnet out through each face of a closed box, add the six fluxes, and decide whether the sum agrees with zero.

*Kit.* A phone with a magnetometer and the app phyphox [@staacks2018], whose experiment "Magnetometer" shows the field along the three axes of the phone. A neodymium disc magnet about \qty{10}{mm} across and \qty{3}{mm} thick, or a ferrite button magnet (not a flexible fridge-magnet sheet). A closed cardboard box of side about \qty{10}{cm}, a cork, glue, tape, a ruler and a pencil.

*Steps.*

1. Find the sensor, which sits at one point inside the phone. Hold the phone upright, screen toward you, and move the magnet slowly along its back, flat and about \qty{4}{cm} away, while you watch the size of the field. The sensor lies behind the middle of the two places where the size is half of its largest value. Do the same across the phone, and mark the place on a strip of tape on the back.
2. On each face draw lines \qty{2}{cm} apart, so that it has 25 cells, and mark the centre of each cell. Name the faces by their outward normals, $+x$ to $-z$, as in @fig:ith-opening.
3. With the magnet at least \qty{1}{m} away and no steel near, put the empty box on the table with the face $+z$ on top. Lay the phone on it, screen up, with the mark on the centre point, and note 20 readings of the $z$ component. Turn the box so that each face in turn is on top, at the same place, and do the same.
4. Glue the cork inside the box, off the centre, tape the magnet on it with its axis tilted by about 30°, and close the box.
5. With a face on top, lay the phone on it with the mark on each of the 25 points in turn, and note the $z$ component. Turn the box and read the next face, until you have all 150 readings.
6. Take the magnet out of the box and repeat the 20 readings on $+z$. If their mean differs from that of step 3 by more than about \qty{0.3}{\mu T} (two errors of a mean), the phone has changed its offset; do the run again.

The $z$ axis of the phone points out of the screen, so with the screen up its reading is $\mathbf{B}\cdot\hat{\mathbf{n}}$ on each face. The place and the tilt of the magnet need not be exact. Keep the magnet more than \qty{3}{cm} from each face, so that the field at the sensor stays below about \qty{1300}{\mu T}. The range of the sensor is from one to a few thousand microtesla, depending on the phone. In the model below the largest field is \qty{604}{\mu T}.

::: safety
A neodymium magnet is strong for its size. Two of them, or one and a steel tool, snap together: they pinch the skin and can break into sharp pieces. Keep magnets away from pacemakers, bank cards and small children, who can swallow them. Handle one magnet at a time, keep a second magnet and steel tools off the bench, and slide a magnet off steel rather than pull it. Do not put the magnet on the phone itself; keep it at least \qty{3}{cm} away, because a strong magnet can magnetise parts of the phone and shift its readings.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed for a point dipole of the moment \qty{0.25}{A.m^2}, about that of a neodymium disc of \qty{10}{mm} by \qty{3}{mm}, placed at (1.5, 0.5, −1.0) cm from the centre of the box and tilted by 30° from $+z$ toward $+x$, as in @fig:ith-opening. The sensor lies \qty{4}{mm} in from the back of the phone, so each reading is taken \qty{4}{mm} outside the face. The field of the Earth is \qty{50}{\mu T} at 60° below the horizontal, so a phone lying flat reads \qty{-43.30}{\mu T} of it. Each reading has a random error of \qty{0.5}{\mu T} and is rounded to \qty{0.1}{\mu T}, and the sensor sits off each grid point by a random \qty{2}{mm} in each direction along the face. The program of @fig:ith-lab-results makes the readings with a fixed random seed. Make your own runs and use your own numbers.

*The background.* The 20 readings at the centre of the face $+z$ have the mean \qty{-43.18}{\mu T} and the standard deviation $\sigma = \qty{0.57}{\mu T}$, the noise of one reading. The means of the six faces lie between \qty{-43.40}{\mu T} and \qty{-43.14}{\mu T}, within two errors of a mean, $\sigma/\sqrt{20} = \qty{0.13}{\mu T}$: the phone keeps its place in the room while the box turns. Take the mean of each face away from each reading on that face. Without this step the net flux comes out \qty{-2.61}{\mu Wb}.

*The face fluxes.* By the midpoint rule of @sec:itg-numerical, the flux of a face is the sum of its readings times the area of a cell, $\Delta A = \qty{4}{cm^2}$:
$$ \Phi \approx \sum_{i=1}^{25} (\mathbf{B}\cdot\hat{\mathbf{n}})_i\,\Delta A . $$
On the face $-z$ the readings less the background run from \qty{16.1}{\mu T} at a corner to \qty{-496.0}{\mu T} under the magnet and add up to \qty{-3181.8}{\mu T}, so the flux is \qty{-1.273}{\mu Wb}. The table gives each face on the full grid and on the coarse grid of every second point, with the three parts of its uncertainty, in microwebers.

| Face | Full grid | Coarse grid | Noise | Place | Grid | Total |
| --- | --- | --- | --- | --- | --- | --- |
| $+x$ | 0.932 | 0.942 | 0.002 | 0.039 | 0.003 | 0.039 |
| $-x$ | -0.278 | -0.256 | 0.002 | 0.006 | 0.007 | 0.010 |
| $+y$ | 0.015 | 0.003 | 0.002 | 0.016 | 0.004 | 0.016 |
| $-y$ | -0.005 | 0.004 | 0.002 | 0.009 | 0.003 | 0.010 |
| $+z$ | 0.594 | 0.542 | 0.002 | 0.010 | 0.018 | 0.020 |
| $-z$ | -1.273 | -1.236 | 0.002 | 0.034 | 0.012 | 0.036 |
| net | -0.013 | -0.002 | 0.004 | 0.056 | 0.023 | 0.061 |

*The uncertainty.* Each part is found for each face, and the parts of the six faces add in quadrature for the net flux.

- The noise. The sum of 25 readings has the error $5\sigma$, which gives $5\sigma\,\Delta A = \qty{0.0011}{\mu Wb}$. The error of the background, in all 25 readings, adds \qty{0.13}{\mu T} times the area of the face, \qty{0.0013}{\mu Wb}.
- The place. A shift of the sensor changes the reading by the gradient of the field along the face times the shift. Find the gradient at each point from the readings on each side of it. Near the middle of the face $-z$ it reaches about \qty{110}{\mu T} per centimetre, so a shift of \qty{2}{mm} changes a reading by about \qty{20}{\mu T}. Each point gives this error times $\Delta A$, added in quadrature.
- The grid. In the coarse sum each of the nine points stands for the part of the face nearest to it. That is a square of \qty{3}{cm} at a corner, a strip of \qty{3}{cm} by \qty{4}{cm} at an edge, and a square of \qty{4}{cm} in the middle. The coarse grid has twice the step, and its outer points do not sit at the middles of their strips. So it is not a midpoint rule, and its error is several times that of the full grid. A third of the difference of the two sums is then a rough and mostly generous estimate of the grid part. In the model without noise it is two to five times the true error of the full grid, whose net error is only \qty{0.004}{\mu Wb}.

The place of the sensor is the largest part: the phone reads the field well, but not exactly where you think.

::: figure fig:ith-lab-results {fig=f3-08-lab-results width=1}
Simulated readings of @lab:ith-magnet-box. (a) The flux out of each face on the full grid (dots, with the error bars of the total uncertainty) and on the coarse grid (open circles). The net flux \qty{-0.013(61)}{\mu Wb} (accent) meets the line of zero within its error bar. (b) The three parts of the uncertainty of the net flux: the noise \qty{0.004}{\mu Wb}, the place of the sensor \qty{0.056}{\mu Wb} and the grid \qty{0.023}{\mu Wb}.
:::

*The result.* The net flux out of the box is \qty{-0.013(61)}{\mu Wb}, a fifth of an uncertainty from zero: the sum agrees with zero. A single face does not. The face $-z$ has \qty{-1.273(36)}{\mu Wb}, 35 uncertainties from zero. The faces let out \qty{1.542}{\mu Wb} in all and take in \qty{1.555}{\mu Wb}, so the net flux is zero to within about four percent of the flux that passes through the box.

*Check.* The model gives the fluxes through the six squares \qty{4}{mm} outside the faces as 0.930, $-0.263$, 0.015, 0.012, 0.578 and $-1.263$ microwebers. Each measured flux is within two uncertainties of these. They are 5 to 10 percent smaller than those of @fig:ith-opening, because the sensor is farther from the magnet. The squares leave thin strips open along the edges of the box, but in the model the net flux of the squares is only \qty{0.010}{\mu Wb}. The largest field on them is \qty{604}{\mu T}, far below the range of the sensor. The units: a tesla times a square metre is a weber.

*What the lab shows.* The net flux of a magnet out of a closed box is zero within \qty{0.06}{\mu Wb}, while one face carries \qty{1.27}{\mu Wb}. This is @eq:ith-no-monopoles-integral for one box, the integral form of $\nabla\cdot\mathbf{B} = 0$. It does not test the law at a point: a north and a south monopole side by side in the box would also give zero. The law at a point needs small boxes, and a sensor placed to \qty{2}{mm} cannot make one much smaller than a few centimetres. The lab of Chapter 6 maps the field of a magnet in a plane with the same phone and finds its divergence at each point from differences. The divergence theorem ties that map to this box, and together they are the first half of the milestone of the volume. @exr:ith-lab-earth asks what the field of the Earth does to the sum, @exr:ith-lab-touch puts the magnet against a face, and @exr:ith-lab-grid makes the grid finer.
