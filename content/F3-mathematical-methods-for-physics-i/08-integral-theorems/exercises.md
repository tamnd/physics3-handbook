---
title: Exercises
---

## Gauss's theorem and Gauss's law

::: exercise exr:ith-box-sphere {level=1 kind=computation}
The field $\mathbf{F} = xy\,\hat{\mathbf{x}} + yz\,\hat{\mathbf{y}} + zx\,\hat{\mathbf{z}}$ is given in pure numbers. (a) Find its flux out of the box $1 \le x \le 2$, $0 \le y \le 2$, $0 \le z \le 1$ face by face, and then with the divergence theorem. (b) Show that the result is the divergence at the centre of the box times the volume of the box. Why does this hold for this field, and not for every field? (c) Without a surface integral, find the flux out of the sphere of radius 1 about the origin, and out of the sphere of radius 1 about the point $(1, 1, 1)$.
:::

::: exercise exr:ith-cone-volume {level=1 kind=derivation}
Use @eq:ith-volume. (a) A cone or a pyramid has its tip at the origin and a flat base of area $A$ in a plane at the distance $h$ from the tip. Show that its volume is $V = Ah/3$, whatever the shape of the base. (b) Find the volume of a cube of side $\ell$ with one corner at the origin in the same way. (c) Show that the formula gives the same volume wherever the origin is. Check it on a ball of radius $a$, first with the origin at the centre and then on the surface.
:::

::: exercise exr:ith-cloud-layer {level=1 kind=context}
A thundercloud holds a layer of positive charge. Model it as a flat slab of thickness $2d$, with $d = \qty{500}{m}$ and the uniform charge density $\rho_q = \qty{1.0}{nC/m^3}$, wide in both horizontal directions. Leave out the ground and the other charges of the cloud. (a) Use a box that crosses the layer, and the symmetry, to find the field inside and outside the layer as a function of the height $z$ from its middle. (b) Find the field at the edge and at $z = \qty{250}{m}$ (@fig:ith-exr-slab). (c) Check the field inside with the differential form of Gauss's law. (d) The real layer is about \qty{5}{km} across. Find its charge, and its field at \qty{20}{km}, where it looks like a point. Where does the model of a wide slab hold?
:::

::: figure fig:ith-exr-slab {fig=f3-08-exr-slab width=0.7}
The vertical field $E_z$ of a layer of charge \qty{1}{km} thick with $\rho_q = \qty{1.0}{nC/m^3}$, against the height $z$ from its middle. Inside the layer (shaded) the field grows in a straight line from \qty{-5.65e4}{V/m} to \qty{5.65e4}{V/m} (accent). Outside it is constant. The dot marks \qty{2.82e4}{V/m} at $z = \qty{250}{m}$.
:::

::: exercise exr:ith-geiger {level=2 kind=context}
A Geiger counter is a metal tube of radius $b = \qty{1.0}{cm}$ with a thin wire of radius $a = \qty{25}{µm}$ on its axis, filled with a gas. The wire is held at $V_0 = \qty{500}{V}$ above the tube, and the charges sit on the surfaces of the two metals. Let $\lambda$ be the charge per length of the wire. (a) Use Gauss's law on a cylinder of radius $s$ and length $\ell$ about the axis to show that $E = \lambda/(2\pi\varepsilon_0 s)$ between the wire and the tube, away from the axis. Why does the charge of the tube not appear? (b) The voltage is the integral of $E$ from $a$ to $b$. Find $\lambda$, and the field at the surface of the wire and at the tube. (c) Suppose that an electron starts an avalanche of ions only where $E > \qty{1.0e6}{V/m}$. How close to the axis must it be? Why is the wire thin?
:::

::: exercise exr:ith-shell-hole {level=3 kind=derivation}
A thin spherical shell of radius $R = \qty{0.15}{m}$ carries the charge $Q = \qty{10}{nC}$, spread evenly. A small round hole of radius $b = \qty{1.0}{cm}$ is cut into it, and the charge of the cut piece is taken away (@fig:ith-exr-shell-hole). (a) Gauss's law on a sphere inside the shell, about its centre, still gives zero flux. Show that the field inside is not zero all the same, and say which step of the argument for the whole shell fails. (b) Find the field at the centre of the shell, its size and its direction. (c) Find the field at the centre of the hole, and compare it with the field right outside the whole shell.
:::

