---
title: Spatial coherence
---

Young lit his two slits with sunlight that came through a small hole in a shutter. Why the hole? Without it, the fringes of the two slits wash out. So far this chapter has asked how long light keeps its phase along the beam. This section asks how far across the beam two points of the light keep step. The answer depends on the angle that the source fills, not on its colours.

## A source of finite size

Put a point source on the axis in front of two pinholes a distance $d$ apart. It gives the fringes of Young, with the bright centre on the axis of the screen. Now move the source a little off the axis, so that it is seen at the angle $\alpha$ from the pinholes. Its light reaches one pinhole later than the other by the path $d\alpha$. So its fringes have the same spacing, but they shift across the screen by the fraction $d\alpha/\lambda$ of a fringe.

A real source is a crowd of such points. Different points of a lamp send light with unrelated phases, so their fringes add in irradiance (@sec:coh-wave-trains). Each point gives its own set of fringes, shifted by its own amount. When the shifts spread over a whole fringe, bright fringes of some points fall on dark fringes of others. The screen turns grey (@fig:coh-finite-source).

::: figure fig:coh-finite-source {fig=e3-08-finite-source width=1 interactive=coh-source-size}
How a wide source washes out the fringes of two pinholes. (a) The fringes on the screen from five points across a strip source, each shifted by its own angle, drawn thin. Their sum, drawn thick, still has fringes, but with a lower visibility. (b) The same for a source four times wider. The fringes of the five points now cover a whole fringe, and their sum is flat.
:::

How wide may the source be? Take a strip of even brightness that fills the angle $\theta_\mathrm{s}$, seen from the pinholes. The shifts then run evenly over the range $d\theta_\mathrm{s}/\lambda$ of a fringe.

::: derivation der:coh-strip (The fringes of a strip source)
A point at the angle $\alpha$ gives on the screen the irradiance $I_0[1 + \cos(2\pi y d/\lambda L + 2\pi d\alpha/\lambda)]$, where $y$ is the place on the screen at the distance $L$. Take the mean over $\alpha$ from $-\theta_\mathrm{s}/2$ to $\theta_\mathrm{s}/2$. The constant term stays. With $u = \pi d\theta_\mathrm{s}/\lambda$, the mean of the cosine is
$$ \frac{1}{\theta_\mathrm{s}} \int_{-\theta_\mathrm{s}/2}^{\theta_\mathrm{s}/2} \cos\!\left(\frac{2\pi y d}{\lambda L} + \frac{2\pi d\alpha}{\lambda}\right) \mathrm{d}\alpha = \frac{\sin u}{u}\,\cos\frac{2\pi y d}{\lambda L} . $$
Expand the cosine of the sum. The phase $2\pi d\alpha/\lambda$ runs evenly from $-u$ to $u$, and the mean of its cosine over that range is $\sin u/u$. The term with its sine is odd in $\alpha$, so it drops out. The fringes keep their places and their spacing, and their visibility is $\lvert\sin u/u\rvert$.
:::

