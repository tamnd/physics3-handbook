---
title: Light and Doppler
---

::: figure fig:dop-opening {fig=r1-10-opening width=1}
A lamp of green light, \qty{532}{nm} in its own frame, moves to the right at $0.2c$ along a straight line past an observer below it. Each dot is a place on the line from which the lamp sends light that reaches the observer, and its colour is the wavelength that the observer receives. The three thin lines carry light sent at $30°$, $90°$ and $150°$ to the motion, which arrives at \qty{449}{nm}, \qty{543}{nm} and \qty{637}{nm}. Light from the left end of the row arrives at \qty{440}{nm}, at the violet end of the spectrum, and light from the right end arrives red, at \qty{646}{nm}. The light sent from straight above the observer arrives at \qty{543}{nm}, longer than \qty{532}{nm}, though the lamp then moves neither toward the observer nor away.
:::

A lamp passes you on a straight road at a fifth of the speed of light (@fig:dop-opening). In its own frame it gives green light of \qty{532}{nm}. While it comes toward you, its light reaches you bluer than that, and while it moves away, redder. Sound does the same: the horn of a passing car drops in pitch. So far nothing seems new.

Now look at the light that the lamp sends from the point straight above you. At that moment the lamp moves across your line of sight. It comes no closer and goes no farther, and sound from such a point would keep its pitch. The light arrives at \qty{543}{nm}, two percent longer than the light that left. The clock of the lamp runs slow in your frame (@eq:tdl-dilation), and the light is a clock: each wave crest is one tick.

The shift of a lamp that crosses your view is small, and the shifts of the light coming and going are large. To see the small one, you must cancel the large ones. In 1938 Herbert Ives and G. R. Stilwell did it with atoms of hydrogen moving through a tube, and their result is the first measurement of the slow clocks of moving atoms [@ives1938].

How does the frequency of light change with the speed and the direction of its source? Why does the light of a fast source bunch forward, like the beam of a headlight? And what did Ives and Stilwell see in 1938? This chapter answers the questions with the four-momentum of the photon. It finds the Doppler factor along the line and at any angle, and the aberration of light. It then turns to the experiment of 1938 and its modern versions (@sec:dop-ives-stilwell), and to the redshifts of quasars and the jets that seem to move faster than light (@sec:dop-astronomy). A lab works with the signals of navigation satellites (@sec:dop-gnss-lab).

The chapter uses the rate of the signals between two frames (@eq:twn-signal-rate), the boost of a four-vector (@eq:fvc-boost) and the relation of energy and momentum, which gives $E = pc$ for a particle without mass (@eq:emc-relation).

## Goals

After this chapter you can:

- derive the Doppler factor of light along the line of motion, from the signals of Chapter 6 and from the four-momentum of a photon, and tell it from the shift of sound;
- derive the Doppler factor at any angle, and compute the transverse Doppler effect as time dilation;
- find the angle at which a moving source shows no shift;
- derive the aberration of light, and compute the cone into which a fast source sends half of its photons;
- read the shifts of the lines in the experiment of Ives and Stilwell as a test of time dilation;
- compute the apparent speed of a jet across the sky, and explain why it can exceed $c$;
- read the Doppler shift of a navigation satellite from a phone, and compare it with the speed of the satellite.

## Are you ready?

This chapter uses the signals of Chapter 6 and the four-momentum of Chapters 7 and 8. Try the questions. If an answer is wrong, read @sec:twn-signals, @sec:fvc-four-momentum and @sec:emc-relation again.

::: check chk:dop-ready
1. Find $\kappa = \sqrt{(1 + \beta)/(1 - \beta)}$ at $\beta = 0.6$ and at $\beta = 0.8$.
2. A photon has the energy \qty{2}{eV}. Find its momentum times $c$, and its frequency with $h = \qty{4.1357e-15}{eV.s}$.
3. A frame $S'$ moves at $0.6c$ along $x$. In $S$ a particle has $E = \qty{10}{GeV}$, $p_x c = \qty{6}{GeV}$ and $p_y c = \qty{8}{GeV}$. Find $E'$, $p'_x c$ and $p'_y c$.
4. A train moves at \qty{30}{m/s} toward you, and its horn sounds at \qty{440}{Hz}. The speed of sound is \qty{343}{m/s}. Which frequency do you hear?
:::

## Predict

A lamp moves at $0.6c$ past you. Take the light that it sends from the point of its path nearest to you, where it moves straight across your line of sight. At that point the lamp neither approaches nor recedes. Before you read on, guess the colour of that light when it reaches you: the colour of the lamp, a redder one, or a bluer one? Write down a guess and a reason. @sec:dop-any-angle answers the question.
