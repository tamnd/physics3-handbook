---
title: The harmonic oscillator
---

::: figure fig:qho-opening {fig=q2-04-opening width=1}
The light that warm carbon monoxide takes out of an infrared beam. The band is computed from the measured constants of the molecule at $\qty{300}{K}$ [@huber1979]. The arrow marks the step of the swing. The many thin lines come from the turning of the molecule, which changes in the same moment.
:::

A molecule of carbon monoxide is a carbon atom and an oxygen atom, held together like two balls on a spring. Shine infrared light through the gas. Most of the light passes as if nothing were there. Only near the wave number $\qty{2143}{cm^{-1}}$ something is missing, @fig:qho-opening.

A photon of this light carries $\qty{0.27}{eV}$. The two atoms take it and swing more strongly. A ball on a spring can take any energy, a little push or a large one. The molecule takes one step of $\qty{0.27}{eV}$, and the next step has nearly the same size. For its swing it takes no smaller parcel of energy at all.

There is a second riddle. Cool the gas as far as you like. A ball on a spring comes to rest at last. The two atoms never do, not even at absolute zero. How do we know, and what keeps them moving?

In Chapter 2 a computer found the levels of a spring, and they stood at equal distances. No one had told it to do that. In this chapter we find out why. The answer reaches far beyond one molecule, because almost everything that can swing a little is a spring.

Section 1 explains this claim, and finds the spring of carbon monoxide (@sec:qho-everywhere). Section 2 writes the Schrödinger equation without a single unit in it. The lowest state then comes out in two lines (@sec:qho-equation). Section 3 finds all other levels with a power series that has to end (@sec:qho-series). Section 4 looks at the states one by one and compares them with a ball on a spring (@sec:qho-states).

Then we look at the same spring from another side. Section 5 finds the levels a second time, with two operators that lead up and down a ladder (@sec:qho-ladder). Section 6 takes mean values from the ladder, and the rule for the light that a molecule can take (@sec:qho-means). Section 7 makes a wave that swings like a ball (@sec:qho-coherent). Section 8 returns to the real molecule. There the steps shrink, and the ladder has an end (@sec:qho-molecules). In the lab you find the spring of carbon monoxide from its levels, and you build a molecule from two bottles (@sec:qho-molecule-lab).

## Goals

After this chapter you can:

- find the frequency of small swings about the minimum of any potential energy;
- say which length and which energy belong to a spring, before you solve anything;
- explain why nothing on a spring can be at rest, and what measurements show it;
- solve the oscillator with a power series, and say why only some energies give a state;
- sketch the first states and compare a high state with a ball on a spring;
- climb up and down the levels with the ladder operators, and take mean values from them without an integral;
- say what a coherent state is, and why a gram on a spring swings although it is a wave;
- find the frequency, the anharmonicity and the depth of the well of a molecule from its lowest steps;
- predict the band of a heavier isotope.

## Prerequisites

From Chapter 2 you need the stationary states (@sec:sst-one-energy), the rules of shape (@sec:sst-shape) and the tails of the finite well (@sec:sst-finite-well). The second half of the chapter uses the operator of the momentum (@eq:wfn-p-operator) and sums of states (@eq:sst-sum). From M1 you need small swings about a minimum (@eq:small-oscillation) and the reduced mass (@def:reduced-mass), and from M2 the block on a spring (@eq:sho). The mathematics is the Taylor series (math3:N1) and patience with a power series, which we build step by step.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. You put a quantum particle on a spring. Can it have any energy you like?
2. In a gas of carbon monoxide you replace every carbon atom by the heavier carbon 13. The spring between the atoms stays the same. Do the steps of energy grow, shrink or stay?
3. In a box the levels move apart as the energy grows. What do they do on a spring: move apart, move together, or keep their distance?
4. Can the two atoms of a molecule be at rest if the gas is cold enough?
5. A ball on a spring is most often found near the ends of its swing. Where is a quantum particle in its lowest state most often found?
6. A ball with a given energy never gets farther out than a certain point. Do you ever find a quantum particle with the same energy beyond it?
7. A gram on a spring swings to and fro. Is there a wave that does the same and keeps its shape?
8. You know the two lowest steps of a molecule. Can you say how much energy breaks it?
