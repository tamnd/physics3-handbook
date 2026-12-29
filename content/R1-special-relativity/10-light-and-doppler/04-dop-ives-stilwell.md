---
title: Ives and Stilwell (1938) and the storage rings of today
---

The transverse Doppler effect of @sec:dop-any-angle is the time dilation of a clock that sends light. To measure it, you need fast clocks that shine, and atoms are such clocks. This section follows the experiment of 1938 that first saw the slow clocks of moving atoms, and the experiments with stored ions that test the same rule today.

## Why not look from the side

Hydrogen atoms that move at \qty{1000}{km/s} have $\beta = 0.0033$. Seen at $90°$ to their motion, their light is shifted by $\beta^2/2 = 5.6 \times 10^{-6}$ of its frequency (@eq:dop-angle-series). That is a small shift, and the first-order term hides it.

By @eq:dop-angle-series the first-order shift is $\beta\cos\theta$. Let the line of sight miss $90°$ by the small angle $\delta$. Then $\cos\theta = \pm\sin\delta \approx \pm\delta$, and the error in the shift is $\beta\delta$. It equals the whole transverse effect when $\beta\delta = \beta^2/2$, that is when $\delta = \beta/2$. At $\beta = 0.004$ this is \qty{0.002}{rad}, or $0.11°$. The atoms in a beam do not all move in one direction to that accuracy. So a view from the side measures the spread of the beam, not the clocks of the atoms.

Herbert Ives and G. R. Stilwell looked along the beam instead. Light that the atoms send forward and light that they send backward have large shifts of first order, of opposite sign. The mean of the two lines keeps only the shift of second order [@ives1938].

## The mean of the forward and backward lines

Let atoms move at $\beta c$ in the frame $S$ of the laboratory, and let them give light of the wavelength $\lambda_0$ in their own frame. A spectrograph receives the light that travels at the angle $\theta$ to the motion. A mirror sends it also the light that leaves the atoms in the opposite direction, at $180° - \theta$.

::: derivation der:dop-mean (The mean of the two lines)
The wavelength is $c/f$, so by @eq:dop-angle the light at the angle $\theta$ has

$$
\lambda = \gamma\,(1 - \beta\cos\theta)\,\lambda_0 .
$$

At $180° - \theta$ the cosine changes its sign. So the forward line and the backward line have

$$
\lambda_\mathrm{f} = \gamma\,(1 - \beta\cos\theta)\,\lambda_0 , \qquad \lambda_\mathrm{b} = \gamma\,(1 + \beta\cos\theta)\,\lambda_0 .
$$

Add the two, and the terms with $\beta\cos\theta$ cancel. The mean of the two lines is

$$
\frac{\lambda_\mathrm{f} + \lambda_\mathrm{b}}{2} = \gamma\lambda_0 .
$$

Subtract $\lambda_0$, and expand $\gamma = 1 + \beta^2/2 + \dots$ (@eq:pst-gamma-small):

