---
title: The fields in another frame
---

@sec:emr-wire found an electric field in a frame where the other frame had only a magnetic one. @sec:emr-moving-charge found how a static electric field changes from frame to frame. This section finds the rule for any electric and magnetic fields, and checks it against both results.

## Moving plates make both fields

Charged plates at rest make an electric field. If they move along their surface, each moving plate is also a sheet of current, and the pair makes a magnetic field too. So moving plates can make any mixture of the two fields, and they let the fields be compared in two frames.

::: derivation der:emr-transform (The fields in another frame)
Let two large plates lie parallel to the $xz$ plane, the lower one with the positive charge. In their own frame $S_0$ they hold $\pm\sigma_0$ on each area. In the frame $S$ they move at the speed $v_0$ along $+x$. By @der:emr-plates their charge on each area in $S$ is $\sigma = \gamma_0\sigma_0$, with $\gamma_0$ the factor of $v_0$, and the field between them is

$$
E_y = \frac{\sigma}{\varepsilon_0} .
$$

Each plate carries the current $\sigma v_0$ across each unit of its width, in opposite directions in the two plates. The pair is a flat solenoid, and Ampère's law (@eq:bsv-ampere) gives the field between the plates as in @eq:bsv-solenoid, with the current on each length $\sigma v_0$ in place of $nI$. For the lower plate positive and the motion along $+x$, the right-hand rule points it along $+z$:

$$
B_z = \mu_0 \sigma v_0 .
$$

Now take the frame $S'$, which moves at $v$ along $+x$ of $S$. In $S'$ the plates move at $v'_0 = (v_0 - v)/(1 - vv_0/c^2)$ (@eq:lrt-add-inverse). Their factor $\gamma'_0$ follows from @eq:fvc-gamma-product, with $S$ moving at $-v$ in $S'$: $\gamma'_0 = \gamma\gamma_0 (1 - vv_0/c^2)$. So in $S'$ the plates hold $\sigma' = \gamma'_0\sigma_0 = \gamma\sigma(1 - vv_0/c^2)$, and

$$
E'_y = \frac{\sigma'}{\varepsilon_0} = \gamma \left( \frac{\sigma}{\varepsilon_0} - v\,\frac{\sigma v_0}{\varepsilon_0 c^2} \right) = \gamma \left( E_y - vB_z \right) .
$$

The last step uses $1/(\varepsilon_0 c^2) = \mu_0$ (@eq:emw-c). The magnetic field in $S'$ is $\mu_0\sigma' v'_0$. The factor $1 - vv_0/c^2$ of $\sigma'$ cancels the denominator of $v'_0$:

$$
B'_z = \mu_0 \gamma \sigma \left( v_0 - v \right) = \gamma \left( B_z - \frac{v}{c^2}\,E_y \right) ,
$$

since $\mu_0\sigma = \sigma/(\varepsilon_0 c^2) = E_y/c^2$. Two pairs of plates, one at rest and one moving, can make any $E_y$ and $B_z$ together, so the two results hold for any fields of these directions.
:::

Turn the plates by a right angle about the $x$ axis, so that they lie parallel to the $xy$ plane. Then the same steps relate $E_z$ and $B_y$, with the signs that the turn brings: $E'_z = \gamma(E_z + vB_y)$ and $B'_y = \gamma(B_y + vE_z/c^2)$.

The parts along the boost do not change. For $E_x$ this is the second case of @der:emr-plates: plates at right angles to $x$ keep their charge on each area at any speed, and their motion face first makes no magnetic field. For $B_x$ take a long solenoid along $x$, with $B_x = \mu_0 nI$ (@eq:bsv-solenoid). In a frame in which the solenoid moves along its axis, the spacing of its turns is divided by $\gamma$, so $n$ grows by $\gamma$. The charge that goes round a turn in a second of the solenoid's clock takes $\gamma$ seconds in that frame (@eq:tdl-dilation), so the current is divided by $\gamma$. The product $nI$ is unchanged, and so is $B_x$.

