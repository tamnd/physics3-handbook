---
title: Heisenberg's relation
---

Section 2 found a limit for any wave and its transform. For a matter wave the wave number is a momentum, and the limit becomes a statement about a particle. This section states it with its conditions, says what the two widths mean, and applies it to a particle that passes a slit.

## From wave numbers to momenta

A plane wave with the wave number $k$ has the momentum $p_x = \hbar k$ along $x$ (@eq:wpk-hbar). So the density $|\phi(k)|^2$ is the distribution of the momentum, and its standard deviation is $\Delta p_x = \hbar\,\Delta k$. Multiply @eq:wpk-width-bound by $\hbar$.

::: theorem thm:wpk-heisenberg (The position-momentum uncertainty relation) {lean="none: follows from the width relation with p = hbar k; the general form for two observables is a target of Q2 that is not written yet"}
Prepare many copies of a particle in one state $\psi$. Measure the position $x$ on some of the copies, and the momentum $p_x$ along the same axis on the others. The standard deviations of the two sets of results obey
$$
\Delta x\,\Delta p_x \geq \frac{\hbar}{2},
$$ {#eq:wpk-heisenberg}
with equality only for a Gaussian packet. The same holds for $y$ with $p_y$ and for $z$ with $p_z$.
:::

This is the **position-momentum uncertainty relation**. Its conditions matter. The two widths are standard deviations, not half widths or errors of a meter. They belong to one state, prepared many times in the same way. They refer to the same direction. There is no bound on $\Delta x\,\Delta p_y$: a particle can have a sharp position along $x$ and a sharp momentum along $y$ at once.

E. H. Kennard proved the relation in this form in 1927, with standard deviations and the constant $\hbar/2$ [@kennard1927]. Heisenberg had written it a few months before as $\Delta x\,\Delta p \sim h$, with widths that he did not define exactly [@heisenberg1927]. In 1929 H. P. Robertson extended it to any two quantities whose order of measurement matters [@robertson1929]. The **uncertainty principle** is the general statement: some pairs of quantities, such as $x$ and $p_x$, cannot both have sharp values in any one state. Q2 derives Robertson's form, and Section 5 meets the pair of energy and time.

::: example ex:wpk-atom-electron (An electron in an atom)
An atom is about $\qty{0.1}{nm}$ across. Take $\Delta x = \qty{0.10}{nm}$ for an electron in it. Find the least spread of its momentum and of its speed.

By @eq:wpk-heisenberg,
$$
\Delta p_x \geq \frac{\hbar}{2\Delta x} = \frac{\qty{1.0546e-34}{J.s}}{2 \times \qty{1.0e-10}{m}} = \qty{5.27e-25}{kg.m/s}.
$$
The speed is spread by at least $\Delta p_x/m_\mathrm{e} = \qty{5.8e5}{m/s}$, about 600 km/s. The electron on Bohr's first orbit moves at $\alpha c = \qty{2.19e6}{m/s}$, less than four times faster. The mean of $p_x^2$ is at least $(\Delta p_x)^2$, so the kinetic energy along $x$ is at least $(\Delta p_x)^2/(2m_\mathrm{e}) = \qty{0.95}{eV}$. An electron held in an atom must move, with energies of the order of an electronvolt. Section 5 turns this into an estimate of the size of hydrogen.
:::

## What the widths mean

The relation is often read as a statement about errors: we cannot measure the position without pushing the particle. That is not what @eq:wpk-heisenberg says. Each single measurement of $x$ can be as sharp as the detector allows. A detector with a resolution of $\qty{0.001}{nm}$ finds each position to that precision. On a packet with $\Delta x = \qty{0.1}{nm}$, its results still scatter by $\qty{0.1}{nm}$ from one copy to the next. The scatter belongs to the state, not to the detector.

So $\Delta x$ and $\Delta p_x$ are spreads over many copies of one state. The relation says that no state, however it is prepared, has both spreads small. A state with a narrow spread of positions has a wide spread of momenta, as a short packet has a wide band of wave numbers. In quantum mechanics the particle has no exact position and momentum between measurements. Could exact values be hidden underneath, unknown to us? Tests of Bell's inequality, which a later volume describes, rule out a wide class of such hidden values.

## Heisenberg's microscope

Heisenberg did not argue from packets in 1927. He imagined a microscope that looks at an electron with light of a short wavelength $\lambda$, @fig:wpk-microscope [@heisenberg1927]. A lens whose rim is seen from the electron at the half-angle $\alpha$ resolves details down to about $\lambda/(2\sin\alpha)$ (compare @eq:opi-microscope-limit). So it fixes the position along $x$ to
$$
\Delta x \approx \frac{\lambda}{2\sin\alpha}.
$$
To be seen, the electron must scatter at least one photon into the lens. The photon has the momentum $h/\lambda$, and it may enter the lens anywhere within the angle $\pm\alpha$. Its momentum along $x$ after the scattering is therefore unknown within about $2(h/\lambda)\sin\alpha$. By the conservation of momentum the recoil of the electron is unknown by the same amount:
$$
\Delta p_x \approx \frac{2h\sin\alpha}{\lambda}, \qquad \Delta x\,\Delta p_x \approx h.
$$ {#eq:wpk-microscope}
A shorter wavelength sharpens the image and makes the kick larger. A wider lens does the same. The product stays near $h$.

::: figure fig:wpk-microscope {fig=q1-12-microscope width=0.8 alt="A sketch of a microscope seen from the side. An electron, a small dot, sits on a horizontal line at the bottom. A photon arrives from the left along the line, drawn as a wavy arrow. Above the electron a lens is drawn as a flat ellipse; two lines from the electron to the rims of the lens make the half-angle alpha with the vertical. Two arrows from the electron to the two rims show two possible paths of the scattered photon. A small arrow labelled recoil points from the electron to the lower right."}
Heisenberg's microscope of 1927, as he imagined it. A photon of wavelength $\lambda$ scatters off the electron into the lens, anywhere within the half-angle $\alpha$. The lens fixes $x$ to about $\lambda/(2\sin\alpha)$, but the direction of the photon, and so the recoil of the electron, is known only within $\pm\alpha$.
:::

The argument made the relation concrete for Heisenberg and his readers. It also mixed two ideas. Niels Bohr pointed out to Heisenberg that the limit comes from the aperture of the lens and from the waves in it. Heisenberg added a note to his paper. The microscope describes the kick that one measurement gives. @eq:wpk-heisenberg describes the spreads of a state, and it holds before any measurement is made. Section 8 returns to the difference.

## The single slit

A slit shows the relation at work. A beam of particles with the momentum $p$ moves along $z$ towards a slit of width $a$ in the $y$ direction, @fig:wpk-single-slit. Right behind the slit, each particle that passed is somewhere in the width $a$, so its position along $y$ is known to about $a$. Before the slit $p_y$ was zero. Behind it the particles spread into a diffraction pattern, with its first dark places at $\sin\theta_1 = \lambda/a$ (@eq:ftr-slit). Most of the particles land in the central peak, between $-\theta_1$ and $\theta_1$. Their momenta along $y$ therefore spread over about
$$
p_y \approx p\sin\theta_1 = \frac{h}{\lambda}\,\frac{\lambda}{a} = \frac{h}{a}, \qquad a\,p_y \approx h.
$$ {#eq:wpk-slit}
A narrower slit fixes $y$ better and spreads the momenta more. The wavelength cancels, so the same rule holds for electrons, neutrons and photons.

::: figure fig:wpk-single-slit {fig=q1-12-single-slit width=1 interactive=wpk-slit alt="Two drawings side by side. Drawing a: parallel vertical lines of a plane wave come from the left to a wall with a narrow opening of width a. To the right of the wall the waves spread out as arcs, and two lines from the opening make the angle theta 1 with the horizontal axis. On a screen at the far right a curve of the intensity has a tall central peak and small side peaks. Drawing b: an arrow p along the horizontal axis and a second arrow of the same length tilted up by theta 1, with a short vertical arrow p y from the first arrow up to the tip of the second."}
A single slit of width $a$. (a) A plane wave of particles with the momentum $p$ passes the slit and spreads. The pattern on the screen has its first dark places at the angle $\theta_1$, with $\sin\theta_1 = \lambda/a$. (b) A particle that goes to the edge of the central peak has the momentum $p_y = p\sin\theta_1 = h/a$ along the width of the slit.
:::

For a slit with sharp edges the standard deviation of $p_y$ is infinite. The side lobes of the pattern fall off as $1/p_y^2$, like the transform of the square packet in @sec:wpk-widths. That is why @eq:wpk-slit measures the spread by the first dark place, and why it has $h$ and not $\hbar/2$. The constant depends on the measure of width, but the trade does not.

::: example ex:wpk-laser-slit (A laser through a slit)
A red laser pointer of $\qty{650}{nm}$ shines through a slit $\qty{0.10}{mm}$ wide onto a wall $\qty{2.0}{m}$ away. Find the momentum of a photon, the spread of $p_y$ by @eq:wpk-slit, and the distance between the two first dark places.

The momentum is $p = h/\lambda = \qty{1.02e-27}{kg.m/s}$. The spread is $p_y \approx h/a = \qty{6.63e-30}{kg.m/s}$, which is $\lambda/a = 0.0065$ of $p$. The first dark places lie at $\theta_1 = \qty{6.5}{mrad}$ on either side. On the wall they are $2 \times \qty{2.0}{m} \times 0.0065 = \qty{26}{mm}$ apart. A slit half as wide would double this.
:::

::: check chk:wpk-heisenberg
1. An electron has $\Delta x = \qty{1.0}{nm}$. What is the least spread of its speed?
2. A particle passes a slit that is narrow along $x$. Does the relation stop us from knowing its momentum along $y$ exactly?
3. A slit is narrowed from $\qty{0.20}{mm}$ to $\qty{0.10}{mm}$. How does the width of the central peak on the wall change?
:::
