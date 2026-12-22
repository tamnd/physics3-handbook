---
title: Prisms and gratings
---

A star sends us nothing but its light, so all that we learn about it must come from that light. But the light of the Sun, of a lamp or of a star is a mixture of many wavelengths. To read it, we first spread it out, so that each wavelength lands at its own place. Two tools do this, the prism and the grating. The section ends at the focus of a telescope, with the instrument that records the spectrum of one star.

## Newton's prism

Early in 1666 Isaac Newton procured a triangular glass prism "to try therewith the celebrated Phænomena of Colours" [@newton1672]. He darkened his room, made a small round hole in the window shutter and set the prism in the beam of sunlight behind it. On the far wall the light made a band of colours, red at one end and violet at the other, @fig:spc-newton-prism.

::: figure fig:spc-newton-prism {fig=a1-05-newton-prism width=1}
Newton's prism, not to scale. A narrow beam of sunlight comes through a hole in the shutter and passes through a glass prism. The glass bends violet light more than red light, so the beam fans out into a band of colours on the far wall, from red to violet. The bends are drawn larger than for real glass.
:::

Newton expected a round spot, the image of the round hole and the round Sun. But the patch was oblong. The wall was 22 feet from the prism, and the band was $13\tfrac{1}{4}$ inches long but only $2\tfrac{5}{8}$ inches wide. Newton compared "the length of this coloured Spectrum with its breadth" and found it "about five times greater" [@newton1672]. The breadth fits the angle of the Sun, as @exr:spc-newton-band shows. So why was the band so long? That needed a new idea.

Newton tested his idea with a second prism. A board with a small hole let through only one colour of the band. A second board 12 feet away passed it on to a second prism [@newton1672]. The second prism bent that light again, by the same angle for the same colour, but it made no new colours. Violet light was always bent more than red light. So white light, Newton concluded, is "a Heterogeneous mixture of differently refrangible Rays" [@newton1672]: each colour is bent by its own angle.

In the language of M2, the speed of light in glass depends on the wavelength. So does the refractive index of the glass, which is larger for short wavelengths. This is dispersion, which M2 met in the waves on the open sea in Chapter 10. The band of light spread out by wavelength is the spectrum of the light, the word that Newton gave to his band.

An instrument that spreads light into its spectrum, so that an eye or a detector can look at each wavelength, is a **spectroscope**. Newton's hole, prism and wall made one. But a prism has two faults for measurement. First, the angle by which it bends each wavelength depends on the glass and follows no simple rule. So each prism must be calibrated with lines of known wavelength. Second, ordinary glass absorbs the ultraviolet. The grating has neither fault.

## The grating

A grating spreads light in another way, by interference. A transmission grating is a flat plate of glass ruled with many fine, parallel, equally spaced lines. Light goes through the clear strips between them. The distance $d$ from one strip to the next is the grating spacing. A grating of 600 lines per millimetre has $d = (1/600)\,\mathrm{mm} = \qty{1667}{nm}$, about three wavelengths of green light.

