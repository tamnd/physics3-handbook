---
title: Problems
---

Take $g = \qty{9.81}{m/s^2}$, $G = \const[4]{G}$ and $c = \const[4]{c}$, unless a problem says otherwise.

## Frames that accelerate in a line

::: exercise exr:car-curve {level=1 kind=computation}
A car takes a level curve to the left at the steady speed 15 m/s, on a circle of radius 50 m. A small toy hangs on a string from the mirror, as in @fig:exr-car-curve. (a) Find the acceleration of the car in the frame of the road. (b) In the frame of the car, find the angle $\theta$ of the string from the vertical, and say which way it leans. (c) By what factor is the tension of the string larger than when the car is at rest?
:::

::: figure fig:exr-car-curve {fig=m1-13-exr-car-curve width=0.5 alt="A car seen from behind on a level road. The centre of the curve is to the left, shown by an arrow. Inside the car a toy hangs on a string from the top; the string leans to the right, away from the centre, by the angle theta from a dashed vertical line."}
The car of @exr:car-curve, seen from behind. The centre of the curve is to the left.
:::

::: exercise exr:lift-scale-reading {level=1 kind=computation}
A person of mass 70.0 kg stands on a bathroom scale in a lift. The scale shows the force on it divided by $g$, in kilograms. For a few seconds it reads 63.0 kg. (a) Find the size and the direction of the acceleration of the lift. (b) Give two motions of the lift that agree with this reading. (c) What does the scale read if the cable breaks and the lift falls freely?
:::

::: exercise exr:car-accelerometer {level=1 kind=computation}
A phone lies flat on the floor of a car. The car speeds up on a level road at $2.0\ \mathrm{m/s^2}$. Use @eq:accelerometer to find the size of the reading of the phone and the angle of the reading from the vertical. Which way does the reading lean?
:::

::: exercise exr:strap-period {level=2 kind=derivation}
A bus brakes at the steady acceleration $A$, and a strap of length $L$ hangs from its roof, as in @ex:bus-pendulum. Let $\varphi$ be the angle of the strap from the vertical, positive toward the front. (a) In the frame of the bus, use the weight, the tension and the inertial force to show that $L\ddot\varphi = -g\sin\varphi + A\cos\varphi$. (b) Show that the strap is at rest at the angle $\varphi_0$ with $\tan\varphi_0 = A/g$. (c) Put $\varphi = \varphi_0 + \epsilon$ with a small $\epsilon$, and show that $L\ddot\epsilon = -\sqrt{g^2 + A^2}\,\epsilon$. So the strap swings about the tilted line with the period $2\pi\sqrt{L/\sqrt{g^2 + A^2}}$. (d) Find the period for $L = 0.50\ \mathrm{m}$ and $A = 5.0\ \mathrm{m/s^2}$, and compare it with the period in a bus at rest.
:::

## The equivalence principle

::: exercise exr:helium-balloon {level=2 kind=context}
A child holds a balloon filled with helium on a string in a closed car. The car speeds up at $3.0\ \mathrm{m/s^2}$. A loose ball on the floor rolls to the rear. Which way does the balloon move? Explain with the equivalence principle, and find the angle of the string from the vertical.
:::

::: exercise exr:light-in-a-box {level=2 kind=estimation}
A box of width 3 m speeds up at $g$ in space, far from all stars. A ray of light enters it through a small hole in one wall at right angles to the acceleration. (a) In the frame of the box, by how much does the ray fall while it crosses the box? (b) The equivalence principle says that light must fall in the same way in a box at rest on the Earth. Why can no experiment in a laboratory on the Earth see this fall directly? Compare the fall with the size of a proton, about $10^{-15}\ \mathrm{m}$.
:::

## Tides

::: exercise exr:moon-overhead {level=1 kind=estimation}
Use @ex:moon-sun-tides. A person of mass 70 kg stands on a precise scale. (a) By what fraction does the reading change when the Moon is straight overhead, and is the reading larger or smaller? (b) About how many milligrams is this? (c) What happens to the reading when the Moon is straight below the feet, on the other side of the Earth?
:::

::: exercise exr:black-hole {level=2 kind=computation}
An astronaut 2.0 m tall falls feet first toward a black hole of 10 solar masses, as in @fig:exr-black-hole. Take $GM_\odot = \const[4]{GM_sun}$. (a) Find the difference between the accelerations of her feet and her head when her feet are 1000 km from the centre, in units of $g$. (b) At what distance from the centre is this difference equal to $g$? (c) The radius of the horizon of the black hole is $r_s = 2GM/c^2$. Find it. (d) Find the same difference at the horizon of a black hole of $4 \times 10^6$ solar masses, like the one at the centre of our galaxy. Use the Newtonian @eq:tidal-acceleration for all parts; for (d) it gives only the order of size.
:::

