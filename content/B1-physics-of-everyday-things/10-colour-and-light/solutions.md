---
title: Solutions
---

## Check yourself

::: answer chk:col-ready
1. By @eq:mus-wave-speed, $f = c/\lambda = \const{c}/\qty{500e-9}{m} = \qty{6.00e14}{Hz}$.
2. $\sin 30^\circ = 0.5$. The angle with the sine 0.75 is $48.6^\circ$.
3. $e^{-1} = 0.37$. Each time $x$ grows by 1, $e^{-x}$ is multiplied by $e^{-1}$, so it falls by the factor $e = 2.72$.
4. The slope is $f'(x) = 2x - 4$, which is zero at $x = 2$. There $f(2) = 4 - 8 = -4$, the least value.
:::

::: answer chk:col-light
1. By @eq:col-frequency, $f = \const{c}/\qty{530e-9}{m} = \qty{5.66e14}{Hz}$.
2. The S cones respond most near $\qty{445}{nm}$, where the L and M cones respond little. The light is near $\qty{445}{nm}$ and looks blue or violet.
3. No. At each single wavelength the three cones respond unequally, as @fig:col-cones shows. Where the S curve is large, the L and M curves are small, and where L and M are large, S is almost zero. White needs all three kinds strongly excited at once, as sunlight does, and only a mix of wavelengths can do that.
:::

::: answer chk:col-scattering
1. By @eq:col-rayleigh, $(700/400)^4 = 1.75^4 = 9.38$.
2. At $z = \qty{60}{°}$ the air mass is $m = 1/\cos 60^\circ = 2$. By @eq:col-tau, $\tau = 0.1$ at $\qty{550}{nm}$, so the fraction is $e^{-0.2} = 0.82$.
3. A thick cloud scatters most of the sunlight back up. From above you see that bright scattered light of all colours, so the cloud is white. From below you see only the small part that gets through, so the base looks grey.
:::

::: answer chk:col-refraction
1. By @eq:rfr-snell, $\sin\theta_2 = \sin 30^\circ/1.50 = 0.333$, so $\theta_2 = 19.5^\circ$.
2. By @eq:rfr-apparent-depth the true depth is $n$ times the depth it seems, $1.333 \times \qty{0.9}{m} = \qty{1.2}{m}$.
3. By @eq:col-critical, $\sin\theta_\mathrm{c} = 1/1.50 = 0.667$, so $\theta_\mathrm{c} = 41.8^\circ$. That is smaller than the $48.6^\circ$ of water, since glass has the larger index.
:::

::: answer chk:col-rainbow
1. At $b = 1$, $\theta_\mathrm{i} = 90^\circ$ and $\sin\theta_\mathrm{r} = 1/1.333 = 0.7502$, so $\theta_\mathrm{r} = 48.61^\circ$. By @eq:col-deviation, $D = 180^\circ + 180^\circ - 4 \times 48.61^\circ = 165.56^\circ$. The ray leaves at $\qty{14.4}{°}$ from the direction back toward the Sun.
2. The antisolar point lies $\qty{30}{°}$ below the horizon. The top of the bow stands $\qty{42.1}{°} - \qty{30}{°} = \qty{12.1}{°}$ above it.
3. On the inside, since the turning of two reflections has a least value and red has the smallest. Part of the light leaves the drop at each reflection, so after two reflections less is left than after one.
:::

::: answer chk:col-screens
1. Cyan, a blue-green.
2. A mix of three lights lies inside their triangle on the chart of @fig:col-gamut. The pure line at $\qty{500}{nm}$ lies on the curved edge far outside the side of the triangle from $\qty{530}{nm}$ to $\qty{465}{nm}$.
3. Yellow and magenta. Yellow takes away blue and magenta takes away green, so only red is left.
:::

## Problems

::: answer exr:col-octave
(a) $\qty{7.49e14}{Hz}$ and $\qty{4.28e14}{Hz}$. (b) 1.75. (c) A little less than one octave.
:::

::: solution exr:col-octave
(a) By @eq:col-frequency,
$$ f_{400} = \frac{\const{c}}{\qty{400e-9}{m}} = \qty{7.49e14}{Hz} , \qquad f_{700} = \frac{\const{c}}{\qty{700e-9}{m}} = \qty{4.28e14}{Hz} . $$

