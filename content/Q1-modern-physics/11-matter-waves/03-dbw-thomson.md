---
title: Electrons through foils
---

Davisson and Germer used slow electrons that bounce back from the face of a crystal. In Aberdeen, George Paget Thomson and his student Alexander Reid sent fast electrons through thin films [@thomson1927]. In Thomson's paper of 1928 the electrons had energies of 17 to $\qty{61}{keV}$. Their wavelengths were about fifty times shorter than the spacing of the atoms. The pictures they got were rings, and the rings looked like the X-ray patterns of a powder. This section explains the rings and fits Thomson's measurements.

## Thomson's camera

The camera of 1928 is a long tube under a low vacuum, @fig:dbw-thomson-camera [@thomson1928]. An induction coil drives a discharge in the tube A, which makes cathode rays, that is, electrons. They pass through a fine tube B, $\qty{0.23}{mm}$ wide and $\qty{6}{cm}$ long, and strike a thin film at C. A photographic plate D, $L = \qty{32.5}{cm}$ further on, records where they land. A screen of willemite at E glows where the electrons hit, so that the beam can be checked before an exposure.

::: figure fig:dbw-thomson-camera {fig=q1-11-thomson-camera width=0.9 alt="A schematic, not to scale, of a horizontal camera. At the left, a round bulb labelled A with a cathode inside; the word cathode stands to its left. A narrow tube labelled B, 6 cm long, leads to a thin vertical film labelled C. From C, a narrow cone opens to the right and reaches a vertical plate labelled D at the far right; a dimension line from C to D is marked L equals 32.5 cm. A small screen labelled E sits below the path in front of the plate."}
Thomson's camera, redrawn and not to scale [@thomson1928]. Electrons from the discharge in A pass the fine tube B and the film C. The plate D records the rings at $L = \qty{32.5}{cm}$ from the film; the screen E shows the beam before an exposure.
:::

Thomson measured the voltage with a spark gap between two aluminium spheres $\qty{4}{cm}$ across. The longest gap that sparks gives the peak voltage. A magnet held near the path moved the spot on the plate as a whole, so the electrons in the beam had nearly one speed.

The films had to be so thin that each electron is scattered only once. Otherwise, Thomson wrote, the pattern blurs into a uniform blackening. Thomson etched aluminium foil in caustic potash until it was transparent, and he thinned gold leaf in aqua regia. The metal of such films is made of many tiny crystals.

## Rings from many small crystals

Take one tiny crystal with a set of planes $d$ apart. It reflects the beam only if the planes make the Bragg angle $\theta_\mathrm{B}$ with it, where $2d\sin\theta_\mathrm{B} = \lambda$ (@eq:xry-bragg). The reflected beam turns through $2\theta_\mathrm{B}$. In a film the crystals point every way. Among them, some have their planes at the right angle, and their beams fill a cone of half-angle $2\theta_\mathrm{B}$ around the axis. The cone meets the plate in a ring, @fig:dbw-rings-powder.

For fast electrons $\lambda \ll d$, so the angles are small. Then $\sin\theta_\mathrm{B} \approx \theta_\mathrm{B} = \lambda/(2d)$, and the radius of the ring on the plate is $L\tan 2\theta_\mathrm{B} \approx 2L\theta_\mathrm{B}$.