::: figure fig:exr-black-hole {fig=m1-13-exr-black-hole width=0.9 alt="A black dot, the black hole, on the left. Far to the right, an astronaut lies along the line to the black hole, feet toward it. A brace marks the distance r from the centre of the black hole to the feet and another the height of 2 metres from the feet to the head. Not to scale."}
The astronaut of @exr:black-hole. Not to scale.
:::

::: exercise exr:boston-tide-data {level=2 kind=data source=noaa2026}
The fit to the Boston record of @fig:tide-gauge-record gives the amplitudes 1.33 m for M2, 0.19 m for S2 and 0.22 m for N2. The range of a tide with one period is twice its amplitude. (a) If the tide had only M2 and S2, what would the ranges at spring tide and at neap tide be? Compare them with the measured largest and smallest ranges, 3.72 m and 2.16 m. (b) N2 comes from the change of the distance of the Moon. At most, by how much can it change the range? Is that enough to explain the difference of 0.63 m between the two neap tides of January 2025? (c) What does the record tell you about the equilibrium tide, which gives a solar share of 0.46?
:::

::: exercise exr:equilibrium-tide {level=3 kind=derivation}
Derive @eq:equilibrium-tide. (a) Show that the tidal acceleration of @eq:tidal-acceleration is $-\nabla U$ for the potential energy per unit mass $U = -\dfrac{GM}{2d^3}\left[3(\mathbf{r}\cdot\hat{\mathbf{d}})^2 - r^2\right]$. (b) The surface of the sea is a surface of constant potential energy. Near the surface of the Earth, the potential energy per unit mass of the gravity of the Earth changes by $gh$ when the height changes by $h$, with $g = GM_E/R^2$. Find $h(\theta)$ up to a constant. (c) Find the constant from the condition that the tide does not change the volume of the sea. (d) Find $H$ for the Moon and for the Sun, with $M_M/M_E = 0.012\,30$, $M_\odot/M_E = 3.329 \times 10^5$, $R = \const[4]{R_E}$, $d_M = \qty{3.844e8}{m}$ and $d_\odot = \const[4]{au}$.
:::

## Rotating frames

::: exercise exr:merry-go-round-aim {level=2 kind=computation}
On the merry-go-round of @ex:merry-go-round-throw, the child at the centre wants the ball to reach the friend on the rim. (a) At what angle $\beta$ from the line to the friend must the child throw, and on which side? See @fig:exr-merry-go-round-aim. (b) Describe the path of the ball in the frame of the merry-go-round. (c) Find $\beta$ if the child throws at 6.0 m/s.
:::

::: figure fig:exr-merry-go-round-aim {fig=m1-13-exr-merry-go-round-aim width=0.5 alt="A disc seen from above turns anticlockwise. A child stands at the centre and a friend on the rim to the right. A dashed line goes from the child to the friend; a second dashed line, the line of the throw, leaves the child at an unknown angle beta from it."}
The merry-go-round of @exr:merry-go-round-aim, seen from above.
:::

::: exercise exr:rotating-axes-2d {level=2 kind=derivation}
A frame $S'$ turns at the steady rate $\Omega$ about the $z$ axis of an inertial frame $S$. A point in the $xy$ plane has the coordinates $(x, y)$ in $S$ and $(x', y')$ in $S'$, with
$$ x = x'\cos\Omega t - y'\sin\Omega t, \qquad y = x'\sin\Omega t + y'\cos\Omega t. $$
Differentiate twice, and use $m\ddot x = F_x$ and $m\ddot y = F_y$. Show that
$$ m\ddot x' = F'_x + 2m\Omega\dot y' + m\Omega^2 x', \qquad m\ddot y' = F'_y - 2m\Omega\dot x' + m\Omega^2 y', $$
where $F'_x$ and $F'_y$ are the parts of the force along the axes of $S'$. Then show that these are the parts of @eq:rotating-newton for $\boldsymbol{\Omega} = \Omega\,\mathbf{e}_z$.
:::

::: exercise exr:space-station {level=2 kind=context}
A space station is a ring of radius 100 m that spins so that a person at rest on the floor, the outer wall, feels her normal weight. (a) Find the rate of the spin in rad/s and in turns per minute, and the period. (b) A person 1.8 m tall stands on the floor. By how many percent is the centrifugal force per unit mass at her head smaller than at her feet? (c) She walks along the floor at 1.0 m/s, first in the direction of the spin and then against it. Find the reading of a scale in her shoes in each case, as a fraction of her normal weight. Which inertial force gives most of the change?
:::

