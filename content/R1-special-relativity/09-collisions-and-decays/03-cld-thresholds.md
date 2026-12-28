---
title: "Thresholds: the antiproton, fixed targets and colliders"
---

A decay turns mass into motion. A collision can do the reverse and make new particles from the energy of motion. Not all of that energy is free for the purpose, and the invariant mass of @sec:cld-invariant-mass tells how much is.

## The threshold of a reaction

A particle $a$ of mass $m_a$ and kinetic energy $K$ hits a particle $b$ of mass $m_b$ at rest. They make a set of particles whose masses add up to $\sum m_f$. The invariant mass of the system is the same before and after the collision. After it, by @eq:cld-mass-bound, it is at least $\sum m_f$. So the reaction can happen only if the invariant mass before it reaches $\sum m_f$.

::: derivation der:cld-threshold (The threshold on a fixed target)
Before the collision the total energy is $E_a + m_b c^2$, and the total momentum is $\mathbf{p}_a$, the momentum of $a$. By @eq:cld-invariant-mass,

$$
(Mc^2)^2 = (E_a + m_b c^2)^2 - (p_a c)^2 = E_a^2 - (p_a c)^2 + 2E_a m_b c^2 + (m_b c^2)^2 .
$$

By @eq:emc-relation, $E_a^2 - (p_a c)^2 = (m_a c^2)^2$, so

$$
(Mc^2)^2 = (m_a c^2)^2 + (m_b c^2)^2 + 2E_a m_b c^2 .
$$

The reaction needs $M \ge \sum m_f$. Put this into the last equation and solve for $E_a$:

$$
E_a \ge \frac{(\sum m_f)^2 - m_a^2 - m_b^2}{2 m_b}\,c^2 .
$$

The kinetic energy is $K = E_a - m_a c^2$. Subtract $m_a c^2 = 2m_a m_b c^2/2m_b$ from both sides. The numerator becomes $(\sum m_f)^2 - (m_a + m_b)^2$, and

