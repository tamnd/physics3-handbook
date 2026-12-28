---
title: The 4f system
---

In the opening of the chapter, a card in a focal plane wiped the horizontal lines out of the image of a mesh. How can a card change an image before the image forms? The answer needs a second lens. The first lens forms the transform of the mask, and the second lens turns the transform back into an image. This section builds the pair of lenses, and then puts cards between them.

## Two lenses in a row

Put a mask in the front focal plane of a lens of focal length $f_1$, and light it with a plane wave along the axis. By @sec:fop-lens, the back focal plane of the lens holds the exact transform, with no curved phase. The field there is $C\,T(X/\lambda f_1)$. Now put a second lens, of focal length $f_2$, a distance $f_2$ behind this plane. The plane is then the front focal plane of the second lens. A screen stands in the back focal plane of the second lens. With two equal lenses, the light travels $4f$ from the mask to the screen. This set-up is the **4f system** (@fig:fop-4f).

::: figure fig:fop-4f {fig=e3-11-4f width=1}
The 4f system, not to scale. A mask stands in the front focal plane of the first lens, of focal length $f_1$. The Fourier plane is the back focal plane of the first lens and the front focal plane of the second, of focal length $f_2$. The screen stands in the back focal plane of the second lens. Two rays from a point of the mask show that the image is upside down and $f_2/f_1$ times as large.
:::

