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

::: answer chk:ifr-michelson
1. $x = N\lambda/2 = 200 \times \qty{294.5}{nm} = \qty{58.9}{\micro m}$.
2. $\theta_1 = \sqrt{\qty{632.8e-9}{m}/\qty{0.20e-3}{m}} = 0.056$ rad, or $3.2^\circ$.
3. Thinner. A ring sinks into the centre each time the film loses $\lambda/2$ of thickness.
4. Without C the two beams cross different thicknesses of glass. Glass has a different index for each colour, so the paths are equal for one colour at a time. White light has a coherence length of only about a micrometre, so its fringes smear out. A laser has a long coherence length, and a fixed extra path only moves its fringes.
:::

::: answer chk:ifr-mm
1. $N = 2 \times \qty{1.2}{m} \times 10^{-8}/\qty{590e-9}{m} = 0.041$.
2. A turn of $180^\circ$ puts each arm back along the same line of the motion, so the times repeat every half turn. The path difference goes as $\cos 2\varphi$.
3. The amplitude goes as $v^2$, so $v < \qty{30}{km/s} \times \sqrt{0.005/0.20} = \qty{4.7}{km/s}$.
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

## The Michelson interferometer

::: answer exr:ifr-michelson-count
(a) $x = \qty{66.5}{\micro m}$. (b) $\lambda = \qty{633}{nm}$.
:::

::: solution exr:ifr-michelson-count
(a) @eq:ifr-count gives $x = N\lambda/2 = 250 \times \qty{266}{nm} = \qty{66.5}{\micro m}$.

(b) The same equation gives $\lambda = 2x/N = \qty{100.0}{\micro m}/158 = \qty{0.633}{\micro m}$. This is the wavelength of a helium-neon laser.
:::

::: answer exr:ifr-gas-cell
(b) $n - 1 = 2.72 \times 10^{-4}$, so $n = 1.000272$. (c) 46 fringes.
:::

::: solution exr:ifr-gas-cell
(a) The beam crosses the cell twice, once out and once back. Each crossing has the optical path $nL$ with air and $L$ without it. So emptying the cell shortens the optical path of the arm by $2(n - 1)L$. The windows stay in place and add nothing.

(b) Each fringe is one wavelength of optical path, so $2(n - 1)L = N\lambda$. Then $n - 1 = 43 \times \qty{632.8e-9}{m}/\qty{0.100}{m} = 2.72 \times 10^{-4}$.

(c) $N = 2(n - 1)L/\lambda = \qty{0.100}{m} \times 2.72 \times 10^{-4}/\qty{589e-9}{m} = 46.2$, so 46 whole fringes.
:::

::: answer exr:ifr-tilt
(b) $\varepsilon = \qty{1.6e-4}{rad}$. (c) Each fringe moves sideways to the place of its neighbour, by \qty{2.0}{mm}.
:::

::: solution exr:ifr-tilt
(a) M1 and M2′ form a wedge of air of angle $\varepsilon$. Its thickness is $d = \varepsilon s$ at the distance $s$ from the line where they cross. Near the axis $\cos\theta \approx 1$, so a fringe is bright where $2\varepsilon s = m\lambda$. Each fringe follows a line of constant $s$, so the fringes are straight. Neighbouring fringes differ by $\lambda$ in $2\varepsilon s$, so they lie $\lambda/(2\varepsilon)$ apart, as for the wedge of @eq:ifr-wedge.

(b) $\varepsilon = \lambda/(2\Delta s) = \qty{632.8e-9}{m}/\qty{4.0e-3}{m} = \qty{1.6e-4}{rad}$, about $0.009^\circ$.

(c) A move of $\lambda/2$ changes the thickness by $\lambda/2$ everywhere. Each fringe then moves to the place where its neighbour was, so the pattern moves sideways by one spacing, \qty{2.0}{mm}. If the film grows thicker, each thickness moves towards the thin edge of the wedge.
:::

::: answer exr:ifr-compensator
(a) \qty{156}{\micro m}, or 246.5 fringes. (b) M2 moves away from BS by \qty{78}{\micro m}. (c) The move adds a path that is the same for every colour, but the glass adds a different path for each colour.
:::

