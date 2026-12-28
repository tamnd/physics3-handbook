---
title: Stern-Gerlach filters in a row
---

A Stern-Gerlach magnet sorts silver atoms into two beams. Put a block in one beam and the magnet becomes a filter: every atom that leaves it has the same $S_z$. What does a second magnet do with such atoms? Feynman opened his lectures on quantum mechanics with this question [@feynman1965]. The answers are short, and no picture of a small spinning arrow gives all of them.

## Three experiments with filters

We name the beams by the spin of the electron. An atom in the beam $+z$ has $S_z = +\tfrac12\hbar$, and one in the beam $-z$ has $S_z = -\tfrac12\hbar$ (@eq:stg-sz). A magnet $z$ has its gradient along $z$. A magnet $x$ is the same magnet turned by $90^\circ$ about the beam. Each filter passes one beam and blocks the other. The atoms that leave the first filter count as 100 percent, and between the magnets no field turns the spins.

In the first experiment the atoms of the beam $+z$ meet a second magnet $z$, @fig:stg-filters (a). All of them go into its beam $+z$, and none into $-z$. A repeated measurement of $S_z$ gives the same answer as the first one. So far the atom behaves like a small magnet that keeps its direction.

In the second experiment the second magnet is $x$, @fig:stg-filters (b). A classical arrow along $+z$ has no component along $x$. It would feel no force and fly straight on, into a single middle beam. No atom lands there. Half the atoms go into the beam $+x$ and half into $-x$, and no rule tells which atom goes where.

The third experiment keeps the beam $+x$ and sends it into a third magnet $z$, @fig:stg-filters (c). Every one of these atoms left the first filter in the beam $+z$. If they remembered that, all of them would go up again. Half go up and half go down. The measurement along $x$ wiped out the answer along $z$. So a quarter of the atoms from the first filter leave the last magnet in the beam $-z$. Yet the first filter removed every atom with $S_z = -\tfrac12\hbar$.

::: figure fig:stg-filters {fig=q1-10-filters width=1 interactive=filter-chain alt="Three rows of boxes joined by beams that run from left to right. Each box is labelled z or x and sends out two beams, one marked plus and one marked minus; a short thick bar blocks the beam that a filter stops. Row a: a box z passes the plus beam into a second box z, whose plus beam carries 100 percent and whose minus beam carries 0. Row b: a box z passes the plus beam into a box x, whose two beams carry 50 percent each. Row c: a box z, then a box x that passes its plus beam of 50 percent, then a box z whose two beams carry 25 percent each."}
Three experiments with Stern-Gerlach filters. The atoms that leave the first filter, all in the beam $+z$, count as 100 percent. (a) A second magnet $z$ sends them all into $+z$. (b) A magnet $x$ splits them half and half. (c) After the filter $+x$, a magnet $z$ splits them half and half again. The moving version lets you add a third filter and set the angle of each one.
:::

These three results are rules found by experiment, not yet a theory. A classical moment has a definite direction, and each magnet would only read off one component of it. The atoms behave otherwise: a magnet gives one of two answers, and a new measurement along another axis replaces the old answer. Q2 shows that both facts follow from a state with two components. Here we take the rules as found and use them.

## A filter at any angle

Between $z$ and $x$ there is every other angle. Turn the second magnet by the angle $\theta$ about the beam, so that its gradient makes the angle $\theta$ with $z$. An atom from the filter $+z$ still goes into one of two beams, $+\theta$ or $-\theta$. The fractions are
$$
P_+ = \cos^2\frac{\theta}{2}, \qquad P_- = \sin^2\frac{\theta}{2}.
$$ {#eq:stg-tilted}
The rule holds for a particle of spin one half that left a filter along $z$, when nothing between the magnets turns its spin. At $\theta = 0$ every atom passes, at $90^\circ$ half of them, and at $180^\circ$ none, since the filter $+\theta$ is then the filter $-z$. The two fractions add to 1 at every angle, as they must, since each atom goes into one of the two beams.

The mean of many measurements behaves as a classical arrow would. The component of the spin along the new axis is $+\tfrac12\hbar$ with the probability $P_+$ and $-\tfrac12\hbar$ with $P_-$. Its mean is
$$
\langle S_\theta \rangle = \tfrac12\hbar\left(\cos^2\frac{\theta}{2} - \sin^2\frac{\theta}{2}\right) = \tfrac12\hbar\cos\theta.
$$ {#eq:stg-mean-spin}
That is the projection of an arrow of length $\tfrac12\hbar$ along $z$ on the new axis (math3:A1, Chapter 1). The average obeys the classical rule, but no single atom does: each one gives $+\tfrac12\hbar$ or $-\tfrac12\hbar$, never $\tfrac12\hbar\cos\theta$.

::: figure fig:stg-filter-angle {fig=q1-10-filter-angle width=0.8 alt="A plot of the fraction that passes, from 0 to 1, against the angle between two filters from 0 to 180 degrees. A solid curve labelled atoms, cos squared of theta over 2, falls smoothly from 1 at 0 degrees through 0.5 at 90 degrees to 0 at 180 degrees. A dashed curve labelled light, cos squared theta, falls from 1 to 0 at 90 degrees and rises back to 1 at 180 degrees. A dot marks 0.5 on the solid curve at 90 degrees."}
The fraction of atoms from a filter $+z$ that pass a second filter at the angle $\theta$, @eq:stg-tilted. For comparison, the dashed curve gives the fraction of polarized light that passes a polarizer at the angle $\theta$. Crossed polarizers, at $90^\circ$, stop all the light. For the atoms the filter that stops everything is at $180^\circ$.
:::

Light through two polarizers follows a similar rule, $\cos^2\theta$, the law of Malus (@eq:emw-malus). The angle there is the full angle between the two polarizers, and crossed polarizers at $90^\circ$ stop all the light, @fig:stg-filter-angle. For a spin one half the angle is halved. Opposite directions in space, $0^\circ$ and $180^\circ$, are the two states that exclude each other.

::: example ex:stg-zxz (The fraction through z, then x, then z)
An oven sends $1.0 \times 10^6$ silver atoms per second into a filter $+z$, then a filter $+x$, then a filter $-z$. Find how many atoms per second leave the last filter, and how many leave it when the middle filter is taken out.

Each atom from the oven has an even chance of either beam, so $5.0 \times 10^5$ per second pass the first filter. By @eq:stg-tilted with $\theta = 90^\circ$, half of these pass the filter $+x$, $2.5 \times 10^5$ per second. For the third filter the axis turns from $+x$ to $-z$, again by $90^\circ$, so half pass once more. The beam leaves with $1.25 \times 10^5$ atoms per second, one eighth of the atoms from the oven.

Without the middle filter the atoms go straight from $+z$ to $-z$, at $\theta = 180^\circ$, and none pass. Putting in one more filter lets more atoms through.
:::

The first filters in a row were built for atoms in the early 1930s. In 1933 Otto Frisch and Emilio Segrè sent potassium atoms through one magnet, a region where the field turned round, and a second magnet [@frisch1933]. When the field turned slowly, the moments followed it, and the atoms stayed in their beam. When it turned fast enough, some atoms came out in the other beam, since their spin met a new axis before it could follow. Beams of neutrons, which also have spin one half, are filtered and turned in the same way today.

::: check chk:stg-filters
1. Atoms from a filter $+z$ meet a filter at $60^\circ$. What fraction passes?
2. A filter $+x$ follows a filter $+z$, and a filter $-x$ follows that. What fraction of the atoms from the first filter leaves the last one?
3. Why does the middle beam of the classical picture in @fig:stg-filters (b) stay empty?
:::
