---
title: Solutions
---

## Check yourself

::: answer chk:bnd-ready
1. Poisson: $\nabla^2V = -\rho/\varepsilon_0$; Laplace: $\nabla^2V = 0$. A solution of Laplace's equation equals its mean over any sphere round a point, so no point can stand above all the points round it.
2. $\sigma = \varepsilon_0E = 8.854\times 10^{-12} \times 300\ \unit{C/m^2} = \qty{2.66}{nC/m^2}$. The field is normal to the surface: it points away from a positive charge and toward a negative one.
3. The image $-q$ sits at the depth $h$ below the sheet, on the same normal. The charge is pulled toward the sheet with $q^2/(4\pi\varepsilon_0(2h)^2)$.
4. $V = \sum_\ell (A_\ell r^\ell + B_\ell r^{-\ell - 1})P_\ell(\cos\theta)$. Near the origin only the terms $r^\ell$ stay finite. Far away the terms $r^{-\ell - 1}$ die out; a term $r^\ell$ is allowed there only for a field put on from outside, such as $-E_0r\cos\theta$.
5. Each term is a sine in the direction along the hot edge, $\sin(n\pi x/a)$, times a $\sinh$ in the direction across it, which is zero at the far edge.
:::

::: answer chk:bnd-uniqueness
1. Turn the sphere about its centre. The turned answer has the same charge on the same conductor, so by @thm:bnd-second it is the same answer. A charge that is the same after every turn is spread evenly.
2. The walls become one conductor of unknown potential that takes in zero net current, condition 3. The answer is still unique, but it is a different answer: the walls now carry current along them.
3. The four faces of a regular tetrahedron are carried into each other by turns that keep the centre fixed. The four problems add to $V_0$ everywhere, so the centre is at $V_0/4$.
4. $q_\mathrm{M}$ goes as $1/\Omega^2$, so it falls to $0.367/4 = 0.092$. The secular frequency goes as $q_\mathrm{M}\Omega$, so it halves to \qty{0.65}{MHz}. The depth $q_\mathrm{M}eV_0/8$ falls to \qty{3.4}{eV}.
:::

::: answer chk:bnd-images
1. The angle $120°$ is not $\pi/n$. Put $q$ at the angle $\theta_0$ inside the corner from $0$ to $120°$. Three reflections, in the plate at $120°$, then the plate at $0$, then the plate at $120°$ again, put the image $-q$ at $120° - \theta_0$. That point is inside the corner, where there is no charge.
2. The sphere carries $-qa/d$, so a third of the lines from $q$ end on it.
3. The centre then carries $Q + qa/d = \qty{1.40}{nC}$, which pushes with \qty{5.03}{\micro N}, against the pull of \qty{2.04}{\micro N} of the image: the sphere repels with \qty{2.99}{\micro N}. With $Q = q$ the force changes sign at $d = 1.618\,a = \qty{3.24}{cm}$, the golden ratio of @fig:bnd-sphere.
:::

::: answer chk:bnd-lines
1. On the plane halfway between the wires, $x = 0$, where $r_- = r_+$.
2. $\operatorname{arccosh}50/\operatorname{arccosh}100 = 4.605/5.298 = 0.869$. The capacitance falls by 13 percent, to \qty{5.25}{pF/m}.
3. The three voltages are a third of a period apart and add to zero at every instant. Their fields at the ground add as complex amplitudes and partly cancel, most of all under the middle, which is near all three.
:::

::: answer chk:bnd-slots
1. The term $n = m = 1$, which decays most slowly away from the hot face.
2. The decay rate goes as $1/w$, so the depth needed halves.
3. The pipe, with $a = \qty{2}{mm}$, keeps $e^{-2.405 \times 2} = 0.0081$. The slot keeps $e^{-\pi} = 0.043$. The pipe shields $e^{4.81 - 3.14} = 5.3$ times better.
:::

## Two uniqueness theorems

::: answer exr:bnd-two-faces
(a) $V_0/3$. (b) $V_0/3$. (c) $V_0/2$. (d) Zero on the whole plane.
:::

