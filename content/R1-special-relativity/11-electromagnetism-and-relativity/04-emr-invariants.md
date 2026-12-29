---
title: What all observers agree on
---

The rule of @sec:emr-transform changes both fields from frame to frame. Two frames give the same pair of events different times and distances, yet they agree on the interval (@eq:std-interval). The fields have numbers of the same kind. This section finds them and puts them to work.

## Two invariants

Take the fields $\mathbf{E}$ and $\mathbf{B}$ at one event in the frame $S$, and the fields $\mathbf{E}'$ and $\mathbf{B}'$ at the same event in the frame $S'$, which moves at $v$ along $+x$.

::: derivation der:emr-invariants (Two numbers that all frames agree on)
Start with the dot product of the two fields. The parts along $x$ do not change, so $E'_xB'_x = E_xB_x$. The parts across the boost come from @eq:emr-transform-e and @eq:emr-transform-b:

$$
E'_yB'_y + E'_zB'_z = \gamma^2 \left( E_y - vB_z \right) \left( B_y + \frac{v}{c^2}\,E_z \right) + \gamma^2 \left( E_z + vB_y \right) \left( B_z - \frac{v}{c^2}\,E_y \right) .
$$

Multiply out the brackets. The terms $vE_yE_z/c^2$ and $vB_yB_z$ each appear once with each sign, and they cancel. What remains is $E_yB_y + E_zB_z$ times $1 - v^2/c^2$, and $\gamma^2(1 - v^2/c^2) = 1$:

$$
E'_yB'_y + E'_zB'_z = E_yB_y + E_zB_z .
$$

Add the parts along $x$, and $\mathbf{E}'\cdot\mathbf{B}' = \mathbf{E}\cdot\mathbf{B}$. Now take the squares. The rule mixes $E_y$ with $B_z$, so take that pair first:

$$
E'^2_y - c^2B'^2_z = \gamma^2 \left[ \left( E_y - vB_z \right)^2 - c^2 \left( B_z - \frac{v}{c^2}\,E_y \right)^2 \right] .
$$

The cross terms are $-2vE_yB_z$ and $+2vE_yB_z$, and they cancel. The rest is $(E_y^2 - c^2B_z^2)(1 - v^2/c^2)$, so $E'^2_y - c^2B'^2_z = E_y^2 - c^2B_z^2$. The pair $E_z$ and $B_y$ gives $E'^2_z - c^2B'^2_y = E_z^2 - c^2B_y^2$ in the same way. The parts along $x$ do not change. Add the three results.
:::

So the two numbers are the same in $S$ and in $S'$:

