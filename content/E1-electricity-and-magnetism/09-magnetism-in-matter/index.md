---
title: Magnetism in matter
---

::: figure fig:mmt-opening {fig=e1-09-opening width=1}
(a) A drinking straw balanced on a pin, with a grape on each end, seen from above. A stack of four disc magnets comes close to one grape, and the grape moves away from it; the dashed outline shows the straw after it turns. (b) The same stack lifts an iron nail. The drawing is to scale.
:::

Hold a strong magnet near an iron nail and the nail jumps to it. Hold it near a copper coin and nothing seems to happen. Now balance a drinking straw on a pin, put a grape on each end, and bring the magnet close to one grape. The grape moves slowly away, as @fig:mmt-opening shows. A grape is mostly water, and the magnet pushes water away. A magnet does not only pull iron: it acts on all matter, but on most matter so weakly that you need a quiet balance to see it.

So why does a magnet pick up iron but not copper, and why does a grape move away from a strong magnet? The answer is in the atoms. The electrons of an atom move, and moving charge is a current. Chapters 7 and 8 showed that a current makes a magnetic field and that a field acts on a current. So an atom can act as a current loop of atomic size, a small magnet, and a piece of matter holds about $10^{23}$ atoms. What a magnet does to the matter depends on how the atoms respond to its field. In water they have no moment of their own, and the field gives them a small one that points against it. In aluminium the field turns small magnets along it a little. In iron they line up with it and with each other.

This chapter takes the step from the atoms to the bulk. It defines the magnetization $\mathbf{M}$, the magnetic moment per volume, shows that a magnetized body acts exactly as a set of currents on its surface, and introduces the field $\mathbf{H}$, which depends only on the currents that we control. Then it sorts matter into three kinds by its response: diamagnetic, paramagnetic and ferromagnetic.

## Goals

After this chapter you can:

- model an atom as a current loop with a magnetic moment, relate the moment to the angular momentum, and say where this classical model fails;
- compute the field of a magnetic dipole and say how fast it falls with distance;
- define $\mathbf{M}$, the bound current, $\mathbf{H}$, $\chi_m$ and $\mu_r$, and compute the fields in a long rod of matter in a solenoid;
- tell dia-, para- and ferromagnetism apart by the sign and the size of $\chi_m$ and by the effect of temperature;
- estimate the force of a magnet on a grape, and the field that lifts a frog;
- read a hysteresis loop: the remanence, the coercive field and the energy lost in each cycle;
- measure the moment of a disc magnet with a phone from the $1/r^3$ fall of its field.

## Are you ready?

This chapter uses the magnetic field of a current, the force and the torque of a field on a current loop, and Ampère's law, from Chapters 7 and 8. It also uses the field of an electric dipole from Chapter 2. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:mmt-ready
1. A circular loop of radius $\qty{2.0}{cm}$ carries the current $\qty{3.0}{A}$. What is its magnetic moment, and in which direction does it point? (Chapter 7)
2. A long solenoid has 800 turns on a length of $\qty{0.40}{m}$ and carries $\qty{0.50}{A}$. What is the field inside it? (@sec:bsv-ampere)
3. What is the field on the axis of a circular loop of radius $a$ with the current $I$, at the distance $z$ from its centre? (@sec:bsv-biot-savart)
4. A magnetic moment $\mathbf{m}$ sits in a uniform field $\mathbf{B}$. What is its energy, and in which direction does the field turn it? (Chapter 7)
5. Far from an electric dipole, how does the size of its field change when the distance doubles? (Chapter 2)
:::

## Predict

@fig:mmt-predict shows five small objects that hang on threads above the north pole of a strong magnet: an iron paper clip, a copper coin, a ball of aluminium foil, a grape and a gold ring.

::: figure fig:mmt-predict {fig=e1-09-predict}
Five objects on threads above the north pole of a strong magnet: an iron paper clip, a copper coin, a ball of aluminium foil, a grape and a gold ring.
:::

Before you read on, write down for each object: does the magnet pull it, push it, or do nothing? Which of the five moves the most? Would your answer change for the south pole? @sec:mmt-dia-para answers the questions for the four weak cases, and the section on ferromagnetism in the second part of the chapter answers them for iron.