$$
K_\mathrm{th} = \frac{(\sum m_f)^2 - (m_a + m_b)^2}{2 m_b}\,c^2 .
$$ {#eq:cld-threshold}
:::

$K_\mathrm{th}$ is the **threshold energy** of the reaction: the least kinetic energy of the moving particle for which the reaction can happen. At the threshold, $M = \sum m_f$, and by @der:cld-not-sum the products rest in the centre-of-momentum frame. In the laboratory they move off together, with the momentum of $a$. Their kinetic energy is the price of conserving momentum.

::: example ex:cld-antiproton (The threshold of the antiproton)
*Problem.* A proton hits a proton at rest and makes an antiproton by $\mathrm{p} + \mathrm{p} \to \mathrm{p} + \mathrm{p} + \mathrm{p} + \bar{\mathrm{p}}$. The rest energy of a proton or an antiproton is $m_\mathrm{p} c^2 = \qty{938.272}{MeV}$. Find the threshold energy.

*Solution.* The two protons have $m_a = m_b = m_\mathrm{p}$, and the products have $\sum m_f = 4m_\mathrm{p}$. By @eq:cld-threshold,

$$
K_\mathrm{th} = \frac{16 m_\mathrm{p}^2 - 4 m_\mathrm{p}^2}{2 m_\mathrm{p}}\,c^2 = 6 m_\mathrm{p} c^2 = 6 \times \qty{938.272}{MeV} = \qty{5.630}{GeV} .
$$

*Check.* At the threshold the moving proton has $E_a = 7 m_\mathrm{p} c^2$, so $p_a c = \sqrt{49 - 1}\,m_\mathrm{p} c^2 = \qty{6500.5}{MeV}$. By @eq:cld-v-cm the centre-of-momentum frame moves at $\sqrt{48}/8 = 0.866$ times $c$, where $\gamma = 2$. The four products ride along at this speed, each with the energy $2 m_\mathrm{p} c^2$. Their total energy is $8 m_\mathrm{p} c^2$, the same as the total energy before the collision, $7 m_\mathrm{p} c^2 + m_\mathrm{p} c^2$.
:::

The answer to the Predict question is the third guess: six rest energies of the proton, not two. Of the \qty{5.630}{GeV}, only \qty{1.877}{GeV} becomes the mass of the new pair. The other \qty{3.753}{GeV} is the kinetic energy of the four particles that move off together.

## The antiproton at the Bevatron

The University of California built a proton accelerator at Berkeley with this threshold in view. The Bevatron gave protons up to \qty{6.2}{GeV} [@chamberlain1955]. On a target at rest that gives $Mc^2 = \qty{3.893}{GeV}$, a little more than the $4 m_\mathrm{p} c^2 = \qty{3.753}{GeV}$ that the reaction needs.

In 1955 Owen Chamberlain, Emilio Segrè, Clyde Wiegand and Thomas Ypsilantis sent the beam onto a copper target [@chamberlain1955]. The nucleons of copper move inside the nucleus, and a nucleon that moves toward the beam lowers the threshold somewhat below \qty{5.63}{GeV}. Magnets picked out negative particles of one momentum, \qty{1.19}{GeV}/$c$. Nearly all of them were negative pions. At one momentum, particles of different mass have different speeds. By @eq:emc-velocity a pion of that momentum moves at $0.9932c$ and an antiproton at $0.7853c$. Over 12 m the pion takes 40.3 ns and the antiproton 51.0 ns. Counters timed each particle over a measured path, and a Cherenkov counter that responds only to a narrow band of speeds confirmed it. The particles that passed every test had the mass of the proton, within the errors of the measurement.

## Colliders

On a fixed target much of the energy goes into moving the products along. Two beams that meet head-on avoid this. If they have equal energies $E$ and opposite momenta, the laboratory is the centre-of-momentum frame. Call the invariant mass of the colliding pair, times $c^2$, the energy $E_\mathrm{cm}$ in the centre-of-momentum frame. For two equal beams, and for a beam of energy $E_a$ on a target at rest,

$$
E_\mathrm{cm} = 2E , \qquad E_\mathrm{cm} = \sqrt{(m_a c^2)^2 + (m_b c^2)^2 + 2E_a m_b c^2} .
$$ {#eq:cld-ecm}

The second form comes from @der:cld-threshold. At high energy the term $2E_a m_b c^2$ dominates, and $E_\mathrm{cm}$ grows only as the square root of $E_a$. In a collider it grows in proportion to $E$.

A collider makes the antiproton with much less. The four products may rest in the laboratory, so each beam needs only $E = 2 m_\mathrm{p} c^2$: a kinetic energy of \qty{938}{MeV} for each beam, against \qty{5.630}{GeV} on a fixed target.

At high energy the gap is enormous. In 2011 the Large Hadron Collider gave its protons \qty{3.5}{TeV} each, so $E_\mathrm{cm} = \qty{7}{TeV}$ [@mccauley2017]. A single beam of \qty{3.5}{TeV} on protons at rest reaches only $E_\mathrm{cm} = \qty{81}{GeV}$, less than the mass of the Z. To reach \qty{7}{TeV} on a fixed target, @eq:cld-ecm asks for $E_a = \qty{2.6e7}{GeV}$. No machine on Earth gives that. Cosmic rays of such energy exist, but they are rare.

The Z shows the same thing for electrons. Its rest energy is \qty{91.188}{GeV} [@navas2024]. An electron collider makes it with beams of \qty{45.594}{GeV}. A positron beam on electrons at rest would need $E_a = \qty{8.1e6}{GeV}$, because the target electron is so light. @fig:cld-threshold compares the two kinds of machine.

::: figure fig:cld-threshold {fig=r1-09-threshold width=1 interactive=cld-threshold}
The energy $E_\mathrm{cm}$ in the centre-of-momentum frame against the kinetic energy of each proton beam, both on logarithmic axes. The upper line is a collider of two equal beams. The lower line is a beam on protons at rest. The dashed line marks $4 m_\mathrm{p} c^2 = \qty{3.753}{GeV}$, the threshold of the antiproton: the collider crosses it at \qty{0.938}{GeV}, the fixed target at \qty{5.63}{GeV}. The dots mark the Bevatron at \qty{6.2}{GeV} and the Large Hadron Collider of 2011 at \qty{3.5}{TeV}.
:::

Fixed targets are still in use. A block of metal holds far more nuclei in the path of a beam than a second beam does, so the collisions are many more. Beams of antiprotons, kaons, muons and neutrinos are made by sending protons onto targets. The choice depends on what the experiment needs: the highest $E_\mathrm{cm}$, or the most collisions.

::: check chk:cld-thresholds
1. An electron and a positron collide head-on, each with the energy \qty{1}{GeV}. What is $E_\mathrm{cm}$? What invariant mass is available for new particles?
2. A proton of kinetic energy \qty{10}{GeV} hits a proton at rest. Find $E_\mathrm{cm}$.
3. Why must a beam on a fixed target bring more kinetic energy than the rest energy of the new particles, while two equal beams in a collider need no more than that?
:::
