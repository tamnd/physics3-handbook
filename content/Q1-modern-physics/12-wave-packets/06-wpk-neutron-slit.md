---
title: Shull's neutrons through a slit
---

Section 3 found that a slit of width $a$ spreads the momenta of the particles that pass it by about $h/a$ (@eq:wpk-slit). For light this is the familiar spread of a beam behind a slit. In 1969 Clifford Shull reported a test of the rule with neutrons, particles with mass that no one would call a wave in daily life. The angles were a few seconds of arc, and measuring them took a special spectrometer. This section describes his test and a later one with slower neutrons.

## The angles to be measured

A neutron with the wavelength $\lambda$ that passes a slit of width $a$ leaves with directions spread over angles of about $\lambda/a$. For slow neutrons from a reactor, $\lambda$ is a few tenths of a nanometre. A slit can hardly be made narrower than a few micrometres, so $\lambda/a$ is about $10^{-4}$ rad. One second of arc, written $1''$, is $1/3600$ of a degree, or $\qty{4.848e-6}{rad}$. The spread is then some tens of seconds of arc.

::: example ex:wpk-neutron-slit (Neutrons through a slit of 5 micrometres)
Neutrons with $\lambda = \qty{0.443}{nm}$ pass a slit of width $a = \qty{5.0}{\micro m}$. Find their speed, the angle of the first dark places and the spread of their sideways speed.

The speed is $v = h/(m_\mathrm{n}\lambda) = \qty{6.626e-34}{J.s}/(\qty{1.675e-27}{kg} \times \qty{4.43e-10}{m}) = \qty{893}{m/s}$. By @eq:wpk-slit the first dark places lie at
$$
\theta_1 = \frac{\lambda}{a} = \frac{\qty{4.43e-10}{m}}{\qty{5.0e-6}{m}} = \qty{8.86e-5}{rad} = 18.3''.
$$
The sideways momentum spreads by about $p\theta_1 = h/a$, so the sideways speed spreads by about $h/(m_\mathrm{n}a) = \qty{0.079}{m/s}$. A neutron that moves at 893 m/s along the beam gets a sideways speed of about 8 cm/s from the slit. One metre behind the slit the dark places are $2\theta_1 \times \qty{1}{m} = \qty{0.18}{mm}$ apart.
:::

A beam made parallel by two slits a metre apart cannot show this. Its own directions spread over many seconds of arc unless the two slits are as narrow as the one under test, and then almost no neutrons pass. Shull used the reflection of neutrons by perfect crystals instead, which selects directions far more sharply.

## Shull's spectrometer

A perfect crystal of silicon reflects neutrons of one wavelength only when they arrive within a few seconds of arc of the Bragg angle, @eq:xry-bragg. Two such crystals with parallel planes form a double-crystal spectrometer, @fig:wpk-shull-setup. The first crystal sends on a beam whose directions lie within a few seconds of arc. The second crystal reflects a neutron into the detector only if its direction matches the setting of the crystal to within a few seconds of arc. Turning the second crystal through small angles $\varepsilon$ and counting at each setting gives the spread of the directions in the beam.

::: figure fig:wpk-shull-setup {fig=q1-12-shull-setup width=1 alt="A sketch seen from above, not to scale. A wide arrow labelled neutrons from the reactor comes from the lower left to a long thin block labelled first silicon crystal. A narrow beam leaves it to the right and passes a gap between two short dark bars labelled slit with gadolinium edges. Behind the slit the beam spreads into a thin fan drawn dashed. It reaches a second long thin block labelled second silicon crystal, which is drawn turned by a small angle epsilon, and the reflected beam goes up to a box labelled detector."}
Shull's double-crystal spectrometer, seen from above and not to scale. The first crystal of silicon reflects a beam of neutrons with $\lambda = \qty{0.443}{nm}$ and directions sharp to a few seconds of arc. The slit between the crystals spreads the beam. The second crystal, turned through the small angle $\varepsilon$, reflects only the neutrons with one direction into the detector. The fan behind the slit is drawn far wider than it is.
:::

With no slit in the beam the counts against $\varepsilon$ form a narrow peak, the width of the instrument. A slit between the crystals widens the peak, and the widening is the spread that the slit gives. The second crystal measures directions, so it reads the distribution of $p_y$ itself. No screen far behind the slit is needed.

