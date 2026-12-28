---
title: Solutions
---

## Check yourself

::: answer chk:cld-ready
1. $E = 2 + 0.938272 = \qty{2.93827}{GeV}$, and $pc = \sqrt{2.93827^2 - 0.938272^2} = \qty{2.78443}{GeV}$, so $p = \qty{2.784}{GeV}/c$.
2. $mc^2 = \sqrt{25 - 9} = \qty{4}{GeV}$, so $m = \qty{4}{GeV}/c^2$.
3. $\gamma = 1.25$, so $E' = 1.25\,(10 - 0.6 \times 8) = \qty{6.5}{GeV}$ and $p'_x c = 1.25\,(8 - 0.6 \times 10) = \qty{2.5}{GeV}$. In both frames $(mc^2)^2 = 100 - 64 = 42.25 - 6.25 = 36$, so $mc^2 = \qty{6}{GeV}$.
4. The total energy is \qty{2}{MeV}. The momenta are equal and opposite, so the total momentum is zero.
:::

::: answer chk:cld-invariant-mass
1. By @eq:cld-two-photons, $(Mc^2)^2 = 2 \times 100 \times 50 \times 0.5 = 5000$, so $Mc^2 = \qty{70.71}{MeV}$. At $180°$ the bracket is 2, and $Mc^2 = \sqrt{20000} = \qty{141.42}{MeV}$.
2. The positron has $E = \qty{1.511}{MeV}$ and $pc = \sqrt{1.511^2 - 0.511^2} = \qty{1.42197}{MeV}$. The total energy is \qty{2.022}{MeV}, so $(Mc^2)^2 = 2.022^2 - 1.42197^2 = 2.06649$ and $Mc^2 = \qty{1.4375}{MeV}$. The frame moves at $1.42197/2.022 = 0.7032$ times $c$.
3. Two photons that do not fly in the same direction have an invariant mass. A neutral pion at rest gives two photons of \qty{67.49}{MeV} that fly apart, and their invariant mass is \qty{134.98}{MeV}, the mass of the pion.
:::

::: answer chk:cld-decays
1. The two photons have equal and opposite momenta, so equal energies: \qty{274}{MeV} each.
2. $\gamma = 1.25$, so the energies run from $1.25 \times 50 \times 0.4 = \qty{25}{MeV}$ to $1.25 \times 50 \times 1.6 = \qty{100}{MeV}$.
3. The photon has the invariant mass zero, and the invariant mass is conserved. An electron and a positron have an invariant mass of at least \qty{1.022}{MeV}. The energy of the photon does not matter, since $M$ is the same in every frame.
:::

::: answer chk:cld-thresholds
1. $E_\mathrm{cm} = \qty{2}{GeV}$. All of it is available: new particles with masses up to \qty{2}{GeV}/$c^2$ in total can be made at rest.
2. $E_a = \qty{10.938272}{GeV}$, so $E_\mathrm{cm}^2 = 2 \times 0.938272^2 + 2 \times 10.938272 \times 0.938272 = 22.2869$ GeV², and $E_\mathrm{cm} = \qty{4.721}{GeV}$.
3. On a fixed target the products must carry the momentum of the beam, so they move and have kinetic energy. In a collider of equal beams the total momentum is zero, and the products can be made at rest.
:::

## Exercises

::: answer exr:cld-two-photons
$\theta = 31.99°$.
:::

::: solution exr:cld-two-photons
By @eq:cld-two-photons, $1 - \cos\theta = (Mc^2)^2/2E_1E_2 = 134.977^2/(2 \times 400 \times 150) = 18218.8/120000 = 0.151823$. So $\cos\theta = 0.848177$ and $\theta = 31.99°$.
:::

::: answer exr:cld-jpsi-event
(a) $Mc^2 = \qty{3.1006}{GeV}$, \qty{0.2}{MeV} above the column. (b) $0.9623c$. (c) A J/ψ.
:::