::: solution exr:ifr-compensator
(a) The light crosses the slip twice, and each crossing adds $(n - 1)t$. So the extra optical path is $2 \times 0.52 \times \qty{0.150}{mm} = \qty{0.156}{mm}$. This is $\qty{156e-6}{m}/\qty{632.8e-9}{m} = 246.5$ fringes.

(b) White-light fringes need the two paths to be equal within about \qty{1}{\micro m}. The arm of M1 is now \qty{156}{\micro m} longer in optical path. M2 must move away from BS by half of this, $(n - 1)t = \qty{78}{\micro m}$.

(c) Suppose that $n$ changes by 0.01 across the visible. Then the path through the slip changes by $2 \times 0.01 \times \qty{150}{\micro m} = \qty{3}{\micro m}$ from violet to red. A move of M2 adds a path in air, the same for all colours. So it makes the paths equal for one colour at a time. The other colours stay out of step by up to \qty{3}{\micro m}, more than the coherence length of white light. A second slip in the other arm adds the same glass for each colour, so the paths become equal for all colours at once. This is the work of the compensator C.
:::

::: answer exr:ifr-ligo
(a) $\Delta L = \qty{4.0e-18}{m}$ and $\Delta\delta = \qty{4.7e-11}{rad}$. (b) $\Delta\delta = \qty{1.4e-8}{rad}$. (c) $\lvert\Delta I/I\rvert = 1.4 \times 10^{-8}$.
:::

::: solution exr:ifr-ligo
(a) One arm grows by $hL/2$ and the other shrinks by $hL/2$, so their difference changes by $\Delta L = hL = 1.0 \times 10^{-21} \times \qty{4.0e3}{m} = \qty{4.0e-18}{m}$. The light goes out and back, so the path difference changes by $2\Delta L$. The phase difference changes by $\Delta\delta = 2\pi \times 2\Delta L/\lambda = 4\pi \times \qty{4.0e-18}{m}/\qty{1064e-9}{m} = \qty{4.7e-11}{rad}$.

(b) Each round trip adds the same change, so 300 round trips give $300 \times \qty{4.7e-11}{rad} = \qty{1.4e-8}{rad}$.

(c) At $\delta = \pi/2$ the irradiance is $I = 2I_1$, and its slope is $\mathrm{d}I/\mathrm{d}\delta = -2I_1\sin\delta = -2I_1$. So $\Delta I = -2I_1\Delta\delta$, and $\Delta I/I = -\Delta\delta = -1.4 \times 10^{-8}$. The light must stay steady to better than about 1 part in $10^8$. The mirrors must not shake by more than \qty{4e-18}{m}, which is why they hang from fine fibres.
:::

::: hint exr:ifr-ligo
The phase difference is $2\pi$ times the path difference divided by $\lambda$, and each round trip in an arm counts that arm twice. For (c), the change of $I$ is the slope $\mathrm{d}I/\mathrm{d}\delta$ times the change of $\delta$.
:::

## Michelson and Morley

::: answer exr:ifr-mm-modern
(a) $N = 0.95$. (b) $v = \qty{1.4}{km/s}$.
:::

::: solution exr:ifr-mm-modern
(a) With $\beta = 10^{-4}$, @eq:ifr-mm-shift gives $N = 2 \times \qty{30}{m} \times 10^{-8}/\qty{633e-9}{m} = 0.95$.

(b) The amplitude of the swing is $L\beta^2/\lambda = N/2 = 0.47$ fringe at \qty{30}{km/s}. It goes as $v^2$, so an amplitude of 0.001 fringe needs $v = \qty{30}{km/s} \times \sqrt{0.001/0.47} = \qty{1.4}{km/s}$.
:::

::: answer exr:ifr-mm-times
(a) $t_\perp = (2L/c)/\sqrt{1 - \beta^2}$. (b) The difference is \qty{1.4e-15}{m}. (c) Both times become $(2L/c)/\sqrt{1 - \beta^2}$.
:::

::: solution exr:ifr-mm-times
(a) In the frame of the ether, the light travels the distance $ct_\perp/2$ on the way out, while the mirror moves on by $vt_\perp/2$. The arm of length $L$ is at a right angle to the motion, so $(ct_\perp/2)^2 = L^2 + (vt_\perp/2)^2$. This gives $t_\perp = 2L/\sqrt{c^2 - v^2} = (2L/c)/\sqrt{1 - \beta^2}$, and the way back is the same.

