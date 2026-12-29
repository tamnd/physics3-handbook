---
title: A charge beside a current, in two frames
---

A long straight wire carries a current, and a charge moves beside it, parallel to the wire. In the frame of the wire the force on the charge is magnetic. This section finds the force in the frame of the charge, where the charge is at rest and no magnetic force can act on it.

## The frame of the wire

Let the wire lie along the $x$ axis of the frame $S$, in which the wire is at rest. Model the metal as two rows of charge. The positive ions are at rest, with the charge $\lambda$ on each length. The free electrons move at the speed $v$ in the $-x$ direction, with the charge $-\lambda$ on each length. The two rows cancel, so the wire is neutral. The current is the charge that passes a point each second, $I = \lambda v$, in the $+x$ direction.

A charge $q > 0$ is at the distance $r$ from the wire and moves at the speed $u$ in the $+x$ direction, parallel to the current. The wire has no net charge, so it makes no electric field. Its current makes the magnetic field $B = \mu_0 I/(2\pi r)$ (@eq:bsv-wire), which circles the wire. By the Lorentz force (@eq:mag-lorentz) the charge feels the force $q\mathbf{u} \times \mathbf{B}$. The velocity and the field are at right angles, so the force has the size

$$
F = quB = \frac{\mu_0 q u I}{2\pi r} ,
$$ {#eq:emr-lab-force}

and the right-hand rule points it toward the wire. A charge that moves with the current is pulled in, as a second current in the same direction would be (@sec:bsv-parallel-wires).

## The frame of the charge

Now take the frame $S'$ that moves with the charge, at $u$ along $+x$. In $S'$ the charge is at rest, so no magnetic force acts on it, whatever field is there. Yet the charge accelerates toward the wire in $S$, and a boost along $x$ does not change the $y$ coordinate, so it accelerates toward the wire in $S'$ too. The only force that acts on a charge at rest is electric. The wire must carry a net charge in $S'$.

The charge of a particle is the same in every frame. Experiment shows it: in an atom the electrons move fast and the nucleus slowly, and atoms are neutral [@purcell2013]. So the charge on each length of a row changes only because its length changes. Let a row hold the charge $\lambda_0$ on each length in the frame in which the row is at rest. In a frame in which it moves at the speed $w$ along its length, its spacing is divided by $\gamma_w$ (@eq:tdl-contraction), and it holds the charge $\gamma_w\lambda_0$ on each length.

::: derivation der:emr-wire-charge (The charge of the wire in the frame of the charge)
The ions are at rest in $S$ with the charge $\lambda$ on each length. In $S'$ they move at $u$ in the $-x$ direction, so their charge on each length is

$$
\lambda'_+ = \gamma_u \lambda .
$$

The electrons move at $v$ in $S$, where they hold $-\lambda$ on each length. So in their own frame they are farther apart, with $-\lambda/\gamma_v$ on each length. Their velocity in $S$ is $-v$. By @eq:lrt-add their velocity in $S'$ is

$$
w = \frac{-v - u}{1 + uv/c^2} ,
$$

to the left and faster than $u$. In $S'$ they hold $-\gamma_w \lambda/\gamma_v$ on each length. The product rule @eq:fvc-gamma-product gives $\gamma_w$. Take the frame of the wire as the primed frame, in which the electrons have the velocity $-v$. Take $S'$ as the other frame, in which the wire moves at $-u$. Then $\gamma_w = \gamma_u \gamma_v (1 + uv/c^2)$, and

$$
\lambda'_- = -\frac{\gamma_w}{\gamma_v}\,\lambda = -\gamma_u \left( 1 + \frac{uv}{c^2} \right) \lambda .
$$

Add the two rows. The terms $\gamma_u\lambda$ cancel, and with $\lambda v = I$,

$$
\lambda' = \lambda'_+ + \lambda'_- = -\gamma_u \frac{uv}{c^2}\,\lambda = -\frac{\gamma_u u I}{c^2} .
$$ {#eq:emr-wire-charge}
:::

The wire is negative in $S'$. The electrons move faster than the ions in this frame, so their row contracts more, and more electrons than ions fit on each length. @fig:emr-densities shows the two rows and their sum as the speed of the charge changes.

::: figure fig:emr-densities {fig=r1-11-densities width=1 interactive=emr-wire}
The charge on each length of the wire in the frame of a charge that moves along it at the speed $u$. The unit is the charge $\lambda$ of the ions in the frame of the wire. The drift speed is set to $v = 0.2c$, so that the difference shows; in a real wire it is a few times $10^{-12}c$ or less. The upper curve is the charge of the ions, $\gamma_u\lambda$, and the lower curve is that of the electrons, $-\gamma_u(1 + uv/c^2)\lambda$. The accent curve is their sum. It is zero at $u = 0$, negative for a charge that moves with the current, and positive for a charge that moves against it.
:::

The net charge makes an electric field at the charge $q$. By @eq:gau-line a line with the charge $\lambda'$ on each length has the field $\lambda'/(2\pi\varepsilon_0 r)$ at the distance $r$. Here $\lambda'$ is negative, so the field points toward the wire, with the size

$$
E' = \frac{\gamma_u u I}{2\pi\varepsilon_0 c^2 r} = \gamma_u u \,\frac{\mu_0 I}{2\pi r} = \gamma_u u B .
$$ {#eq:emr-wire-field}

The middle step uses $\varepsilon_0 c^2 = 1/\mu_0$, from $c = 1/\sqrt{\mu_0\varepsilon_0}$ (@eq:emw-c). The force on the charge in $S'$ is $F' = qE' = \gamma_u quB$, toward the wire.

## Do the two frames agree?

In $S$ the force is $quB$, and in $S'$ it is $\gamma_u quB$. The two differ by the factor $\gamma_u$, and they should. The force is at right angles to the boost. Let the charge gain the small momentum $\Delta p_y$ toward the wire. A boost along $x$ leaves the $y$ part of the momentum unchanged (@eq:fvc-boost), so both frames count the same $\Delta p_y$. In $S'$ the charge is at rest, and it gains $\Delta p_y$ in the time $\Delta t'$ of its own clock. In $S$ the same two events are $\Delta t = \gamma_u \Delta t'$ apart (@eq:tdl-dilation). So the force in $S$, $\Delta p_y/\Delta t$, is the force in $S'$ divided by $\gamma_u$:

$$
F = \frac{F'}{\gamma_u} .
$$ {#eq:emr-force-transverse}

With $F' = \gamma_u quB$ this gives $F = quB$, the magnetic force of @eq:emr-lab-force. The two frames tell different stories, a magnetic force on a moving charge in one and an electric force on a charge at rest in the other, and they predict the same motion.

::: example ex:emr-wire-force (The force on a proton beside a wire in two frames)
*Problem.* A copper wire of the cross section \qty{1.0}{mm^2} carries \qty{10}{A}. A proton is \qty{1.0}{cm} from the wire and moves at \qty{1.0e5}{m/s}, parallel to the current. The wire has $n = \qty{8.47e28}{m^-3}$ free electrons (@ex:cur-drift-copper). (a) Find the force on the proton in the frame of the wire. (b) Find the charge of the wire, its electric field and the force in the frame of the proton. (c) What fraction of the charge of the ions is the net charge in (b)?

*Solution.* (a) By @eq:bsv-wire the field at the proton is

$$
B = \frac{\mu_0 I}{2\pi r} = \frac{4\pi \times 10^{-7} \times 10}{2\pi \times 0.010} = \qty{2.0e-4}{T} .
$$

The force is $F = euB = 1.602 \times 10^{-19} \times 1.0 \times 10^5 \times 2.0 \times 10^{-4} = \qty{3.20e-18}{N}$, toward the wire.

(b) Here $u/c = 3.3 \times 10^{-4}$, so $\gamma_u - 1 = 5.6 \times 10^{-8}$, and $\gamma_u = 1$ is enough for three digits. By @eq:emr-wire-charge,

$$
\lambda' = -\frac{uI}{c^2} = -\frac{1.0 \times 10^5 \times 10}{8.988 \times 10^{16}} = \qty{-1.11e-11}{C/m} .
$$

By @eq:emr-wire-field the field is $E' = uB = 1.0 \times 10^5 \times 2.0 \times 10^{-4} = \qty{20}{V/m}$, toward the wire. The force is $eE' = \qty{3.20e-18}{N}$, the same as in (a) to three digits.

(c) The ions hold $\lambda = neA = 8.47 \times 10^{28} \times 1.602 \times 10^{-19} \times 1.0 \times 10^{-6} = \qty{1.36e4}{C/m}$. The fraction is $1.11 \times 10^{-11}/1.36 \times 10^4 = 8.2 \times 10^{-16}$. The same number is $uv/c^2$, with the drift speed $v = I/\lambda = \qty{7.4e-4}{m/s}$.

*Check.* The field of (b) can be found another way. With $E' = \lambda'/(2\pi\varepsilon_0 r)$ and $1/(2\pi\varepsilon_0) = \qty{1.798e10}{N m^2/C^2}$, $E' = 1.11 \times 10^{-11} \times 1.798 \times 10^{10}/0.010 = \qty{20}{V/m}$.
:::

## Why a slow drift gives a force you can feel

The net charge of the wire in the frame of the proton is less than one part in $10^{15}$ of the charge of either row. The electrons drift at less than a millimetre each second, and $uv/c^2$ is the product of two small ratios, $u/c$ and $v/c$. How can a force with such a factor be felt?

The answer is the size of the charges that cancel. Each metre of the wire of @ex:emr-wire-force holds \qty{1.36e4}{C} of free electrons. Without the ions, they would make the field $1.36 \times 10^4 \times 1.798 \times 10^{10}/0.010 = \qty{2.4e16}{V/m}$ at \qty{1}{cm}. In a neutral wire the ions cancel this field to the last digit. The magnetic force is the part that is left when the two rows move at different speeds, and $8.2 \times 10^{-16}$ of \qty{2.4e16}{V/m} is \qty{20}{V/m}, the field of @ex:emr-wire-force.

So magnetism is the small difference of two huge electric forces, and relativity sets the size of the difference. It is not small in practice because matter holds so much charge of each sign, so closely balanced. A force between two wires a metre apart, \qty{2e-7}{N} on each metre for one ampere each, is a sign of how exactly the balance holds. @sec:emr-transform turns the result of this section into a rule for any fields in any frame.

::: check chk:emr-wire
1. In @ex:emr-wire-force, let the proton move against the current at the same speed. Find the charge of the wire in the frame of the proton, and the direction of the force.
2. Answer the question of the Predict box. Put $u = -v$ in @eq:emr-wire-charge and show that the wire holds $\gamma_v\beta_v^2\lambda$ on each length, with $\beta_v = v/c$. Count the two rows directly to confirm it.
3. By how much does $\gamma_u$ differ from 1 in @ex:emr-wire-force? Could a measurement of the force tell $F$ from $F'$?
:::
