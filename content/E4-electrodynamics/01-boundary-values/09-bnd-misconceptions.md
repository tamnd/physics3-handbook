---
title: Misconceptions
---

Six wrong ideas about boundary value problems are common. Each one below comes with the evidence against it.

::: misconception mis:bnd-largest-conductor (The field at a conductor is largest where the conductor is largest)
The field at the surface of a conductor depends on the shape, not on the size. A bump of any radius on a grounded plane has $3E_0$ at its top (@sec:bnd-spheres), and a bare tin of \qty{10}{mm} has the same $2E_0$ at its front as a tin of \qty{73}{mm} (@sec:bnd-cylinders). Where the surface curves most, at a tip or an edge, the field is largest: an elliptic cylinder three times longer than it is wide has $4E_0$ at its tips (@eq:bnd-ellipse), and a thin spheroid ten times longer than it is wide has 49 times the field. A large body spreads its extra field over a larger region, which is why a probe a centimetre away reads more near the large tin.
:::

::: misconception mis:bnd-thick-shield (A hollow conductor shields its inside only if it is thick)
Uniqueness says that the field in an empty cavity of a conductor is zero whatever the field outside, and the proof never uses the thickness of the wall (@sec:bnd-uniqueness). The charge that cancels the field sits on the outer surface, in a layer far thinner than any foil. A kitchen foil cage shields a static field as well as a steel box. What lets a field in is a hole: in a slot of width $w$ the field dies as $e^{-\pi z/w}$ (@eq:bnd-slot), and a hole of \qty{1}{cm} in a box keeps 62 % of the field \qty{1}{mm} in, but only a thousandth of it after a tube \qty{14}{mm} long (@ex:bnd-vent). Thickness matters for fields that change in time, which Chapter 6 meets as the skin depth.
:::

::: misconception mis:bnd-two-answers (Two different potentials can both meet the same boundary conditions)
If two potentials obey the same equation in a region and meet the same conditions on its boundary, their difference obeys Laplace's equation and vanishes on the boundary. Then the energy of its field is zero, so its field is zero everywhere (@der:bnd-uniqueness). Two answers that look different, an image charge and a Legendre series for the grounded sphere, are the same function written two ways (@sec:bnd-images). When two methods disagree, one of them has a mistake. That is how the grid of @sec:bnd-relaxation is checked against the series.
:::

::: misconception mis:bnd-neutral-no-force (A neutral conductor feels no force from a charge)
The charge on a neutral conductor adds up to zero, but it does not sit evenly. The charge $q$ pulls charge of the other sign to the near side and pushes charge of its own sign to the far side, and the near part is pulled harder than the far part is pushed. For a neutral sphere the net force falls as $1/d^5$ far away (@eq:bnd-neutral-force in @sec:bnd-images), and it is always an attraction. This is why a charged comb picks up bits of foil.
:::

::: misconception mis:bnd-clever-shape (A stable static trap for a charge needs only a clever shape)
No arrangement of static charges and conductors, however shaped, can hold a charge in stable balance in empty space. The potential there obeys Laplace's equation, and a solution of Laplace's equation has no minimum inside its region, only saddles (@sec:bnd-uniqueness). Earnshaw's theorem rules out every shape at once. The Paul trap does not beat it with a shape: it turns the saddle fast enough that the charge feels a mean push back toward the centre (@ex:bnd-paul). A static magnetic field added to a static electric field also works, in the Penning trap, because the magnetic force is not the gradient of a potential.
:::

::: misconception mis:bnd-insulator-nothing (An insulating body in a current does nothing to the field)
An insulator carries no current, but the current has to go round it. The lines of current crowd past its sides, and the field there is $2E_0$ for a round body, the same factor as at the front of a conductor (@eq:bnd-cyl-insulator). Only a body with the same conductivity as the water leaves the field as it was (@eq:bnd-contrast). In the lab, the taped tin and the plastic bottle change the field as much as the bare tin does, at the sides instead of the front (@lab:bnd-can-in-tray).
:::
