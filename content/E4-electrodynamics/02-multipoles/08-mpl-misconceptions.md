---
title: Misconceptions
---

Six wrong ideas about multipoles are common. Each one below comes with the evidence against it.

::: misconception mis:mpl-neutral-no-field (A neutral body has no field outside)
A total charge of zero removes only the first term of @eq:mpl-expansion (@sec:mpl-expansion). Whatever the charges do not cancel in their moments still makes a field. A molecule of water has no net charge, but its dipole moment of \qty{6.2e-30}{C.m} makes a field that falls as $1/r^3$ and helps to hold the molecules of liquid water together (@ex:mpl-water). A molecule of carbon dioxide has no dipole moment either, but its quadrupole moment, \qty{-14.3e-40}{C.m^2}, has been measured (@ex:mpl-co2). Only a body with every moment zero, such as a ball of charge with a spherical shell of the opposite charge around it, has no field outside, and that needs exact symmetry.
:::

::: misconception mis:mpl-origin (The dipole moment of any body depends on the origin)
Moving the origin by $\mathbf{a}$ changes the dipole moment by $-q\mathbf{a}$, where $q$ is the total charge (@eq:mpl-shift-p, @sec:mpl-expansion). For a neutral body the change is zero, and the dipole moment belongs to the body, not to the choice of origin (@thm:mpl-first-moment). The dipole moment of a molecule of water has one value, whatever point is taken as the origin. What depends on the origin is the dipole moment of a charged body, such as an ion. The same rule goes one step up: the quadrupole moment depends on the origin unless both the charge and the dipole moment are zero (@eq:mpl-shift-q).
:::

::: misconception mis:mpl-magnet-square (The field of a magnet falls as $1/r^2$)
The picture of a magnet as a north pole and a south pole, each with a field like a charge, gives two fields of $1/r^2$ with opposite signs. Far away they cancel to a field of $1/r^3$, the field of a dipole (@eq:mpl-magnetic-field). Free poles have never been found, so a magnet has no monopole term, and its field at a distance large against its size falls as $1/r^3$. In the lab one disc gives the slope $-2.998(24)$ from 5 to \qty{15}{cm} (@lab:mpl-magnet-quadrupole). This is why the force between two magnets falls as $1/r^4$ (@ex:mpl-snap), and why a magnet that holds a sheet of paper to a fridge does not move a compass across the room.
:::

::: misconception mis:mpl-cancel (Two opposite dipoles cancel completely)
Two equal dipoles pointing opposite ways have no total dipole moment, but they are not at the same place, so their fields do not cancel. What is left is a quadrupole field that falls as $1/r^4$, one power faster, with a strength set by the distance $s$ between them. Close to the pair it is not weak at all. In the lab, at \qty{3}{cm} the two discs read \qty{993}{\micro T} and one disc by itself reads \qty{923}{\micro T}. Only at a distance large against $s$ does the pair fade, to a sixth of one disc at \qty{15}{cm} (@lab:mpl-magnet-quadrupole).
:::

::: misconception mis:mpl-quad-two-dipoles (A quadrupole is two dipoles and nothing more)
Two opposite dipoles are one way to make a quadrupole, but the quadrupole moment is a symmetric tensor with no trace, with five independent components (@eq:mpl-moments, @sec:mpl-quadrupole), and most quadrupoles are not built of dipoles. A nucleus that is a little longer than it is wide, or the bulge of the Earth at its equator, has a quadrupole moment from a smooth spread of charge or mass (@eq:mpl-nuclear-q, @eq:mpl-gravity). And two real dipoles are more than a quadrupole: the pair of the lab has a term of $1/r^6$ as well, which adds 9.3 % to its field at \qty{3}{cm} (@eq:mpl-lab-pair). A quadrupole is the term of order 2 in a series, not a list of parts.
:::

::: misconception mis:mpl-down-to-source (The dipole formula holds down to the source)
@eq:mpl-dipole-field is the first term of a series in $d/r$, where $d$ is the size of the source, and it is good only at $r \gg d$. Near the source the higher moments add to it: the field of one disc magnet is 11 % above the dipole field at \qty{1.5}{cm} from its centre (@lab:mpl-magnet-quadrupole). Inside the source the formula fails outright. The mean field of a current loop over a ball around it points along the moment, while the mean field of a pair of charges points against it. Both are missing from the far field (@eq:mpl-mean-fields). The hyperfine line of hydrogen at \qty{21}{cm} comes from that part of the field: a model of the proton as two poles gives half the splitting with the wrong order of the levels (@ex:mpl-hydrogen).
:::