::: solution exr:bnd-two-faces
Each plate at $V_0$ by itself gives the centre $V_0/6$, by @ex:bnd-cube, and the potentials of the separate problems add. So two plates give $V_0/3$ whichever two they are, and three give $V_0/2$. (d) Reflect the cube in the plane halfway between plates 1 and 2 and change the sign of every potential. The boundary values are the same as before, so by @thm:bnd-first the potential is the same. On the plane itself the reflection does nothing, so $V = -V$ there, and $V = 0$.
:::

::: answer exr:bnd-neumann-flux
(a) $\oint_S\partial V/\partial n\,\mathrm{d}A = -Q/\varepsilon_0$. (b) $W$ has zero gradient. (c) The currents in and out must be equal. The meter reads differences, never the potential of the tray as a whole.
:::

::: solution exr:bnd-neumann-flux
(a) By the divergence theorem, $\oint_S\partial V/\partial n\,\mathrm{d}A = \int_{\mathcal{V}}\nabla^2V\,\mathrm{d}V = -\int_{\mathcal{V}}\rho\,\mathrm{d}V/\varepsilon_0 = -Q/\varepsilon_0$. It is Gauss's law: the outward flux of $\mathbf{E}$ is $Q/\varepsilon_0$. Data that break this rule have no solution at all.

(b) The difference $W$ of two answers obeys Laplace's equation with $\partial W/\partial n = 0$ on all of $S$. The right side of @eq:bnd-energy-identity is then zero, so $\nabla W = 0$ and $W$ is a constant. With no value of $V$ given anywhere, nothing fixes that constant.

(c) In the water $\nabla\cdot\mathbf{J} = 0$, so the current into one foil must equal the current out of the other. Then the field in the water is fixed. Any constant can be added to the potential, so the meter, which reads the difference between two points, gives every reading it gave before. It cannot tell the potential of the tray against the ground.
:::

::: answer exr:bnd-ring-balance
(a) $-Q/(4\pi\varepsilon_0R^3)$. (b) $+Q/(8\pi\varepsilon_0R^3)$. (c) Stable in the plane of the ring, unstable along the axis; the reverse for opposite signs. (d) \qty{3.0}{Hz}; the push grows by $e$ in \qty{37}{ms}.
:::

::: solution exr:bnd-ring-balance
(a) $V = (Q/4\pi\varepsilon_0)(R^2 + z^2)^{-1/2}$, and $\mathrm{d}^2V/\mathrm{d}z^2 = (Q/4\pi\varepsilon_0)(2z^2 - R^2)(R^2 + z^2)^{-5/2}$. At $z = 0$ this is $-Q/(4\pi\varepsilon_0R^3)$.

(b) The ring looks the same from every direction in its plane, so $\partial^2V/\partial x^2 = \partial^2V/\partial y^2$. The three second derivatives add to zero, so each of the two is $+Q/(8\pi\varepsilon_0R^3)$.

(c) The energy $U = qV$ curves as $q$ times these numbers. With $qQ > 0$, $U$ curves up in the plane of the ring and down along the axis: the charge is held in the plane and slides out along the axis. With $qQ < 0$ every sign turns over, and the charge is held on the axis but falls toward the ring in its plane. In neither case are all three directions stable, as Earnshaw's theorem says.

(d) $Q/(4\pi\varepsilon_0R^3) = 8.99\times 10^9 \times 10^{-8}/(0.05)^3\ \unit{V/m^2} = \qty{7.19e5}{V/m^2}$. In the plane the spring constant is $q$ times half of this, \qty{3.60e-4}{N/m}, and $\omega = \sqrt{3.60\times 10^{-4}/10^{-6}}\ \unit{s^{-1}} = \qty{19.0}{s^{-1}}$, so $f = \qty{3.0}{Hz}$. Along the axis the equation is $m\ddot z = +q \times \qty{7.19e5}{V/m^2} \times z$, whose solutions grow as $e^{t/\tau}$ with $1/\tau = \sqrt{7.19\times 10^{-4}/10^{-6}}\ \unit{s^{-1}} = \qty{26.8}{s^{-1}}$, so $\tau = \qty{37}{ms}$.
:::

::: answer exr:bnd-paul-masses
(a) \qty{16.1}{u}. (b) $q_\mathrm{M} = 0.0857$, \qty{0.303}{MHz}, \qty{3.2}{eV}. (c) \qty{2.70}{GHz}. (d) The drive sets a lightest mass that stays.
:::

