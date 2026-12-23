---
title: The energy of a decay
---

An alpha particle of polonium-210 leaves with $\qty{5.30}{MeV}$, a million times the energy that one molecule gains in a chemical reaction. Where does it come from? The nucleus pays for it with mass. The masses of the atoms before and after a decay, measured to a millionth of a percent, give the energy of the decay in advance. This section computes it for alpha and beta decay and finds that beta decay needs a particle that no one had seen.

## The Q value from the masses

A decay can happen only if the products together have less mass than the parent. The mass that goes missing appears as kinetic energy. This energy is the **Q value** of the decay. For an alpha decay,

$$
Q_\alpha = \left[M(Z, A) - M(Z - 2, A - 4) - M(^{4}\mathrm{He})\right]c^2,
$$ {#eq:dcy-q-alpha}

and for a beta-minus decay,

$$
Q_{\beta^-} = \left[M(Z, A) - M(Z + 1, A)\right]c^2.
$$ {#eq:dcy-q-beta}

Here $M$ is the mass of the neutral atom, as the tables of the Atomic Mass Evaluation give it [@wang2021]. The electrons balance in both equations, so atomic masses can stand in for nuclear masses. In beta-minus decay the daughter atom has one electron more than the parent, and the emitted electron supplies it. The binding energies of the electrons are a few keV at most, and we leave them out. A decay with $Q < 0$ cannot happen at all.

The tables give the mass excess $\Delta = (M - A\,\mathrm{u})c^2$ in keV, so that @eq:dcy-q-alpha becomes a sum of three numbers. The data set `ame2020` holds them, and Chapter 6 used it for the binding energies (@sec:rth-protons-neutrons).

::: example ex:dcy-polonium-q (The alpha decay of polonium-210)
Polonium-210 decays to lead-206 and an alpha particle. The mass excesses in AME2020 [@wang2021] are $\qty{-15953.1}{keV}$ for polonium-210, $\qty{-23785.5}{keV}$ for lead-206 and $\qty{2424.9}{keV}$ for helium-4. Find the Q value and the energy of the alpha particle.

By @eq:dcy-q-alpha, $Q_\alpha = -15953.1 + 23785.5 - 2424.9 = \qty{5407.5}{keV}$. The lead nucleus recoils with the same momentum as the alpha particle, so the energy is shared in the inverse ratio of the masses. The alpha particle gets $K_\alpha = Q_\alpha\, M_{\mathrm{Pb}}/(M_{\mathrm{Pb}} + M_{\mathrm{He}}) = \qty{5407.5}{keV} \times 205.974/209.977 = \qty{5304.5}{keV}$. The lead keeps $\qty{103.1}{keV}$, enough to knock it out of the surface of a source.
:::

Every alpha particle of polonium-210 has this one energy, because two bodies share a fixed Q value in one way only. That is why the alpha tracks of @fig:dcy-opening end at a few sharp ranges, one for each alpha emitter in the source.

## Fast alpha decay and slow alpha decay

Geiger and Nuttall noticed in 1911 that the alpha emitters with the longest ranges have the shortest lives [@geiger1911]. The rule is far stronger than the ranges suggest. Among the even isotopes of polonium, $Q_\alpha$ grows from $\qty{5.22}{MeV}$ to $\qty{8.95}{MeV}$, less than a factor of two. Over the same span the half-life falls from 2.9 years to $\qty{0.29}{\micro s}$, by a factor of $10^{14}$, @fig:dcy-geiger-nuttall. The logarithm of the half-life falls nearly on a straight line in $1/\sqrt{Q_\alpha}$.

::: figure fig:dcy-geiger-nuttall {fig=q1-07-geiger-nuttall width=0.8 alt="The vertical axis is the base-ten logarithm of the half-life in seconds, from minus 8 to 9. The horizontal axis is one over the square root of the Q value in MeV, from 0.32 to 0.45. Six dots labelled Po-212, Po-214, Po-216, Po-218, Po-210 and Po-208 rise from the lower left to the upper right. A straight fitted line passes among them; the dots lie within 0.7 of it."}
The Geiger-Nuttall rule for the even isotopes of polonium. The half-lives are those of NUBASE2020 [@kondev2021], and the Q values follow from the masses of AME2020 [@wang2021]. The straight line is a least-squares fit; the half-life spans 14 powers of ten.
:::

No classical picture explains this rule. The alpha particle sits inside a wall of Coulomb repulsion that is about $\qty{26}{MeV}$ high, far above its energy. Classically it could never leave. Quantum mechanics lets it tunnel through the wall, and a small change in the energy changes the chance of tunnelling enormously. Gamow found this explanation in 1928 [@gamow1928], and Chapter 13 computes it.

## The beta spectrum and the neutrino

Beta decay looked at first like alpha decay with an electron. If one electron and one daughter nucleus shared $Q_{\beta^-}$, every electron would leave with the same energy. Chadwick counted the electrons of a beta source at each energy in 1914 and found something else [@chadwick1914]. The energies were spread over a continuous range, from zero up to an end point. The end point equals the Q value, apart from the tiny recoil energy of the daughter.

Was the missing energy lost as gamma rays, or carried off in some other way? Ellis and Wooster put a source of bismuth-210, then called radium E, into a calorimeter and measured the heat of its decays in 1927 [@ellis1927]. A thick wall of lead stopped every electron. The heat was $\qty{0.344(40)}{MeV}$ per decay, close to the mean energy of the spectrum. If each decay released the end-point energy, the heat would have been $\qty{1.16}{MeV}$, the Q value from today's masses. So the spread of the energies was real, and part of the energy left the calorimeter unseen.

In 1930 Pauli proposed a way out in a letter to a meeting of physicists [@brown1978]. A neutral particle of tiny mass leaves with each electron, and it carries the rest of the energy. Three bodies can share a fixed energy in many ways, so the electron energy spreads. Fermi named the particle the **neutrino**, little neutral one, and built a theory of beta decay on it in 1934. Today we write beta-minus decay with an antineutrino:

$$
{}^{A}_{Z}\mathrm{X} \to {}^{A}_{Z+1}\mathrm{Y} + e^- + \bar{\nu}.
$$ {#eq:dcy-beta-neutrino}

The neutrino reacts so rarely with matter that most of them cross the whole Earth. Cowan, Reines and their team caught antineutrinos from a nuclear reactor in 1956 [@cowan1956], 26 years after Pauli's letter.

::: figure fig:dcy-tritium-spectrum {fig=q1-07-tritium-spectrum width=0.8 alt="A plot of the number of electrons per keV, in arbitrary units, against the kinetic energy of the electron from 0 to 20 keV. A smooth curve starts at 0.8 of its peak at zero energy and rises to a peak near 2.5 keV. It falls to zero at 18.6 keV, which is marked as the end point Q. A dashed vertical line at 5.7 keV is labelled mean. A vertical arrow at 18.6 keV is labelled one line without a neutrino."}
The beta spectrum of tritium, computed with the allowed shape of Fermi's theory and the end point $Q_{\beta^-} = \qty{18.59}{keV}$ from AME2020 [@wang2021]. The mean energy is $\qty{5.7}{keV}$, less than a third of $Q_{\beta^-}$. Without a neutrino, all electrons would sit in one line at the end point.
:::

## Gamma lines

After an alpha or beta decay the daughter nucleus is often left in an excited state. It falls to its ground state and sends out the difference as a gamma ray, as an atom sends out light. The energies of the states are sharp, so the gamma rays come in sharp lines. Cobalt-60 is the standard example. Its beta decay, with $Q_{\beta^-} = \qty{2822.8}{keV}$ [@wang2021], leads almost always to a state of nickel-60 at $\qty{2505.7}{keV}$. The electrons get at most $\qty{317}{keV}$. The nickel nucleus then falls in two steps and sends out two gamma rays, of $\qty{1173.2}{keV}$ and $\qty{1332.5}{keV}$, one after the other [@browne2013]. The two lines of cobalt-60 serve to calibrate gamma detectors everywhere.

::: check chk:dcy-energy
1. Why may we use the masses of the neutral atoms in @eq:dcy-q-beta, although the nucleus loses no electron?
2. Two alpha emitters have $Q_\alpha = \qty{5}{MeV}$ and $\qty{8}{MeV}$. Which has the shorter half-life, and by roughly what factor, according to the line of @fig:dcy-geiger-nuttall?
3. Why did a continuous beta spectrum mean a third particle, while the alpha particles of polonium-210 all have one energy?
:::
