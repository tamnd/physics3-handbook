---
title: Einstein's equation
---

So a wave cannot explain four of the five results. In March 1905 Albert Einstein, then an examiner at the patent office in Bern, sent a paper to the Annalen der Physik. Its title was "On a heuristic point of view about the creation and conversion of light" [@einstein1905a]. He proposed that light of the frequency $\nu$ carries its energy in quanta of the size $h\nu$, and that each quantum is absorbed whole. With this one idea he explained results 2 to 5 of @sec:pho-observations, and he also predicted a line that nobody had yet measured. This section gives his argument, his equation and the conditions under which it holds.

## Light quanta

The idea did not come from the electrons. It came from heat radiation. Planck had given the steps $h\nu$ to the oscillators in the walls of a cavity, not to the light (@sec:bbr-planck). Einstein looked at the light itself. He computed the entropy of black-body radiation in the range where Wien's law holds, $h\nu$ large against $k_\mathrm{B}T$ (@eq:bbr-wien-law). Let radiation of the total energy $E$, in a narrow band of frequencies near $\nu$, fill the volume $\mathcal{V}_0$. Einstein found that its entropy changes by

$$
S - S_0 = \frac{E}{h\nu}\,k_\mathrm{B}\ln\frac{\mathcal{V}}{\mathcal{V}_0}
$$ {#eq:pho-entropy}

when the same radiation is put in the smaller volume $\mathcal{V}$. He wrote the factor $h\nu$ as $R\beta\nu/N$, with the constants of Planck's law; it is the same number.

Compare an ideal gas of $n$ molecules in the volume $\mathcal{V}_0$. The probability that all $n$ of them are in the part $\mathcal{V}$ at one moment is $(\mathcal{V}/\mathcal{V}_0)^n$, because each molecule moves on its own. By Boltzmann's relation $S = k_\mathrm{B}\ln W$, the entropy changes by $nk_\mathrm{B}\ln(\mathcal{V}/\mathcal{V}_0)$. This has the form of @eq:pho-entropy with $n = E/(h\nu)$. So Einstein concluded that, for its entropy, radiation in the range of Wien's law behaves like a gas of independent quanta. There are $E/(h\nu)$ of them, each with the energy $h\nu$. Today we call a quantum of light a **photon**, and Section 5 tells the story of the name. Its energy is

$$
E = h\nu = \frac{hc}{\lambda}.
$$ {#eq:pho-photon-energy}

With $hc = \qty{1239.84}{eV.nm}$, a photon of the wavelength $\lambda$ in nanometres has the energy $1239.84/\lambda$ in electronvolts. Visible light, from $\qty{760}{nm}$ to $\qty{380}{nm}$, carries $\qty{1.63}{eV}$ to $\qty{3.26}{eV}$ per photon. The argument holds only where Wien's law holds. At low frequencies, where the Rayleigh-Jeans law holds, the radiation behaves like a wave. In 1909 Einstein showed that the full Planck law needs both pictures at once.

## One photon, one electron

Einstein applied the quanta to the photoelectric effect. A photon that enters the metal gives all of its energy $h\nu$ to one electron. The electron must use a part of this energy to get out of the metal. The **work function** $\phi$ is the least energy that takes an electron from inside the metal to the vacuum near its surface. It is a few electronvolts, @fig:pho-work-functions. An electron that needs only $\phi$ leaves with the most kinetic energy, so

$$
K_\mathrm{max} = h\nu - \phi.
$$ {#eq:pho-einstein}

This is **Einstein's photoelectric equation**. @fig:pho-one-photon shows the energies.

::: figure fig:pho-one-photon {fig=q1-04-one-photon width=0.8 alt="An energy scheme. On the left a shaded block is the metal; its top edge is the top of the occupied levels. A dashed horizontal line higher up, labelled outside, marks the energy of an electron at rest in the vacuum near the metal. A wavy arrow labelled h nu comes down from the upper left to a dot on the top edge. A vertical arrow rises from the dot to a level above the dashed line. Braces on the right of the arrow mark two parts: phi from the top of the metal to the dashed line, the larger part, and K max from the dashed line to the tip of the arrow."}
One photon, one electron: the energies of Einstein's equation. The photon gives $h\nu$ to an electron at the top of the occupied levels of the metal. The electron uses $\phi$ to reach the space outside and keeps $K_\mathrm{max} = h\nu - \phi$.
:::

Why do most electrons leave with less than $K_\mathrm{max}$? In a metal the electrons fill the levels of energy from the bottom up to a top level, like water in a vessel, @fig:pho-fermi-sea. Chapter 13 and Volume C1 explain why they do. The work function is the energy from the top of this sea to the space outside. An electron that sits deeper, by the energy $\delta$, leaves with $h\nu - \phi - \delta$. An electron that loses energy in collisions on its way to the surface leaves with less still. Only the electrons from the top of the sea that lose nothing reach $K_\mathrm{max}$. These are the electrons that the stopping potential measures.

::: figure fig:pho-fermi-sea {fig=q1-04-fermi-sea width=0.8 alt="An energy scheme. A tall box open at the top stands for the metal; its lower part is shaded up to a horizontal line labelled top of the sea. A dashed line higher up, labelled outside, marks the energy in the vacuum near the metal, at the height phi above the top of the sea. Two vertical arrows of the same length, both labelled h nu, start inside the sea: the left one from the top of the sea, the right one from a depth delta below it. The left arrow ends higher above the dashed line, by K max; the right arrow ends lower, by K max minus delta."}
The electrons of a metal fill the levels up to the top of a sea, a scheme not to scale. The work function $\phi$ is the energy from the top of the sea to the space outside. A photon that lifts an electron from the top gives it $K_\mathrm{max}$; a photon that lifts one from the depth $\delta$ gives it $K_\mathrm{max} - \delta$.
:::

::: law law:pho-einstein (Einstein's photoelectric equation) {evidence=xp:pho-millikan lean="none: a law of nature tested by measurement; Section 4 tests it with the data of Millikan, and the Lean list of Q1 asks for the algebra of thm:pho-line"}
When light of the frequency $\nu$ falls on a clean metal in a vacuum, each photoelectron takes the energy of one photon. The largest kinetic energy of the photoelectrons is $K_\mathrm{max} = h\nu - \phi$, where $\phi$ is the work function of the surface. No electrons leave when $h\nu < \phi$. The law holds when each electron takes one photon. This is true at the intensities of lamps and of the Sun. The metal must also be cold enough that $k_\mathrm{B}T$ is small against $h\nu - \phi$.
:::

The equation explains the results of @sec:pho-observations at once. A brighter light has more photons, not larger ones: it frees more electrons (result 1), each with the same largest energy (result 2). The largest energy grows on a line with $\nu$ (result 3). A photon with $h\nu < \phi$ cannot free an electron, however many photons there are (result 4), so the threshold frequency is

$$
\nu_0 = \frac{\phi}{h}, \qquad \lambda_0 = \frac{hc}{\phi}.
$$ {#eq:pho-threshold}

And the energy of a photon arrives at one place at one time. So the first electron can leave as soon as the first photon arrives (result 5). In dim light the photons are few, and the electrons are few, but they do not wait.

::: example ex:pho-sodium (The stopping potential of sodium)
Sodium has the work function $\phi = \qty{2.75}{eV}$ [@michaelson1977]. Find the largest kinetic energy of its photoelectrons in violet light of $\qty{400}{nm}$, and the stopping potential.

By @eq:pho-photon-energy the photon has $h\nu = (\qty{1239.84}{eV.nm})/(\qty{400}{nm}) = \qty{3.10}{eV}$. By @eq:pho-einstein, $K_\mathrm{max} = \qty{3.10}{eV} - \qty{2.75}{eV} = \qty{0.35}{eV}$, and by @eq:pho-kmax, $V_0 = \qty{0.35}{V}$. The answer is small and sensitive to $\phi$: some books give $\qty{2.36}{eV}$ for sodium, and that value gives $\qty{0.74}{V}$. A table of work functions holds only for surfaces prepared as the table says.
:::

::: example ex:pho-caesium (The threshold of caesium)
Caesium has the smallest work function of the metals in @fig:pho-work-functions, $\phi = \qty{2.14}{eV}$. Find its threshold wavelength.

By @eq:pho-threshold, $\lambda_0 = hc/\phi = (\qty{1239.84}{eV.nm})/(\qty{2.14}{eV}) = \qty{579}{nm}$, yellow light. Caesium sends out electrons in green, blue and violet light, but not in orange or red light. This is why the cathodes of tubes for visible light contain caesium or other alkali metals.
:::

## Work functions

@fig:pho-work-functions shows the work functions of thirteen metals from the table of Michaelson [@michaelson1977], with the band of the photon energies of visible light. The alkali metals, with one loosely bound electron per atom, have work functions near $\qty{2}{eV}$ to $\qty{3}{eV}$, inside the band. Most other metals have $\qty{4}{eV}$ to $\qty{6}{eV}$, so they need ultraviolet light. But a measured work function also depends on the crystal face, on a few layers of oxide or gas, and on the temperature. These change it by up to some tenths of an electronvolt, and for alkali metals in air by much more. The values of the figure are for clean surfaces in a vacuum.

::: figure fig:pho-work-functions {fig=q1-04-work-functions width=1 alt="A bar chart of the work function in electronvolts, from 0 to 6, for thirteen metals in order: Cs 2.14, K 2.30, Na 2.75, Ca 2.87, Mg 3.66, Ag 4.26, Al 4.28, Zn 4.33, W 4.55, Cu 4.65, Au 5.1, Ni 5.15 and Pt 5.65. A shaded horizontal band from 1.63 to 3.26 electronvolts runs across the chart and is labelled visible light. The bars of Cs, K, Na and Ca end inside the band; the other nine end above it."}
The work functions of thirteen metals, the preferred values of Michaelson [@michaelson1977]. The shaded band holds the photon energies of visible light, $\qty{1.63}{eV}$ to $\qty{3.26}{eV}$: only the metals whose bar ends inside the band send out electrons in visible light.
:::

## The line of the stopping potential

With @eq:pho-kmax, Einstein's equation becomes a relation of two quantities that can be measured, the stopping potential and the frequency:

$$
eV_0 = h\nu - \phi.
$$ {#eq:pho-line}

::: theorem thm:pho-line (The stopping potential is a line in the frequency) {lean="none: the algebra is a target of the Lean list of Q1 that is not written yet"}
If $eV_0 = h\nu - \phi$ for all $\nu > \phi/h$, then the graph of $V_0$ against $\nu$ is a straight line. Its slope is $h/e$, and its intercept on the axis of $V_0$ is $-\phi/e$. It meets the axis of $\nu$ at $\nu_0 = \phi/h$.
:::

The proof is one line of algebra: divide @eq:pho-line by $e$ to get $V_0 = (h/e)\nu - \phi/e$. The slope does not depend on the metal. So all metals give parallel lines, shifted by their work functions, @fig:pho-lines. Einstein wrote this prediction in 1905, when no one had measured $V_0$ at more than a few frequencies. The stopping potential, he wrote, should be a straight line in the frequency, with a slope that does not depend on the metal [@einstein1905a].

::: figure fig:pho-lines {fig=q1-04-lines width=1 alt="A plot of the stopping potential V0 in volts, from 0 to 4.5, against the frequency nu from 0 to 16 times 10 to the 14 hertz. Three parallel straight lines rise to the right, labelled K, Na and Mg. They start on the frequency axis at the thresholds 5.56, 6.65 and 8.85 times 10 to the 14 hertz, marked by dots, and reach 4.32, 3.87 and 2.96 volts at 16 times 10 to the 14 hertz."}
The stopping potential against the frequency of the light for potassium, sodium and magnesium, by Einstein's equation with the work functions of Michaelson. The three lines are parallel, with the slope $h/e$. Each meets the axis of the frequency at its threshold $\nu_0$.
:::

The slope is $h/e$. Its unit is the volt per hertz, which is the volt second, $\unit{V.s}$. Since 2019 both $h$ and $e$ have exact values in the SI, and $h/e = \qty{4.1356677e-15}{V.s}$. In 1905 neither was known well: $h$ came from Planck's fit of 1901, and $e$ from measurements with an error of some percent. So a measurement of the slope was a measurement of $h/e$. With a good value of $e$, it was also a measurement of $h$. Section 4 shows how Millikan made it.

The work function is an energy per electron, so tables give it in electronvolts. A work function of $\qty{2.30}{eV}$ is the energy that an electron gains when it moves through a voltage of $\qty{2.30}{V}$, which is $\qty{3.685e-19}{J}$. In @eq:pho-line every term is an energy; divided by $e$, every term is a voltage.

## The conditions

Einstein's equation holds only under four conditions, and each one matters in a measurement.

- The surface is clean and in a vacuum. A layer of oxide or of gas a few atoms thick changes $\phi$. Millikan cut a fresh surface of each metal with a knife inside his vacuum, for this reason (@fig:pho-opening).
- Each electron takes one photon. At the intensities of lamps the photons arrive far apart in time and space. So the chance that one electron takes two is too small to see. The short pulses of a laser reach intensities of $\qty{1e14}{W/m^2}$ and more. There an electron can take two photons and leave with up to $2h\nu - \phi$, also when $h\nu$ is less than $\phi$.
- The metal is cold. At the temperature $T$ the top of the sea of @fig:pho-fermi-sea is not sharp. It is spread over a few $k_\mathrm{B}T$, which is $\qty{0.026}{eV}$ at room temperature. A few electrons sit above the top and leave with a little more than $h\nu - \phi$. Near the threshold this spread rounds the corner of the line. Fowler analysed it in 1931 and used it to measure $\phi$ more precisely [@fowler1931].
- $V_0$ is the voltage between the surfaces. The voltage that a meter reads differs from it by the contact potential of the two metals. This shifts the line along the axis of $V_0$ but leaves its slope as it is.

::: check chk:pho-einstein-equation
1. Find the energy, in eV, of a photon of red light of $\qty{650}{nm}$. Does it free electrons from potassium, $\phi = \qty{2.30}{eV}$?
2. The light on a metal changes from $\qty{500}{nm}$ to $\qty{250}{nm}$. Does $K_\mathrm{max}$ double, more than double or less than double?
3. Two metals have the work functions $\qty{2.3}{eV}$ and $\qty{4.3}{eV}$. What is the vertical distance between their lines of $V_0$ against $\nu$?
:::