::: exercise exr:euler-turntable {level=3 kind=computation}
A turntable starts from rest and speeds up at the steady rate $\dot\Omega = 2.0\ \mathrm{rad/s^2}$. A coin lies on it at $r = 0.10\ \mathrm{m}$ from the axis, as in @fig:exr-euler-turntable. The coefficient of static friction is 0.30. (a) In the frame of the turntable, which inertial forces act on the coin, and in which directions? (b) Find the rate of the turn and the time at which the coin starts to slide. (c) Which way does the friction on the coin point at the start?
:::

::: figure fig:exr-euler-turntable {fig=m1-13-exr-euler-turntable width=0.5 alt="A turntable seen from above with a coin on it at the distance r from the centre. A curved arrow shows the turn, anticlockwise, with the labels Omega of t and its rate of change."}
The turntable and the coin of @exr:euler-turntable, seen from above.
:::

## The centrifugal force on the Earth

::: exercise exr:scale-equator {level=1 kind=computation}
A bathroom scale shows the force on it divided by $g = \const{g}$, in kilograms. A person of mass 70.0 kg stands on it. (a) In the round model of @sec:effective-gravity, by how much less does the scale read at the equator than at a pole, because of the turn of the Earth only? (b) The free fall of the reference Earth is $\qty{9.7803}{m/s^2}$ at the equator and $\qty{9.8322}{m/s^2}$ at the poles. What is the real difference of the two readings? (c) How short would the day have to be for the person to weigh nothing at the equator?
:::

::: exercise exr:bead-on-rod {level=2 kind=derivation}
A straight rod lies flat and turns at the steady rate $\Omega$ about a vertical axis through one end, as in @fig:exr-bead-on-rod. A bead slides on the rod with no friction. It starts at rest relative to the rod, at the distance $r_0$ from the axis. (a) In the frame of the rod, show that the distance $r$ of the bead from the axis obeys $\ddot r = \Omega^2 r$, and check that $r = r_0\cosh(\Omega t)$. (b) Take $r_0 = \qty{0.10}{m}$, $\Omega = \qty{2.0}{rad/s}$ and a rod 0.50 m long. When does the bead reach the end, and how fast does it move along the rod then? (c) The bead has the mass 50 g. How hard does the rod push it sideways at the moment it leaves? Which inertial force does this push balance?
:::

::: figure fig:exr-bead-on-rod {fig=m1-13-exr-bead-on-rod width=0.5 alt="A rod seen from above turns anticlockwise about one end, marked by a dot. A bead sits on the rod at the distance r from the axis. A curved arrow marks the turn Omega, and an arrow along the rod shows that the bead slides outward."}
The rod and the bead of @exr:bead-on-rod, seen from above.
:::

::: exercise exr:liquid-surface {level=2 kind=derivation}
A round bucket of radius $\qty{0.15}{m}$ holds water to the height 0.10 m. It turns at the rate $\Omega$ about its axis. (a) Use the potential energy of @eq:centrifugal-potential to show that the surface of the water is the paraboloid of @eq:paraboloid. (b) Show that the mean height of the paraboloid over the bottom of the bucket is half its height at the wall, so that the centre falls by as much as the wall rises. (c) At what rate does the bottom of the bucket start to become dry at the centre? How tall must the bucket be?
:::

## The Coriolis force

::: exercise exr:foucault-latitude {level=1 kind=computation}
(a) At what rate does the plane of a Foucault pendulum turn in Da Nang, at the latitude $16.05^\circ$ north? How long does it take to turn once? (b) Find the rate at your own latitude. (c) At what latitude does the plane turn once in 48 hours? Take the sidereal day as 23.934 h.
:::

::: exercise exr:cannon-ball {level=2 kind=computation}
A gun at the latitude $45^\circ$ north fires a shell due north, as in @fig:exr-cannon-ball. With no air and no rotation of the Earth, the shell would fly for 60 s and land 20 km away. (a) Find the horizontal speed and the vertical speed at the start. (b) The horizontal motion gives a Coriolis acceleration $2\Omega v'_y\sin\lambda$ to the east. Find the deflection that it gives. (c) The vertical motion gives the acceleration $-2\Omega v'_z\cos\lambda$ along $x$. Show that it moves the shell by $\Omega\cos\lambda\,(g T^3/6)$ to the west over the flight time $T$, and find it. (d) Where does the shell land?
:::

