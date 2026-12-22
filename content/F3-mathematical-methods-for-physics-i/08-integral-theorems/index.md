---
title: Integral theorems
---

::: figure fig:ith-opening {fig=f3-08-opening width=1}
(a) A model of a small bar magnet, a point dipole of the moment \qty{0.25}{A.m^2} tilted by 30° from the vertical, off the centre of a closed box of the side \qty{10}{cm}. The field lines (thin) leave the north pole and come back to the south pole, and some of them cross the faces of the box. (b) The flux out through each face, in microwebers, found by adding the field over a fine grid on the face. It is positive out of the top and the right face (accent), near zero through the front and the back face, and negative through the bottom and the left face, where the field goes in. The six numbers add up to zero.
:::

Put a charge inside a closed surface of any shape: a sphere, a cube or a potato. The flux of the electric field out through it is the charge divided by $\varepsilon_0$, wherever the charge sits inside. Take the charge out, and the flux is zero. How can a surface know what is inside it?

Now put a small magnet inside a closed box, as in @fig:ith-opening. The flux through each face depends on where the magnet sits and how it is turned. In the model of the figure it runs from \qty{-1.4}{\mu Wb} on the bottom face to \qty{1.0}{\mu Wb} on the right face. But the sum over the six faces is zero, for any magnet in any box. You can check this with the magnetometer of your phone, a sensor of the magnetic field.

Both facts come from the divergence theorem: the flux out of a closed surface is the integral of the divergence over the region inside, for any field with smooth derivatives. A charge is a source of the electric field, so the flux counts the charge. The magnetic field has no source anywhere, even near the poles of a magnet, so its divergence and its flux out of a closed surface are zero.

Stokes' theorem does the same for a loop: the circulation of a field around a closed loop is the flux of its curl through any surface that the loop bounds. It ties the circulation of the magnetic field around a wire to the current, and that of the electric field in a loop of wire to a changing magnetic field. So each law of the field has an integral form, for a surface or a loop of any size, and a differential form, at each point. This chapter shows how to go from one to the other.

Chapters 6 and 7 built the divergence, the curl, the flux and the circulation; here they meet. Math 3.0 gives the proofs: Green's theorem in math3:N2, Chapter 13, the theorems in space in Chapter 15, and the single theorem for differential forms in Chapter 16 and in math3:G4. Here the theorems come from boxes and loops cut into small pieces, and their uses from physics: charges, magnets, currents, flows of water and the field of the Earth.

## Goals

After this chapter you can:

- state the divergence theorem and Stokes' theorem with their conditions, and check them on a cube, a can, a sphere, a disc, a bowl or a rectangle;
- turn Gauss's, Faraday's and Ampère's laws from the integral form into the differential form and back;
- derive the equation of continuity, and use it for a flow of water, a flow of gas and a current of charge;
- say where each theorem fails: at a point charge, in a region with a hole, or on a surface with no outside;
- find from the World Magnetic Model that the flux of the field of the Earth through a sphere is zero;
- measure the flux of a magnet out of a box with a phone, in the lab at the end of the chapter.

## Are you ready?

This chapter uses the divergence and the curl (Chapter 6), the flux and the circulation (Chapter 7) and triple integrals in spherical coordinates (Chapter 4). If you miss a question, read the part that it names.

::: check chk:ith-ready
1. Find the divergence and the curl of the field $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$. (Chapter 6, divergence and curl)
2. Find the flux of the field $\mathbf{F} = z\,\hat{\mathbf{z}}$ up through the square $0 \le x \le 1$, $0 \le y \le 1$ in the plane $z = 2$. (Chapter 7, flux through a surface)
3. Find the circulation of the field $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$ around the circle of radius 2 about the origin, run counterclockwise. (Chapter 7, circulation)
4. Find the volume of a ball of radius $a$ as a triple integral in spherical coordinates. (Chapter 4, spherical coordinates)
5. Find the outward unit normal of the sphere $x^2 + y^2 + z^2 = a^2$ at the point $(x, y, z)$. (Chapter 7, the normal of a surface)
:::

## Predict

::: figure fig:ith-predict {fig=f3-08-predict width=0.8}
Four closed surfaces. (A) A small sphere about a point charge $q$. (B) A cube that holds the same charge, off its centre. (C) A potato-shaped surface next to the charge, not around it. (D) A box about the north pole of a bar magnet, with the south pole outside the box.
:::

Before you read on, answer these questions about @fig:ith-predict. Rank the electric flux out of A, B and C, from the largest to the smallest. Is the flux out of the cube larger, because its corners are far from the charge? Field lines of the charge cross the potato: is the flux out of it zero, positive or negative? Most field lines from the north pole in D leave the box: is the magnetic flux out of D positive? @sec:ith-gauss-law gives the answers for A, B and C, and @sec:ith-no-monopoles the answer for D.
