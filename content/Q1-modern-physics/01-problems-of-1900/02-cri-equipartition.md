---
title: Equipartition and heat capacities
---

Warm a mole of helium by one kelvin in a closed box, and it takes $\qty{12.5}{J}$. A mole of nitrogen takes $\qty{20.8}{J}$, and a mole of copper about $\qty{24}{J}$. Why these numbers? The kinetic theory answers with one general rule, the equipartition of energy. This section states the rule with its conditions, tests it on gases and solids, and finds where it fails.

The quantity we compare is the [molar heat capacity]{.idx key="heat capacity!molar"} at constant volume,

$$
C_V = \frac{1}{n}\frac{\mathrm{d}U}{\mathrm{d}T},
$$ {#eq:cri-cv}

where $U$ is the internal energy of $n$ moles of the substance. Its unit is $\mathrm{J/(mol\,K)}$. For a gas we often measure $C_p$, the heat capacity at constant pressure. For an ideal gas $C_p = C_V + R$, where $R = \const{R}$ is the molar gas constant. For a solid the two differ by a few percent at room temperature.

## The Boltzmann factor

To find how the energy is shared, we need one rule from statistical physics. Take a system in thermal equilibrium at the temperature $T$. The probability of a state with the energy $E$ is then proportional to the [Boltzmann factor]{.idx}

$$
P \propto e^{-E/k_\mathrm{B}T}.
$$ {#eq:cri-boltzmann}

States of high energy are rare, and the scale of "high" is $k_\mathrm{B} T$, which is $\qty{4.1e-21}{J}$, or $\qty{0.026}{eV}$, at $\qty{300}{K}$. Volume T2 derives the rule; here we use it.

Take one variable $q$ of a molecule, as a component of its velocity or the stretch of a bond. Suppose that its energy is a square, $\varepsilon = a q^2$ with $a > 0$. In classical mechanics $q$ can take any real value. What is the mean energy of this term?

::: derivation der:cri-half-kt (The mean energy of a quadratic term)
By @eq:cri-boltzmann, the probability that the variable lies between $q$ and $q + \mathrm{d}q$ is proportional to $e^{-aq^2/k_\mathrm{B}T}\,\mathrm{d}q$. The mean energy is the weighted mean,

$$
\langle \varepsilon \rangle = \frac{\int_{-\infty}^{\infty} a q^2 e^{-aq^2/k_\mathrm{B}T}\,\mathrm{d}q}{\int_{-\infty}^{\infty} e^{-aq^2/k_\mathrm{B}T}\,\mathrm{d}q}.
$$

Put $\beta = 1/k_\mathrm{B}T$ and $Z(\beta) = \int_{-\infty}^{\infty} e^{-\beta a q^2}\,\mathrm{d}q = \sqrt{\pi/(\beta a)}$, the Gaussian integral (math3:N1, Chapter 12). The numerator is $-\mathrm{d}Z/\mathrm{d}\beta$, so

$$
\langle \varepsilon \rangle = -\frac{1}{Z}\frac{\mathrm{d}Z}{\mathrm{d}\beta} = -\frac{\mathrm{d}\ln Z}{\mathrm{d}\beta} = \frac{1}{2\beta} = \frac{1}{2}k_\mathrm{B}T.
$$ {#eq:cri-half-kt}

The constant $a$ drops out: a stiff spring and a soft spring hold the same mean energy.
:::

@fig:cri-gaussian shows why $a$ drops out. A stiff term keeps $q$ in a narrow range, and a soft term lets it spread. In both, the energy of a typical value of $q$ is near $\frac{1}{2}k_\mathrm{B}T$.

::: figure fig:cri-gaussian {fig=q1-01-gaussian width=0.8 alt="Two bell-shaped curves of the probability of a variable q against q, centred on zero. The tall narrow curve is for a stiff term and the low wide curve for a soft term. On each curve two marks show where the energy a q squared equals one half k T."}
The Boltzmann distribution of one quadratic variable $q$ for a stiff term (narrow curve) and a soft term (wide curve), at the same temperature. The marks show where $aq^2 = \frac{1}{2}k_\mathrm{B}T$. The width scales as $1/\sqrt{a}$, and the mean energy is $\frac{1}{2}k_\mathrm{B}T$ for both.
:::

## The theorem

::: theorem thm:cri-equipartition (The equipartition theorem) {lean="none: the Lean list of Q1 asks for the Gaussian mean of der:cri-half-kt; Physlib Alpha has the classical oscillator only"}
Take a system in thermal equilibrium at the temperature $T$, described by classical mechanics. Suppose that its energy is a sum of terms, each a positive constant times the square of one coordinate or one momentum. Suppose also that each of these variables can take every real value. Then the mean energy of each such term is $\frac{1}{2}k_\mathrm{B}T$.
:::

This is the **equipartition theorem**: the energy is shared out equally among the quadratic terms. It has three conditions, and each one matters below. The system is in equilibrium. Each term is quadratic in one variable that ranges over all real values. And the mechanics is classical, so the energy of each term can take any value, as small as you like.

To use it, count the ways a molecule can move. A **degree of freedom** is one independent coordinate needed to give the position and the shape of the molecule. An atom of a gas has three degrees of freedom, its coordinates $x$, $y$ and $z$. Its energy has three quadratic terms, $\frac{1}{2}mv_x^2$, $\frac{1}{2}mv_y^2$ and $\frac{1}{2}mv_z^2$. A vibration is different: it is one degree of freedom, but it has two quadratic terms. They are the kinetic energy $\frac{1}{2}\mu\dot{x}^2$ and the potential energy $\frac{1}{2}\kappa x^2$ of the stretch $x$ of the bond.

## Gases

For a gas of atoms, as helium or argon, each atom has three quadratic terms. One mole has $N_A$ atoms, so $U = \frac{3}{2}N_A k_\mathrm{B}T = \frac{3}{2}RT$, and

$$
C_V = \tfrac{3}{2}R = \qty{12.47}{J/(mol.K)}.
$$ {#eq:cri-cv-monatomic}

A molecule of two atoms has six degrees of freedom, @fig:cri-diatomic: three for translation, two for rotation and one for vibration. The two rotations are about the axes at right angles to the bond, and the vibration is along the bond. With two terms for the vibration, that gives $3 + 2 + 2 = 7$ quadratic terms, and $C_V = \frac{7}{2}R$. If the bond is rigid, the vibration drops out, and $C_V = \frac{5}{2}R$. Rotation about the bond itself is not counted: for two point atoms it has no moment of inertia. Already here the counting needs a choice that the theory does not make for us.

::: figure fig:cri-diatomic {fig=q1-01-diatomic width=1 alt="Three panels of a molecule of two atoms joined by a spring. Panel a, translation: arrows along x, y and z from the centre of the molecule, three degrees of freedom. Panel b, rotation: curved arrows for rotation about two axes at right angles to the bond, two degrees of freedom; the axis along the bond is drawn dashed with no arrow. Panel c, vibration: the two atoms move apart and together along the bond, one degree of freedom with two quadratic terms."}
The degrees of freedom of a molecule of two atoms. (a) Three translations. (b) Two rotations about axes at right angles to the bond; rotation about the bond is not counted. (c) One vibration along the bond, with a kinetic and a potential term. Equipartition gives $C_V = \frac{7}{2}R$ with the vibration and $\frac{5}{2}R$ without it.
:::

::: experiment xp:cri-gases (The heat capacities of gases at room temperature)
The NIST-JANAF tables give $C_p$ of gases at $\qty{298.15}{K}$ from many measurements and from the spectra of the molecules [@chase1998]. For helium and argon $C_p = \qty{20.786}{J/(mol.K)}$; for nitrogen $\qty{29.124}{J/(mol.K)}$, for oxygen $\qty{29.376}{J/(mol.K)}$ and for chlorine $\qty{33.949}{J/(mol.K)}$. The files are in `data/Q1/janaf-heat-capacities/`.
:::

::: example ex:cri-argon-nitrogen (Argon and nitrogen)
Compare the heat capacities of argon and nitrogen at room temperature with equipartition.

For an ideal gas $C_V = C_p - R$. For argon $C_V = \qty{20.786}{J/(mol.K)} - \const[4]{R} = \qty{12.472}{J/(mol.K)}$, and $C_V/R = 1.500$, the value $\frac{3}{2}$ of @eq:cri-cv-monatomic. For nitrogen $C_V = \qty{29.124}{J/(mol.K)} - \const[4]{R} = \qty{20.810}{J/(mol.K)}$, and $C_V/R = 2.503$. That is $\frac{5}{2}$, the value for a rigid molecule, and not $\frac{7}{2}$. So at room temperature the bond of nitrogen behaves as if it did not vibrate. Yet nitrogen molecules collide billions of times a second, and every collision shakes them.
:::

@fig:cri-gases shows the five gases. Helium and argon sit on $\frac{3}{2}$. Nitrogen and oxygen sit on or a little above $\frac{5}{2}$. Chlorine, a heavier molecule with a softer bond, lies between $\frac{5}{2}$ and $\frac{7}{2}$, as if its vibration counted in part. Equipartition allows only whole steps of $\frac{1}{2}$. A term counts in full or not at all.

::: figure fig:cri-gases {fig=q1-01-gases width=0.8 alt="Five dots for C V over R of helium, argon, nitrogen, oxygen and chlorine at 298 K, from the JANAF tables. Horizontal dashed lines mark 3 halves, 5 halves and 7 halves. Helium and argon lie on 1.5, nitrogen at 2.50 and oxygen at 2.53, chlorine at 3.08, between the lines for 5 halves and 7 halves."}
$C_V/R$ of five gases at $\qty{298.15}{K}$ from the JANAF tables [@chase1998], with the values that equipartition allows (dashed). Chlorine lies between two allowed values.
:::

## Hydrogen: degrees of freedom that freeze

The puzzle becomes plain when you follow one gas over a wide range of temperature. For hydrogen gas, $\mathrm{H_2}$, @fig:cri-hydrogen shows $C_V/R$ from $\qty{15}{K}$ to $\qty{3000}{K}$.

::: experiment xp:cri-hydrogen (The heat capacity of hydrogen gas from 15 K to 3000 K)
Below $\qty{300}{K}$ the NIST Chemistry WebBook gives $C_V$ of normal hydrogen, the gas of a bottle. Its values come from the equation of state of Leachman and others, which fits the measurements of many laboratories [@leachman2009; @lemmon2026]. From $\qty{300}{K}$ up, the JANAF tables give $C_p$ of the ideal gas [@chase1998], and $C_V = C_p - R$. At $\qty{300}{K}$ the two sources agree to $0.002R$. The files are in `data/Q1/webbook-h2/` and `data/Q1/janaf-heat-capacities/`.
:::

::: figure fig:cri-hydrogen {fig=q1-01-hydrogen width=1 alt="A plot of C V over R of hydrogen gas against the temperature on a log axis from 10 K to 3000 K. Dashed horizontal lines mark 3 halves, 5 halves and 7 halves. Points from the NIST WebBook below 300 K and from the JANAF tables above 300 K. The curve is flat at 1.5 up to about 60 K, rises to near 2.5 between 100 K and 400 K, stays near 2.5 to about 1000 K, and rises towards 3.5 at 3000 K. Labels name the plateaus: translation only, plus rotation, plus vibration."}
$C_V/R$ of hydrogen gas against the temperature (log axis). Below $\qty{300}{K}$: normal hydrogen from the NIST WebBook [@lemmon2026]; from $\qty{300}{K}$: the JANAF tables [@chase1998]. The curve climbs in steps. Rotation starts to count near $\qty{100}{K}$, and vibration only above $\qty{1000}{K}$.
:::

::: example ex:cri-hydrogen-cold (Hydrogen at 50 K)
At $\qty{50}{K}$ the WebBook gives $C_V = \qty{12.509}{J/(mol.K)}$ for normal hydrogen. What does this say about the motion of the molecules?

$C_V/R = \qty{12.509}{J/(mol.K)}/\const[5]{R} = 1.504$. That is $\frac{3}{2}$, the value for a gas of single atoms. The molecules still move from place to place, but they take no share of the energy for rotation. Equipartition says that the two rotations hold $k_\mathrm{B}T$ at every temperature. At $\qty{50}{K}$ they hold nearly nothing.
:::

The curve has three plateaus. Near $\frac{3}{2}$ only translation counts. Near $\frac{5}{2}$ rotation counts too. Towards $\frac{7}{2}$ vibration starts to count. Each motion "freezes" below its own temperature, and nothing in classical physics marks such a temperature. A classical rotor rotates a little at any temperature and holds $k_\mathrm{B}T$ on average. The data say that a slow rotation is not possible: it seems to need a minimum amount of energy before it can start. Chapter 3 shows that this is the first hint of quantized energy.

Above about $\qty{2000}{K}$ the curve of @fig:cri-hydrogen goes on rising, and at $\qty{6000}{K}$ the JANAF value passes $4R$. The cause is that a hot molecule stretches its bond further than the quadratic potential allows. Its vibration is then no longer a pure square term, so the theorem's condition fails in a second way.

## Solids: the law of Dulong and Petit

In a crystal each atom vibrates about its place in three directions. Each direction is a vibration with two quadratic terms, so each atom holds $6 \times \frac{1}{2}k_\mathrm{B}T = 3k_\mathrm{B}T$, and one mole has $U = 3RT$. Then

$$
C_V = 3R = \qty{24.94}{J/(mol.K)}.
$$ {#eq:cri-dulong-petit}

In 1819 Pierre Louis Dulong and Alexis Thérèse Petit found a rule in their measurements [@petit1819]. For many solid elements, the specific heat times the atomic weight is nearly the same. Equipartition explains their rule.

::: law law:cri-dulong-petit (The law of Dulong and Petit) {evidence=xp:cri-solids lean="none: an empirical rule that holds for many elements at room temperature and fails for light ones"}
At room temperature the molar heat capacity of many solid elements is near $3R$, about $\qty{25}{J/(mol.K)}$.
:::

::: experiment xp:cri-solids (The heat capacities of solid elements at room temperature)
The JANAF tables give $C_p$ at $\qty{298.15}{K}$ for the elements in their solid form [@chase1998]. @fig:cri-solids shows twelve of them. The eight metals lie within 13 percent of $3R$. Silicon, beryllium, boron and graphite lie far below it: graphite has $\qty{8.517}{J/(mol.K)}$, a third of $3R$.
:::

This is the **law of Dulong and Petit**. The equipartition theorem explains it for the heavy elements and fails for the light, hard ones. For carbon in the form of graphite it is wrong by a factor of three.

::: figure fig:cri-solids {fig=q1-01-solids width=1 alt="A bar chart of C p over 3 R at 298 K for twelve solid elements, from the JANAF tables, sorted from high to low: sodium 1.13, lead 1.08, nickel 1.04, iron 1.01, magnesium 1.00, copper 0.98, tungsten 0.97, aluminium 0.97, silicon 0.80, beryllium 0.66, boron 0.45 and graphite 0.34. A dashed line at 1 marks the law of Dulong and Petit."}
$C_p$ of twelve solid elements at $\qty{298.15}{K}$, in units of $3R$, from the JANAF tables [@chase1998]. The metals lie near the law of Dulong and Petit (dashed). The light, hard elements lie far below. The metals above 1 are soft and near their melting points, where $C_p$ exceeds $C_V$ by more and the vibrations are not pure squares.
:::

::: example ex:cri-copper (Copper)
Predict the specific heat of copper, per gram, from the law of Dulong and Petit, and compare it with the JANAF value. The molar mass of copper is $\qty{63.546}{g/mol}$.

The law gives $c = 3R/M = \qty{24.94}{J/(mol.K)} / \qty{63.546}{g/mol} = \qty{0.3925}{J/(g.K)}$. JANAF gives $C_p = \qty{24.442}{J/(mol.K)}$, so $c_p = 24.442/63.546 = \qty{0.3846}{J/(g.K)}$. The law is 2 percent high. For copper at room temperature, equipartition works.
:::

## What fails

The equipartition theorem is exact mathematics: @der:cri-half-kt has no approximation. When the data disagree, one of its conditions must be false. The gases are in equilibrium, and their translations obey the theorem to three digits. The failure is in the condition that classical mechanics holds, that the energy of a rotation or a vibration can take any value. The slower a motion is allowed to be, the more it obeys equipartition; the stiffer it is, the less. Kelvin named this the second cloud (@sec:cri-classical-physics). @sec:cri-cavity shows that the same theorem, applied to light, fails far worse.

::: check chk:cri-equipartition
1. How many quadratic terms does the energy of a molecule of three atoms in a line have if all its motions count?
2. A gas has $C_V = \qty{20.8}{J/(mol.K)}$. Which motions count?
3. Why does the law of Dulong and Petit give $3R$ and not $\frac{3}{2}R$?
:::