::: figure fig:exr-cannon-ball {fig=m1-13-exr-cannon-ball width=0.5 alt="A map seen from above with north up. A gun at the bottom fires a shell north along a dashed line 20 kilometres long to a target at the top. A small arrow near the target points east, to the right, marked with a question mark."}
The shell of @exr:cannon-ball, seen from above. North is up and east is to the right.
:::

::: exercise exr:football-kick {level=2 kind=estimation}
A player at the latitude $45^\circ$ north kicks a football due north at 25 m/s, at $45^\circ$ above the ground. Neglect the air. (a) Find the time of flight and the range. (b) Estimate the deflection to the east from the horizontal motion and to the west from the vertical motion, as in @exr:cannon-ball. (c) Is the Coriolis force of any use to the player? Compare the net deflection with the size of the ball, 22 cm.
:::

::: exercise exr:foucault-no-coriolis {level=2 kind=computation sim=foucault}
The program `foucault` has only the vertical part $\Omega\sin\lambda$ of the rotation of the Earth, so a run with `-lat 0` is a run with no Coriolis term. (a) Run it with `-lat 48.85` and with `-lat 0`, and plot the angle of the plane of swing in `turn.csv` against the time for both. What is left when the Coriolis term is off? (b) In `path.csv` of the run for Paris, with the rotation 200 times larger, find the angle by which the plane turns in one period. Compare it with 200 times the true turn of one period. (c) Run with `-lat -33.9`, the latitude of Sydney. Which way does the plane turn, and how fast?
:::

::: exercise exr:foucault-equations {level=3 kind=derivation}
Start from @eq:foucault-equations, and write $\Omega_z = \Omega\sin\lambda$. (a) Put $\zeta = x + \mathrm{i}y$ and show that $\ddot\zeta + 2\mathrm{i}\Omega_z\dot\zeta + \omega_0^2\zeta = 0$. (b) Put $\zeta = \mathrm{e}^{-\mathrm{i}\Omega_z t}w$ and show that $\ddot w + (\omega_0^2 + \Omega_z^2)w = 0$ exactly. (c) What does the motion of $w$ look like, and what does the factor $\mathrm{e}^{-\mathrm{i}\Omega_z t}$ do to it? In which sense does the plane turn in the northern half of the Earth? (d) The ball is let go from rest at $x = A$, $y = 0$. Find $w(t)$, and show that the path has a sharp point at each end of the swing.
:::

## The limits of Newtonian mechanics

::: exercise exr:electron-tube {level=1 kind=computation}
A voltage of 25 kV accelerates electrons from rest in a television tube, so each electron has the kinetic energy $K = \qty{25}{keV}$. The rest energy of an electron is $m c^2 = \qty{511.0}{keV}$. (a) Find the speed from Newton's $K = \tfrac12 m v^2$, as a part of $c$. (b) In relativity, $K = (\gamma - 1)m c^2$. Find $\gamma$ and the speed. (c) By what percent is Newton's speed too large?
:::

## The labs

::: exercise exr:marble-lab {level=2 kind=computation}
Use run 4 of the sample record of @lab:rotating-marble: $\Omega = \qty{1.92}{rad/s}$, $v = \qty{0.28}{m/s}$ and $\kappa = 14.4 \pm 0.7$ per metre. (a) Find the Coriolis acceleration $2\Omega v$ of the marble near the axis, and the radius of curvature $1/\kappa$ of its path. (b) Find the centrifugal acceleration at the edge of the window, 4 cm from the axis, as a part of the Coriolis acceleration. Use this to explain why the fit uses only a small window, and why the measured curvature is a little too large. (c) If the marble rolled twice as fast at the same rate of the turn, what curvature would you expect?
:::

::: exercise exr:equivalence-data {level=2 kind=data source=will2014}
Use the table and the fit of @lab:equivalence-tests. (a) The bound fell by $0.51 \pm 0.07$ orders of magnitude each decade from 1922 to 2022. In which year would the trend reach $10^{-17}$, if it went on from the value $6.9 \times 10^{-15}$ of 2022? Give a range from the uncertainty of the slope. (b) A theory predicts $\eta = 1 \times 10^{-14}$ for titanium and platinum. By how many standard uncertainties does the final result of MICROSCOPE, $\eta = (-1.5 \pm 2.7) \times 10^{-15}$, differ from it? (c) Roll, Krotkov and Dicke found $\eta = (1.3 \pm 1.0) \times 10^{-11}$. Did they find a violation of the equivalence principle? Explain with the pull.
:::
