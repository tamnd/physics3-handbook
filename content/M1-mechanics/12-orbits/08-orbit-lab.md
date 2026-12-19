---
title: "Labs: equal areas on a table and the orbit of Mars"
---

Two labs test the ideas of this chapter. The first is a home lab. A pendulum that swings in a loop moves under a central force, and you film it from above to see the law of areas and the shape of its orbit. The second is a data lab: you fit an ellipse to six years of positions of Mars, as Kepler did with the data of Tycho, and give $a$ and $e$ with their uncertainties.

::: lab lab:spherical-pendulum (Equal areas on a table) {kind=home kit=phone}
*Goal.* Film a pendulum that swings in a loop, from straight above. Test two predictions: the string sweeps equal areas about the rest point in equal times, and the path is an ellipse with the rest point at its centre, not at a focus.

*The model.* For a small swing the bob moves nearly in a horizontal plane. Let $\mathbf{r}$ be its position in that plane, measured from the rest point $O$. The tension and the weight together give the horizontal force $-(mg/\ell)\,\mathbf{r}$, where $\ell$ is the length of the pendulum. This force points at $O$, so it is central, and by @der:kepler-second-law the string sweeps equal areas about $O$ in equal times. It is the force of a spring of zero length with $k = mg/\ell$, so by @exr:spring-orbit the path is an ellipse with $O$ at its centre. Each of $x$ and $y$ swings with the angular frequency $\omega = \sqrt{g/\ell}$. With the axes along the ellipse, $x = A\cos\omega t$ and $y = B\sin\omega t$, and the area swept in one tenth of a period is $\pi AB/10$.

*Kit.* A broom handle and two chairs with backs of the same height. About $1\ \mathrm{m}$ of thin string. A closed bottle of $0.5\ \mathrm{L}$, half full of water, with a coloured sticker on its cap. A phone that films at 60 frames per second, Tracker or another program that follows a mark in a video, a ruler and some tape.

::: safety
Put the chairs back to back on a flat floor, about 40 cm apart, and lay the handle across their backs. Tape the handle so that it cannot roll. Check the knot before each run. The phone lies on the handle, never under the bottle, where a falling bottle could break it. Use a light, closed bottle, and keep feet, children and pets out of the space under the swing.
:::

*Method.* Tie the string to the middle of the handle and the bottle to the string by its cap, so that the cap is about $0.7\ \mathrm{m}$ below the handle. Measure $\ell$ from the knot to the middle of the bottle. Lay the phone on the handle next to the knot, screen up, so that its back camera looks straight down at the cap. Tape it there. Hold the ruler at the height of the cap in the first seconds of the video, for the scale. Pull the bottle about 10 cm to one side and let it go with a small push at right angles, so that it moves around a loop about 10 cm by 4 cm. Film 20 s. Then film a loop about 10 cm by 8 cm, a narrow loop and a wide one.

*Analysis.* In Tracker, follow the sticker and export $t$, $x$ and $y$ for each frame. (1) Find the period from the times at which $x$ is greatest. (2) Fit the path. Take the centre as the mean of $x$ and of $y$ over whole turns, and the semi-axes $A$ and $B$ from the greatest and the least distance from that centre. Find the rest point $O$ from a few seconds of video of the bottle hanging still, before you start the swing. (3) For each pair of frames, the string sweeps the thin triangle of area $\tfrac12 \lvert x_i y_{i+1} - x_{i+1} y_i \rvert$ about the rest point. Add these areas over each tenth of a period. (4) Find the direction of the long axis in each turn.

The table gives a sample record. It does not come from a real run. It comes from a computer model of the full pendulum with $\ell = 0.700\ \mathrm{m}$, sampled at 60 frames per second. Each position has a random error of 1 mm, the size of the error of a careful phone video. Your own runs give numbers of this kind.

