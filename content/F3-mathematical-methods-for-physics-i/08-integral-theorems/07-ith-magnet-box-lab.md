---
title: "Lab: the flux out of a box"
---

In the last section the net flux had to be zero, because the model was built that way. A real magnet knows nothing of the model, and you can test the law on it with your phone. A phone that lies flat on a face of a box reads the field along the outward normal. Read it on a grid on each face, multiply each reading by the area of its cell, and add, as in @sec:ith-gauss-theorem. For a magnet in the box the sum should be zero (@sec:ith-no-monopoles, @fig:ith-lab-setup).

::: figure fig:ith-lab-setup {fig=f3-08-lab-setup width=1}
(a) A closed cardboard box of side \qty{10}{cm} with a disc magnet on a cork inside, off the centre and tilted by about 30°. Each face has 5 by 5 grid points, the centres of cells of \qty{2}{cm}. The phone lies flat on top, screen up, with its sensor mark (accent) on a grid point. (b) Finding the sensor: the size of the field as the magnet, held flat \qty{4}{cm} away, moves along the phone. For a point dipole it peaks at \qty{781}{\mu T} over the sensor and halves \qty{26.9}{mm} to each side. The Earth adds up to \qty{50}{\mu T}; the middle of the two half points (accent) marks the sensor.
:::

::: lab lab:ith-magnet-box (The flux of a magnet out of a box) {kind=home kit=phone}
*Goal.* Measure the flux of the field of a magnet out through each face of a closed box, add the six fluxes, and decide whether the sum agrees with zero.

*Kit.* A phone with a magnetometer and the app phyphox [@staacks2018] (experiment "Magnetometer"). A neodymium disc magnet about \qty{10}{mm} across and \qty{3}{mm} thick, or a ferrite button magnet (not a flexible fridge-magnet sheet). A closed cardboard box of side about \qty{10}{cm}, a cork, glue, tape, a ruler and a pencil.

*Steps.*

1. Find the sensor. Move the magnet slowly along the back of the phone, flat and about \qty{4}{cm} away, and watch the size of the field. The sensor lies behind the middle of the two places where the size is half its peak. Do the same across the phone, and mark the place on tape.
2. On each face draw a grid of 25 cells of \qty{2}{cm} and mark their centres. Name the faces by their outward normals, $+x$ to $-z$, as in @fig:ith-opening.
3. With the magnet at least \qty{1}{m} away and no steel near, lay the phone on the empty box, screen up, with the mark on the centre of the top face. Note 20 readings of the $z$ component, with each face on top in turn, at the same place.
4. Glue the cork inside the box, off the centre, tape the magnet on it with its axis tilted by about 30°, and close the box.
5. With each face on top in turn, lay the phone with the mark on each of the 25 points and note the $z$ component: 150 readings in all.
6. Take the magnet out and repeat the 20 readings on $+z$. If their mean differs from that of step 3 by more than about \qty{0.3}{\mu T} (two errors of a mean), the phone has changed its offset; do the run again.

With the screen up the phone reads $\mathbf{B}\cdot\hat{\mathbf{n}}$. Keep the magnet more than \qty{3}{cm} from each face, so that the field at the sensor stays below about \qty{1300}{\mu T}, within its range of one to a few thousand microtesla.

::: safety
A neodymium magnet is strong for its size. Two of them, or one and a steel tool, snap together: they pinch the skin and can break into sharp pieces. Keep magnets away from pacemakers, bank cards and small children, who can swallow them. Handle one magnet at a time, keep a second magnet and steel tools off the bench, and slide a magnet off steel rather than pull it. Do not put the magnet on the phone itself; keep it at least \qty{3}{cm} away, because a strong magnet can magnetise parts of the phone and shift its readings.
:::
:::

## The analysis

*Simulated readings.* The readings below are simulated readings, not a measurement. They come from a point dipole of \qty{0.25}{A.m^2} (a neodymium disc of \qty{10}{mm} by \qty{3}{mm}) at (1.5, 0.5, −1.0) cm from the centre. It is tilted by 30° from $+z$ toward $+x$, as in @fig:ith-opening. Each reading is taken \qty{4}{mm} outside the face, where the sensor sits. The Earth, \qty{50}{\mu T} at 60° below the horizontal, adds \qty{-43.30}{\mu T}. Each reading has a random error of \qty{0.5}{\mu T}, is rounded to \qty{0.1}{\mu T}, and is taken a random \qty{2}{mm} off its point in each direction. The program of @fig:ith-lab-results makes them with a fixed seed; use your own numbers.

