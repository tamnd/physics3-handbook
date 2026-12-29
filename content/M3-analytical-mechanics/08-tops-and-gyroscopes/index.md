---
title: Tops and gyroscopes
---

::: figure fig:gyr-opening {fig=m3-08-opening width=1}
A top of \qty{50}{g}, a disc of radius \qty{3.0}{cm} with its centre \qty{3.0}{cm} above the tip. It is spun at 20 turns a second and let go at rest, its axis $30^\circ$ from the vertical. (a) The path of the end of its spindle for one turn round the vertical. (b) The same path seen from above. The axis dips to $38.1^\circ$ and comes back every \qty{0.153}{s}, and it goes round once in \qty{1.10}{s}.
:::

Spin a top on a table and let it go with its axis leaning. Gravity pulls its centre of mass down, and a top that does not spin falls over at once. The spinning top does not fall. Its axis moves slowly round the vertical, and it nods a little as it goes. In @fig:gyr-opening the axis drops by $8^\circ$, rises again, and draws a ring of seven arches in each turn. The axis of the Earth also goes round, slowly, once in about 26 000 years. It nods too, every 18.6 years, but for another reason: the plane of the Moon's orbit turns.

M1 found the rate of this turn for a fast gyroscope, $\Omega = Mgd/(I\omega)$ (@eq:precession-rate). It took only the spin part of the angular momentum and left the rest out. M1 also saw the nod in a simulation (@fig:nutation-path), but it could not say where the nod comes from. Why does a top not fall, and what sets the size of its nod? This chapter answers with the whole motion, slow spins and nods included.

The tools are those of this volume. Three angles describe how the top is turned, and the Lagrangian of @sec:lag-from-dalembert gives its motion. Two of the angles are cyclic, so two momenta stay constant, as in @sec:noe-cyclic. With the energy, they leave one coordinate, the tilt, which moves in an effective potential like the radius of an orbit in @sec:orb-effective. Chapter 7 gave the moments of inertia of a body and the free top (@sec:rgd-principal-axes, @sec:rgd-free-top). Here gravity adds a torque. Later in the chapter the same equations, with the pull of the Sun and the Moon in place of the weight, give the turn and the nod of the axis of the Earth (@sec:gyr-earth). A toy gyroscope then tests the rule of the slow precession at home (@sec:gyr-gyroscope-lab).

## Goals

After this chapter you can:

- describe how a body is turned by its three Euler angles, and write its angular velocity in them;
- write the Lagrangian of a heavy symmetric top, and find its two conserved momenta and its energy;
- reduce the top to one coordinate, the tilt, in an effective potential, and find the angles where it turns back;
- compute the two rates of steady precession, the rate of a fast top, and the least spin at which a top can sleep upright;
- describe the nod of the axis, with its loops, cusps and waves;
- compute the precession of the axis of the Earth from the pull of the Sun and the Moon, and read it in the IERS data;
- time the precession of a toy gyroscope against its spin.

## Are you ready?

This chapter uses the angular velocity, the principal moments, cyclic coordinates and the effective potential. Try the questions. If an answer is wrong, reread @sec:rgd-angular-velocity, @sec:rgd-principal-axes, @sec:noe-cyclic or @sec:orb-effective.

::: check chk:gyr-ready
1. A frame turns about $z$ at the rate $\Omega$, and a wheel turns in it about the frame's axis $x$ at the rate $\omega$. Give the angular velocity of the wheel at the instant when the frame's $x$ lies along the room's $x$.
2. A uniform disc of mass $m$ and radius $R$ sits at right angles on a light rod, at the distance $l$ from its end. Give its moment of inertia about the rod, and about a line through the end of the rod at right angles to it.
3. A Lagrangian is $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\phi^2) - U(r)$. Which coordinate is cyclic, and what is its momentum?
4. For the Lagrangian of question 3, write the energy with the constant momentum in place of $\dot\phi$. Which function of $r$ plays the part of the potential?
5. A wheel with $I = \qty{0.18}{kg m^2}$ spins at \qty{62.8}{rad/s} on a level axle held at one end, with its centre \qty{0.20}{m} out. Its mass is \qty{2.0}{kg}. Find its rate of precession by @eq:precession-rate.
:::

## Predict

::: figure fig:gyr-predict {fig=m3-08-predict width=0.8}
The same top twice, leaning at the same angle. (a) It spins at the rate $f$. (b) It spins at $2f$. The dashed circle is the path of the end of its spindle round the vertical.
:::

Before you read on, look at @fig:gyr-predict. Two equal tops lean at the same angle, and one spins twice as fast as the other. Does the faster top go round the vertical faster or slower, and by how much? Think too about whether a top can go round steadily at more than one rate. Write down your guess and a reason. @sec:gyr-precession answers it.