(b) The ratio of the frequencies is the inverse ratio of the wavelengths, $700/400 = 1.75$.

(c) The whole band gives $750/380 = 1.97$. An octave is a factor of 2, so the eye sees a little less than one octave. The ear hears a factor of 1000, which is about ten octaves, since $2^{10} = 1024$.
:::

::: answer exr:col-sun-data
(a) 2.069 and 1.422 $\mathrm{W/(m^2\,nm)}$. (b) 1.5595 and 1.2823; fractions 0.754 and 0.902. (c) Blue, by scattering. (d) 0.123; oxygen absorbs there.
:::

::: solution exr:col-sun-data
(a) The rows at $\qty{450}{nm}$ and $\qty{700}{nm}$ give 2.069 and 1.422 $\mathrm{W/(m^2\,nm)}$ above the air.

(b) The column `global_W_m2_nm` gives 1.5595 and 1.2823. The fractions are $1.5595/2.069 = 0.754$ at $\qty{450}{nm}$ and $1.2823/1.422 = 0.902$ at $\qty{700}{nm}$.

(c) Blue loses more: a quarter of it against a tenth of the red. Air scatters short waves more strongly, as $1/\lambda^4$ (@eq:col-rayleigh), so more of the blue is thrown out of the beam. Part of it comes back down as the light of the sky, which the global column includes. So the loss is smaller than for the direct beam on its own.

(d) $0.154/1.249 = 0.123$, so only an eighth gets through. Scattering cannot do this, since it changes only slowly with the wavelength. Oxygen absorbs light in a narrow band near $\qty{761}{nm}$, and that makes the sharp dip of @fig:col-sun.
:::

::: answer exr:col-cone-mix
(a) 2.50 at $\qty{600}{nm}$ and 0.770 at $\qty{520}{nm}$. (b) $\qty{600}{nm}$ looks orange, $\qty{520}{nm}$ green. (c) No: its S response is 3 percent of that at $\qty{450}{nm}$.
:::

::: solution exr:col-cone-mix
(a) At $\qty{600}{nm}$ the ratio is $0.834/0.334 = 2.50$. At $\qty{520}{nm}$ it is $0.629/0.817 = 0.770$.

(b) The brain compares the cones. At $\qty{600}{nm}$ the L cones respond two and a half times as strongly as the M cones, and the S cones not at all. That is the signal of a long wave, and the light looks orange. At $\qty{520}{nm}$ the M cones lead, which is the signal of the middle of the band, green.

(c) $0.029/0.955 = 0.030$. The S response of the green light is only 3 percent of that of blue light. It adds almost nothing, and the light looks green.
:::

::: answer exr:col-violet
(a) 1.60. (b) 1.20. (c) The Sun sends less violet, and the eye is far less sensitive to it.
:::

::: solution exr:col-violet
(a) By @eq:col-rayleigh, $(450/400)^4 = 1.125^4 = 1.60$.

(b) The scattered light is the sunlight times the scattering, so the ratio is
$$ \frac{1.54}{2.06} \times 1.60 = 1.20 . $$
Air sends down only 20 percent more violet than blue, for each nanometre.

(c) First, the Sun sends a quarter less violet than blue, which takes away most of the gain from scattering. Second, the eye is far less sensitive at $\qty{400}{nm}$. The S cones respond there with 0.057 of their peak, against 0.955 at $\qty{450}{nm}$, in the data set `cone-fundamentals`. The violet band is also narrow, and the scattered light excites all three cones. So the sky looks pale blue.
:::

::: hint exr:col-air-mass
In the triangle $OAB$ the angle at $A$ is $180^\circ - z$. Use the law of cosines, with $\cos(180^\circ - z) = -\cos z$. Then solve the quadratic for $s$, and keep the root that is positive. For (c), write the root as $\sqrt{a^2 + b}$ and use $\sqrt{a^2 + b} \approx a + b/(2a)$ for $b \ll a^2$.
:::

