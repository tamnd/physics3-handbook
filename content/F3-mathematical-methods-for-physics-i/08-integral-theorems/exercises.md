---
title: Exercises
---

## Gauss's theorem and Gauss's law

::: exercise exr:ith-box-sphere {level=1 kind=computation}
Take $\mathbf{F} = xy\,\hat{\mathbf{x}} + yz\,\hat{\mathbf{y}} + zx\,\hat{\mathbf{z}}$ in pure numbers. (a) Find its flux out of the box $1 \le x \le 2$, $0 \le y \le 2$, $0 \le z \le 1$ face by face, then by the divergence theorem. (b) Show that it equals the divergence at the centre times the volume. Why here, and not for every field? (c) Without a surface integral, find the flux out of the unit spheres about the origin and about $(1, 1, 1)$.
:::

::: exercise exr:ith-cone-volume {level=1 kind=derivation}
Use @eq:ith-volume. (a) A cone or pyramid has its tip at the origin and a flat base of area $A$ at the distance $h$. Show that $V = Ah/3$, whatever the base. (b) Do the same for a cube of side $\ell$ with a corner at the origin. (c) Show that the result does not depend on the origin. Check it on a ball of radius $a$, with the origin at the centre and on the surface.
:::

::: exercise exr:ith-cloud-layer {level=1 kind=context}
Model the positive layer of a thundercloud as a wide slab of thickness $2d$, with $d = \qty{500}{m}$ and uniform $\rho_q = \qty{1.0}{nC/m^3}$, with no other charge near it. (a) Use a box across the layer, and the symmetry, to find the field inside and outside against the height $z$ from the middle. (b) Find it at the edge and at $z = \qty{250}{m}$ (@fig:ith-exr-slab). (c) Check the field inside with the differential form of Gauss's law. (d) The real layer is about \qty{5}{km} across. Find its charge, and its field at \qty{20}{km}, where it looks like a point. Where does the slab model hold?
:::

::: figure fig:ith-exr-slab {fig=f3-08-exr-slab width=0.7}
The field $E_z$ of a layer of charge \qty{1}{km} thick with $\rho_q = \qty{1.0}{nC/m^3}$, against the height $z$ from its middle. Inside (shaded) it grows in a straight line from \qty{-5.65e4}{V/m} to \qty{5.65e4}{V/m} (accent); outside it is constant. The dot marks \qty{2.82e4}{V/m} at $z = \qty{250}{m}$.
:::

::: exercise exr:ith-shell-hole {level=3 kind=derivation}
A thin spherical shell of radius $R = \qty{0.15}{m}$ carries $Q = \qty{10}{nC}$, spread evenly. A round hole of radius $b = \qty{1.0}{cm}$ is cut in it, and the charge of the cut piece goes with it (@fig:ith-exr-shell-hole). (a) A sphere inside the shell, about its centre, still has zero flux. Show that the field inside is not zero all the same, and say which step of the argument for the whole shell fails. (b) Find the size and direction of the field at the centre. (c) Find the field at the centre of the hole, and compare it with the field right outside the whole shell.
:::

::: figure fig:ith-exr-shell-hole {fig=f3-08-exr-shell-hole width=0.6}
A cut through a charged shell of radius \qty{0.15}{m} with a hole at the top, drawn larger than its radius of \qty{1.0}{cm}. The field at the centre is \qty{4.44}{V/m}, toward the hole (accent arrow). In the hole it is \qty{1997}{V/m}, outward, half of the \qty{3994}{V/m} right outside the whole shell.
:::

::: exercise exr:ith-core-planet {level=3 kind=derivation}
Model the Earth as a uniform core of radius $r_c = \qty{3.48e6}{m}$ and density $\rho_c$ in a uniform mantle of density $\rho_m$, with the core mass $M_c = \qty{1.940e24}{kg}$ of PREM (@ex:ith-earth-gravity). Use $GM = \const{GM_E}$, $R = \const{R_E_mean}$ and $G = \const{G}$. (a) Find $\rho_c$ and $\rho_m$. (b) Show from Gauss's law for gravity that $\mathrm{d}g/\mathrm{d}r = 4\pi G(\rho - \tfrac23\bar\rho)$, with $\rho$ the density at $r$ and $\bar\rho$ the mean density inside $r$. (c) Does $g$ rise or fall just above the core? Where in the mantle is $g$ smallest, and how small (@fig:ith-exr-two-layer)? (d) Compare with PREM in @fig:ith-earth-gravity. What does the model leave out?
:::

::: figure fig:ith-exr-two-layer {fig=f3-08-exr-two-layer width=0.8}
The gravity inside a model Earth of two uniform layers against the distance from the centre (accent). It grows in a straight line to \qty{10.69}{m/s^2} at the core, at \qty{3480}{km}, falls to \qty{9.30}{m/s^2} at \qty{4987}{km} and rises to \qty{9.82}{m/s^2} at the surface. The dashed line is a uniform Earth.
:::

## Continuity