::: figure fig:ith-exr-shell-hole {fig=f3-08-exr-shell-hole width=0.6}
A cut through a charged shell of radius \qty{0.15}{m} with a hole at the top (drawn larger than its radius of \qty{1.0}{cm}). The field at the centre is \qty{4.44}{V/m}, toward the hole (accent arrow). The field in the hole is \qty{1997}{V/m}, outward, half of the \qty{3994}{V/m} right outside the whole shell.
:::

::: exercise exr:ith-core-planet {level=3 kind=derivation}
Model the Earth as a core of radius $r_c = \qty{3.48e6}{m}$ and uniform density $\rho_c$ inside a mantle of uniform density $\rho_m$. The core has the mass $M_c = \qty{1.940e24}{kg}$ of PREM, as in @ex:ith-earth-gravity. The whole Earth has $GM = \const{GM_E}$ and the radius $R = \const{R_E_mean}$, with $G = \const{G}$. (a) Find $\rho_c$ and $\rho_m$. (b) Show from Gauss's law for gravity that $\mathrm{d}g/\mathrm{d}r = 4\pi G(\rho - \tfrac23\bar\rho)$, where $\rho$ is the density at the radius $r$ and $\bar\rho$ the mean density inside it. (c) Does $g$ rise or fall right above the core? Find the radius where $g$ is smallest in the mantle, and its value there (@fig:ith-exr-two-layer). (d) Compare with the curve of PREM in @fig:ith-earth-gravity. What does the model leave out?
:::

::: figure fig:ith-exr-two-layer {fig=f3-08-exr-two-layer width=0.8}
The gravity inside a model Earth of two uniform layers against the distance from the centre (accent). It grows in a straight line to \qty{10.69}{m/s^2} at the core, at \qty{3480}{km}. It falls to \qty{9.30}{m/s^2} at \qty{4987}{km} and rises to \qty{9.82}{m/s^2} at the surface. The dashed line is a uniform Earth.
:::

::: exercise exr:ith-earth-charge {level=1 kind=estimation}
In fair weather the air near the ground holds an electric field of about \qty{100}{V/m}, pointing down. (a) Take the Earth as a sphere of radius \const{R_E_mean} with this field all over it, and find the charge of the Earth. (b) At the height of \qty{10}{km} the field is about \qty{5}{V/m}. How much charge is in the air below that height, and what is its mean density? (c) A current density of about \qty{2}{pA/m^2} flows down through the air everywhere in fair weather. Find the whole current, and the time it would take to bring the charge of the Earth to zero. What does your answer say?
:::

## Continuity

::: exercise exr:ith-blood {level=1 kind=estimation}
The heart pumps blood into the aorta, of radius about \qty{1.2}{cm}, at a mean speed of about \qty{0.20}{m/s}. In the capillaries, the narrowest vessels, of radius about \qty{4}{µm}, the blood moves at about \qty{0.5}{mm/s}. (a) Find the volume of blood that the heart pumps each second and each minute. (b) Treat all the capillaries together as one pipe, and use the equation of continuity for a liquid to find their whole cross-section. How many capillaries are there? (c) A capillary is about \qty{1}{mm} long. How much blood is in the capillaries at one time? Which assumptions did you make?
:::

::: exercise exr:ith-traffic {level=2 kind=context}
On a road with one lane, let $n$ be the number of cars per kilometre and $j = nv$ the number of cars per hour that pass a point. (a) Take the stretch of road between $x$ and $x + \Delta x$ as the region, and show that $\partial n/\partial t + \partial j/\partial x = 0$ where no car joins or leaves the road. (b) The cars run at \qty{90}{km/h} with 20 cars per kilometre. Then an accident \qty{0.50}{km} ahead lets only 1200 cars an hour pass, while 1800 an hour still arrive. How many cars are added to the stretch in \qty{6.0}{min}, and what is then its mean number per kilometre? (c) If 1200 cars an hour leave the jam at this density, how fast do they move in it? (d) How must the law change at an exit?
:::

::: exercise exr:ith-capacitor {level=2 kind=derivation}
Two square plates of area $A = \qty{0.010}{m^2}$ face each other at the distance $d = \qty{1.0}{mm}$. From $t = 0$ the current $I = I_0 e^{-t/\tau}$, with $I_0 = \qty{8.0}{nA}$ and $\tau = \qty{0.10}{s}$, flows onto one plate, and the same current leaves the other. (a) Use a closed surface round the first plate to find its charge $Q(t)$, its value at $t = \tau$ and its final value. (b) Use Gauss's law on a flat box with one face in the metal of the plate and one in the gap to show that $E = Q/(\varepsilon_0 A)$ between the plates. Say what you assume. Find the final field and the voltage $Ed$. (c) Show that $\varepsilon_0 A\,\partial E/\partial t = I$ at each time, and find $\partial E/\partial t$ at $t = 0$. How does this settle the puzzle of the two surfaces at the end of @sec:ith-faraday-ampere?
:::

