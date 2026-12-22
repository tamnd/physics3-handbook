---
title: Oscillators everywhere
---

A lamp on a long cord, a bottle that floats in the bath and the air in an empty wine bottle do not look alike. But each has a stable position of equilibrium, and after a small push each moves back and forth about it. So each obeys @eq:sho, and the same four steps give its period. Choose one coordinate that describes the motion. Find the position of equilibrium. Write the restoring force, or the energy, for a small displacement, and keep only the first power of the displacement. Then read off $\omega_0^2$ as the stiffness divided by the inertia. When the energy has the form $\tfrac12 M\dot{q}^2 + \tfrac12 K q^2$ for a coordinate $q$, the motion is simple harmonic with $\omega_0^2 = K/M$.

## The simple pendulum

A **simple pendulum** is a small heavy body on a light string of fixed length $L$, which swings in a vertical plane. The coordinate is the angle $\theta$ of the string from the vertical. The body moves on an arc of a circle, and its distance along the arc from the lowest point is $s = L\theta$ (@fig:sho-pendulum).

::: figure fig:sho-pendulum {fig=m2-01-pendulum width=0.9}
(a) A simple pendulum at the angle $\theta$. (b) The free-body diagram of the bob: the tension of the string and the weight, with the weight split into its parts along the string and along the arc.
:::

