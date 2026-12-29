---
title: Electromagnetism and relativity
---

::: figure fig:emr-opening {fig=r1-11-opening width=1}
A positive charge $q$ beside a long straight wire that carries the current $I$ to the right, drawn in two frames. The dots in a row stand for the positive ions of the wire, and the open circles for its free electrons. (a) The frame of the wire. The ions are at rest, the electrons drift to the left, and the two rows have the same spacing, so the wire is neutral. The charge moves to the right at the speed $u$. The current makes the magnetic field $\mathbf{B}$, and the magnetic force $\mathbf{F}$ on the charge points toward the wire. (b) The frame of the charge. The ions move to the left at $u$, and the electrons move to the left faster. The electrons are closer together than the ions, so the wire has a net negative charge. Its electric field $\mathbf{E}'$ pulls the charge, now at rest, toward the wire with the force $\mathbf{F}'$. The difference of the spacings is drawn far larger than it is.
:::

Two long parallel wires that carry currents in the same direction pull on each other (E1, @sec:bsv-parallel-wires). Each wire is neutral, with as much negative charge as positive charge on each length. In a copper wire of one square millimetre that carries one ampere, the free electrons drift at \qty{7.4e-5}{m/s}, less than a tenth of a millimetre each second (@ex:cur-drift-copper). Yet two such wires, a metre apart, pull on each other with the force \qty{2e-7}{N} on each metre (@eq:bsv-parallel-force). Until 2019 this force defined the ampere.

E1 calls this force magnetic, and it gives the magnetic field its own law. Chapter 2 met a puzzle in that division (@sec:pst-postulates). A magnet that moves toward a coil and a coil that moves toward a magnet give the same current. Yet the theory told the two cases in different words: an electric field in one, a magnetic force in the other. Einstein took the asymmetry as a sign that the two fields are not separate things.

Look at a charge beside a wire with a current, from the frame in which the charge is at rest (@fig:emr-opening). There it feels no magnetic force, since it does not move. If it still accelerates toward the wire, the cause in that frame must be an electric field, and the wire must carry a charge. Length contraction gives that charge. The rows of ions and of electrons move at different speeds in the frame of the charge, so they contract by different amounts. For a charge that moves at \qty{1e6}{m/s} beside the copper wire above, the difference is $8 \times 10^{-16}$ of the charge of either row. It is felt because a wire holds a huge charge of each sign: each metre of the copper wire above has \qty{1.4e4}{C} of free electrons.

Why is a wire that is neutral in one frame charged in another? What is the field of a charge that moves at nearly the speed of light? How do the electric and magnetic fields change from one frame to another, and what do all observers agree on? This chapter answers these questions with the tools of Chapters 3 and 4. It finds the force on a charge beside a wire in two frames, the field of a moving charge, and the rule that transforms $\mathbf{E}$ and $\mathbf{B}$ for a boost. It then finds the two quantities of the field that all frames share, and a lab sees Einstein's magnet and coil.

The chapter uses length contraction (@eq:tdl-contraction), the addition of velocities (@eq:lrt-add) and the product rule of the factors $\gamma$ (@eq:fvc-gamma-product). From E1 it uses the field of a line of charge (@eq:gau-line), the field of a long wire (@eq:bsv-wire), the Lorentz force (@eq:mag-lorentz) and the speed of light $c = 1/\sqrt{\mu_0\varepsilon_0}$ (@eq:emw-c).

## Goals

After this chapter you can:

- explain the magnetic force on a moving charge near a current as an electric force in the frame of the charge, and compute the charge of the wire in that frame;
- explain why a drift of a fraction of a millimetre each second gives a force that you can feel;
- compute the electric field of a charge in uniform motion, and describe how it flattens at high speed;
- transform the electric and magnetic fields for a boost;
- compute the two invariants of the field, and use them to tell what no change of frame can do;
- see the magnet and the coil of Einstein in a lab, and compare the voltages with the rule of the fields.

## Are you ready?

This chapter uses the fields of a line of charge and of a wire from E1, and the length contraction and velocity addition of Chapters 3 and 4. Try the questions. If an answer is wrong, read E1, @sec:gau-symmetry and @sec:bsv-biot-savart, or @sec:tdl-length-contraction and @sec:lrt-velocities, again.

::: check chk:emr-ready
1. A long straight line carries the charge \qty{2.0e-9}{C/m}. Find its electric field \qty{5.0}{cm} away.
2. A long straight wire carries \qty{5.0}{A}. Find its magnetic field \qty{2.0}{cm} away. A proton passes that point at \qty{2.0e5}{m/s}, parallel to the wire. Find the size of the magnetic force on it.
3. Beads sit \qty{1.0}{mm} apart on a string at rest. How far apart are they in a frame in which the string moves along its length at $0.6c$? How many beads are there on each metre in that frame?
4. In the frame $S$ a particle moves at $0.8c$ along $x$. Find its velocity in a frame that moves at $0.6c$ along $x$.
:::

## Predict

A long wire with a current is neutral, and a charge at rest beside it feels no force. Now hold the charge and walk along the wire at the drift speed of its electrons, in their direction. In your frame the electrons are at rest and the ions move. Before you read on, guess: does the charge in your hand feel a force from the wire? If it does, does it pull toward the wire or push away? Write down a guess and a reason. @sec:emr-wire answers the question.