::: answer exr:col-air-mass
(b) $m = \sqrt{(R\cos z/H)^2 + 2R/H + 1} - R\cos z/H$. (c) $m \approx 1/\cos z$ when $\cos^2 z \gg 2H/R$. (d) 10.66 against 11.47.
:::

::: solution exr:col-air-mass
(a) The side $OA$ has the length $R$, the side $OB$ the length $R + H$, and the side $AB$ the length $s$. The ray makes the angle $z$ with $OA$ extended upward, so the angle between $AO$ and $AB$ is $180^\circ - z$. The law of cosines gives
$$ (R + H)^2 = R^2 + s^2 - 2Rs\cos(180^\circ - z) = R^2 + s^2 + 2Rs\cos z . $$

(b) Expand $(R + H)^2 = R^2 + 2RH + H^2$ and move all terms to one side:
$$ s^2 + 2R\cos z\,s - (2RH + H^2) = 0 . $$
The two roots are $s = -R\cos z \pm \sqrt{R^2\cos^2 z + 2RH + H^2}$. The path is positive, so the sign is plus. Divide by $H$:
$$ m = \frac{s}{H} = \sqrt{\left(\frac{R}{H}\cos z\right)^2 + \frac{2R}{H} + 1} - \frac{R}{H}\cos z . $$
This is @eq:col-air-mass. For $z = 0$ the root is $\sqrt{(R/H + 1)^2} = R/H + 1$, and $m = 1$, as it must be.

(c) Put $a = (R/H)\cos z$ and $b = 2R/H + 1$. When $b \ll a^2$,
$$ m = \sqrt{a^2 + b} - a \approx \frac{b}{2a} = \frac{2R/H + 1}{2(R/H)\cos z} \approx \frac{1}{\cos z} , $$
since $R/H \gg 1$. The condition $b \ll a^2$ is $2R/H \ll (R/H)^2\cos^2 z$, or $\cos^2 z \gg 2H/R$. With $2H/R = 0.0025$ this holds down to a Sun a few degrees above the horizon.

(d) At $z = \qty{85}{°}$, $a = 796.4 \times 0.08716 = 69.41$ and $b = 1593.8$. So $m = \sqrt{4817.6 + 1593.8} - 69.41 = 80.07 - 69.41 = 10.66$. The flat rule gives $1/\cos 85^\circ = 11.47$, 8 percent too high. Here $\cos^2 z = 0.0076$, only three times $2H/R$, so the flat rule starts to fail.
:::

::: answer exr:col-low-sun
(a) 0.093 and 0.67. (b) 7.2. (c) Orange.
:::

::: solution exr:col-low-sun
(a) By @eq:col-tau, $\tau = 0.223$ at $\qty{450}{nm}$ and 0.0381 at $\qty{700}{nm}$. By @eq:col-extinction,
$$ e^{-0.223 \times 10.66} = e^{-2.38} = 0.093 , \qquad e^{-0.0381 \times 10.66} = e^{-0.406} = 0.67 . $$

(b) The red is now $0.67/0.093 = 7.2$ times stronger than the blue, against the light that left the Sun.

(c) Green at $\qty{550}{nm}$ gets $e^{-1.07} = 0.34$ through. The blue is cut most, and the green by two thirds, so the Sun looks orange. It is not yet as red as on the horizon, where @ex:col-sunset gave a factor of 1600.
:::

::: answer exr:col-airliner
(a) About 0.06. (b) About four times less. (c) Darker.
:::

::: solution exr:col-airliner
(a) The optical depth counts the air on the path, so a quarter of the air gives a quarter of the depth: $0.223/4 = 0.056$, about 0.06.

(b) For a small optical depth the scattered light grows in step with it. So the sky above the aircraft scatters about a quarter as much light, four times less than from the ground.

(c) Darker blue. The Sun is no dimmer and the sky is four times fainter, so the sky above looks a dark shade of blue. At the edge of space it turns black.
:::

::: answer exr:col-sunglasses
(a) 0.14, 0.60 and 1. (b) In the band $\qty{90}{°}$ from the Sun. (c) Light scattered more than once.
:::