Let a plane wave of one wavelength $\lambda$ fall on the grating square to it, @fig:spc-grating. Each strip then sends out waves in all directions, all in phase. M2 added the waves of a line of $N$ such sources in @sec:itf-many-sources, and the same sum works here. In a far direction at the angle $\theta$ from the normal, the waves of two neighbouring strips differ in path by $d \sin\theta$. When this step is a whole number of wavelengths, all $N$ waves arrive in phase. They add to a bright main peak, as for two slits in @eq:itf-far-angles. So the grating sends light of the wavelength $\lambda$ in the directions
$$ d \sin\theta = m \lambda , $$ {#eq:spc-grating}
where the whole number $m = 0, \pm 1, \pm 2$ and so on is the order. The angle $\theta$ is measured from the normal, and $\lambda$ is the wavelength in the air around the grating. The rule holds far from the grating, or at the focus of a lens behind it, for light that falls square to the grating.

::: figure fig:spc-grating {fig=a1-05-grating width=0.8}
A grating, not to scale. A plane wave falls square onto clear strips that are $d$ apart. In the direction $\theta$ the paths from two neighbouring strips differ by $d\sin\theta$, the short side of the small right triangle. Where this step is one wavelength, the waves from all strips arrive in phase: the first order, $m = 1$. Red light, with its longer wavelength, leaves at a larger angle than violet light.
:::

In the direction $\theta = 0$, the order $m = 0$, all wavelengths are in phase, so the grating passes white light straight through. In every other order the angle grows with the wavelength, and red light leaves at a larger angle than violet light. This is the opposite of a prism, which bends violet the most. The grating has a second advantage, a simple rule. From a measured angle and a known spacing, @eq:spc-grating gives the wavelength with no calibration. A reflection grating, a mirror ruled with grooves, obeys the same rule for light that falls square to it.

::: example ex:spc-grating-h-alpha (The red line of hydrogen on a grating)
The red line of hydrogen, H-alpha, has the wavelength $\lambda = \qty{656.279}{nm}$ in air [@kramida2026]. Find the angles at which a grating of 600 lines per millimetre, in air, sends it in the first, second and third orders.

The spacing is $d = \qty{1666.7}{nm}$. The light is in air and NIST gives the wavelength in air, so @eq:spc-grating applies with this value. For $m = 1$,
$$ \sin\theta_1 = \frac{\lambda}{d} = \frac{\qty{656.279}{nm}}{\qty{1666.7}{nm}} = 0.3938 , \qquad \theta_1 = \qty{23.19}{°} . $$
For $m = 2$, $\sin\theta_2 = 2\lambda/d = 0.7875$ and $\theta_2 = \qty{51.96}{°}$. For $m = 3$, $3\lambda/d = 1.181$ is larger than 1, so there is no third order. On each side of the straight beam the grating shows H-alpha twice.
:::

## The orders

What do the other orders hold? Each holds a whole spectrum, @fig:spc-orders. For a grating of 600 lines per millimetre, the light from $\qty{400}{nm}$ to $\qty{700}{nm}$ spreads from $\qty{13.9}{°}$ to $\qty{24.8}{°}$ in the first order. The second order runs from $\qty{28.7}{°}$ to $\qty{57.1}{°}$, twice as wide in $\sin\theta$. The third order starts at $\qty{46.1}{°}$ but stops at $\qty{556}{nm}$, where $3\lambda = d$ and the light leaves along the grating.

::: figure fig:spc-orders {fig=a1-05-orders width=1}
The visible spectrum from 400 to 700 nm in the orders $m = 0$ to 3 of a grating of 600 lines per millimetre, against the angle $\theta$ from the normal, to scale. The order 0 is white at $\theta = 0$. The first order spans 13.9° to 24.8°, the second 28.7° to 57.1°, and the third runs from 46.1° up to 556 nm at 90°. The second and the third orders overlap between 46.1° and 57.1°. The dashed lines mark H-alpha, 656.3 nm, at 23.2° and 52.0°.
:::

So the second and third orders overlap. By @eq:spc-grating, two wavelengths leave at the same angle when $m\lambda$ is the same. Then $\qty{600}{nm}$ in the second order and $\qty{400}{nm}$ in the third both leave at $\sin\theta = \qty{1200}{nm}/d$, and a line seen at that angle could be either. To prevent this, astronomers place a colour filter in the beam that passes only the band they want. Then only one order reaches the detector at each place. The first order of visible light is free of the problem: the second order of the shortest wavelength, $2 \times \qty{400}{nm}$, lies beyond the first order of the longest, $\qty{700}{nm}$.

## The resolving power

The lines of a star often lie close together. Two lines of nearby wavelengths $\lambda$ and $\lambda + \Delta\lambda$ give two peaks, but each peak has a width. If the lines are too close, the peaks merge into one. How close may they be? The answer comes from the width of a peak, which M2 found.

::: derivation der:spc-resolving-power (The resolving power of a grating)
Let $N$ strips of the grating be lit. The phase step from one strip to the next is $\phi = 2\pi d \sin\theta / \lambda$. A main peak of the order $m$ sits at $\phi = 2\pi m$. M2 found the first zero beside the central peak at $\phi = 2\pi/N$ (@eq:itf-many-width). The pattern repeats each $2\pi$ in $\phi$, so the first zero beside the peak of order $m$ is at $\phi = 2\pi m + 2\pi/N$. In $\sin\theta$ this zero lies $\lambda/(Nd)$ beyond the peak.

The peak of the second line, by @eq:spc-grating, lies at $\sin\theta = m(\lambda + \Delta\lambda)/d$, which is $m\,\Delta\lambda/d$ beyond the first. Take the two lines as resolved, at the limit, when the peak of one falls on the first zero of the other, as Chapter 4 did for two stars (@eq:tel-rayleigh). Then $m\,\Delta\lambda/d = \lambda/(Nd)$, and the spacing $d$ drops out:
$$ R = \frac{\lambda}{\Delta\lambda} = m N . $$ {#eq:spc-resolving-power}
:::

The number $R$ is the resolving power. It grows with the number of lit lines and with the order, but it does not depend on the spacing. Take the two yellow lines of mercury in @fig:spc-resolving, at $\qty{576.961}{nm}$ and $\qty{579.067}{nm}$ in air [@kramida2026]. They are $\qty{2.106}{nm}$ apart, so they need $R = \qty{578.01}{nm}/\qty{2.106}{nm} = 274.5$, at least 275 lit lines in the first order. A beam $\qty{2}{mm}$ wide on a grating of 600 lines per millimetre lights 1200 lines. That gives $R = 1200$ in the first order, and it separates the pair with room to spare.

::: figure fig:spc-resolving {fig=a1-05-resolving width=0.8}
The two yellow lines of mercury, 576.961 nm and 579.067 nm in air [@kramida2026], in the first order of a grating with $N$ lit lines. The curves come from the pattern of M2 (@eq:itf-many-intensity), for lines of equal strength. The horizontal axis is the wavelength that @eq:spc-grating gives for each angle. With $N = 100$ ($R = 100$) the two peaks merge into one. With $N = 275$ they are at the limit of being resolved, and with $N = 1200$ they stand clear apart.
:::

## The spectrograph of a telescope

Now put a spectroscope with a detector at the focus of a telescope, and it records the spectrum of one star, @fig:spc-spectrograph. Such an instrument is a spectrograph. A narrow slit sits in the focal plane: it lets through the light of the star and cuts out the light of its neighbours. A lens, the collimator, makes the light from the slit parallel. The grating then sends each wavelength off at its own angle. A second lens, the camera, brings each direction to its own place on the detector.

::: figure fig:spc-spectrograph {fig=a1-05-spectrograph width=1}
The spectrograph at the focus of a telescope, seen from the side, not to scale. The light of the star comes to a focus on the slit. The collimator lens makes it parallel, the grating sends each wavelength in its own direction, and the camera lens focuses each direction onto the detector, violet nearer the axis and red farther out. Each wavelength makes its own image of the slit, a line across the spectrum.
:::

Each wavelength makes an image of the slit at its own place, so a spectral line is an image of the slit. A narrow slit gives sharp lines, but a wide one lets in more light, and the astronomer must choose between them. How far apart do two wavelengths land? By @eq:tel-image-scale, the camera of focal length $f$ puts the direction $\theta$ at the distance $f\theta$ on the detector. A change of wavelength $\Delta\lambda$ turns the direction by $\Delta\theta = m\,\Delta\lambda/(d\cos\theta)$, from @eq:spc-grating for small changes.

Take a grating of 600 lines per millimetre in the first order near H-alpha, where $\cos\theta = \cos\qty{23.19}{°} = 0.919$. One nanometre turns the beam by $1/(\qty{1666.7}{nm} \times 0.919) = \qty{6.529e-4}{rad}$. So a camera of focal length $\qty{0.5}{m}$ spreads each nanometre over $\qty{0.326}{mm}$ of the detector, and a pixel $\qty{15}{\mu m}$ wide covers $\qty{0.046}{nm}$. @sec:spc-doppler turns shifts of lines of this size into speeds of stars.

This spread has a price. The spectrum spreads the light of a star over many pixels, so each pixel gets little of it. A spectrum therefore needs far more light than a photo of the same star. This is one reason for the large mirrors of Chapter 4.

::: check chk:spc-prism-grating
1. Which colour does a prism bend most? Which colour does a grating send farthest from the straight beam?
2. A grating has 300 lines per millimetre. At what angle does it send light of $\qty{500}{nm}$ in the first order?
3. A grating of 600 lines per millimetre sends light of $\qty{650}{nm}$ in the second order. Which wavelength of the third order leaves at the same angle?
4. How many lines of a grating must be lit to separate the two yellow lines of mercury in the second order?
5. Why does the spectrograph of a telescope have a slit at the focus?
:::
