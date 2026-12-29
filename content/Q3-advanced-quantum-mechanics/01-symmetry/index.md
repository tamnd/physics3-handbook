---
title: Symmetry in quantum mechanics
---

::: figure fig:sym-opening {fig=q3-01-opening width=1}
A decay and its mirror image. (a) Nuclei of cobalt that spin in one sense, drawn as one ball and seen from the side. The length of each thin arrow shows how many electrons leave in this direction. Most of them leave against the spin $\mathbf{I}$. (b) The image in a mirror (double line) spins in the other sense, so its spin points the other way. In the image most electrons leave along the spin. No one has ever seen cobalt decay like (b). The lengths are calculated for electrons with 0.6 times the speed of light.
:::

A friend shows you a short film of a heavy pendulum. It swings only a few times. "I may have played a trick," they say. "Perhaps I filmed it in a mirror, or perhaps the film runs backwards. Can you tell?" You look at every detail, and you cannot. A pendulum in a mirror moves as a pendulum may move, and so does a pendulum in a film that runs backwards.

Until 1956 nearly every physicist believed that this holds for all of nature. Whatever you see in a mirror could happen in front of it too. Then Tsung-Dao Lee and Chen-Ning Yang looked for the evidence. They found that nobody had ever tested this for the force that makes nuclei decay [@lee1956]. Chien-Shiung Wu and her colleagues made the test with cobalt, cooled to a hundredth of a degree above absolute zero [@wu1957]. The film of this decay looks wrong in the mirror, @fig:sym-opening.

So a symmetry is not a matter of taste, and it is not true by itself. It is a statement about a law of nature, and an experiment can prove it wrong. But where a symmetry holds, it is the strongest tool that you have. It tells you which quantities stay constant, which levels share an energy, and which integrals are zero. For all this you need not solve a single equation.

You have used this tool in Q2 many times, one case after the other. A mirror gave you even and odd states, a shift gave you the momentum, and a turn gave you the angular momentum. This chapter asks what these cases have in common. Section 1 says what a symmetry is, with two tests that a change of states must pass (@sec:sym-what). Section 2 looks for the operators that pass the first test. There are two kinds, and the second kind puts a star on every number (@sec:sym-operators). Section 3 shows that there is no third kind (@sec:sym-wigner). In Section 4 you put a large change together from many small ones. Behind each family of changes you find a quantity that you can measure (@sec:sym-steps). Section 5 is about the mirror. It tells you at a glance which integrals are zero, and which arrows do not turn round when all of space does (@sec:sym-parity).

## Goals

After this chapter you can:

- say what a symmetry of a system is, and test whether a change is one;
- tell from a table of numbers whether an operator is unitary;
- calculate with an operator that puts a star on every number;
- say what the theorem of Wigner states, and prove it for a system with two states;
- build a shift, a turn and a step in time from many small steps;
- find the conserved quantity that belongs to a symmetry;
- find levels that share an energy, without solving an equation;
- say which quantities change their sign when space is turned inside out, and which do not;
- use parity to find integrals that are zero, and to split a large table into two small ones.

## Prerequisites

You need the rules of quantum mechanics from Q2: states, brackets and probabilities (@law:brk-rules), and matrices with their eigenvalues (@sec:brk-observables). You should know what a unitary matrix is (@eq:brk-unitary) and how a commutator gives a conserved quantity (@sec:cmt-conserved). The examples use the ball of directions of a spin (@fig:spn-ball) and the turn of a spin (@eq:spn-turn). They also use the parity of the states of an atom (@eq:agm-parity). Axes in a mirror and pseudovectors come from F4 (@sec:tns-invariants).

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. You sit in a laboratory without windows. During the night somebody has turned the whole building by $30°$. Can you find it out with a pendulum? With a compass?
2. Three equal atoms sit at the corners of a triangle with equal sides. In how many ways can you put the triangle onto itself?
3. You take a wave function and put a star on every number. An electron is running to the right. What does it do after this change?
4. You want a device that turns every spin into its opposite, whatever its direction is. Can you build it?
5. You know what an operator does in a tiny step. Do you also know what it does in a large one?
6. An electron moves around a ring of three equal atoms. It has three levels. How many different energies do you expect?
7. All of space is turned inside out, so that each point $\mathbf{r}$ goes to $-\mathbf{r}$. A wheel turns to the left. In which sense does it turn afterwards?
8. A table with 8 rows and 8 columns belongs to a system with a mirror. How much smaller can you make the problem before you start?
