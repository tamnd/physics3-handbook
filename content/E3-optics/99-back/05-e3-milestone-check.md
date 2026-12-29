---
title: The milestone check
---

The milestone of this book has two parts. In the first you photograph the patterns of a hair, a slit and a grating in the beam of the pointer (Chapters 10 and 11). You then lay the Fourier transforms of their shapes over the photos. In the second you build a spectrometer from a DVD and a phone and split the yellow line of sodium into its two lines (Chapter 12). This page puts the results side by side. Then it gives two problems for each of the five parts of the book, and each problem joins two or more chapters. Before you read a row, find the result of your own run, or redo the analysis on paper. If a row puzzles you, read the section in brackets again.

## The hair and the slit

| Aperture | Slope of $D_m$ against $m$ (mm) | Width from @eq:dif-lab-width | Model of the simulation | Check |
| --- | --- | --- | --- | --- |
| hair | $35.24 \pm 0.09$ | $73.8 \pm \qty{0.7}{\micro m}$ | \qty{74}{\micro m} | hair of young adults, $69 \pm 8$ to $89 \pm \qty{7}{\micro m}$ [@loussouarn2016] |
| slit of two razor blades | $26.19 \pm 0.14$ | \qty{99.3}{\micro m} | \qty{100}{\micro m} | one sheet of printer paper |

