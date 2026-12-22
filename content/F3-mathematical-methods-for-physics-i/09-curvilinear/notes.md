---
title: Notes
---

## History

::: note {for=history}
Gabriel Lamé came to curvilinear coordinates from the steady flow of heat in bodies of curved shape, and gathered his methods in a book of lessons in 1859 [@lame1859]. It writes the change from $x$, $y$, $z$ to any orthogonal coordinates, then the motion of a point in such coordinates, which leads to the theory of relative motion of Coriolis, then the steady temperature in bodies of round and other shapes, and last the equations of elasticity, with spherical and cylindrical walls as examples. His main tool, the "differential parameter" of a coordinate, is the change of the coordinate per unit length, the inverse of the scale factor of @sec:crv-scale-factors; the scale factors $h_i$ are often called the Lamé coefficients after him. The determinant of the partial derivatives, whose value $r^2\sin\theta$ is the factor of the spherical volume element, is due to Carl Gustav Jacob Jacobi in 1841 [@jacobi1841].
:::

## Where it goes

The operators of this chapter come back each time a field has a round shape. Chapter 8 joins the small curved boxes into large ones, and the flux of $\nabla(1/r)$ out of a sphere becomes the divergence theorem applied to a point source. In @sec:crv-earth-field the potential of a small magnet becomes the field of the Earth, and @lab:crv-field-here measures it with a phone. Outside this volume, E1 computes the divergence of the electric field in spherical coordinates and the capacitance of coaxial cylinders, and F4 takes up the separation of variables and the special functions that it brings.

## Data

The World Magnetic Model of 2025, made by NOAA and the British Geological Survey, holds for 2025.0 to 2030.0 and gives the main field of the core as 168 coefficients to the degree 12, each with its rate of change [@chulliat2025]. It leaves out the field of the crust and of the currents above the Earth. The data set `wmm2025` holds the coefficients and a program that checks its sums against the test values of the model.

## Other books

Boas [@boas2006, Chapter 10] derives the scale factors and the operators in orthogonal curvilinear coordinates. Griffiths [@griffiths2017, Chapter 1] gives the operators in spherical and cylindrical coordinates in the form that physics uses, with their derivation in an appendix. Riley, Hobson and Bence [@riley2006, Chapter 10] treat cylindrical, spherical and general curvilinear coordinates.