| Loop, $A$ by $B$ | Period | Centre from $O$ | Focus from centre | Area per tenth of a period | Turn of the axis per period |
| --- | --- | --- | --- | --- | --- |
| 10 cm by 4 cm | $1.6680 \pm 0.0022\ \mathrm{s}$ | 0.6 mm | 9.2 cm | $12.38 \pm 0.57\ \mathrm{cm^2}$ | $1.09^\circ$ |
| 10 cm by 8 cm | $1.6692 \pm 0.0010\ \mathrm{s}$ | 0.3 mm | 6.0 cm | $24.81 \pm 0.47\ \mathrm{cm^2}$ | $2.25^\circ$ |
| 15 cm by 3 cm | $1.6620 \pm 0.0027\ \mathrm{s}$ | 1.6 mm | 14.7 cm | $13.99 \pm 0.57\ \mathrm{cm^2}$ | $1.23^\circ$ |
| 15 cm by 10 cm | $1.6627 \pm 0.0016\ \mathrm{s}$ | 0.7 mm | 11.2 cm | $46.24 \pm 1.09\ \mathrm{cm^2}$ | $4.04^\circ$ |

The "$\pm$" of the areas is the spread of the ten areas of one period, one standard deviation. @fig:spherical-pendulum shows the set-up and the path of the first loop.

::: figure fig:spherical-pendulum {fig=m1-12-spherical-pendulum width=1.0 alt="Two panels. Left: a side view of two chairs with a broom handle across their backs; a string hangs from the middle of the handle to a small bottle, and a phone lies on the handle next to the knot, with dashed lines showing its camera looking down. Right: a flat ellipse, the path of the bottle seen from above, with the rest point O at its centre. Ten slices from O, shaded in turn, are swept in equal times and have equal areas. Two hollow marks on the long axis, far from O, are the foci."}
The home lab. (a) The set-up from the side: a broom handle across two chairs, the bottle on a string of length $\ell$, and the phone on the handle, looking down. (b) The path of the bottle seen by the phone, for a loop of 10 cm by 4 cm. The ten shaded sectors are swept about the rest point $O$ in equal times, and they have equal areas. $O$ is the centre of the ellipse. The hollow marks are the foci, where the Sun would sit for an orbit under gravity.
:::

*Comparison.* The centre of each fitted path lies within 2 mm of the rest point, while a focus would lie 6 cm to 15 cm away. So the centre of force is at the centre of the ellipse, as the force $-k\mathbf{r}$ predicts, and not at a focus, as for gravity. The areas of the ten slices of one period agree to within their spread of about 2 to 5 percent, which the error of 1 mm in the positions explains. The model predicts $\pi AB/10$: $12.57\ \mathrm{cm^2}$ for the first loop. The record gives $12.38 \pm 0.57\ \mathrm{cm^2}$, in agreement. None of these tests needs the scale of the video: the ratios of areas and the place of the centre come out the same in pixels.

The model is not exact, and the record shows where. The period is 0.5 to 1 percent shorter than $2\pi\sqrt{\ell/g} = 1.678\ \mathrm{s}$. A round loop is a conical pendulum: for the loop of 10 cm by 8 cm the string leans by about $7.4^\circ$, and the period $2\pi\sqrt{\ell\cos 7.4^\circ/g} = 1.671\ \mathrm{s}$ is most of the way to the measured value. The long axis also turns slowly, in the direction in which the bottle goes around. The force is not exactly $-k\mathbf{r}$, and a theory of the next order gives the turn $(3\pi/4)AB/\ell^2$ in each period, $1.10^\circ$ for the first loop. An orbit under an exact $-k\mathbf{r}$ or an exact $1/r^2$ force closes, and a small change of either force makes the axis turn, as @fig:precession shows for a force close to $1/r^2$. Volume R2 comes back to this for the orbit of Mercury.
:::

::: lab lab:mars-orbit (The orbit of Mars from JPL Horizons) {kind=data data=horizons-mars}
*Goal.* Fit an ellipse with the Sun at a focus to six years of positions of Mars. Give $a$ and $e$ with their uncertainties, and test the law of areas and the third law.

*Data.* The data set `horizons-mars` holds the position and the velocity of Mars every 5 days from 1 January 2019 to 1 January 2025: 439 rows, a little more than three orbits [@horizons2026]. The positions are $x$, $y$ and $z$ in astronomical units, from the centre of the Sun, with the plane of the Earth's orbit as the $xy$ plane. They come from the planetary ephemeris DE441 of JPL [@park2021], which fits the tracking of spacecraft and many other observations. Their errors are far below anything that this lab can see. The script `fetch.py` downloads the same rows again and checks them against the stored file.

