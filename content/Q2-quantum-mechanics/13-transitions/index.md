---
title: Time-dependent perturbation theory
---

::: figure fig:tdp-opening {fig=q2-13-opening width=1}
A resonance of the nucleus of lithium 7. (a) The way of the molecules. The magnets A and B bend the beam in opposite directions. In the middle a wire loop pushes the nuclei with a field that changes direction 5.585 million times each second. (b) The beam that reaches the detector, against the steady field in the middle, in percent. The points are read from the paper of 1939 [@rabi1939].
:::

In 1938 Isidor Rabi and his group in New York sent a thin beam of molecules through three magnets. The first magnet bent the beam to one side, and the last one bent it back onto a detector. In the middle they put a loop of wire. A current ran to and fro in it, some millions of times each second. It made a weak field that pushed the nuclei in the molecules.

For most settings the push did nothing. Then they changed the steady field in the middle by about 1 percent, and more than a third of the beam was gone, @fig:tdp-opening. One step further, and everything was as before.

The missing molecules had not been stopped. Their nuclei had turned over. A turned nucleus is bent the wrong way by the last magnet, and its molecule misses the detector. The weak field had done this, but only at one place on the scale. There the rhythm of the push fits the levels of the nucleus: $\hbar\omega$ is their distance.

You know that light with the energy $\hbar\omega$ can lift an atom from one level to the next. You have used this rule since Q1, and nobody has told you why it holds. So far every operator $\hat{H}$ in this book stood still in time. In such a world a state with a sharp energy keeps it for ever. Nothing ever jumps. This chapter lets $\hat{H}$ change.

It begins with two states and a steady coupling (@sec:tdp-two-states). Then the coupling gets a rhythm, and you can follow the state exactly (@sec:tdp-rabi). From this comes the shape of the curve above (@sec:tdp-resonance), and the art of turning a state by a chosen angle (@sec:tdp-pulses). The best clocks work in this way.

The second half is about pushes that are too weak to do much. One integral gives the small chance of a change (@sec:tdp-first-order). If there are many final states, the small chances add up to a steady rate (@sec:tdp-golden-rule). With this rule you can say which light an atom takes and gives (@sec:tdp-light), and how an excited state dies away (@sec:tdp-decay). In the lab two pendulums on one string obey the same formula as the nuclei (@lab:tdp-pendulums).

## Goals

After this chapter you can:

- follow a system with two states and a steady coupling;
- use the Rabi formula for a push with a rhythm, and say where it comes from;
- read the width of a resonance, and connect it with the time of the push;
- choose a pulse that turns a state over, or halfway;
- find the small chance of a transition from an integral, and say when you may trust it;
- use Fermi's golden rule, and name its limits;
- tell which transitions light can cause, and calculate the lifetime of the state 2p of hydrogen.

## Prerequisites

Chapter 9 is the most important one. You need the ball of the spin states (@fig:spn-ball) and the table with a number and an arrow (@eq:spn-values). You also need the turn of a spin in a field (@eq:spn-precession, @eq:spn-angle). From Chapter 5 you need the state as a list of numbers and its change in time (@eq:brk-evolution). Chapter 11 gave you the idea of a small term (@eq:ptb-split). For light you need the states 1s and 2p (@eq:hyd-ground), the selection rule of the turning molecule (@sec:agm-molecule), and the width of a line (@eq:cmt-line). Two coupled pendulums are treated in M2 (@eq:cpl-beat-energy). Systems of linear differential equations are in math3:N4.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. Two equal pendulums hang on one slack string. You push one of them. Later it stands still, and the other one swings. Now you make one pendulum a little longer. Does the energy still go over completely?
2. A field with the right rhythm turns a nucleus over. You make this field twice as strong and leave it on for the same time. How is the nucleus left at the end?
3. A push has the wrong rhythm. You wait much longer. Does the state turn over in the end?
4. You want to know the frequency of a resonance as exactly as possible. Do you push hard and briefly, or gently and for a long time?
5. A slow push changes a particle in its ground state, and then it goes back to zero. A sudden push of the same strength does the same. Which one is more likely to leave the particle excited?
6. An atom has been in an excited state for ten of its lifetimes. Is it more likely than a fresh one to decay in the next nanosecond?
