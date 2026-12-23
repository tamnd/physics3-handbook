---
title: Atoms that should not exist
---

Put hydrogen in a glass tube at low pressure and pass a current through it. The gas glows pink, and a spectrometer spreads the glow into a few sharp lines of colour with dark gaps between them. A hot solid gives a continuous band of colours; a hot thin gas of atoms gives lines, and each element gives its own set. This section shows that the lines follow simple number rules, and that classical physics cannot explain them. Worse, classical physics predicts that an atom with electrons in motion cannot last for even a nanosecond.

## Line spectra

By 1860 Gustav Kirchhoff and Robert Bunsen had shown that each element in a flame or a discharge sends out its own set of wavelengths. They then used the lines to find two new elements, caesium and rubidium. In @fig:cri-spectra you see the lines of hydrogen and of mercury in the visible range, from the NIST Atomic Spectra Database [@kramida2026].

::: figure fig:cri-spectra {fig=q1-01-spectra width=1 alt="Two horizontal strips of line spectra against the wavelength from 380 nm to 700 nm. The upper strip, hydrogen, has lines at 656, 486, 434 and 410 nm and more lines crowding together towards 380 nm. The lower strip, mercury, has lines at 405, 408, 436, 546, 577 and 579 nm and a few weaker lines. The height of each line shows its relative intensity on a log scale."}
The visible lines of hydrogen (upper) and mercury (lower), with wavelengths in air from the NIST Atomic Spectra Database [@kramida2026]. The height of a line shows its relative intensity on a log scale; the database gives intensities only as a rough guide. The lines of hydrogen crowd together towards the violet.
:::

::: experiment xp:cri-hydrogen-lines (The lines of hydrogen)
The NIST Atomic Spectra Database lists the measured wavelengths of the lines of the hydrogen atom from many sources [@kramida2026]. In air, the four bright visible lines are at $\qty{656.279}{nm}$, $\qty{486.135}{nm}$, $\qty{434.0472}{nm}$ and $\qty{410.1734}{nm}$, with uncertainties from $\qty{0.0006}{nm}$ to $\qty{0.005}{nm}$. The file `data/Q1/nist-h-lines/extract/h-lines.csv` lists 35 lines of this series in air. It also lists the series in the ultraviolet and in the infrared, in vacuum and in air.
:::

In 1885 Johann Balmer, a teacher at a school for girls in Basel, found a rule for the four visible lines of hydrogen [@balmer1885]. With a whole number $n$,

