---
title: Solutions
---

## Check yourself

::: answer chk:ifr-ready
1. $I_\mathrm{max} = (\sqrt{I_1} + \sqrt{I_1/4})^2 = 2.25I_1$ and $I_\mathrm{min} = (\sqrt{I_1} - \sqrt{I_1/4})^2 = 0.25I_1$.
2. $\Delta = d\sin\theta = \qty{1.0}{m} \times \sin 30^\circ = \qty{0.50}{m}$.
3. From air into water $r = (1 - 1.333)/2.333 = -0.143$, so the field changes its sign. From water into air $r = +0.143$, and the sign stays.
4. $L_\mathrm{opt} = 1.333 \times \qty{1.0}{\micro m} = \qty{1.333}{\micro m}$, and $\lambda_n = \qty{600}{nm}/1.333 = \qty{450}{nm}$.
5. $\lvert 1 + 0.5e^{i\pi/3} \rvert^2 = 1 + 0.25 + 2 \times 0.5\cos 60^\circ = 1.75$, so the modulus is 1.323.
:::

::: answer chk:ifr-two-beams
1. $I_\mathrm{max} = (2 + 1)^2 = \qty{9.0}{W/m^2}$, $I_\mathrm{min} = (2 - 1)^2 = \qty{1.0}{W/m^2}$ and $\mathcal{V} = 8/10 = 0.8$.
2. $\delta = 2\pi \times 0.75/0.60 = 2.5\pi$, which is a quarter turn past two full turns. So $\cos\delta = 0$ and $I = I_1 + I_2$: the point is halfway between bright and dark.
3. $I_2/I_1 = 0.01$, so $\mathcal{V} = 2 \times 0.1/1.01 = 0.198$.
4. The two lamps are separate sources. Their phases jump at random and independently, so the interference term averages to zero and the irradiances add.
:::

::: answer chk:ifr-young
1. $\Delta y = \qty{532e-9}{m} \times \qty{1.5}{m}/\qty{0.50e-3}{m} = \qty{1.60}{mm}$.
2. Farther apart, since $\Delta y = \lambda L/d$ grows as $d$ shrinks.
3. The central fringe is white. The inner edge of the first bright fringe is blue or violet, because short waves have the smallest spacing.
4. Near grazing incidence the reflected field is turned over, $r \to -1$, so the two beams meet half a turn out of step.
5. $0.0000174 \times \qty{2.54e7}{nm} = \qty{442}{nm}$.
:::

::: answer chk:ifr-films
1. Dark where $2nd = m\lambda$, so $d = m\lambda/(2n) = \qty{225}{nm}$ and \qty{450}{nm}.
2. Both. Air to water and water to glass each go to a higher index.
3. $\alpha = \lambda/(2\Delta x) = \qty{550e-9}{m}/\qty{0.40e-3}{m} = \qty{1.4e-3}{rad}$.
4. $r_3 = \sqrt{3 \times \qty{589e-9}{m} \times \qty{1.0}{m}} = \qty{1.33}{mm}$.
5. $d = \qty{650}{nm}/(4 \times 1.377) = \qty{118}{nm}$.
:::

## Two beams

::: answer exr:ifr-visibility
(a) $\mathcal{V} = 0.6$ and $I_\mathrm{max}/I_\mathrm{min} = 4$. (b) $I_2/I_1 = (2 - \sqrt{3})^2 = 0.0718$.
:::

::: solution exr:ifr-visibility
(a) With $I_2 = I_1/9$, $\sqrt{I_1I_2} = I_1/3$. So $\mathcal{V} = (2/3)/(10/9) = 0.6$. Also $I_\mathrm{max} = (1 + 1/3)^2I_1 = 1.778I_1$ and $I_\mathrm{min} = (1 - 1/3)^2I_1 = 0.444I_1$, so their ratio is 4.

(b) Put $x = I_2/I_1$. Then $2\sqrt{x}/(1 + x) = 0.5$, so $x - 4\sqrt{x} + 1 = 0$. This is a quadratic in $\sqrt{x}$, with the root $\sqrt{x} = 2 - \sqrt{3} = 0.268$ below 1. So $x = 0.0718$: a beam with 7 percent of the power gives fringes of visibility one half.
:::