So a strip source gives fringes with the visibility
$$ \mathcal{V} = \left\lvert \frac{\sin u}{u} \right\rvert , \qquad u = \frac{\pi d\,\theta_\mathrm{s}}{\lambda} . $$ {#eq:coh-strip}
The fringes first vanish at $u = \pi$, that is, when $d = \lambda/\theta_\mathrm{s}$. This is the same sinc as the flat spectrum of @eq:coh-flat, now with the angle in place of the frequency. A round source of even brightness, such as the disc of a star, gives a similar curve with a Bessel function:
$$ \mathcal{V} = \left\lvert \frac{2J_1(u)}{u} \right\rvert , \qquad u = \frac{\pi d\,\theta_\mathrm{s}}{\lambda} . $$ {#eq:coh-disc}
Here $\theta_\mathrm{s}$ is the angular diameter of the disc, and the first zero falls at $d = 1.22\lambda/\theta_\mathrm{s}$. The same factor 1.22 returns in the diffraction of light by a round hole (@fig:coh-size-visibility).

::: figure fig:coh-size-visibility {fig=e3-08-size-visibility width=1}
The visibility of the fringes of two pinholes against $d\theta_\mathrm{s}/\lambda$. One curve is for a strip source of angular width $\theta_\mathrm{s}$ (@eq:coh-strip), the other for a round source of angular diameter $\theta_\mathrm{s}$ (@eq:coh-disc). The first zeros fall at 1 and 1.22.
:::

## The coherence width

Two points across a beam give fringes only when they are closer than about $\lambda/\theta_\mathrm{s}$. This property of the light is its **spatial coherence**, and the distance is its **coherence width**:
$$ d_\mathrm{c} = \frac{\lambda}{\theta_\mathrm{s}} . $$ {#eq:coh-width}
A source of width $b$ at the distance $R$ fills the angle $\theta_\mathrm{s} = b/R$, so $d_\mathrm{c} = \lambda R/b$. The light of a source becomes coherent over a wider patch as it travels away. Temporal coherence is set by the spread of colours in the light, and spatial coherence by the angle of the source. They are two separate properties: sunlight has a short coherence length, but behind a smaller hole its coherence width grows wider.

| Source | Angle $\theta_\mathrm{s}$ (rad) | $d_\mathrm{c}$ |
| --- | --- | --- |
| A frosted bulb \qty{5}{cm} wide, \qty{2}{m} away | $2.5 \times 10^{-2}$ | \qty{22}{\micro m} |
| The Sun | $9.30 \times 10^{-3}$ | \qty{59}{\micro m} |
| A hole \qty{0.5}{mm} across, \qty{1}{m} away | $5.0 \times 10^{-4}$ | \qty{1.1}{mm} |
| Betelgeuse | $2.29 \times 10^{-7}$ | \qty{2.4}{m} |
| A star like the Sun at 10 parsecs | $4.5 \times 10^{-9}$ | \qty{120}{m} |

: The coherence width $d_\mathrm{c} = \lambda/\theta_\mathrm{s}$ of a few sources at \qty{550}{nm}. The angle of the Sun is its diameter over its distance, and that of Betelgeuse is the angle that Michelson and Pease found [@michelson1921]. {#tbl:coh-widths}

## Young's fringes with sunlight

Sunlight on two slits a millimetre apart gives no fringes, since the Sun fills an angle of almost a hundredth of a radian. A small hole between the Sun and the slits narrows the angle, and the fringes come back.

::: example ex:coh-sun-width (The coherence width of sunlight)
The Sun has a diameter of \qty{1.392e9}{m} at the distance \qty{1.496e11}{m}. Find the spacing of two pinholes at which the fringes of green sunlight, \qty{550}{nm}, first vanish. Then let the sunlight pass first through a hole \qty{0.5}{mm} across, \qty{1.0}{m} before two slits \qty{0.30}{mm} apart. Find the visibility.

*Solution.* The Sun fills $\theta_\mathrm{s} = \qty{1.392e9}{m}/\qty{1.496e11}{m} = \qty{9.30e-3}{rad}$. The Sun is a round source, so by @eq:coh-disc the fringes first vanish at
$$ d = \frac{1.22 \times \qty{550e-9}{m}}{\qty{9.30e-3}{}} = \qty{72}{\micro m} . $$
Pinholes must be a few hundredths of a millimetre apart to show fringes in direct sunlight. The hole fills $\theta_\mathrm{s} = \qty{0.5e-3}{m}/\qty{1.0}{m} = \qty{5.0e-4}{rad}$. Then $u = \pi \times \qty{0.30e-3}{m} \times \qty{5.0e-4}{} / \qty{550e-9}{m} = 0.857$, and $2J_1(u)/u = 0.91$ from the series $2J_1(u)/u = 1 - u^2/8 + u^4/192$. The fringes are clear, with a visibility of 0.91.
:::

## Michelson's stellar interferometer

A star is a round source too small to see as a disc in any telescope of 1920. But its angle can be found from fringes. Michelson put a steel beam 20 feet long, about \qty{6.1}{m}, across the top of the 100-inch telescope at Mount Wilson. Two outer mirrors on the beam caught the light of the star at the distance $d$ apart. Two inner mirrors sent both beams into the telescope, which brought them together in its focus as fringes (@fig:coh-stellar). The outer mirrors could slide along the beam to change $d$.

::: figure fig:coh-stellar {fig=e3-08-stellar width=1}
Michelson's stellar interferometer, not to scale. (a) The outer mirrors M1 and M4 on the steel beam are a distance $d$ apart. They send the light of the star by way of M2 and M3 into the telescope, which makes fringes in its focus. (b) The visibility against $d$ for a uniform disc with the angular diameter of Betelgeuse found in 1920, from @eq:coh-disc at \qty{575}{nm}. The fringes vanished at \qty{3.07}{m}.
:::

The fringes come from the outer mirrors, so their visibility follows @eq:coh-disc with $d$ the spacing of the outer mirrors. The inner mirrors set only the spacing of the fringes in the focus, wide enough for the eye. On 13 December 1920, Michelson and Pease saw no fringes of Betelgeuse with the outer mirrors 121 inches apart [@michelson1921].

::: example ex:coh-betelgeuse (The diameter of Betelgeuse)
The fringes of Betelgeuse vanished at $d = \qty{3.07}{m}$, or 121 inches. Michelson and Pease took the mean wavelength of the light as \qty{575}{nm}. Find the angular diameter of the star, and its diameter at the distance of \qty{168}{pc} found by modern models [@joyce2020].

*Solution.* For a uniform disc, @eq:coh-disc gives
$$ \theta_\mathrm{s} = \frac{1.22\,\lambda}{d} = \frac{1.22 \times \qty{575e-9}{m}}{\qty{3.07}{m}} = \qty{2.29e-7}{rad} = 0.047'' , $$
the value of 1921. One parsec is \qty{3.086e16}{m}, so the star is \qty{5.18e18}{m} away. Its diameter is $\qty{2.29e-7}{} \times \qty{5.18e18}{m} = \qty{1.19e12}{m}$, about 850 times the diameter of the Sun and wider than the orbit of Mars. Modern models give a radius of 764 solar radii [@joyce2020]. That is 10 percent below our value, the size of the error that Michelson and Pease gave.
:::

Michelson and Pease took the parallax of the star as $0.018''$, about a third of the modern distance, and found 240 million miles. They also noted that a disc darker at the edge than at the centre would be about 17 percent larger. A star is darker at its edge, so the uniform disc is only a first model. The same idea, with mirrors or telescopes hundreds of metres apart, now measures the discs of many stars.

::: check chk:coh-spatial
1. Two pinholes \qty{0.20}{mm} apart are lit at \qty{600}{nm} by a strip source that fills \qty{1.0e-3}{rad}. Find the visibility of their fringes.
2. A lamp \qty{1}{cm} wide is \qty{3}{m} from two slits. Find the coherence width at \qty{500}{nm}.
3. Does a spread of colours change the coherence width of a source? What sets it?
4. Why does the stellar interferometer have outer mirrors, and not two holes in a mask on the telescope?
:::
