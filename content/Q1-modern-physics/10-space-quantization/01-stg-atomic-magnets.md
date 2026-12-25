---
title: Atoms as small magnets
---

A silver atom carries no net charge, so a magnetic field exerts no Lorentz force on it as a whole. Why should a magnet act on it at all? Because an electron that circles a nucleus is a small current loop, and E1 showed that a current loop is a magnet. This section finds how strong such an atomic magnet is, and what a field does to it.

## An orbit is a current loop

Take an electron on a circle of radius $r$ with the speed $v$. E1 found its moment, $evr/2$, and wrote it as $(e/2m_\mathrm{e})L$ with the angular momentum $L = m_\mathrm{e}vr$ (@eq:mag-orbit-moment). E1 called the moment $\mathbf{m}$. In this chapter $m$ is a mass, so we follow atomic physics and write the moment as $\boldsymbol{\mu}$. The charge of the electron is negative, so its current runs against its motion and the moment points against the angular momentum, @fig:stg-current-loop:
$$
\boldsymbol{\mu} = -\frac{e}{2m_\mathrm{e}}\,\mathbf{L}.
$$ {#eq:stg-orbital-moment}
This is the **orbital magnetic moment** of the electron. Its size divided by the size of the angular momentum is the **gyromagnetic ratio**,
$$
\gamma = \frac{\mu}{L} = \frac{e}{2m_\mathrm{e}} = \qty{8.794e10}{C/kg}.
$$ {#eq:stg-gyromagnetic}
The ratio holds for a circle of any size and for any speed. The rule is more general than the circle, as the next result shows.

::: figure fig:stg-current-loop {fig=q1-10-current-loop width=0.75 alt="An ellipse drawn in perspective, a circular orbit seen from slightly above, with a small dark dot on it labelled electron and an arrow along the orbit labelled v. An arrow labelled I runs along the orbit the other way. From the centre a long arrow labelled L points up and a long arrow labelled mu points down. A dashed line from the centre to the electron is labelled r."}
An electron on a circular orbit seen from slightly above. It moves with the velocity $\mathbf{v}$, so the current $I$ runs the other way. The angular momentum $\mathbf{L}$ points up, and the magnetic moment $\boldsymbol{\mu}$ points down, @eq:stg-orbital-moment.
:::

::: theorem thm:stg-moment-orbit (Moment and angular momentum of an orbit) {lean="none: the identity for a charge on a circle is a target of the Lean list of Q1 that is not written yet"}
A point charge $q$ of mass $m$ moves on a closed orbit in a plane under a central force, slowly compared with light. Averaged over one period, its magnetic moment is
$$
\boldsymbol{\mu} = \frac{q}{2m}\,\mathbf{L}.
$$ {#eq:stg-moment-orbit}
:::

The proof uses the swept area of M1. In the time $\mathrm{d}t$ the line from the centre to the charge sweeps the area $|\mathbf{r} \times \mathbf{v}|\,\mathrm{d}t/2 = L\,\mathrm{d}t/(2m)$. A central force keeps $\mathbf{L}$ fixed, so in one period $T_\mathrm{p}$ the line sweeps the whole orbit, of area $A = LT_\mathrm{p}/(2m)$. The charge passes each point once per period, so the mean current is $I = q/T_\mathrm{p}$. The moment of a plane loop is $IA$ along the normal of the right-hand rule (@eq:mag-dipole-moment). For a positive charge this normal points along $\mathbf{L}$. So $\mu = (q/T_\mathrm{p})(LT_\mathrm{p}/2m) = qL/(2m)$. For the electron, $q = -e$ gives @eq:stg-orbital-moment for an ellipse as well as for a circle.

## The Bohr magneton

Bohr's orbits of Chapter 8 have the angular momentum $L = n\hbar$ (@eq:bhr-quant). By @eq:stg-orbital-moment their moments have the sizes $n\,e\hbar/(2m_\mathrm{e})$, whole multiples of one natural unit. This unit is the **Bohr magneton**,
$$
\mu_\mathrm{B} = \frac{e\hbar}{2m_\mathrm{e}} = \qty{9.2740100657e-24}{J/T} = \qty{5.7883817982e-5}{eV/T},
$$ {#eq:stg-bohr-magneton}
with the value of CODATA 2022 [@mohr2025]. The joule per tesla is the same unit as the ampere square metre of E1. Atomic magnets come in sizes of about one Bohr magneton.

::: example ex:stg-bohr-orbit (The first orbit of hydrogen as a current loop)
In the first orbit of Bohr the electron moves with $v_1 = \qty{2.188e6}{m/s}$ on a circle of radius $a_0 = \qty{5.29177e-11}{m}$ (@eq:bhr-speed, @eq:bhr-radius). Find the current, the area and the moment.

One turn takes $2\pi a_0/v_1 = \qty{1.520e-16}{s}$, so the current is $I = e/(\qty{1.520e-16}{s}) = \qty{1.054}{mA}$. The area is $\pi a_0^2 = \qty{8.797e-21}{m^2}$. The moment is $IA = \qty{9.274e-24}{A.m^2}$, one Bohr magneton, as it must be for $L = \hbar$. A current of a milliampere flows round a loop a tenth of a nanometre across.
:::

How strongly does a field of one tesla hold such a magnet? The energy of a moment in a field is $U = -\boldsymbol{\mu}\cdot\mathbf{B}$ (@eq:mag-dipole-energy). The difference between a moment along the field and one against it is $2\mu B$.

::: example ex:stg-thermal (Atomic magnets against heat)
Compare $\mu_\mathrm{B}B$ for $B = \qty{1}{T}$ with the thermal energy $k_\mathrm{B}T$ at $\qty{300}{K}$. Do the same at $\qty{1323}{K}$, the temperature of the silver oven of Section 3.

By @eq:stg-bohr-magneton, $\mu_\mathrm{B}B = \qty{5.788e-5}{eV}$. At $\qty{300}{K}$, $k_\mathrm{B}T = \qty{0.02585}{eV}$, so the ratio is $2.24 \times 10^{-3}$. Suppose a moment could take only the two settings along and against the field. In equilibrium the Boltzmann factor $e^{2\mu_\mathrm{B}B/(k_\mathrm{B}T)} = 1.0045$ would favour the setting along the field by 0.45 percent. At $\qty{1323}{K}$, $k_\mathrm{B}T = \qty{0.1140}{eV}$ and the ratio falls to $5.08 \times 10^{-4}$. A laboratory field barely lines up atomic magnets in a hot gas. To sort the atoms by the direction of their moments, we need a force, not an energy.
:::

## Torque and precession

A field turns a compass needle towards itself with the torque $\boldsymbol{\tau} = \boldsymbol{\mu} \times \mathbf{B}$ (@eq:mag-torque). The needle swings past the field and back, and friction ends the swings with the needle along the field. An atomic moment behaves differently, because it is tied to an angular momentum. The torque changes the angular momentum, as for the spinning top of M1 (@sec:precession):
$$
\frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \boldsymbol{\mu} \times \mathbf{B} = \gamma\,\mathbf{B} \times \mathbf{L}.
$$ {#eq:stg-torque-l}
The change of $\mathbf{L}$ is always at right angles to both $\mathbf{L}$ and $\mathbf{B}$. So $\mathbf{L}$ keeps its size and its angle with the field, and its tip goes round a circle about the field, @fig:stg-precession. The rate of this precession is the Larmor angular frequency
$$
\omega_\mathrm{L} = \gamma B = \frac{eB}{2m_\mathrm{e}}.
$$ {#eq:stg-larmor}
In a field of $\qty{1}{T}$, $\omega_\mathrm{L} = \qty{8.794e10}{rad/s}$, which is $\qty{14.0}{GHz}$. The angle between the moment and the field does not change, so neither does the energy $-\mu_zB$. Here $\mu_z$ is the component of the moment along the field, which we call the $z$ axis. A steady field by itself cannot line up an atomic moment. It can only make it precess.

::: figure fig:stg-precession {fig=q1-10-precession width=0.7 alt="A vertical arrow labelled B points up. From a point at its foot an arrow labelled L leans up and to the right at about 35 degrees from the vertical, and a shorter arrow labelled mu points the opposite way, down and to the left. A dashed ellipse around the vertical axis passes through the tip of L, with a small arrow on it showing the direction of the precession and the label omega L. A small arrow at the tip of L, tangent to the ellipse, is labelled dL/dt. An arc between B and L is labelled theta."}
Precession of an orbital moment in a field $\mathbf{B}$. The torque $\boldsymbol{\mu} \times \mathbf{B}$ is tangent to the dashed circle, so the tip of $\mathbf{L}$ goes round it at the rate $\omega_\mathrm{L}$, @eq:stg-larmor. The angle $\theta$ and the component $\mu_z$ stay the same.
:::

::: check chk:stg-atomic-magnets
1. An electron moves on a circle twice as large with the same angular momentum. What happens to its current and to its moment?
2. How strong would a field have to be for $\mu_\mathrm{B}B$ to equal $k_\mathrm{B}T$ at $\qty{300}{K}$?
3. An orbital moment precesses about a field of $\qty{0.5}{T}$. How long does one turn take?
:::