::: experiment xp:wpk-shull (Shull's single slit for neutrons, 1969)
Clifford Shull sent neutrons with $\lambda = \qty{0.443}{nm}$ through slits between $\qty{4.1}{\micro m}$ and $\qty{21}{\micro m}$ wide [@shull1969]. The edges of the slits were made of gadolinium, which absorbs slow neutrons strongly, so the edges let no neutron through. The two crystals were perfect silicon, reflecting from their (111) planes. He found that each slit widened the beam, by up to about $20''$ for the narrowest one, and that the widening agreed with the width calculated from the theory of diffraction.
:::

## The width against the slit

For small angles a slit in a plane wave gives the far pattern of F4 (@eq:ftr-slit),
$$
I(\theta) = I_0\left(\frac{\sin u}{u}\right)^2, \qquad u = \frac{\pi a\theta}{\lambda},
$$ {#eq:wpk-slit-pattern}
with its first zeros at $\theta = \pm\lambda/a$. The full width of its central peak at half height is
$$
\Delta\theta = 0.886\,\frac{\lambda}{a}.
$$ {#eq:wpk-slit-width}
The rule holds for small angles, a slit that is wider than $\lambda$, and an incoming wave that is plane across the whole slit. For Shull's slits it gives $\Delta\theta = 3.9''$ at $\qty{21}{\micro m}$ and $19.7''$ at $\qty{4.1}{\micro m}$, @fig:wpk-shull-widths. The narrowest slit gives the largest spread, about the $20''$ that Shull measured.

::: figure fig:wpk-shull-widths {fig=q1-12-shull-widths width=1 alt="Two graphs. Graph a: the intensity, from 0 to 1, against the angle in seconds of arc, from minus 40 to 40. A narrow tall peak labelled 21 micrometres has a full width of about 4 seconds of arc. A wide peak labelled 4.1 micrometres has a full width of about 20 seconds of arc, with zeros at about plus and minus 22 and small side peaks beyond them. Graph b: the full width at half height in seconds of arc, from 0 to 30, against the slit width in micrometres, from 0 to 25. A curve falls from about 27 at 3 micrometres to about 3.2 at 25. Two dots on it mark 4.1 and 21 micrometres."}
The calculated spread of neutrons with $\lambda = \qty{0.443}{nm}$ behind a single slit, @eq:wpk-slit-width. (a) The pattern against the angle for the narrowest and the widest of Shull's slits, each scaled to 1 at its peak. (b) The full width at half height against the width of the slit. The dots mark the two ends of the range of Shull's slits.
:::

The product of the two widths does not depend on the slit. With $p_y = p\theta$ and $p = h/\lambda$, @eq:wpk-slit-width reads
$$
a\,\Delta p_y = 0.886\,h,
$$
where $\Delta p_y$ is the full width of the central peak of $p_y$ at half height. Halve the slit and the spread doubles. These widths are full widths at half height, not the standard deviations of @thm:wpk-heisenberg. The standard deviation of the pattern @eq:wpk-slit-pattern is infinite, because its side peaks fall off only as $1/\theta^2$. So the slit tests the trade between the two widths, not the constant $\hbar/2$.

The edges of gadolinium matter for what the test means. A neutron that touches an edge is absorbed, so the neutrons that reach the detector passed without a collision. The spread does not come from kicks by the jaws of the slit. It comes from the width of the wave in the slit. The pattern of even the widest slit shows that the wave of each neutron was coherent across at least $\qty{21}{\micro m}$ [@shull1969].

## Slower neutrons, wider patterns

The angles grow with the wavelength. In the 1980s Roland Gähler, Anton Zeilinger, Shull and co-workers used neutrons of about $\qty{2}{nm}$ from the cold source of the reactor of the Institut Laue-Langevin in Grenoble [@zeilinger1988]. A slit $\qty{20}{\micro m}$ wide defined the beam. The slit under test stood $\qty{5}{m}$ further on, and a second slit of $\qty{20}{\micro m}$, $\qty{5}{m}$ behind it, was moved across the pattern. A slit $\qty{0.1}{mm}$ wide then gives first dark places $\lambda L/a = \qty{0.1}{mm}$ from the middle, five times the width of the scanning slit.

They measured the patterns of single slits and of a double slit, with their side peaks and fringes. The patterns agreed in detail with the calculation from the theory of waves [@zeilinger1988]. The trade between the width of a slit and the spread of momenta behind it holds for neutrons as it does for light, the subject of the lab in Section 7.

::: check chk:wpk-neutron-slit
1. Shull replaced a slit of $\qty{21}{\micro m}$ by one of $\qty{4.1}{\micro m}$. By what factor did the calculated spread grow?
2. Why did Shull measure the directions with a crystal instead of a screen behind the slit?
3. Why does the slit test the product of the two widths but not the constant $\hbar/2$?
:::