::: answer exr:ifr-max-visibility
(a) $(\sqrt{I_1} - \sqrt{I_2})^2 \ge 0$ gives $2\sqrt{I_1I_2} \le I_1 + I_2$. (b) The mean is $I_1 + I_2$.
:::

::: solution exr:ifr-max-visibility
(a) $(\sqrt{I_1} - \sqrt{I_2})^2 = I_1 + I_2 - 2\sqrt{I_1I_2}$, and a square is never negative. So $2\sqrt{I_1I_2} \le I_1 + I_2$, and $\mathcal{V} \le 1$. The square is zero only if $\sqrt{I_1} = \sqrt{I_2}$, so $\mathcal{V} = 1$ only for equal beams.

(b) The mean of $\cos\delta$ over a full turn is $(1/2\pi)\int_0^{2\pi}\cos\delta\,\mathrm{d}\delta = 0$. So the mean of @eq:ifr-two-beam is $I_1 + I_2$, the sum of the two beams by themselves. The fringes move light from the dark places to the bright places, and the total stays the same.
:::

::: answer exr:ifr-crossed
(a) The cross term is $2E_1E_2\cos\psi\cos\delta$. (b) $\cos 90^\circ = 0$. (c) $\mathcal{V} = 0.5$.
:::

::: solution exr:ifr-crossed
(a) With complex fields $\tilde{\mathbf{E}}_1 = \mathbf{E}_1$ and $\tilde{\mathbf{E}}_2 = \mathbf{E}_2e^{i\delta}$, the mean of the squared field is half of $\lvert\mathbf{E}_1 + \mathbf{E}_2e^{i\delta}\rvert^2 = E_1^2 + E_2^2 + 2\,\mathbf{E}_1\cdot\mathbf{E}_2\cos\delta$. The dot product is $E_1E_2\cos\psi$. Multiply by $\tfrac12 c\varepsilon_0$ to get $I = I_1 + I_2 + 2\sqrt{I_1I_2}\cos\psi\cos\delta$.

(b) For $\psi = 90^\circ$ the last term is zero for every $\delta$, so $I = I_1 + I_2$ everywhere.

(c) The cross term is now half as large, so $I_\mathrm{max} = 3I_1$, $I_\mathrm{min} = I_1$ and $\mathcal{V} = 2/4 = 0.5$.
:::

::: answer exr:ifr-coherence
(a) $\ell_\mathrm{c} \approx \qty{30}{\micro m}$. (b) About 55 fringes, against about 2 in white light. (c) About \qty{0.2}{m}.
:::

::: solution exr:ifr-coherence
(a) $\Delta\lambda = \qty{10}{nm}$, so $\ell_\mathrm{c} \approx 550^2/10\ \mathrm{nm} = \qty{30250}{nm}$, about \qty{30}{\micro m}.

(b) The fringes last until the path difference reaches $\ell_\mathrm{c}$. Each fringe adds one wavelength of path, so the number is about $\ell_\mathrm{c}/\lambda = \lambda/\Delta\lambda = 55$. White light with $\Delta\lambda \approx \qty{300}{nm}$ gives $550/300$, about 2, as in @fig:ifr-white-fringes.

(c) $\ell_\mathrm{c} \approx (\qty{632.8}{nm})^2/\qty{0.002}{nm} = \qty{2.0e8}{nm} = \qty{0.20}{m}$.
:::

## Slits and mirrors

::: answer exr:ifr-young-measure
$\lambda = \qty{630}{nm}$.
:::

::: solution exr:ifr-young-measure
Eleven fringes in a row span ten spacings, so $\Delta y = \qty{2.70}{mm}$. @eq:ifr-spacing gives $\lambda = \Delta y\,d/L = \qty{2.70e-3}{m} \times \qty{0.70e-3}{m}/\qty{3.00}{m} = \qty{6.3e-7}{m} = \qty{630}{nm}$. Measuring across many spacings makes the small error of each mark count less.
:::