::: solution exr:cld-jpsi-event
(a) The total energy is $E = \qty{11.3960}{GeV}$, and the total momentum times $c$ is $(0.3017, -8.8136, -6.5180)$ GeV. Its square is $|\mathbf{p}c|^2 = 0.0910 + 77.6795 + 42.4843 = 120.2548$ GeV². With $E^2 = 129.8688$ GeV², @eq:cld-invariant-mass gives $(Mc^2)^2 = 9.6140$ GeV² and $Mc^2 = \qty{3.1006}{GeV}$. The column gives \qty{3.1004}{GeV}. The difference comes from the rounding of the energies and momenta to 0.1 MeV in the file.

(b) By @eq:cld-v-cm, $v_\mathrm{cm}/c = \sqrt{120.2548}/11.3960 = 10.9661/11.3960 = 0.9623$.

(c) The J/ψ, whose rest energy is \qty{3.0969}{GeV} [@navas2024].
:::

::: answer exr:cld-cm-frame
(a) $\gamma_\mathrm{cm} = (E_a + m_b c^2)/Mc^2$. (b) $E_b^* = (M^2 + m_b^2 - m_a^2)c^2/2M$. (c) $\gamma_\mathrm{cm} = 2$ and $E_b^* = 2m_\mathrm{p} c^2$.
:::

::: hint exr:cld-cm-frame
For (a), treat the whole system as one body of mass $M$, energy $E$ and momentum $p$, and use $E = \gamma Mc^2$. For (b), the target moves in the centre-of-momentum frame at the speed of that frame, but backward.
:::

::: solution exr:cld-cm-frame
(a) The system has the total energy $E = E_a + m_b c^2$ and the invariant mass $M$. In the centre-of-momentum frame its energy is $Mc^2$ and its momentum zero. Boost from there to the laboratory with the speed $\beta_\mathrm{cm}$: the energy becomes $\gamma_\mathrm{cm} Mc^2$. So $\gamma_\mathrm{cm} = E/Mc^2 = (E_a + m_b c^2)/Mc^2$.

(b) In the centre-of-momentum frame the target moves at the speed of the frame, backward, so its energy is $E_b^* = \gamma_\mathrm{cm} m_b c^2 = (E_a + m_b c^2)\,m_b/M$. From @der:cld-threshold, $E_a = (M^2 - m_a^2 - m_b^2)c^2/2m_b$. Then $E_a m_b + m_b^2 c^2 = (M^2 - m_a^2 + m_b^2)c^2/2$, and $E_b^* = (M^2 + m_b^2 - m_a^2)c^2/2M$. This is @eq:cld-e1 with $b$ in place of 1: the two particles that meet in the centre-of-momentum frame look like the two products of a decay at rest.

(c) At the threshold of the antiproton, $E_a = 7m_\mathrm{p} c^2$ and $M = 4m_\mathrm{p}$, so $\gamma_\mathrm{cm} = 8/4 = 2$, as in @ex:cld-antiproton. With $m_a = m_b = m_\mathrm{p}$, $E_b^* = 16m_\mathrm{p}^2 c^2/8m_\mathrm{p} = 2m_\mathrm{p} c^2 = \gamma_\mathrm{cm} m_\mathrm{p} c^2$.
:::

::: answer exr:cld-kaon-mu
$p^* c = \qty{235.53}{MeV}$, $E_\mu = \qty{258.15}{MeV}$, $K = \qty{152.49}{MeV}$ and $u = 0.9124c$.
:::

::: solution exr:cld-kaon-mu
With $m_2 = 0$, @eq:cld-p-star gives $p^* c = (M^2 - m_1^2)c^2/2M = (243717.0 - 11163.6)/987.354 = \qty{235.53}{MeV}$. By @eq:cld-e1, $E_\mu = (243717.0 + 11163.6)/987.354 = \qty{258.15}{MeV}$. The kinetic energy is $258.15 - 105.66 = \qty{152.49}{MeV}$, and the speed is $235.53/258.15 = 0.9124$ times $c$.
:::

::: answer exr:cld-pion-e
(a) $p^* c = \qty{69.784}{MeV}$ and $E_e = \qty{69.786}{MeV}$. (b) $\gamma = 136.6$, and $1 - \beta = 2.7 \times 10^{-5}$. (c) It is 2.3 times as large, because less of the rest energy of the pion goes into mass.
:::