## Green, Stokes, Faraday and Ampère

::: exercise exr:ith-square-circulation {level=1 kind=computation}
The field $\mathbf{F} = xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ is given in pure numbers. (a) Find its circulation counterclockwise round the unit square $0 \le x, y \le 1$, side by side, and then with Green's theorem. (b) Show that a square of side $\ell$, with its sides along the axes and its centre at $(x_0, y_0)$, has the circulation $x_0\ell^2$. (c) On the $x$ axis the field is $x^2\,\hat{\mathbf{y}}$, and its lines are straight. Why does a small paddle wheel there turn all the same, and which way?
:::

::: exercise exr:ith-field-area {level=2 kind=computation}
You walk round a field with a phone that records your position in metres east and north of the gate: $(0, 0)$, $(60, 0)$, $(80, 40)$, $(30, 70)$ and $(-10, 40)$, and back to the gate, along straight edges (@fig:ith-exr-field-polygon). (a) Show from @eq:ith-area that a straight edge from $(x_1, y_1)$ to $(x_2, y_2)$ adds $\tfrac12(x_1 y_2 - x_2 y_1)$, so that a polygon with the corners $(x_i, y_i)$ in order has the area $A = \tfrac12 \sum_i (x_i y_{i+1} - x_{i+1} y_i)$. (b) Find the area of the field. (c) What does the sum give if you walk round the other way? (d) The phone puts the corner $(80, 40)$ \qty{3}{m} too far east. By how much does the area change? Which errors of a corner matter most?
:::

::: figure fig:ith-exr-field-polygon {fig=f3-08-exr-field-polygon width=0.6}
A field walked from the gate at $(0, 0)$ through the corners $(60, 0)$, $(80, 40)$, $(30, 70)$ and $(-10, 40)$, in metres, counterclockwise (arrows). Its area is \qty{4350}{m^2}. The corner $(80, 40)$ moved \qty{3}{m} east (open circle, dashed edges) adds a thin sliver of \qty{105}{m^2} (accent).
:::

