---
title: Curvilinear coordinates
---

Hold a compass needle that is free to tilt, as a dip needle is, and it does not lie level. In Ho Chi Minh City its north end dips about $10^\circ$ below the horizontal, in Hanoi $32^\circ$ and in London $67^\circ$, and in Singapore the north end tilts up by $13^\circ$ [@beggan2026]. The field of the Earth is close to the field of a small magnet at its centre (@fig:crv-opening). Its natural parts are not east, north and up on a flat map, but the part along the radius, away from the centre, and the part along the meridian, toward the south. Both change from place to place in a simple way, with the distance $r$ from the centre and the angle $\theta$ from the axis.

::: figure fig:crv-opening {fig=f3-09-opening width=1}
The field of a small magnet at the centre of the Earth, which points to the south. At three places on one meridian the field is split into its part along the radius, $B_r$, and its part along the meridian, $B_\theta$. Compare the two parts at the three places, and the tilt of the field below the horizontal.
:::

Many fields of physics are of this kind. The gravity of a planet depends on the distance from its centre, the magnetic field of a wire on the distance from its axis, and the temperature in a round tank of hot water on the distance from its middle. For each of them, the coordinates $x$, $y$ and $z$ of a box hide the simple form. Chapter 4 gave the round coordinates and their volume elements: polar coordinates $(r, \varphi)$ in the plane, cylindrical coordinates $(s, \varphi, z)$ round an axis, and spherical coordinates $(r, \theta, \varphi)$ round a point. This chapter writes the gradient, the divergence, the curl and the Laplacian of Chapters 5 and 6 in these coordinates.

The new step is that the directions of the coordinates change from point to point. The direction away from the centre at the North Pole is up the axis, and at the equator it is along the equator plane. So each point has its own three unit vectors, and they turn as the point moves. The chapter starts with these turning vectors and the motion of a car on a curve, finds the size of a small step in each system, and builds the four operators from it. Then each field of a point, a line or a planet takes one line to check. The last part reads the field of the Earth at your place from the World Magnetic Model and compares it with the magnetometer of your phone.

Math 3.0 gives the proofs. The change of variables is in math3:N2, Chapter 11, polar, cylindrical and spherical coordinates and the Laplacian in Chapters 11 and 15, and curves in the plane in Chapter 3. Here each operator starts from a small step or a small box that you can draw, and ends with a number that you can check.

## Goals

After this chapter you can:

- write the unit vectors of polar, cylindrical and spherical coordinates at a point, and say how they turn as the point moves;
- write the velocity and the acceleration of a body in polar coordinates, and name the centripetal term and the Coriolis term;
- find the scale factors of a system from the length of a small step, and use them to write the gradient, the divergence, the curl and the Laplacian;
- check the fields of a point mass, a wire and a planet in one line each, and find the source of a field from its divergence or its curl;
- read the magnetic field of the Earth in spherical parts at your place from the World Magnetic Model, and compare it with your phone.

## Are you ready?

This chapter uses the polar, cylindrical and spherical coordinates of Chapter 4, the gradient of Chapter 5, and the divergence, the curl and the Laplacian of Chapter 6. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:crv-ready
1. Write $x$, $y$ and $z$ of the point with the spherical coordinates $r = \qty{2.0}{m}$, $\theta = 60^\circ$ and $\varphi = 90^\circ$. (@sec:mul-cylindrical-spherical)
2. Find the volume element of spherical coordinates, and the volume of the shell between $r = \qty{1.0}{m}$ and $r = \qty{1.1}{m}$. (@sec:mul-cylindrical-spherical)
3. Find $\nabla f$ for $f = x^2 + y^2 + z^2$. (@sec:grd-gradient)
4. Find $\nabla \cdot \mathbf{v}$ for $\mathbf{v} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$. (@sec:dvc-sources)
5. Differentiate $\cos(\omega t)$ and $\sin(\omega t)$ with respect to $t$, where $\omega$ is a constant. (@sec:ser-rates)
:::

## Predict

::: figure fig:crv-predict {fig=f3-09-predict width=0.8}
A field in space whose arrows all point away from the centre and all have the same length, drawn in a plane through the centre. A small curved box sits between two spheres round the centre, which cut the plane in the two circles.
:::

Before you read on, write down your answer to this question about @fig:crv-predict. Every arrow points straight out and has the same length, so the field does not grow or shrink along its lines. Does it have a source, a positive divergence, at the box? If so, is the source stronger near the centre or far from it? @sec:crv-divergence-curl gives the answer, and @exr:crv-predict-check asks you to compute it.