::: solution exr:col-sunglasses
(a) At $\gamma = \qty{30}{°}$, $\sin^2\gamma = 0.25$ and $\cos^2\gamma = 0.75$, so $P = 0.25/1.75 = 0.14$. At $\qty{60}{°}$, $P = 0.75/1.25 = 0.60$. At $\qty{90}{°}$, $P = 1/1 = 1$.

(b) The light is most polarised $\qty{90}{°}$ from the Sun. Tilted to the right angle, the glasses block the most of it there.

(c) Some light is scattered twice or more, by the air, by dust and by the ground. Each new scattering mixes the directions of swing. So the real sky stays below the model, at about 0.66 at best.
:::

::: answer exr:col-pool
(a) $\qty{1.6}{m}$. (b) No.
:::

::: solution exr:col-pool
(a) By @eq:rfr-apparent-depth the depth seems divided by $n$, so the true depth is $1.333 \times \qty{1.2}{m} = \qty{1.6}{m}$.

(b) The water has a depth of $\qty{1.6}{m}$, and the child is $\qty{1.4}{m}$ tall. The head would be $\qty{0.2}{m}$ under the surface. The pool looks shallow enough to stand in, but it is not.
:::

::: answer exr:col-fish
(a) $\qty{40.5}{°}$. (b) $\qty{49.5}{°}$ above the horizon. (c) $\qty{1.13}{m}$.
:::

::: solution exr:col-fish
(a) By @eq:rfr-snell, $\sin\theta_2 = \sin 60^\circ/1.333 = 0.866/1.333 = 0.650$, so $\theta_2 = 40.5^\circ$.

(b) The fish sees the bird along the ray in the water, at $\qty{40.5}{°}$ from the vertical. That is $90^\circ - 40.5^\circ = 49.5^\circ$ above the horizon. In the air the bird is only $90^\circ - 60^\circ = 30^\circ$ above it, so the fish sees it higher than it is.

(c) The edge of the window is where the rays from the horizon come down at the critical angle, $\qty{48.6}{°}$. Its radius is $\qty{1.0}{m} \times \tan 48.6^\circ = \qty{1.13}{m}$.
:::

::: answer exr:col-prism-data
(a) 1.52238 and 1.51432. (b) $\qty{39.14}{°}$ and $\qty{38.43}{°}$. (c) $\qty{0.71}{°}$.
:::

::: solution exr:col-prism-data
(a) The table gives $n = 1.52238$ at $\qty{486.1}{nm}$ and $n = 1.51432$ at $\qty{656.3}{nm}$.

(b) With $A = 60^\circ$, @eq:rfr-min-deviation gives $\sin\big((60^\circ + \delta_\mathrm{m})/2\big) = n \sin 30^\circ = n/2$. So $\delta_\mathrm{m} = 2\arcsin(n/2) - 60^\circ$. For blue, $\arcsin 0.76119 = 49.57^\circ$ and $\delta_\mathrm{m} = 39.14^\circ$. For red, $\arcsin 0.75716 = 49.21^\circ$ and $\delta_\mathrm{m} = 38.43^\circ$.

(c) The two lines leave $39.14^\circ - 38.43^\circ = 0.71^\circ$ apart, a little more than the width of the full Moon.
:::

::: answer exr:col-fibre
(a) $\qty{80.6}{°}$. (b) Yes. (c) The wall stays clean and sealed, and only rays close to the axis are kept.
:::

::: solution exr:col-fibre
(a) By @eq:rfr-critical with $n_1 = 1.48$ and $n_2 = 1.46$, $\sin\theta_\mathrm{c} = 1.46/1.48 = 0.9865$, so $\theta_\mathrm{c} = 80.6^\circ$.

(b) The ray meets the wall at $\qty{85}{°}$, more than the critical angle, so all of it is reflected and it stays in the core.

(c) A bare wall of glass in air would lose its light wherever dust, water or a finger touched it. With a coat, the reflecting wall lies inside the glass, sealed from all that. The small step in the index also keeps only rays that run almost along the fibre. These all take nearly the same path, so a short flash of light stays short over a long fibre.
:::

::: answer exr:col-diamond
(a) $\qty{24.4}{°}$. (b) Half that of water. (c) Most light inside meets the faces beyond the critical angle.
:::

