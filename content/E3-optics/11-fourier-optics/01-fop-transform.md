---
title: The far field is a transform
---

Chapter 10 found the far pattern of a slit and of a round hole, each with its own integral. A slide, a hair or a mesh would need new work each time. Is there one rule for every mask? There is. The far field of any mask is the Fourier transform of what the mask lets through. This section sets up the transform, gives its variables a meaning, and reads patterns from it.

## The transmission of a mask

Let a plane wave of wavelength $\lambda$ fall straight onto a thin mask in the plane $z = 0$. Right behind the mask, the field at the point $(x', y')$ is the field of the wave times a number $t(x', y')$. This number is the transmission of the mask. A slit has $t = 1$ in the opening and $t = 0$ elsewhere. A photographic slide has values between 0 and 1. A thin sheet of glass with bumps lets all the light through, but delays it more in some places than in others. There $t$ has the length 1, and a phase that varies across the sheet.

## The far field

Chapter 10 summed the wavelets of a rectangular hole towards a far point (@eq:dif-rectangle). The same sum works for any mask. A far point lies in the direction of the angles $\theta_x$ to the side and $\theta_y$ upwards. The wavelet from the point $(x', y')$ has a path shorter by $x'\sin\theta_x + y'\sin\theta_y$ than the wavelet from the origin. Its phase is therefore ahead by $k(x'\sin\theta_x + y'\sin\theta_y)$, where $k = 2\pi/\lambda$. Each wavelet also carries the factor $t$ of its own point. So the far field is a constant $C$ times one integral:
$$ E = C\iint t(x', y')\,e^{ik(x'\sin\theta_x + y'\sin\theta_y)}\,\mathrm{d}x'\,\mathrm{d}y' . $$
Now write the two angles as two new variables,
$$ f_x = \frac{\sin\theta_x}{\lambda} , \qquad f_y = \frac{\sin\theta_y}{\lambda} . $$ {#eq:fop-frequencies}
Then $kx'\sin\theta_x = 2\pi f_x x'$, and the same holds for $y'$. The far field is $E = C\,T(f_x, f_y)$, with
$$ T(f_x, f_y) = \iint t(x', y')\,e^{i2\pi(f_x x' + f_y y')}\,\mathrm{d}x'\,\mathrm{d}y' . $$ {#eq:fop-transform}
This is the Fourier transform of the transmission, in two dimensions (math3:N8). The irradiance far away is proportional to $|T|^2$. On a wall at the distance $L$, a point at $(X, Y)$ lies at small angles, with $\sin\theta_x \approx X/L$ and $\sin\theta_y \approx Y/L$. So the wall shows $|T|^2$ at
$$ f_x = \frac{X}{\lambda L} , \qquad f_y = \frac{Y}{\lambda L} . $$ {#eq:fop-wall}

F4 writes the transform with a minus sign in the exponent (F4, Chapter 3, @eq:ftr-transform). It writes a wave as $e^{ikr}$, where Chapter 10 wrote $e^{-ikr}$. For a mask with a real $t$ the two signs give the same irradiance, as the last rule of this section shows. The transform also has a limit. It holds only in the far field, where the Fresnel number of @eq:dif-fresnel-number is small.

## Spatial frequencies

What do $f_x$ and $f_y$ mean? Take a mask whose transmission varies as a cosine across it, with the period $d$:
$$ t(x') = \frac{1}{2} + \frac{1}{2}\cos\frac{2\pi x'}{d} . $$
It lets all the light through at $x' = 0$, none at $x' = d/2$, and all again at $x' = d$. Write the cosine as two exponentials:
$$ t(x') = \frac{1}{2} + \frac{1}{4}e^{i2\pi x'/d} + \frac{1}{4}e^{-i2\pi x'/d} . $$
Each term is the field that one plane wave makes across the plane of the mask (@fig:fop-tilted-wave). A plane wave that leaves at the angle $\theta$ has its crests a wavelength apart along its path. Along the mask the same crests lie further apart, $\lambda/\sin\theta$. So the two exponentials are plane waves that leave at the angles with $\sin\theta = \lambda/d$ and $\sin\theta = -\lambda/d$. The constant term is the wave straight ahead.

::: figure fig:fop-tilted-wave {fig=e3-11-tilted-wave width=0.8}
A plane wave that leaves a mask at the angle $\theta$, with its crests drawn a wavelength $\lambda$ apart. Along the mask the crests lie $\lambda/\sin\theta$ apart. The wave therefore has the spatial frequency $f_x = \sin\theta/\lambda$ across the mask.
:::

The mask turns one wave into three. Far away, or in the focal plane of a lens, the three waves make three dots. The side waves have half the amplitude of the middle wave. So each side dot has a quarter of the irradiance of the middle one. The number of periods per unit length across a mask is its **spatial frequency**. It is measured in $\mathrm{m^{-1}}$, or in lines per millimetre. The cosine mask has the spatial frequency $f_x = 1/d$, and @eq:fop-frequencies sends its light to
$$ \sin\theta = \lambda f_x . $$ {#eq:fop-angle}
So the transform takes a mask apart into tilted plane waves, one for each spatial frequency, and the far field sorts them by angle. Coarse detail has a low spatial frequency and sends its light near the axis. Fine detail has a high spatial frequency and sends its light far out.

A grating of bars, open and dark in equal widths, is not a cosine. Like a square wave in time, its transmission is a sum of cosines (F3, Chapter 14, @eq:fsr-square-series). Their spatial frequencies are $1/d$, $3/d$, $5/d$ and so on. So it makes more dots, at the orders 0, $\pm 1$, $\pm 3$ and so on (@fig:fop-gratings). The first dots have 0.405 of the irradiance of the middle one, and the third dots 0.045. The even orders are missing, and @sec:fop-convolution shows why.

::: figure fig:fop-gratings {fig=e3-11-gratings width=1}
Two gratings with the period $d$, and their dots in the far field, computed. (a) A grating whose transmission varies as a cosine, and its three dots. Each side dot has a quarter of the irradiance of the middle one. (b) A grating of bars, open and dark in equal widths, and its dots at the orders 0, $\pm 1$, $\pm 3$ and $\pm 5$. They have 1, 0.405, 0.045 and 0.016 of the irradiance of the middle dot. The even orders are missing.
:::

::: example ex:fop-grating-angle (The dots of a grating)
A slide carries a grating of 100 lines per millimetre. Red light of \qty{650}{nm} falls straight on it. Find the spatial frequency of the grating, the angle of its first dots, and their distance from the middle dot on a wall \qty{2.0}{m} away.

*Estimate.* The lines are \qty{10}{\micro m} apart, about 15 wavelengths. Chapter 1 gave a spread of about $\lambda/d$, here 0.065 rad. At \qty{2.0}{m} this is about \qty{130}{mm}.

*Solution.* The spatial frequency is $f_x = \qty{100}{mm^{-1}} = \qty{1.0e5}{m^{-1}}$. By @eq:fop-angle,
$$ \sin\theta = 650 \times 10^{-9}\,\mathrm{m} \times 1.0 \times 10^5\,\mathrm{m^{-1}} = 0.065 , $$
so $\theta = 3.73^\circ$. On the wall the first dot lies at $X = L\tan\theta = 2.0\,\mathrm{m} \times \tan 3.73^\circ = \qty{130}{mm}$ from the middle.

*Check.* @eq:fop-wall gives $X = \lambda L f_x = \qty{130}{mm}$ as well. Its small angles differ from the exact answer by $1/\cos\theta - 1$, which is 0.2 percent here.
:::

## A slit, a rectangle and a circle

The transform gives the patterns of Chapter 10 in a few lines. A slit of width $a$ has $t = 1$ for $|x'| < a/2$. Its transform in one dimension is
$$ T(f_x) = \int_{-a/2}^{a/2} e^{i2\pi f_x x'}\,\mathrm{d}x' = a\,\frac{\sin(\pi a f_x)}{\pi a f_x} . $$ {#eq:fop-slit}
With $f_x = \sin\theta/\lambda$, the angle $\pi a f_x$ is the $\beta$ of @eq:dif-slit, and $|T|^2$ is the single-slit pattern. Its first zero lies at $f_x = 1/a$.

A rectangle of width $a_x$ and height $a_y$ has $t = 1$ where both $|x'| < a_x/2$ and $|y'| < a_y/2$. Its integral splits into a product of two slit integrals, as in @eq:dif-rectangle. A round hole of diameter $D$ has a transform that depends only on the distance $f_r = \sqrt{f_x^2 + f_y^2}$ from the centre of the pattern:
$$ T(f_r) = \frac{\pi D^2}{4}\,\frac{2J_1(\pi D f_r)}{\pi D f_r} . $$ {#eq:fop-circle}
Its square is the Airy pattern of @sec:dif-circle, with the first dark ring at $f_r = 1.22/D$. In each case the value at the centre, $T(0, 0)$, is the area of the opening. The transform at zero frequency adds up all the light that the mask lets through. @fig:fop-apertures sets four openings beside their patterns.

::: figure fig:fop-apertures {fig=e3-11-apertures width=1 interactive=fop-transform}
Four openings and their far patterns, computed and shaded on a logarithmic scale. (a) A square \qty{0.10}{mm} wide. (b) A round hole \qty{0.10}{mm} across. (c) An equilateral triangle with sides of \qty{0.10}{mm}. (d) Two round holes \qty{0.05}{mm} across, with their centres \qty{0.15}{mm} apart. Each pattern is drawn against $f_x$ and $f_y$, from $-40$ to \qty{40}{mm^{-1}}. In the moving figure, draw your own opening and watch its pattern follow.
:::

## Three rules for reading a pattern

Must you work out an integral for every pattern? Often not, since three rules follow from @eq:fop-transform at once. First, move the mask sideways by $x_0$. Its new transmission is $t(x' - x_0)$. Put $u = x' - x_0$ in the integral, so that $x' = u + x_0$:
$$ \int t(x' - x_0)\,e^{i2\pi f_x x'}\,\mathrm{d}x' = e^{i2\pi f_x x_0}\int t(u)\,e^{i2\pi f_x u}\,\mathrm{d}u = e^{i2\pi f_x x_0}\,T(f_x) . $$ {#eq:fop-shift}
The phasor in front has the length 1. So the irradiance $|T|^2$ stays the same when the mask moves, as long as the beam still covers it. The pattern tells the shape of an opening, not its place.

Second, make the mask $s$ times wider, so that its transmission becomes $t(x'/s)$. Put $u = x'/s$, and the same steps give $s\,T(sf_x)$. The pattern becomes $s$ times narrower, and its centre $s^2$ times brighter. A slit twice as wide gives a band half as wide, as @fig:dif-slit-widths showed.

Third, let $t$ be real. Then the transform at $(-f_x, -f_y)$ is the complex conjugate of the transform at $(f_x, f_y)$, since the two exponentials are conjugates. The two have the same length. So a real mask gives a pattern that looks the same after a half turn about its centre. This is also why the sign in the exponent does not change the irradiance. The triangle of @fig:fop-apertures has no such symmetry, but its pattern does, and its three sides give six arms.

::: check chk:fop-transform
1. A grating has 250 lines per millimetre. Find its spatial frequency in $\mathrm{m^{-1}}$, and the angle of its first dots in green light of \qty{532}{nm}.
2. A wall \qty{1.5}{m} from a mask is lit by light of \qty{600}{nm}. Which spatial frequency of the mask sends light to the point $X = \qty{12}{mm}$?
3. Why does the pattern of a slit stay the same when the slit moves \qty{1}{mm} sideways in a wide beam?
4. An opening has $t = 1$ inside and $t = 0$ outside, and its transform at $f_x = f_y = 0$ is \qty{0.020}{mm^2}. What does this number tell you?
:::