$$
\mathbf{E}'\cdot\mathbf{B}' = \mathbf{E}\cdot\mathbf{B} , \qquad E'^2 - c^2B'^2 = E^2 - c^2B^2 .
$$ {#eq:emr-invariants}

A boost in any other direction is a turn of the axes, a boost along $x$, and the turn back. A turn changes neither a dot product nor the square of a vector. So the two numbers of @eq:emr-invariants are the same in all inertial frames, and they are called the invariants of the field. For the frame that moves at $0.6c$ through \qty{1.0}{T} in @fig:emr-boost, $B'^2 - E'^2/c^2 = 1.25^2 - 0.75^2 = 1.00$ in units of $\mathrm{T^2}$, the square of the field at rest.

## What no frame can do

The sign of $E^2 - c^2B^2$ is the same in all frames. A field that is purely magnetic in one frame has $E^2 - c^2B^2 = -c^2B^2 < 0$, so every frame finds $E' < cB'$. No frame sees it as a purely electric field. The field of charges at rest has $E^2 - c^2B^2 > 0$, and no frame sees it as purely magnetic. The wire of @sec:emr-wire shows the first case. In the frame of the charge it has both fields, $E' = \gamma_u uB$ and $B' = \gamma_u B$, and $E'^2 - c^2B'^2 = \gamma_u^2(u^2 - c^2)B^2 = -c^2B^2$, as in the frame of the wire.

The dot product does the same for the angle between the fields. If $\mathbf{E}$ and $\mathbf{B}$ are at right angles in one frame, or one of them is zero, then $\mathbf{E}\cdot\mathbf{B} = 0$, and they are at right angles in every frame. If they make some other angle, no frame puts them at right angles.

## Crossed fields

Take fields at right angles, $E_y = E$ and $B_z = B$, with $E < cB$. By @eq:emr-transform-e a frame that moves along $+x$ has $E'_y = \gamma(E - vB)$, which is zero for

$$
v = \frac{E}{B} .
$$ {#eq:emr-drift-frame}

This speed is less than $c$, since $E < cB$. The direction $+x$ is the direction of $\mathbf{E} \times \mathbf{B}$. In that frame there is only a magnetic field, and the invariant gives its size: $-c^2B'^2 = E^2 - c^2B^2$, so $B' = B\sqrt{1 - E^2/(c^2B^2)} = B/\gamma$. For $E > cB$ the roles change places. A frame at the speed $c^2B/E$ has no magnetic field, and its electric field is $E/\gamma$.

E1 found the speed of @eq:emr-drift-frame twice. A charge that moves at $E/B$ goes straight through a velocity selector (@eq:mag-selector). A charge that starts at rest drifts along $\mathbf{E} \times \mathbf{B}$ with the mean speed $E/B$. The frame of @eq:emr-drift-frame explains both. In that frame there is no electric field, so a charge at rest stays at rest, and any other charge goes round a circle in $B'$. Seen from the laboratory, the circle drifts at $E/B$.

::: example ex:emr-drift (A proton in crossed fields)
*Problem.* A proton starts at rest in the fields $E = \qty{1.0e5}{V/m}$ along $+y$ and $B = \qty{1.0}{T}$ along $+z$, the fields of the program `sims/E1/cyclotron` in E1. (a) Find the frame in which there is no electric field, and the magnetic field there. (b) Describe the motion of the proton in that frame, and find the radius of its circle and its period. (c) How far along $x$ is the proton when it next comes to rest in the laboratory?

*Solution.* (a) By @eq:emr-drift-frame the frame moves at $v = E/B = \qty{1.0e5}{m/s}$ along $+x$. Then $\beta = 1.0 \times 10^5/2.998 \times 10^8 = 3.34 \times 10^{-4}$ and $\gamma - 1 = \beta^2/2 = 5.6 \times 10^{-8}$. The field is $B' = B/\gamma$, which is \qty{1.0}{T} less $5.6 \times 10^{-8}$ of itself.

(b) In the new frame the proton starts with the speed \qty{1.0e5}{m/s} along $-x$, and only the magnetic field acts on it. It goes round a circle (@eq:mag-radius) of radius

$$
r = \frac{mv}{eB'} = \frac{1.673 \times 10^{-27} \times 1.0 \times 10^5}{1.602 \times 10^{-19} \times 1.0} = \qty{1.04e-3}{m} ,
$$

with the period $T = 2\pi m/(eB') = \qty{65.6}{ns}$ (@eq:mag-period).

(c) In the laboratory the centre of the circle moves at $v$ along $+x$. After one period the proton is back at the bottom of its circle and at rest again, a distance $vT = 1.0 \times 10^5 \times 65.6 \times 10^{-9} = \qty{6.56e-3}{m}$ further along $x$.

*Check.* This distance is $2\pi r$, as for a point on the rim of a wheel that rolls without slipping. E1 computed the same path by the Boris push and found the period \qty{65.59}{ns}.
:::

## Light in every frame

In a plane wave of light the fields are at right angles, and $E = cB$ (@eq:emw-b-equals-e-over-c). Both invariants are zero. So in every frame the fields are again at right angles with $E' = cB'$. No frame sees light as a static field, or as a purely electric or purely magnetic one.

The size of the fields does change. Let a wave move along $+x$, with $E_y = E$ and $B_z = E/c$. A frame that moves at $\beta c$ along $+x$ has, by @eq:emr-transform-e,

$$
E'_y = \gamma \left( E - \beta c\,\frac{E}{c} \right) = \gamma (1 - \beta)\,E = \sqrt{\frac{1 - \beta}{1 + \beta}}\;E .
$$

The factor is the Doppler factor of @eq:dop-factor for an observer who recedes from the source. The fields of the wave fall in the same ratio as its frequency.

::: check chk:emr-invariants
1. In $S$ there are the fields $E_y = \qty{3.0e8}{V/m}$ and $B_z = \qty{2.0}{T}$. Is there a frame with no electric field? If so, find its velocity and its magnetic field.
2. In $S$ the fields $\mathbf{E}$ and $\mathbf{B}$ make an angle of $30°$. Can another frame see them at right angles?
3. An observer moves at $0.6c$ along the direction of a plane wave of light. In the frame of the observer, what fraction of its first value is the electric field of the wave?
:::