::: exercise exr:ith-capacitor {level=2 kind=derivation}
Two square plates of area $A = \qty{0.010}{m^2}$ are $d = \qty{1.0}{mm}$ apart. From $t = 0$ the current $I = I_0 e^{-t/\tau}$, with $I_0 = \qty{8.0}{nA}$ and $\tau = \qty{0.10}{s}$, flows onto one plate and off the other. (a) With a closed surface round the first plate, find $Q(t)$, $Q(\tau)$ and the final charge. (b) With a flat box, one face in the metal and one in the gap, show that $E = Q/(\varepsilon_0 A)$. What do you assume? Find the final field and the voltage $Ed$. (c) Show that $\varepsilon_0 A\,\partial E/\partial t = I$, and find $\partial E/\partial t$ at $t = 0$. How does this settle the puzzle of the two surfaces at the end of @sec:ith-faraday-ampere?
:::

## Green, Stokes, Faraday and Ampère

::: exercise exr:ith-field-area {level=2 kind=computation}
A phone logs your walk round a field, in metres east and north of the gate: $(0, 0)$, $(60, 0)$, $(80, 40)$, $(30, 70)$, $(-10, 40)$ and back, along straight edges. (a) Show from @eq:ith-area that an edge from $(x_1, y_1)$ to $(x_2, y_2)$ adds $\tfrac12(x_1 y_2 - x_2 y_1)$. Hence a polygon with the corners $(x_i, y_i)$ in order has $A = \tfrac12 \sum_i (x_i y_{i+1} - x_{i+1} y_i)$. (b) Find the area. (c) What does the sum give the other way round? (d) The phone puts $(80, 40)$ \qty{3}{m} too far east. How much does the area change? Which errors of a corner matter most?
:::

