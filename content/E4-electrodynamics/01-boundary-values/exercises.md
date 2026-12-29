---
title: Exercises
---

## Two uniqueness theorems

::: exercise exr:bnd-two-faces {level=1 kind=derivation}
The hollow cube of @ex:bnd-cube has six plates insulated from each other. Without a series, find the potential at its centre in three cases. (a) Two opposite plates are at $V_0$ and the other four are grounded. (b) Two plates that share an edge are at $V_0$ and the rest are grounded. (c) Three plates that meet at a corner are at $V_0$ and the rest are grounded. (d) Plate 1 is at $V_0$, plate 2 opposite it at $-V_0$, and the four others are grounded. What is the potential on the whole plane halfway between plates 1 and 2?
:::

::: exercise exr:bnd-neumann-flux {level=2 kind=derivation}
Let the normal derivative $\partial V/\partial n$ be given on the whole closed surface $S$ of a region $\mathcal{V}$ with the charge density $\rho$. (a) Show that the data cannot be chosen freely: they must obey $\oint_S \partial V/\partial n\,\mathrm{d}A = -Q/\varepsilon_0$, where $Q$ is the charge in $\mathcal{V}$. (b) Show from @eq:bnd-energy-identity that two answers differ by a constant. (c) In the tray of water, suppose the current into each foil were fixed instead of its potential. What must the two currents obey, and what can a meter on the water no longer tell you?
:::

::: exercise exr:bnd-ring-balance {level=2 kind=computation}
A thin ring of radius $R$ carries the charge $Q$, spread evenly. A small charge $q$ of mass $m$ sits at its centre, where the force on it is zero (@fig:bnd-exr-ring). (a) The potential on the axis is $Q/(4\pi\varepsilon_0\sqrt{R^2 + z^2})$. Find $\partial^2V/\partial z^2$ at the centre. (b) Use Laplace's equation and the symmetry of the ring to find $\partial^2V/\partial x^2$ there. (c) Let $q$ have the sign of $Q$. In which directions is the balance stable, and in which does it fail? What changes if the signs differ? (d) Take $Q = \qty{10}{nC}$, $R = \qty{5.0}{cm}$, $q = \qty{1.0}{nC}$ and $m = \qty{1.0}{mg}$. Find the frequency of the small swing in the stable directions, and the time in which a small push grows by the factor $e$ in the other.
:::

::: figure fig:bnd-exr-ring {fig=e4-01-exr-ring width=0.9}
A ring of radius $R$ with the charge $Q$, seen edge on. (a) The equipotentials in a plane through the axis. Near the centre they form a saddle. The force on a positive charge there points in along the plane of the ring and out along the axis. (b) The potential along the axis (ink) and along a diameter in the plane of the ring (dashed), against the distance $s$ from the centre. It is in units of its value $V_0$ at the centre.
:::

::: exercise exr:bnd-paul-masses {level=2 kind=computation}
Use the trap of @ex:bnd-paul, with $r_0 = \qty{1.00}{mm}$, $V_0 = \qty{300}{V}$ and $\Omega/2\pi = \qty{10.0}{MHz}$. (a) Show that $q_\mathrm{M}$ goes as $1/m$ for ions of one charge. Ions with $q_\mathrm{M} > 0.908$ are thrown out. Find the lightest singly charged ion that the trap holds, in atomic mass units. (b) Find $q_\mathrm{M}$, the secular frequency and the depth for an ion $^{171}\mathrm{Yb}^+$, of mass \qty{170.94}{u}. (c) What drive frequency would hold an electron with $q_\mathrm{M} = 0.367$ at the same $V_0$ and $r_0$? (d) Explain why a trap of this kind, with $V_0$ fixed and $\Omega$ swept, can sort ions by their mass.
:::

## Images

::: exercise exr:bnd-corner-sixty {level=2 kind=computation}
A charge $q$ sits on the line that halves a grounded corner of $60°$, at the distance $r$ from the edge (@fig:bnd-corner (b)). (a) Give the place and the sign of each of the five images. (b) An image $-q$ at the angle $\phi$ from $q$, on the circle of radius $r$ round the edge, pulls $q$ toward the edge with $q^2/(4\pi\varepsilon_0\,4r^2\sin(\phi/2))$. Show this, and that an image $+q$ pushes it away with the same expression. Why do the parts across the radius cancel? (c) Show that the force on $q$ is $0.673\,q^2/(4\pi\varepsilon_0r^2)$, toward the edge. (d) Compare it with the pull of one plate at the same distance $r/2$, and find the force for $q = \qty{1}{nC}$ at $r = \qty{1}{cm}$.
:::

