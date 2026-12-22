---
title: Integral theorems
---

::: figure fig:ith-opening {fig=f3-08-opening width=1}
(a) A model of a small bar magnet, a point dipole of the moment \qty{0.25}{A.m^2}, tilted by 30° from the vertical, inside a closed box of the side \qty{10}{cm} and off its centre. The field lines (thin) leave the north pole and come back to the south pole, and some of them cross the faces of the box. (b) The flux of the field out through each of the six faces, in microwebers, as a program finds it by adding the field over a fine grid on each face. The flux is positive out of the top and the right face (accent) and near zero through the front and the back face. It is negative through the bottom and the left face, where the field goes in. The six numbers add up to zero.
:::

Put a charge inside a closed surface of any shape, a sphere, a cube or a potato. The flux of the electric field out through the surface is the same for each: the charge divided by $\varepsilon_0$. Move the charge around inside, and the flux stays the same. Take the charge out of the surface, and the flux is zero. The surface seems to count the charge inside it, and to know nothing else about it. How can a surface know what is inside it?

Now put a small magnet inside a closed box, as in @fig:ith-opening. The field of the magnet goes out through some faces and in through others. The flux through each face depends on where the magnet sits and how it is turned. In the model of the figure it runs from \qty{-1.4}{\mu Wb} on the bottom face to \qty{1.0}{\mu Wb} on the right face. But the sum over the six faces is zero, and it stays zero for any magnet in any box. The phone in your pocket has a magnetometer, a sensor of the magnetic field. You can carry it over the faces of a box with a magnet in it, read the field on each face, and add up the flux yourself.

Both facts come from one theorem. The flux out of a closed surface is the sum of the divergence of the field over the region inside it. A charge is a source of the electric field, so the flux counts the charge. A magnet has a north pole and a south pole, but the magnetic field has no source anywhere: its divergence is zero, so its flux out of a closed surface is zero. This is the divergence theorem. It turns an integral over a surface into an integral over the region that the surface closes, and it works for any field with smooth derivatives.

Stokes' theorem does the same for a loop. The circulation of a field around a closed loop is the flux of its curl through any surface that the loop bounds. It ties the circulation of the magnetic field around a wire to the current through the wire, and the circulation of the electric field in a loop of wire to a changing magnetic field. With the two theorems, each law of the field has two forms. One form speaks of a surface or a loop of any size. The other speaks of each point. Gauss's law in E1 has both forms, and this chapter shows you how to go from one to the other and back.

Chapter 6 built the divergence and the curl, and Chapter 7 built the flux through a surface and the circulation around a loop. Here the two meet. Math 3.0 gives the proofs. Green's theorem in the plane is in math3:N2, Chapter 13, and Stokes' theorem and the divergence theorem in space are in math3:N2, Chapter 15. The form in which both are one theorem, for differential forms, is in math3:N2, Chapter 16, and in math3:G4. Here each theorem comes from boxes and loops that you cut into small pieces. Each use of it comes from a field of physics: a charge, a magnet, a current, a flow of water or the field of the Earth.

## Goals

After this chapter you can:

- state the divergence theorem with its conditions, and check it on a cube, a can or a sphere;
- state Stokes' theorem with its conditions, and check it on a disc, a bowl or a rectangle in the plane;
- turn a law of physics from its integral form into its differential form and back, for Gauss's law, for Faraday's law and for Ampère's law;
- derive the equation of continuity from the divergence theorem, and use it for a flow of water, a flow of gas and a current of charge;
- say where each theorem fails: at a point charge, in a region with a hole, or on a surface with no outside;
- find the flux of the magnetic field of the Earth through a sphere from the World Magnetic Model, and see that it is zero;
- measure the flux of a magnet out of a box with the magnetometer of a phone, in the lab at the end of the chapter.

## Are you ready?

This chapter uses the divergence and the curl from Chapter 6, the flux and the circulation from Chapter 7, and the triple integrals in spherical coordinates from Chapter 4. Try the questions. If an answer is wrong, read the part of the chapter that the question names.

::: check chk:ith-ready
1. Find the divergence and the curl of the field $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$. (Chapter 6, divergence and curl)
2. Find the flux of the field $\mathbf{F} = z\,\hat{\mathbf{z}}$ up through the square $0 \le x \le 1$, $0 \le y \le 1$ in the plane $z = 2$. (Chapter 7, flux through a surface)
3. Find the circulation of the field $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$ around the circle of radius 2 about the origin, run counterclockwise. (Chapter 7, circulation)
4. Find the volume of a ball of radius $a$ as a triple integral in spherical coordinates. (Chapter 4, spherical coordinates)
5. Find the outward unit normal of the sphere $x^2 + y^2 + z^2 = a^2$ at the point $(x, y, z)$. (Chapter 7, the normal of a surface)
:::

## Predict

::: figure fig:ith-predict {fig=f3-08-predict width=0.8}
Four closed surfaces. (A) A small sphere about a point charge $q$. (B) A cube that holds the same charge, off its centre. (C) A surface of the shape of a potato next to the charge, which does not hold it. (D) A box about the north pole of a bar magnet, with the south pole outside the box.
:::

Before you read on, write down your answers to these questions about @fig:ith-predict. Rank the electric flux out of the surfaces A, B and C, from the largest to the smallest. Is the flux out of the cube larger than the flux out of the sphere, because the cube is larger and its corners are far from the charge? Field lines of the charge cross the potato. Is the flux out of it zero, positive or negative? Field lines leave the north pole of the magnet in D, and most of them leave the box. Is the magnetic flux out of D positive? @sec:ith-gauss-law gives the answers for A, B and C, and @sec:ith-no-monopoles the answer for D.
