---
title: Sources of the field
---

::: figure fig:bsv-opening {fig=e1-08-opening width=1}
(a) Iron filings on a card round a long straight wire that goes through the card at right angles. Each filing lines up with the field, and the filings make circles round the wire. (b) The field lines of a short coil of four turns, cut along its axis, computed from the Biot-Savart law. A dot in a circle is a wire with its current out of the page, and a cross in a circle a wire with its current into the page. Inside the coil the lines are close together and nearly straight. Outside they spread and go round to the other end. The lines of the field do not start or end anywhere: each one closes on itself.
:::

Put a long straight wire through a hole in a card, sprinkle iron filings on the card, and send a current of a few amperes through the wire. When you tap the card, the filings line up in circles round the wire. Each small piece of iron turns along the magnetic field at its place, so the circles show the shape of the field. Wind the wire into a coil and do it again. Now the filings run in nearly straight lines through the inside of the coil and spread out at its ends, as round a bar magnet. @fig:bsv-opening shows both patterns.

Chapter 7 started from such a field and asked what it does: it pushes on a moving charge with $q\mathbf{v} \times \mathbf{B}$, and on a wire with a current. This chapter asks where the field comes from. The answer is that currents make it. Oersted's report reached Paris in September 1820. Within weeks Biot and Savart measured there how the field of a long wire falls with the distance. Ampère showed that two wires with currents pull on each other or push each other apart, with no magnet anywhere. A magnet makes a field too, but Chapter 9 shows that its field also comes from currents, the small currents of its atoms.

There are two ways to compute the field of a current, and you learn both. The Biot-Savart law adds the fields of the small pieces of a wire, as Coulomb's law adds the fields of small charges. It works for every shape, but it needs an integral, often a hard one. Ampère's law gives the field in a few lines when the currents have a symmetry, as Gauss's law did for charges in Chapter 3. At the end you measure the field of a coil that you wind yourself with the magnetometer of your phone, and you find the constant $\mu_0$ of this chapter from the force between two coils on a kitchen scale.

## Goals

After this chapter you can:

- state the Biot-Savart law, and compute with it the field of a straight wire, a loop and a coil, on the axis and far away;
- derive the force between two parallel wires, and say how the ampere was defined with it until 2019;
- state Ampère's law, choose an Amperian loop, and find the field of a wire, a thick wire, a solenoid and a toroid;
- say when Ampère's law gives the field and when it does not;
- derive $\nabla \times \mathbf{B} = \mu_0 \mathbf{J}$ and $\nabla \cdot \mathbf{B} = 0$, and say what each one means for the field lines;
- design a pair of coils that makes a uniform field, and measure the field of a coil and the constant $\mu_0$ at home.

## Are you ready?

This chapter uses the cross product, the magnetic force of Chapter 7, and the line integrals of Math 3.0. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:bsv-ready
1. Find $\mathbf{a} \times \mathbf{b}$ for $\mathbf{a} = (0, 0, 1)$ and $\mathbf{b} = (1, 0, 0)$. Which way does it point when $\mathbf{a}$ points up and $\mathbf{b}$ points east? (math3:A1, Chapter 1)
2. A straight wire of length \qty{0.50}{m} carries \qty{3.0}{A} at right angles to a uniform field of \qty{0.20}{T}. Find the size of the force on the wire. (Chapter 7, the force on a current)
3. A field in the plane is $\mathbf{F} = (-y, x)$. Compute its line integral once round the circle $x^2 + y^2 = 4$, counterclockwise. (math3:N2, Chapter 12)
4. Show that $\int_{-\infty}^{\infty} \frac{\mathrm{d}y}{(x^2 + y^2)^{3/2}} = \frac{2}{x^2}$ for $x > 0$, with the substitution $y = x\tan\theta$. (math3:N1)
:::

## Predict

::: figure fig:bsv-predict {fig=e1-08-predict width=0.8}
(a) Two long parallel wires with currents in the same direction. (b) Two long coils with the same number of turns for each metre and the same current. The second coil has three times the radius of the first.
:::

Before you read on, write down your answers to the two questions of @fig:bsv-predict. In (a), do the two wires pull on each other, push each other apart, or neither? Charges of the same sign push each other apart. Do currents in the same direction do the same? In (b), which coil has the stronger field at its centre, the thin one or the wide one? @sec:bsv-parallel-wires answers the first question, and @sec:bsv-ampere answers the second.
