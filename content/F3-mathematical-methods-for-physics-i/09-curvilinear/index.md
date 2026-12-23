---
title: Curvilinear coordinates
---

Hold a compass needle that is free to tilt, called a dip needle, and it does not lie level. In Ho Chi Minh City its north end dips about $10^\circ$ below the horizontal, in Hanoi $32^\circ$ and in London $67^\circ$. In Singapore the north end tilts up by $13^\circ$ [@beggan2026]. The field of the Earth is close to the field of a small magnet at its centre (@fig:crv-opening). A flat map would split this field into east, north and up. For a ball, two other parts fit better: one along the radius, away from the centre, and one along the meridian, toward the south. Both follow a simple rule. They depend only on the distance $r$ from the centre and the angle $\theta$ from the axis.

::: figure fig:crv-opening {fig=f3-09-opening width=1}
The field of a small magnet at the centre of the Earth, which points to the south. At three places on one meridian the field is split into its part along the radius, $B_r$, and its part along the meridian, $B_\theta$. Compare the two parts at the three places, and the tilt of the field below the horizontal.
:::

Many fields of physics are of this kind. The gravity of a planet depends on the distance from its centre. The magnetic field of a wire depends on the distance from its axis. In a round tank of hot water, the temperature depends on the distance from the middle. Write them with the $x$, $y$ and $z$ of a box, and the simple form is hidden. Chapter 4 gave you coordinates that fit: polar $(r, \varphi)$ in the plane, cylindrical $(s, \varphi, z)$ round an axis, and spherical $(r, \theta, \varphi)$ round a point. This chapter writes the gradient, the divergence, the curl and the Laplacian of Chapters 5 and 6 in these coordinates.

One thing is new: the directions of the coordinates change from point to point. "Away from the centre" means along the axis at the North Pole, and in the plane of the equator at the equator. So each point has its own three unit vectors, and they turn as the point moves. We start with these turning vectors and use them for a car on a curve. Then we find the length of a small step in each system and build the four operators from it. After that, one line is enough to check the field of a point, a line or a planet. At the end you find the field of the Earth at your own place from the World Magnetic Model, and test it with your phone.

Math 3.0 gives the proofs. In math3:N2, the change of variables is in Chapter 11. The round coordinates and the Laplacian are in Chapters 11 and 15, and curves in the plane are in Chapter 3. Here each operator starts from a small step or a small box that you can draw, and ends with a number that you can check.

## Goals

After this chapter you can:

- write the unit vectors of polar, cylindrical and spherical coordinates at a point, and say how they turn as the point moves;
- write the velocity and the acceleration of a body in polar coordinates, and name the centripetal term and the Coriolis term;
- find the scale factors of a system from the length of a small step, and use them to write the gradient, the divergence, the curl and the Laplacian;
- check the field of a point mass, a wire or a planet in one line, and find the source of a field from its divergence or its curl;
- find the spherical parts of the Earth's magnetic field at your place in the World Magnetic Model, and compare them with your phone.

## Are you ready?

This chapter uses the polar, cylindrical and spherical coordinates of Chapter 4, the gradient of Chapter 5, and the divergence, the curl and the Laplacian of Chapter 6. Try the questions. If an answer is wrong, go back to the section named after the question.

::: check chk:crv-ready
1. Write $x$, $y$ and $z$ of the point with the spherical coordinates $r = \qty{2.0}{m}$, $\theta = 60^\circ$ and $\varphi = 90^\circ$. (@sec:mul-cylindrical-spherical)
2. Find the volume element of spherical coordinates, and the volume of the shell between $r = \qty{1.0}{m}$ and $r = \qty{1.1}{m}$. (@sec:mul-cylindrical-spherical)
3. Find $\nabla f$ for $f = x^2 + y^2 + z^2$. (@sec:grd-gradient)
4. Find $\nabla \cdot \mathbf{v}$ for $\mathbf{v} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$. (@sec:dvc-sources)
5. Differentiate $\cos(\omega t)$ and $\sin(\omega t)$ with respect to $t$, where $\omega$ is a constant. (@sec:ser-rates)
:::

## Predict

::: figure fig:crv-predict {fig=f3-09-predict width=0.8}
A field in space, drawn in a plane through the centre. All its arrows point away from the centre and have the same length. The two circles are cuts through two spheres round the centre, and a small curved box sits between them.
:::

In @fig:crv-predict every arrow points straight out and has the same length, so the field does not grow or shrink along its lines. Does it have a source, a positive divergence, at the box? If so, is the source stronger near the centre or far from it? Write down your answer before you read on. @sec:crv-divergence-curl gives ours, and in @exr:crv-predict-check you compute it.