::: exercise exr:ith-vortex {level=2 kind=derivation}
The field $\mathbf{F} = (-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/(x^2 + y^2)$, in pure numbers, is defined everywhere but at the origin. (a) Show that its curl is zero wherever it is defined. (b) Find its circulation counterclockwise round the square with the corners $(\pm 1, \pm 1)$, side by side. (c) Do the same for the square $2 \le x \le 3$, $0 \le y \le 1$, and check with Green's theorem. (d) Apply Green's theorem between the square of (b) and a small circle about the origin. Explain why every loop once round the origin gives the same circulation (@fig:ith-exr-vortex-loops).
:::

::: figure fig:ith-exr-vortex-loops {fig=f3-08-exr-vortex-loops width=0.7}
Arrows of $(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/(x^2 + y^2)$ circle the origin and grow toward it. The square with the corners $(\pm 1, \pm 1)$ holds the origin and has the circulation $2\pi$ (accent), as has the dashed circle of radius 0.4. The square $2 \le x \le 3$, $0 \le y \le 1$ does not, and has the circulation 0.
:::

::: exercise exr:ith-bowl {level=2 kind=computation}
Take $\mathbf{F} = -y^3\,\hat{\mathbf{x}} + x^3\,\hat{\mathbf{y}}$ in pure numbers. The unit circle in the plane $z = 0$ bounds the unit disc and the bowl, the upper half of the unit sphere. (a) Find the circulation round the circle, counterclockwise as seen from $+z$. (b) Find the curl, and its flux up through the disc. (c) Find its flux out through the bowl, in spherical coordinates. (d) Add $xz\,\hat{\mathbf{y}}$ to the field. Show that the circulation and the fluxes through the disc and the bowl stay the same, though the curl on the bowl changes.
:::

::: figure fig:ith-exr-coax {fig=f3-08-exr-coax width=0.8}
(a) A cut through a coaxial cable. The wire of radius \qty{0.50}{mm} carries \qty{2.0}{A} out of the page, the tube of radius \qty{2.3}{mm} carries it back, and a dashed circle of Ampère's law lies between them. (b) The field against the distance from the axis. It grows in a straight line to \qty{8.0e-4}{T} at the wire, falls as $1/s$ to \qty{1.74e-4}{T} at the tube (accent), and is zero outside.
:::

::: exercise exr:ith-coax {level=2 kind=computation}
A coaxial cable has a wire of radius $a = \qty{0.50}{mm}$ in a thin tube of radius $b = \qty{2.3}{mm}$. The current $I = \qty{2.0}{A}$ flows along the wire, spread evenly, and back along the tube. (a) Use Ampère's law to find $B$ at the distance $s$ from the axis, inside the wire, in the gap and outside. (b) Find $B$ at $s = a/2$, $a$ and $b$, and compare with the field of the Earth, about \qty{5e-5}{T} (@fig:ith-exr-coax). (c) Find the flux per metre of cable through a strip from wire to tube in a plane through the axis. (d) Why does the cable not turn a compass beside it, while a single wire with the same current does?
:::

## No magnetic charge, data and computation

::: exercise exr:ith-magnet-end {level=2 kind=context}
A cylindrical magnet of radius $a = \qty{5.0}{mm}$ has a field of about \qty{0.40}{T} inside, along its axis from S to N. A sphere round the north end cuts the magnet across its middle (@fig:ith-exr-magnet-end). (a) The field lines leave the sphere through the part outside the magnet. Find that flux, and say where the lines come back in. (b) A model with a magnetic charge at each end, like an electric dipole, gives a field from N to S inside. What flux out of the sphere would it give? Which measurement decides? (c) A phone carried over the outside part of the sphere finds \qty{3.1e-5}{Wb} out. Does this show a magnetic charge?
:::

::: figure fig:ith-exr-magnet-end {fig=f3-08-exr-magnet-end width=0.7}
A cylindrical magnet whose field lines leave the N end, loop round outside and enter the S end; inside they run from S to N. A dashed sphere round the north end cuts the magnet across its middle. The flux of \qty{3.14e-5}{Wb} enters the sphere through the cut, inside the magnet (accent), and leaves through the rest.
:::

::: exercise exr:ith-wmm-hemisphere {level=2 kind=data}
The file `br-sphere.csv` of `wmm2025` gives $B_r$ and the cell areas on the sphere $r = a = \qty{6371.2}{km}$, in cells of 5 degrees. (a) Add $B_r\,\Delta A$ over the northern half and over the southern half. (b) The model holds only outside the Earth. Show that the northern flux fixes the flux through the disc of the equator, which runs through the core. What do you assume? (c) At $r = a$ the terms of degree $n$ and order 0 give $B_r = (n + 1)\,g_n^0\,P_n(\cos\theta)$, with $P_1(\mu) = \mu$ and $P_3(\mu) = (5\mu^3 - 3\mu)/2$. Show that order $m \ne 0$ and even $n$ give no northern flux. Find the flux from $n = 1$ and 3, with $g_1^0 = \qty{-29351.8}{nT}$ and $g_3^0 = \qty{1361.0}{nT}$ from `wmm2025-coefficients.csv`. (d) The cells with $B_r > 0$ give \qty{7.855e9}{Wb} out (@ex:ith-earth-flux). Why is this more than the size of the southern flux?
:::

## The magnet box lab

::: exercise exr:ith-lab-earth {level=1 kind=estimation}
In @lab:ith-magnet-box the field of the Earth is \qty{50}{\mu T}, at 60° below the horizontal, and each face has the area \qty{0.01}{m^2}. (a) Keep the box still and carry the phone round it, its back on each face. Show that the field of the Earth adds a flux to each face but none to the net flux. (b) In the lab the box turns under a phone that lies flat on top. Without the background step, what does the field of the Earth add to each face and to the net flux? Compare with the uncertainty \qty{0.061}{\mu Wb} of the lab. (c) Steel in a phone makes it read \qty{5}{\mu T} too much along its $z$ axis. What does this do to the net flux in the way of (a), and in the lab? Which step of the lab takes it away?
:::

::: exercise exr:ith-lab-touch {level=2 kind=derivation}
Tape the magnet of @lab:ith-magnet-box flat inside the bottom face, its axis along the outward normal. Model it roughly as a point dipole $m = \qty{0.25}{A.m^2}$ at $d = \qty{6}{mm}$ under the outside of the face, with $\mu_0 = \const{mu_0}$. On the face, taken as a plane with the outward normal $\hat{\mathbf{z}}$, the normal field at the distance $s$ from the point over the magnet is
$$ B_z = \frac{\mu_0 m}{4\pi}\,\frac{2d^2 - s^2}{(s^2 + d^2)^{5/2}} . $$
(a) Show that the flux out through the disc of radius $s$ about that point is $\Phi(s) = \mu_0 m s^2/\bigl(2(s^2 + d^2)^{3/2}\bigr)$. (b) Find where $\Phi(s)$ is largest, and its value. Find the field at the centre, and compare it with the range of a phone, a few thousand microtesla. (c) What does $\Phi(s)$ do for large $s$? Why is the net flux out of the box still zero, though the magnet touches a face? (d) A fine grid gives \qty{9.57}{\mu Wb} through the \qty{2}{cm} cell over the magnet. What does the midpoint rule give, and what does this say about the lab?
:::

::: exercise exr:ith-lab-grid {level=3 kind=computation}
Take the model of @lab:ith-magnet-box without noise or errors of place: a dipole of \qty{0.25}{A.m^2} at $(1.5, 0.5, -1.0)$ cm from the centre, tilted by 30° from $+z$ toward $+x$. A fine grid gives \qty{-1.26275}{\mu Wb} through the square of side \qty{10}{cm} that lies \qty{4}{mm} outside the face $-z$. (a) With a program, find this flux by the midpoint rule on $n$ by $n$ cells, for $n = 5$, 10 and 20, and the error of each. By what factor does the error fall as $n$ doubles? (b) Each grid point is off by \qty{2}{mm} in each direction. Show that this part of the uncertainty falls as $1/n$, and find it for $n = 10$ and 20 from \qty{0.038}{\mu Wb} at $n = 5$. (c) You have time for 600 readings: 10 by 10 points on each face, or 5 by 5 points read four times, with the phone put down afresh each time. With the parts of the net flux in the table of the lab, which choice halves its uncertainty?
:::