::: solution exr:bnd-paul-masses
(a) In @eq:bnd-secular, $q_\mathrm{M} = 2eV_0/(mr_0^2\Omega^2)$ holds $m$ only in the denominator. The ion of @ex:bnd-paul has $m = \qty{39.96}{u}$ and $q_\mathrm{M} = 0.3667$. The lightest ion that stays has $q_\mathrm{M} = 0.908$, so $m = 39.96 \times 0.3667/0.908\ \unit{u} = \qty{16.1}{u}$. An ion of oxygen, \qty{16.0}{u}, is lost by a narrow margin.

(b) $q_\mathrm{M} = 0.3667 \times 39.96/170.94 = 0.0857$. The secular frequency is $0.0857 \times \qty{10.0}{MHz}/(2\sqrt2) = \qty{0.303}{MHz}$, and the depth is $q_\mathrm{M}eV_0/8 = \qty{3.2}{eV}$. The heavy ion is held more weakly.

(c) The electron is lighter by the factor $\qty{6.64e-26}{kg}/\qty{9.11e-31}{kg} = 72\,900$. To keep $q_\mathrm{M}$, the drive frequency must grow by the square root of this, 270, to \qty{2.70}{GHz}, a microwave drive.

(d) The ions with $m < 2eV_0/(0.908\,r_0^2\Omega^2)$ are thrown out, and the heavier ones stay. Lowering $\Omega$ raises that mass, so the ions leave one mass after another, the lightest first. A detector outside the trap that counts them as $\Omega$ is swept gives a spectrum of the masses. Traps used as mass spectrometers work this way, mostly with $V_0$ swept and $\Omega$ fixed.
:::

## Images

::: answer exr:bnd-corner-sixty
(c) $0.673\,q^2/(4\pi\varepsilon_0r^2)$. (d) $0.673$ of the pull of one plate; \qty{60}{\micro N}.
:::

::: solution exr:bnd-corner-sixty
(a) Measure the angle from one plate, so that $q$ is at $30°$. The images are $-q$ at $-30°$, $-q$ at $90°$, $+q$ at $150°$, $-q$ at $210°$ and $+q$ at $270°$, all at the distance $r$ from the edge.

(b) Two points on the circle of radius $r$ at the angle $\phi$ apart are $2r\sin(\phi/2)$ apart. The line from $q$ to the other point makes the angle $90° - \phi/2$ with the radius through $q$. So the part of the force along the radius is the factor $\sin(\phi/2)$ of the whole. That gives $q^2\sin(\phi/2)/(4\pi\varepsilon_0\,4r^2\sin^2(\phi/2))$, the stated form, toward the edge for $-q$ and away for $+q$. The images sit in pairs at $\pm\phi$ from $q$, with the same sign, so the parts across the radius cancel. The image at $210°$ has no partner, and it lies on the radius.

(c) The two images $-q$ at $\phi = 60°$ give $2/\sin 30° = 4$, the image $-q$ at $180°$ gives $1$, and the two images $+q$ at $120°$ give $-2/\sin 60° = -2.309$. In all $(4 + 1 - 2.309)/4 = 0.673$, in units of $q^2/(4\pi\varepsilon_0r^2)$.

(d) The charge is $r\sin 30° = r/2$ from each plate. One plate would pull with $q^2/(4\pi\varepsilon_0(2 \cdot r/2)^2) = q^2/(4\pi\varepsilon_0r^2)$, so the corner pulls with $0.673$ of that, as the right angle pulled less than two plates. For \qty{1}{nC} at \qty{1}{cm}, $F = 0.673 \times 8.99\times 10^9 \times 10^{-18}/10^{-4}\ \unit{N} = \qty{60}{\micro N}$.
:::

::: answer exr:bnd-sphere-work
(a) $W = -q^2a/(8\pi\varepsilon_0(d^2 - a^2))$. (c) \qty{-42.8}{nJ}.
:::

::: solution exr:bnd-sphere-work
(a) The force pulls toward the sphere, so the agent holds the charge back and does the work $W = \int_\infty^d(-F_\mathrm{pull})\,\mathrm{d}s$. With @eq:bnd-sphere-force, $W = -\frac{q^2a}{4\pi\varepsilon_0}\int_d^\infty\frac{s\,\mathrm{d}s}{(s^2 - a^2)^2} = -\frac{q^2a}{8\pi\varepsilon_0(d^2 - a^2)}$.

