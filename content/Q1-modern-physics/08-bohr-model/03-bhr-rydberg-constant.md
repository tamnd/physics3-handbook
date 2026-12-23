---
title: The Rydberg constant
---

Rydberg and Ritz took their constant from the lines. Bohr's model makes a stronger claim. The constant follows from the mass and the charge of the electron, the Planck constant and the speed of light. Is it the same number? The answer tested the model in 1913. Today the constant is known to twelve figures. A small shift in it in 2018 tells a story about the size of the proton.

## The constant from the constants

Bohr's model gives the constant of the lines a formula. The constant in front of the bracket of @eq:bhr-lines is the **Rydberg constant**
$$
R_\infty = \frac{m_\mathrm{e}e^4}{8\varepsilon_0^2h^3c}.
$$ {#eq:bhr-rinf}
The sign $\infty$ is a reminder that the model holds the nucleus at rest, as if its mass were infinite. With it the levels of @eq:bhr-energy are $E_n = -hcR_\infty/n^2$. The products $R_\infty c$ and $hcR_\infty$ are the Rydberg frequency and the Rydberg energy.

::: example ex:bhr-rinf-value (The Rydberg constant from the constants)
Compute $R_\infty$, $R_\infty c$ and $hcR_\infty$ from $m_\mathrm{e} = \const{m_e}$, $\varepsilon_0 = \const{epsilon_0}$ and the exact $e$, $h$ and $c$.

Put the values into @eq:bhr-rinf, all in SI units. The quotient is $R_\infty = \const[8]{R_inf}$. The Rydberg frequency is $R_\infty c = \qty{3.2898420e15}{Hz}$, and the Rydberg energy is $hcR_\infty = \qty{2.1798724e-18}{J} = \qty{13.605693}{eV}$. The table of constants gives $R_\infty = \const{R_inf}$.
:::

The constant from the constants is larger than the $R_\mathrm{H} = \qty{1.096791e7}{m^{-1}}$ of the line H-alpha, by 5.30 parts in $10^4$. That is the error of @ex:bhr-halpha-energy. It is close to $m_\mathrm{e}/m_\mathrm{p} = 5.446 \times 10^{-4}$, the mass of the electron over the mass of the proton. Section 4 shows that the motion of the proton causes it. The rest, 1.4 parts in $10^5$, comes mostly from the fine structure of the lines, in Section 5.

This agreement today is not a test of the model, for a reason that has to do with correlated constants. CODATA does not measure $m_\mathrm{e}$ and $\varepsilon_0$ on their own. It finds $R_\infty$ from hydrogen, and the fine-structure constant $\alpha$ from other experiments. Then it computes the mass of the electron from them, $m_\mathrm{e} = 2hR_\infty/(\alpha^2c)$, and the permittivity $\varepsilon_0 = e^2/(2\alpha hc)$. Put these into @eq:bhr-rinf and $\alpha$ cancels: the formula returns the $R_\infty$ that went in. So the uncertainties of $m_\mathrm{e}$ and $\varepsilon_0$ cannot be combined as if they were independent.

The test of 1913 used independent constants. Bohr took $e = 4.7 \times 10^{-10}$ electrostatic units, $e/m_\mathrm{e} = 5.31 \times 10^{17}$ of these units per gram, and $h = 6.5 \times 10^{-27}$ erg seconds. He found $R_\infty c = \qty{3.1e15}{Hz}$, against $\qty{3.290e15}{Hz}$ from the lines [@bohr1913]. The two differ by 6 percent, within what the uncertain constants of 1913 allowed. With the same values he got the diameter $2a_0 = \qty{1.1e-8}{cm}$ and the ionization energy $\qty{13}{eV}$.

## A constant known to twelve figures

The relative standard uncertainty of $R_\infty$ is $1.1 \times 10^{-12}$ [@mohr2025]. Few measured constants are known as well. The reason is that frequencies are the quantities that physics measures best. Caesium clocks realize the second to a few parts in $10^{16}$. The lines of hydrogen are frequencies, and the Rydberg constant sets their scale.

The best measured line is the jump between the ground state and the state $n = 2$. A laser at $\qty{243}{nm}$ lifts the atom with two photons at once, so the frequency of the jump is twice the frequency of the laser. Parthey and his colleagues measured it in 2011 against a caesium clock [@parthey2011]:
$$
\nu_\mathrm{1S\text{-}2S} = \qty{2466061413187035(10)}{Hz},
$$ {#eq:bhr-1s2s}
with the relative uncertainty $4.2 \times 10^{-15}$. Bohr's model with the correction of Section 4 gives $\frac{3}{4}R_\mathrm{H}c = \qty{2.466038e15}{Hz}$, 9 parts in a million too low. The difference comes from relativity and quantum electrodynamics. Their theory is good enough that $R_\infty$ follows from the measured frequency to about one part in $10^{12}$.

## The size of the proton

The electron of a state with no angular momentum spends a little of its time inside the proton. There the force is weaker than the Coulomb force of a point, so the level shifts up a little. The shift grows with the square of the radius $r_\mathrm{p}$ of the charge of the proton. So one line cannot fix both $R_\infty$ and $r_\mathrm{p}$, but two lines can.

In 2010 Pohl and his colleagues made hydrogen with a muon in place of the electron [@pohl2010]. The muon is 207 times heavier than the electron, and its orbit is 186 times smaller. Its levels feel the size of the proton millions of times more strongly. They found $r_\mathrm{p} = \qty{0.84184(67)}{fm}$. CODATA 2006 gave $\qty{0.8768(69)}{fm}$ from ordinary hydrogen and from the scattering of electrons, @fig:bhr-rydberg-history. The two values differ by 5.0 times the uncertainty of their difference.

::: figure fig:bhr-rydberg-history {fig=q1-08-rydberg-history width=1 alt="Two panels against the year of the CODATA adjustment from 1996 to 2024. Panel (a): the Rydberg constant minus its 2022 value, in parts in ten to the twelve, from minus 10 to 50. Dots with error bars for 1998, 2002, 2006, 2010 and 2014 lie between 31 and 36. The dots for 2018 and 2022 lie near zero with smaller bars. Panel (b): the proton radius in femtometres from 0.82 to 0.90. Dots with error bars for 2002 to 2014 lie near 0.875 to 0.878. The dots for 2018 and 2022 lie near 0.841. An open square at 2010 near 0.842 is labelled muonic hydrogen."}
The CODATA values of the Rydberg constant and of the radius of the proton from 1998 to 2022 (data set `codata-rydberg`), with their standard uncertainties. (a) $R_\infty$ minus its value of 2022, relative to $R_\infty$. (b) The radius of the proton from 2002 on, with the value from muonic hydrogen of 2010 (open square) [@pohl2010].
:::

CODATA 2018 took in the measurements with muons, and the radius fell to $\qty{0.8414(19)}{fm}$ [@tiesinga2021]. The Rydberg constant fell with it, from $\qty{10973731.568508(65)}{m^{-1}}$ in 2014 to $\qty{10973731.568160(21)}{m^{-1}}$. The shift is 3.2 parts in $10^{11}$, 5.4 times the uncertainty that CODATA 2014 had given, @fig:bhr-rydberg-history. The two adjustments share most of their data, so this ratio is no test of chance. It shows how a stated uncertainty covers only the effects that are known.

::: example ex:bhr-rinf-shift (What the shift of 2018 means for one line)
By how much did the shift of $R_\infty$ from 2014 to 2018 move the computed 1S-2S frequency?

The relative shift is $\qty{0.000348}{m^{-1}}/R_\infty = 3.17 \times 10^{-11}$. The frequency of @eq:bhr-1s2s scales with $R_\infty$, so it moves by $3.17 \times 10^{-11} \times \qty{2.466e15}{Hz} = \qty{78}{kHz}$. The measurement is uncertain by only $\qty{10}{Hz}$. So the measured frequency stayed where it was. What changed was the share of it that comes from the size of the proton.
:::

::: check chk:bhr-rydberg-constant
1. Show that the unit of $m_\mathrm{e}e^4/(\varepsilon_0^2h^3c)$ is $\mathrm{m^{-1}}$.
2. The Rydberg energy is $\qty{13.606}{eV}$. What is the wavelength of a photon with this energy, and which line of hydrogen is it close to?
3. Why can the measured value of one line of hydrogen not give the Rydberg constant on its own, to twelve figures?
:::
