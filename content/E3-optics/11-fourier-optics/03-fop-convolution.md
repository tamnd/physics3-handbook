---
title: Arrays and gratings
---

A grating is one slit repeated many times. A mesh is one square hole repeated in two directions, and a row of holes is one hole repeated along a line. Must each of their patterns be summed anew? No. A mask made of copies has a transform that is a product of two simpler transforms. This section shows why, with the convolution theorem, and applies it to two slits, a grating, a beam of finite width and a mesh.

## Copies and convolution

Let $t_1(x')$ be the transmission of one opening, such as a slit. Let $h(x')$ be a row of narrow spikes, each of area 1, at the places where the copies go. A spike of this kind is the delta function of F4, Chapter 4. The convolution of $t_1$ and $h$ is
$$ (t_1 * h)(x') = \int t_1(u)\,h(x' - u)\,\mathrm{d}u . $$ {#eq:fop-convolution}
Take first one spike, at $x' = x_0$. Then $h(x' - u)$ is zero except where $u = x' - x_0$, and the integral picks out $t_1(x' - x_0)$. This is a copy of the opening, moved to $x_0$. So a row of spikes gives a row of copies, one at each spike. The mask of copies is the convolution of one opening with the row of spikes (@fig:fop-convolution).

Now take the transform of the convolution:
$$ \int (t_1 * h)(x')\,e^{i2\pi f_x x'}\,\mathrm{d}x' = \iint t_1(u)\,h(x' - u)\,e^{i2\pi f_x x'}\,\mathrm{d}u\,\mathrm{d}x' . $$
For each $u$, put $v = x' - u$. Then $e^{i2\pi f_x x'} = e^{i2\pi f_x u}\,e^{i2\pi f_x v}$, and $\mathrm{d}x' = \mathrm{d}v$. The double integral splits into two single ones:
$$ \int t_1(u)\,e^{i2\pi f_x u}\,\mathrm{d}u \int h(v)\,e^{i2\pi f_x v}\,\mathrm{d}v = T_1(f_x)\,H(f_x) . $$ {#eq:fop-convolution-theorem}
The transform of a convolution is the product of the two transforms. This is the convolution theorem (F4, Chapter 3, @eq:ftr-convolution-rule). For a mask of copies it says that the pattern of the copies is the pattern of one opening times the pattern of the spikes.

## Two slits

Two slits of width $a$, with their centres $d$ apart, are one slit convolved with two spikes at $x' = \pm d/2$. By @eq:fop-shift, each spike has the transform $e^{\pm i\pi d f_x}$. Their sum is
$$ H(f_x) = e^{i\pi d f_x} + e^{-i\pi d f_x} = 2\cos(\pi d f_x) . $$
The transform of one slit is @eq:fop-slit. Multiply the two, and square the product, to find the pattern
$$ I = I_0\cos^2(\pi d f_x)\left(\frac{\sin(\pi a f_x)}{\pi a f_x}\right)^2 . $$ {#eq:fop-two-slits}
Here $I_0$ is the irradiance at the centre. The cosine squared gives the fringes of two narrow slits from Chapter 7 (@eq:ifr-young). The second factor is the pattern of one slit from Chapter 10, which acts as an envelope. The fringes have their tops where $f_x = m/d$, and the envelope has its zeros where $f_x = m/a$.

::: figure fig:fop-convolution {fig=e3-11-convolution width=1}
Two slits as a convolution, for slits \qty{0.05}{mm} wide with their centres \qty{0.25}{mm} apart. (a) One slit, two spikes \qty{0.25}{mm} apart, and their convolution, the two slits. (b) The transforms against $f_x$: the slit pattern $T_1$, the cosine $H$ of the two spikes, and their product. (c) The irradiance $|T_1H|^2$ in units of its value at the centre, with the envelope of one slit dashed. The orders $\pm 5$ fall on the zeros of the envelope, at $f_x = \pm\qty{20}{mm^{-1}}$.
:::

::: example ex:fop-two-slits (Two slits 0.05 mm wide)
Two slits \qty{0.05}{mm} wide, with their centres \qty{0.25}{mm} apart, are lit by red light of \qty{650}{nm}. Describe the pattern on a wall \qty{2.0}{m} away. Find the distance between the fringes, the width of the central band of the envelope, and the number of bright fringes inside it.

*Estimate.* The slits are five times as far apart as they are wide. So about five fringes should fit between the centre and the first zero of the envelope.

*Solution.* On the wall $f_x = X/(\lambda L)$, by @eq:fop-wall. The tops of the fringes lie at $f_x = m/d$, so at $X = m\lambda L/d$. Neighbouring fringes are
$$ \frac{\lambda L}{d} = \frac{650 \times 10^{-9}\,\mathrm{m} \times 2.0\,\mathrm{m}}{0.25 \times 10^{-3}\,\mathrm{m}} = \qty{5.2}{mm} $$
apart. The envelope has its first zeros at $X = \pm\lambda L/a = \pm\qty{26}{mm}$, so its central band is \qty{52}{mm} wide. The fifth fringe would lie at $5 \times \qty{5.2}{mm} = \qty{26}{mm}$, on the zero of the envelope, so it is missing. The central band holds the fringes from $m = -4$ to $m = 4$, nine in all.

*Check.* The fourth fringe has $\pi a f_x = 4\pi/5$, where the envelope is $(\sin 0.8\pi/0.8\pi)^2 = 0.055$. It is faint, but it is there. Every order $m$ that is a multiple of $d/a = 5$ is missing.
:::

## Many slits

A grating of $N$ slits, each a distance $d$ from the next, is one slit convolved with $N$ spikes at $x' = 0, d, 2d, \ldots, (N - 1)d$. The spikes have the transform
$$ H(f_x) = \sum_{n=0}^{N-1} e^{i2\pi n d f_x} = \frac{e^{i2\pi N d f_x} - 1}{e^{i2\pi d f_x} - 1} , $$
since the sum is a geometric series with the ratio $e^{i2\pi d f_x}$. For any angle $\phi$, the length $|e^{i\phi} - 1|$ equals $2|\sin(\phi/2)|$. So the length of $H$ is
$$ |H(f_x)| = \left|\frac{\sin(N\pi d f_x)}{\sin(\pi d f_x)}\right| . $$ {#eq:fop-n-slits}
Where $f_x = m/d$, all the spikes add in step, and $|H| = N$. These are the orders, with $N^2$ times the irradiance of one slit. Between two orders $|H|$ has $N - 1$ zeros, and the first lies $1/(Nd)$ from the order. So the dots of a grating stay in the places of the fringes of two slits, but they grow narrower as $N$ grows (@fig:fop-n-slits). Weak tops lie between them, $N - 2$ in each gap. Chapter 12 uses these sharp orders to split light into its colours.

::: figure fig:fop-n-slits {fig=e3-11-n-slits width=1}
The pattern of $N$ slits \qty{0.05}{mm} wide, with their centres \qty{0.25}{mm} apart, against $f_x$, for (a) $N = 2$, (b) $N = 5$ and (c) $N = 20$. Each curve is in units of its value at the centre, which is $N^2$ times that of one slit. The orders stay at the multiples of \qty{4}{mm^{-1}}, and they grow narrower as $N$ grows. The envelope of one slit is dashed.
:::

The same product explains the dots of the grating of bars in @fig:fop-gratings. Its slits are half a period wide, $a = d/2$. The envelope then has its zeros at $f_x = 2/d$, $4/d$ and so on, on all the even orders. So the even dots are missing.

## A beam of finite width

A real grating is lit by a beam of finite width. The field behind it is the transmission of the grating times the profile $g(x')$ of the beam. This is a product, not a convolution. The convolution theorem also works the other way round: the transform of a product is the convolution of the two transforms (F4, Chapter 3, @sec:ftr-rules). So each dot of the grating is spread into a copy of the transform of the beam. A wide beam has a narrow transform, and it gives sharp dots.

A laser beam has a Gaussian profile, $g(x') = e^{-x'^2/w^2}$. Here $w$ is the radius at which the irradiance falls to $1/e^2$ of its value on the axis. The transform of a Gaussian is again a Gaussian (F4, Chapter 3, @eq:ftr-gaussian):
$$ G(f_x) = \sqrt{\pi}\,w\,e^{-\pi^2 w^2 f_x^2} . $$ {#eq:fop-gaussian}
Its irradiance $|G|^2$ falls to $1/e^2$ of its peak where $2\pi^2 w^2 f_x^2 = 2$, which is at $f_x = 1/(\pi w)$. In the focal plane of a lens, @eq:fop-scale turns this into the radius
$$ X_w = \frac{\lambda f}{\pi w} . $$ {#eq:fop-beam-spot}
The wider the beam, the smaller the spot. The product of the two radii, $wX_w = \lambda f/\pi$, is set by the lens and the light. A beam of radius \qty{0.5}{mm} through a lens of \qty{200}{mm}, in light of \qty{650}{nm}, gives
$$ X_w = \frac{650 \times 10^{-9}\,\mathrm{m} \times 0.200\,\mathrm{m}}{\pi \times 0.5 \times 10^{-3}\,\mathrm{m}} = \qty{83}{\micro m} . $$
The dots of @ex:fop-lens-scale lie \qty{13}{mm} apart, so the spots of the beam stay far from each other (@fig:fop-gaussian).

::: figure fig:fop-gaussian {fig=e3-11-gaussian width=1}
(a) The field of two Gaussian beams across their width, with the radii $w = \qty{0.5}{mm}$ and $w = \qty{1.0}{mm}$. (b) Their irradiance in the focal plane of a lens of \qty{200}{mm}, in red light of \qty{650}{nm}, each in units of its own peak. The radii at $1/e^2$ are 83 and \qty{41}{\micro m}. The wider beam gives the narrower spot.
:::

## A mesh

A mesh is a grating in two directions. Its open squares of side $a$ repeat with the period $d$ along $x'$ and along $y'$. So the mesh is one square hole convolved with a square grid of spikes. In two dimensions the convolution theorem works as it does in one. The grid of spikes transforms into a grid of sharp tops at $f_x = m/d$ and $f_y = n/d$, for whole numbers $m$ and $n$. The square hole gives the envelope, a product of two slit patterns. So the focal plane shows a square grid of dots, dimmer away from the centre (@fig:fop-mesh). For the mesh of the opening, $d = \qty{0.10}{mm}$ and $f = \qty{200}{mm}$, so in red light the dots lie $\lambda f/d = \qty{1.3}{mm}$ apart.

::: figure fig:fop-mesh {fig=e3-11-mesh width=1}
A mesh as a convolution, computed. (a) One square hole \qty{0.07}{mm} wide. (b) A square grid of spikes \qty{0.10}{mm} apart. (c) The mesh, their convolution. Below each, its pattern in the focal plane of a lens of \qty{200}{mm} in red light of \qty{650}{nm}, shaded on a logarithmic scale. (d) The pattern of one hole, with its first zeros \qty{1.86}{mm} from the centre. (e) A grid of dots \qty{1.3}{mm} apart. (f) Their product, the pattern of the mesh.
:::

The slot of @fig:fop-opening now makes sense. The middle row of dots has $f_y = 0$. It carries spatial frequencies along $x'$, but none along $y'$. When only that row gets through, the image can vary only along $x'$. That image is a set of vertical lines. @sec:fop-4f builds the image from a chosen set of dots in this way.

::: check chk:fop-convolution
1. Two slits are each \qty{0.10}{mm} wide, with their centres \qty{0.30}{mm} apart. Which orders are missing from their pattern?
2. A grating of 50 slits is lit across its whole width. How many zeros lie between two neighbouring orders, and how many weak tops?
3. A laser beam of radius \qty{1.0}{mm} passes a lens of \qty{100}{mm}, in light of \qty{532}{nm}. Find the radius of its spot in the focal plane.
4. Why does a wider beam on a grating give sharper dots?
:::