$$
\lambda = B\,\frac{n^2}{n^2 - 4}, \qquad n = 3, 4, 5, \ldots,
$$ {#eq:cri-balmer}

where $B$ is a constant. Balmer took $B = \qty{364.56}{nm}$ from the measurements of Ångström. The lines with $n = 3, 4, 5, 6$ are the four visible lines. As $n$ grows, the lines crowd towards the limit $\lambda = B$, as @fig:cri-balmer shows.

::: example ex:cri-balmer-n6 (Predict a line of hydrogen)
Find $B$ from the red line, $n = 3$, and predict the violet line, $n = 6$.

From @eq:cri-balmer with $n = 3$, $656.279\ \mathrm{nm} = B \times 9/5$, so $B = \qty{364.599}{nm}$. For $n = 6$,

$$
\lambda = \qty{364.599}{nm} \times \frac{36}{32} = \qty{410.174}{nm}.
$$

The measured line is at $\qty{410.1734(6)}{nm}$. The rule found from one line predicts another to $\qty{0.001}{nm}$, one part in $400\,000$.
:::

::: figure fig:cri-balmer {fig=q1-01-balmer width=0.8 alt="A plot of the wavelength of the lines of hydrogen in air against the whole number n from 3 to 20. Dots from NIST fall from 656 nm at n equals 3 towards 365 nm. A curve, Balmer's formula with B from the line n equals 3, passes through every dot. A dashed horizontal line at 364.6 nm marks the limit of the series."}
The lines of the Balmer series of hydrogen in air (dots) [@kramida2026] and Balmer's formula, @eq:cri-balmer, with $B = \qty{364.599}{nm}$ from the line $n = 3$ (curve). The lines approach the limit $\lambda = B$ (dashed).
:::

Balmer's rule is not a theory: it says nothing about why the lines are where they are. Johannes Rydberg wrote it in a more general form in 1890. Other series of hydrogen, in the ultraviolet and the infrared, were found later to obey the same form. Chapter 8 derives it. For a classical theory the whole numbers are a puzzle. A vibrating string has harmonics at whole multiples of one frequency. But the frequencies of hydrogen follow $1/2^2 - 1/n^2$, and no system of springs or strings has that pattern.

## The electron in an atom

In 1897 J. J. Thomson showed that cathode rays are particles with a charge-to-mass ratio far larger than that of any ion (@sec:cri-new-rays). These electrons are part of every atom, and an atom is neutral, so it must also hold positive charge. In 1904 Thomson proposed a model of the atom [@thomson1904]. The positive charge is spread over a sphere the size of the atom, and the electrons sit inside it, @fig:cri-thomson. An electron moved from the centre feels a force back towards the centre, proportional to its distance. So it oscillates at one frequency and sends out light of that frequency.

::: figure fig:cri-thomson {fig=q1-01-thomson width=0.6 alt="A shaded circle, the sphere of positive charge, with six small dots for electrons inside it. One electron is drawn moved from its place, with a double arrow for its oscillation and wavy lines for the light it sends out."}
Thomson's model of the atom of 1904. The positive charge is spread over a sphere, and the electrons sit inside it. An electron moved from its place oscillates and sends out light. The model is a sketch, not to scale.
:::

Take a sphere of the size of a hydrogen atom, with the radius $a_0 = \const[3]{a_0}$. In it the electron oscillates at a wavelength of $\qty{46}{nm}$, in the far ultraviolet (@exr:cri-thomson-frequency). The model gives one line where hydrogen has series of lines, and it puts that line in the wrong place. Chapter 6 shows how the scattering of alpha particles ended the model in 1911: the positive charge of the atom is in a tiny nucleus. An electron must then move around the nucleus as a planet moves around the Sun. That makes the problem worse.

## The Larmor formula

Electromagnetism predicts that every accelerated charge sends out electromagnetic waves (@sec:emw-spectrum). In 1897 Joseph Larmor found how much power it sends out [@larmor1897].

::: theorem thm:cri-larmor (The Larmor formula) {lean="none: a result of Maxwell's equations that Q1 cites; a Lean proof needs the retarded fields, which Physlib does not have"}
Take a point charge $q$ that moves with a speed much less than $c$ and has the acceleration $a$. It sends out electromagnetic waves with the total power

$$
P = \frac{q^2a^2}{6\pi\varepsilon_0 c^3}.
$$ {#eq:cri-larmor}

Most of the power goes out at right angles to the acceleration. It is in proportion to $\sin^2\theta$, where $\theta$ is the angle from the direction of the acceleration.
:::

This is the **Larmor formula**. A full derivation needs the fields of a moving charge; Griffiths gives one [@griffiths2017], and @fig:cri-larmor shows the pattern of the power. The formula works. It gives the power of a radio antenna, where many electrons oscillate together. It also gives the X-rays that electrons send out when they stop in a metal (@sec:cri-new-rays). Its conditions are a point charge and a speed much less than $c$. An electron in a hydrogen atom has a speed less than $c/100$, so the formula applies.

::: figure fig:cri-larmor {fig=q1-01-larmor width=0.6 alt="A polar plot about a charge at the centre. An arrow up marks the acceleration a. The curve of the power against the angle is two round lobes to the left and to the right, the shape of sine squared theta, with zero power along the arrow and the most power at right angles to it."}
The power that an accelerated charge sends out per unit solid angle, against the angle $\theta$ from the acceleration $\boldsymbol{a}$. It is proportional to $\sin^2\theta$: none goes out along $\boldsymbol{a}$, and the most goes out at right angles to it.
:::

## The collapse of the classical atom

Take the electron in a hydrogen atom to move on a circle of radius $r$ around the proton. The electric force gives it the centripetal acceleration

$$
a = \frac{e^2}{4\pi\varepsilon_0 m_e r^2}.
$$ {#eq:cri-orbit-a}

By @eq:cri-larmor it sends out power, so it loses energy and moves to a smaller orbit. There its acceleration is larger, and it loses energy faster.

::: derivation der:cri-collapse (How long the classical atom lasts)
On a circle of radius $r$ the energy of the electron, kinetic plus potential, is $E = -e^2/(8\pi\varepsilon_0 r)$ (E1, and Chapter 8). Then $\mathrm{d}E/\mathrm{d}t = (e^2/8\pi\varepsilon_0 r^2)\,\mathrm{d}r/\mathrm{d}t$. Suppose that the orbit shrinks slowly, so that in each turn it stays nearly a circle. Then this rate is $-P$, with $P$ from @eq:cri-larmor and $a$ from @eq:cri-orbit-a:

$$
\frac{e^2}{8\pi\varepsilon_0 r^2}\frac{\mathrm{d}r}{\mathrm{d}t} = -\frac{e^2}{6\pi\varepsilon_0 c^3}\left(\frac{e^2}{4\pi\varepsilon_0 m_e r^2}\right)^2.
$$

Write $r_e = e^2/(4\pi\varepsilon_0 m_e c^2) = \qty{2.818e-15}{m}$, a length set by the charge and the mass of the electron. The equation becomes

$$
\frac{\mathrm{d}r}{\mathrm{d}t} = -\frac{4 r_e^2 c}{3 r^2}, \qquad\text{so}\qquad r^2\,\mathrm{d}r = -\frac{4}{3}r_e^2 c\,\mathrm{d}t.
$$

Integrate from the radius $r_0$ at $t = 0$ to $r = 0$:

$$
t_\mathrm{collapse} = \frac{r_0^3}{4 r_e^2 c}.
$$ {#eq:cri-collapse}
:::

::: example ex:cri-collapse (The life of a classical hydrogen atom)
Find the time for the electron of a hydrogen atom to fall from $r_0 = \const[4]{a_0}$, the radius that Chapter 8 finds, into the proton.

From @eq:cri-collapse,

$$
t_\mathrm{collapse} = \frac{(\const[4]{a_0})^3}{4 \times (\qty{2.818e-15}{m})^2 \times \const{c}} = \qty{1.56e-11}{s}.
$$

On the first orbit the electron has the speed $\qty{2.19e6}{m/s}$, and it goes around $6.58 \times 10^{15}$ times a second. Each turn it loses only $3.3 \times 10^{-6}$ of its energy, so the condition of the derivation holds until the end. But after 16 picoseconds the atom is gone.
:::

This result is the **collapse of the classical atom**. @fig:cri-collapse shows the radius against the time. The orbit shrinks slowly at first and then falls in. As it shrinks, the frequency of the orbit grows, so the atom sends out a continuous sweep of frequencies, not lines. Classical physics fails twice: it cannot explain why atoms are stable, and it cannot explain why they send out sharp lines. Atoms are stable: the oldest rocks on the Earth are four thousand million years old, and their atoms have not collapsed. Chapter 8 shows how Niels Bohr in 1913 made a rule that keeps the electron in fixed orbits. Chapters 10 and 11 then replace the orbits with waves.

::: figure fig:cri-collapse {fig=q1-01-collapse width=1 interactive=classical-collapse alt="Two panels. Panel a: a spiral path of an electron around a proton at the centre, starting on a circle of radius a 0 and winding inwards to the centre; the turns are drawn far fewer than the real number. Panel b: the radius r over a 0 against the time from 0 to 16 picoseconds. The curve starts at 1, falls slowly, then drops steeply to 0 at 15.6 picoseconds."}
The collapse of a classical hydrogen atom. (a) The path of the electron, with far fewer turns than the real number, about $200\,000$; not to scale. (b) The radius against the time from @eq:cri-collapse: $r = r_0\,(1 - t/t_\mathrm{collapse})^{1/3}$, which reaches zero at $t_\mathrm{collapse} = \qty{15.6}{ps}$.
:::

::: check chk:cri-atoms
1. What is the wavelength of the line of the Balmer series with $n = 4$ if $B = \qty{364.6}{nm}$?
2. By what factor does the power of the Larmor formula change when the radius of a classical orbit halves?
3. Name two facts about atoms that the classical planetary model cannot explain.
:::