(b) The image $-qa/d$ at $a^2/d$ gives at $q$ the potential $V_\mathrm{i} = -qa/(4\pi\varepsilon_0d(d - a^2/d)) = -qa/(4\pi\varepsilon_0(d^2 - a^2))$, so $W = \tfrac12qV_\mathrm{i}$. The image is not a fixed charge. It grows and moves as $q$ comes in, and the force at each step is that of the image of that step. Its work is half of what a fixed charge of the final size would give. Put another way, the energy sits in the field outside the sphere only, which is half of the space of the charge and its image.

(c) $V_\mathrm{i} = 8.99\times 10^9 \times (-0.40\times 10^{-9})/0.042\ \unit{V} = \qty{-85.6}{V}$, and $W = \tfrac12 \times \qty{1.0e-9}{C} \times (\qty{-85.6}{V}) = \qty{-42.8}{nJ}$. It is negative: the field does work on the charge as it comes in.
:::

::: answer exr:bnd-inside-sphere
(b) $-q$. (c) \qty{0.80}{\micro N}, toward the near wall. (d) Only at the centre, and the balance there is unstable.
:::

::: solution exr:bnd-inside-sphere
(a) The derivation of @der:bnd-sphere-image used only the two distances from a point on the sphere. With $d < a$ and $b = a^2/d > a$ the algebra is the same, and $r_2/r_1 = a/d$ still holds. The image lies outside the region inside the sphere, as an image must.

(b) Every line from $q$ ends on the inner surface, so by Gauss's law that surface carries $-q$. The image $-qa/d = -2q$ is larger. It is not a charge on the surface, only a way to write the field inside. Outside the sphere the potential is zero, not the field of $q$ and its image.

(c) The image $-\qty{2.0}{nC}$ is at \qty{20}{cm} from the centre, \qty{15}{cm} from $q$. $F = 8.99\times 10^9 \times 10^{-9} \times 2\times 10^{-9}/(0.15)^2\ \unit{N} = \qty{0.80}{\micro N}$, away from the centre, toward the near wall.

(d) By symmetry the force is zero at the centre only. A small step off the centre gives a force outward, toward the near wall, so the balance is unstable, as Earnshaw's theorem says.
:::

## Line charges and cylinders

::: answer exr:bnd-apollonius
(c) The line charges are \qty{1.73}{mm} from the middle, \qty{0.27}{mm} from each axis toward the other wire.
:::

::: solution exr:bnd-apollonius
(a) $(x + c)^2 + y^2 = k^2[(x - c)^2 + y^2]$ gives $(k^2 - 1)(x^2 + y^2) - 2c(k^2 + 1)x + (k^2 - 1)c^2 = 0$. Divide by $k^2 - 1$: $(x - h)^2 + y^2 = h^2 - c^2$ with $h = c(k^2 + 1)/(k^2 - 1)$. The radius is $a = \sqrt{h^2 - c^2}$, and $h^2 - c^2 = c^2[(k^2 + 1)^2 - (k^2 - 1)^2]/(k^2 - 1)^2 = 4c^2k^2/(k^2 - 1)^2$, so $a = 2ck/(k^2 - 1)$.

(b) $(h - c)(h + c) = h^2 - c^2 = a^2$.

(c) Here $h = \qty{2.0}{mm}$ and $a = \qty{1.0}{mm}$, so $c = \sqrt{4 - 1}\ \unit{mm} = \qty{1.73}{mm}$.
:::

::: answer exr:bnd-twin-spark
(b) \qty{110.8}{V/m} for each volt, 2 percent above the estimate \qty{108.6}{V/m}. (c) $E_\mathrm{c} = \qty{5.9}{MV/m}$ and about \qty{53}{kV}, twice the \qty{27}{kV} that \qty{3}{MV/m} gives. What begins is a glow round each wire, the corona, not a spark across the gap. (d) \qty{2164}{V/m} for each volt. With \qty{3}{MV/m} the spark comes at \qty{1.4}{kV}, a low estimate; with \qty{5}{MV/m} it comes near \qty{2.3}{kV}. The thin-wire estimate gives \qty{546}{V/m}, four times too little.
:::

