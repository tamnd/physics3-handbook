---
title: Moments in fields
---

@eq:mpl-energy-series gave the energy of a set of charges in a field that varies slowly across it. The charge meets the potential, the dipole meets the field, and the quadrupole meets the gradient of the field. This section uses that series twice. First it puts one dipole in the field of another, which is why the two discs of the opening snap together. Then it turns to gravity, where the same series gives the tides and the slow turn of the axis of the Earth.

## Two dipoles

Put a dipole $\mathbf{p}_1$ at the origin and a dipole $\mathbf{p}_2$ at $\mathbf{r}$. The energy of $\mathbf{p}_2$ in the field of $\mathbf{p}_1$ is $-\mathbf{p}_2\cdot\mathbf{E}_1$, and @eq:mpl-dipole-field gives
$$ U = \frac{1}{4\pi\varepsilon_0}\,\frac{\mathbf{p}_1\cdot\mathbf{p}_2 - 3(\mathbf{p}_1\cdot\hat{\mathbf{r}})(\mathbf{p}_2\cdot\hat{\mathbf{r}})}{r^3} . $$ {#eq:mpl-two-dipoles}
It is symmetric in the two dipoles, as an energy of a pair must be. For two magnetic dipoles, put $\mu_0/4\pi$ in place of $1/4\pi\varepsilon_0$ and $\mathbf{m}$ in place of $\mathbf{p}$. Four arrangements show its range (@fig:mpl-pairs). In line and pointing the same way, head to tail, $U = -2p_1p_2/4\pi\varepsilon_0r^3$, the lowest energy of all, and the two attract. In line and pointing against each other, the sign turns and they repel. Side by side and pointing the same way, $U = +p_1p_2/4\pi\varepsilon_0r^3$, and they repel. Side by side and pointing opposite ways, the sign turns again and they attract. The force is $-\mathrm{d}U/\mathrm{d}r$ with the directions held, so it falls as $1/r^4$, one power faster than the field.

::: figure fig:mpl-pairs {fig=e4-02-pairs width=1}
Two equal dipoles at the distance $r$, with the energy of each pair in units of $p^2/4\pi\varepsilon_0r^3$. (a) In line, head to tail: $-2$, they attract. (b) In line, head to head: $+2$, they repel. (c) Side by side, the same way: $+1$, they repel. (d) Side by side, opposite ways: $-1$, they attract. The two discs of the opening sit as in (d).
:::

Two magnets on a table find the arrangement of lowest energy. Two bar magnets end to end line up head to tail. Two discs side by side turn so that one has its north pole up and the other its south pole up, as in the opening. In a crystal of molecules with a dipole, such as ice, the same energy, summed over many neighbours, helps to set how the molecules stack.

::: example ex:mpl-snap (Why the discs snap together)
The two discs of the opening lie side by side, one north up and one south up, with their centres \qty{2}{cm} apart. Each has the moment $m = \qty{0.244}{A.m^2}$ (@ex:mpl-disc-moment). Find the pull between them, and compare it with the weight of one disc, of density $\rho = \qty{7500}{kg/m^3}$ and volume $V = \qty{2.36e-7}{m^3}$.

*Estimate.* The field of one disc at the other is about $\mu_0m/4\pi r^3 = \qty{1e-7}{T.m/A} \times \qty{0.24}{A.m^2}/\qty{8e-6}{m^3} = \qty{3e-3}{T}$. The energy $mB$ is about \qty{7e-4}{J}, and over a distance of \qty{2}{cm} that is a force of a few hundredths of a newton.

*Solution.* Side by side and opposite, $U = -\mu_0m^2/4\pi r^3$, and the pull is $-\mathrm{d}U/\mathrm{d}r$. With $r = \qty{0.02}{m}$,
$$ F = \frac{3\mu_0m^2}{4\pi r^4} = \qty{0.112}{N} . $$
The weight of one disc is $W = \rho Vg = \qty{0.0174}{N}$, so the pull is 6.4 times the weight. The pull equals the weight where $r^4 = 3\mu_0m^2/4\pi W$, at $r = \qty{0.032}{m}$.

*Check.* The force falls as $1/r^4$, so at \qty{1}{cm} it is 16 times larger, \qty{1.8}{N}, the weight of a bag of sugar of \qty{180}{g}. Closer than about two diameters the dipole formula is only a guide, and the real pull at contact is larger still. That is why the two discs jump together from a few centimetres and pinch a finger that is in the way.
:::

## Gravity has moments too

The potential of gravity has the same series as the potential of charge, with the mass density in place of the charge density and $-G$ in place of $1/4\pi\varepsilon_0$. There is one difference. Mass is never negative, so its dipole moment about the centre of mass is zero, by the definition of the centre of mass. The series goes from the monopole straight to the quadrupole:
$$ \Phi = -G\left(\frac{M}{r} + \frac{Q_{ij}\,x_ix_j}{2r^5} + \cdots\right) , \qquad Q_{ij} = \int\rho\left(3x_ix_j - r^2\delta_{ij}\right)\mathrm{d}V . $$ {#eq:mpl-gravity}
The Earth spins about $z$ and is flattened at the poles. Its moments of inertia are $C$ about the axis and $A$ about any line in the equator. With the symmetry, $\int\rho x^2\,\mathrm{d}V = \int\rho y^2\,\mathrm{d}V = C/2$ and $\int\rho z^2\,\mathrm{d}V = A - C/2$. So
$$ Q_{zz} = \int\rho\left(2z^2 - x^2 - y^2\right)\mathrm{d}V = -2(C - A) . $$
A flattened Earth has $C > A$ and $Q_{zz} < 0$, like the oblate nuclei of @sec:mpl-quadrupole. F4 wrote the same term with $J_2 = (C - A)/MR^2$ and used it to turn the orbits of satellites (@eq:lgd-j2).

## The tides

The Moon, of mass $M'$ at the distance $d$, pulls on each part of the Earth. Expand its potential about the centre of the Earth. The first term that varies is a uniform field $GM'/d^2$ toward the Moon, \qty{3.32e-5}{m/s^2}. It pulls every part of the Earth alike, so the Earth falls round the common centre of mass, and a body on the Earth does not feel it. What is left is the gradient of the field, the tidal field. At the distance $R$ from the centre of the Earth, on the line to the Moon, it is $2GM'R/d^3$, pointing away from the centre on both sides. Across that line it is $GM'R/d^3$, pointing in (@fig:mpl-tide). This pattern is the field of a quadrupole, the second derivatives of the potential of the Moon. At the surface it is \qty{1.10e-6}{m/s^2} along the line, a thirtieth of the uniform pull.

::: figure fig:mpl-tide {fig=e4-02-tide width=1}
The tidal field of the Moon across the Earth, seen from above the pole. (a) The pull of the Moon at points of the Earth (grey arrows), stronger on the near side, with the Moon drawn far too close. (b) The same with the pull at the centre taken away: the tidal field, out along the line to the Moon on both sides and in across it. The stretched ocean is drawn far too large (accent). The Earth turns under the two bulges, and a coast meets two high waters in each turn.
:::

The tidal field stretches the oceans along the line to the Moon into two bulges. The Earth turns under them once a day while the Moon moves on, so most coasts see two high waters about every 24 hours and 50 minutes. The Sun makes a tidal field too, \qty{5.05e-7}{m/s^2}, 0.46 of the Moon's. Its mass is far larger, but it is far farther away, and the tidal field falls as $1/d^3$. At new and full moon the two fields line up and the tides are large; at the quarters they are at right angles and the tides are small.

## The turning axis of the Earth

The bulge at the equator is a quadrupole, and the Sun and the Moon pull on it. In @eq:mpl-energy-series write the potential energy of gravity, $\Phi$ for $V_\mathrm{e}$ and mass for charge. The uniform part moves the Earth as a whole, and the next term is $\tfrac{1}{6}Q_{ij}\,\partial_i\partial_j\Phi$. A mass $M'$ at the distance $d$ in the direction $\hat{\mathbf{d}}$ has $\partial_i\partial_j\Phi = -GM'(3\hat{d}_i\hat{d}_j - \delta_{ij})/d^3$ at the centre of the Earth. The trace of $Q_{ij}$ is zero, so the $\delta_{ij}$ drops out, and for an axial tensor $Q_{ij}\hat{d}_i\hat{d}_j = Q_{zz}P_2(\cos\beta)$, with $\beta$ the angle between the axis and $\hat{\mathbf{d}}$. The energy is
$$ U = -\frac{GM'\,Q_{zz}}{2d^3}\,P_2(\cos\beta) = \frac{GM'(C - A)}{d^3}\,P_2(\cos\beta) . $$
It is lowest at $\beta = 90°$, with the bulge toward the body. So the Sun tries to turn the equator into the plane of the orbit, with the torque $-\partial U/\partial\beta = 3GM'(C - A)\sin\beta\cos\beta/d^3$. Over one year the Sun goes round the plane of the orbit, and the axis of the Earth stays tilted from the normal of that plane by $\varepsilon = \qty{23.44}{°}$. The mean torque is $\tfrac{3}{2}(GM'/d^3)(C - A)\sin\varepsilon\cos\varepsilon$, and it points along the line where the equator meets the plane of the orbit.

A spinning Earth does not tip over under this torque. Like a top (@fig:mpl-precession), its angular momentum $C\omega$ along the axis turns round the normal of the orbit, at the rate that makes $\mathrm{d}\mathbf{L}/\mathrm{d}t$ equal to the torque:
$$ \Omega_\mathrm{p} = \frac{\text{torque}}{C\omega\sin\varepsilon} = \frac{3}{2}\,\frac{GM'}{d^3}\,\frac{C - A}{C}\,\frac{\cos\varepsilon}{\omega} . $$ {#eq:mpl-precession}
The points where the equator crosses the path of the Sun, the equinoxes, move round with it, and so this turn is called the precession of the equinoxes.

::: figure fig:mpl-precession {fig=e4-02-precession width=1}
The precession of the equinoxes. (a) The Earth with its bulge drawn far too large and the Sun far too close, tilted by $\varepsilon$ from the normal of its orbit. The Sun pulls harder on the near half of the bulge, and the torque tries to turn the equator into the plane of the orbit. (b) The angular momentum $C\omega$ turns round the normal of the orbit on a cone of half-angle $\varepsilon$, once in about 25 800 years.
:::

::: example ex:mpl-equinoxes (The precession of the equinoxes)
Find the rate of @eq:mpl-precession caused by the Sun, and then by the Moon, in arcseconds a year. The Earth has $(C - A)/C = H = 3.273795 \times 10^{-3}$ and spins at $\omega = \qty{7.292115e-5}{rad/s}$ [@petit2010], with $\varepsilon = \qty{23.44}{°}$. For the Sun $GM'/d^3 = n^2$, with $n = \qty{1.991e-7}{rad/s}$, the rate of the orbit. For the Moon $GM' = \qty{4.903e12}{m^3/s^2}$ and $d = \qty{3.844e8}{m}$.

*Estimate.* The rate is about $n^2H/\omega = \qty{4e-14}{s^{-2}} \times 0.003 / \qty{7e-5}{rad/s} \approx \qty{2e-12}{rad/s}$. A year is \qty{3e7}{s}, so that is about $6 \times 10^{-5}$ radian a year, some ten arcseconds.

*Solution.* For the Sun,
$$ \Omega_\mathrm{p} = \frac{3n^2H\cos\varepsilon}{2\omega} = \qty{2.449e-12}{rad/s} . $$
In a year of \qty{3.156e7}{s} that is \qty{7.73e-5}{rad}, or 15.9 arcseconds. For the Moon, $GM'/d^3 = \qty{8.632e-14}{s^{-2}}$, which is 2.18 times $n^2$. The Moon is small, but it is close. Its rate is 2.18 times that of the Sun, 34.7 arcseconds a year. The orbit of the Moon is tilted by \qty{5.1}{°} from that of the Earth, which lowers its part by 1.2 %. The orbit is also a little out of round, which raises it by 0.5 %, to 34.5 arcseconds. Together they give 50.4 arcseconds a year.

*Check.* The measured precession is 50.29 arcseconds a year [@capitaine2003], and the pulls of the planets account for a tenth of an arcsecond of the difference. A full turn of 1 296 000 arcseconds takes about 25 800 years. Hipparchus found the shift of the stars against the equinoxes some 2100 years ago, by comparing his positions with those of astronomers 150 years before him, a shift of about two degrees.
:::

::: check chk:mpl-interaction
1. A compass sits \qty{20}{cm} due east of a disc magnet with $m = \qty{0.244}{A.m^2}$, at the height of the disc, where the Earth has a horizontal field of \qty{40}{\micro T}. The disc lies flat with its north pole up. Does the needle turn? By how much does it turn if the disc stands on its edge with its north pole to the east?
2. Two molecules of water, each with $p = \qty{6.2e-30}{C.m}$, are \qty{0.3}{nm} apart, in line and head to tail. Find their energy from @eq:mpl-two-dipoles and compare it with $k_\mathrm{B}T$ at \qty{300}{K}.
3. The Moon pulls the bulge of the Earth harder than the Sun does. Would the precession be faster or slower if the Earth spun twice as fast, with the same bulge?
:::