*Method.* (1) For each row compute $r = \sqrt{x^2 + y^2 + z^2}$ and the angle $\theta$ of the point in the $xy$ plane, $\theta = \mathrm{atan2}(y, x)$. (2) By @eq:orbit, $1/r = (1 + e\cos(\theta - \varpi))/p$. Expand the cosine:
$$ \frac{1}{r} = C_0 + C_1\cos\theta + C_2\sin\theta, \qquad C_0 = \frac{1}{p}, \quad C_1 = \frac{e\cos\varpi}{p}, \quad C_2 = \frac{e\sin\varpi}{p}. $$
This is linear in $C_0$, $C_1$ and $C_2$, so a least-squares fit finds them in one step, as the function LINEST of a spreadsheet does. Then $p = 1/C_0$, $e = p\sqrt{C_1^2 + C_2^2}$, $\varpi = \mathrm{atan2}(C_2, C_1)$ and $a = p/(1 - e^2)$. (3) Fit each of the three orbits of 687 days by itself. The spread of the three results is the uncertainty. (4) For each step of 5 days, compute the area of the triangle between two positions, $\tfrac12 \lvert \mathbf{r}_i \times \mathbf{r}_{i+1} \rvert$.

*Results.* @fig:mars-fit shows the fit. All the data give $p = 1.510\,40\ \mathrm{au}$, $e = 0.093\,40$, $\varpi = 336.16^\circ$ and $a = 1.523\,69\ \mathrm{au}$. The three orbits give $a = 1.523\,692\,5$, $1.523\,691\,2$ and $1.523\,694\,8\ \mathrm{au}$, and $e = 0.093\,42$, $0.093\,42$ and $0.093\,35$. So
$$ a = 1.523\,69 \pm 0.000\,002\ \mathrm{au}, \qquad e = 0.093\,40 \pm 0.000\,04, $$
where each uncertainty is the standard deviation of the three orbits. The perihelion is at $a(1 - e) = 1.381\,38\ \mathrm{au}$ and the aphelion at $a(1 + e) = 1.666\,00\ \mathrm{au}$, close to the least and the greatest $r$ in the data.

::: figure fig:mars-fit {fig=m1-12-mars-fit width=1.0 alt="Two graphs. Left: one over r against the angle theta from 0 to 360 degrees. The dots of three orbits of Mars lie on one smooth wave, highest near 336 degrees, and a thin line through them is the fit. Right: what is left after the fit, in thousands of kilometres, against the year from 2019 to 2025. The dots follow smooth waves between about minus 18 and plus 19 thousand kilometres."}
The ellipse fitted to the positions of Mars from JPL Horizons, every 5 days from 2019 to 2025 [@park2021; @horizons2026]. (a) $1/r$ against the angle $\theta$. The 439 points of three orbits fall on one curve, the fit $C_0 + C_1\cos\theta + C_2\sin\theta$. (b) What is left: the measured $r$ minus the $r$ of the fit, in thousands of kilometres, against the date. The points follow smooth waves of up to 19 000 km, less than one part in 10 000 of $r$.
:::

*Comparison.* The ellipse fits each position to $9200\ \mathrm{km}$ on average, 4 parts in 100 000 of $r$. The residuals are not random. They follow smooth waves, because the other planets, Jupiter the largest, pull on Mars, and its orbit is not exactly an ellipse. This is why the three orbits disagree a little, and why the spread between them is a better uncertainty than the error that the least-squares fit gives for one set of points. The law of areas holds: the area swept in each 5 days is the same to 7 parts in 100 000, while the speed of Mars changes by 21 percent. The third law in the ratio form of @ex:mars-period gives $T = 365.256\ \mathrm{d} \times a^{3/2} = 686.98\ \mathrm{d}$, the period that Section 12.1 measured.

Two choices in the method matter. If you drop $z$ and use the distance in the $xy$ plane, $a$ comes out $0.0004\ \mathrm{au}$ too small, 200 times the uncertainty, because the orbit of Mars is tilted by $1.85^\circ$ to that plane. If you measure $\theta$ in the plane of the orbit instead of the $xy$ plane, $a$ changes by $0.000\,003\ \mathrm{au}$ and $e$ by $0.000\,01$, about the size of the uncertainties. Which of the two choices is a real error, and which is only a small change of the model?
:::