::: hint exr:bnd-twin-spark
At the near point the two lines push the field the same way; at the far point they act against each other.
:::

::: solution exr:bnd-twin-spark
(a) The right wire has its axis at $x = h$, and the lines sit at $\pm c$ with $c = \sqrt{h^2 - a^2}$. The near point $x = h - a$ is at $c - h + a$ from $+\lambda$ and at $h - a + c$ from $-\lambda$; both fields point toward $-\lambda$, so
$$ E_\mathrm{near} = \frac{\lambda}{2\pi\varepsilon_0}\left(\frac{1}{c - h + a} + \frac{1}{c + h - a}\right) , \qquad E_\mathrm{far} = \frac{\lambda}{2\pi\varepsilon_0}\left(\frac{1}{h + a - c} - \frac{1}{h + a + c}\right) , $$
with $U = (\lambda/\pi\varepsilon_0)\operatorname{arccosh}(h/a)$.

(b) With $h = \qty{50}{mm}$, $c = \qty{49.990}{mm}$, the distances are \qty{0.990}{mm} and \qty{98.99}{mm}, and $E_\mathrm{near}/U = (1010.1 + 10.1)\ \unit{m^{-1}}/(2 \times 4.605) = \qty{110.8}{m^{-1}}$. The far point has \qty{106.4}{m^{-1}}. The thin-wire estimate is $1/(2 \times \qty{1}{mm} \times \ln 100) = \qty{108.6}{m^{-1}}$, 2 percent low at the near point.

(c) With \qty{3}{MV/m}, $U = \qty{3e6}{V/m}/\qty{110.8}{m^{-1}} = \qty{27}{kV}$. But the field falls to half within a millimetre of the wire, and a breakdown needs a strong field over a longer path. Peek's rule gives $E_\mathrm{c} = \qty{3}{MV/m} \times (1 + 0.301\sqrt{10}) = \qty{5.9}{MV/m}$ for $a = \qty{1}{mm}$. So the wires hold about twice as much, near \qty{53}{kV}. Even then the air breaks down only in a thin layer round each wire, which glows: the corona. In the middle of the gap the field is $U/(c\operatorname{arccosh}(h/a)) = \qty{0.23}{MV/m}$, far too weak for a spark across the \qty{10}{cm}.

(d) With $h = \qty{1.25}{mm}$, $c = \qty{0.75}{mm}$. The near point is \qty{0.5}{mm} from $+\lambda$ and \qty{1.0}{mm} from $-\lambda$, so $E_\mathrm{near}/U = (2000 + 1000)\ \unit{m^{-1}}/(2 \times 0.693) = \qty{2164}{m^{-1}}$. With \qty{3}{MV/m} the spark comes at \qty{1.4}{kV}, a low estimate. Over a gap of \qty{0.5}{mm} air needs near \qty{5}{MV/m}, so the spark comes near \qty{2.3}{kV}. The field is strong across the whole gap, so the breakdown is a spark from wire to wire and not a corona. The estimate gives $1/(2 \times \qty{1}{mm} \times \ln 2.5) = \qty{546}{m^{-1}}$. It treats the charge as spread evenly. @fig:bnd-exr-spark shows that it crowds on the facing sides, where the field is three times the mean and nine times the field on the far side.
:::

::: answer exr:bnd-ground-conductor
(a) $\tau \approx \qty{90}{ns}$ for dry soil, $4\times 10^{-6}$ of the period. (b) \qty{7.2e-8}{C/m^2} and \qty{2.3e-5}{A/m^2}. (c) About \qty{0.05}{V/m}, a few millionths of the field in the air.
:::

::: solution exr:bnd-ground-conductor
(a) $\partial\rho/\partial t = -\nabla\cdot\mathbf{J} = -\sigma_\mathrm{s}\nabla\cdot\mathbf{E} = -(\sigma_\mathrm{s}/\varepsilon)\rho$, so $\rho$ dies as $e^{-t/\tau}$ with $\tau = \varepsilon/\sigma_\mathrm{s}$. For dry soil $\tau = 10 \times 8.85\times 10^{-12}/10^{-3}\ \unit{s} = \qty{89}{ns}$, and for moist soil \qty{8.9}{ns}. The period is \qty{20}{ms}, more than $10^5$ times longer, so the charge in the soil follows the field at every instant.

