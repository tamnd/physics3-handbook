---
title: Notes
---

## History

::: note {for=history}
Gabriel Lamé came to curvilinear coordinates from the steady flow of heat in bodies of curved shape. He gathered his methods in a book of lessons in 1859 [@lame1859]. It starts with the change from $x$, $y$, $z$ to any orthogonal coordinates. Then comes the motion of a point in such coordinates, which leads to the theory of relative motion of Coriolis. The steady temperature in bodies of round and other shapes follows. The last subject is elasticity, with spherical and cylindrical walls as examples. His main tool is the "differential parameter" of a coordinate, the change of the coordinate per unit length. It is the inverse of the scale factor of @sec:crv-scale-factors, and the scale factors $h_i$ are often called the Lamé coefficients after him. The determinant of the partial derivatives, whose value $r^2\sin\theta$ is the factor of the spherical volume element, is due to Carl Gustav Jacob Jacobi in 1841 [@jacobi1841].
:::

## Where it goes

You will need the operators of this chapter each time a field has a round shape. They have already taken you from the potential of a small magnet to the field of the Earth (@sec:crv-earth-field). You then measured that field with a phone (@lab:crv-field-here). The flux of $\nabla(1/r)$ out of a sphere was the divergence theorem of Chapter 8, applied to a point source. In E1 you compute the divergence of the electric field in spherical coordinates and the capacitance of coaxial cylinders. F4 takes up the separation of variables and the special functions that it brings.

## Data

The World Magnetic Model of 2025, made by NOAA and the British Geological Survey, holds for 2025.0 to 2030.0 and gives the main field of the core as 168 coefficients to the degree 12, each with its rate of change [@chulliat2025]. It leaves out the field of the crust and of the currents above the Earth. The data set `wmm2025` holds the coefficients and a program that checks its sums against the test values of the model.

## Other books

Boas [@boas2006, Chapter 10] derives the scale factors and the operators in orthogonal curvilinear coordinates. Griffiths [@griffiths2017, Chapter 1] gives the operators in spherical and cylindrical coordinates in the form that physics uses, with their derivation in an appendix. Riley, Hobson and Bence [@riley2006, Chapter 10] treat cylindrical, spherical and general curvilinear coordinates.
