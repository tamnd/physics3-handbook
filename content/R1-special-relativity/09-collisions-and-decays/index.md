---
title: Collisions and decays
---

::: figure fig:cld-opening {fig=r1-09-opening width=1}
The invariant mass of the two muons in each of 100 000 events that the CMS detector recorded in 2011, in collisions of protons at \qty{7}{TeV} [@mccauley2017]. Each bin is 2.3 percent wider than the one before it, and both axes are logarithmic. Peaks stand at the masses of the omega, the phi, the J/ψ, the ψ(2S), the Υ states and the Z. Triggers for two muons chose the events. They made the broad hump between \qty{10}{GeV} and \qty{20}{GeV}, and the heights of the peaks are not the rates at which the particles are made.
:::

In 2011 the Large Hadron Collider at CERN brought protons into collision head-on, each with an energy of \qty{3.5}{TeV}. The CMS detector, built around one of the points where the beams cross, recorded the tracks of the particles that flew out. In some events two muons came out, one positive and one negative. For each such pair the energies and the momenta of the two muons give one number, the mass of the pair:

$$
Mc^2 = \sqrt{(E_1 + E_2)^2 - |\mathbf{p}_1 + \mathbf{p}_2|^2 c^2} .
$$

CERN has made 100 000 of these events public [@mccauley2017], and @fig:cld-opening sorts them by $M$.

Between the peaks the counts change slowly, bin by bin. These pairs did not come from one particle, and their spread over $M$ shows mostly which events the triggers kept. At a few values of $M$ the count jumps. Near \qty{3.10}{GeV} one bin holds 5027 events, about twenty times as many as the bins below the peak, and there are clear peaks near \qty{9.46}{GeV} and \qty{91.2}{GeV}. Each peak is a particle that decayed into the two muons. These particles live too briefly to leave a track. The Z lives about $2.6 \times 10^{-25}$ s [@navas2024]; even at the speed of light it would go less than a tenth of the radius of a proton. Nobody sees the Z. Its mass is read from its daughters.

Not every pair of muons was kept. CERN chose events with two muons of opposite charge whose mass lay between \qty{0.3}{GeV} and \qty{300}{GeV}, from a stream that triggers for two muons had filled. The triggers favour some masses over others. So the heights of the peaks tell how often the triggers kept such pairs, not how often the collisions make the particles.

How can the mass of a particle that leaves no track be read from its daughters? Why does a particle of a given mass decay into daughters of fixed energies? And what energy must a machine give its beams to make a particle of a given mass? This chapter answers these questions with the energy and the momentum of Chapter 8. It also derives the Compton shift in a few lines, and it ends with a lab that reads the masses of the J/ψ and the Z from the CMS events.

The chapter uses the norm of the four-momentum (@eq:fvc-p-norm), its conservation (@der:fvc-conservation), the norm of a sum (@eq:fvc-pair-norm) and the relation of energy and momentum (@eq:emc-relation).

## Goals

After this chapter you can:

- compute the invariant mass of a system of particles from their energies and momenta, and explain why every frame finds the same value;
- show that the invariant mass of a system is at least the sum of the masses of its parts, and find the frame in which the system has no momentum;
- find the energies and the momenta of the products of a two-body decay at rest;
- carry a decay into a frame in which the parent moves, and find the range of the energies of the products;
- compute the threshold energy of a reaction on a fixed target and in a collider, and explain why colliders reach higher masses;
- derive the Compton formula from four-momenta and apply it to any target at rest;
- relate the width of a peak to the lifetime of the particle, and tell it from the width that the detector adds;
- find a peak in the CMS data, take off the background under it, and give its centre with an uncertainty from the counts.

## Are you ready?

This chapter uses the four-momentum from Chapter 7 and the relation of energy and momentum from Chapter 8. Try the questions. If an answer is wrong, read @sec:fvc-four-momentum, @sec:fvc-invariants and @sec:emc-relation again.

::: check chk:cld-ready
1. A proton, of rest energy \qty{938.272}{MeV}, has the kinetic energy \qty{2}{GeV}. Find its energy and its momentum.
2. A particle has $E = \qty{5}{GeV}$ and $pc = \qty{3}{GeV}$. Find its mass.
3. A frame $S'$ moves at $0.6c$ along $x$. In $S$ a particle has $E = \qty{10}{GeV}$ and $p_x c = \qty{8}{GeV}$. Find $E'$ and $p'_x c$, and check that the mass is the same in both frames.
4. Two photons of \qty{1}{MeV} each fly in opposite directions. Find their total energy and their total momentum.
:::

## Predict

A proton from an accelerator hits a proton at rest. To make an antiproton, the reaction $\mathrm{p} + \mathrm{p} \to \mathrm{p} + \mathrm{p} + \mathrm{p} + \bar{\mathrm{p}}$ must create the rest energy of two protons, \qty{1.877}{GeV}. Before you read on, guess the kinetic energy that the moving proton needs: \qty{1.877}{GeV}, twice that, or more? Write down a guess and a reason. @sec:cld-thresholds answers the question.