::: exercise exr:ith-vortex {level=2 kind=derivation}
The field $\mathbf{F} = (-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/(x^2 + y^2)$, in pure numbers, is defined everywhere but at the origin. (a) Show that its curl is zero wherever it is defined. (b) Find its circulation counterclockwise round the square with the corners $(\pm 1, \pm 1)$, side by side. (c) Do the same for the square $2 \le x \le 3$, $0 \le y \le 1$, and check the result with Green's theorem. (d) Apply Green's theorem to the region between the square of (b) and a small circle about the origin. Explain why every loop that goes once round the origin gives the same circulation (@fig:ith-exr-vortex-loops).
:::

::: figure fig:ith-exr-vortex-loops {fig=f3-08-exr-vortex-loops width=0.7}
Arrows of the field $(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/(x^2 + y^2)$, which circle the origin and grow toward it. The square with the corners $(\pm 1, \pm 1)$ holds the origin and has the circulation $2\pi$ (accent), as has the dashed circle of radius 0.4 inside it. The square $2 \le x \le 3$, $0 \le y \le 1$ does not hold it and has the circulation 0.
:::

::: exercise exr:ith-bowl {level=2 kind=computation}
The field $\mathbf{F} = -y^3\,\hat{\mathbf{x}} + x^3\,\hat{\mathbf{y}}$ is given in pure numbers. The unit circle in the plane $z = 0$ is the edge of the unit disc and of the upper half of the unit sphere, the bowl. (a) Find the circulation round the circle, counterclockwise as seen from $+z$. (b) Find the curl, and its flux up through the disc. (c) Find its flux out through the bowl, in spherical coordinates. (d) Add the term $xz\,\hat{\mathbf{y}}$ to the field. Show that the circulation and the flux through the disc do not change. Show that the flux through the bowl does not change either, although the curl on the bowl does.
:::

::: exercise exr:ith-coax {level=2 kind=computation}
A coaxial cable has an inner wire of radius $a = \qty{0.50}{mm}$ and a thin outer tube of radius $b = \qty{2.3}{mm}$. The current $I = \qty{2.0}{A}$ flows along the wire, spread evenly over its cross-section, and back along the tube. (a) Use Ampère's law on circles about the axis to find the field $B$ at the distance $s$ from the axis, inside the wire, between the wire and the tube, and outside. (b) Find $B$ at $s = a/2$, $a$ and $b$, and compare with the field of the Earth, about \qty{5e-5}{T} (@fig:ith-exr-coax). (c) Find the magnetic flux per metre of cable through a strip from the wire to the tube, in a plane through the axis. (d) Why does the cable not turn a compass beside it, while a single wire with the same current does?
:::

::: figure fig:ith-exr-coax {fig=f3-08-exr-coax width=0.8}
(a) A cut through a coaxial cable. The wire of radius \qty{0.50}{mm} carries \qty{2.0}{A} out of the page, and the tube of radius \qty{2.3}{mm} carries it back. A dashed circle of Ampère's law lies between them. (b) The field against the distance from the axis. It grows in a straight line to \qty{8.0e-4}{T} at the surface of the wire, falls as $1/s$ to \qty{1.74e-4}{T} at the tube (accent), and is zero outside.
:::

## No magnetic charge, data and computation

::: exercise exr:ith-magnet-end {level=2 kind=context}
A magnet has the shape of a cylinder of radius $a = \qty{5.0}{mm}$. Inside it the field is about $B = \qty{0.40}{T}$, along its axis, from its south end to its north end. Take a sphere round the north end only, so that the sphere cuts the magnet across its middle (@fig:ith-exr-magnet-end). (a) The field lines leave the sphere through the part outside the magnet. Find the flux out through that part, and say where the lines come back in. (b) A model with a magnetic charge at each end, like an electric dipole, gives a field inside the magnet from north to south. What would it give for the flux out of the sphere? Which measurement decides between the models? (c) A phone carried over the part of the sphere outside the magnet finds the flux \qty{3.1e-5}{Wb}, out of the sphere. Does this show a magnetic charge?
:::

::: figure fig:ith-exr-magnet-end {fig=f3-08-exr-magnet-end width=0.7}
A cylindrical magnet (S and N ends) with field lines that leave its north end, loop round outside and enter its south end. Inside the magnet they run from S to N. A sphere (dashed) round the north end cuts the magnet across its middle. The flux of \qty{3.14e-5}{Wb} enters the sphere through the cut, inside the magnet (accent), and leaves through the rest of it.
:::

::: exercise exr:ith-wmm-hemisphere {level=2 kind=data}
The file `br-sphere.csv` of the data set `wmm2025` gives $B_r$ on the sphere of radius $a = \qty{6371.2}{km}$, on cells of 5 degrees, with their areas. (a) Add $B_r\,\Delta A$ over the cells of the northern half and over those of the southern half. (b) The model holds only outside the Earth. Show that the northern flux fixes the flux through the disc of the equator, which runs through the core, and say what you assume. (c) The terms of degree $n$ and order 0 of the model give $B_r = (n + 1)\,g_n^0\,P_n(\cos\theta)$ at $r = a$, with $P_1(\mu) = \mu$ and $P_3(\mu) = (5\mu^3 - 3\mu)/2$. Show that the terms of order $m \ne 0$ and those of even $n$ give no flux through the northern half. Find the flux from $n = 1$ and $n = 3$, with $g_1^0 = \qty{-29351.8}{nT}$ and $g_3^0 = \qty{1361.0}{nT}$ from the file `wmm2025-coefficients.csv`. (d) The cells with $B_r > 0$ give the flux \qty{7.855e9}{Wb} out (@ex:ith-earth-flux). Why is this more than the size of the flux through the southern half?
:::

::: exercise exr:ith-go-cube {level=2 kind=computation}
Write a program that finds the flux of a field out of the cube $-1 \le x, y, z \le 1$ in three ways, with $n$ parts along each edge. (i) Cut each face into $n \times n$ squares, taken at their centres. (ii) Add the fluxes out of the $n^3$ small cubes, each with its six faces taken at their centres. (iii) Add $(\nabla\cdot\mathbf{F})\,\Delta V$ at the centres of the small cubes. (a) For the field $(x^3, y^3, z^3)$, compute the three sums for $n = 2$, 8 and 32. Show that (i) and (ii) agree to rounding for every $n$, and explain why. (b) How does the error of (iii) fall with $n$? (c) For the field $(\mathbf{r} - \mathbf{p})/\lvert\mathbf{r} - \mathbf{p}\rvert^3$ of a point charge at $\mathbf{p} = (0.13, 0.21, 0.37)$, compute (i) for $n = 4$, 16 and 64, and compare with $4\pi$ (@fig:ith-exr-go-cube). What does (iii) give, and which condition of @thm:ith-divergence fails?
:::

::: figure fig:ith-exr-go-cube {fig=f3-08-exr-go-cube width=0.8}
The errors of two sums on the cube against the number $n$ of parts along an edge, from 2 to 64, on logarithmic axes. The sum of the divergence of $(x^3, y^3, z^3)$ misses 24 by $24/n^2$, from 6 to $5.9 \times 10^{-3}$ (dots). The flux of a point charge through the faces misses $4\pi$ by 0.564 at $n = 2$ and $7.6 \times 10^{-4}$ at $n = 64$ (accent squares). Both follow the dashed slope of $1/n^2$.
:::

## The magnet box lab

::: exercise exr:ith-lab-earth {level=1 kind=estimation}
The field of the Earth in @lab:ith-magnet-box has the size \qty{50}{\mu T} and points down at 60° below the horizontal, and each face of the box has the area \qty{0.01}{m^2}. (a) Keep the box still and carry the phone round it, with its back on each face in turn. Show that the field of the Earth adds a flux to each face but nothing to the net flux. (b) In the lab the box turns and the phone lies flat on top. What flux does the field of the Earth add to each face, and to the net flux, if you do not take the background away? Compare with the uncertainty \qty{0.061}{\mu Wb} of the lab. (c) A phone reads \qty{5}{\mu T} too much along its $z$ axis, from a piece of steel inside it. What does this do to the net flux in the way of (a), and in the way of the lab? Which step of the lab takes it away?
:::

::: exercise exr:ith-lab-touch {level=2 kind=derivation}
You tape the magnet of @lab:ith-magnet-box flat on the inside of the bottom face, with its axis along the outward normal. Model it as a point dipole of the moment $m = \qty{0.25}{A.m^2}$ at the depth $d = \qty{6}{mm}$ under the outside of the face, a rough model this close. Use $\mu_0 = \const{mu_0}$. Take the face as a plane, with its normal $\hat{\mathbf{z}}$ pointing out of the box. At the distance $s$ from the point straight over the magnet, the normal component of the field on the plane is
$$ B_z = \frac{\mu_0 m}{4\pi}\,\frac{2d^2 - s^2}{(s^2 + d^2)^{5/2}} . $$
(a) Show that the flux out through the disc of radius $s$ about that point is $\Phi(s) = \mu_0 m s^2/\bigl(2(s^2 + d^2)^{3/2}\bigr)$. (b) Find the radius at which $\Phi(s)$ is largest, and its value. Find the field at the centre of the disc, and compare it with the range of a phone, a few thousand microtesla. (c) What does $\Phi(s)$ do for large $s$? Why is the net flux out of the box still zero, though the magnet touches a face? (d) A fine grid gives the flux \qty{9.57}{\mu Wb} through the cell of \qty{2}{cm} over the magnet. What does the midpoint rule give for this cell, and what does this say about the lab?
:::

::: exercise exr:ith-lab-grid {level=3 kind=computation}
Take the model of @lab:ith-magnet-box without noise and without errors of place. A dipole of \qty{0.25}{A.m^2}, tilted by 30° from $+z$ toward $+x$, sits at $(1.5, 0.5, -1.0)$ cm from the centre of the box. Take the square of side \qty{10}{cm} that lies \qty{4}{mm} outside the face $-z$; a fine grid gives its flux as \qty{-1.26275}{\mu Wb}. (a) Write a program that finds the flux by the midpoint rule on $n$ by $n$ cells, for $n = 5$, 10 and 20, and the error of each. By what factor does the error fall each time $n$ doubles? (b) Each grid point has an error of place of \qty{2}{mm} in each direction. Show that the part of the uncertainty that comes from it falls as $1/n$, and find it for $n = 10$ and 20 from \qty{0.038}{\mu Wb} at $n = 5$. (c) You have time for 600 readings. Compare a grid of 10 by 10 points on each face with the grid of 5 by 5 points read four times, with the phone put down again each time. Use the parts of the net flux in the table of the lab. Which choice halves the uncertainty of the net flux?
:::