: The widths of the simulated record of @sec:dif-hair-lab, from the gaps of @tbl:dif-lab-gaps, with the wall at $L = \qty{2.00}{m}$ and the light at \qty{650}{nm}. {#tbl:e3-ms-widths}

The fit gives the slope to 0.3 percent, and the label of the pointer adds 0.8 percent, so the width is good to about 1 percent. A micrometer that reads to \qty{0.01}{mm} gives 0.07 or \qty{0.08}{mm}, about ten times as coarse. The hair and the slit give the same law, because by Babinet's principle a strip and a slit of the same width have the same pattern outside the centre (@sec:dif-babinet).

## Patterns against transforms

| Quantity | Measured | From the transform | Gap |
| --- | --- | --- | --- |
| tops of the side bands of the slit (mm) | 18, 31, 44 | 18.2, 31.3, 44.2 | below 1 percent |
| $I/I_0$ of the side bands | 0.044, 0.018, 0.008 | 0.047, 0.016, 0.008 | within one pixel value |
| width of the slit, from the gaps | \qty{102}{\micro m} | | |
| period of the grating, orders 1, 2, 3 | 10.02, 9.97, \qty{10.02}{\micro m} | \qty{10.00}{\micro m}, 100 lines per millimetre | 0.3 percent |
| period of the mesh, from its dots at $f = \qty{0.50}{m}$ | \qty{0.246}{mm} | \qty{0.25}{mm} from a count of 40 openings in \qty{10}{mm} | 2 percent |

: The simulated record of @sec:fop-milestone-lab against the transforms of the apertures, with the slit and the grating at \qty{2.00}{m} and \qty{1.00}{m} from the wall. {#tbl:e3-ms-transforms}

The bands of the slit agree with $\lvert T\rvert^2$ only after the pixel values are turned back into irradiance with the power 2.2. The raw values would put a quarter of the light of the centre into the first band, five times too much. The slit is a new one, set with a strip of paper, so its width differs a little from the slit of Chapter 10. The mesh shows the other side of the transform: the lens of the glasses brings the far pattern to its focal plane, \qty{0.50}{m} away (@sec:fop-lens).

## The sodium doublet

| Light | D2 (nm) | D1 (nm) | Distance (nm) | Pixels apart |
| --- | --- | --- | --- | --- |
| sunlight on paper, dark lines | $589.03 \pm 0.05$ | $589.64 \pm 0.05$ | $0.61 \pm 0.06$ | 4.2 |
| low-pressure sodium lamp, bright lines | $589.01 \pm 0.05$ | $589.61 \pm 0.05$ | $0.60 \pm 0.06$ | 4.1 |
| NIST, in air [@kramida2026] | 588.995 | 589.592 | 0.597 | |

: The D lines of the simulated record of @sec:grt-dvd-lab. The calibration on five lines of mercury gave the track spacing $d = \qty{736.2}{nm}$ and $\theta_\mathrm{c} = 49.84^\circ$, with $k = \qty{0.146}{nm}$ for each pixel near \qty{589}{nm}. {#tbl:e3-ms-doublet}

All four lines agree with NIST within their uncertainty, and both distances agree with \qty{0.597}{nm} within one standard deviation. So the two lines are split, and their distance is measured to 10 percent. The fit puts the track spacing 0.7 percent below the \qty{741}{nm} of the model DVD, well within the standard. Outside the lines of mercury the calibration extrapolates, and H$\alpha$ reads \qty{0.14}{nm} high.

## What the two parts share

Both parts read a length from a pattern of light, and both use the same equation in two directions. In the first part the wavelength is known, and the pattern gives the width of a hair or the period of a grating. In the second the period of the DVD is first found from known lines, and then the pattern gives the unknown wavelengths. In both, the scale of the pattern is $\lambda/d$, and the sharpness of a feature is set by the number of periods or the width of the aperture that the light covers. The second part needs no more than about a thousand tracks of the DVD, because the D lines differ by about one part in a thousand of their wavelength (problems 5 and 8 below).

## Part I: rays and images

Solve each problem on paper before you read its answer. The answers of each part follow its two problems.

1. This problem is for paper only. The objective of the telescope of @lab:opi-two-lens-telescope, with $f_\mathrm{o} = \qty{101.8}{mm}$ and an opening of $D = \qty{40.0}{mm}$, makes an image of the Sun on a card. Find the diameter of the image (@eq:lit-sun-angle). Find the factor by which the irradiance on the card exceeds that of sunlight, if each of the two faces of the lens reflects 4 percent (@eq:frs-normal-rt), and the irradiance for sunlight of \qty{1.0}{kW/m^2}. Find the radius of the Airy disc at \qty{550}{nm} (@eq:opi-airy-radius), and decide whether diffraction or the size of the Sun sets the size of the image. (Chapters 1, 3, 4 and 10)
2. The same telescope has the eyepiece $f_\mathrm{e} = \qty{25.9}{mm}$. Find the smallest angle that its objective resolves at \qty{550}{nm} (@eq:dif-rayleigh). Find the smallest angle that the eye resolves through the telescope, if the naked eye resolves $1'$ (@sec:opi-resolution). Which of the two limits the telescope, and what is the smallest detail it shows on a wall \qty{25}{m} away? Find the focal length of the eyepiece that makes the two limits equal. (Chapters 4 and 10)

### Answers

1. The image has the diameter $f_\mathrm{o}\alpha_\odot = \qty{101.8}{mm} \times 9.30 \times 10^{-3} = \qty{0.947}{mm}$. The lens collects the light of an area $(D/d)^2 = (40.0/0.947)^2 = 1785$ times that of the image, and passes $0.96^2 = 0.92$ of it. So the card gets about 1650 times the irradiance of sunlight, about \qty{1.6}{MW/m^2}. This is why a lens left in the sun can start a fire. The lens has $N = 101.8/40.0 = 2.55$, so $r_\mathrm{A} = 1.22 \times \qty{550}{nm} \times 2.55 = \qty{1.7}{\micro m}$. The image has a radius of \qty{473}{\micro m}, 280 times that of the Airy disc, so the size of the Sun sets it. The image is a picture of the disc of the Sun.
2. The objective resolves $\theta_\mathrm{R} = 1.22 \times \qty{550}{nm}/\qty{40.0}{mm} = 1.68 \times 10^{-5}$ rad. The magnification is $f_\mathrm{o}/f_\mathrm{e} = 3.93$. The eye resolves $1' = 2.91 \times 10^{-4}$ rad, and through the telescope $2.91 \times 10^{-4}/3.93 = 7.40 \times 10^{-5}$ rad, 4.4 times the limit of the objective. So the eye limits. On the wall the telescope shows details of $\qty{25}{m} \times 7.40 \times 10^{-5} = \qty{1.85}{mm}$, while the limit of the objective is \qty{0.42}{mm}. The two limits are equal at the magnification $2.91 \times 10^{-4}/1.68 \times 10^{-5} = 17.3$, with $f_\mathrm{e} = \qty{101.8}{mm}/17.3 = \qty{5.9}{mm}$. A stronger eyepiece makes the image larger but shows no new detail.

## Part II: light as a vector wave

3. Sunlight falls on a calm lake, $n = 1.333$, at Brewster's angle. Find the angle of incidence (@eq:frs-brewster), the angle of refraction, and the share of the sunlight that the lake reflects (@eq:frs-sine-forms). Which way does the field of the reflected light point? A pair of polarizing sunglasses, taken as ideal sheets, has its axis tilted $10^\circ$ from the vertical. Find the share of the sunlight that reaches the eye after the lake and the glasses (@eq:pol-malus-real). (Chapters 5 and 6)
4. A right-angle prism of N-BK7, $n = 1.5168$, sends light back the way it came. The light enters its long face square, and reflects at the two short faces, each at $45^\circ$. Show that both reflections are total. Find the phase difference $\Delta$ between p and s at one reflection (@eq:frs-tir-delta) and after both. Linear light enters at $45^\circ$ to the plane of incidence. Describe the light that leaves (@sec:pol-states), with the direction of its long axis in fixed axes. Which linear states leave unchanged? (Chapters 5 and 6)

### Answers

3. $\tan\theta_\mathrm{B} = 1.333$, so $\theta_\mathrm{B} = 53.1^\circ$. At Brewster's angle the reflected and the refracted rays are at a right angle, so $\theta_2 = 36.9^\circ$. Then $R_\mathrm{s} = \sin^2(\theta_1 - \theta_2)/\sin^2(\theta_1 + \theta_2) = \sin^2 16.2^\circ = 0.078$, and $R_\mathrm{p} = 0$. Half of the unpolarized sunlight is s, so the lake reflects 0.039 of it, all with the field across the plane of incidence, which is horizontal. The axis of the glasses makes $80^\circ$ with that field and passes $\cos^2 80^\circ = 0.030$ of it. So $0.030 \times 0.039 = 0.0012$ of the sunlight reaches the eye, 3 percent of the glare. With the axis vertical, none would.
4. The critical angle is $\arcsin(1/1.5168) = 41.2^\circ$, less than $45^\circ$, so both reflections are total. With $n = 1/1.5168$, $\tan(\Delta/2) = \cos 45^\circ\sqrt{0.5 - 0.4347}/0.5 = 0.362$, so $\Delta = 39.8^\circ$ at each reflection. The two reflections share one plane of incidence, so the phases add to $79.5^\circ$. The faces at normal incidence change no phase. Where does the ellipse point? Take fixed axes, with $x$ in the plane of incidence and $y$ across it. With the reference arrows of @sec:frs-coefficients, $r_\mathrm{s} = \mathrm{e}^{\mathrm{i}\delta_\mathrm{s}}$ and $r_\mathrm{p} = -\mathrm{e}^{\mathrm{i}\delta_\mathrm{p}}$ (@sec:frs-tir). Follow the arrows through both faces: the $y$ part comes back multiplied by $\mathrm{e}^{2\mathrm{i}\delta_\mathrm{s}}$, and the $x$ part by $-\mathrm{e}^{2\mathrm{i}\delta_\mathrm{p}}$. Without the phase shifts, a line at $45^\circ$ to the plane of incidence would come back at $45^\circ$ on the other side, at right angles to the line it came in on. The phase difference of $79.5^\circ$ opens that line into an ellipse. Its long axis lies along the mirrored line, and its axis ratio is $\tan 39.8^\circ = 0.83$. Light that is linear in the plane of incidence or across it has only one part and leaves linear.

## Part III: interference

5. A low-pressure sodium lamp lights the Michelson of @lab:ifr-michelson-kitchen. Its two lines are at 588.995 and \qty{589.592}{nm} in air (@tbl:e3-lines), and the paths run in air. Find the difference $\Delta\sigma$ of their wavenumbers. With @eq:coh-doublet, find how far the mirror moves from equal paths to the first loss of the fringes, and from one return of the fringes to the next. How many fringes pass in that move? Compare the number with $\lambda/\delta\lambda$ for the doublet. (Chapters 7, 8 and 12)
6. An etalon of two mirrors with $R = 0.90$ and an air gap of \qty{0.10}{mm} looks at the same lamp. Find its finesse (@eq:fpi-finesse), its order $m$ at \qty{589.3}{nm} along the normal, its resolving power (@eq:fpi-resolving) and the smallest $\delta\lambda$ that it resolves. Find its free spectral range in hertz and in nanometres (@eq:fpi-fsr). Does it split the D lines without mixing the orders? (Chapters 9 and 12)

### Answers

5. $\Delta\sigma = 1/\qty{588.995}{nm} - 1/\qty{589.592}{nm} = \qty{1719}{m^{-1}}$. The factor $\cos(\pi\Delta\sigma\,x)$ is zero first at the path difference $x = 1/(2\Delta\sigma) = \qty{0.291}{mm}$, which the mirror makes by moving \qty{0.145}{mm}. The visibility returns each time $x$ grows by $1/\Delta\sigma = \qty{0.582}{mm}$, a move of the mirror of \qty{0.291}{mm}. In that move $0.582\ \mathrm{mm}/\qty{589.29}{nm} = 987$ fringes pass. That is $\bar\lambda/\delta\lambda = 589.29/0.597 = 987$: one line gains a whole fringe on the other in every 987 fringes.
6. $\mathcal{F} = \pi\sqrt{0.90}/(1 - 0.90) = 29.8$. Along the normal $m = 2d/\lambda = \qty{0.20}{mm}/\qty{589.3}{nm} = 339$. The resolving power is $m\mathcal{F} = 1.01 \times 10^4$, so $\delta\lambda = \qty{0.058}{nm}$, and the D lines lie ten of these widths apart. The free spectral range is $c/2d = \qty{1.50e12}{Hz}$, or $\lambda^2/2d = \qty{1.74}{nm}$. That is three times the distance of the D lines, so the two lines of one order do not run into the next order. The etalon resolves ten times as finely as the doublet needs, with a gap of only \qty{0.1}{mm}.

## Part IV: diffraction and spectra

7. A grating has the period $d = \qty{10.0}{\micro m}$ and slits $a = \qty{5.0}{\micro m}$ wide. Light of \qty{650}{nm} falls square on it. Find the share of the light of the centre in the orders 1, 2 and 3 (@eq:grt-order-share). The grating stands in front of the reading glasses of $+2.0$ dioptres. Find where the dots lie in the focal plane of the glasses (@eq:fop-scale), with the spatial frequency $m/d$ of order $m$. (Chapters 10, 11 and 12)
8. The DVD of the sample record of @sec:grt-dvd-lab has $d = \qty{736.2}{nm}$. How many tracks must the light cover in the first order to resolve the D lines (@eq:grt-resolving), and how wide is that strip? With $k = \qty{0.146}{nm}$ for each pixel, how many pixels apart are the lines? Find the difference of path between the rays from the two edges of that strip, and compare it with problem 5. (Chapters 7, 8 and 12)

### Answers

7. With $a/d = 1/2$ the share is $\left[\sin(\pi m/2)/(\pi m/2)\right]^2$. That gives $4/\pi^2 = 0.405$ for $m = 1$, zero for $m = 2$, and $4/(9\pi^2) = 0.045$ for $m = 3$. The glasses have $f = \qty{0.50}{m}$, so the dot of order $m$ lies at $X = \lambda f m/d$, which is $m$ times \qty{32.5}{mm}, from the centre: \qty{32.5}{mm} and \qty{97.5}{mm}, with the place at \qty{65}{mm} dark. A weak second order in a photo says that the slits are not exactly half of the period.
8. $N = \lambda/\delta\lambda = 589.29/0.597 = 987$ tracks, a strip $987 \times \qty{736.2}{nm} = \qty{0.73}{mm}$ wide. The lines lie $0.597/0.146 = 4.1$ pixels apart, as in the record. In the order $m$ the rays from the two edges differ in path by $Nm\lambda = 987 \times \qty{589.3}{nm} = \qty{0.58}{mm}$. That is the move of path of problem 5, after which the two lines are a whole fringe out of step. A grating and a Michelson resolve two lines only if they make paths that differ by $\lambda^2/\delta\lambda$.

## Part V: light in matter

9. A prism of N-BK7 with $A = 60^\circ$ stands at minimum deviation for \qty{589.29}{nm}, where SCHOTT's formula gives $n = 1.51673$ and $\mathrm{d}n/\mathrm{d}\lambda = -4.15 \times 10^{-5}$ per nanometre. Find the angle of incidence (@eq:rfr-min-deviation), $\mathrm{d}\delta_\mathrm{m}/\mathrm{d}n$ (@eq:lim-prism-dn), and the angle between the two D lines. A prism resolves $\lambda/\delta\lambda = b\,\lvert\mathrm{d}n/\mathrm{d}\lambda\rvert$, where $b$ is the length of its base that the light fills. Does a prism with $b = \qty{50}{mm}$ split the D lines? Compare its spread of angle with that of the DVD of problem 8 in the first order, with the light square on the DVD. (Chapters 2, 12 and 13)
10. The optical depth of the air straight up is $\tau = 0.092$ at \qty{550}{nm} (@sec:lim-scattering). Scale it to \qty{450}{nm} and \qty{700}{nm} with @eq:lim-rayleigh-air, with the indices of @ex:lim-blue-red. Find the share of the direct sunlight that reaches the ground at each wavelength, with the Sun overhead. At $90^\circ$ from the Sun the sky has $P = 0.66$ at \qty{450}{nm} (@sec:pol-nature). Compare the share of unpolarized light in it with $\tau$ at \qty{450}{nm}, and say what the comparison suggests. (Chapters 5 and 13)

### Answers

9. $\sin\theta_1 = n\sin 30^\circ = 0.758$, so $\theta_1 = 49.3^\circ$, and $\mathrm{d}\delta_\mathrm{m}/\mathrm{d}n = 2\sin 30^\circ/\cos 49.3^\circ = 1.53$. So $\mathrm{d}\delta_\mathrm{m}/\mathrm{d}\lambda = 1.53 \times 4.15 \times 10^{-5} = 6.4 \times 10^{-5}$ rad per nanometre, and the D lines lie $3.8 \times 10^{-5}$ rad, or $7.8''$, apart. The prism resolves $\qty{50}{mm} \times 4.15 \times 10^{-5}\ \mathrm{nm^{-1}} = 2070$, more than the 987 that the doublet needs, so it splits the lines, but only in a long camera. On the DVD the first order leaves at $\sin\theta = 589.29/736.2$, $\theta = 53.2^\circ$, with $\mathrm{d}\theta/\mathrm{d}\lambda = 1/(d\cos\theta) = 2.27 \times 10^{-3}$ rad per nanometre. That is 36 times the spread of the prism, and the D lines lie $4.7'$ apart.
10. $\tau$ goes as $(n - 1)^2/\lambda^4$. At \qty{450}{nm}, $\tau = 0.092 \times (2.805/2.778)^2 \times (550/450)^4 = 0.21$. At \qty{700}{nm}, $\tau = 0.092 \times (2.758/2.778)^2 \times (550/700)^4 = 0.035$. The shares $\mathrm{e}^{-\tau}$ are 0.81 and 0.97. The air takes 19 percent of the blue from the direct beam and 3 percent of the red, so the Sun looks a little yellow even overhead. At $P = 0.66$ the sky holds 0.34 of unpolarized light. That is of the same order as $\tau = 0.21$, the chance that light scattered once is scattered again on its way down. So a large part of the unpolarized light of the sky comes from light scattered twice or more, with the ground and the dust adding the rest.