$$
\frac{\lambda_\mathrm{f} + \lambda_\mathrm{b}}{2} - \lambda_0 = (\gamma - 1)\,\lambda_0 \approx \frac{1}{2}\,\beta^2\lambda_0 .
$$ {#eq:dop-mean-shift}
:::

The result holds for every angle $\theta$, so the spectrograph need not look exactly along the beam. The mirror needs only to send the light back along the same path, so that the two lines have opposite angles. The half distance between the lines, $\gamma\beta\lambda_0\cos\theta$, gives the speed of the atoms on the same plate.

Without time dilation the mean does not move. Take the rule of sound, with a source that moves at $\beta c$ through an ether at rest in the laboratory. The waves are crowded ahead and spread behind, and $\lambda = (1 \mp \beta\cos\theta)\,\lambda_0$. The mean of the two lines is then $\lambda_0$, with no shift at all. So the test is sharp: the mean moves to the red by $\beta^2\lambda_0/2$ if the clocks of the atoms run slow, and stays put if they do not.

## The experiment of 1938

Ives and Stilwell made their fast atoms in a tube of hydrogen. A voltage of several kilovolts sped up the ions $\mathrm{H_2^+}$ and $\mathrm{H_3^+}$, which broke up in the gas into atoms. Each atom keeps the speed of its ion. At one voltage the ions of two and of three atoms get the same energy, so their speeds squared are in the ratio 3 to 2. So one voltage gave atoms of two speeds, in the ratio $\sqrt{3/2}$, and two sets of lines on one plate. The spectrograph looked along the beam, and a mirror in the tube sent back the light of the other direction [@ives1938].

They photographed the line H-beta of hydrogen, at \qty{486.1}{nm}. Each plate showed the line of atoms at rest in the middle, a line shifted to the blue on one side and a line shifted to the red on the other. The first-order shift, 1 to \qty{2}{nm}, gave the speed of the atoms. It agreed with the speed from the voltage within three percent. The mean of the shifted lines lay a few picometres to the red of the line at rest.

::: example ex:dop-hbeta (The line H-beta at the speeds of 1938)
*Problem.* On one plate of 1938 the atoms from $\mathrm{H_2^+}$ moved at $\beta = 3.806 \times 10^{-3}$. (a) Find their speed, and the voltage that gave it. The ion $\mathrm{H_2^+}$ has the rest energy \qty{1877}{MeV}. (b) Find the forward and backward wavelengths of H-beta, \qty{486.1}{nm} at rest, along the beam. (c) Find the shift of the mean of the two lines, and compare it with the \qty{3.45}{pm} that Ives and Stilwell measured.

*Solution.* (a) The speed is $\beta c = 3.806 \times 10^{-3} \times \qty{2.998e5}{km/s} = \qty{1141}{km/s}$. The kinetic energy of the ion is $\frac{1}{2}Mv^2 = \frac{1}{2}\beta^2 Mc^2$, and it equals $eV$:

$$
eV = \frac{1}{2} \times (3.806 \times 10^{-3})^2 \times \qty{1877e6}{eV} = \qty{13.6e3}{eV} .
$$

The voltage is \qty{13.6}{kV}.

(b) For the factor $\gamma$ the series of @eq:pst-gamma-small is enough: $\gamma - 1 = \beta^2/2 = 7.24 \times 10^{-6}$. Along the beam $\cos\theta = 1$, so by @der:dop-mean

$$
\lambda_\mathrm{f} = \gamma\,(1 - \beta)\,\lambda_0 = 1.00000724 \times 0.996194 \times \qty{486.1}{nm} = \qty{484.253}{nm} ,
$$

$$
\lambda_\mathrm{b} = \gamma\,(1 + \beta)\,\lambda_0 = 1.00000724 \times 1.003806 \times \qty{486.1}{nm} = \qty{487.954}{nm} .
$$

The lines lie \qty{1.85}{nm} on either side of the line at rest.

(c) By @eq:dop-mean-shift the mean moves by

$$
\frac{1}{2}\,\beta^2\lambda_0 = 7.24 \times 10^{-6} \times \qty{486.1}{nm} = \qty{3.52e-3}{nm} = \qty{3.52}{pm} .
$$

The measured \qty{3.45}{pm} is 98 percent of it.

*Check.* The mean of \qty{484.253}{nm} and \qty{487.954}{nm} is \qty{486.1035}{nm}, which is \qty{3.5}{pm} above \qty{486.1}{nm}, the same as (c) within the rounding. The shift is about 1/500 of the distance of each line from the middle, which is why the plates had to be read to a fraction of a picometre.
:::

@fig:dop-ives shows the eight lines that Ives and Stilwell measured, five from atoms of $\mathrm{H_2^+}$ and three from atoms of $\mathrm{H_3^+}$. Every point lies close to the curve of the slow clock and far from the line of no shift.

::: figure fig:dop-ives {fig=r1-10-ives width=1 interactive=dop-ives}
The shift of the mean of the forward and backward lines of H-beta, in picometres, against the first-order shift $\beta\lambda_0$ in nanometres, for the eight lines of Ives and Stilwell in 1938. The open circles come from atoms of $\mathrm{H_2^+}$ and the filled ones from atoms of $\mathrm{H_3^+}$. The accent curve is the shift of a slow clock, $\beta^2\lambda_0/2$, from @eq:dop-mean-shift. The horizontal line at zero is the shift without time dilation. The measured shifts lie between 0.91 and 1.04 times the curve.
:::

Ives read his result in the terms of an ether, as the slowing of moving clocks in the theory of Larmor and Lorentz. The number that he measured is the one of @eq:dop-mean-shift, and the reading of this book needs no ether. In 1962 H. I. Mandelberg and L. Witten repeated the experiment with hydrogen atoms up to \qty{2800}{km/s} [@mandelberg1962]. They wrote the factor $\gamma$ in the mean of the lines as $(1 - \beta^2)^{-n}$, and found $n = 0.498 \pm 0.025$, against $1/2$ for relativity.

## The storage rings of today

The modern versions use ions that circle in a storage ring and lasers in place of a spectrograph. In the ring ESR at Darmstadt, ions of lithium $^7\mathrm{Li}^+$ were kept at $\beta = 0.338$ [@botermann2014]. At rest, the ion absorbs light at two frequencies $\nu_1$ and $\nu_2$ near \qty{548.5}{nm}, from two lower levels close together to one upper level. One laser shines along the motion of the ions, and another against it.

The ions run away from the light of the first laser. By @eq:dop-factor with $-\beta$, its frequency $\nu_\mathrm{p}$ in the laboratory reaches the ions as $\nu_\mathrm{p}\sqrt{(1 - \beta)/(1 + \beta)}$. The ions run into the light of the second laser, which reaches them as $\nu_\mathrm{a}\sqrt{(1 + \beta)/(1 - \beta)}$. Each laser is tuned until the ions absorb it, the first on one line and the second on the other:

$$
\nu_\mathrm{p}\sqrt{\frac{1 - \beta}{1 + \beta}} = \nu_1 , \qquad \nu_\mathrm{a}\sqrt{\frac{1 + \beta}{1 - \beta}} = \nu_2 .
$$

Multiply the two, and the factors cancel, because the factors for receding and approaching at one speed multiply to 1 (@sec:dop-doppler):

$$
\nu_\mathrm{a}\,\nu_\mathrm{p} = \nu_1\,\nu_2 .
$$ {#eq:dop-ring-product}

The speed of the ions has dropped out. The rule holds only if the clocks of the ions run slow by $\gamma$. Without time dilation the ions would receive $\nu_\mathrm{p}(1 - \beta)$ and $\nu_\mathrm{a}(1 + \beta)$, as a listener who moves through still air does (@sec:dop-doppler). The product would then carry the factor $1 - \beta^2$. At $\beta = 0.338$ the lasers had wavelengths of \qty{386}{nm} and \qty{780}{nm}, far on either side of the line at rest. Their frequencies were measured to a few parts in $10^9$. The two sides of @eq:dop-ring-product agreed, and the square root of their ratio differed from 1 by $(1.5 \pm 2.3) \times 10^{-9}$.

The test is far sharper than that of 1938. Without time dilation the square root would differ from 1 by $\gamma - 1 = 0.063$ at $\beta = 0.338$, about $\beta^2/2$. The authors divide the measured difference by $\beta^2 = 0.114$, and the error of $2.3 \times 10^{-9}$ becomes the bound $2.0 \times 10^{-8}$ on that ratio. Clocks that move at a third of the speed of light run slow by the factor $\gamma$, to about 4 parts in $10^8$ of the effect.

::: check chk:dop-ives-stilwell
1. At $\beta = 0.003$, by what fraction of $\lambda_0$ does the mean of the forward and backward lines move?
2. Why does an error in the angle of the spectrograph not spoil the mean of the two lines?
3. In the storage ring, why does the speed of the ions not need to be known to test @eq:dop-ring-product?
:::
