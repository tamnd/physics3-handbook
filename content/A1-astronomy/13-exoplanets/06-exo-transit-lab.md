---
title: "Lab: a transit on your desk and in TESS data"
---

@sec:exo-transits said that the depth of a transit is the ratio of two areas. A rule read in a book is worth less than one seen on a desk. This lab first makes a transit with a lamp and a ball, and checks the rule with a phone. Then it takes the light curve of a real star from TESS, and finds the size of its planet with its uncertainty.

## A star on the desk

Seen from the light sensor of a phone, a lamp is a small bright disk. A ball that passes between them blocks part of that disk, as a planet blocks part of its star. What counts is the size of each as seen from the sensor, its angular size. A bulb of diameter $D$ at the height $H$ above the sensor spans the angle $D/H$. A ball of diameter $d$ at the height $h$ spans $d/h$. If the ball looks smaller than the bulb, the light falls by the ratio of the two areas, as in @eq:exo-depth:
$$ \delta = \left( \frac{d/h}{D/H} \right)^2 = \left( \frac{d\,H}{D\,h} \right)^2 . $$ {#eq:exo-lab-desk}
The ball must hang close to the bulb, where it looks small. Near the sensor it looks larger than the bulb and blocks all of it, like the Moon in an eclipse of the Sun.

@fig:exo-lab-desk shows the set-up. The light sensor of a phone sits near the camera at the top of the screen. The free app phyphox reads it in lux, many times a second. The sensor also catches the light of the room, from walls, ceiling and windows. Measure it with the lamp off and take it away from every reading.

::: figure fig:exo-lab-desk {fig=a1-13-lab-desk width=0.8}
The desk transit. A ball on a thread swings under a frosted LED bulb, and a phone lies flat below, its light sensor under the bulb. The angles $D/H$ of the bulb and $d/h$ of the ball are seen from the sensor. Not to scale.
:::

::: lab lab:exo-desk-transit (A transit on your desk) {kind=home kit=phone}
*Goal.* Make a transit with a lamp and a ball, measure its depth with the light sensor of a phone, and compare it with the ratio of the areas, @eq:exo-lab-desk.

*Kit.* A desk lamp with a frosted LED bulb, round and about $\qty{9.5}{cm}$ across (a globe bulb). Three balls of 3 to $\qty{6}{cm}$, such as a table tennis ball, a golf ball and a small rubber ball. With a smaller bulb, use only balls less than two thirds as wide as the bulb, or a ball may hide all of it. Thread, tape, a ruler or a tape measure, and a phone with the app phyphox.

*Set-up.* Work in a room you can darken. Clamp or weigh down the lamp so that its bulb points straight down, about $\qty{60}{cm}$ above the desk. Find the light sensor of the phone. Open the "Light" tool of phyphox, and cover parts of the phone with a finger until the reading drops. Lay the phone flat with the sensor right under the middle of the bulb. Tape a ball to the middle of a long thread. Tape the two ends of the thread to the lamp above the bulb, one on each side of it. The ball then hangs from a V, with its middle about $\qty{10}{cm}$ below the middle of the bulb, and it swings along one line only.

*Measurements.*

1. Measure $D$, the diameter of the glowing part of the bulb, and $H$, from the bulb to the sensor. Measure $d$ for each ball, and $h$, from the middle of the ball to the sensor.
2. Turn the lamp off and read the light of the room, $E_0$, for 10 seconds.
3. Turn the lamp on and wait two minutes for it to settle. Start a recording.
4. Swing the ball gently, so that it passes between the bulb and the sensor once each swing. Record 10 swings.
5. Repeat for the other two balls, at the same $h$.

*Analysis.*

1. Take $E_0$ away from every reading. Find the level $E_1$ between the dips and the lowest level $E_2$ in each dip, and take the mean of the 10 dips.
2. The depth is $\delta = (E_1 - E_2)/E_1$. Its uncertainty is the standard deviation of the 10 dips over $\sqrt{10}$.
3. Compute $(d\,H/(D\,h))^2$ for each ball, and plot the measured depth against it. The points should lie on a line through the origin.
4. Fit the slope. A slope less than 1 means that part of the light reaches the sensor by another way.

*A sample record.* The record below is simulated, not a measurement. A bulb with $D = \qty{9.5}{cm}$ hangs at $H = \qty{60.0}{cm}$, so it spans $\qty{0.158}{rad}$. The balls hang at $h = \qty{50.0}{cm}$. Six percent of the light at the sensor comes from the walls and the ceiling, and the ball does not block it. The room gives $E_0 = \qty{12}{lx}$ with the lamp off.

| Ball | $d$ (cm) | $(d\,H/(D\,h))^2$ | $E_1$ (lx) | $E_2$ (lx) | $\delta$ |
| --- | --- | --- | --- | --- | --- |
| Table tennis | 4.0 | 0.255 | 853 | 649 | 0.239 |
| Golf | 4.3 | 0.295 | 852 | 616 | 0.277 |
| Rubber | 6.0 | 0.574 | 854 | 392 | 0.541 |

Each depth carries an uncertainty of about 0.006. A line through the origin fits the three points with the slope $0.94 \pm 0.01$. The depth follows the ratio of the areas, less the 6 percent of light that the ball cannot block. @fig:exo-lab-depths shows the points and the line.

::: figure fig:exo-lab-depths {fig=a1-13-lab-depths width=1}
Simulated record, not measurements. Left: the light at the sensor for the three balls, ten swings each. Right: the depth of the dips against the ratio of the areas, $(d\,H/(D\,h))^2$, with the fitted line of slope 0.94 and the line of slope 1.
:::

*Your record.* Make the same table with your lamp and your balls. Give the depth of each ball with its uncertainty, the slope of the line, and the share of light that the ball could not block.

*What the desk cannot do.* A frosted bulb is not equally bright all over, so its edge acts like the limb of a star. The ball is lit from above and casts a soft shadow, and part of its own light reaches the sensor. The depths are tens of times larger than for a hot Jupiter, since a ball of a few centimetres is not small beside a bulb. A real search needs a precision of parts in ten thousand, which a phone cannot reach.

::: safety
Use an LED bulb, which stays cool. Do not touch a halogen or filament bulb, which gets hot enough to burn, and do not hang a ball near one. Make sure the lamp stands firmly and cannot tip over onto the desk or the phone. Keep the cable out of the way, and turn the lamp off before you move it.
:::
:::

## A star in TESS data

The second part uses the light curve that opens this chapter: the star HD 209458, recorded by TESS in its 56th sector, in September 2022. The book keeps the data in `data/A1/tess-hot-jupiter/`, in the file `extract/hd209458-s56.csv`. Each line holds the time in days, the flux corrected by the TESS team, its uncertainty, and a flag for bad data. The times come every 2 minutes, for 28 days.

A light curve is noisy, and one dip is never perfect. Two steps make the most of the record. First, fold the light curve. Each time $t$ maps to its phase, the time since the last mid-transit, $(t - T_0) \bmod P$. All the dips then land on top of one another, and their mean is far less noisy than any one dip. Second, fit a model. The program `transit` of the book computes the light curve of a planet in front of a darkened disk. Across the disk, $I/I_\mathrm{c} = 1 - u\,(1 - \cos\theta)$. For $u = 0.6$ this is @eq:str-limb. The red light of TESS is less darkened, so $u$ is left free. The fit finds $k = R_\mathrm{p}/R_\star$, $b$, $a/R_\star$ and $u$, by @eq:exo-duration and the area that the planet covers.

::: lab lab:exo-tess-transit (The radius of a planet from TESS) {kind=data data=tess-hot-jupiter}
*Goal.* Find the period, the depth and the radius of the planet HD 209458 b, with their uncertainties, and the density of its star.

*Kit.* A computer with a spreadsheet or Python, and the program `transit` of the book.

*Steps.*

1. Keep the lines with the flag 0. Divide the flux by its median, and plot it against the time. Count the dips.
2. Read the time of the middle of each dip. Fit a straight line to the times against the number $n$ of each dip, $t_n = T_0 + nP$. The slope is the period.
3. Fold the light curve with $P$ and $T_0$. Take the mean in bins of 5 minutes, and read the depth at the middle of the dip and the duration from the first to the fourth contact.
4. Find $k = \sqrt{\delta}$ from the depth, as if the disk were uniform.
5. Fit the model of `transit` to the folded curve, and compare its $k$ with that of step 4. Look at the residuals, the data less the model.
6. Find $R_\mathrm{p}$ from $k$ and $R_\star = 1.155\,R_\odot$, which has an uncertainty of 1.3 percent [@torres2008]. Find $\rho_\star$ from $a/R_\star$ by @eq:exo-star-density.

*A sample analysis.* The record holds 18 791 good points and eight dips. The times of the eight middles fit a line with $P = \qty{3.52473}{d}$, with an uncertainty of $\qty{0.00001}{d}$, or about 1 second. Each middle lies within 0.14 minutes of the line. The folded curve has a rounded floor. At the middle the light is down by 1.61 percent, and the dip lasts about 3.1 hours. Step 4 then gives $k = \sqrt{0.0161} = 0.127$.

The fit of `transit` gives $k = 0.1219$, $b = 0.53$, $a/R_\star = 8.70$ and $u = 0.42$. Its $\chi^2$ is 200 for 199 degrees of freedom, so the model leaves only noise. A uniform disk, with $u = 0$, fits far worse: its $\chi^2$ is 1606. The darkened disk makes the middle of the dip deeper than $k^2$, so step 4 put $k$ 4 percent too high. @fig:exo-lab-fold shows the folded curve, the fit and the residuals.

A careful fit of many light curves by @torres2008 found $k = 0.12086$, $b = 0.507$ and $a/R_\star = 8.76$. The $k$ found here is larger by 0.9 percent, $b$ by 0.03, and $a/R_\star$ is smaller by 0.6 percent. The error of 0.0002 in $k$ comes with $b$, $a/R_\star$ and $u$ fitted again at each $k$. So the gap is about six times that error. Two more fits of `transit` show where it comes from. With $b$ and $a/R_\star$ held at the values of Torres, the linear law gives $k = 0.1209$, but its $\chi^2$ grows by 103. A quadratic law, $1 - u_1 (1 - \cos\theta) - u_2 (1 - \cos\theta)^2$, fits a little better, with $k = 0.1214$. With the values of Torres held, it gives $k = 0.1204$, and its $\chi^2$ grows by only 8.5. So the law of darkening moves $k$ by more than the noise does, and one sector cannot settle $b$ and $a/R_\star$ on its own.

The radius of the planet is
$$ R_\mathrm{p} = k R_\star = 0.1219 \times 1.155 \times \qty{6.957e8}{m} = \qty{9.80e7}{m} , $$
or 1.37 times the radius of Jupiter. The uncertainty of $k$ from the noise is about 0.15 percent, and the choice of law adds about 0.5 percent. Both are smaller than the 1.3 percent of $R_\star$. Together they give $R_\mathrm{p} = (1.37 \pm 0.02)\,R_\mathrm{J}$. By @eq:exo-star-density the star has $\rho_\star = \qty{1000}{kg/m^3}$.

::: figure fig:exo-lab-fold {fig=a1-13-lab-fold width=1 interactive=exo-transit}
Top: the TESS light curve of HD 209458 folded on the period of 3.52473 days, in bins of 5 minutes, with the fit of a limb-darkened disk (solid) and the best uniform disk (dashed). Bottom: the residuals of the limb-darkened fit, in parts in a million. Data: TESS, sector 56, from MAST [@ricker2015].
:::

*Your record.* Give your period with its uncertainty, and the depth. Give $k$ from the depth and from the fit, the radius of the planet with its uncertainty, and the density of the star.

*What the method cannot do.* The transit gives the radius of the planet only in units of the radius of the star. The size of the star must come from elsewhere, here from its spectrum and its distance. Its error passes into the radius of the planet. The mass of the planet must come from the wobble. With the mass of 0.69 Jupiters from @torres2008, the radius found here gives HD 209458 b a density of $\qty{330}{kg/m^3}$, close to that of @sec:exo-transits. The 28 days of one sector catch only planets with periods of less than about two weeks. TESS returns to the same field only every year or two.
:::
