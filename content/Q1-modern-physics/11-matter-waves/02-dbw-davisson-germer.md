---
title: Davisson and Germer
---

De Broglie's thesis gave a number that could be tested: an electron of $\qty{54}{eV}$ should have a wavelength of $\qty{0.167}{nm}$. A crystal has rows of atoms with spacings of that size, so it should diffract such electrons as a grating diffracts light. In 1925 Walter Elsasser pointed out that old curves of electrons scattered from metals might already show the effect [@elsasser1925]. The test came by accident, in a laboratory of the Bell Telephone company in New York.

## An accident with a nickel target

Clinton Davisson and Charles Kunsman had reported in 1921 how electrons bounce off a target of ordinary nickel, made of many small crystals. In April 1925 a bottle of liquid air exploded while the target was hot. Air rushed into the tube and oxidized the nickel. To clean it they heated the target for a long time in hydrogen and in vacuum [@davisson1927b]. When they measured again, the electrons came back in a new way, with sharp lobes in a few directions.

The heating had turned the middle of the target into a few large crystals. Davisson did not see at first what the lobes meant. In the summer of 1926 he went to a meeting in Oxford. There he heard Max Born show his older curves as signs of de Broglie's waves [@gehrenbeck1978]. Back in New York, Davisson and Lester Germer cut a single crystal of nickel and searched for the waves on purpose.

## The apparatus

The apparatus of 1927 sits in a glass bulb under a high vacuum, @fig:dbw-dg-apparatus [@davisson1927b]. An electron gun with a hot tungsten ribbon sends a narrow beam, about $\qty{1}{mm}$ wide, onto the target at normal incidence. The voltage $V$ between the ribbon and the gun sets the energy $eV$ of the electrons. The target is a block of nickel, 8 by 5 by $\qty{3}{mm}$, cut from a single crystal. Its face is parallel to one set of planes of atoms.

::: figure fig:dbw-dg-apparatus {fig=q1-11-dg-apparatus width=0.9 alt="A schematic, not to scale. An electron gun at the top sends a vertical beam down onto a block labelled nickel crystal. A collector box sits on a dashed arc around the spot where the beam hits, at the angle theta from the incoming beam. A curved double arrow along the arc shows that the collector turns, and a curved arrow around the beam above the crystal shows that the crystal turns about the beam. A wire from the collector goes to a circle labelled G, the galvanometer."}
The apparatus of Davisson and Germer, redrawn and not to scale [@davisson1927b]. The gun sends electrons of energy $eV$ straight down onto the crystal. The collector turns on an arc to the angle $\theta$ from the incoming beam, and the crystal turns about the beam.
:::

The collector is a small double box with an opening $\qty{1}{mm}$ across, $\qty{11}{mm}$ from the spot where the beam hits. It turns on an arc. The angle $\theta$ between the incoming beam and the direction to the collector runs from 20 to 90 degrees. The crystal turns about the beam, which changes the azimuth. A retarding voltage between the inner and the outer box keeps out the electrons that have lost energy in the crystal. So the galvanometer measures only the electrons that bounce off with their full energy.

::: experiment xp:dbw-davisson-germer (Davisson and Germer, 1927)
Davisson and Germer measured the current into the collector against the angle $\theta$, at many voltages and in several azimuths [@davisson1927; @davisson1927b]. In one azimuth a lobe grew out of the smooth curve near $\qty{40}{V}$. It was strongest at $\qty{54}{V}$ and $\theta = 50^\circ$, and it was still plain at $\qty{64}{V}$. In other azimuths and at other voltages they found many more beams. Some of them graze the surface, and their angle moves with the voltage as a grating rule predicts.
:::

They drew the current as a polar plot: the distance from the centre to the curve gives the current in that direction. @fig:dbw-dg-polar shows the shape of their plots in the azimuth of the peak. It is a model drawn from the numbers of the paper, not their measured curves.