Two forces act on the bob: the tension $F_\mathrm{T}$ of the string and the weight $mg$ (@fig:sho-pendulum). The tension is along the string, at right angles to the arc, so it does not speed the bob up along the arc. The weight has the part $mg\sin\theta$ along the arc, toward the lowest point. Newton's second law along the arc gives $m\ddot{s} = -mg\sin\theta$, or
$$ \ddot{\theta} = -\frac{g}{L}\sin\theta . $$ {#eq:sho-pendulum}
This equation is not linear, because of $\sin\theta$. For [small angles]{.idx key="small-angle approximation"} $\sin\theta \approx \theta$, with an error below 1 percent for angles below $14^\circ$. Then @eq:sho-pendulum becomes @eq:sho with
$$ \omega_0 = \sqrt{\frac{g}{L}} , \qquad T_0 = 2\pi\sqrt{\frac{L}{g}} . $$ {#eq:sho-pendulum-period}
The mass drops out, because the same mass appears in the weight and in $m\ddot{s}$. M1 Chapter 13 explains why the two masses are equal. A pendulum of \qty{0.994}{m} has $T_0 = \qty{2.000}{s}$: each swing from one side to the other takes one second.

For a larger swing the period grows (@fig:sho-pendulum-amplitude). M1 Chapter 6 found the exact period from the energy (@eq:period-integral) and plotted it in @fig:quadrature-period. For angles up to about $60^\circ$ the first terms of a series of that integral are a good guide:
$$ T \approx T_0\left(1 + \frac{\theta_0^2}{16}\right) , $$ {#eq:sho-pendulum-correction}
where $\theta_0$ is the amplitude in radians. The pendulum gets softer at large angles, as @fig:sho-force-curves shows, so a large swing takes longer.

::: figure fig:sho-pendulum-amplitude {fig=m2-01-pendulum-amplitude width=1 interactive=sho-pendulum-amplitude}
(a) The period of a pendulum in units of $T_0$ against its amplitude: the exact value from @eq:period-integral, the two-term series @eq:sho-pendulum-correction, and the small-angle value. (b) The motion of a pendulum let go from $60^\circ$, computed step by step from @eq:sho-pendulum, and a cosine with the period $T_0$ and the same amplitude. After two periods the pendulum is late. On the site, a slider sets the amplitude, and the exact and the small-angle periods are shown side by side.
:::

::: example ex:sho-pendulum-60 (A pendulum at small and large amplitude)
A pendulum of length \qty{1.000}{m} is let go from $5^\circ$, and then from $60^\circ$. Find its period each time.

*Solution.* The small-angle period is $T_0 = 2\pi\sqrt{(\qty{1.000}{m})/\const{g}} = \qty{2.006}{s}$. At $5^\circ = \qty{0.0873}{rad}$, @eq:sho-pendulum-correction adds $\theta_0^2/16 = 4.8 \times 10^{-4}$, so $T = \qty{2.007}{s}$, longer by \qty{1}{ms}. At $60^\circ = \qty{1.047}{rad}$, the series adds $0.0685$ and gives $T = \qty{2.144}{s}$. The exact integral gives the factor $1.0732$ and $T = \qty{2.153}{s}$, 7 percent longer than $T_0$.

*Check.* At $60^\circ$ the series is low by 0.4 percent, because the terms it leaves out are all positive. A [pendulum clock]{.idx} with an amplitude near $5^\circ$ that changes by $0.1^\circ$ changes its period by $\theta_0\,\Delta\theta_0/8 = 1.9 \times 10^{-5}$, which is \qty{1.6}{s} in a day. Clockmakers kept the swing small and constant for this reason.
:::

## The physical pendulum

A **physical pendulum** is a rigid body that swings about a fixed horizontal axis that does not go through its centre of mass. A ruler on a nail, a leg and a phone on two strings are examples. Let $d$ be the distance from the axis to the centre of mass, and $I$ the moment of inertia of the body about the axis (@fig:sho-physical-pendulum).

::: figure fig:sho-physical-pendulum {fig=m2-01-physical-pendulum width=1}
(a) A metre ruler hangs on a nail through a hole at the distance $d$ from its centre of mass, and swings at the angle $\theta$. Its weight acts at the centre of mass. (b) The period of the ruler against $d$, from @eq:sho-physical-pendulum. The hollow dot is the shortest period, at $d = r_\mathrm{g}$. The filled dot is the hole of the example, near one end.
:::

The weight acts at the centre of mass and has the torque $-mgd\sin\theta$ about the axis. By @eq:tau-i-alpha of M1 Chapter 8, $I\ddot{\theta} = -mgd\sin\theta$. For small angles,
$$ \omega_0 = \sqrt{\frac{mgd}{I}} , \qquad T = 2\pi\sqrt{\frac{I}{mgd}} . $$ {#eq:sho-physical-pendulum}
Write the moment of inertia about the centre of mass as $mr_\mathrm{g}^2$, where $r_\mathrm{g}$ is the [radius of gyration]{.idx} (@eq:radius-of-gyration). The [parallel-axis theorem]{.idx} @eq:parallel-axis gives $I = m(r_\mathrm{g}^2 + d^2)$, and
$$ T = 2\pi\sqrt{\frac{d^2 + r_\mathrm{g}^2}{gd}} . $$
This is the formula that the phone pendulum of @lab:phone-pendulum-g used. The body swings like a simple pendulum of length $d + r_\mathrm{g}^2/d$. This length does not change when $d$ is replaced by $r_\mathrm{g}^2/d$. So a body hung on the other side of its centre of mass, at the distance $r_\mathrm{g}^2/d$, swings with the same period. [Huygens]{.idx key="Huygens, Christiaan"} found this in 1673 [@huygens1986].

::: example ex:sho-ruler (A ruler on a nail)
A uniform metre ruler hangs on a nail through a hole \qty{1}{cm} from one end, so that $d = \qty{0.49}{m}$. Find its period for small swings. Where should the hole be for the shortest period?

*Solution.* For a thin rod of length $L$, @eq:i-rod-centre gives $r_\mathrm{g}^2 = L^2/12 = (\qty{1.00}{m})^2/12 = \qty{0.0833}{m^2}$. Then
$$ T = 2\pi\sqrt{\frac{(\qty{0.49}{m})^2 + \qty{0.0833}{m^2}}{\const{g} \times \qty{0.49}{m}}} = \qty{1.63}{s} . $$
The length $d + r_\mathrm{g}^2/d$ is smallest at $d = r_\mathrm{g} = (\qty{1.00}{m})/\sqrt{12} = \qty{0.289}{m}$, where it is $2r_\mathrm{g}$. There $T = 2\pi\sqrt{2 \times (\qty{0.2887}{m})/\const{g}} = \qty{1.52}{s}$.

*Check.* A simple pendulum of the length of the ruler has $T_0 = \qty{2.01}{s}$. The ruler swings faster, because its mass is spread along it and the part near the nail hardly moves. As $d$ goes to zero, the period grows without limit: a ruler hung at its centre of mass does not swing back.
:::

## A floating body

A bottle with some sand in it [floats upright]{.idx key="floating body"} in water. Push it down a little and let it go: it bobs. Let the bottle be a cylinder with a flat bottom and the cross-section $A_\mathrm{w}$, and let it float at rest with the depth $h$ under water (@fig:sho-floating). By the [principle of Archimedes]{.idx key="Archimedes' principle"}, the water pushes up with the weight of the water that the body displaces. At rest this push equals the weight, so $m = \rho_\mathrm{w} A_\mathrm{w} h$, where $\rho_\mathrm{w}$ is the density of water. Push the body down by $x$ more. It displaces the extra volume $A_\mathrm{w}x$, and the water pushes up with the extra force $\rho_\mathrm{w} g A_\mathrm{w} x$. This is a linear restoring force with $k = \rho_\mathrm{w} g A_\mathrm{w}$. So
$$ \omega_0^2 = \frac{k}{m} = \frac{\rho_\mathrm{w} g A_\mathrm{w}}{\rho_\mathrm{w} A_\mathrm{w} h} = \frac{g}{h} , \qquad T = 2\pi\sqrt{\frac{h}{g}} . $$ {#eq:sho-floating}
The body bobs like a pendulum whose length is its depth in the water. A bottle with \qty{10}{cm} of its length under water bobs with $T = \qty{0.63}{s}$. The model leaves out the water that moves with the body and the waves that it makes. Both make the true period a little longer, and the waves take its energy away.

::: figure fig:sho-floating {fig=m2-01-floating width=1}
(a) A bottle with sand floats upright at the depth $h$. Pushed down by $x$, it displaces more water, and the water pushes up with more force. (b) A log, seen from its end, floats half under water. A small push down adds a thin layer of displaced water as wide as the log.
:::

::: example ex:sho-log (A floating log)
A log of radius $R = \qty{15}{cm}$ has half the density of water and floats on its side, half under water, as in @fig:sho-floating. Find the period of its motion up and down.

*Solution.* Let the log have the length $\ell$. At the water line it is $2R$ wide. A push down by a small $x$ displaces the extra volume $2R\ell x$, so $k = \rho_\mathrm{w} g\,2R\ell$. The mass is $m = \tfrac12\rho_\mathrm{w}\pi R^2\ell$. So $\omega_0^2 = k/m = 4g/(\pi R)$, and
$$ T = 2\pi\sqrt{\frac{\pi R}{4g}} = 2\pi\sqrt{\frac{\pi \times \qty{0.15}{m}}{4\,\const{g}}} = \qty{0.69}{s} . $$

*Check.* This is the period of a pendulum of length $\pi R/4 = \qty{11.8}{cm}$. That length is the area of the log under water, $\tfrac12\pi R^2$, divided by its width at the water line, $2R$. For the upright bottle the same rule gives the depth $h$. The width at the water line changes as the log moves, so the force is linear only for a push much smaller than $R$.
:::

## The air in a bottle

Blow across the mouth of an empty bottle, and it sounds a low note. The air in the neck moves in and out as one plug. The air in the body of the bottle acts as its spring (@fig:sho-bottle). Let the neck have the cross-section $A_\mathrm{n}$ and the length $\ell$, and the bottle the volume $V$. The plug has the mass $m = \rho A_\mathrm{n}\ell$, where $\rho$ is the density of air. When the plug moves into the bottle by $x$, the volume of the air inside falls by $A_\mathrm{n}x$. The compression is fast, so the air has no time to exchange heat with the glass. The pressure then rises by $\Delta p = \gamma p_0 A_\mathrm{n}x/V$, where $p_0$ is the pressure of the air and $\gamma = 1.40$ for air; the volume on thermodynamics derives this rule. The extra pressure pushes the plug out with the force $A_\mathrm{n}\Delta p$, so $k = \gamma p_0 A_\mathrm{n}^2/V$, and
$$ \omega_0^2 = \frac{k}{m} = \frac{\gamma p_0}{\rho}\,\frac{A_\mathrm{n}}{V\ell} = v^2\,\frac{A_\mathrm{n}}{V\ell} . $$ {#eq:sho-bottle}
Here $v = \sqrt{\gamma p_0/\rho}$ is the [speed of sound]{.idx} in air, which Volume M6 derives. In dry air at \qty{20}{°C} it is \qty{343}{m/s} [@cramer1993].

::: figure fig:sho-bottle {fig=m2-01-bottle width=1}
(a) A bottle as an oscillator: the plug of air in the neck is the mass, and the air in the body is the spring. (b) The same oscillator drawn as a body on a spring.
:::

For a wine bottle of \qty{750}{mL} with a neck of radius \qty{0.95}{cm} and length \qty{8}{cm}, take $\ell = \qty{9.6}{cm}$. The plug is a little longer than the neck, because some air outside each end moves with it. Then @eq:sho-bottle gives $\omega_0 = (\qty{343}{m/s})\sqrt{(\qty{2.84e-4}{m^2})/((\qty{7.5e-4}{m^3})(\qty{0.096}{m}))} = \qty{681}{rad/s}$, and $f = \qty{108}{Hz}$. Pour water into the bottle, and the note rises, because $V$ gets smaller. A bottle used in this way is a [Helmholtz resonator]{.idx}.

## Two atoms

The atoms of a molecule sit at the bottom of a well of potential energy. M1 Chapter 6 found the vibration of two argon atoms in the [Lennard-Jones well]{.idx key="Lennard-Jones potential"} (@ex:lennard-jones-frequency), with the [reduced mass]{.idx} of M1 Chapter 7 (@eq:reduced-mass). The same method works for every molecule of two atoms, with the curvature of its well as the spring constant.

::: example ex:sho-hcl (The vibration of a molecule of HCl)
A molecule of [hydrogen chloride]{.idx} is a hydrogen atom of \qty{1.0078}{u} bound to a chlorine atom of \qty{34.969}{u}. The [infrared spectrum]{.idx} of the molecule shows that its well has the curvature $k = \qty{516}{N/m}$ at the bottom [@huber1979]. Find the angular frequency of small vibrations, and the wavelength of light that has the same frequency.

*Solution.* The separation of the atoms moves like one body with the reduced mass $\mu = m_1 m_2/(m_1 + m_2) = (\qty{1.0078}{u})(\qty{34.969}{u})/(\qty{35.977}{u}) = \qty{0.97956}{u} = \qty{1.6266e-27}{kg}$. So
$$ \omega_0 = \sqrt{\frac{k}{\mu}} = \sqrt{\frac{\qty{516}{N/m}}{\qty{1.6266e-27}{kg}}} = \qty{5.63e14}{rad/s} , \qquad f = \frac{\omega_0}{2\pi} = \qty{8.96e13}{Hz} . $$
Light of this frequency has the wavelength $\lambda = \const{c}/f = \qty{3.34}{\mu m}$, in the infrared.

*Check.* The reduced mass is close to the mass of the hydrogen atom: the heavy chlorine atom hardly moves, and the light hydrogen atom does the swinging. Gas of HCl absorbs infrared light most strongly near \qty{3.47}{\mu m} [@huber1979]. The difference of 4 percent comes from the shape of the well away from its bottom (@fig:sho-hcl-well). The well is wider than its parabola, so the vibration is a little slower than the parabola predicts, as for the pendulum.
:::

::: figure fig:sho-hcl-well {fig=m2-01-hcl-well width=0.85}
The potential energy of the two atoms of HCl against their separation. The solid curve is a Morse curve with the depth and the curvature of the example, and the dashed parabola has the same curvature at the bottom. Near the bottom the two curves agree; higher up the well is wider than the parabola.
:::

## A circuit

E1 Chapter 11 finds the same equation for a [circuit of a coil and a capacitor]{.idx key="LC circuit"}. The charge on the capacitor obeys an equation of the form @eq:sho. The inductance of the coil takes the place of the mass, and the inverse of the capacitance takes the place of the spring constant. So the charge oscillates, the energy moves between the capacitor and the coil, and every result of this chapter holds for it.

| System | Coordinate | Inertia | Stiffness | $\omega_0^2$ |
| --- | --- | --- | --- | --- |
| body on a spring | $x$ | $m$ | $k$ | $k/m$ |
| simple pendulum | $\theta$ | $mL^2$ | $mgL$ | $g/L$ |
| physical pendulum | $\theta$ | $I$ | $mgd$ | $mgd/I$ |
| floating body | $x$ | $\rho_\mathrm{w} A_\mathrm{w} h$ | $\rho_\mathrm{w} g A_\mathrm{w}$ | $g/h$ |
| air in a bottle | $x$ | $\rho A_\mathrm{n}\ell$ | $\gamma p_0 A_\mathrm{n}^2/V$ | $v^2 A_\mathrm{n}/(V\ell)$ |
| molecule | separation | $\mu$ | $k$, the curvature of the well | $k/\mu$ |

::: check chk:sho-examples
1. Find the length of a simple pendulum with $T_0 = \qty{1.000}{s}$.
2. A pendulum clock is taken to the Moon, where $g = \qty{1.62}{m/s^2}$. By what factor does its period change?
3. Water fills half of the bottle of the text. What note does it sound now?
:::
