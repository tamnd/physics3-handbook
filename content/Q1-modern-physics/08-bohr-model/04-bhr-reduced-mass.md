---
title: The reduced mass and heavy hydrogen
---

Bohr's H-alpha came out 5 parts in $10^4$ short, and that share is close to $m_\mathrm{e}/m_\mathrm{p}$. The match is no accident. In Section 2 the proton stood still. But the electron pulls on the proton as hard as the proton pulls on the electron, so both move. The same small share settled a dispute about helium in 1913. In 1932 it revealed a second kind of hydrogen.

## Two bodies about their centre of mass

The electron and the nucleus circle their common centre of mass, @fig:bhr-two-body. M1 solves this problem of two bodies for gravity (@eq:two-body-relative). The Coulomb force falls off as $1/r^2$ too, so the result carries over. The separation $r$ moves like one body under the same force, with the reduced mass of M1 Chapter 7 (@eq:reduced-mass):
$$
\mu = \frac{m_\mathrm{e}M}{m_\mathrm{e} + M}.
$$ {#eq:bhr-reduced-mass}
Here $M$ is the mass of the nucleus. The electron circles at the distance $rM/(m_\mathrm{e} + M)$ from the centre of mass, and the nucleus at $rm_\mathrm{e}/(m_\mathrm{e} + M)$, on the other side.

::: figure fig:bhr-two-body {fig=q1-08-two-body width=1 alt="Two panels. Panel (a): a large circle and a tiny circle around a cross marked centre of mass. A small dot labelled e on the large circle and a larger dot labelled p on the tiny circle sit on opposite sides of the cross, joined by a dashed line labelled r. Panel (b): one circle around a cross, which a thin line joins to the words centre of mass below the circle. A dot labelled e and a dot labelled e plus sit on opposite ends of a diameter, joined by a dashed line labelled r."}
Two bodies held by the Coulomb force circle their common centre of mass (cross) with the same period. (a) Hydrogen: the proton circles at $1/1837$ of the separation $r$ from the centre; here its circle is drawn 100 times larger than to scale. (b) Positronium: the electron and the positron have equal masses, so they share one circle on opposite sides.
:::

Bohr's rule on the angular momentum now applies to the whole atom. Both bodies turn with the same angular speed $\omega$, so the angular momentum about the centre of mass is $\mu r^2\omega = \mu rv$, with $v = r\omega$ the relative speed. The kinetic energy is $\frac{1}{2}\mu v^2$, and the force law reads $\mu v^2/r = e^2/(4\pi\varepsilon_0r^2)$. So each step of Section 2 holds with $\mu$ in place of $m_\mathrm{e}$. The radii grow by the factor $m_\mathrm{e}/\mu = 1 + m_\mathrm{e}/M$, and every energy shrinks by its inverse. The constant of the lines of an atom with a nucleus of mass $M$ is
$$
R_M = \frac{\mu}{m_\mathrm{e}}R_\infty = \frac{R_\infty}{1 + m_\mathrm{e}/M}.
$$ {#eq:bhr-rm}
For hydrogen, $M = m_\mathrm{p}$ and $R_\mathrm{H} = \qty{1.0967758e7}{m^{-1}}$. The line H-alpha gave $\qty{1.096791e7}{m^{-1}}$ in Section 1. The two now differ by only 1.4 parts in $10^5$, where Bohr's first model was off by 5.3 parts in $10^4$.

::: example ex:bhr-ionization-mu (The ionization energy with the reduced mass)
How much energy frees the electron of hydrogen from its ground state? Compare the answer with the value of NIST.

By @eq:bhr-rm the energy is $hcR_\mathrm{H} = hcR_\infty/(1 + m_\mathrm{e}/m_\mathrm{p})$. With $hcR_\infty = \qty{13.605693}{eV}$ from @ex:bhr-rinf-value and $m_\mathrm{e}/m_\mathrm{p} = 5.446170 \times 10^{-4}$, it is $\qty{13.598287}{eV}$. NIST gives $\qty{13.598434599702}{eV}$ [@kramida2026]. The model is now $\qty{0.000147}{eV}$ low, 1.1 parts in $10^5$. With the proton at rest it was $\qty{0.00726}{eV}$ high, 49 times worse. Section 5 traces the rest to relativity and quantum electrodynamics.
:::

The share $m_\mathrm{e}/M$ runs over a wide range, @fig:bhr-rydberg-mass. For the heaviest nuclei it is near $10^{-6}$, and $R_M$ is nearly $R_\infty$. For a nucleus as light as the electron, the share is 1 and $R_M = R_\infty/2$.

::: figure fig:bhr-rydberg-mass {fig=q1-08-rydberg-mass width=1 interactive=reduced-mass alt="A plot on logarithmic axes. The horizontal axis is the mass of the nucleus over the electron mass, from 1 to one million. The vertical axis is the relative shift of a line from the value for a nucleus at rest, from ten to the minus 6 to 1. A straight line falls with slope minus 1. Dots on the line are labelled Ps at 1, Mu near 207, H near 1836, D near 3670 and T near 5497."}
How much longer each line of an atom with one electron is than for a nucleus at rest, against the mass $M$ of the nucleus. By @eq:bhr-rm the share is $(\lambda_M - \lambda_\infty)/\lambda_\infty = m_\mathrm{e}/M$. Ps is positronium, Mu is muonium (an electron bound to a positive muon), and H, D and T are the three isotopes of hydrogen. The moving version lets you set $M$ and shows the two bodies and the line H-alpha.
:::

## Heavy hydrogen

Since $R_M$ depends on the mass of the nucleus, two isotopes of one element have slightly different lines. The nucleus of one proton and one neutron (Chapter 6) has the mass $m_\mathrm{d} = 3670.48\,m_\mathrm{e}$ [@mohr2025]. The atom with this nucleus is **deuterium**, hydrogen of mass 2, with the symbol D. By @eq:bhr-rm its constant is $R_\mathrm{D} = \qty{1.0970743e7}{m^{-1}}$. A line of deuterium has the wavelength $\lambda_\mathrm{D} = \lambda_\mathrm{H}R_\mathrm{H}/R_\mathrm{D}$, so each line is shorter than its partner of hydrogen by the same share:
$$
\frac{\lambda_\mathrm{H} - \lambda_\mathrm{D}}{\lambda_\mathrm{H}} = 1 - \frac{R_\mathrm{H}}{R_\mathrm{D}} = 2.720 \times 10^{-4}.
$$ {#eq:bhr-isotope-shift}
This is close to $m_\mathrm{e}/m_\mathrm{p} - m_\mathrm{e}/m_\mathrm{d}$, because both shares are small.

::: example ex:bhr-dalpha (The shift of D-alpha)
H-alpha of hydrogen is at $\qty{656.279}{nm}$ in air. Where is D-alpha, and what resolving power separates the two lines?

By @eq:bhr-isotope-shift the shift is $\qty{656.279}{nm} \times 2.72025 \times 10^{-4} = \qty{0.17852}{nm}$, so D-alpha lies at $\qty{656.100}{nm}$. The refractive index of air is the same at the two wavelengths to one part in $10^9$. So the share holds in air as in vacuum. To separate the lines, a spectrograph needs the resolving power $\lambda/\Delta\lambda = 3676$. A good grating gives that. The hard part is the faintness of the line: in ordinary hydrogen only about one atom in several thousand is deuterium.
:::

## Urey's plates of 1932

In 1931 Raymond Birge and Donald Menzel compared the atomic weight of hydrogen from chemistry with the value from the mass spectrograph. They proposed an isotope of mass 2, one atom in 4500 [@kragh2011]. Harold Urey, George Murphy and Ferdinand Brickwedde looked for its lines [@urey1932]. A single atom of mass 2 among thousands gives a line too faint to see. So Brickwedde first raised the share of the heavy isotope. He let liquid hydrogen boil away and kept the gas of the last cubic centimetre. The first sample came from six litres boiled at atmospheric pressure, the second from four litres near the triple point.

The heavier molecules evaporate more slowly, so the residue is richer in them. Urey and Murphy ran the gas in a discharge tube and photographed its light with a grating of 21 feet in the second order. Their exposures were 4500 times longer than the lines of ordinary hydrogen needed. Faint lines appeared at the computed places beside H-beta, H-gamma and H-delta, even in ordinary hydrogen. In the second sample they were much stronger, and D-alpha appeared too. @fig:bhr-urey shows the shifts that they measured.

::: figure fig:bhr-urey {fig=q1-08-urey width=1 alt="A plot of the shift of the line of mass 2 relative to the hydrogen line, in units of ten to the minus 4, from 2.4 to 3.2, against the four lines H alpha, H beta, H gamma and H delta. A horizontal line at 2.720 is labelled reduced mass. Short bars near 2.73 mark the values that Urey calculated. Circles for ordinary hydrogen lie at 2.77 to 2.79. Squares for the first sample lie at 2.74, 2.58 and 2.69. Triangles for the second sample lie at 2.77, 2.71 and 2.71. Each measured mark has a short vertical bar."}
The shifts of the lines of mass 2 from the Balmer lines of hydrogen, measured by Urey, Brickwedde and Murphy in 1932 (data set `urey1932`). Each shift is divided by the wavelength of hydrogen in air from NIST. Each reading is good to about $\qty{0.002}{nm}$, shown as a bar. Short bars: the shifts that the authors calculated with the constants of 1931. Line: @eq:bhr-isotope-shift with the constants of today.
:::

The lines were not molecular lines, and they were not ghosts of the strong lines. Their strength relative to the ghosts changed from sample to sample [@urey1932]. Urey judged that ordinary hydrogen holds about one atom of mass 2 in 4000 or fewer, and the second sample about one in 800. Urey was awarded the Nobel Prize in Chemistry in 1934 for the discovery of heavy hydrogen.

::: lab lab:bhr-urey (Weighing the deuteron with a spectrograph) {kind=data data=urey1932}
*Goal.* Find the mass of the nucleus of the new isotope from the nine shifts that Urey, Brickwedde and Murphy measured.

*Data.* The table of the letter of 1932 (data set `urey1932`) holds four calculated shifts and nine observed mean shifts $\Delta\lambda$ for three samples. The unit is $\qty{0.1}{nm}$. Take the wavelengths $\lambda_\mathrm{H}$ of hydrogen in air from the data set `nist-h-lines`.

*Analysis.*

1. For each reading compute the share $\epsilon = \Delta\lambda/\lambda_\mathrm{H}$.
2. Solve @eq:bhr-rm for the unknown mass. With $R_M/R_\mathrm{H} = 1/(1 - \epsilon)$ you get $m_\mathrm{e}/M = (1 - \epsilon)(1 + m_\mathrm{e}/m_\mathrm{p}) - 1$.
3. Compute $M/m_\mathrm{p}$ for each reading. Then find the mean, the standard deviation and the standard error of the mean.

*Results.* The nine values of $M/m_\mathrm{p}$ are 2.035, 2.043, 2.053, 2.011, 1.900, 1.976, 2.039, 1.988 and 1.991. Their mean is 2.004, with the standard deviation 0.048 and the standard error 0.016. The nucleus has twice the mass of the proton. The modern ratio $m_\mathrm{d}/m_\mathrm{p} = 1.9990$ lies 0.3 standard errors from the mean. A nucleus of mass 3 would shift H-alpha by $\qty{0.238}{nm}$ instead of $\qty{0.179}{nm}$, far outside the data.

*Doubts.* One reading of $\qty{0.002}{nm}$ moves $M/m_\mathrm{p}$ by 0.023 for H-alpha and by 0.036 for H-delta. The spread of 0.048 is larger, so the stated reading error is optimistic. The three readings in ordinary hydrogen are all high, where the lines were faintest. The reading 1.119 for H-gamma in the first sample lies three reading errors below the others. It equals the calculated shift of H-delta, so it may be a misprint. Without it the mean is 2.017 with the standard error 0.010, 1.7 standard errors above the modern ratio.
:::

## The Pickering lines of ionized helium

An ion with one electron and a nucleus of charge $Ze$ follows the same rules. Section 6 shows that its constant becomes $Z^2R_M$. For helium with one electron left, He⁺, $Z = 2$, and the lines are $\tilde{\nu} = 4R_\mathrm{He}(1/n_f^2 - 1/n_i^2)$. The series that ends on $n_f = 4$ is then $R_\mathrm{He}(1/4 - 4/n_i^2)$. Every even $n_i = 2k$ gives $R_\mathrm{He}(1/4 - 1/k^2)$, almost a Balmer line. Every odd $n_i$ gives a line between two Balmer lines, @fig:bhr-pickering.

::: figure fig:bhr-pickering {fig=q1-08-pickering width=1 alt="Two rows of vertical lines on one wavelength axis from 400 nm to 700 nm in air. The upper row, labelled hydrogen, has lines at 656.3, 486.1, 434.1 and 410.2 nm. The lower row, labelled ionized helium, has lines at 656.0, 541.2, 485.9, 454.2, 433.9, 420.0 and 410.0 nm. Every second line of the lower row sits just left of a line of the upper row, and the others fall between them."}
The Balmer lines of hydrogen and the Pickering lines of He⁺ from $n_i = 6$ to 12 down to $n_f = 4$. The wavelengths in air come from @eq:bhr-rm with $Z^2 = 4$. The lines with even $n_i$ lie 4 parts in $10^4$ short of a Balmer line, about $\qty{0.27}{nm}$ for H-alpha. The line with $n_i = 5$ lies in the infrared, at $\qty{1012.4}{nm}$.
:::

Edward Pickering had found the odd lines in the light of a hot star in 1896, and Alfred Fowler made them in the laboratory. Most spectroscopists took them for lines of hydrogen. Bohr's model gave them to helium. Fowler then objected that the lines did not fit 4 times the constant of hydrogen [@fowler1913]. Bohr replied with the reduced mass [@bohr1913b]. The nucleus of helium is about four times heavier than the proton, so $4R_\mathrm{He}/R_\mathrm{H} = 4.00163$. This small factor matched the lines that Fowler had measured.

::: example ex:bhr-heplus (The line n = 3 to 2 of He⁺)
Compute the wavelength of the jump from $n = 3$ to $n = 2$ in He⁺. The mass of the nucleus of helium is $m_\alpha = 7294.30\,m_\mathrm{e}$ [@mohr2025].

By @eq:bhr-rm, $R_\mathrm{He} = R_\infty/(1 + m_\mathrm{e}/m_\alpha) = \qty{1.0972227e7}{m^{-1}}$. The wave number is $4R_\mathrm{He}(1/4 - 1/9) = \qty{6.095682e6}{m^{-1}}$, so $\lambda = \qty{164.0506}{nm}$, in vacuum. The line lies in the ultraviolet, close to a quarter of the wavelength of H-alpha, since $Z^2 = 4$.
:::

## Positronium

The lightest possible nucleus is a positron, the antiparticle of the electron (@sec:xry-pair-production). An electron and a positron can bind into an atom, positronium, with $M = m_\mathrm{e}$ and $\mu = m_\mathrm{e}/2$. Its constant is $R_\infty/2$, so its ground state lies at $\qty{-6.803}{eV}$ and its line from $n = 2$ to 1 at $\qty{243.005}{nm}$. Martin Deutsch found positronium in 1951 by stopping positrons in a gas [@deutsch1951]. It lives less than a microsecond before the two particles annihilate into gamma rays.

::: check chk:bhr-reduced-mass
1. Show that the angular momentum of the electron and the proton about their centre of mass is $\mu rv$.
2. Tritium has a nucleus of mass $5496.92\,m_\mathrm{e}$. Is its H-alpha line shorter or longer than that of deuterium, and by about how much?
3. Why are the lines of He⁺ with even $n_i$ not exactly on top of the Balmer lines?
:::
