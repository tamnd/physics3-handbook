---
title: Scattering and tunnelling in one dimension
---

::: figure fig:tnl-opening {fig=q2-03-opening width=1}
The half-life for alpha decay against the energy of the decay, for 82 nuclei from polonium on with even numbers of protons and of neutrons. One step of the grid upwards is a factor of a million. The masses are from AME2020 [@wang2021], the half-lives from NUBASE2020 [@kondev2021].
:::

A piece of thorium lies in a drawer. Its nuclei send out alpha particles, but so rarely that half of the thorium lasts for 14 billion years. Another nucleus, polonium 212, does the same thing. Half of a sample of it is gone after $\qty{0.3}{\micro s}$.

The two alpha particles are alike. They leave their nuclei with energies that differ only by a factor of 2.2. The half-lives differ by a factor of $10^{24}$. @fig:tnl-opening shows that this is no accident of two nuclei. Over the whole band, a little more energy means a far shorter life. How can so small a change in energy make so large a change in time?

In 1928 George Gamow found the answer in the Schrödinger equation [@gamow1928]. Around the nucleus stands a hill of potential energy, and its top lies far above the energy of the alpha particle. A ball with this energy would stay inside for ever. A wave reaches a little into the hill, and on the far side a tiny part of it runs away.

In Chapter 2 such a tail joined two wells. In this chapter nothing holds the particle on the far side. It comes from far away, meets a change of the potential energy, and goes on or turns back. We want to know how often each of the two happens.

Section 1 starts with one step up or down. A beam of electrons splits there, even when every electron has enough energy to go on (@sec:tnl-step). In Section 2 the step is too high. All electrons come back, but they have been inside (@sec:tnl-under-the-step). Section 3 cuts the high step off behind, and some electrons come out on the far side (@sec:tnl-barrier). Section 4 looks at energies where a barrier lets everything through, and where two barriers in a row stop less than one (@sec:tnl-resonances).

With this the second half of the chapter goes out into the world. Section 5 treats barriers of any shape (@sec:tnl-any-barrier). Section 6 climbs the hill around the nucleus and comes back to the thorium in the drawer (@sec:tnl-alpha). Section 7 uses the tail of an electron to see single atoms (@sec:tnl-microscope), and Section 8 follows a packet through a barrier (@sec:tnl-packets). In the lab of Section 9 you see light cross a gap that it should not cross (@sec:tnl-prism-lab).

## Goals

After this chapter you can:

- compute from the currents how many particles a step sends back;
- say why a particle can turn back at a place where its potential energy drops;
- derive the exact transmission of a square barrier, and say when the short form $16(E/U_0)(1 - E/U_0)\,e^{-2\kappa a}$ is good enough;
- find the energies at which a barrier or a well lets all particles pass;
- compute the tunnelling through any smooth barrier with an integral, and explain with it the half-lives of @fig:tnl-opening;
- estimate how the current of a tunnelling microscope changes with the distance;
- see light tunnel across a gap thinner than a wavelength.

## Prerequisites

You need the probability current of a beam (@sec:wfn-current) and the finite well with its tails (@sec:sst-finite-well). From M2 you need the reflection of a wave where two ropes join (@sec:trw-reflection). The coat of a lens from E3 (@sec:ifr-films) helps in Section 4, but you can read the section without it. The mathematics is complex numbers, the functions $\sinh$ and $\cosh$, and two equations with two unknowns.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. An electron flies slowly towards a place where its potential energy suddenly drops. A ball at the edge of a table would roll on and fall. Does the electron always go on?
2. A beam of electrons meets a step of potential energy that is higher than their energy. All of them come back. Is there ever an electron behind the edge?
3. Of 10 000 electrons, 235 get through a certain barrier. You make the barrier twice as thick. How many get through now: about 118, about 6, or about 1?
4. Does an electron lose energy on its way through a barrier?
5. An electron has more energy than the top of a barrier. Does it always get across?
6. One barrier lets 8 of 100 electrons pass. You put a second one like it behind the first. Can the two together let more than 8 of 100 pass?