::: solution exr:cld-pion-e
(a) With $m_1 = m_e$ and $m_2 = 0$, $p^* c = (139.570^2 - 0.511^2)/(2 \times 139.570) = 19479.524/279.140 = \qty{69.784}{MeV}$. By @eq:cld-e1, $E_e = (19479.785 + 0.261)/279.140 = \qty{69.786}{MeV}$.

(b) $\gamma = E_e/m_e c^2 = 69.786/0.511 = 136.6$. Then $\beta = \sqrt{1 - 1/\gamma^2}$, and $1 - \beta \approx 1/2\gamma^2 = 2.7 \times 10^{-5}$.

(c) The muon gets $p^* c = \qty{29.792}{MeV}$, so the positron has $69.784/29.792 = 2.34$ times as much. The muon takes \qty{105.66}{MeV} of the \qty{139.57}{MeV} as rest energy, and the positron only \qty{0.51}{MeV}. Nearly all the rest energy of the pion is left for motion.
:::

::: answer exr:cld-flight-range
(a) $E^* = \qty{1548.45}{MeV}$ and $p^* c = \qty{1544.84}{MeV}$. (b) From \qty{142.5}{MeV} to \qty{20.096}{GeV}. (c) \qty{20.238}{GeV}, the energy of the J/ψ.
:::

::: solution exr:cld-flight-range
(a) By @eq:cld-e1 with equal masses, each muon has $E^* = Mc^2/2 = \qty{1548.45}{MeV}$, and $p^* c = \sqrt{1548.45^2 - 105.658^2} = \qty{1544.84}{MeV}$.

(b) The J/ψ has $E = \sqrt{20000^2 + 3096.9^2} = \qty{20238.3}{MeV}$, so $\gamma = 6.5350$ and $\gamma\beta = pc/Mc^2 = 6.4581$. By @eq:cld-flight the energy runs from $\gamma E^* - \gamma\beta\,p^* c = 10119.17 - 9976.69 = \qty{142.5}{MeV}$ to $10119.17 + 9976.69 = \qty{20095.9}{MeV}$.

(c) The two muons of one decay fly in opposite directions in the rest frame, so their terms in $\cos\theta^*$ cancel. The sum is $2\gamma E^* = \gamma Mc^2 = \qty{20238.3}{MeV}$, the energy of the J/ψ.
:::

::: answer exr:cld-ellipse-focus
(a) The distance from the centre to a focus is $\gamma\beta p^*$, the shift of the centre. (b) The origin is inside if $\gamma\beta E^*/c < \gamma p^*$. (c) If $\beta > p^* c/E^*$, every product flies forward within a cone, and each direction in the cone gets two momenta.
:::

::: hint exr:cld-ellipse-focus
An ellipse with semi-axes $a > b$ has its foci on the long axis, at the distance $\sqrt{a^2 - b^2}$ from the centre. A point on the long axis lies inside the ellipse if its distance from the centre is less than $a$.
:::

::: solution exr:cld-ellipse-focus
(a) The ellipse of @eq:cld-ellipse has the semi-axes $a = \gamma p^*$ along $x$ and $b = p^*$ along $y$. Its foci lie at the distance $\sqrt{a^2 - b^2} = p^* \sqrt{\gamma^2 - 1} = \gamma\beta p^*$ from the centre, since $\gamma^2 - 1 = \gamma^2\beta^2$. The centre sits at $p_x = \gamma\beta E^*/c$. For photons, $E^*/c = p^*$, so the centre sits at $\gamma\beta p^*$, and the origin is the focus behind it.

(b) The origin lies on the long axis, at the distance $\gamma\beta E^*/c$ from the centre. It is inside the ellipse if this is less than $a = \gamma p^*$, that is, if $\beta E^* < p^* c$, or $\beta < p^* c/E^*$. Otherwise it is outside. The ratio $p^* c/E^*$ is the speed of the product in the rest frame, in units of $c$.

(c) If the origin is inside, the ellipse surrounds it, and products fly in every direction in the laboratory. If it is outside, the lines from the origin that touch the ellipse bound a cone around the $x$ axis. Every product flies forward within that cone. A line from the origin inside the cone crosses the ellipse twice, so each direction in the cone carries products of two energies. When the parent moves faster than its products move in its own rest frame, it drags them all forward.
:::

::: answer exr:cld-pion-threshold
(a) $K_\mathrm{th} = \qty{279.66}{MeV}$. (b) \qty{67.49}{MeV} for each beam.
:::

