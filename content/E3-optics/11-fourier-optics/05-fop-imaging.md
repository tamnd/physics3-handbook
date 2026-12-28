---
title: Imaging as filtering
---

Why can a microscope not show detail much finer than half a wavelength, however strong its eyepiece? Chapter 4 found a limit from the Airy disc of each point (@sec:opi-resolution). Abbe saw the same limit from the side of the transform. Every lens catches only part of the light that an object sends out, so its rim acts as a hole in a Fourier plane. This section follows his idea in a microscope, and then in a camera.

## Abbe's microscope

Put a grating of period $d$ under a microscope, and light it with a plane wave along the axis. The grating sends its light into orders. In a medium of index $n$, the order $m$ leaves at the angle $\theta$ with
$$ n\sin\theta = \frac{m\lambda}{d} , $$
where $\lambda$ is the wavelength in vacuum. In air this is @eq:fop-angle with $f_x = m/d$. The objective takes in a cone of half-angle $\alpha$. So it catches the orders with $n|\sin\theta| \le n\sin\alpha$, which is the numerical aperture $\mathrm{NA}$ of @eq:opi-na. The orders that it catches meet in the back focal plane of the objective. This plane is the Fourier plane of the microscope, and its rim is the card. The light goes on from there to form the image.

Which orders does the image need? Order 0 by itself is a plane wave, and it lights the image evenly. A plane wave carries no detail. The bars of the grating appear only when order 0 and at least one first order reach the image, and interfere there. Their fringes have the period $d$, the period of the grating. So the grating shows up only if $\lambda/d \le \mathrm{NA}$. The finest period that the image shows is
$$ d_\mathrm{min} = \frac{\lambda}{\mathrm{NA}} . $$ {#eq:fop-abbe-axial}
A finer grating sends its first orders outside the cone, and the image is plain light. This is the **Abbe theory of imaging**: the objective forms its image from the orders that it catches, and nothing else [@abbe1873]. More orders do not show finer periods. They make the bars sharper, with steeper edges (@fig:fop-orders).

::: figure fig:fop-orders {fig=e3-11-orders width=1}
The image of a grating of bars, built from some of its orders, computed. Each panel shows the irradiance across three periods. (a) Order 0 only: the image is evenly lit. (b) The orders up to $|m| = 1$: smooth bars with the right period. (c) The orders up to $|m| = 3$: sharper bars. (d) All the orders: the grating itself.
:::

Now tilt the light, so that order 0 enters at one edge of the cone, at $n\sin\theta = -\mathrm{NA}$. Order 1 then enters at $n\sin\theta = -\mathrm{NA} + \lambda/d$. It stays inside the cone as long as $\lambda/d \le 2\,\mathrm{NA}$. So oblique light shows periods down to
$$ d_\mathrm{min} = \frac{\lambda}{2\,\mathrm{NA}} , $$ {#eq:fop-abbe-oblique}
half the period that axial light shows (@fig:fop-abbe). A condenser that fills the cone of the objective with light from all directions reaches the same limit [@goodman2017]. So the finest spatial frequency that an objective can pass is $2\,\mathrm{NA}/\lambda$.

::: figure fig:fop-abbe {fig=e3-11-abbe width=1 interactive=fop-abbe}
Abbe's view of a dry objective with $\mathrm{NA} = 0.65$, in green light of \qty{550}{nm}. Top, the grating, its orders and the cone that the objective takes in. Bottom, the image. (a) Light along the axis, period \qty{1.0}{\micro m}: the orders 0 and $\pm 1$ enter, and the image shows bars. (b) Light along the axis, period \qty{0.70}{\micro m}: only order 0 enters, and the image is plain. (c) Oblique light, period \qty{0.70}{\micro m}: the orders 0 and 1 enter, and the bars come back. In the moving figure, change the aperture, the period and the light, and watch which orders get in.
:::

::: example ex:fop-microscope-cutoff (The finest period for a dry objective)
A dry objective has $\mathrm{NA} = 0.65$, and the light is green, at \qty{550}{nm}. Find the finest period of a grating that it shows in light along the axis, and in oblique light. Compare them with the limit of \qty{0.52}{\micro m} for two points from @sec:opi-resolution.

*Estimate.* The numerical aperture is a little below 1. So the finest period should be a little above one wavelength in axial light, and half that in oblique light.

*Solution.* By @eq:fop-abbe-axial, in light along the axis
$$ d_\mathrm{min} = \frac{550\,\mathrm{nm}}{0.65} = \qty{846}{nm} . $$
By @eq:fop-abbe-oblique, oblique light halves it, to \qty{423}{nm}. The highest spatial frequency that the objective passes is $2\,\mathrm{NA}/\lambda = \qty{2.36}{\micro m^{-1}}$, or 2360 lines per millimetre.

*Check.* A grating of period \qty{1.0}{\micro m} sends its first orders out at $\sin\theta = 0.55$, inside the cone, so its bars show. A grating of \qty{0.70}{\micro m} sends them to $\sin\theta = 0.79$, outside the cone. In oblique light with order 0 at $\sin\theta = -0.60$, its order 1 enters at $0.19$, and its bars show. The limit for two points, $0.61\lambda/\mathrm{NA} = \qty{516}{nm}$ by @eq:opi-microscope-limit, lies between the two answers. The tests differ, but each limit is close to the wavelength divided by the numerical aperture.
:::

A larger magnification cannot bring back an order that the objective missed. It spreads the same orders over a larger image. Once the finest detail that the orders carry is large enough for the eye, more magnification shows nothing new. Chapter 4 called this empty magnification (@sec:opi-resolution). Only a larger numerical aperture, or a shorter wavelength, shows finer detail.

## The transfer function

A camera sees objects lit by the Sun or by lamps, not by a laser. The light from two points of such an object does not keep a steady phase, so the irradiances of the points add (@sec:coh-wave-trains). How well does a camera then pass a pattern of bars? Let the bars vary as a cosine across $x$ with the spatial frequency $f_x$. The contrast of the bars is
$$ \mathcal{V} = \frac{I_\mathrm{max} - I_\mathrm{min}}{I_\mathrm{max} + I_\mathrm{min}} , $$
as for the fringes of Chapter 7. A lens with no faults keeps the period of the bars, but it lowers their contrast. Let bars of contrast 1 come out with the contrast $M$. The number $M$ for each $f_x$ is the modulation transfer function of the lens. With the phase by which the bars may shift, it forms the **optical transfer function**.

Interference sets the size of $M$. A pattern of bars in the image comes from pairs of waves that meet there. The waves of one pair cross the pupil of the lens at two points, a distance $\Delta\rho = \lambda f f_x$ apart, by @eq:fop-scale. Both points must lie inside the pupil. So the bars keep the share of the pupil where the pupil and a copy of it, shifted by $\Delta\rho$, overlap [@goodman2017]. For a round pupil of diameter $D$, the overlap is zero once $\Delta\rho$ reaches $D$. This gives the cut-off
$$ f_\mathrm{c} = \frac{D}{\lambda f} = \frac{1}{\lambda N} , $$ {#eq:fop-mtf-cutoff}
where $N = f/D$ is the f-number of @eq:opi-f-number. In this section $N$ is the f-number, not the number of slits of a grating. Two circles of diameter $D$, with their centres $\Delta\rho$ apart, overlap on the area $(D^2/2)[\arccos(\Delta\rho/D) - (\Delta\rho/D)\sqrt{1 - \Delta\rho^2/D^2}\,]$. Divide it by the area $\pi D^2/4$ of one circle, and put $\Delta\rho/D = f_x/f_\mathrm{c}$:
$$ M = \frac{2}{\pi}\left[\arccos\frac{f_x}{f_\mathrm{c}} - \frac{f_x}{f_\mathrm{c}}\sqrt{1 - \frac{f_x^2}{f_\mathrm{c}^2}}\,\right] $$ {#eq:fop-mtf}
for $f_x < f_\mathrm{c}$, and $M = 0$ above it. The contrast falls from 1 at $f_x = 0$, smoothly, to 0 at the cut-off (@fig:fop-mtf). This cut-off is twice that of a laser through the same hole. With a laser, a frequency reaches the image only if its own wave passes the hole, and @eq:fop-lowpass gives $D/(2\lambda f)$ (@exr:fop-coherent-cutoff).

::: figure fig:fop-mtf {fig=e3-11-mtf width=1}
The transfer function of a lens with no faults, in green light of \qty{550}{nm}, computed. (a) The contrast $M$ against $f_x$ for f/1.8 and f/8. The cut-offs lie at 1010 and \qty{227}{mm^{-1}}. (b) Bars of contrast 1 at 100, 250 and \qty{500}{mm^{-1}}, as each lens passes them. At f/8 the bars of 250 and \qty{500}{mm^{-1}} are gone.
:::

## A phone camera

The phone camera of @sec:opi-camera works at f/1.8. In green light of \qty{550}{nm}, @eq:fop-mtf-cutoff gives its cut-off:
$$ f_\mathrm{c} = \frac{1}{550 \times 10^{-9}\,\mathrm{m} \times 1.8} = 1.01 \times 10^{6}\,\mathrm{m^{-1}} = \qty{1010}{mm^{-1}} . $$
The sensor samples the image with its pixels. One period of the bars needs at least two pixels. So the pixels can record bars only up to half their own rate (F4, Chapter 3, @sec:ftr-sampling). The sensor of 12 megapixels of @sec:opi-resolution has its pixels \qty{1.41}{\micro m} apart. So it records bars up to $1/(2 \times \qty{1.41}{\micro m}) = \qty{355}{mm^{-1}}$. There the lens passes the contrast $M = 0.56$, by @eq:fop-mtf. The sensor of 48 megapixels has pixels \qty{0.70}{\micro m} apart. It reaches \qty{714}{mm^{-1}}, where the contrast has fallen to 0.18. In a dim scene such faint bars are lost in the noise, and such phones often join their pixels in groups of four.

A large camera at f/8 has its cut-off at \qty{227}{mm^{-1}}. Its pixels lie about \qty{5}{\micro m} apart, so they record bars up to \qty{100}{mm^{-1}}, where $M = 0.46$. Close the iris to f/16, and the contrast at \qty{100}{mm^{-1}} drops to 0.05 (@exr:fop-mtf-values). This is the loss of detail to diffraction that @sec:opi-resolution found with the Airy disc.

::: check chk:fop-imaging
1. An oil objective has $\mathrm{NA} = 1.25$. Find the finest period that it shows in oblique light of \qty{550}{nm}.
2. Why does a grating finer than $\lambda/\mathrm{NA}$ look like plain light when it is lit along the axis?
3. Find the cut-off frequency of a lens at f/4 in light of \qty{550}{nm}.
4. A lens passes bars of \qty{200}{mm^{-1}} with the contrast 0.6. Bars of contrast 0.5 at this frequency come out with what contrast?
:::