*The background.* The 20 readings at the centre of $+z$ have the mean \qty{-43.18}{\mu T} and the standard deviation $\sigma = \qty{0.57}{\mu T}$, the noise of one reading. The six face means lie between \qty{-43.40}{\mu T} and \qty{-43.14}{\mu T}, within two errors of a mean, $\sigma/\sqrt{20} = \qty{0.13}{\mu T}$. Take the mean of each face away from its readings. If you skip this step, the net flux comes out as \qty{-2.61}{\mu Wb}.

*The face fluxes.* By the midpoint rule of @sec:itg-numerical, with the cell area $\Delta A = \qty{4}{cm^2}$, a face has the flux
$$ \Phi \approx \sum_{i=1}^{25} (\mathbf{B}\cdot\hat{\mathbf{n}})_i\,\Delta A . $$
On the face $-z$ the readings less the background add up to \qty{-3181.8}{\mu T}, so its flux is \qty{-1.273}{\mu Wb}. The table gives each face on the full grid and on the coarse grid of every second point, with the three parts of its uncertainty, in microwebers.

| Face | Full grid | Coarse grid | Noise | Place | Grid | Total |
| --- | --- | --- | --- | --- | --- | --- |
| $+x$ | 0.932 | 0.942 | 0.002 | 0.039 | 0.003 | 0.039 |
| $-x$ | -0.278 | -0.256 | 0.002 | 0.006 | 0.007 | 0.010 |
| $+y$ | 0.015 | 0.003 | 0.002 | 0.016 | 0.004 | 0.016 |
| $-y$ | -0.005 | 0.004 | 0.002 | 0.009 | 0.003 | 0.010 |
| $+z$ | 0.594 | 0.542 | 0.002 | 0.010 | 0.018 | 0.020 |
| $-z$ | -1.273 | -1.236 | 0.002 | 0.034 | 0.012 | 0.036 |
| net | -0.013 | -0.002 | 0.004 | 0.056 | 0.023 | 0.061 |

*The uncertainty.* Each part is found face by face, and the six faces add in quadrature. The place of the sensor is the largest part.

- The noise. The sum of 25 readings has the error $5\sigma$, so $5\sigma\,\Delta A = \qty{0.0011}{\mu Wb}$. The error of the background adds \qty{0.13}{\mu T} times the area of the face, \qty{0.0013}{\mu Wb}.
- The place. A shift of the sensor changes a reading by the gradient along the face times the shift. Near the middle of $-z$ the gradient, from the readings on each side of a point, is about \qty{110}{\mu T} per centimetre. A shift of \qty{2}{mm} then gives about \qty{20}{\mu T}. Each point gives this times $\Delta A$, added in quadrature.
- The grid. Each point of a grid stands for a part of the face. On the coarse grid the outer points are not in the middle of their parts, so its error is several times that of the full grid. We take a third of the difference of the two sums as the grid part. This is rough and mostly generous: in the model it is two to five times the true error.

::: figure fig:ith-lab-results {fig=f3-08-lab-results width=1}
Simulated readings of @lab:ith-magnet-box. (a) The flux out of each face on the full grid (dots, with the error bars of the total uncertainty) and on the coarse grid (open circles). The net flux \qty{-0.013(61)}{\mu Wb} (accent) meets the line of zero within its error bar. (b) The three parts of the uncertainty of the net flux: the noise \qty{0.004}{\mu Wb}, the place of the sensor \qty{0.056}{\mu Wb} and the grid \qty{0.023}{\mu Wb}.
:::

*The result.* The net flux is \qty{-0.013(61)}{\mu Wb}, a fifth of an uncertainty from zero: the sum agrees with zero. The single face $-z$ has \qty{-1.273(36)}{\mu Wb}, 35 uncertainties from zero. The faces let out \qty{1.542}{\mu Wb} and take in \qty{1.555}{\mu Wb}.

*Check.* In the model the fluxes through squares \qty{4}{mm} outside the faces are 0.930, $-0.263$, 0.015, 0.012, 0.578 and $-1.263$ microwebers, each within two uncertainties of the measured one. Their largest field is \qty{604}{\mu T}.

*What the lab shows.* The net flux is zero within \qty{0.06}{\mu Wb}, while one face carries \qty{1.27}{\mu Wb}: this is @eq:ith-no-monopoles-integral for one box. It does not test $\nabla\cdot\mathbf{B} = 0$ at a point, since a north and a south monopole side by side would also give zero. The lab of Chapter 6 finds the divergence point by point, and the divergence theorem ties it to this box. Together the two labs are the first half of the milestone of the volume. @exr:ith-lab-earth, @exr:ith-lab-touch and @exr:ith-lab-grid take the lab further.
