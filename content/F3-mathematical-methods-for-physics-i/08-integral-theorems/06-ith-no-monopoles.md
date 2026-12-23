---
title: No magnetic monopoles
---

Saw a bar magnet in two, to get its north pole on its own. It does not work: each half has a north pole and a south pole again. Saw a half in two, and you have two more small magnets, never a single pole.

An electric field is different. It starts on positive charges and ends on negative ones, and Gauss's law counts them. No one has found a magnetic charge, a north pole on its own, which is called a magnetic monopole. So Gauss's law for the magnetic field has a zero on the right. This section writes it in its two forms, answers the last question of @fig:ith-predict, and checks the law on the field of the whole Earth.

## The law in two forms

For each closed surface $S$,
$$ \oint_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = 0 , $$ {#eq:ith-no-monopoles-integral}
and at each point,
$$ \nabla\cdot\mathbf{B} = 0 . $$ {#eq:ith-no-monopoles-differential}
The divergence theorem links the two, as in @sec:ith-gauss-law, with no charge on the right. This is @eq:bsv-div-b. It is Gauss's law for a world with no magnetic charge. Each field line of $\mathbf{B}$ that enters a closed surface must leave it again, so the lines have no ends: they close on themselves, or they run on without end.

As in @sec:ith-stokes-theorem, two surfaces with the same edge close a region, and the flux of $\mathbf{B}$ out of it is zero. So the flux of $\mathbf{B}$ through a surface depends only on its edge. That is why Faraday's law can speak of "the flux through a loop" without naming the surface.

## The box about a pole

The box D of @fig:ith-predict holds the north pole of a bar magnet, and the south pole is outside. Field lines leave the north pole in all directions, and most of them leave the box through its faces, so the flux out looks positive. It is not. The lines do not start at the pole: they run on through the magnet, from the south pole to the north pole (@fig:ith-magnet-lines). Each line that leaves the box came into it inside the magnet, through the face that the magnet crosses. The total flux is zero.

A pole is where the field lines crowd together as they leave the iron, not a source of them. That is why a saw never frees one (@fig:bsv-magnet-cut). The field of a magnet is the sum of the fields of its electrons. Their spins and orbits act as small current loops, and the field of a current loop has zero divergence. Searches for monopoles in cosmic rays, in old rocks and in particle accelerators have found none (@sec:bsv-differential). If one were found, the right side of @eq:ith-no-monopoles-differential would become a density of magnetic charge, as for the electric field.

::: figure fig:ith-magnet-lines {fig=f3-08-magnet-lines width=1}
(a) The field lines of a bar magnet, outside and inside the magnet. Inside, the lines run from the south pole to the north pole, so each line is a closed loop. (b) A box about the north pole. The lines leave the box through the other five faces and through the rest of the sixth face. They come into it through the part of the sixth face that the magnet crosses (accent), where the field inside the magnet is strong. The flux in is equal to the flux out.
:::

## The flux of the Earth

The magnetic field of the Earth comes from currents in its liquid core. At the ground its size runs from about \qty{22}{\mu T}, over South America, to about \qty{67}{\mu T}, south of Australia. Over most of the northern half of the globe it points into the ground, and over most of the southern half out of it. The World Magnetic Model of 2025 gives this main field of the core as a sum of terms up to the degree 12. NOAA and the British Geological Survey fit its 168 coefficients to the data of satellites and observatories [@chulliat2025]. It leaves out the fields of the crust and of currents above the Earth.

@fig:ith-wmm-br shows the outward component $B_r$ of the model field on the sphere of radius $a = \qty{6371.2}{km}$, the reference radius of the model. Where $B_r$ is positive the field comes out of the sphere, and where it is negative the field goes in.

::: figure fig:ith-wmm-br {fig=f3-08-wmm-br width=1}
The radial component $B_r$ of the field of the World Magnetic Model at 2025.0 on the sphere of radius \qty{6371.2}{km}, in microtesla. The cells are 5 degrees by 5 degrees, from the data set `wmm2025`. Positive values (the field comes out, accent shades) cover most of the southern half, with the largest value \qty{66.5}{\mu T} south of Australia. Negative values (the field goes in, grey) cover most of the northern half, with the most negative value \qty{-60.7}{\mu T} over Siberia. The thick line is $B_r = 0$; it does not follow the equator. The positive part covers 52.3 % of the area of the sphere.
:::

::: example ex:ith-earth-flux (The flux out of the Earth)
The data set `wmm2025` sums $B_r\,\Delta A$ over the cells of a grid on the sphere of radius $a = \qty{6.3712e6}{m}$, with the midpoint of each cell. On a grid of 0.5 degree, the cells where $B_r$ is positive give the outward flux $\Phi_\text{out} = \qty{7.8555e9}{Wb}$, and the cells where it is negative give the inward flux $\Phi_\text{in} = \qty{-7.8555e9}{Wb}$. The net flux on the grids of 5, 2, 1 and 0.5 degrees is \qty{-4.1e5}{Wb}, \qty{-6.7e4}{Wb}, \qty{-1.7e4}{Wb} and \qty{-4.2e3}{Wb}. Check the size of the outward flux with an estimate and with the dipole part of the model, and decide what the net flux of the model is.

*Estimate.* The field is near \qty{30}{\mu T} on half of the sphere, whose area is $2\pi a^2$, so the outward flux is about $\qty{3e-5}{T} \times \qty{2.5e14}{m^2} = \qty{7.5e9}{Wb}$.

*Dipole part.* The first three terms of the model are a dipole field at the centre, with the size $B_0 = \qty{2.9735e-5}{T}$ at the equator of its axis. On the sphere, a dipole has $B_r = 2B_0\cos\theta$, with $\theta$ the angle from its axis on the side where the field comes out. The outward flux is the integral over that half,
$$ \Phi_\text{dip} = \int_0^{2\pi}\!\int_0^{\pi/2} 2B_0\cos\theta\,a^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = 2\pi B_0 a^2 = \qty{7.584e9}{Wb} , $$
which the data set gives too. The terms of higher order add \qty{0.27e9}{Wb} of flux out and the same flux in.

*Net flux.* On the finest grid the net flux is $\qty{4.2e3}{Wb}/\qty{7.8555e9}{Wb}$, about 5 parts in ten million, of the flux out. Each time the step of the grid halves, it falls by a factor of 4, as the error of the midpoint rule does. So the sum goes to zero as the cells shrink: the net flux of the model is zero.

*Check.* The units: a tesla times a square metre is a weber. The flux in and the flux out agree to five digits, and $\nabla\cdot\mathbf{B} = 0$ for each term of the model.
:::

The example checks the arithmetic of a sum over a sphere, but not the law. The model is built from a potential whose terms all have zero net flux. Its authors left out a monopole term, because no monopole has been found. To test the law you must measure on a closed surface. The lab at the end of the chapter does this with a magnet in a box and the magnetometer of a phone. In the model of @fig:ith-opening the six face fluxes run from \qty{-1.4}{\mu Wb} to \qty{1.0}{\mu Wb}, two of them near zero, and they add up to zero. In the lab their sum must be zero within the errors of the readings.

## What the law hides

A zero net flux says nothing about the flux through a part of a surface. Out of the part of the Earth's sphere where $B_r$ is positive comes a flux of \qty{7.86e9}{Wb}. Nor does the law fix the field, for the same reason as Gauss's law: it gives one number per point, and the field has three components. Ampère's law adds the curl. The two laws together give the field of steady currents, if it goes to zero far away.

The differential form also needs a smooth field. At the face of a magnet, the field inside and outside can differ in size and direction. There you use the integral form on a thin box across the face. It shows that the normal component of $\mathbf{B}$ is the same on both sides.

::: check chk:ith-no-monopoles
1. Which of these could be a magnetic field: $\mathbf{B} = B_0(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} - 2z\,\hat{\mathbf{z}})/a$ or $\mathbf{B} = B_0(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}})/a$, with constants $B_0$ and $a$? Give a reason.
2. A magnet sits in a closed box. A phone reads the flux \qty{1.2}{\mu Wb} out of the top face, and the four side faces give \qty{-0.3}{\mu Wb} in total. What should the bottom face give?
3. Say why the six face fluxes of a real measurement on a box, as in the lab, do not add up to exactly zero, and how you would decide whether the sum agrees with zero.
:::