(b) $\sigma = \varepsilon_0E = 8.85\times 10^{-12} \times 8100\ \unit{C/m^2} = \qty{7.2e-8}{C/m^2}$. It swings at $\omega = \qty{314}{s^{-1}}$, so the current into each square metre is $\omega\sigma = \qty{2.3e-5}{A/m^2}$.

(c) A strip \qty{20}{m} wide takes in $\qty{2.3e-5}{A/m^2} \times \qty{20}{m} = \qty{4.5e-4}{A}$ for each metre along the line. Through a cross-section \qty{10}{m} deep that is \qty{4.5e-5}{A/m^2}, and in dry soil the field that drives it is $J/\sigma_\mathrm{s} = \qty{0.045}{V/m}$. That is $6\times 10^{-6}$ of the \qty{8.1}{kV/m} in the air, and ten times less in moist soil. The surface of the ground is one equipotential to this accuracy, which is what a grounded plane means.
:::

::: answer exr:bnd-person-under-line
(b) \qty{27}{nC}. (c) \qty{8.5}{\micro A}. (d) \qty{46}{\micro A}.
:::

::: hint exr:bnd-person-under-line
The rod is grounded, so at each height its own charge and that of its image must cancel the potential $E_0z$.
:::

::: solution exr:bnd-person-under-line
(a) The body is joined to the ground through the feet, so its surface is at the potential of the ground. The field by itself would put the head \qty{1.75}{kV} above the feet in a field of \qty{1}{kV/m}. The charge on the body must cancel $E_0z$ at each height, more at the head than at the feet, so $\lambda$ grows with $z$. The ground is a conductor too, and the charge on the body draws an opposite charge into it. Its field is that of the image, by @eq:cap-image.

(b) Setting $\lambda\ln(2h/b)/(2\pi\varepsilon_0) = E_0z$ gives the stated $\lambda(z)$. With $\ln(2h/b) = \ln 23.3 = 3.15$, the total charge is $\int_0^h\lambda\,\mathrm{d}z = \pi\varepsilon_0E_0h^2/\ln(2h/b) = \pi \times 8.85\times 10^{-12} \times 1000 \times 1.75^2/3.15\ \unit{C} = \qty{27}{nC}$.

(c) $I = \omega Q = 314 \times \qty{2.7e-8}{C}/\unit{s} = \qty{8.5}{\micro A}$, of order ten microamperes for each kilovolt per metre.

(d) The current grows with $E_0$: \qty{46}{\micro A} at \qty{5.47}{kV/m}. The weakest part is the logarithm. A real rod has more charge at its top than the formula gives, because nothing above the end shares the work. A body also has arms, a head and shoes. The estimate is good to a factor of about two, enough to say tens of microamperes and not milliamperes.
:::

## Fields in boxes, slots and pipes

::: answer exr:bnd-box-coefficients
(c) $0.1738\,V_0$. (d) The terms up to $n, m = 5$, nine terms in all.
:::

::: solution exr:bnd-box-coefficients
(a) On $0 < x < a$, $\int_0^a\sin(n\pi x/a)\,\mathrm{d}x = 2a/(n\pi)$ for odd $n$ and zero for even $n$. The sine coefficient of 1 is $(2/a)(2a/n\pi) = 4/(n\pi)$. In two directions the coefficients multiply, $16/(\pi^2nm)$.

(b) Each term is $XYZ$ with $X'' = -(n\pi/a)^2X$, $Y'' = -(m\pi/b)^2Y$ and $Z'' = \gamma_{nm}^2Z$, so $\nabla^2(XYZ) = 0$. The sines vanish on the four side faces and $\sinh 0 = 0$ on the bottom face. On the top face the $\sinh$ ratio is 1, and (a) gives $V_0$.

(c) At the centre of a cube, $\sin(\pi/2) = 1$ and $\gamma_{11}c = \sqrt2\,\pi$. The first term is $(16/\pi^2)\sinh(\pi/\sqrt2)/\sinh(\sqrt2\,\pi) = 1.6211 \times 4.5564/42.508 = 0.1738$.

