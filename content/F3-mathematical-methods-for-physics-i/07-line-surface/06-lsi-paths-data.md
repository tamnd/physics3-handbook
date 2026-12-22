---
title: Paths from data
---

A watch often tells you that you walked farther than the map says, and nothing is wrong with the watch. A real path comes as a list of points, not as a formula. The watch records a fix of its position every few seconds, and a barometer gives the height. The line integrals of this chapter become sums over the steps between the fixes, as in @eq:lsi-work-sum. In this section we take a walk up Núi Bà Đen and compute its length and the work of gravity. The noise of the fixes spoils the length, and it leaves the work almost untouched.

## A simulated walk on a real hill

The walk is simulated, but the hill is real. The map is the SRTM height grid of Núi Bà Đen from @sec:grd-maps [@farr2007; @nasajpl2013; @tilezen2026]. A route runs from the plain in the south-east to the top, as a smooth curve through eight points of a real path on the hill. A walker moves along it at \qty{0.50}{m/s} on the map, and the true position is taken every \qty{10}{s}, 597 points in all. Then the program makes the data of a phone. To each true point it adds a simulated GPS error of the size \qty{3.0}{m} that changes slowly, over about \qty{60}{s}. The simulated barometer gives the height of the map at the true point plus a noise of \qty{0.3}{m}, and it is set to the map height at the start. All the readings of this section are simulated readings, not measurements of a real walk. @fig:lsi-srtm-track shows the route and the heights.

::: figure fig:lsi-srtm-track {fig=f3-07-srtm-track width=1}
A simulated walk up Núi Bà Đen. (a) The SRTM heights as grey shading, with contour lines every \qty{100}{m}, in km from the top, and the route of the walk (accent) from the start on the plain to the top. (b) The height against the distance along the route: from the map at the true points (grey line) and from the simulated barometer (dots, every tenth fix). The height goes from \qty{36.9}{m} to \qty{969}{m} over \qty{2.98}{km}.
:::

## The length of a track

The length of a path is the line integral of the length of each step, $\int_C \lvert \mathrm{d}\boldsymbol{\ell} \rvert$. For a list of points $\mathbf{r}_0, \mathbf{r}_1, \ldots, \mathbf{r}_n$ it becomes the sum of the straight steps,
$$ L \approx \sum_{i=1}^{n} \lvert \mathbf{r}_i - \mathbf{r}_{i-1} \rvert . $$ {#eq:lsi-track-length}
On the map, the true points of the walk give \qty{2.98}{km}. The slope makes the steps a little longer, and the length along the ground is \qty{3.20}{km}. We compare lengths on the map. There the GPS fixes give \qty{3.14}{km}, 5.2 percent more than the true points. @fig:lsi-track-error shows why.

::: figure fig:lsi-track-error {fig=f3-07-track-error width=1}
The error of a GPS track. (a) A piece of the walk, \qty{300}{s} long: the true route with its points (grey) and the simulated GPS fixes (accent, joined). The fixes wander a few metres to each side of the route. (b) The length so far against the time, from the true points and from the fixes: \qty{2.98}{km} and \qty{3.14}{km} at the end.
:::

You might expect the errors to cancel, because a fix lies to the left of the route as often as to the right. They do not. A step to the side makes the track longer, whichever side it goes to. Let a step have the true length $\Delta s$ along the route, and let $\boldsymbol{\delta}$ be its error, the difference of the errors of its two fixes. The part along the route, $\delta_\parallel$, makes the step longer or shorter, and its mean is zero. The part across the route, $\delta_\perp$, makes the step longer by $\sqrt{\Delta s^2 + \delta_\perp^2} - \Delta s \approx \delta_\perp^2/(2\Delta s)$, by @eq:ser-binomial, and this is never negative. With $\sigma_\delta$ the standard deviation of each part of $\boldsymbol{\delta}$, the mean step is longer by
$$ \frac{\Delta L}{L} \approx \frac{\sigma_\delta^2}{2\,\Delta s^2} . $$ {#eq:lsi-length-bias}
In the simulation two fixes \qty{10}{s} apart have errors that are close to each other, and $\sigma_\delta = \qty{1.66}{m}$. With $\Delta s = \qty{5.0}{m}$, @eq:lsi-length-bias gives 5.5 percent, near the 5.2 percent of the sum. More fixes make it worse: with a fix every second the steps $\Delta s$ are shorter, and the error is larger. A watch that smooths its fixes before it adds the steps gives a better length.

## The work of gravity along a track

For the work of gravity the same noise does almost no harm. Gravity has a potential, so its work needs only the two ends, by @eq:lsi-work-potential. You can see this in the sum over the steps:
$$ W = -mg \sum_{i=1}^{n} (h_i - h_{i-1}) = -mg\,(h_n - h_0) . $$ {#eq:lsi-track-work}
Each height between the ends enters twice, once with a plus sign and once with a minus sign, and its noise goes away with it. Only the noise of the first and the last height is left. In the length, every step adds its own.

::: example ex:lsi-track-work (The work of the climb)
For the simulated walk, find the work of gravity on a walker of \qty{70}{kg}, from the map heights and from the simulated barometer. Then compare the total climb from the two sources. The total climb is the sum of the rises over the steps that go up.

*Estimate.* The rise is about \qty{900}{m}, so $W \approx -\qty{700}{N} \times \qty{900}{m} \approx \qty{-630}{kJ}$.

*Work.* The map gives the rise $\qty{969}{m} - \qty{36.9}{m} = \qty{932.1}{m}$, and by @eq:lsi-track-work, with $g = \const{g}$, $W = -(\qty{70}{kg})(\const{g})(\qty{932.1}{m}) = \qty{-640.1}{kJ}$. The barometer gives the rise \qty{931.6}{m} and the work \qty{-639.7}{kJ}. The two differ by 0.05 percent.

*Climb.* The route goes down in a few places, so the true total climb is \qty{946.2}{m}, with \qty{14.1}{m} of descent. The barometer gives a total climb of \qty{957.2}{m} and a descent of \qty{25.6}{m}. Its noise adds \qty{11}{m} to each, and the difference, the net rise, stays the same.

*Check.* The total climb counts only the steps that go up, so noise makes it larger, as it does the length. The net rise is the line integral of a gradient, and the noise cancels in it.
:::

An app on your phone reports the total climb. Like the length, it depends on the noise and on how often the app reads the height. So two apps can give two climbs for one walk, and still agree on the work of gravity.

::: check chk:lsi-paths-data
1. Three fixes of a walk are $(0, 0)$, $(\qty{30}{m}, \qty{40}{m})$ and $(\qty{60}{m}, \qty{80}{m})$. Find the length of the track.
2. A barometer reads \qty{12.0}{m}, \qty{12.4}{m}, \qty{12.1}{m} and \qty{12.5}{m} on four fixes. Find the net rise and the total climb.
3. Why does a track with more noise give a longer length but the same work of gravity?
:::