::: solution exr:cld-pion-threshold
(a) $\sum m_f c^2 = 2 \times 938.272 + 134.977 = \qty{2011.521}{MeV}$. By @eq:cld-threshold, $K_\mathrm{th} = (2011.521^2 - 1876.544^2)/(2 \times 938.272) = 524799.3/1876.544 = \qty{279.66}{MeV}$.

(b) In the collider the products may rest, so the total energy needs only to reach \qty{2011.521}{MeV}. Each beam has \qty{1005.761}{MeV}, which is a kinetic energy of $m_\pi c^2/2 = \qty{67.49}{MeV}$.
:::

::: answer exr:cld-photoproduction
(a) $E_\gamma = \qty{144.69}{MeV}$. (c) The products must carry the momentum of the photon.
:::

::: solution exr:cld-photoproduction
(a) With $m_a = 0$, $K = E_\gamma$, and @eq:cld-threshold gives $E_\gamma = ((m_\mathrm{p} + m_\pi)^2 - m_\mathrm{p}^2)c^2/2m_\mathrm{p} = (1073.249^2 - 938.272^2)/1876.544 = \qty{144.69}{MeV}$.

(b) Expand the square: $(m_\mathrm{p} + m_\pi)^2 - m_\mathrm{p}^2 = 2m_\mathrm{p} m_\pi + m_\pi^2$. Divide by $2m_\mathrm{p}$: $E_\gamma = m_\pi c^2\,(1 + m_\pi/2m_\mathrm{p}) = 134.977 \times 1.071928 = \qty{144.69}{MeV}$.

(c) The photon brings the momentum $E_\gamma/c$, which the products must carry away. So they move and take kinetic energy. The heavier the target, the less this costs.
:::

::: answer exr:cld-tevatron
(a) $E_\mathrm{cm} = \qty{1.96}{TeV}$. (b) $E_a = \qty{2.05e6}{GeV}$.
:::

::: solution exr:cld-tevatron
(a) By @eq:cld-ecm, $E_\mathrm{cm} = 2 \times 0.98 = \qty{1.96}{TeV}$.

(b) Solve the second form of @eq:cld-ecm for $E_a$: $E_a = (E_\mathrm{cm}^2 - 2m_\mathrm{p}^2 c^4)/2m_\mathrm{p} c^2 = (1960^2 - 1.76)/1.876544 = \qty{2.05e6}{GeV}$, two thousand times the energy of each beam.
:::

::: answer exr:cld-gzk
(a) About $\qty{1.1e20}{eV}$. (b) Protons above this energy lose energy to pions on their way.
:::

::: hint exr:cld-gzk
Write the invariant mass of the proton and the photon with @eq:cld-invariant-mass. Head-on, the momenta point in opposite directions. The proton moves so fast that $p_\mathrm{p} c \approx E_\mathrm{p}$.
:::

::: solution exr:cld-gzk
(a) Let the proton have the energy $E_\mathrm{p}$ and the photon $E_\gamma$, head-on. Then $(Mc^2)^2 = (E_\mathrm{p} + E_\gamma)^2 - (p_\mathrm{p} c - E_\gamma)^2 = (m_\mathrm{p} c^2)^2 + 2E_\gamma (E_\mathrm{p} + p_\mathrm{p} c)$. With $p_\mathrm{p} c \approx E_\mathrm{p}$ the last term is $4E_\mathrm{p} E_\gamma$. The reaction needs $M \ge m_\mathrm{p} + m_\pi$, so

$$
E_\mathrm{p} \ge \frac{(2 m_\mathrm{p} m_\pi + m_\pi^2)\,c^4}{4E_\gamma} = \frac{2 \times 938.272 \times 134.977 + 134.977^2}{4 \times 6.3 \times 10^{-10}}\ \mathrm{MeV} = \qty{1.08e14}{MeV} ,
$$

which is $1.1 \times 10^{20}$ eV. Photons of other energies and other angles move the threshold, so this is an estimate.

(b) A proton above this energy makes pions on the background photons and loses part of its energy each time. Protons of such energy cannot come from far away with their energy intact. Greisen, Zatsepin and Kuzmin predicted this limit in 1966.
:::