::: exercise exr:bnd-sphere-work {level=2 kind=derivation}
(a) A grounded sphere has the radius $a$. Integrate @eq:bnd-sphere-force to find the work needed to bring a charge $q$ from far away to the distance $d$ from its centre. (b) Show that it equals $\tfrac12 qV_\mathrm{i}$, where $V_\mathrm{i}$ is the potential of the image at the place of $q$. Why one half, and not $qV_\mathrm{i}$? (c) Evaluate it for the numbers of @ex:bnd-sphere, $q = \qty{1.0}{nC}$, $a = \qty{2.0}{cm}$ and $d = \qty{5.0}{cm}$.
:::

::: exercise exr:bnd-inside-sphere {level=2 kind=computation}
A charge $q$ sits inside a grounded hollow metal sphere of radius $a$, at the distance $d < a$ from the centre (@fig:bnd-exr-shell). (a) Show that @eq:bnd-sphere-image still makes the sphere an equipotential, with the image $-qa/d$ now outside at $a^2/d$. (b) What total charge sits on the inner surface of the sphere, and why does it differ from the image? (c) Find the force on $q$ for $a = \qty{10}{cm}$, $d = \qty{5.0}{cm}$ and $q = \qty{1.0}{nC}$. Which way does it point? (d) Where inside the sphere does a charge feel no force, and is that balance stable?
:::

::: figure fig:bnd-exr-shell {fig=e4-01-exr-shell width=0.55}
A charge $q$ inside a grounded hollow sphere of radius $a$, at $d = a/2$. The equipotentials inside are those of $q$ and of its image $-2q$ at $2a$ (open circle), outside the sphere. The force $F$ on $q$ points toward the near wall.
:::

## Line charges and cylinders

::: exercise exr:bnd-apollonius {level=1 kind=derivation}
(a) Put $+\lambda$ at $(c, 0)$ and $-\lambda$ at $(-c, 0)$. Write $r_-^2 = k^2r_+^2$ in $x$ and $y$, and show that it is a circle. Find its centre and radius, and check @eq:bnd-apollonius. (b) Show that the two line charges are mirror images in the circle: their distances $h - c$ and $h + c$ from its centre multiply to $a^2$. (c) Two wires of radius \qty{1.0}{mm} have their axes \qty{4.0}{mm} apart. Where are the line charges that give their field?
:::

::: exercise exr:bnd-twin-spark {level=2 kind=computation}
Two parallel wires of radius $a$ with their axes $D = 2h$ apart carry $\pm\lambda$, and the voltage between them is $U$. (a) Use the two line charges to find the field on the surface of the right wire, at its point nearest the left wire and at its farthest point. (b) For $a = \qty{1.0}{mm}$ and $D = \qty{10}{cm}$, find the largest field for each volt of $U$, and compare it with the thin-wire estimate $U/(2a\ln(D/a))$. (c) Between flat electrodes air breaks down near $E_\mathrm{b} = \qty{3}{MV/m}$. At the surface of a thin wire it holds more, and Peek's rule for the onset is $E_\mathrm{c} = E_\mathrm{b}(1 + 0.301\sqrt{\qty{1}{cm}/a})$ [@peek1929]. Estimate the voltage at which the air at the wires begins to break down. What begins there? (d) Repeat (b) and (c) for $D = \qty{2.5}{mm}$, where the gap is \qty{0.5}{mm} and air needs near \qty{5}{MV/m}. Explain from @fig:bnd-exr-spark why the estimate fails there.
:::

::: figure fig:bnd-exr-spark {fig=e4-01-exr-spark width=1}
The charge on two parallel wires. (a) Two wires with $h = 1.25\,a$. The charge is drawn as a band whose width is in proportion to the surface charge $\sigma$: positive on the right wire (accent), negative on the left (ink). (b) The surface charge in units of its mean $\sigma_\mathrm{m} = \lambda/(2\pi a)$, for $h/a = 50$ (dashed), $2$ (ink) and $1.25$ (accent). The angle $\varphi$ is counted round the wire from the point that faces the other wire. The field at the surface is $\sigma/\varepsilon_0$, so it has the same shape.
:::

