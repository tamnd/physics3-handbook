---
title: Notes
---

## History

::: note {for=history}
Euler needed a way to fix the place of a turning body by a few numbers. His book of 1765, *Theoria motus corporum solidorum seu rigidorum*, did it with the principal axes of the body [@euler1765, Chapter 15, §809]. It gave the arc from a fixed direction to each axis and the azimuth of each axis. The three angles of @sec:gyr-euler-angles came in a memoir for the Berlin Academy, printed in 1767 [@euler1767, §1]. One angle is the azimuth of the axis of the body and one its distance from the zenith. The third is the turn of the body about that axis. He also wrote the size of the angular velocity through their rates [@euler1767, §11], which @eq:gyr-omega gives as well. His signs and his order of the turns are not the ones every book uses today, and authors still choose different orders.
:::

::: note {for=history}
Lagrange took up the heavy top with a fixed point in his *Méchanique analitique* [@lagrange1788, Part 2, Section VI, arts. 50 to 52]. He chose a top with two equal moments, its centre of mass on the axis, as in every solid of revolution. He found the two conserved momenta and the energy of @sec:gyr-lagrangian. With them the motion comes down to one equation for the tilt, as in @sec:gyr-effective. The case still carries his name, the Lagrange top. Only two other cases of a heavy rigid body with a fixed point have been solved in the same complete way.
:::

::: note {for=history}
Newton gave the cause of the precession of the equinoxes in Book III of the *Principia* [@newton1687, Book III]. The Earth is flattened, and the Sun and the Moon pull on the ring of matter round its equator, as on the orbit of a moon, so the ring slides backward. His number came close to the observed 50 seconds of arc a year, but parts of his reasoning did not hold. The first theory from the laws of motion of a body that turns came from d'Alembert in 1749 [@dalembert1749]. It gave the precession and the nod of @sec:gyr-earth from one cause.
:::

::: note {for=history}
Bradley found the nod in the stars while he followed up his discovery of the aberration of light [@bradley1729]. The places of stars near the pole drifted back and forth by some seconds of arc, with a period that matched the turn of the node of the Moon. He waited through that whole turn of 18.6 years before he wrote it up in 1748 [@bradley1748]. His size of the swing of the tilt, about nine seconds of arc, is close to the \qty{9.205}{″} of today.
:::

## Where it goes

This chapter fixes the place of a top by the three Euler angles and writes its Lagrangian. Two angles are cyclic, so their momenta stay constant. The tilt then moves in an effective potential, between two turning points. Steady precession comes at two rates, and the slow one gives the rule of M1 for a fast top. Any other start makes the axis nod, with loops, cusps or waves, and a fast enough top can sleep upright. The pull of the Sun and the Moon on the bulge of the Earth makes its axis a slow top too, with a precession of \qty{50}{″/yr} and a nod of 18.6 years, both seen in the data of the IERS. A toy gyroscope tests the rule at home. Chapter 9 writes the same top with Hamilton's equations, where its two cyclic angles drop out at once.

## Other books

Goldstein, Poole and Safko [@goldstein2002classical] define the Euler angles and write the angular velocity through them. They then solve the heavy symmetric top with the same cubic in $\cos\theta$. Landau and Lifshitz [@landau1976] give the Euler angles and the heavy top in a few dense pages, with the condition for a top to sleep. Taylor [@taylor2005] treats the Euler angles, the Lagrangian of the top and its steady precession at the level of this chapter, with worked numbers. Klein and Sommerfeld [@klein1897] wrote the long classic on the theory of the top, in four parts from 1897 to 1910, with the paths of the axis, the sleeping top and the precession of the Earth. The IERS Conventions [@petit2010, Chapter 5] give the full model of the precession and the nod of the Earth's axis, with all the terms of its series.