::: figure fig:dbw-dg-polar {fig=q1-11-dg-polar width=1 alt="Five small polar plots in a row, labelled 44, 48, 54, 60 and 64 eV. In each, an arrow for the incoming beam comes straight down to the centre, and a curve shows the scattered current against the angle from the beam, from 20 to 90 degrees, on the right of the beam. At 44 eV the curve is smooth with a small bump near 59 degrees. The bump grows into a clear lobe at 54 eV near 51 degrees, and shrinks again at 60 and 64 eV while it moves to smaller angles, near 45 degrees at 64 eV. A thin grey quarter circle in each plot marks one fixed current."}
A model of the polar plots of Davisson and Germer in the azimuth of the peak. A smooth background is added to a lobe of width $25^\circ$ at the angle of the grating rule, strongest at $\qty{54}{eV}$. The model uses the numbers of the paper [@davisson1927b]; the lobe moves to smaller angles as the energy grows.
:::

## The rows of the surface

Look down onto the face of the crystal. The atoms of nickel form a pattern of triangles, and in each azimuth they line up in rows, @fig:dbw-nickel-rows. In the azimuth of the peak the rows are $d = \qty{0.215}{nm}$ apart, from the spacing of the atoms, $\qty{0.248}{nm}$, times $\sqrt{3}/2$. Each atom scatters a small wave, and the waves from one row add in phase along the row.

::: figure fig:dbw-nickel-rows {fig=q1-11-nickel-rows width=1 alt="Two panels. Panel a: a top view of a triangular pattern of circles, the atoms of the nickel surface, with parallel horizontal lines through the rows of atoms. A dimension line between two neighbouring atoms in a row is marked 0.248 nm, and one between two rows is marked d equals 0.215 nm. Panel b: a side view of four dots spaced d apart along a horizontal line, with vertical arrows coming down onto them from above and parallel rays leaving upwards at the angle theta from the vertical. A short thick segment on the ray from the left dot, ending in a right angle with a line from the next dot, is marked d sine theta."}
(a) The face of the nickel crystal seen from above: the atoms sit on triangles $\qty{0.248}{nm}$ apart. In the azimuth of the peak they form rows $d = \qty{0.215}{nm}$ apart. (b) Waves scattered back from neighbouring rows at the angle $\theta$ differ in path by $d\sin\theta$.
:::

The incoming wave hits all rows in step, since it comes in along the normal. Waves that leave two neighbouring rows at the angle $\theta$ differ in path by $d\sin\theta$. They add when this is a whole number of wavelengths. This is the rule of a reflection grating at normal incidence (@eq:itf-far-angles).