## The rule

Collect the six parts. For a frame $S'$ that moves at the speed $v$ along $+x$ of $S$,

$$
E'_x = E_x , \qquad E'_y = \gamma \left( E_y - vB_z \right) , \qquad E'_z = \gamma \left( E_z + vB_y \right) ,
$$ {#eq:emr-transform-e}

$$
B'_x = B_x , \qquad B'_y = \gamma \left( B_y + \frac{v}{c^2}\,E_z \right) , \qquad B'_z = \gamma \left( B_z - \frac{v}{c^2}\,E_y \right) .
$$ {#eq:emr-transform-b}

This is the **field transformation** for a boost. With the velocity $\mathbf{v} = v\,\hat{\mathbf{x}}$ of $S'$, the parts across the boost read as one vector rule. Since $\mathbf{v} \times \mathbf{B} = v\,(B_y\hat{\mathbf{z}} - B_z\hat{\mathbf{y}})$,

$$
\mathbf{E}'_\parallel = \mathbf{E}_\parallel , \qquad \mathbf{E}'_\perp = \gamma \left( \mathbf{E} + \mathbf{v} \times \mathbf{B} \right)_\perp , \qquad \mathbf{B}'_\parallel = \mathbf{B}_\parallel , \qquad \mathbf{B}'_\perp = \gamma \left( \mathbf{B} - \frac{\mathbf{v} \times \mathbf{E}}{c^2} \right)_\perp .
$$ {#eq:emr-transform}

To go back from $S'$ to $S$, change the sign of $\mathbf{v}$, as for the boost itself (@eq:lrt-inverse). Neither field is the same in all frames. A field that one frame calls purely magnetic has an electric part in another, and the reverse. The two fields together describe one thing, the electromagnetic field, and each frame splits it into $\mathbf{E}$ and $\mathbf{B}$ in its own way.

@fig:emr-boost shows the rule for a frame that moves across a magnetic field. At low speed the electric field grows as $vB$. At high speed both fields grow, and the difference of their squares, $(\gamma B)^2 - (\gamma\beta B)^2 = B^2$, stays fixed. @sec:emr-invariants returns to that difference.

::: figure fig:emr-boost {fig=r1-11-boost width=1 interactive=emr-boost-fields}
The fields in a frame that moves at the speed $\beta c$ across a uniform magnetic field $B$, in a region where the frame at rest has no electric field. The upper curve is the magnetic field in the moving frame, $\gamma B$, and the accent curve is its electric field divided by $c$, $\gamma\beta B$. Both grow without limit as $\beta \to 1$. The dotted line marks $B$. The dashed vertical line at $\beta = 0.6$ meets the curves at $1.25B$ and $0.75B$.
:::

## Two checks

*The wire.* In the frame $S$ of @sec:emr-wire the wire has no electric field, and at the charge, above the wire on the $+y$ side, its magnetic field points along $+z$ with the size $B$. The frame $S'$ of the charge moves at $u$ along $+x$. By @eq:emr-transform-e, $E'_y = \gamma_u(0 - uB) = -\gamma_u uB$. The field points toward the wire, with the size $\gamma_u uB$, as @eq:emr-wire-field found by counting ions and electrons.

*The moving charge.* In the frame $S'$ of a charge at rest there is no magnetic field. Go back to the frame $S$, in which the charge moves at $v$ along $+x$: change the sign of $v$ in @eq:emr-transform. The electric parts give $E_x = E'_x$ and $E_y = \gamma E'_y$, which is @eq:emr-e-static. The magnetic part gives $B_z = \gamma vE'_y/c^2 = vE_y/c^2$, and with the other parts,

$$
\mathbf{B} = \frac{\mathbf{v} \times \mathbf{E}}{c^2} .
$$ {#eq:emr-moving-b}

A moving charge has a magnetic field, at right angles to its velocity and to its electric field. At a low speed $\mathbf{E}$ is the field of Coulomb's law, $kq\hat{\mathbf{r}}/r^2$, and with $k/c^2 = \mu_0/(4\pi)$ the field is $\mu_0 q\,\mathbf{v} \times \hat{\mathbf{r}}/(4\pi r^2)$. This is the Biot-Savart law (@eq:bsv-element) for a moving point charge, with $q\mathbf{v}$ in place of $I\,\mathrm{d}\boldsymbol{\ell}$. E1 found the law from experiments with currents, and here it follows from Coulomb's law and the boost.

## Slow frames

At ordinary speeds $\gamma = 1$ to many digits, and the rule becomes

$$
\mathbf{E}' = \mathbf{E} + \mathbf{v} \times \mathbf{B} , \qquad \mathbf{B}' = \mathbf{B} - \frac{\mathbf{v} \times \mathbf{E}}{c^2} .
$$ {#eq:emr-transform-slow}

The first part is the Lorentz force read in a new way. A charge $q$ that moves at $\mathbf{v}$ feels the force $q(\mathbf{E} + \mathbf{v} \times \mathbf{B})$ (@eq:mag-lorentz). In its own frame it is at rest, so it feels only an electric force, $q\mathbf{E}'$. The two agree. The second part is small: at \qty{1}{m/s} through a field of \qty{1e6}{V/m}, the change of $\mathbf{B}$ is $1 \times 10^6/8.988 \times 10^{16} = \qty{1.1e-11}{T}$.

::: example ex:emr-magnet-frame (A magnet that moves at 1 m/s)
*Problem.* Between the poles of a magnet the field is \qty{0.50}{T}, along $+z$, with no electric field in the frame of the magnet. The magnet moves at \qty{1.0}{m/s} along $+x$ through the frame $S$ of a laboratory. (a) Find the electric field in $S$ between the poles. (b) By how much does the magnetic field in $S$ differ from \qty{0.50}{T}?

*Solution.* (a) Let $S'$ be the frame of the magnet. The laboratory moves at $-v$ along $x$ relative to $S'$, with $v = \qty{1.0}{m/s}$. By @eq:emr-transform-e with $-v$ in place of $v$, $E_y = \gamma(E'_y + vB'_z) = \gamma vB'_z$. Here $\gamma = 1$ to 17 digits, so

$$
E_y = vB'_z = 1.0 \times 0.50 = \qty{0.50}{V/m} ,
$$

along $+y$. (b) By @eq:emr-transform-b, $B_z = \gamma(B'_z + vE'_y/c^2) = \gamma B'_z$. With $\gamma - 1 = \beta^2/2 = (1.0/2.998 \times 10^8)^2/2 = 5.6 \times 10^{-18}$, the field is larger than \qty{0.50}{T} by $5.6 \times 10^{-18}$ of itself, or \qty{2.8e-18}{T}.

*Check.* A rod at rest in $S$ across the gap, with its length along $y$, feels the field of (a) on its charges. Over \qty{0.20}{m} it gives $0.50 \times 0.20 = \qty{0.10}{V}$. In the frame of the magnet the rod moves at \qty{1.0}{m/s} through \qty{0.50}{T}, and the motional emf $vBL$ (@eq:far-motional) is $1.0 \times 0.50 \times 0.20 = \qty{0.10}{V}$. This is the case of the rod in two frames of Chapter 2 (@ex:pst-rod), now with the field of each frame found from the rule.
:::

::: check chk:emr-transform
1. A frame moves at $0.6c$ along $+x$ through a field $B_z = \qty{1.0}{T}$, with no electric field. Find $\mathbf{E}'$ and $\mathbf{B}'$.
2. In $S$ there is the field $E_y = \qty{1.0e6}{V/m}$ and no magnetic field. Find the magnetic field in a frame that moves at \qty{100}{m/s} along $+x$.
3. In $S$ there is an electric field along $y$ and no magnetic field. Can a frame that moves along $x$ see no electric field at all?
:::
