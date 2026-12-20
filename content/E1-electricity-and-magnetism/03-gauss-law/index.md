---
title: Gauss's law
---

::: figure fig:gau-opening {fig=e1-03-opening width=1}
(a) A sphere of radius $R$ with a charge $Q$ spread evenly over its surface, shown by evenly spread dots on its near side. (b) The field on a line from the centre, against the distance $r$. Each dot is a sum, with Coulomb's law, over 2000 point charges spread evenly over the sphere. Outside the sphere the dots lie on the field of one point charge $Q$ at the centre. Inside they lie on zero. This chapter shows why, without the sum.
:::

A metal sphere carries a charge. The charge spreads over the surface, so there is charge all over the sphere but none at its centre. Yet a test charge outside feels exactly the force of one point charge at the centre, the point where there is no charge at all. And a test charge inside, anywhere inside, feels no force. @fig:gau-opening shows both facts. The dots come from a sum over 2000 point charges with Coulomb's law of Chapter 1. The sum takes a computer some time, and it gives the answer only at the points where you compute it.

The question of this chapter is: why is the field outside a charged sphere the same as the field of a point charge at its centre? Newton asked the same question about gravity. He needed the answer to treat the Earth and the Moon as points, and he found it with a long geometric proof. This chapter answers it in three lines, with one law.

The law is Gauss's law. It does not tell you the field at a point. It tells you the *flux* of the field through a closed surface, a quantity that measures how much field goes out through the surface. Gauss's law says that this flux depends only on the charge inside the surface. The shape of the surface, the place of the charges inside and all the charges outside do not change it. When a charge distribution has a symmetry, as a sphere, a long line or a large plane has, this single number is enough to find the field everywhere. When it has no symmetry, the law is still true. It still tells you much about the field: where the charge of a conductor in equilibrium sits, what field it makes at the surface, and how a field line can begin and end.

## Goals

After this chapter you can:

- compute the flux of a field through a flat or curved surface, with the sign set by the normal;
- state Gauss's law, derive it from Coulomb's law with the solid angle, and say which experiment tests it and how well;
- choose a Gaussian surface for spherical, cylindrical and planar symmetry, and find the field of a shell, a ball, a line, a coaxial cable, a plane and a slab;
- estimate the charge of the Earth from the measured fair-weather field;
- explain why the field inside a closed conductor in equilibrium is zero, and show with a tin and a foil leaf that a charge anywhere inside the tin puts the same charge on its outside;
- derive the differential form $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ with the divergence theorem, and compute a divergence.

## Are you ready?

This chapter uses the field of a point charge and the superposition of fields from Chapter 2, and the surface integrals and spherical coordinates of Math 3.0. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:gau-ready
1. What is the area of a sphere of radius $r$? By what factor does it grow when $r$ doubles? (school geometry)
2. A point charge $q = \qty{1.0}{nC}$ is at the origin. What is the size of its field at $r = \qty{0.10}{m}$, and in which direction does it point? (Chapter 2)
3. A unit vector $\hat{\mathbf{n}}$ makes the angle $60°$ with a vector $\mathbf{E}$ of size $\qty{200}{N/C}$. Compute $\mathbf{E}\cdot\hat{\mathbf{n}}$. (math3:A1, Chapter 1)
4. Two charges $+q$ and $-q$ sit at two points. Far away, how does their total field compare with the field of one charge $q$? (Chapter 2, superposition)
5. In spherical coordinates, a small patch of a sphere of radius $r$ has the area $\mathrm{d}A = r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$. Integrate it over the whole sphere. (math3:N2, Chapter 11)
:::

## Predict

@fig:gau-predict shows a positive point charge and its field lines, with three closed curves. Think of each curve as the cut through a closed surface. Count, for each curve, the lines that go out through it and the lines that come in.

::: figure fig:gau-predict {fig=e1-03-predict}
A positive point charge $+q$ with 16 field lines, and three closed curves. $S_1$ is a small circle round the charge, $S_2$ is a large wavy curve round it, and $S_3$ is beside the charge and does not enclose it.
:::

Before you read on, write down your answers. Which curve has the most lines out minus lines in? Does the wavy shape of $S_2$ change the number? What is the number for $S_3$? @sec:gau-law answers the three questions, and shows that the answer does not depend on the way that we drew the lines.