::: solution exr:col-diamond
(a) By @eq:col-critical, $\sin\theta_\mathrm{c} = 1/2.42 = 0.413$, so $\theta_\mathrm{c} = 24.4^\circ$.

(b) Water has $\qty{48.6}{°}$, so the critical angle of diamond is half as large.

(c) Light inside a diamond can leave only if it meets a face within $\qty{24.4}{°}$ of the normal. Most rays meet the back faces at larger angles and are reflected. The faces of a cut diamond are set so that these rays bounce back to the top and leave there, close to the normal. So a diamond sends much of the light that enters it back toward the viewer, and it sparkles.
:::

::: answer exr:col-two-rays
(a) $\qty{162.9}{°}$ and $\qty{138.7}{°}$. (b) $\qty{17.1}{°}$ and $\qty{41.3}{°}$. (c) The ray at $b = 0.8$, near the flat top of the curve.
:::

::: solution exr:col-two-rays
(a) For $b = 0.3$, $\theta_\mathrm{i} = 17.46^\circ$ and $\sin\theta_\mathrm{r} = 0.3/1.333 = 0.2251$, so $\theta_\mathrm{r} = 13.01^\circ$. By @eq:col-deviation,
$$ D = 180^\circ + 2 \times 17.46^\circ - 4 \times 13.01^\circ = 162.9^\circ . $$
For $b = 0.8$, $\theta_\mathrm{i} = 53.13^\circ$ and $\sin\theta_\mathrm{r} = 0.8/1.333 = 0.6002$, so $\theta_\mathrm{r} = 36.88^\circ$, and
$$ D = 180^\circ + 2 \times 53.13^\circ - 4 \times 36.88^\circ = 138.7^\circ . $$

(b) The rays leave at $180^\circ - 162.9^\circ = 17.1^\circ$ and $180^\circ - 138.7^\circ = 41.3^\circ$.

(c) The ray at $b = 0.8$ leaves less than a degree from the rainbow angle of $\qty{42.1}{°}$. It lies near the flat top of the curve of @fig:col-deviation, where many rays leave together. The ray at $b = 0.3$ lies on the steep part, where its neighbours spread out, so it adds only to the faint glow inside the bow.
:::

::: answer exr:col-bow-width
(a) 1.33151 and 1.33749. (b) $\qty{42.3}{°}$ and $\qty{41.4}{°}$. (c) $\qty{0.9}{°}$, almost twice the width of the Sun.
:::

::: solution exr:col-bow-width
(a) The column `water_20C` gives 1.33151 at $\qty{656.3}{nm}$ and 1.33749 at $\qty{486.1}{nm}$.

(b) For red, by @eq:col-rainbow-min, $\cos^2\theta_\mathrm{i} = 0.77292/3 = 0.25764$, so $\cos\theta_\mathrm{i} = 0.5076$ and $\theta_\mathrm{i} = 59.50^\circ$. Then $\sin\theta_\mathrm{r} = 0.8616/1.33151 = 0.6471$ and $\theta_\mathrm{r} = 40.32^\circ$. By @eq:col-deviation,
$$ D = 180^\circ + 2 \times 59.50^\circ - 4 \times 40.32^\circ = 137.72^\circ , $$
and the rainbow angle is $\qty{42.3}{°}$. For blue, $\cos^2\theta_\mathrm{i} = 0.78888/3 = 0.26296$, so $\cos\theta_\mathrm{i} = 0.5128$ and $\theta_\mathrm{i} = 59.15^\circ$. Then $\sin\theta_\mathrm{r} = 0.8585/1.33749 = 0.6419$ and $\theta_\mathrm{r} = 39.93^\circ$, so
$$ D = 180^\circ + 2 \times 59.15^\circ - 4 \times 39.93^\circ = 138.58^\circ , $$
and the rainbow angle is $\qty{41.4}{°}$.

(c) The bands lie $42.3^\circ - 41.4^\circ = 0.9^\circ$ apart. The Sun smears each band over $\qty{0.5}{°}$, more than half that gap, so the red and the blue are still told apart, but their edges blur.
:::