::: answer exr:ifr-young-shift
(a) $\Delta y = \qty{3.80}{mm}$. (b) 8.22 fringes, or \qty{41.6}{mm}, towards the covered slit.
:::

::: solution exr:ifr-young-shift
(a) In water the wavelength is $\lambda/n$ (@eq:lit-lambda-n), so the spacing falls to $\qty{5.06}{mm}/1.333 = \qty{3.80}{mm}$. The paths are the same, but each holds 1.333 times as many waves.

(b) The sheet adds the optical path $(n - 1)t = 0.52 \times \qty{10}{\micro m} = \qty{5.2}{\micro m}$ to one beam. This is $5.2/0.6328 = 8.22$ wavelengths, so the pattern moves by 8.22 fringes, $8.22 \times \qty{5.06}{mm} = \qty{41.6}{mm}$. The point of equal optical paths moves to the side of the covered slit, whose geometric path must be shorter. The extra \qty{5.2}{\micro m} is far less than the coherence length of a laser, so the fringes stay sharp. In white light they would vanish from the middle of the screen.
:::

::: answer exr:ifr-cliff
(b) Zero at the horizon; the first maximum at $0.269^\circ$. (c) $0.537^\circ$.
:::

::: solution exr:ifr-cliff
(a) The calm sea acts as a mirror. The dish receives the reflected wave as if it were an image of the dish at the depth $h$ below the sea. The dish and its image are $2h$ apart along the vertical, and the far source sends parallel rays at the elevation $\theta$. As for two slits (@eq:itf-far-delta), the path difference is $2h\sin\theta$.

(b) The reflection adds half a turn, so $\delta = 2\pi(2h\sin\theta)/\lambda + \pi$. At the horizon $\delta = \pi$, and the two waves cancel: the signal is zero. The first maximum has $2h\sin\theta = \lambda/2$, so $\sin\theta = 1.50/320 = 0.00469$ and $\theta = 0.269^\circ$.

(c) Neighbouring maxima differ by $\lambda$ in $2h\sin\theta$. For small angles the elevation changes by $\lambda/(2h) = \qty{9.38e-3}{rad} = 0.537^\circ$. The cliff is Lloyd's mirror for radio waves, with the dish at the screen and the source and its image far away.
:::

::: hint exr:ifr-cliff
Replace the reflection by an image of the dish below the sea. Then treat the dish and its image as two slits that receive one plane wave.
:::

## Thin films

::: answer exr:ifr-soap-400
(a) \qty{711}{nm} and \qty{427}{nm}. (b) \qty{533}{nm}. (c) Purple.
:::

::: solution exr:ifr-soap-400
(a) $2nd = 2 \times 1.333 \times \qty{400}{nm} = \qty{1066.4}{nm}$. Bright wavelengths are $2nd/(m + \tfrac12)$: 2132.8, 710.9, 426.6 and \qty{304.7}{nm}. In the visible range they are \qty{711}{nm}, dark red, and \qty{427}{nm}, violet.

(b) Dark wavelengths are $2nd/m$: 1066.4, 533.2 and \qty{355.5}{nm}. Green light of \qty{533}{nm} is not reflected.

(c) Red and violet without green look purple. The film of @ex:ifr-soap-300 did the opposite: it reflected green and lost violet.
:::

::: answer exr:ifr-oil
(a) $d = \qty{536}{nm}$. (b) \qty{592}{nm} and \qty{423}{nm}.
:::

::: solution exr:ifr-oil
(a) Oil on water has one reflection turned over, so bright wavelengths satisfy $2nd = (m + \tfrac12)\lambda$. Neighbouring orders give $(m + \tfrac12) \times 630 = (m + \tfrac32) \times 450$, so $180m = 360$ and $m = 2$. Then $2nd = 2.5 \times \qty{630}{nm} = \qty{1575}{nm}$, and $d = 1575/(2 \times 1.47)\ \mathrm{nm} = \qty{536}{nm}$.

(b) Snell's law gives $\sin\theta_\mathrm{t} = 0.5/1.47 = 0.340$, so $\cos\theta_\mathrm{t} = 0.940$. By @eq:ifr-film-rule each bright wavelength shrinks by this factor, to $630 \times 0.940 = \qty{592}{nm}$ and $450 \times 0.940 = \qty{423}{nm}$. The colours shift towards the blue as you look at a greater slant.
:::

