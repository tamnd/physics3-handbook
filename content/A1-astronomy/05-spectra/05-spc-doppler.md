---
title: The Doppler shift
---

In the laboratory, the line H$\alpha$ of hydrogen sits at $\qty{656.28}{nm}$ in air, whatever lamp gives it. Each line of an element has such a fixed wavelength. In the spectrum of a star the same pattern of lines appears, but each line sits a little to one side. The pattern still tells which element it is (@sec:spc-lines), and the shift tells something new: how the star moves. This section measures that motion with the Doppler effect of Volume M2 (@sec:wsp-light-doppler).

## The shift of a line

To see how a motion shifts a line, follow the crests of the light. A star sends out light with the period $T_0$, so in its own frame the crests are $\lambda_0 = cT_0$ apart. This is the wavelength at rest, the one the laboratory measures. Now let the star move away from us at the speed $v_\mathrm{r}$, @fig:spc-doppler-crests.

::: figure fig:spc-doppler-crests {fig=a1-05-doppler-crests width=0.8}
The crests of the light of a star that moves away from the observer, a sketch not to scale. The star is drawn at four places one period $T_0$ apart, and each half circle is the crest it sent out from one of them. The star moves $v_\mathrm{r} T_0$ between two crests, so towards the observer the crests are $\lambda = (c + v_\mathrm{r})T_0$ apart. The speed is drawn as $v_\mathrm{r} = 0.25c$, thousands of times faster than a real star, so that the gaps show.
:::

::: derivation der:spc-radial-velocity (The shift of a line from the motion of its source)
The star sends out one crest, and one period $T_0$ later the next. In that time the first crest travels $cT_0$ towards us, and the star moves $v_\mathrm{r}T_0$ away from us. The two crests reach us $(c + v_\mathrm{r})T_0$ apart, so the wavelength we measure is
$$ \lambda = (c + v_\mathrm{r})\,T_0 = \lambda_0 + v_\mathrm{r} T_0 . $$
The shift is $\Delta\lambda = \lambda - \lambda_0 = v_\mathrm{r}T_0 = v_\mathrm{r}\lambda_0/c$. The same result follows from the formula of M2 for light at low speed, $f' = f(1 - v_\mathrm{r}/c)$ (@sec:wsp-light-doppler): then $\lambda = c/f' \approx \lambda_0 (1 + v_\mathrm{r}/c)$.
:::