::: exercise exr:bnd-ground-conductor {level=2 kind=estimation}
@sec:bnd-lines treated the ground under a power line as a grounded metal plane. Dry soil has a conductivity near \qty{1e-3}{S/m} and a relative permittivity near 10; moist soil conducts ten times better. (a) A charge put inside a conductor of conductivity $\sigma_\mathrm{s}$ and permittivity $\varepsilon$ dies away as $e^{-t/\tau}$ with $\tau = \varepsilon/\sigma_\mathrm{s}$. Show this from the continuity equation, and compare $\tau$ with the period at \qty{50}{Hz}. (b) The field at the ground under one phase is \qty{8.1}{kV/m}. Find the surface charge there, and the current density that must flow into each square metre to change it at \qty{50}{Hz}. (c) This charge comes from a strip about \qty{20}{m} wide and flows sideways through the top \qty{10}{m} of the soil. Estimate the field in the soil that drives it, and compare it with the field in the air.
:::

::: exercise exr:bnd-person-under-line {level=3 kind=estimation}
A person of height $h = \qty{1.75}{m}$ stands on the ground in a vertical field $E_0$ at \qty{50}{Hz}. Model the body as a thin grounded rod of radius $b = \qty{15}{cm}$. (a) Without the rod the potential at the height $z$ is $E_0z$ above that of the ground. Explain why the rod must carry a charge per length that grows with $z$, and why the charge of its image in the ground must be included. (b) A thin rod with the charge $\lambda$ per length has a potential near $\lambda\ln(2h/b)/(2\pi\varepsilon_0)$ at its surface, from itself and its image. Use this to set $\lambda(z) = 2\pi\varepsilon_0E_0z/\ln(2h/b)$, and find the total charge on the body for $E_0 = \qty{1}{kV/m}$. (c) The charge swings at \qty{50}{Hz}. Find the current through the feet to the ground. (d) Find the current at the largest field under the line of @fig:bnd-power-line, \qty{5.47}{kV/m}. Which parts of the model would you trust least?
:::

## Fields in boxes, slots and pipes

::: exercise exr:bnd-box-coefficients {level=2 kind=derivation}
(a) Show that on the square $0 < x < a$, $0 < y < b$ the constant 1 has the double sine series $\sum 16/(\pi^2nm)\,\sin(n\pi x/a)\sin(m\pi y/b)$, summed over odd $n$ and odd $m$. (b) Check that @eq:bnd-box obeys Laplace's equation and is zero on the five grounded faces. (c) For a cube, show that the first term gives $0.1738\,V_0$ at the centre. (d) With a program, find how many odd $n$ and $m$ bring the sum at the centre within $10^{-5}$ of $V_0/6$. Why are so few needed there, and many more near the hot face?
:::

::: exercise exr:bnd-slot-closed {level=2 kind=derivation}
(a) Show that $V = (2V_0/\pi)\arctan[\sin(\pi x/w)/\sinh(\pi z/w)]$ is the imaginary part of $(4V_0/\pi)\operatorname{artanh}e^{-\pi(z - \mathrm{i}x)/w}$, so that it obeys Laplace's equation. (b) Show that it is zero on the walls $x = 0$ and $x = w$ and tends to $V_0$ at the mouth. (c) Expand the artanh in powers of $e^{-\pi(z - \mathrm{i}x)/w}$, and show that the sum @eq:bnd-slot has $A_n = 4V_0/(n\pi)$ for odd $n$ and zero for even $n$. (d) Find the potential on the centre line at $z = w$, from the closed form and from the first term. How close are they?
:::

