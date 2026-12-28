---
title: Three dimensions and angular momentum
---

::: figure fig:agm-opening {fig=q2-07-opening width=1}
Radio lines of cold carbon monoxide. Each red line stands at a measured frequency [@pickett1998]. The number above it is this frequency divided by the first one. Below: the molecule, one atom of carbon and one of oxygen, turns end over end.
:::

Between the stars there are clouds that are dark to the eye. Their gas is so cold that it gives no visible light. In 1970 three physicists pointed a radio telescope at such a place, near the great nebula in Orion. The telescope stood on Kitt Peak in Arizona, and the three were Robert Wilson, Keith Jefferts and Arno Penzias. They found a strong radio line at $\qty{115.27}{GHz}$ [@wilson1970].

The line belongs to carbon monoxide, CO. This molecule is a small dumbbell with an atom of carbon at one end and an atom of oxygen at the other. It has more lines, and @fig:agm-opening shows the first nine. Divide each frequency by the first one. You get 2.000, 3.000, 4.000, 4.999, and so on. The lines stand almost exactly at whole multiples.

What does the molecule do when it sends out such a line? It cannot be a jump of an electron, because the photon is much too weak. It has only $\qty{0.477}{meV}$. It is not the vibration either. One step of the vibration of this molecule takes $\qty{0.266}{eV}$, which is 557 times as much (@tbl:qho-levels). Something slower is going on: the molecule turns. When it sends out a photon, it turns more slowly than before.

A wheel can turn at any speed. A molecule seems to have a short list, and the list has a pattern. The pattern can tell us more than you may think. The energy of a turning body is its angular momentum squared, divided by $2I$ (@eq:rotational-kinetic-energy). In Bohr's rule for the atom the angular momentum was a whole number $l$ times $\hbar$. Then the energies go as $l^2$, that is 0, 1, 4, 9, 16. The steps between them are 1, 3, 5, 7, and these should be the ratios of the lines. The telescope finds 1, 2, 3, 4 instead, @fig:agm-two-ladders.

::: figure fig:agm-two-ladders {fig=q2-07-two-ladders width=1}
Which list of energies fits the lines? (a) If the angular momentum were $l\hbar$, the energies would be 0, 1, 4, 9 and 16 units. The steps would give lines at 1, 3, 5 and 7. (b) The energies 0, 2, 6, 12 and 20 give steps of 2, 4, 6 and 8. These have the measured ratios 1, 2, 3 and 4.
:::

Now go backwards. Steps in the ratio 1, 2, 3, 4 belong to the energies 0, 2, 6, 12, 20. These numbers are $0 \times 1$, $1 \times 2$, $2 \times 3$, $3 \times 4$, $4 \times 5$. So the square of the angular momentum is not $l^2$ but $l(l+1)$, in units of $\hbar^2$. Q1 used this rule and gave no reason for it. Where does the "plus one" come from? You will find it in this chapter, with nothing but three commutators and a ladder.

First we need room. A molecule turns in space, and all our wave functions so far lived on a line. Section 1 puts a particle into a box with three sides (@sec:agm-box). There you meet different states with the same energy, and you learn to count states by the billion. Section 2 makes operators of the three components of the angular momentum, and finds that they do not commute (@sec:agm-operators). Section 3 climbs from one state to the next until the ladder ends, and reads $l(l+1)$ from its last step (@sec:agm-ladder). Section 4 goes back to wave functions, now with angles, and shows why half numbers drop out for a molecule (@sec:agm-angles).

Then the pictures come. Section 5 draws the functions for each direction, the spherical harmonics (@sec:agm-harmonics). Section 6 asks for the distance, and turns a problem in space into one on a line (@sec:agm-radial). Section 7 returns to the telescope, measures a bond with it, and takes the temperature of a cloud (@sec:agm-molecule). Section 8 adds up states, tilts the axis, and sends a beam through two magnets (@sec:agm-sum). In the lab you find the stiffness of a molecule from fourteen radio lines (@sec:agm-carbon-monoxide-lab).

## Goals

After this chapter you can:

- write the Schrödinger equation in three dimensions, and split it when the box allows it;
- list the levels of a cube, and say how many states share each of them and why;
- estimate how many states lie below a given energy;
- write down the operators for the components of the angular momentum, and work out their commutators;
- explain with two small turns why these operators do not commute;
- say which parts of an angular momentum can be sharp together;
- derive the values $l(l+1)\hbar^2$ and $m_l\hbar$ with a ladder;
- find the chances for a component that is not sharp;
- use the angles $\theta$ and $\phi$, and tell why $m_l$ is a whole number for a particle in space;
- sketch the spherical harmonics up to $l = 2$, and find $l$, $|m_l|$ and the parity from their nodes;
- write the equation for the distance, and explain the centrifugal barrier;
- find the length of a bond from a radio line, and the temperature of a gas from two lines;
- say which steps light can cause in a molecule that turns, and why;
- find the chances behind a tilted magnet for $l = 1$.

## Prerequisites

From Chapter 2 you need the box (@eq:sst-box), and from Chapter 4 the ladder with its two operators (@eq:qho-step). From M1 you need the reduced mass (@eq:reduced-mass) and the effective potential (@eq:effective-potential). Chapter 6 is needed most: the rules for commutators (@eq:cmt-rules, @eq:cmt-product), common states (@thm:cmt-common) and the limit for two spreads (@thm:cmt-robertson). From mechanics you need the angular momentum of a particle (@eq:angular-momentum). Partial derivatives and the angles of a ball are in math3:N2.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. An electron sits in a cube. In the lowest level there is one state. How many different states have the energy of the second level?
2. You make the cube a little longer in one direction. What happens to the states that shared a level?
3. Take a book. Turn it by $10°$ about its long edge, then by $10°$ about its short edge. Now do it in the other order. How far apart are the two results: about $10°$, about $2°$, or not at all?
4. Can all three components of an angular momentum be sharp at the same time?
5. A component of an angular momentum has its largest possible value, $2\hbar$. Is the length of the whole arrow $2\hbar$ too?
6. A molecule has $l = 1$, and another one of the same kind has $l = 2$. How much more energy of turning has the second one: twice, three times or four times as much?
7. The component along $z$ is $\hbar$ for sure, and $l = 1$. Someone measures the component along $x$. Which results can come out?
8. An electron runs around a ring. Why do only whole numbers of waves fit?
9. A particle has the angular momentum zero along $z$, for sure, and $l = 1$. In which direction do you find it most often: along $z$, or at a right angle to it?
10. A molecule turns faster. Does its bond get longer, and could you notice it?
