---
title: Multipoles
---

Lay a disc magnet, \qty{10}{mm} across and \qty{3}{mm} thick, flat on the table with its north pole up, and slide a phone along the table away from it. The magnetometer in the phone reads the vertical field. Once you take off the field of the Earth, it shows about \qty{195}{\micro T} at \qty{5}{cm}, \qty{24}{\micro T} at \qty{10}{cm} and \qty{7}{\micro T} at \qty{15}{cm}. The field falls eight times each time the distance doubles, as $1/r^3$, the field of a dipole. Now set a second disc against the first, with its south pole up. Far away the two dipoles cancel, and yet the phone still reads \qty{7.4}{\micro T} at \qty{10}{cm} and \qty{1.5}{\micro T} at \qty{15}{cm}, a field that falls sixteen times when the distance doubles (@fig:mpl-opening). What is left when the dipoles cancel, and how fast does it fall?

::: figure fig:mpl-opening {fig=e4-02-opening width=1}
The vertical field on the table along the line through the centres of the discs, against the distance from the middle, on log scales. One disc magnet with its north pole up (ink) falls with the slope $-3$. Two discs side by side, their centres \qty{1}{cm} apart, one north up and one south up (accent), fall with the slope $-4$. Inset: the discs seen from the side, with the phone flat on the table. Closer than about \qty{3}{cm} the pair gives more than one disc; farther out it gives less, a fifth of it at \qty{15}{cm}.
:::

What is left is the next term of a series. Far from any set of charges or currents, the potential can be written as a sum of terms, each falling one power of the distance faster than the one before. The first term is the total charge, the second the dipole moment, the third the quadrupole moment, and so on. Each term needs a few numbers, and the first term that is not zero decides the field far away. A magnet has no charge, so its first term is the dipole. Two opposite magnets have no dipole, so their first term is the quadrupole. Its field falls as $1/r^4$, and its size is the dipole moment of one magnet times their distance apart. At \qty{15}{cm} that makes the pair a fifth of one magnet, $3s/r$ with $s = \qty{1}{cm}$.

The chapter writes the potential of a distribution far away as a series in $1/r$ and names its terms, then shows which of them depend on the place of the origin (@sec:mpl-expansion). It finds the field of a dipole and the torque, the energy and the force on it in a field. It then finds the jump of the potential across a dipole layer and the charges of a water molecule (@sec:mpl-dipole). The quadrupole is a tensor with five numbers. Its axes, its field and its energy in a field gradient give the shape of a molecule of carbon dioxide and of a nucleus of lutetium (@sec:mpl-quadrupole). The same five numbers are the moments of the spherical harmonics of degree 2, and the spherical moments carry the series to every order (@sec:mpl-spherical). A loop of current is a magnetic dipole, and its field near the source differs from that of an electric one (@sec:mpl-magnetic). A distribution in a slowly varying field has an energy that is a series in its moments, which gives the force between two dipoles and the tide (@sec:mpl-interaction). In the lab you measure one disc and the pair, and find the slopes $-3$ and $-4$ (@sec:mpl-magnet-lab). The chapter ends with the common mistakes (@sec:mpl-misconceptions).

E1 defined the dipole moment, found the field of a dipole on its axis and its bisector, and the torque on it in a uniform field. F4 expanded the inverse distance in Legendre polynomials, which gave the series for charges on an axis (@sec:lgd-multipoles), and built the spherical harmonics (@sec:lgd-harmonics). This chapter uses both with a link, and spends its pages on the moments as tensors, on what they do in a field, and on what the measured moments say about molecules and nuclei. Math 3.0 has Taylor series in several variables in math3:N2, symmetric tensors and their eigenvalues in math3:N3, and the spherical harmonics in math3:N23.

## Goals

After this chapter you can:

- expand the potential of a distribution of charge in powers of $1/r$, and name the monopole, the dipole and the quadrupole term;
- compute the dipole moment and the quadrupole tensor of a set of charges, show that the first moment that is not zero does not depend on the origin, and read the leading term;
- find the field, the torque and the energy of a dipole and of a quadrupole in an external field, and the force of a field gradient;
- write the spherical moments $q_{\ell m}$ and connect them to the Cartesian ones;
- treat a loop of current as a magnetic dipole, find its far field, and say where the field of a dipole fails near its source;
- measure the falloff of one magnet and of a pair with opposite poles, and find the exponents 3 and 4.

## Are you ready?

This chapter builds on E1 and F4. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:mpl-ready
1. A charge $q$ sits at $z = d/2$ and a charge $-q$ at $z = -d/2$. What is the potential far away at the angle $\theta$ from the $z$ axis, and how does it fall with the distance? (E1, @sec:pot-potential)
2. A dipole $\mathbf{p}$ sits in a uniform field $\mathbf{E}$ at the angle $\theta$ to it. What are the torque and the energy, and at which angle is the dipole at rest and stable? (E1, @sec:efl-dipole-in-field)
3. Write the first three Legendre polynomials. Charges $q$, $-2q$ and $q$ sit on the $z$ axis at $z = d$, $0$ and $-d$. Which power of $1/r$ leads in their potential far away? (F4, @sec:lgd-multipoles)
4. How many spherical harmonics are there of degree $\ell = 2$? Write one of them as a polynomial in $x$, $y$ and $z$ on the unit sphere. (F4, @sec:lgd-harmonics)
5. The inertia tensor of a body is $I_{ij} = \sum m\,(r^2\delta_{ij} - x_ix_j)$. What are its principal axes, and why does a symmetric tensor always have three of them at right angles? (F4, @sec:tns-inertia)
:::

## Predict

Before you read on, write down your answer to this question about @fig:mpl-predict. The two discs of the pair sit with their centres \qty{1}{cm} apart, and the phone reads \qty{1.5}{\micro T} at \qty{15}{cm}. You slide the discs apart until their centres are \qty{2}{cm} apart, and keep the phone \qty{15}{cm} from the middle. Does the reading halve, stay the same, double, or grow four times? @sec:mpl-quadrupole answers it.

::: figure fig:mpl-predict {fig=e4-02-predict width=0.8}
The pair of discs seen from above, one north up and one south up, with the phone on the line through their centres, \qty{15}{cm} from the middle. (a) The centres \qty{1}{cm} apart. (b) The centres \qty{2}{cm} apart.
:::