::: theorem thm:dbw-ring (The diameter of a diffraction ring) {lean="none: the small-angle form of Bragg's law is a target of the Lean list of Q1 that is not written yet"}
A beam of wavelength $\lambda$ passes a film of many small crystals in random directions. A plate stands at the distance $L$ behind the film. Planes with the spacing $d \gg \lambda$ give a ring of diameter
$$
D = \frac{2L\lambda}{d}.
$$ {#eq:dbw-ring}
:::

For electrons accelerated through $V$, $\lambda \propto 1/\sqrt{V}$, so each ring shrinks as $D \propto 1/\sqrt{V}$. A crystal has many sets of planes, and each gives a ring. In a cubic crystal with the side $a$ of the cube, the spacings are $d = a/\sqrt{h^2 + k^2 + l^2}$, where $h$, $k$ and $l$ are whole numbers. Aluminium and gold have atoms at the corners and the face centres of the cube. In such metals only the planes with $h$, $k$, $l$ all odd or all even reflect. So the first rings come from (111), (200), (220) and (311), with diameters in the ratios $\sqrt{3} : \sqrt{4} : \sqrt{8} : \sqrt{11}$.

::: figure fig:dbw-rings-powder {fig=q1-11-rings-powder width=1 alt="Two square panels side by side, each with a dark spot at the centre and four thin rings around it. The first two rings are close together and share the label 111, 200; the outer two are labelled 220 and 311. Panel a is labelled electrons, 40 kV, with rings of radius 7.7 to 14.7 mm. Panel b is labelled X-rays, with rings of radius 4.7 to 10.0 mm, in which the outer rings stand a little further out compared with the inner ring than in panel a. Each panel has a scale bar of 5 mm."}
Simulated ring patterns of a gold film, computed from Bragg's law and not photographed. (a) Electrons of $\qty{40}{kV}$ on a plate $\qty{0.30}{m}$ behind the film. The angles stay below $\ang{3}$, so the radii keep the ratios $\sqrt{3} : \sqrt{4} : \sqrt{8} : \sqrt{11}$ of @eq:dbw-ring. (b) X-rays of molybdenum, $\qty{0.0709}{nm}$, on a plate $\qty{15}{mm}$ behind the film. Here $2\theta_\mathrm{B}$ runs from $\ang{17}$ to $\ang{34}$, the rule of small angles fails, and the outer rings lie further out than these ratios. Each panel has its own scale.
:::

::: example ex:dbw-gold-ring (A ring of gold at 40 kV)
Electrons accelerated through $\qty{40}{kV}$ pass a gold film, and the plate is $L = \qty{0.30}{m}$ behind it. X-rays give $a = \qty{0.4065}{nm}$ for gold [@thomson1928]. How large is the (111) ring?

At $\qty{40}{kV}$ the correction of relativity matters at the level of 2 percent. By @eq:dbw-relativistic the bracket is $1 + 40/1022 = 1.0391$, so $\lambda = \qty{6.1321}{pm}/\sqrt{1.0391} = \qty{6.0155}{pm}$. The spacing is $d = a/\sqrt{3} = \qty{0.23469}{nm}$. Then
$$
D = \frac{2L\lambda}{d} = \frac{2 \times \qty{300}{mm} \times \qty{6.0155e-3}{nm}}{\qty{0.23469}{nm}} = \qty{15.4}{mm}.
$$
The angle $2\theta_\mathrm{B}$ is only $\ang{1.5}$, so the small-angle form is good to better than 1 part in $10^3$.
:::

The tube of a student lab works in the same way. Electrons of 2 to $\qty{5}{kV}$ pass a film of graphite and light a screen on the far side of a glass bulb. Two rings appear, from planes of graphite $\qty{0.213}{nm}$ and $\qty{0.123}{nm}$ apart. When the voltage goes up, the rings shrink, as @eq:dbw-ring predicts.

## A data lab: Thomson's rings

Thomson measured the inner ring at many voltages, with aluminium and with gold [@thomson1928]. @tbl:dbw-thomson gives his values; the data set `thomson1927` holds them. For aluminium $D$ is the inner ring. For gold it is the mean of the two inner rings, (111) and (200), which ran together at the lower voltages.

| $P$ (V) | $D$, Al (cm) | $D$, Au (cm) |
| --- | --- | --- |
| 17 500 | 3.10 | |
| 24 600 | | 2.50 |
| 30 500 | 2.45 | |
| 31 800 | 2.32 | 2.15 |
| 39 400 | | 2.00 |
| 40 000 | 2.12 | |
| 44 000 | 2.08 | |
| 45 600 | | 1.86 |
| 48 600 | 1.90 and 1.98 | |
| 54 300 | | 1.63 |
| 56 500 | 1.83 and 1.80 | |
| 61 200 | | 1.61 |

: The diameter $D$ of the inner ring against the voltage $P$ from the spark gap, for films of aluminium (nine plates) and gold (six plates). From Thomson (1928). Two plates were taken at each of two voltages of aluminium. {#tbl:dbw-thomson}

*Analysis.* By @eq:dbw-ring and @eq:dbw-relativistic, the product
$$
k = D\sqrt{P\left(1 + \frac{eP}{2m_\mathrm{e}c^2}\right)}
$$ {#eq:dbw-thomson-k}
should be the same for every plate of one film. For the nine aluminium plates, $k$ runs from 414 to $\qty{447}{cm.V^{1/2}}$. Its mean is $434.2$ with a standard error of 4.0, and Thomson found 434. For the six gold plates, the mean is $399.4 \pm 3.6$, and Thomson found 399. The scatter, 2 to 3 percent for one plate, comes mostly from the spark gap. @fig:dbw-thomson-fit plots $D$ against $1/\sqrt{P(1 + eP/2m_\mathrm{e}c^2)}$, and the points lie on lines through the origin.

::: figure fig:dbw-thomson-fit {fig=q1-11-thomson-fit width=0.9 alt="Two panels. Panel a: the ring diameter D in cm, from 0 to 3.5, against 1 over the square root of the voltage with the correction of relativity, from 0 to 0.008. Dots for aluminium and open circles for gold, between 0.004 and 0.0075, each set with a straight line from the origin; the aluminium line is a little steeper. Panel b: the residuals of the points from their lines in mm, from minus 2 to 2, against the same axis. All lie within 0.8 mm of zero except one aluminium dot at 0.0075, 1.5 mm below."}
Thomson's ring diameters from @tbl:dbw-thomson against $1/\sqrt{P(1 + eP/2m_\mathrm{e}c^2)}$. (a) The lines through the origin have the slopes $k = 434.2$ (aluminium) and 399.4 (gold), in $\mathrm{cm\,V^{1/2}}$. (b) The residuals are within $\qty{0.8}{mm}$, except the aluminium plate at $\qty{17500}{V}$, $\qty{1.5}{mm}$ below its line.
:::

The rings follow $D \propto 1/\sqrt{V}$ over a factor 3.5 in voltage. A wave of length $h/p$ gives this law, and nothing in the classical picture of a charged particle does.

The slope also gives the size of the cube. Thomson's aluminium foil had been rolled, so its crystals lay with a cube face along the film. Then the (111) planes cannot reflect, and the inner ring is (200), with $d = a/2$. So $a = 4\lambda L/D = 4L(\qty{1.2264}{nm})/k$, which is $\qty{0.367}{nm}$ with $L = \qty{32.5}{cm}$. X-rays gave $\qty{0.4046}{nm}$, 10 percent more. For gold the crystals point every way, and the mean of the (111) and (200) rings gives $a = (\sqrt{3} + 2)L(\qty{1.2264}{nm})/k = \qty{0.372}{nm}$, against 0.4065 from X-rays. Both metals come out low by about the same factor. Thomson himself found a gap of 6 percent and blamed the spark gap, which reads the peak of a voltage that changes fast. The wavelength varies as $1/\sqrt{V}$, so the voltages would have to be about 20 percent too high.

::: check chk:dbw-thomson
1. The voltage of an electron tube is doubled. By what factor does the diameter of each ring change, if relativity is ignored?
2. Why does a film of many small crystals give rings, while one large crystal gives spots?
3. What is the ratio of the diameters of the (200) and (111) rings of gold?
:::