::: answer exr:ifr-hair
(a) $\alpha = \qty{1.18e-3}{rad}$. (b) \qty{88}{\micro m}. (c) The fringes move closer, to \qty{0.188}{mm}.
:::

::: solution exr:ifr-hair
(a) The 41 fringes span 40 spacings, so the spacing is $\qty{10.0}{mm}/40 = \qty{0.250}{mm}$. @eq:ifr-wedge gives $\alpha = \lambda/(2\Delta x) = \qty{589e-9}{m}/\qty{0.500e-3}{m} = \qty{1.18e-3}{rad}$.

(b) The hair is at \qty{75.0}{mm} from the line of contact, so its thickness is $\alpha \times \qty{75.0}{mm} = \qty{0.088}{mm}$, or \qty{88}{\micro m}. This is a typical thickness for a human hair.

(c) In water the wavelength is $\lambda/1.333$, so the spacing falls to $\qty{0.250}{mm}/1.333 = \qty{0.188}{mm}$. The reflections from glass into water and from water into glass keep the same signs, so the line of contact stays dark. The fringes are fainter, because the faces reflect less.
:::

::: answer exr:ifr-newton-water
(b) $1/\sqrt{1.333} = 0.866$ for the diameters, near Newton's $7/8 = 0.875$, and $1/1.333 = 0.750$ for the gaps, his $3/4$. (c) $r_{10} = \qty{3.15}{mm}$.
:::

::: solution exr:ifr-newton-water
(a) The ray that crosses the gap now has the optical path $2nd$. Glass to water keeps the sign and water to glass turns it over, so there is still one half turn. Dark rings have $2nd = m\lambda$, and with $d = r^2/(2R)$ this gives $r_m = \sqrt{m\lambda R/n}$.

(b) At a given ring the gap is $1/n = 0.750$ times the gap with air, which is Newton's three to four. The diameters shrink by $1/\sqrt{n} = 0.866$, close to his seven to eight, or 0.875. Newton guessed that the ratio of the gaps is the ratio of the sines of refraction, which is $1/n$.

(c) $r_{10} = \qty{3.64}{mm}/\sqrt{1.333} = \qty{3.15}{mm}$.
:::

::: answer exr:ifr-coating-design
(b) $R \approx 0.0123$, against 0.0125 from the full sum. (c) A glass with $n_\mathrm{g} = n_\mathrm{c}^2 = 1.90$.
:::

::: solution exr:ifr-coating-design
(a) A quarter-wave layer has $D = \pi$ and $e^{-iD} = -1$, so $r = (r_1 - r_2)/(1 - r_1r_2)$. With $r_1 = (1 - n_\mathrm{c})/(1 + n_\mathrm{c})$ and $r_2 = (n_\mathrm{c} - n_\mathrm{g})/(n_\mathrm{c} + n_\mathrm{g})$, multiply the top and the bottom by $(1 + n_\mathrm{c})(n_\mathrm{c} + n_\mathrm{g})$. The top becomes $2(n_\mathrm{g} - n_\mathrm{c}^2)$ and the bottom becomes $2(n_\mathrm{g} + n_\mathrm{c}^2)$. Squaring $r$ gives @eq:ifr-coating-r.

(b) $r_1 = -0.37851/2.37851 = -0.15914$ and $r_2 = -0.14001/2.89703 = -0.04833$. Then $r \approx -0.11081$ and $R \approx 0.0123$. The full sum gives 0.0125, so the two beams carry almost all of the effect.

(c) The reflection vanishes when $n_\mathrm{g} = n_\mathrm{c}^2 = 1.90$. A dense flint glass with an index near 1.90 would reflect almost nothing at \qty{550}{nm} with one layer of MgF₂.
:::

::: hint exr:ifr-coating-design
In (a), put $e^{-iD} = -1$, write $r_1$ and $r_2$ with the indices, and clear the fractions. Multiply out the products, and the cross terms cancel in pairs.
:::