The speed of a source along the line of sight is its **radial velocity** $v_\mathrm{r}$. As in @sec:dst-motions, it is positive for a source that moves away from us and negative for a source that comes closer. Solved for this speed, the derivation gives
$$ v_\mathrm{r} = c\,\frac{\Delta\lambda}{\lambda_0} , \qquad \Delta\lambda = \lambda - \lambda_0 . $$ {#eq:spc-radial-velocity}
So a source that moves away has $\Delta\lambda > 0$, and its lines move to the red. The lines of a source that comes closer move to the blue, @fig:spc-doppler-lines.

How far can we trust @eq:spc-radial-velocity? It holds for $v_\mathrm{r} \ll c$, because it is the first term of the exact formula of relativity, which Volume R1 derives. The next term is of the order $(v_\mathrm{r}/c)^2$. At $\qty{3000}{km/s}$, a hundredth of the speed of light, the formula is off by less than half a percent. The stars of the Galaxy move far slower. A motion across the line of sight gives no shift at this order. One more care: take $\lambda$ and $\lambda_0$ both in air or both in vacuum, and the ratio $\Delta\lambda/\lambda_0$ is then the same in both.

::: figure fig:spc-doppler-lines {fig=a1-05-doppler-lines width=1}
The line H$\alpha$ near $\qty{656.28}{nm}$ in three spectra, drawn as strips. Top: a star that comes closer at $\qty{100}{km/s}$. Middle: the line at rest, with a dashed line through its place. Bottom: a star that moves away at $\qty{100}{km/s}$. By @eq:spc-radial-velocity each shift is $\qty{0.219}{nm}$. The width of the line and the colours only show where the line is; they are no model of a star.
:::

::: example ex:spc-star-halpha (The speed of a star from its H$\alpha$ line)
In the spectrum of a star the line H$\alpha$ of hydrogen is at $\lambda = \qty{656.50}{nm}$ in air. In the laboratory it is at $\lambda_0 = \qty{656.28}{nm}$ in air. Find the radial velocity of the star.

The shift is $\Delta\lambda = \qty{656.50}{nm} - \qty{656.28}{nm} = \qty{0.22}{nm}$. By @eq:spc-radial-velocity
$$ v_\mathrm{r} = c\,\frac{\Delta\lambda}{\lambda_0} = \const[4]{c} \times \frac{\qty{0.22}{nm}}{\qty{656.28}{nm}} = \qty{1.0e2}{km/s} . $$
The shift is to the red, so the star moves away from us at about $\qty{100}{km/s}$. The shift is known to two digits, and so is the speed. The speed is far below $c$, so the formula holds.
:::

Read the other way, the same formula gives the shift from the speed. Barnard's star has $v_\mathrm{r} = \qty{-110.47}{km/s}$ in Gaia DR3 [@vallenari2023], so its H$\alpha$ line is shifted by $\qty{-0.2418}{nm}$, to $\qty{656.04}{nm}$. The shift is small, but a good spectrograph measures it to a small fraction of itself. Astronomers also measure many lines at once, and the mean of their shifts is more precise than the shift of any one line.

## The redshift

Every line of a moving source shifts, but the red lines shift by more nanometres than the blue ones. One number serves for all of them: divide the shift of a line by its wavelength at rest. The ratio is the **redshift** $z$ of the source:
$$ z = \frac{\Delta\lambda}{\lambda_0} = \frac{\lambda - \lambda_0}{\lambda_0} . $$ {#eq:spc-redshift}
For $v_\mathrm{r} \ll c$, @eq:spc-radial-velocity says $z = v_\mathrm{r}/c$, so $z$ depends on the motion, not on the line: every line of the source has the same $z$. The shift in nanometres then grows with the wavelength, @fig:spc-redshift-comb. A source that comes closer has $z < 0$, a blueshift.

::: figure fig:spc-redshift-comb {fig=a1-05-redshift-comb width=1 interactive=spc-doppler}
Four Balmer lines of hydrogen at rest (top) and with the redshift $z = 0.02$ (bottom), with their wavelengths in air [@kramida2026]. Each line moves by $z\lambda_0$: H$\delta$ by $\qty{8.2}{nm}$ and H$\alpha$ by $\qty{13.1}{nm}$. The redder the line, the larger its shift in nanometres, but $z$ is the same for all four.
:::

The common $z$ also gives a test, because a pattern of lines that is shifted as a whole keeps the ratios of its wavelengths. So if the four lines of @fig:spc-redshift-comb all give $z = 0.02$, they are the Balmer lines of one source that moves. If they gave four different values of $z$, the pattern would belong to another element, or to no single source. A redshift of 0.02 means $v_\mathrm{r} = \qty{6.0e3}{km/s}$, far more than any star of the Galaxy, so such speeds belong to other galaxies. Chapter 11 uses their redshifts to find how the galaxies move. Chapter 12 shows why a large redshift needs more than the formula of this section.

## How large the shifts are

A spectrograph measures a speed only if it can see the shift, so we need the size of the shifts. @fig:spc-shift-scale puts the speeds of this chapter and of Chapter 6 on one scale. At H$\alpha$ the shifts run from a few thousandths of a nanometre at the edge of the Sun to over ten nanometres for a galaxy. To see a speed $v_\mathrm{r}$, a spectrograph must separate two wavelengths that differ by $\lambda v_\mathrm{r}/c$. For $\qty{2}{km/s}$ that is one part in 150 000, so the resolving power $\lambda/\Delta\lambda$ of @sec:spc-prism-grating must be larger than 150 000.

::: figure fig:spc-shift-scale {fig=a1-05-shift-scale width=1}
The size of some speeds along the line of sight, on a log scale (bottom), and the shift of H$\alpha$ that each gives by @eq:spc-radial-velocity (top). From left to right: the edge of the Sun (@ex:spc-sun-edge), the Earth on its orbit (@ex:sky-orbit-speed), the Hyades and Barnard's star from Gaia DR3 [@vallenari2023] (@sec:dst-motions), and a galaxy with $z = 0.02$. Only the size of each speed counts here. Beyond a tenth of the speed of light (shaded) the formula of first order fails.
:::

But the telescope moves too, and its motion adds to the shift. The Earth goes around the Sun at $\qty{29.8}{km/s}$ (@ex:sky-orbit-speed) and turns on its axis at up to $\qty{0.47}{km/s}$ at the equator. Over a year, a star in the plane of the Earth's orbit seems to change its radial velocity by up to $\qty{29.8}{km/s}$ each way (@exr:spc-earth-orbit). Astronomers remove these motions, so the radial velocity in a catalogue is the speed relative to the Sun. The wavelengths of the atlas of @fig:spc-opening are moved to the frame of the Sun in the same way [@kurucz2005].

## The rotation of the Sun

The Doppler shift can also time the turning of the Sun. As the Sun turns, its two edges move along the line of sight in opposite directions. Seen from the Earth with north up, the east edge (on the left) comes towards us. The west edge (on the right) moves away, @fig:spc-sun-rotation. So a line from the east edge is shifted to the blue, and the same line from the west edge to the red.

Never look at the Sun, with the eye or through any instrument, and never point a spectroscope, a phone or binoculars at it. The measurements of this section come from solar telescopes built for them.

::: figure fig:spc-sun-rotation {fig=a1-05-sun-rotation width=1}
The rotation of the Sun in its spectrum. Left: the disk of the Sun with north up and east on the left, as on the sky, a sketch not to scale. The east edge comes towards us and the west edge moves away. Right: a model of the core of H$\alpha$ from the two edges. The profile is that of the light of the whole Sun from the Kitt Peak atlas [@kurucz2005], moved by $\qty{-0.0044}{nm}$ for the east edge and $\qty{+0.0044}{nm}$ for the west edge. The dashed line marks the core of the profile at rest.
:::

::: example ex:spc-sun-edge (The speed of the edge of the Sun)
At the east edge of the Sun the line H$\alpha$ is shifted by $\qty{-0.0044}{nm}$, and at the west edge by $\qty{+0.0044}{nm}$. Find the speed of the edge, and the time the Sun takes to turn once.

Half the difference of the two shifts is $\qty{0.0044}{nm}$. Any shift that the two edges share, from the motion of the Earth for example, drops out of the difference. By @eq:spc-radial-velocity
$$ v = c\,\frac{\Delta\lambda}{\lambda_0} = \const[4]{c} \times \frac{\qty{0.0044}{nm}}{\qty{656.28}{nm}} = \qty{2.0}{km/s} . $$
The edge goes once around a circle of radius $R_\odot = \const{R_sun}$ in the time
$$ P = \frac{2\pi R_\odot}{v} = \frac{2\pi \times \const{R_sun}}{\qty{2.0}{km/s}} = \qty{2.2e6}{s} = \qty{25}{d} . $$
The table of Fraknoi and his co-authors gives 24 days 16 hours for the equator [@fraknoi2022, Table 15.1]. It comes from sunspots and from the Doppler shift at the edge of the Sun. Both round to 25 days.
:::

Sunspots show the rotation too, as they cross the disk. Why, then, use the Doppler shift? It needs no spot, and it works for other stars as well. A distant star shows no edges, but its rotation widens each line. One side of the star shifts the line to the blue, and the other side to the red. So the width gives the speed of the edge of the star along the line of sight.

::: check chk:spc-doppler
1. A line at rest at $\qty{500.00}{nm}$ appears at $\qty{499.88}{nm}$. Does the source come closer or move away? Find its radial velocity.
2. Why does the formula $v_\mathrm{r} = c\,\Delta\lambda/\lambda_0$ fail for a galaxy with $z = 0.5$?
3. A source has $z = 0.01$. By how many nanometres are its lines H$\beta$ at $\qty{486.14}{nm}$ and H$\alpha$ at $\qty{656.28}{nm}$ shifted?
4. A star moves across the line of sight at $\qty{50}{km/s}$ and has no motion along it. How far are its lines shifted, to first order?
5. Why does the difference of the shifts at the two edges of the Sun not depend on the motion of the Earth along the line to the Sun?
:::