::: theorem thm:dbw-surface-grating (The grating rule of the surface rows) {lean="none: the path difference of two rows is a target of the Lean list of Q1 that is not written yet"}
A wave of wavelength $\lambda$ falls along the normal onto parallel rows of scatterers, $d$ apart, and is observed far away. The waves scattered at the angle $\theta$ from the normal add in phase when
$$
d\sin\theta = n\lambda, \qquad n = 1, 2, 3, \dots
$$ {#eq:dbw-grating}
:::

::: example ex:dbw-dg-angle (The angle of the peak)
Electrons of $\qty{54}{eV}$ fall on rows $\qty{0.215}{nm}$ apart. Where should the first-order beam go?

The wavelength from @ex:dbw-electron-54 is $\lambda = \qty{0.16689}{nm}$. With $n = 1$, @eq:dbw-grating gives
$$
\sin\theta = \frac{\lambda}{d} = \frac{\qty{0.16689}{nm}}{\qty{0.215}{nm}} = 0.7762, \qquad \theta = 50.9^\circ.
$$
Davisson and Germer measured $50^\circ$. A classical particle has no wavelength and no reason to prefer this angle. The voltage that puts the beam at exactly $50^\circ$ is $\qty{55.5}{V}$, 3 percent above the one they used.
:::

So the electrons behave as waves with the wavelength $h/p$. The splitting of an electron beam into beams at set angles by a crystal is **electron diffraction**, and the measurement of 1927 is the **Davisson-Germer experiment**. It is the evidence that de Broglie's proposal needed.

::: law law:dbw-de-broglie (De Broglie's relation for electrons) {evidence=xp:dbw-davisson-germer lean="none: an empirical law tested by measurement; Chapter 12 builds the waves of a free particle from it"}
A beam of electrons of momentum $p$ is diffracted as a wave of wavelength $\lambda = h/p$, @eq:dbw-de-broglie.
:::

## A data lab: the grating beams

The rule can be tested over a range of voltages. Put @eq:dbw-electron-wavelength into @eq:dbw-grating with $n = 1$:
$$
\sqrt{V}\,\sin\theta = \frac{\qty{1.2264}{nm}}{d} \sqrt{\qty{1}{V}}.
$$ {#eq:dbw-sqrtv-sin}
The product on the left should not change when the voltage changes. Davisson and Germer measured beams close to the surface whose angle moved with the voltage in this way. @tbl:dbw-grating-beams gives them, as printed in their Table II. The data set `davisson-germer1927` holds them.

| Azimuth | $\theta$ (°) | 85 | 80 | 75 | 70 | 65 | 60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {100} | $V$ (V) | 32.0 | 33.0 | 35.0 | 36.0 | 38.5 | 42.5 |
| {111} | $V$ (V) | 32.5 | 34.0 | 35.0 | 36.5 | 35.0 | |
| {110} | $V$ (V) | 97.5 | 100.0 | 103.5 | 108.0 | 112.5 | |

: The voltage at which a grating beam appeared at the angle $\theta$, in three azimuths of the nickel crystal. From Table II of Davisson and Germer (1927). The {100} and {111} azimuths have rows $\qty{0.215}{nm}$ apart, and the {110} azimuth has rows $\qty{0.124}{nm}$ apart. {#tbl:dbw-grating-beams}

*Analysis.* For the six beams of the {100} azimuth, $\sqrt{V}\sin\theta$ runs from 5.62 to 5.71. Its mean is $5.652\ \mathrm{V^{1/2}}$ with a standard deviation of 0.032, so the standard error of the mean is 0.013. Then @eq:dbw-sqrtv-sin gives $d = \qty{1.2264}{nm}/5.652 = (0.2170 \pm 0.0005)\ \mathrm{nm}$. The spacing of the rows from X-rays is $\qty{0.215}{nm}$, 1 percent smaller. @fig:dbw-dg-grating-data plots $\sin\theta$ against $1/\sqrt{V}$: the points of each azimuth lie on a line through the origin.

::: figure fig:dbw-dg-grating-data {fig=q1-11-dg-grating-data width=1 alt="A graph of sine theta, from 0.80 to 1.05, against 1 over the square root of V, from 0.09 to 0.19. Two groups of points: eleven near 1 over root V of 0.15 to 0.18, from the azimuths 100 and 111, and five near 0.094 to 0.101, from the azimuth 110. Each group has a straight line through the origin, labelled d equals 0.215 nm and d equals 0.124 nm, with slopes 5.70 and 9.89. Most points lie a little below their line; one open circle at 0.169 lies further below."}
The grating beams of @tbl:dbw-grating-beams: $\sin\theta$ against $1/\sqrt{V}$. The lines are @eq:dbw-sqrtv-sin with the spacings from X-rays, $\qty{0.215}{nm}$ (slope 5.70) and $\qty{0.124}{nm}$ (slope 9.89). The measured points lie about 1 percent below both lines, except the {111} point at $65^\circ$, which lies 6 percent below (@exr:dbw-outlier).
:::

The {110} azimuth gives a mean of $9.778$ against 9.89 from @eq:dbw-sqrtv-sin, also 1 percent low. An error that is the same in both azimuths points to the voltage, not to the crystal. A scale error of 2 percent in the voltage, or an error of a degree or two in the angle near grazing, would explain it. A fixed contact voltage between the ribbon and the nickel would not. It would shift the beams near $\qty{35}{V}$ three times more than those near $\qty{100}{V}$. The fifth {111} point, at $\theta = 65^\circ$, lies 6 percent below the other four, far outside their scatter.

## Waves inside the crystal

The grating rule fixes the angle of a beam but not its strength. A row on the surface sends some wave in every direction that obeys @eq:dbw-grating, at any voltage. Yet the beam at $50^\circ$ is strong only from about 40 to $\qty{64}{V}$. The reason is that the electrons go into the crystal and are scattered by many layers of atoms. The beam is strong only when the waves from all layers add too, which is the Bragg condition of a set of planes (@thm:xry-bragg).

In nickel the planes that make the $\qty{54}{V}$ beam are tilted $22^\circ$ to the face and lie $\qty{0.0805}{nm}$ apart. At normal incidence the glancing angle on them is $68^\circ$, so Bragg's law needs $\lambda = 2(\qty{0.0805}{nm})\sin68^\circ = \qty{0.149}{nm}$. That is shorter than $\qty{0.167}{nm}$. Inside the metal the electron is pulled by the positive ions, and it has more kinetic energy than outside. Its wavelength inside is $h/\sqrt{2m_\mathrm{e}e(V + V_0)}$, where $eV_0$ is the gain at the surface.

::: example ex:dbw-inner-potential (The energy gained at the surface)
What $V_0$ makes the wavelength inside equal $\qty{0.1492}{nm}$ when $V = \qty{54}{V}$?

By @eq:dbw-electron-wavelength the energy inside is $(\qty{1.2264}{nm}/\qty{0.1492}{nm})^2 \times \qty{1}{V} = \qty{67.6}{V}$. So $V_0 = \qty{67.6}{V} - \qty{54}{V} = \qty{13.6}{V}$. The ratio of the wavelengths outside and inside is $\sqrt{67.6/54} = 1.12$, a refractive index above 1, as for light that enters glass.
:::

The wave bends at the surface as light bends when it enters water, @fig:dbw-dg-refraction. The component of the wave vector along the surface does not change, and that is why the angle outside still obeys @eq:dbw-grating. Hans Bethe explained the data in this way in 1928 [@bethe1928]. Davisson and Germer had already noticed that their strong beams came at lower voltages than the X-ray spacings predict. Carl Eckart had suggested a refractive index [@davisson1927b].

::: figure fig:dbw-dg-refraction {fig=q1-11-dg-refraction width=0.9 alt="A horizontal line marks the face of the crystal, with vacuum above and nickel below. Below the line, a set of parallel lines tilted 22 degrees marks atomic planes. A vertical arrow comes down into the crystal and turns at the planes into a ray at 44 degrees from the normal. At the face this ray bends away from the dashed normal and leaves at 51 degrees from it. Short crests cross the ray inside, labelled lambda in, and the ray outside, labelled lambda out; they are closer together inside."}
The 54 V beam inside and outside the nickel. Inside, the wave has the shorter wavelength $\qty{0.149}{nm}$ and is reflected by planes tilted $22^\circ$ to the face (Bragg's law). At the surface it bends away from the normal, from $44^\circ$ inside to $51^\circ$ outside, and keeps its component along the surface.
:::

::: check chk:dbw-davisson-germer
1. Why did Davisson and Germer keep out the electrons that had lost energy in the crystal?
2. At what angle should the $\qty{54}{V}$ beam appear in second order, $n = 2$, for rows $\qty{0.215}{nm}$ apart?
3. A grating beam is seen at $\theta = 60^\circ$ for rows $\qty{0.215}{nm}$ apart. At what voltage?
:::
