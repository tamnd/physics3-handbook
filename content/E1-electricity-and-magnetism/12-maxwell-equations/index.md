---
title: Maxwell's equations
---

::: figure fig:mxw-opening {fig=e1-12-opening width=1}
A capacitor with round plates while a current $I$ charges it. A loop $C$ goes round the wire. Two surfaces have $C$ as their edge. $S_1$ is a flat disc, and the wire goes through it. $S_2$ is a bag that goes into the gap between the plates, and no wire goes through it. Ampère's law gives the field on $C$ from the current through a surface with the edge $C$: through $S_1$ the current is $I$, through $S_2$ it is zero.
:::

Join a capacitor to a battery. While the capacitor charges, a current $I$ flows in the wire, although no charge crosses the gap between the plates. Put a loop $C$ round the wire, as in @fig:mxw-opening. Ampère's law of Chapter 8 says that the circulation of the magnetic field round $C$ is $\mu_0$ times the current through a surface whose edge is $C$. The law does not say which surface, because for a steady current every surface gives the same current. Here two surfaces give two answers. The flat disc $S_1$ is crossed by the wire, and the current through it is $I$. The bag $S_2$ passes between the plates, where no charge flows, and the current through it is zero. The field on $C$ cannot be both.

So Ampère's law fails for a capacitor that charges, and something is missing from it. Look into the gap: no charge moves there, but the electric field grows as the plates fill. In the 1860s Maxwell saw that a changing electric field must make a magnetic field, as a current does. With this new source of magnetic field the laws of the electric and the magnetic field of Chapters 1 to 11 become four equations, the equations of Maxwell. They hold for every field in vacuum and, with two new fields, in matter. In the next chapter they predict waves that move at the speed of light.

## Goals

After this chapter you can:

- show that Ampère's law disagrees with the conservation of charge for a charging capacitor, and repair it with the displacement current $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$;
- compute the displacement current and the magnetic field between the plates of a charging capacitor, and estimate the size of the displacement current in a metal;
- write the four equations of Maxwell in integral and in differential form, with the Lorentz force, and name an experiment that tests each one;
- derive the conservation of charge in the form $\partial\rho/\partial t + \nabla\cdot\mathbf{J} = 0$ from the equations, and say why the four equations are not independent.
- write the equations in matter with the fields $\mathbf{D}$ and $\mathbf{H}$, find the bound charge and the polarization current, and find the time in which a material that conducts a little loses its charge;
- explain how Weber and Kohlrausch found $1/\sqrt{\mu_0\varepsilon_0}$ from one charge measured in two units, analyse their five runs, and find the speed of light with its uncertainty from two labs of this volume.

## Are you ready?

This chapter uses Gauss's law of Chapter 3, the field of a capacitor of Chapter 5 and the conservation of charge of Chapter 1. It also uses Ampère's law of Chapter 8, Faraday's law of Chapter 10, and the theorems of Stokes and Gauss of Math 3.0. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:mxw-ready
1. A closed surface holds the charge $Q = \qty{2.0}{nC}$. What is the flux of $\mathbf{E}$ out of it? (Chapter 3, @law:gau-gauss)
2. Two plates of area $A = \qty{0.010}{m^2}$ carry $+Q$ and $-Q$ with $Q = \qty{1.0}{nC}$. What is the field between them, far from the edges? (Chapter 5, @eq:cap-plates)
3. A long straight wire carries \qty{2.0}{A}. What is the magnetic field \qty{5.0}{cm} from it? (Chapter 8, Ampère's law)
4. The magnetic flux through a loop falls from \qty{3.0}{mWb} to zero in \qty{0.10}{s}. What is the average emf round the loop? (Chapter 10, Faraday's law)
5. Compute the divergence of $\mathbf{F} = (x, y, 0)$ and the curl of $\mathbf{G} = (-y, x, 0)$. (math3:N2, Chapter 15)
:::

## Predict

@fig:mxw-predict shows a capacitor with round plates of radius $R$ while a steady current $I$ charges it. A small magnetometer can sit at three places. $P_1$ is between the plates at the distance $R/2$ from the axis. $P_2$ is in the plane of the gap at the distance $2R$ from the axis, and $P_3$ is beside the wire, also at $2R$ from it.

::: figure fig:mxw-predict {fig=e1-12-predict width=0.8}
A capacitor with round plates of radius $R$ is charged by a current $I$ in a long straight wire. $P_1$ is between the plates at the distance $R/2$ from the axis. $P_2$ is in the plane of the gap at $2R$ from the axis. $P_3$ is beside the wire at $2R$ from it.
:::

Before you read on, write down your answers. Does the magnetometer show a field at $P_1$, where no charge flows anywhere near? Is the field at $P_2$ larger, smaller or the same as at $P_3$? @sec:mxw-displacement answers both questions.
