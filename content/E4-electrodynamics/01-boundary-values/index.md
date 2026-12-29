---
title: Boundary value problems
---

Pour a centimetre of tap water into a plastic tray, line the two short ends with kitchen foil, and drive a small alternating voltage between the foils. A current flows through the water, and the potential falls evenly from one end to the other, about \qty{2.8}{V/m} for each volt across a tray \qty{36}{cm} long. Now stand a food tin upright in the middle. The equipotentials bend round it, and right at the front of the tin the field is twice the field far away. A tin of \qty{10}{mm} would give the same factor 2 as one of \qty{73}{mm}. Wrap the tin in tape, or put a plastic bottle in its place, and the factor 2 moves to the sides (@fig:bnd-opening). Why does the shape by itself fix the factor, and how can we be sure that the pattern we compute is the one the water makes?

::: figure fig:bnd-opening {fig=e4-01-opening width=1}
A round body in the tray, seen from above, in a field $E_0$ that runs from left to right. The equipotentials are grey, the lines of current ink, and the field at the surface of the body is marked in units of $E_0$. (a) A bare tin, which conducts far better than the water: the equipotentials crowd at its front and back, the field there is $2E_0$, and it is zero at the sides. (b) A taped tin or a plastic bottle, which carries no current: the lines of current crowd past its sides, where the field is $2E_0$, and none reach its front.
:::

The answer has two parts. The first is a theorem. In a region with no free charge the potential obeys Laplace's equation, and the potential on the boundary, or the charge on each conductor, fixes it everywhere inside. So any potential that fits, however it was found, is the potential. The second part is a toolbox for finding one that fits: a few charges outside the region placed so that the boundary comes out right, or a sum of solutions of a simple form, or a grid on a computer. For a long cylinder in a uniform field the answer is two terms, and the factor 2 falls out of them with no length in it, because the problem has only one length, the radius.

The chapter proves the two uniqueness theorems of electrostatics, and draws from them why no static field can hold a charge in stable balance (@sec:bnd-uniqueness). It then finds fields by images, at a corner and near a sphere that is grounded, insulated or charged (@sec:bnd-images), and near wires and cylinders, which gives the capacitance of a pair of wires and the field under a power line (@sec:bnd-lines). Separation of variables gives the field in a box and how fast a field dies in a slot or a pipe, the reason a small hole in a metal box hardly lets a field in (@sec:bnd-slots). A sphere in a uniform field gives the factor 3 and the charge of the Earth (@sec:bnd-spheres), and a cylinder gives the factor 2 of the tray (@sec:bnd-cylinders). A grid on a computer then includes the walls and the electrodes of the real tray (@sec:bnd-relaxation). In it the field at the front of the bare tin comes out 3.2 % above $2E_0$. The side walls by themselves would lower it by 4.5 %, and the foils by themselves would raise it by 3.6 %, so the two effects do not add. In the lab you map the potential round a bare and a taped tin and test the factor 2 (@sec:bnd-can-lab). The chapter ends with the common mistakes (@sec:bnd-misconceptions).

E1 found the laws of the static field and solved the plane conductor by an image. F4 gave the methods: separation of variables, Legendre polynomials and Bessel functions, Green's functions and relaxation on a grid. This chapter uses them with a link and spends its pages on what the boundary does. Math 3.0 has the theory of harmonic functions and of the Laplace equation in math3:N9, and the special functions in math3:N23.

## Goals

After this chapter you can:

- state the two uniqueness theorems of electrostatics and prove them from the energy of the difference of two answers;
- use uniqueness to explain why a closed conductor shields its inside, and why no static field can hold a charge in stable balance;
- find the field of charges near a corner, a sphere and a pair of cylinders by images, and the force of a conductor on a charge;
- solve Laplace's equation in a box, round a sphere and round a cylinder in a uniform field, and read the charge and the field at the surface;
- find how fast a field dies in a slot, a hole or a pipe;
- map the field round a bare tin and a taped tin in a tray of water, and compare it with the cylinder and with a grid computation of the real tray.

## Are you ready?

This chapter builds on E1 and F4. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:bnd-ready
1. Write Poisson's equation and Laplace's equation for the potential $V$. Why can a potential that obeys Laplace's equation have no maximum inside its region? (E1, @sec:pot-laplace)
2. The field right outside a conductor is \qty{300}{V/m}. What is the charge on each square metre of its surface, and which way does the field point? (E1, @sec:gau-conductors)
3. A charge $q$ sits at the height $h$ above a large grounded sheet of metal. Where is its image, and with what force is the charge pulled toward the sheet? (E1, @sec:cap-images)
4. Write the general solution of Laplace's equation in spherical coordinates for a potential that does not depend on the azimuth $\phi$. Which terms are allowed near the origin, and which far away? (F4, @sec:lgd-spheres)
5. A rectangular plate has one edge held at $T_0$ and the other three at zero. What kind of function of $x$ and of $y$ appears in each term of the series for its temperature? (F4, @sec:sep-plate)
:::

## Predict

Before you read on, write down your answer to this question about @fig:bnd-predict. Two bare tins stand in the same tray, far apart, one \qty{73}{mm} across and one \qty{10}{mm} across. Is the field right in front of the small tin larger than in front of the large tin, smaller, or the same? @sec:bnd-cylinders answers it.

::: figure fig:bnd-predict {fig=e4-01-predict width=0.8}
The tray from above, with the foils at the two ends, a field $E_0$ between them, and two bare tins far apart: one \qty{73}{mm} across and one \qty{10}{mm} across. The points right in front of each tin, on the side that faces the higher potential, are marked.
:::