The second lens forms the transform of the field in its own front focal plane. So the field at the point $x$ of the screen is
$$ E(x) \propto \int T\!\left(\frac{X}{\lambda f_1}\right) e^{i2\pi Xx/(\lambda f_2)}\,\mathrm{d}X . $$
Put $X = \lambda f_1 f_x$, so that $\mathrm{d}X = \lambda f_1\,\mathrm{d}f_x$. The exponent becomes $i2\pi f_x (f_1 x/f_2)$, and
$$ E(x) \propto \int T(f_x)\,e^{i2\pi f_x f_1 x/f_2}\,\mathrm{d}f_x . $$
The inverse transform takes $T$ back to $t$ (F4, Chapter 3, @eq:ftr-inverse). With the sign of @eq:fop-transform, it has a minus sign in the exponent, and no factor $1/2\pi$ when the variable is $f_x$:
$$ t(x') = \int T(f_x)\,e^{-i2\pi f_x x'}\,\mathrm{d}f_x . $$
The integral for $E(x)$ has a plus sign. So it is this inverse at the point $x' = -f_1 x/f_2$, and
$$ E(x) \propto t\!\left(-\frac{f_1}{f_2}\,x\right) . $$ {#eq:fop-4f-image}
The screen shows the mask again. The point $x'$ of the mask lands at $x = -(f_2/f_1)x'$. So the image is upside down, and $f_2/f_1$ times as large as the mask. Two equal lenses give an image of the same size, $t(-x, -y)$ in two dimensions. Two transforms in a row turn the mask over, through the axis.

Rays give the same answer. Take a ray that leaves the point $x'$ parallel to the axis. It crosses the axis at the back focus of the first lens, at the angle $x'/f_1$. The second lens turns it parallel to the axis again, at the height $-f_2 x'/f_1$.

The plane between the two lenses holds the transform of the mask. It is the **Fourier plane** of the system. By @eq:fop-scale, each point of it carries one spatial frequency, at $X = \lambda f_1 f_x$ from the axis.

## Cards in the Fourier plane

Now put a card in the Fourier plane. Let its transmission at the distance $X$ from the axis be $t_\mathrm{F}(X)$. Right behind the card the field is $t_\mathrm{F}(X)\,C\,T(X/\lambda f_1)$. The second lens transforms this product, and the same steps as before give
$$ E(x) \propto \int t_\mathrm{F}(\lambda f_1 f_x)\,T(f_x)\,e^{i2\pi f_x f_1 x/f_2}\,\mathrm{d}f_x . $$ {#eq:fop-filter}
The image is built from the spatial frequencies that the card lets through, each with the weight $t_\mathrm{F}$. A frequency that falls on a dark part of the card is missing from the image. This choice of the frequencies that reach the image is **spatial filtering**.

The card does not act on one part of the image only. Each dot of the Fourier plane collects light from the whole mask (@sec:fop-lens). So a card that blocks one dot changes the whole image at once.

The slot of the opening now follows from @eq:fop-filter. It passes the middle row of dots, where $f_y = 0$, and every $f_x$ along that row. So the image keeps all the detail along $x$, and none along $y$. The horizontal wires of the mesh vary along $y$, so they vanish. Turn the slot upright, and the vertical wires vanish instead. A slot along a diagonal passes the dots of that diagonal, and the lines of the image run at right angles to it (@exr:fop-slot-rotate).

## Low and high frequencies

A round hole of diameter $D$ on the axis of the Fourier plane passes the frequencies with $\lambda f_1 f_r \le D/2$. Here $f_r = \sqrt{f_x^2 + f_y^2}$, as for the round hole of @eq:fop-circle. So the hole passes every spatial frequency up to the cut-off
$$ f_\mathrm{c} = \frac{D}{2\lambda f_1} . $$ {#eq:fop-lowpass}
Detail finer than the period $1/f_\mathrm{c}$ is lost, and the image becomes smoother. Take the mesh of the opening, with $f_1 = \qty{200}{mm}$ and red light of \qty{650}{nm}. An iris \qty{3.0}{mm} across gives
$$ f_\mathrm{c} = \frac{3.0 \times 10^{-3}\,\mathrm{m}}{2 \times 650 \times 10^{-9}\,\mathrm{m} \times 0.200\,\mathrm{m}} = \qty{11.5}{mm^{-1}} . $$
The four nearest dots, at $f_x = \pm\qty{10}{mm^{-1}}$ or $f_y = \pm\qty{10}{mm^{-1}}$, lie \qty{1.3}{mm} from the axis and get through. The dots on the diagonals lie \qty{1.84}{mm} out, and the iris stops them. So the image keeps the period of the mesh, with soft edges instead of sharp ones. An iris of \qty{2.0}{mm} has $f_\mathrm{c} = \qty{7.7}{mm^{-1}}$, and only the middle dot gets through. The middle dot is a plane wave, so the screen is evenly lit, and the mesh is gone (@fig:fop-lowpass).

::: figure fig:fop-lowpass {fig=e3-11-lowpass width=1 interactive=fop-filter}
An iris in the Fourier plane of a 4f system with $f_1 = f_2 = \qty{200}{mm}$, in red light of \qty{650}{nm}, computed. The mask is the mesh of the opening, with lines \qty{0.10}{mm} apart. Top, the Fourier plane with the iris. Bottom, the image. (a) No iris: the image is the sharp mesh. (b) An iris \qty{3.0}{mm} across passes the middle dot and the four nearest dots. The image keeps the period, with soft edges. (c) An iris \qty{2.0}{mm} across passes only the middle dot, and the image is evenly lit. In the moving figure, block or pass the dots yourself and watch the image change.
:::

A small dark spot on the axis does the opposite. It blocks the low frequencies, and passes the high ones. An evenly lit area has only the zero frequency, so it goes dark. An edge holds high frequencies, so it stays bright. Take a bright square \qty{1.0}{mm} wide on a dark ground, and a dark spot \qty{0.5}{mm} across. With the same lens, the spot stops every frequency below $f_\mathrm{c} = \qty{1.9}{mm^{-1}}$. The image shows the edges of the square as bright lines, with a dark middle (@fig:fop-highpass).

::: figure fig:fop-highpass {fig=e3-11-highpass width=1}
A dark spot in the Fourier plane, computed for the same 4f system. (a) The mask, a bright square \qty{1.0}{mm} wide. (b) Its transform in the Fourier plane, shaded on a logarithmic scale, with a dark spot \qty{0.5}{mm} across on the axis. (c) The image. The middle of the square goes dark, and its edges stay bright.
:::

## A pinhole that cleans a beam

The beam of a laser picks up dust and scratches on every lens and mirror. Each one adds a ripple across the smooth profile of the beam. The ripples are fine detail, so they have high spatial frequencies. The smooth profile has low ones. So a small hole in a Fourier plane can pass the beam and stop the ripples. A lens focuses the beam onto a pinhole, and a second lens makes the beam parallel again (@fig:fop-pinhole). This is a 4f system with a round hole as its card.

::: example ex:fop-pinhole (A pinhole that cleans a beam)
A red laser beam of \qty{650}{nm} has the radius $w = \qty{0.50}{mm}$. A lens of focal length $f_1 = \qty{50}{mm}$ focuses it onto a pinhole \qty{60}{\micro m} across. Dust on a mirror has added a ripple with the period \qty{0.10}{mm}. Find the fraction of the beam that passes the pinhole, and where the light of the ripple lands. A second lens of \qty{200}{mm} makes the beam parallel again. Find its new radius.

*Estimate.* The spot has a radius near $\lambda f_1/w = \qty{65}{\micro m}$, divided by $\pi$, so about \qty{20}{\micro m}. A pinhole of radius \qty{30}{\micro m} should pass most of the beam.

*Solution.* By @eq:fop-beam-spot the spot has the radius
$$ X_w = \frac{650 \times 10^{-9}\,\mathrm{m} \times 0.050\,\mathrm{m}}{\pi \times 0.50 \times 10^{-3}\,\mathrm{m}} = \qty{20.7}{\micro m} . $$
In the spot the irradiance falls as $e^{-2\rho^2/X_w^2}$ with the distance $\rho$ from the axis. Add it up over rings of area $2\pi\rho\,\mathrm{d}\rho$, out to the radius $r$ of the pinhole. The fraction of the power inside is $1 - e^{-2r^2/X_w^2}$. With $r = \qty{30}{\micro m}$, the exponent is $2 \times 30^2/20.7^2 = 4.2$, and the pinhole passes $1 - e^{-4.2} = 0.985$ of the beam. The ripple has $f_x = \qty{10}{mm^{-1}}$, and by @eq:fop-scale its light lands at
$$ X = 650 \times 10^{-9}\,\mathrm{m} \times 0.050\,\mathrm{m} \times 1.0 \times 10^{4}\,\mathrm{m^{-1}} = \qty{325}{\micro m} $$
from the axis. That is ten times the radius of the pinhole, so the card stops it. By @eq:fop-4f-image, the second lens makes the beam $200/50 = 4$ times as wide, with the radius \qty{2.0}{mm}.

*Check.* The pinhole passes the spatial frequencies up to $r/(\lambda f_1) = \qty{0.92}{mm^{-1}}$. Every ripple with a period shorter than about \qty{1.1}{mm} is removed. The beam itself reaches only to $1/(\pi w) = \qty{0.64}{mm^{-1}}$ at its $1/e^2$ level, so it gets through.
:::

::: figure fig:fop-pinhole {fig=e3-11-pinhole width=1}
A pinhole that cleans a beam, for the numbers of @ex:fop-pinhole. (a) The set-up, not to scale: a lens of \qty{50}{mm}, a pinhole \qty{60}{\micro m} across in its focal plane, and a lens of \qty{200}{mm}. (b) The irradiance across the focal plane, on a logarithmic scale. The spot of the beam fits inside the pinhole, whose edges are dashed. The light of the ripple lands \qty{325}{\micro m} out on each side. (c) The beam before and after, across its width: the ripple is gone, and the beam is four times as wide.
:::

Experiments of this kind are old. Porter described them in 1906, with an arc lamp, a lens and a wire gauze [@porter1906]. Abbe had used the same idea about thirty years before to explain the microscope, as @sec:fop-imaging shows.

::: check chk:fop-4f
1. A 4f system has two lenses of \qty{200}{mm}. Where is the image of a point of the mask \qty{2.0}{mm} above the axis? Where is it when the second lens is replaced by one of \qty{100}{mm}, with the lens and the screen moved to its focal planes?
2. Which card in the Fourier plane removes the vertical lines of the mesh and keeps the horizontal ones?
3. An iris \qty{1.0}{mm} across stands in the Fourier plane of a lens of \qty{200}{mm}, in light of \qty{650}{nm}. Find the cut-off frequency, and the finest period that the image shows.
4. Why does a pinhole pass the beam of a laser but not its ripples?
:::