::: hint exr:col-third-bow
Each turn at a surface adds to the total: $\theta_\mathrm{i} - \theta_\mathrm{r}$ at the entry and at the exit, and $180^\circ - 2\theta_\mathrm{r}$ at each of the $k$ reflections. For (b), set $\mathrm{d}D/\mathrm{d}\theta_\mathrm{i} = 0$, so that $\mathrm{d}\theta_\mathrm{r}/\mathrm{d}\theta_\mathrm{i} = 1/(k + 1)$, and follow the steps that lead to @eq:col-rainbow-min.
:::

::: answer exr:col-third-bow
(a) $D = 2(\theta_\mathrm{i} - \theta_\mathrm{r}) + k(180^\circ - 2\theta_\mathrm{r})$. (c) $\theta_\mathrm{i} = 76.85^\circ$, $\theta_\mathrm{r} = 46.93^\circ$, $D = 318.26^\circ$. (d) $\qty{41.7}{°}$ from the Sun, in its glare.
:::

::: solution exr:col-third-bow
(a) The ray turns by $\theta_\mathrm{i} - \theta_\mathrm{r}$ where it enters and again where it leaves. At each of the $k$ reflections it turns by $180^\circ - 2\theta_\mathrm{r}$. All turns go the same way, so
$$ D = 2(\theta_\mathrm{i} - \theta_\mathrm{r}) + k(180^\circ - 2\theta_\mathrm{r}) = k \times 180^\circ + 2\theta_\mathrm{i} - 2(k + 1)\theta_\mathrm{r} . $$

(b) The slope is $\mathrm{d}D/\mathrm{d}\theta_\mathrm{i} = 2 - 2(k + 1)\,\mathrm{d}\theta_\mathrm{r}/\mathrm{d}\theta_\mathrm{i}$. It is zero when $\mathrm{d}\theta_\mathrm{r}/\mathrm{d}\theta_\mathrm{i} = 1/(k + 1)$. The law of refraction, $\sin\theta_\mathrm{i} = n\sin\theta_\mathrm{r}$, changed by one small step, gives $\cos\theta_\mathrm{i} = n\cos\theta_\mathrm{r}\,\mathrm{d}\theta_\mathrm{r}/\mathrm{d}\theta_\mathrm{i}$. So $(k + 1)\cos\theta_\mathrm{i} = n\cos\theta_\mathrm{r}$. Squaring, with $n^2\cos^2\theta_\mathrm{r} = n^2 - \sin^2\theta_\mathrm{i} = n^2 - 1 + \cos^2\theta_\mathrm{i}$,
$$ (k + 1)^2\cos^2\theta_\mathrm{i} = n^2 - 1 + \cos^2\theta_\mathrm{i} , \qquad \cos^2\theta_\mathrm{i} = \frac{n^2 - 1}{k^2 + 2k} . $$

(c) For $k = 3$, $\cos^2\theta_\mathrm{i} = 0.7769/15 = 0.0518$, so $\cos\theta_\mathrm{i} = 0.2276$ and $\theta_\mathrm{i} = 76.85^\circ$. Then $\sin\theta_\mathrm{r} = 0.9738/1.333 = 0.7305$ and $\theta_\mathrm{r} = 46.93^\circ$. So
$$ D = 3 \times 180^\circ + 2 \times 76.85^\circ - 8 \times 46.93^\circ = 318.26^\circ . $$

(d) The ray leaves at $360^\circ - 318.26^\circ = 41.7^\circ$ from the direction of the Sun. So the third bow is a ring about the Sun itself, in front of the observer, not behind. It gets only the light left after three reflections, and it lies in the bright glare of the sky near the Sun. That is why it is so seldom seen.
:::

::: answer exr:col-bow-plane
(a) Straight down, where the shadow of the plane falls. (b) A full circle of radius $\qty{0.90}{km}$. (c) The ground cuts off the part below the horizon.
:::

::: solution exr:col-bow-plane
(a) The antisolar point lies straight opposite the Sun. With the Sun overhead it lies straight down, on the cloud top under the plane. The shadow of the plane falls there.

