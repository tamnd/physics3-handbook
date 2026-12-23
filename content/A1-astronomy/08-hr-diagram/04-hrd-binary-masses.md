---
title: Weighing stars
---

The mass of a star sets how much light it gives and how long it lives, yet its light does not show the mass. The colour gives the temperature, and the parallax and the magnitude give the luminosity. Mass shows only through gravity, when one body pulls another around an orbit. So we weigh stars in pairs. We weigh three kinds of pair: those we see as two points, those we split only with a spectrograph, and those that hide each other.

## Two stars and their centre of mass

A **binary star** is a pair of stars held together by gravity, each on an orbit around their common centre of mass. The two stars obey the laws that M1 found for the Earth and the Moon. Each moves on an ellipse around the centre of mass, or barycentre, which lies on the line between them (M1, @sec:barycentre). By @eq:two-body-positions the distances of the two stars from the barycentre stay in the inverse ratio of their masses. So the heavier star moves on the smaller ellipse:
$$ \frac{a_1}{a_2} = \frac{m_2}{m_1} , $$ {#eq:hrd-orbit-ratio}
where $a_1$ and $a_2$ are the semi-major axes of the two ellipses. The orbit of one star around the other is again an ellipse, with the semi-major axis $a = a_1 + a_2$. By @eq:two-body-relative it obeys the third law with the total mass $m_1 + m_2$, @eq:kepler-third-law.

Astronomers write the period of a binary as $P$, and we follow them. In @ex:binary-masses, M1 measures $a$ in astronomical units and the period in years. For the Earth both numbers are 1, so $4\pi^2/(GM_\odot)$ is 1 in these units, and the third law becomes
$$ \frac{m_1 + m_2}{M_\odot} = \frac{(a/\qty{1}{au})^3}{(P/\qty{1}{yr})^2} . $$ {#eq:hrd-third-law}
The size and the period of the relative orbit give the sum of the masses. The sizes of the two orbits around the barycentre, by @eq:hrd-orbit-ratio, split the sum into the two masses.

## Sirius and its companion

In a *visual binary* a telescope shows the two stars apart, and their orbit can be traced over the years. The best known is Sirius, the brightest star of the night sky. In 1844 Friedrich Wilhelm Bessel found that Sirius does not cross the sky at a steady rate. Its path wobbles, as if an unseen companion pulled it. In 1862 the telescope makers Alvan Graham Clark and his father saw the companion for the first time [@bond2017]. It is Sirius B, the white dwarf of @ex:hrd-sirius-b-radius.

@fig:hrd-sirius-orbit draws the orbit of Sirius B around Sirius A, as Bond and his colleagues fit it to the measures of 150 years [@bond2017]. The plane of the orbit is tilted to the sky, so we see a squashed ellipse. How can we tell it from an orbit that is truly that narrow? A tilted ellipse still looks like an ellipse, but Sirius A no longer sits at its focus. The offset fixes the tilt, and from it follows the true orbit, with $P = \qty{50.1284}{yr}$, a semi-major axis of $\qty{7.4957}{″}$ and the eccentricity 0.591.

::: figure fig:hrd-sirius-orbit {fig=a1-08-sirius-orbit width=0.8}
The orbit of Sirius B around Sirius A on the sky, from the elements of Bond and others [@bond2017]. North is up and east to the left, and the bar shows 5 arcseconds. The dots mark Sirius B in the years given. It was nearest to Sirius A in space in 1994 and farthest in 2019, and it was first seen in 1862. The tilt of the orbit shifts the nearest and farthest points on the sky to 1993 and 2023.
:::

The motions of both stars around the barycentre were also measured, against the far stars of the field. Sirius A moves on an ellipse with a semi-major axis of $\qty{2.4761}{″}$, and Sirius B on one of $\qty{7.4957}{″} - \qty{2.4761}{″} = \qty{5.0196}{″}$ [@bond2017]. @fig:hrd-barycentre draws the two ellipses. At every moment the two stars lie on opposite sides of the barycentre, on one line through it.

::: figure fig:hrd-barycentre {fig=a1-08-barycentre width=0.8}
Sirius A and Sirius B on their orbits around their centre of mass, the cross, with the elements of Bond and others [@bond2017]. Each line joins the places of the two stars at one date and passes through the centre of mass. Sirius A moves on the smaller ellipse because it is the heavier star.
:::

::: example ex:hrd-sirius-mass (The mass of Sirius)
The relative orbit of Sirius B has the semi-major axis $\qty{7.4957}{″}$ and the period $P = \qty{50.1284}{yr}$. The parallax of Sirius is $\varpi = \qty{0.3789}{″} \pm \qty{0.0014}{″}$, and Sirius A moves on an orbit of $\qty{2.4761}{″}$ around the barycentre [@bond2017]. Find the mass of each star.

At the distance $1/\varpi$ in parsecs, an angle of $\qty{1}{″}$ spans $1/\varpi$ astronomical units, by the definition of the parsec. So
$$ a = \frac{\qty{7.4957}{″}}{\qty{0.3789}{″}} \times \qty{1}{au} = \qty{19.783}{au} . $$
By @eq:hrd-third-law,
$$ \frac{m_\mathrm{A} + m_\mathrm{B}}{M_\odot} = \frac{19.783^3}{50.1284^2} = \frac{7742.2}{2512.9} = 3.081 . $$
By @eq:hrd-orbit-ratio, Sirius B carries the share $a_\mathrm{A}/a = 2.4761/7.4957 = 0.3303$ of the total mass. So $m_\mathrm{B} = 0.3303 \times 3.081\,M_\odot = 1.018\,M_\odot$ and $m_\mathrm{A} = 2.063\,M_\odot$, as Bond and others find [@bond2017].

The parallax is known to 0.37 percent. The mass goes as $a^3$, so as $\varpi^{-3}$, and its error is 3 times larger: 1.1 percent, or $0.034\,M_\odot$ on the sum. The period adds almost nothing. A small white dwarf holds as much mass as the Sun.
:::

The rough numbers of @ex:binary-masses, $\qty{20}{au}$ and 50 years, describe the same pair [@fraknoi2022, Section 18.2]. Few binaries can be weighed in this way. The two stars must be far enough apart to be seen as two, so their period is long. Decades of measures are needed, and the distance must be known well, because the mass goes as its cube.

## Spectroscopic binaries

Most binaries are too far away, or their stars too close together, for a telescope to split them. Their spectra split them. In 1889 Edward Pickering studied the spectrum of Mizar A, in the handle of the Big Dipper. He found that its lines doubled and merged again with a steady period [@fraknoi2022, Section 18.2]. A **spectroscopic binary** is a binary seen as one point of light, whose spectral lines shift back and forth with the period of the orbit. Each shift is the Doppler effect of @eq:spc-radial-velocity.

::: derivation der:hrd-sb-mass (Masses from two velocity curves)
Take circular orbits. Let the plane of the orbit make the inclination $i$ with the plane of the sky, with $i = \qty{90}{°}$ when we see the orbit edge on. Star 1 moves on a circle of radius $a_1$ at the speed $2\pi a_1/P$. Only the part of its velocity along the line of sight shifts its lines. That part swings between $+K_1$ and $-K_1$ about the velocity of the barycentre, with
$$ K_1 = \frac{2 \pi a_1 \sin i}{P} , \qquad K_2 = \frac{2 \pi a_2 \sin i}{P} . $$
The half swings, or amplitudes, $K_1$ and $K_2$ are read from the two curves. Their ratio gives the ratio of the masses by @eq:hrd-orbit-ratio, with $\sin i$ and $P$ cancelling:
$$ \frac{m_1}{m_2} = \frac{K_2}{K_1} . $$ {#eq:hrd-mass-ratio}
Their sum gives $a \sin i = a_1 \sin i + a_2 \sin i = (K_1 + K_2) P/(2\pi)$. Put $a$ into @eq:kepler-third-law, $m_1 + m_2 = 4\pi^2 a^3/(G P^2)$, and multiply both sides by $\sin^3 i$:
$$ (m_1 + m_2) \sin^3 i = \frac{P\,(K_1 + K_2)^3}{2 \pi G} . $$ {#eq:hrd-sb-mass}
:::

@fig:hrd-velocity-curves shows the velocity curves of a binary with circular orbits and the spectrum at four moments. When one star comes towards us, the other moves away, so the curves swing in opposite senses. Each line splits in two at the largest speeds, and the two halves merge when both stars cross the line of sight. The star with the smaller swing is the heavier one, as @eq:hrd-mass-ratio says. Chapter 5 weighed such a pair in @exr:spc-binary.

::: figure fig:hrd-velocity-curves {fig=a1-08-velocity-curves width=1 interactive=hrd-binary}
A spectroscopic binary with circular orbits seen edge on, with the numbers of @ex:hrd-sb-masses. Top: the radial velocities of star 1 (solid) and star 2 (dashed) against the time, over two periods. The velocity of the barycentre is taken as 0. Bottom: the line H$\alpha$ in the light of the pair at the four moments a, b, c and d. At a and c the line splits in two. At b and d the stars move across the line of sight, and the two lines merge. In the moving figure, sliders set the mass ratio and the inclination, and the orbits, the velocity curves and the light curve follow.
:::

The shifts give only $\sin i$ times the speeds, so @eq:hrd-sb-mass gives the masses times $\sin^3 i$. These are lower limits: an orbit seen at $i = \qty{30}{°}$ hides seven eighths of the mass. The ratio of @eq:hrd-mass-ratio needs no inclination. How, then, do we get the masses themselves? We need $i$, and an eclipse gives it.

::: example ex:hrd-sb-masses (A pair weighed by its lines)
A spectroscopic binary has the period $P = \qty{5.00}{d}$, and its velocity curves have the half swings $K_1 = \qty{81.0}{km/s}$ and $K_2 = \qty{108.0}{km/s}$. Its orbit is seen edge on, $i = \qty{90}{°}$. Find the masses of the two stars and the distance between them.

In SI units, $P = \qty{4.320e5}{s}$ and $K_1 + K_2 = \qty{1.890e5}{m/s}$. By @eq:hrd-sb-mass with $\sin i = 1$,
$$ m_1 + m_2 = \frac{\qty{4.320e5}{s} \times (\qty{1.890e5}{m/s})^3}{2\pi \times \const{G}} = \qty{6.955e30}{kg} . $$
With $M_\odot = \qty{1.989e30}{kg}$ this is $3.50\,M_\odot$. By @eq:hrd-mass-ratio, $m_1/m_2 = 108.0/81.0 = 1.333$, so star 1 takes $108.0/189.0$ of the sum: $m_1 = 2.00\,M_\odot$ and $m_2 = 1.50\,M_\odot$. The distance between the stars is
$$ a = \frac{(K_1 + K_2) P}{2\pi} = \frac{\qty{1.890e5}{m/s} \times \qty{4.320e5}{s}}{2\pi} = \qty{1.299e10}{m} , $$
or $18.7\,R_\odot$, about a fifth of the distance of Mercury from the Sun.
:::

## Eclipsing binaries

With the orbit seen nearly edge on, each star passes in front of the other once a period, and the light of the pair dips. An **eclipsing binary** is a binary whose stars pass in front of each other as seen from the Earth. Its light dims at regular times. The graph of the light against the time is its light curve. @fig:hrd-light-curve shows one, with the geometry at each dip.

::: figure fig:hrd-light-curve {fig=a1-08-light-curve width=1}
The light of the binary of @ex:hrd-sb-masses and @ex:hrd-eclipse-radii, with its orbit seen edge on and the darkening of the limbs neglected. (a) The light against the time over one period, as a fraction of the light outside the dips. Beside each dip, the two disks as we see them at its middle. In the deeper dip the cooler star passes in front of the hotter, and in the shallower one it passes behind. (b) The deeper dip on a larger scale of time, with the four contacts 1 to 4 and the disks at each of them.
:::

The two dips differ in depth. Why should one dip hide more light than the other? At the middle of each dip in @fig:hrd-light-curve, the smaller star hides an area of disk equal to its own. In the deeper dip that area is taken from the hotter star, and in the shallower one from the cooler star. A square metre of a hotter star sends out more light, by @eq:str-luminosity-radius, so the deeper dip hides the hotter star. The ratio of the depths gives the ratio of the temperatures of the two surfaces.

The times give the sizes. The eclipse begins at the first contact, when the edges of the two disks touch. At the second contact the small disk lies wholly in front of the large one, and at the third it begins to leave. At the fourth contact the eclipse ends. Take an orbit seen exactly edge on, so that the small disk crosses the middle of the large one. Over the short time of an eclipse the stars move along nearly straight lines, at the speed $v = K_1 + K_2$ of one star relative to the other. From the first to the fourth contact the small star moves across $2(R_\mathrm{L} + R_\mathrm{S})$, and from the second to the third across $2(R_\mathrm{L} - R_\mathrm{S})$. Here $R_\mathrm{L}$ and $R_\mathrm{S}$ are the radii of the larger and the smaller star. Add and subtract the two times:
$$ R_\mathrm{L} = \frac{v}{4} \left( t_{14} + t_{23} \right) , \qquad R_\mathrm{S} = \frac{v}{4} \left( t_{14} - t_{23} \right) , $$ {#eq:hrd-eclipse-radii}
with $t_{14}$ the time from the first to the fourth contact and $t_{23}$ from the second to the third.

::: example ex:hrd-eclipse-radii (Two radii from the durations of a dip)
The binary of @ex:hrd-sb-masses eclipses. Each dip lasts $t_{14} = \qty{6.54}{h}$ from the first to the fourth contact, and its flat bottom lasts $t_{23} = \qty{0.82}{h}$. Find the radii of the two stars.

The stars move relative to each other at $v = \qty{81.0}{km/s} + \qty{108.0}{km/s} = \qty{189.0}{km/s}$. The two times add to $\qty{7.36}{h} = \qty{26500}{s}$ and differ by $\qty{5.72}{h} = \qty{20590}{s}$. By @eq:hrd-eclipse-radii,
$$ R_\mathrm{L} = \frac{\qty{1.890e5}{m/s} \times \qty{26500}{s}}{4} = \qty{1.252e9}{m} , \qquad R_\mathrm{S} = \frac{\qty{1.890e5}{m/s} \times \qty{20590}{s}}{4} = \qty{9.73e8}{m} . $$
With $R_\odot = \const{R_sun}$, the radii are $1.80\,R_\odot$ and $1.40\,R_\odot$. The velocity curves tell which star is in front at each dip, and here the star of $2.00\,M_\odot$ is the larger one.
:::

An eclipse also fixes the inclination. The stars of @ex:hrd-eclipse-radii are $18.7\,R_\odot$ apart, and their radii add up to $3.2\,R_\odot$. They can hide each other only if the orbit is tilted from edge on by less than the angle whose sine is $3.2/18.7$, about $\qty{10}{°}$. So $i$ lies above $\qty{80}{°}$, and $\sin^3 i$ above 0.95. The shape of the dips fixes $i$ more closely, and the masses of @eq:hrd-sb-mass become masses, not lower limits.

## The masses and radii of the stars

A binary that eclipses and shows the lines of both stars gives everything at once. The velocity curves give $K_1$, $K_2$ and $P$, and the light curve gives $i$ and the durations of the dips. Out come the two masses and the two radii in kilograms and metres. With the temperatures from the spectra, $L = 4\pi R^2 \sigma T_\mathrm{eff}^4$ then gives the luminosities, with no need for the distance.

Torres, Andersen and Giménez gathered the binaries of this kind whose masses and radii are known to 3 percent or better [@torres2010]. They chose detached pairs, whose stars lie far apart compared with their radii and do not pass matter to each other. Each star of such a pair lives as a single star would. The list holds 95 binaries and 190 stars, from $0.21\,M_\odot$ to $27\,M_\odot$, the data set `eclipsing-binaries`. The median error is 1.0 percent in the mass and 1.1 percent in the radius.

@fig:hrd-mass-radius shows the result. Most of the stars lie in a narrow band, and the Sun lies in it. A fit of a straight line through the logarithms gives $R \propto M^{0.67}$ for these stars of the main sequence. Their radii run from $0.24\,R_\odot$ for the lightest star, CM Draconis B, to $8.1\,R_\odot$ for the heaviest, V3903 Sagittarii A. The few stars above the band are much larger than others of the same mass. The two giants of OGLE 051019 have about $3\,M_\odot$ and 20 to $26\,R_\odot$. These stars are leaving the main sequence, and Chapter 9 follows them. The next section turns from the radius to the luminosity of the same stars.

::: figure fig:hrd-mass-radius {fig=a1-08-mass-radius width=0.8}
Radius against mass, both on log scales, for the 190 stars of detached eclipsing binaries of Torres and others [@torres2010]. Each star has its error bars, which are smaller than the dots for most stars. Filled dots: stars of the main sequence. Hollow circles: the giants and the stars that are still contracting towards the main sequence. The cross is the Sun.
:::

::: check chk:hrd-binary-masses
1. Two stars of a binary move on ellipses around their barycentre, one 3 times as large as the other. What is the ratio of their masses? Which star is heavier?
2. A visual binary has $a = \qty{4}{au}$ and $P = \qty{4}{yr}$. Find the total mass in solar masses.
3. The velocity curves of a binary have $K_1 = \qty{30}{km/s}$ and $K_2 = \qty{60}{km/s}$. Which star is heavier, and by what factor? Why does the answer not depend on $i$?
4. In an eclipsing binary, the deeper dip occurs when star X is hidden. Which star is hotter?
:::
