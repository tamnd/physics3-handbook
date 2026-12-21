---
title: Paths from data
---

A real path comes as a list of points, not as a formula. A phone or a watch on a walk records a fix of its position every few seconds, and a barometer gives the height. The line integrals of this chapter become sums over the steps between the fixes, as in @eq:lsi-work-sum. Here we take a walk up Núi Bà Đen and compute its length and the work of gravity. We also see how the noise of the fixes changes the two results in different ways.

## A simulated walk on a real hill

The walk is simulated, on the real heights. The map is the SRTM height grid of Núi Bà Đen from @sec:grd-maps [@farr2007; @nasajpl2013; @tilezen2026]. A route runs from the plain in the south-east to the top, as a smooth curve through eight points of a real path on the hill. A walker moves along it at \qty{0.50}{m/s} on the map, and the true position is taken every \qty{10}{s}, 597 points in all. To make the data of a phone, the program adds to each true point a simulated GPS error of the size \qty{3.0}{m} that changes slowly, over about \qty{60}{s}. It also gives a simulated barometer height: the height of the map at the true point plus a noise of \qty{0.3}{m}, set to the map height at the start. All the readings of this section are simulated readings, not measurements of a real walk. @fig:lsi-srtm-track shows the route and the heights.

::: figure fig:lsi-srtm-track {fig=f3-07-srtm-track width=1}
A simulated walk up Núi Bà Đen. (a) The SRTM heights as grey shading, with contour lines every \qty{100}{m}, in km from the top, and the route of the walk (accent) from the start on the plain to the top. (b) The height against the distance along the route: from the map at the true points (grey line) and from the simulated barometer (dots, every tenth fix). The height goes from \qty{36.9}{m} to \qty{969}{m} over \qty{2.98}{km}.
:::

## The length of a track

The length of a path is the line integral of the length of each step, $\int_C \lvert \mathrm{d}\boldsymbol{\ell} \rvert$. For a list of points $\mathbf{r}_0, \mathbf{r}_1, \ldots, \mathbf{r}_n$ it becomes the sum of the straight steps,
$$ L \approx \sum_{i=1}^{n} \lvert \mathbf{r}_i - \mathbf{r}_{i-1} \rvert . $$ {#eq:lsi-track-length}
On the map, the true points of the walk give \qty{2.98}{km}. With the heights, the steps are a little longer, and the length along the ground is \qty{3.20}{km}. The GPS fixes give \qty{3.14}{km} on the map, 5.2 percent more than the true points. @fig:lsi-track-error shows why.

::: figure fig:lsi-track-error {fig=f3-07-track-error width=1}
The error of a GPS track. (a) A piece of the walk, \qty{300}{s} long: the true route with its points (grey) and the simulated GPS fixes (accent, joined). The fixes wander a few metres to each side of the route. (b) The length so far against the time, from the true points and from the fixes: \qty{2.98}{km} and \qty{3.14}{km} at the end.
:::

The errors do not cancel. A step of the true length $\Delta s$ along the route becomes a step with an error $\boldsymbol{\delta}$, the difference of the errors of its two fixes. The part of $\boldsymbol{\delta}$ along the route, $\delta_\parallel$, changes the length of the step by its own size, and its mean is zero. The part across the route, $\delta_\perp$, makes the step longer by $\sqrt{\Delta s^2 + \delta_\perp^2} - \Delta s \approx \delta_\perp^2/(2\Delta s)$, by @eq:ser-binomial, and this is never negative. With $\sigma_\delta$ the standard deviation of each part of $\boldsymbol{\delta}$, the mean step is longer by
$$ \frac{\Delta L}{L} \approx \frac{\sigma_\delta^2}{2\,\Delta s^2} . $$ {#eq:lsi-length-bias}
In the simulation two fixes \qty{10}{s} apart have errors that are close to each other, and $\sigma_\delta = \qty{1.66}{m}$. With $\Delta s = \qty{5.0}{m}$, @eq:lsi-length-bias gives 5.5 percent, near the 5.2 percent of the sum. More fixes do not help. Fixes every second give shorter steps and a larger error, by @eq:lsi-length-bias. A watch that smooths its fixes before it adds the steps gives a better length.

## The work of gravity along a track

The work of gravity is a line integral of a field with a potential. So it needs only the ends, by @eq:lsi-work-potential, and the sum of the steps collapses:
$$ W = -mg \sum_{i=1}^{n} (h_i - h_{i-1}) = -mg\,(h_n - h_0) . $$ {#eq:lsi-track-work}
Each noise of a height enters twice, once with each sign, and cancels, except at the two ends. This is the opposite of the length, where each noise adds.

::: example ex:lsi-track-work (The work of the climb)
For the simulated walk, find the work of gravity on a walker of \qty{70}{kg}, from the map heights and from the simulated barometer. Then compare the total climb, the sum of the rises of the steps that go up, from the two sources.

*Estimate.* The rise is about \qty{900}{m}, so $W \approx -\qty{700}{N} \times \qty{900}{m} \approx \qty{-630}{kJ}$.

*Work.* The map gives the rise $\qty{969}{m} - \qty{36.9}{m} = \qty{932.1}{m}$, and by @eq:lsi-track-work, with $g = \const{g}$, $W = -(\qty{70}{kg})(\const{g})(\qty{932.1}{m}) = \qty{-640.1}{kJ}$. The barometer gives the rise \qty{931.6}{m} and the work \qty{-639.7}{kJ}. The two differ by 0.05 percent.

*Climb.* The route goes down in a few places, so the true total climb is \qty{946.2}{m}, with \qty{14.1}{m} of descent. The barometer gives a total climb of \qty{957.2}{m} and a descent of \qty{25.6}{m}. Its noise adds \qty{11}{m} to each, and the difference, the net rise, stays the same.

*Check.* A sum of only the positive steps, as a total climb, takes the noise up and never down, as the length does. The net rise, a line integral of a gradient, does not.
:::

Apps report the total climb, and it depends on the noise and on the rate of the readings in the same way as the length. The work of gravity, the drop of the potential energy, comes from the two ends, and the noise of the steps between them cancels.

::: check chk:lsi-paths-data
1. Three fixes of a walk are $(0, 0)$, $(\qty{30}{m}, \qty{40}{m})$ and $(\qty{60}{m}, \qty{80}{m})$. Find the length of the track.
2. A barometer reads \qty{12.0}{m}, \qty{12.4}{m}, \qty{12.1}{m} and \qty{12.5}{m} on four fixes. Find the net rise and the total climb.
3. Why does a track with more noise give a longer length but the same work of gravity?
:::
