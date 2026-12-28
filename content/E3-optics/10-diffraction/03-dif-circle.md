---
title: The circular aperture
---

Look at a bright star through a good telescope at high power. You do not see a point. You see a small disc with one or two faint rings around it, and a larger telescope makes the disc smaller. George Airy computed this pattern in 1835 [@airy1835]. Chapter 4 used two of its results: the first dark ring lies at $1.22\lambda/D$, and a microscope separates points $0.61\lambda/\mathrm{NA}$ apart. This section derives both, from the same integral as the slit.

## The Airy pattern

Take a round hole of diameter $D$, lit straight on, and look far away. Each point of the hole sends a wavelet. The far point lies at the angle $\theta$ from the axis. Turn the picture so that this point lies to the side, in the $x$ direction. Then the phase of a wavelet depends only on its coordinate $x'$, as for the slit. Cut the hole into strips at right angles to $x$. The strip at $x'$ has the length $2\sqrt{(D/2)^2 - x'^2}$. So the hole acts as a slit of width $D$ whose strips are longer in the middle and shorter at the edges. The field is
$$ E(\theta) = C\int_{-D/2}^{D/2} 2\sqrt{(D/2)^2 - x'^2}\;e^{ikx'\sin\theta}\,\mathrm{d}x' . $$
This integral has no answer in sines and cosines. Its answer is a Bessel function $J_1$ of the first order, which is defined and tabled in math3:N23. Straight ahead the integral is the area of the hole, and in other directions it is this area times $2J_1(u)/u$. The irradiance is
$$ I = I_0\left[\frac{2J_1(u)}{u}\right]^2 , \qquad u = \frac{\pi D\sin\theta}{\lambda} . $$ {#eq:dif-airy}
This is the **Airy pattern**: a bright central disc, called the Airy disc, with faint rings around it (@fig:dif-airy). Chapter 8 met the same function in the visibility of the fringes of a round source (@eq:coh-disc).

::: figure fig:dif-airy {fig=e3-10-airy width=1}
The Airy pattern, computed from @eq:dif-airy. (a) The pattern seen face on, shaded on a logarithmic scale so that the rings show. (b) A section through its centre against $D\sin\theta/\lambda$, on a logarithmic scale, with the single-slit pattern of a slit of width $D$ dashed. The zeros of the hole lie at 1.22, 2.23 and 3.24, and those of the slit at 1, 2 and 3. The first two rings reach 0.0175 and 0.0042 of the centre.
:::

The zeros of $J_1$ lie at $u = 3.832$, $7.016$ and $10.17$. Divide by $\pi$, and the dark rings lie at $\sin\theta = 1.220$, 2.233 and $3.238$ times $\lambda/D$. So the first dark ring lies at
$$ \sin\theta_1 = 1.22\,\frac{\lambda}{D} . $$ {#eq:dif-airy-zero}
A slit of width $D$ has its first zero at $\lambda/D$. The round hole spreads the light a little more, because its strips near the edges are short. It acts as a slit somewhat narrower than $D$. The rings are also weaker than the side bands of a slit. The first ring reaches 1.75 percent of the centre, and the second 0.42 percent. The disc inside the first dark ring holds 84 percent of the light.

The pattern answers a puzzle of the opening of this section. The radius of the Airy disc goes as $1/D$, so a telescope with twice the diameter shows a disc of half the size. A star is so far away that its own disc is far smaller than this. What the telescope shows is the Airy disc of its own opening, not the star.

## The Rayleigh criterion

Two stars close together in the sky make two Airy patterns side by side. The light of two stars is not coherent, so their irradiances add, not their fields. How close can the two be before they blur into one? In 1879 Lord Rayleigh gave a rule [@rayleigh1879]. Two points are barely seen apart when the centre of one pattern falls on the first dark ring of the other. For a round opening this puts them at the angle
$$ \theta_\mathrm{R} = 1.22\,\frac{\lambda}{D} , $$ {#eq:dif-rayleigh}
which is the form that Chapter 4 used.

::: figure fig:dif-rayleigh {fig=e3-10-rayleigh width=1 interactive=dif-rayleigh}
The sum of the irradiances of two equal stars seen through a round opening, along the line through both. The separations are (a) $1.5\theta_\mathrm{R}$, (b) $\theta_\mathrm{R}$ and (c) $0.6\theta_\mathrm{R}$. The thin curves are the two Airy patterns, and the thick curve is their sum. At $\theta_\mathrm{R}$ the sum dips to 0.735 of its peaks between the two stars. At $0.6\theta_\mathrm{R}$ it has one peak. In the moving figure, bring the two stars together and watch the dip fill in.
:::

At the Rayleigh limit the sum of the two patterns dips to 0.735 of its peaks, halfway between them (@fig:dif-rayleigh). The eye notices a dip of this size at once. A careful observer, or a camera and a computer, can split stars a little closer than $\theta_\mathrm{R}$. So the rule is a convention, but a useful one, since the dip vanishes not far below it. For the Hubble Space Telescope, with $D = \qty{2.4}{m}$, at \qty{550}{nm}, it gives $\theta_\mathrm{R} = 2.80 \times 10^{-7}$ rad, which is $0.058''$.

::: example ex:dif-headlights (Two headlights)
A car comes towards you at night on a long straight road. Its two headlights are \qty{1.4}{m} apart. The pupil of your eye is \qty{5.0}{mm} wide in the dark. Take \qty{550}{nm} for the light. Find the largest distance at which diffraction lets you see the two lights apart.

*Estimate.* Chapter 4 found $46''$ for a pupil of \qty{3}{mm}, about $2 \times 10^{-4}$ rad. A wider pupil does better, so take about $1.5 \times 10^{-4}$ rad. Then \qty{1.4}{m} subtends this angle at about $1.4/(1.5 \times 10^{-4})$, or \qty{9}{km}.

*Solution.* @eq:dif-rayleigh gives
$$ \theta_\mathrm{R} = 1.22 \times \frac{550 \times 10^{-9}\,\mathrm{m}}{5.0 \times 10^{-3}\,\mathrm{m}} = 1.34 \times 10^{-4}\,\mathrm{rad} . $$
The two lights subtend the angle $s/L$ at the distance $L$. They are seen apart while $s/L \ge \theta_\mathrm{R}$, so out to
$$ L = \frac{s}{\theta_\mathrm{R}} = \frac{1.4\,\mathrm{m}}{1.34 \times 10^{-4}} = \qty{10.4}{km} . $$

*Check.* The answer is close to the estimate. Real eyes do worse in the dark. The lens and cornea blur a wide pupil more than diffraction does, and an eye resolves about $1'$, or $2.9 \times 10^{-4}$ rad. That gives about \qty{4.8}{km}, so diffraction is not what limits you on the road.
:::

## The limit of a microscope

A microscope looks at a point of a small object from close by. Its objective takes in the light that leaves the point in a cone of half-angle $\alpha$. The numerical aperture is $\mathrm{NA} = n\sin\alpha$, with $n$ the index between the object and the lens, as in Chapter 4. Where does the factor 0.61 come from? Run the light backwards. Light retraces its path, so a point of the image sends light back through the objective. It leaves the objective as a wave that converges onto the object plane, in the same cone of half-angle $\alpha$.

A converging wave from a round lens of diameter $D$ and focal length $f$ makes an Airy pattern in its focal plane. The first dark ring lies at the angle $1.22\lambda/D$ seen from the lens, which is the radius $1.22\lambda f/D$ in the focal plane. The cone has $\tan\alpha = D/(2f)$, so this radius is $0.61\lambda/\tan\alpha$. For a small cone $\tan\alpha$ and $\sin\alpha$ agree. A good objective obeys the sine condition of Abbe, and then $\sin\alpha$ is the right form even for a wide cone. Between the object and the lens the wavelength is $\lambda/n$. So the first dark ring in the object plane has the radius
$$ d_\mathrm{min} = \frac{0.61\,\lambda/n}{\sin\alpha} = \frac{0.61\,\lambda}{n\sin\alpha} = \frac{0.61\,\lambda}{\mathrm{NA}} . $$
Two points of the object closer than this have images that overlap by more than the Rayleigh rule allows. This is the limit of @eq:opi-microscope-limit, and the 0.61 is half of 1.22.

::: check chk:dif-circle
1. Find the angle of the first dark ring of a telescope with $D = \qty{100}{mm}$ at \qty{550}{nm}, in arcseconds.
2. Why does a round hole of diameter $D$ spread light a little more than a slit of width $D$?
3. A telescope is replaced by one with three times the diameter. How do the angle of the first dark ring and the power collected from a star change?
4. Find the limit $0.61\lambda/\mathrm{NA}$ for an oil objective with $\mathrm{NA} = 1.40$ in light of \qty{500}{nm}.
:::