(d) The sums with $n, m$ up to 1, 3 and 5 differ from $1/6$ by $7.1\times 10^{-3}$, $-1.9\times 10^{-4}$ and $5.9\times 10^{-6}$. At the centre each term carries $e^{-\gamma_{nm}c/2}$, and the higher terms die fast. Near the hot face that factor goes to 1, and the sum must build the jump from $V_0$ to zero at the edges of the face, which needs many terms.
:::

::: answer exr:bnd-slot-closed
(c) $A_n = 4V_0/(n\pi)$, odd $n$. (d) $0.05499\,V_0$ and $0.05502\,V_0$, within 0.06 percent.
:::

::: solution exr:bnd-slot-closed
(a) Let $t = e^{-\pi(z - \mathrm{i}x)/w}$. Then $\operatorname{artanh}t = \tfrac12\mathrm{Log}[(1 + t)/(1 - t)]$, and its imaginary part is $\tfrac12\arg[(1 + t)(1 - \bar t)] = \tfrac12\arctan[2\,\mathrm{Im}\,t/(1 - \lvert t\rvert^2)]$. With $\mathrm{Im}\,t = e^{-\pi z/w}\sin(\pi x/w)$ and $\lvert t\rvert^2 = e^{-2\pi z/w}$, the fraction is $\sin(\pi x/w)/\sinh(\pi z/w)$. So $V$ is the stated imaginary part. It is an analytic function of $z - \mathrm{i}x$, so $V$ obeys Laplace's equation (@sec:anf-potentials).

(b) On the walls $\sin(\pi x/w) = 0$, so $V = 0$. As $z \to 0$ inside the slot, the fraction grows without bound, the arctan tends to $\pi/2$, and $V \to V_0$.

(c) $\operatorname{artanh}t = t + t^3/3 + t^5/5 + \cdots$, and the imaginary part of $t^n$ is $e^{-n\pi z/w}\sin(n\pi x/w)$. So $V = \sum_{n\ \text{odd}}(4V_0/n\pi)\sin(n\pi x/w)\,e^{-n\pi z/w}$.

(d) At $x = w/2$ and $z = w$, $V = (2V_0/\pi)\arctan(1/\sinh\pi) = 0.05499\,V_0$. The first term is $(4V_0/\pi)e^{-\pi} = 0.05502\,V_0$. The next term, $-(4V_0/3\pi)e^{-3\pi}$, is $3\times 10^{-5}V_0$ and makes up the difference.
:::

::: answer exr:bnd-oven-door
(a) \qty{1226}{m^{-1}}, 0.09 percent below the rate at zero frequency. (b) 0.29 and 0.025. (c) \qty{17.1}{mm}, \qty{17.6}{GHz}. (d) About \qty{7}{cm} across.
:::

::: solution exr:bnd-oven-door
(a) The wavelength is $c/f = \qty{12.24}{cm}$, so $k = \qty{51.3}{m^{-1}}$. With $a = \qty{1.5}{mm}$, $j'_{11}/a = \qty{1227}{m^{-1}}$, and $\sqrt{1227^2 - 51.3^2}\ \unit{m^{-1}} = \qty{1226}{m^{-1}}$. The wave changes the rate by 0.09 percent: the holes act as they would at zero frequency.

(b) $e^{-1.226} = 0.29$ at \qty{1}{mm} and $e^{-3.68} = 0.025$ at \qty{3}{mm}. The sheet is thin, so a door shields because the holes are small. The field that leaks through each hole fades within a few hole widths outside, as the field of a small dipole.

(c) The rate turns imaginary when $k > j'_{11}/a$, that is for $\lambda < 2\pi a/j'_{11} = 2\pi \times \qty{5}{mm}/1.841 = \qty{17.1}{mm}$. The pipe shields at all frequencies below $c/\qty{17.1}{mm} = \qty{17.6}{GHz}$.

(d) The waves of the oven run through when $2\pi a/j'_{11} > \qty{12.24}{cm}$, that is for $2a > 1.841 \times \qty{12.24}{cm}/\pi = \qty{7.2}{cm}$. Well below that the decay is fast. A hole of a few centimetres would still leak much of the field through a thin door, which is why the holes are kept to millimetres.
:::