::: exercise exr:bnd-oven-door {level=2 kind=computation}
The door of a microwave oven at \qty{2.45}{GHz} has round holes of \qty{3.0}{mm} diameter in a metal sheet. For waves in a round pipe the slowest term has the first zero of $J_1'$, $j'_{11} = 1.841$, in place of $j_{01}$. (a) Find the decay rate $\sqrt{(j'_{11}/a)^2 - k^2}$ in the holes, and how much it differs from the rate at zero frequency. (b) What part of the field at one end of a hole is left \qty{1}{mm} and \qty{3}{mm} along it? (c) Find the wavelength and the frequency below which a pipe of \qty{1.0}{cm} diameter shields. (d) How large may a round hole be before the waves of the oven run through it?
:::

## A sphere in a uniform field

::: exercise exr:bnd-charged-ball-force {level=2 kind=derivation}
The field pulls on each square metre of the surface of a conductor with the force $\sigma^2/(2\varepsilon_0)$, along the outward normal; Chapter 5 derives this from the stress of the field. (a) For the charged ball of @eq:bnd-charged-ball, write the $z$ part of the pull on a ring between $\theta$ and $\theta + \mathrm{d}\theta$, and integrate over the ball. Show that the net force is $QE_0$. (b) For the neutral ball, find the pull on the upper half, $0 < \theta < 90°$. Why does the ball as a whole feel no force? (c) A drop of water of radius \qty{1}{mm} hangs in the field of \qty{100}{kV/m} below a thundercloud. Compare the pull of (b) with the force $2\pi a\gamma$ with which the surface tension $\gamma = \qty{0.072}{N/m}$ holds the two halves of the drop together.
:::

::: exercise exr:bnd-carnegie-current {level=2 kind=data}
The hourly values of the fair-weather field of cruise VII in the data set `carnegie-curve` (@fig:bnd-carnegie) are 156.1, 152.2, 144.3 and \qty{134.4}{V/m} at 19.5, 20.5, 21.5 and 22.5 hours UT [@harrison2020]. (a) Find the charge of the Earth at each hour, with $4\pi\varepsilon_0R^2 = \qty{4516}{C}$ for each volt per metre. (b) Find the largest rate of change of the charge from one hour to the next, in amperes. (c) The charge leaks away through the air with the time $\tau = \qty{580}{s}$ of @sec:bnd-spheres, so the leak current is $Q/\tau$. Find it at 19.5 and at 22.5 hours UT. With the rate of (b) next to each hour, find the current $I_\mathrm{s} = Q/\tau + \mathrm{d}Q/\mathrm{d}t$ that the thunderstorms must carry. (d) How far is $I_\mathrm{s}$ from the leak current? What does that tell you about how closely the field follows the storms? (e) Do the same for all 24 hours of the file, with the rate from the hour before to the hour after, and find the least and the largest storm current over the day.
:::

::: exercise exr:bnd-lightning-rod {level=3 kind=estimation}
A lightning rod \qty{10}{m} high and \qty{1}{cm} in radius stands on flat ground in a vertical field $E_0$. (a) Model the rod with its image as a prolate spheroid of metal with the half axes $c = \qty{10}{m}$ and $b = \qty{1}{cm}$. For a long spheroid $n_z \approx (b/c)^2[\ln(2c/b) - 1]$. Find the factor at the tip. (b) Find the radius of curvature $b^2/c$ of the tip of this spheroid, and say why a real rod with a round end of radius $b$ has a much smaller factor. (c) With the charge per length of @exr:bnd-person-under-line, a rod with a round end has a factor near $(h/b)/\ln(2h/b)$. Find it. (d) Corona starts near \qty{3}{MV/m}. Find the field $E_0$ at which it starts on each model, and compare with the fair-weather field and with the field of \qty{10}{kV/m} under a storm.
:::

## A cylinder in a uniform field

::: exercise exr:bnd-ellipse {level=3 kind=derivation}
The map $z = \zeta + k/\zeta$, with $k$ real, takes the circle $|\zeta| = R$ in the plane of $\zeta$ to an ellipse in the plane of $z$ (@fig:bnd-exr-ellipse). (a) Show that the ellipse has the half axes $a_x = R + k/R$ and $a_y = R - k/R$, so that $R = (a_x + a_y)/2$. (b) Show that the complex potential $F = -E_0(\zeta - R^2/\zeta)$ has $\operatorname{Re}F = 0$ on the ellipse, and that $\operatorname{Re}F \to -E_0x$ far away. So it is the potential of a conducting elliptic cylinder in the field $E_0$ along $x$. (c) The field is $|\mathrm{d}F/\mathrm{d}z| = |\mathrm{d}F/\mathrm{d}\zeta|/|\mathrm{d}z/\mathrm{d}\zeta|$. Find it at the tip $\zeta = R$, and show that it is $(1 + a_x/a_y)E_0$, @eq:bnd-ellipse. (d) Do the same for $F = -E_0(\zeta + R^2/\zeta)$, a cylinder that carries no current, and find the field at its sides.
:::

::: figure fig:bnd-exr-ellipse {fig=e4-01-exr-ellipse width=1}
The map of @exr:bnd-ellipse. (a) The plane of $\zeta$: the circle $|\zeta| = R$ (ink) and the equipotentials of $-E_0(\zeta - R^2/\zeta)$ round it (grey). (b) The plane of $z$ after the map $z = \zeta + k/\zeta$ with $k = R^2/2$: the circle has become an ellipse with $a_x/a_y = 3$, and the same curves are the equipotentials round it. The points $\zeta = \pm R$ go to the tips $z = \pm a_x$ (dots).
:::

::: exercise exr:bnd-tin-frequency {level=2 kind=computation}
Take the double layer of a bare tin as a pure capacitance $C$ per square metre, so that $\ell = -\mathrm{i}\ell_0$ in @eq:bnd-surface-layer with $\ell_0 = \sigma/(\omega C)$. (a) Show that the field at the front is $|1 + K|E_0 = 2E_0/\sqrt{1 + (\ell_0/a)^2}$, and find the field at the side. (b) With $\sigma = \qty{0.05}{S/m}$ and $C = \qty{0.1}{F/m^2}$, find the frequency at which the front factor of the tin of \qty{10}{mm} has fallen to 1.9, and the frequency at which it is 1. (c) A meter is specified only from 40 to \qty{400}{Hz}. Is \qty{300}{Hz} good enough for the lab with the tin of \qty{73}{mm}? (d) What does the meter read at the front of the tin of \qty{10}{mm} at \qty{10}{Hz}, and what does a sound card see that the meter does not?
:::

## The real tray on a grid

::: exercise exr:bnd-tray-length {level=2 kind=computation}
@fig:bnd-exr-length gives the change of the field at the front of the bare tin of \qty{73}{mm}, from the series of @sec:bnd-relaxation, in trays \qty{30}{cm} wide and of the length $L$ from 36 to \qty{90}{cm}: $+3.20$, $+1.50$, $+0.44$, $-0.85$ and $-1.60$ % at $L = 0.36$, $0.45$, $0.54$, $0.72$ and \qty{0.90}{m}. (a) Plot the change against $1/L$, fit a line, and find where it meets $1/L = 0$. Compare with the $-4.5$ % of the walls only. (b) In a thin sheet a small conducting disc of area $A$ raises the conductance of a strip of length $L$ and width $W$ by the part $2A/(LW)$. Explain why the field near the tin rises by the same part when the voltage between the foils is fixed. (c) Compare the slope of your line with $2\pi a^2/W$. (d) How long must the tray be for the field at the front to be within 1 % of the walls only?
:::

::: figure fig:bnd-exr-length {fig=e4-01-exr-length width=0.8}
The change of the field at the front of a bare tin of \qty{73}{mm} from its open-water value $2E_0$, in per cent, in a tray \qty{30}{cm} wide, against the length $L$ of the tray (dots, from the series). The dashed line is the walls only, $-4.5$ %, which an endless tray reaches.
:::

## The lab

::: exercise exr:bnd-probe-length {level=2 kind=derivation}
The probe of @lab:bnd-can-in-tray has two pins at the distance $2\delta$ apart, and it reads the difference of the potential between them divided by $2\delta$ (@fig:bnd-exr-probe). (a) Use @eq:bnd-cyl-conductor to show that on the axis in front of a bare tin in open water, with its centre at the distance $s$ from the axis, it reads $E_0[1 + a^2/(s^2 - \delta^2)]$. (b) Use @eq:bnd-cyl-insulator to show that across at the side of a taped tin, with the pins along the field, it reads $E_0[1 + a^2/(s^2 + \delta^2)]$. (c) For $a = \qty{36.5}{mm}$, $\delta = \qty{2.5}{mm}$ and the centre \qty{5}{mm} from the surface, find by how much each reading differs from the field at the centre of the probe. (d) How far from the surface must the centre be for the difference to be below 0.1 %?
:::

::: figure fig:bnd-exr-probe {fig=e4-01-exr-probe width=0.8}
The probe of two pins at the distance $2\delta$ apart near a tin of radius $a$, seen from above, with the field $E_0$ from left to right. On the axis in front of the bare tin the pins lie along the line of the field (ink dots); at the side of the taped tin they lie along the field too, across the line from the centre (accent dots). The distance $s$ runs from the axis of the tin to the centre of the probe.
:::