(b) Put $x = \beta^2$. Then $1/(1 - x) = 1 + x + x^2 + \ldots$ and $1/\sqrt{1 - x} = 1 + x/2 + 3x^2/8 + \ldots$. Their difference is $x/2 + 5x^2/8$, so $c(t_\parallel - t_\perp) = 2L(x/2 + 5x^2/8) = L\beta^2(1 + \tfrac54\beta^2)$. For the apparatus of 1887, $L\beta^2 = \qty{110}{nm}$, and the extra term is $1.25 \times 10^{-8}$ of it, \qty{1.4e-15}{m}. The approximation is good to eight figures.

(c) Replace $L$ by $L\sqrt{1 - \beta^2}$ in $t_\parallel$. Then $t_\parallel = (2L/c)\sqrt{1 - \beta^2}/(1 - \beta^2) = (2L/c)/\sqrt{1 - \beta^2}$, the same as $t_\perp$. The fringes then do not move as the apparatus turns.
:::

::: answer exr:ifr-mm-speed
(a) $v < \qty{9.9}{km/s}$. (b) $v < \qty{10.3}{km/s}$. (c) $\sqrt{1/20} = 0.22$ and $\sqrt{1/40} = 0.16$.
:::

::: solution exr:ifr-mm-speed
(a) At noon $A + 2\sigma = 0.008 + 0.014 = 0.022$ fringe. The amplitude goes as $v^2$, so $v < \qty{29.8}{km/s} \times \sqrt{0.022/0.20} = \qty{9.9}{km/s}$.

(b) In the evening $A + 2\sigma = 0.012 + 0.012 = 0.024$ fringe, so $v < \qty{29.8}{km/s} \times \sqrt{0.024/0.20} = \qty{10.3}{km/s}$.

(c) The shift and the amplitude both go as $v^2$. So a fraction $f$ of the expected shift means the fraction $\sqrt{f}$ of the orbital speed. A twentieth gives $\sqrt{0.05} = 0.22$, about a fourth. A fortieth gives $\sqrt{0.025} = 0.16$, about a sixth.
:::

## The lab

::: answer exr:ifr-lab-metals
(a) 129 fringes. (b) $\alpha = \qty{16.6e-6}{K^{-1}}$.
:::

::: solution exr:ifr-lab-metals
(a) @eq:ifr-lab-alpha gives $N = 2 \times \qty{12e-6}{K^{-1}} \times \qty{0.100}{m} \times \qty{35}{K}/\qty{652e-9}{m} = 128.8$, so about 129 fringes.

(b) The same equation gives $\alpha = \lambda N/(2L\Delta T) = \qty{652e-9}{m} \times 127/(2 \times \qty{0.100}{m} \times \qty{25}{K}) = \qty{16.6e-6}{K^{-1}}$. The tables give \qty{16.5e-6}{K^{-1}} for copper at \qty{25}{°C} [@haynes2016].
:::

::: answer exr:ifr-lab-air
(a) $\mathrm{d}n/\mathrm{d}T = -(n - 1)/T$. (b) 1.4 fringes. (c) About 1 percent of the count, as large as the other errors.
:::

::: solution exr:ifr-lab-air
(a) Write $n - 1 = k/T$. Then $\mathrm{d}n/\mathrm{d}T = -k/T^2 = -(n - 1)/T = -2.72 \times 10^{-4}/\qty{293}{K} = \qty{-0.93e-6}{K^{-1}}$.

(b) The index of the warm air falls by $5 \times 0.93 \times 10^{-6} = 4.64 \times 10^{-6}$. The light crosses the \qty{10}{cm} twice, so the optical path changes by $2 \times \qty{0.10}{m} \times 4.64 \times 10^{-6} = \qty{0.93}{\micro m}$. This is $\qty{0.93}{\micro m}/\qty{0.652}{\micro m} = 1.4$ fringes.

(c) The rod gives 127 fringes as it cools from 50 to \qty{32}{°C}. The 1.4 fringes of the air are about 1 percent of this, as large as the error from the wavelength. So the warm air matters at this level, and a slow cooling with a shield round the rod keeps it small.
:::
