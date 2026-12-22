---
title: Notes
---

## History

::: note {for=history}
On 21 July 1820 Hans Christian Ørsted reported that a wire with a current turns a compass needle [@oersted1820]. The turn reverses with the current and with the side of the wire. The needle points round the wire, not toward it, and this was the first sign of a field that circulates. Within weeks André-Marie Ampère began the experiments on the forces between currents that he summed up in 1826 [@ampere1826]. In 1828 George Green, a miller in Nottingham with little schooling, printed an essay at his own cost [@green1828]. He gave the potential function its name, and he turned integrals over a region into integrals over its boundary, the step that Chapter 8 takes. Few people read the essay until William Thomson found it in 1845 and had it printed again. Carl Friedrich Gauss used the flux of the field of gravity through a closed surface in the 1830s, and the law @eq:lsi-gauss carries his name. In the 1860s and 1870s James Clerk Maxwell wrote the laws of electricity and magnetism with line and surface integrals. Physics has used this language since.
:::

## Where it goes

You met two derivatives of a vector field in Chapter 6, the divergence and the curl. Both are hidden in this chapter. The test @eq:lsi-curl-test is the $z$ part of the curl, and the circulation per area of @sec:lsi-circulation is the curl of the flow. Chapter 8 makes the link exact. The theorem of Green turns the circulation round a loop in the plane into an integral of the curl over the area inside. This gives a proof of the test. The theorem of Stokes does the same for a surface in space. The divergence theorem turns the flux out of a closed surface into an integral of the divergence over the volume inside. Chapter 9 writes these integrals in curved coordinates. Outside this volume, E1 builds electricity and magnetism on the law of Gauss and the law of Ampère, and a course in fluids measures a flow by its flux and its circulation.

## The lift of a wing

The circulation of @sec:lsi-circulation also explains why a wing lifts. Air flows faster over the top of a wing than under it, so the line integral of the velocity round a loop that encloses the wing is not zero. A long wing in a steady flow of the speed $V$ and the density $\rho$ gets a lift of $\rho V \Gamma$ for each metre of its span, with $\Gamma$ the circulation round the wing. Martin Kutta and Nikolai Zhukovsky found this law near 1905. The shape of the wing, its angle to the flow and its sharp back edge set $\Gamma$. A wing of a small aircraft that lifts \qty{4000}{N} on each metre at \qty{50}{m/s}, in air of \qty{1.2}{kg/m^3}, needs $\Gamma = \qty{67}{m^2/s}$. The curve of a spinning ball has the same cause: the spin drags the air round the ball and gives it a circulation.

## Other books

Boas [@boas2006, Chapter 6] treats line integrals, conservative fields and the flux through a surface, with many problems. Riley, Hobson and Bence [@riley2006, Chapter 11] go further, and treat surface integrals on curved surfaces in detail. Schey [@schey2005] wrote a short book with a light touch, and builds the flux and the circulation from the electric field. Feynman, Leighton and Sands [@feynman1963, Volume I, Chapter 14, and Volume II, Chapter 3] give the work of a field, the flux and the circulation in a few pages. The mission that measured the heights of @sec:lsi-paths-data is described by Farr and colleagues [@farr2007].