(b) The drops that send the bow lie on a cone of half angle $\qty{42.1}{°}$ about the line straight down. The cone meets the flat cloud top on a circle. Its radius is
$$ r = \qty{1.0}{km} \times \tan 42.1^\circ = \qty{0.90}{km} . $$
Drops lie all round the plane, so the whole circle is lit.

(c) On flat ground the antisolar point lies below the horizon, or at it when the Sun sets. There are no drops below the ground, so the lower part of the cone is empty. At most a half circle remains.
:::

::: answer exr:col-tv
(a) $\qty{0.315}{mm}$. (b) $\qty{1.1}{m}$. (c) No.
:::

::: solution exr:col-tv
(a) $\qty{1.21}{m}/3840 = \qty{3.15e-4}{m} = \qty{0.315}{mm}$.

(b) As in @ex:col-pixel, $L = \qty{3.15e-4}{m}/(2.909 \times 10^{-4}) = \qty{1.1}{m}$.

(c) A screen with half as many pixels across, 1920, has pixels $\qty{0.630}{mm}$ apart. They merge beyond $\qty{6.30e-4}{m}/(2.909 \times 10^{-4}) = \qty{2.2}{m}$. A sofa at $\qty{3}{m}$ is beyond both limits, so a sharp eye sees no pixels on either screen and cannot tell them apart.
:::

::: answer exr:col-filters
(a) Above $\qty{600}{nm}$; below $\qty{500}{nm}$. (b) Red and blue. (c) Almost nothing: the mix looks black or dark brown.
:::

::: solution exr:col-filters
(a) Yellow passes from $\qty{500}{nm}$ up, and magenta passes above $\qty{600}{nm}$ in that range, so both pass the band above $\qty{600}{nm}$. Cyan passes below $\qty{600}{nm}$, and magenta passes below $\qty{500}{nm}$ in that range, so both pass the band below $\qty{500}{nm}$.

(b) The band above $\qty{600}{nm}$ excites mainly the L cones and looks red. The band below $\qty{500}{nm}$ excites mainly the S cones and looks blue.

(c) The red paint returns light only above $\qty{600}{nm}$, and the green paint absorbs all of that. The green paint returns light only from $\qty{500}{nm}$ to $\qty{570}{nm}$, and the red paint absorbs all of that. Nothing is returned by both, so the perfect mix would be black. Real paints leak a little, so the mix looks a dark brown. Mixed as lights on a screen, the same two colours would make yellow.
:::

::: answer exr:col-yellow-gap
(a) $y = 0.4741$. (b) Outside, since the yellow line lies above the edge of the triangle. (c) A slightly paler yellow.
:::

::: solution exr:col-yellow-gap
(a) Along the line, $x$ falls from 0.6991 to 0.1709 while $y$ rises from 0.3009 to 0.8062. At $x = 0.5181$ the fraction of the way is $(0.6991 - 0.5181)/(0.6991 - 0.1709) = 0.3427$. So
$$ y = 0.3009 + 0.3427 \times (0.8062 - 0.3009) = 0.4741 . $$

(b) The yellow line has $y = 0.4818$, above the line at the same $x$. The edge of the chart bulges outward between $\qty{530}{nm}$ and $\qty{630}{nm}$, so the yellow line lies a little outside the triangle of the screen.

(c) The screen can match the brightness and the hue of the yellow. But its best match lies on the edge of the triangle, nearer to white. It shows a slightly paler yellow. The gap is small, $0.008$ in $y$, and few people notice it.
:::

::: answer exr:col-lab-single
(a) $\qty{51.3}{°}$. (b) $\qty{42.5}{°}$. (c) The second; the first ignores that the ray leaves near the edge of the glass.
:::

::: solution exr:col-lab-single
(a) $\arctan(15.0/12) = 51.3^\circ$.

(b) $\arctan((15.0 - 4.0)/12) = \arctan(11.0/12) = 42.5^\circ$.

(c) The second angle is close to the rainbow angle of $\qty{42.4}{°}$ for red. The ray does not leave from the centre of the glass, so the straight line of $s$ against $d$ does not pass through zero. The first angle treats it as if it did, and it comes out far too large. The fit of @fig:col-lab-fit finds the constant from all five readings, so it does not need to know the size of the glass.
:::
