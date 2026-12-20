---
title: Solutions
---

## Check yourself

::: answer chk:gravitation-ready
1. $a = 4\pi^2 r/T^2 = 4\pi^2 \times 2.0/4.0^2\ \mathrm{m/s^2} = \qty{4.9}{m/s^2}$ (4.93), toward the centre.
2. $U(x) = \tfrac12 kx^2$, plus any constant. Check: $-\mathrm{d}U/\mathrm{d}x = -kx$.
3. The band has the radius $R\sin\theta$ and the width $R\,\mathrm{d}\theta$, so its area is $2\pi R^2\sin\theta\,\mathrm{d}\theta$.
4. $T = 2\pi\sqrt{L/g} = 2\pi\sqrt{1.00/9.8}\ \mathrm{s} = \qty{2.01}{s}$.
:::

::: answer chk:moon-test
1. The distance is twice as large, so the acceleration is $1/2^2 = 1/4$ of $g$, about \qty{2.5}{m/s^2}.
2. The Moon goes once around the Earth, relative to the stars, in 27.3 days. In that time the Earth and the Moon move on around the Sun. So the Moon needs about two more days to come back to the same place relative to the Sun, that is to the next full Moon. The acceleration depends on the turn relative to the stars.
3. In the same minute the Moon moves about \qty{61}{km} sideways. The straight line along its velocity goes away from the Earth, and the fall of \qty{4.9}{m} only brings the Moon back to its circle. The Moon falls all the time, and it misses the Earth all the time.
4. A slope of $-3$ means $\log a = -3\log r + c$, so $a \propto 1/r^3$.
:::

::: answer chk:law-of-gravitation
1. It does not change. The product of the masses grows by 4, and the square of the distance grows by 4.
2. With the same force, about \qty{1.0}{N}, by the third law. The acceleration of the Earth is $\qty{1.0}{N}/\qty{5.97e24}{kg} = \qty{1.7e-25}{m/s^2}$, far too small to see.
3. $1\ \mathrm{N/kg} = 1\ \mathrm{kg\,m\,s^{-2}}/\mathrm{kg} = 1\ \mathrm{m/s^2}$.
4. Closer to the Moon. The Moon has the smaller mass, so its field equals the field of the Earth only where the Moon is much closer than the Earth. With the mass ratio 81.3, the distances are in the ratio $\sqrt{81.3} = 9.0$.
:::

::: answer chk:shell-theorem
1. Zero. Inside a uniform shell the field is zero at every point.
2. At $R/2$ the field is $g_\text{s}/2$, by @eq:field-uniform-ball. At $2R$ it is $g_\text{s}/4$, by the inverse square law.
3. The same. The period is $T = 2\pi\sqrt{R/g_\text{s}}$, and for a uniform ball $g_\text{s} = \tfrac43\pi G\rho R$. So $T = 2\pi/\sqrt{\tfrac43\pi G\rho}$, which depends only on the density.
4. Most of the mass of the Earth is in its dense core. As you go down through the mantle, the mass $m(r)$ inside your radius falls only a little, while $r^2$ falls faster, so $Gm(r)/r^2$ grows. In a uniform ball $m(r)$ falls as $r^3$, faster than $r^2$.
:::

::: answer chk:gravitational-potential-energy
1. With the escape speed, \qty{11.2}{km/s}. The energy is zero far away, so at the surface $\tfrac12 v^2 = GM_\oplus/R_\oplus$, which is @eq:escape-speed.
2. No. The kinetic energy $\tfrac12 mv^2$ is never negative. Only $U$ is negative, because its zero is at infinity, and the total energy of a bound satellite is negative too.
3. $g_r = -\mathrm{d}\Phi/\mathrm{d}r = -\frac{GM}{2R^3}\cdot 2r = -GMr/R^3$. The minus sign says that the field points toward the centre, and its size is $GMr/R^3$.
4. Twice as large. $M = \tfrac43\pi R^3\rho$, so $v_\text{esc} = \sqrt{2GM/R} = R\sqrt{\tfrac83\pi G\rho}$, which grows as $R$ when $\rho$ is fixed.
:::

::: answer chk:g-on-the-earth
1. It falls by $100 \times \qty{3.086e-6}{m/s^2} = \qty{3.1e-4}{m/s^2}$, about 0.003 percent.
2. A body at rest on the ground at the equator moves on a circle of radius $R$ about the axis, and part of the pull of gravity must give it its centripetal acceleration. At a pole the body is on the axis, and it does not move on a circle.
3. The reading at the pole is larger, by $0.052/9.780$, about 0.5 percent.
4. Negative. The cave holds less mass than the rock that would fill it, so its extra mass $\Delta M$ is negative.
:::

::: answer chk:cavendish
1. By @eq:torsion-period the period of the second balance is half as long. By $\kappa\theta = GMmL/r^2$ its deflection is a quarter as large.
2. Both the torque of gravity and the moment of inertia of the rod are proportional to $m$. The torque gives the angle, and the moment of inertia gives the torsion constant from the period, so $m$ cancels.
3. The Earth must be denser inside than at its surface. Its mass is concentrated toward the centre, in the dense core of @fig:field-inside-earth.
4. Only $M_\oplus$. The measured $g$ and the value of $GM_\oplus$ do not depend on our value of $G$. The mass $M_\oplus = GM_\oplus/G$ would be 1 percent smaller.
:::

## Problems

::: answer exr:earth-moon-force
(a) \qty{1.99e20}{N}. (b) Moon \qty{2.70e-3}{m/s^2}, Earth \qty{3.33e-5}{m/s^2}. (c) Neither: the two forces are equal.
:::

::: solution exr:earth-moon-force
(a) $F = GM_\oplus m/r^2 = \qty{1.99e20}{N}$, with the masses and the distance of the problem.

(b) The Moon has $a = F/m = \qty{2.70e-3}{m/s^2}$, close to the value of the Moon test. The Earth has $a = F/M_\oplus = \qty{3.33e-5}{m/s^2}$, 81 times smaller.

(c) By the third law the force of the Earth on the Moon and the force of the Moon on the Earth have the same size. The Moon moves more because its mass is smaller.
:::

::: answer exr:g-on-mars
(a) \qty{3.73}{m/s^2}. (b) About \qty{53}{kg}.
:::

::: solution exr:g-on-mars
(a) $g = GM/R^2 = \qty{3.73}{m/s^2}$, with $M = \qty{6.42e23}{kg}$ and $R = \qty{3.39e6}{m}$. That is 0.38 of the field at the surface of the Earth.

(b) The force is the same, so $m_\text{Mars}\,g_\text{Mars} = m_\text{Earth}\,g_\text{Earth}$, and $m_\text{Mars} = 20 \times 9.8/3.73\ \mathrm{kg} = \qty{53}{kg}$. When the person lifts the bag fast, the bag has the same inertia as on the Earth: its mass resists a change of velocity on Mars as much as on the Earth.
:::

::: answer exr:two-people
About $3 \times 10^{-7}\ \mathrm{N}$, less than one thousand millionth of the weight of a person.
:::

::: solution exr:two-people
Take $m = \qty{70}{kg}$ for each person and $r = \qty{1}{m}$ between their centres. Then $F = Gm^2/r^2 \approx 3 \times 10^{-7}\ \mathrm{N}$. The weight of a person is about \qty{700}{N}, so the ratio is about $5 \times 10^{-10}$.

A person is not a ball, and \qty{1}{m} is not much larger than a person. But the shape changes the force by a factor of order 1 only, and the answer is good to within a factor of 3, which is all an estimate needs.
:::

::: answer exr:phobos-moon-test
(a) \qty{0.488}{m/s^2}. (b) \qty{0.488}{m/s^2}. (c) By less than 0.1 percent.
:::

::: solution exr:phobos-moon-test
(a) $T = 7.65 \times 3600\ \mathrm{s} = \qty{2.754e4}{s}$, and $a = 4\pi^2 r/T^2 = 4\pi^2 \times 9.376 \times 10^{6}/(2.754 \times 10^{4})^2\ \mathrm{m/s^2} = \qty{0.488}{m/s^2}$.

(b) $a = g_\text{s}(R/r)^2 = 3.73 \times (3390/9376)^2\ \mathrm{m/s^2} = \qty{0.488}{m/s^2}$.

(c) The two values are $0.4880$ and $0.4876$, which differ by 0.09 percent. Phobos is 2.77 Mars radii from the centre, so its test is closer to the surface than the Moon test. The mass of Phobos is tiny, so the correction of Chapter 12 for the motion of Mars does not matter.
:::

::: answer exr:earth-sun-zero
(a) \qty{2.59e8}{m} from the Earth. (b) About two thirds of the distance of the Moon. (c) The Earth and the Moon fall together around the Sun.
:::

::: solution exr:earth-sun-zero
(a) As in @ex:zero-field, $x = d/(1 + \sqrt{M_\odot/M_\oplus})$, with $d = \const[3]{au}$ and $\sqrt{332\,946} = 577.0$. So $x = \qty{2.59e8}{m}$ from the centre of the Earth.

(b) $2.59/3.84 = 0.67$, about two thirds of the distance of the Moon. So at the Moon the Sun pulls harder than the Earth, about 2.2 times harder.

(c) The Sun pulls the Earth and the Moon with almost the same acceleration, so the two bodies fall around the Sun together. The motion of the Moon relative to the Earth depends only on the difference between the pulls of the Sun on the Moon and on the Earth, and that difference is small. Chapter 13 calls it the tidal acceleration.
:::

::: answer exr:ring-axis
(a) See the solution. (b) $g(0) = 0$; $g \to GM/z^2$. (c) $z = a/\sqrt2$, where $g = 0.385\,GM/a^2$. (d) See the solution.
:::

::: solution exr:ring-axis
(a) Each small piece $\mathrm{d}m$ of the ring is at the distance $s = \sqrt{a^2 + z^2}$ from the point. Its field has the size $G\,\mathrm{d}m/s^2$ and points to the piece. By symmetry the parts across the axis cancel around the ring. The part along the axis is the size times $z/s$. All pieces give the same part, so the sum is $GMz/s^3 = GMz/(a^2 + z^2)^{3/2}$, toward the centre of the ring.

(b) At $z = 0$ the numerator is zero. For $z \gg a$, $(a^2 + z^2)^{3/2} \approx z^3$, so $g \approx GM/z^2$: far away the ring pulls like a point.

(c) Set $\mathrm{d}g/\mathrm{d}z = 0$: $(a^2 + z^2)^{3/2} - 3z^2(a^2 + z^2)^{1/2} = 0$, so $a^2 + z^2 = 3z^2$ and $z = a/\sqrt2$. There $g = GM(a/\sqrt2)/(\tfrac32 a^2)^{3/2} = (2/3^{3/2})\,GM/a^2 = 0.385\,GM/a^2$.

(d) The ring at the angle $\theta$ in @fig:shell-ring-slicing has its centre on the line OP at the distance $R\cos\theta$ from O, so P is on its axis at $z = r - R\cos\theta$. The radius of the ring is $a = R\sin\theta$, and $a^2 + z^2 = s^2$ by @eq:shell-cosine. So the formula gives $G\,\mathrm{d}M\,(r - R\cos\theta)/s^3$, which is the pull of one ring in @der:shell-theorem.
:::

::: answer exr:tunnel-chord-speed
(a) About \qty{11000}{km} (11 035 km). (b) 42 minutes. (c) \qty{6.85}{km/s}, at the middle of the tunnel.
:::

::: solution exr:tunnel-chord-speed
(a) The half length is $\sqrt{R_\oplus^2 - (R_\oplus/2)^2} = 0.866 R_\oplus = \qty{5517}{km}$, so the tunnel is about \qty{11000}{km} long.

(b) Along any straight tunnel the force is $-mg_\text{s}x/R_\oplus$, so the period is the same as for the tunnel through the centre, $T = 2\pi\sqrt{R_\oplus/g_\text{s}} = 84.3$ minutes, and the trip takes half of it, 42 minutes.

(c) The motion is $x = L\cos(\omega t)$ with the half length $L = 0.866 R_\oplus$ and $\omega = \sqrt{g_\text{s}/R_\oplus}$. The speed is largest at the middle, $x = 0$: $v = \omega L = 0.866\sqrt{g_\text{s}R_\oplus} = 0.866 \times \qty{7.91}{km/s} = \qty{6.85}{km/s}$.
:::

::: answer exr:density-linear
(a) $m(r) = 4\pi\rho_0(r^3/3 - r^4/4R)$, $M = \pi\rho_0R^3/3$. (b) $g(r) = 4\pi G\rho_0(r/3 - r^2/4R)$. (c) At $r = 2R/3$, where $g$ is $4/3$ of the field at the surface.
:::

::: hint exr:density-linear
Add thin shells of radius $r'$ and thickness $\mathrm{d}r'$ to get $m(r)$, then use @eq:field-inside-ball. For (c), set $\mathrm{d}g/\mathrm{d}r = 0$.
:::

::: solution exr:density-linear
(a) Add shells of area $4\pi r'^2$ and thickness $\mathrm{d}r'$:
$$ m(r) = \int_0^r 4\pi r'^2 \rho_0\left(1 - \frac{r'}{R}\right)\mathrm{d}r' = 4\pi\rho_0\left(\frac{r^3}{3} - \frac{r^4}{4R}\right) . $$
At $r = R$, $M = 4\pi\rho_0R^3(1/3 - 1/4) = \pi\rho_0R^3/3$.

(b) By @eq:field-inside-ball, $g(r) = Gm(r)/r^2 = 4\pi G\rho_0(r/3 - r^2/4R)$.

(c) $\mathrm{d}g/\mathrm{d}r = 4\pi G\rho_0(1/3 - r/2R) = 0$ at $r = 2R/3$. There $g = 4\pi G\rho_0 R(2/9 - 1/9) = 4\pi G\rho_0R/9$. At the surface $g_\text{s} = 4\pi G\rho_0R(1/3 - 1/4) = 4\pi G\rho_0R/12$. The ratio is $12/9 = 4/3$.

(d) As in PREM, the field grows as you go down from the surface and has its peak inside. In PREM the peak is sharper and deeper, at $0.55R_\oplus$ and 1.09 times the surface value, because the density jumps at the core.
:::

::: answer exr:water-tunnel
(a) See the hint. (b) $p(0) = \rho_\text{w} g_\text{s} h^2/2R_\oplus$. (c) About $3 \times 10^{10}\ \mathrm{Pa}$.
:::

::: hint exr:water-tunnel
(a) Along the tunnel the field points to the centre from both sides. (b) In a fluid at rest the pressure changes along the tunnel as $\mathrm{d}p/\mathrm{d}x = \rho_\text{w} g_x$, where $g_x = -g_\text{s}x/R_\oplus$ is the part of the field along the tunnel and $\rho_\text{w}$ is the density of water. Integrate from the surface $x = h$, where $p = 0$, to the centre. You should find $p(0) = \rho_\text{w} g_\text{s} h^2/2R_\oplus$. (c) About $3 \times 10^{10}\ \mathrm{Pa}$, if the water does not compress. Is that a good assumption?
:::

::: answer exr:asteroid-escape
(a) \qty{5.3}{m/s}. (b) \qty{3.1}{m/s}. (c) No.
:::

::: solution exr:asteroid-escape
(a) The mass is $M = \tfrac43\pi R^3\rho = \qty{1.05e15}{kg}$ with $R = \qty{5.0e3}{m}$ and $\rho = \qty{2000}{kg/m^3}$. Then $v_\text{esc} = \sqrt{2GM/R} = \qty{5.3}{m/s}$.

(b) A jump to the height $h = \qty{0.5}{m}$ needs $v = \sqrt{2gh} = \qty{3.1}{m/s}$.

(c) Your legs give you about the same speed on the asteroid, \qty{3.1}{m/s}, which is less than the escape speed. By the energy, you would go up to the height $Rv^2/(v_\text{esc}^2 - v^2)$, about \qty{2.7}{km}, and come back after a long time. A body twice as small, with the same density, would let you jump off.
:::

::: answer exr:mgh-first-term
(b) The second term is $h_0^2/R$. (c) Up to about \qty{1.12}{km/s}, a tenth of the escape speed.
:::

::: solution exr:mgh-first-term
(a) The energy @eq:energy-gravity is constant. The ball starts at $r = R$ with the speed $v_0$ and stops at $r = R + h$. So $\tfrac12 v_0^2 = GM/R - GM/(R + h) = g_\text{s}R\,h/(R + h)$, with $g_\text{s} = GM/R^2$. Divide by $g_\text{s}$: $h_0 = Rh/(R + h)$. Then $h(R - h_0) = h_0R$, and $h = h_0/(1 - h_0/R)$. This holds for $h_0 < R$, that is for $v_0$ below the escape speed $\sqrt{2g_\text{s}R}$.

(b) For $h_0 < R$, $1/(1 - h_0/R) = 1 + h_0/R + h_0^2/R^2 + \cdots$. So $h = h_0 + h_0^2/R + \cdots$. The first term is the height from $mg_\text{s}h$. The second is the correction. It is positive, because the field above the ground is weaker than $g_\text{s}$.

(c) The relative error of $h_0$ is $(h - h_0)/h = h_0/R$. It is 1 percent at $h_0 = 0.01R_\oplus = \qty{63.7}{km}$, so $v_0 = \sqrt{2g_\text{s}h_0} = \qty{1.12}{km/s}$. Then $v_0^2 = 0.01 \times 2g_\text{s}R_\oplus$, so $v_0$ is a tenth of the escape speed, \qty{11.2}{km/s}.
:::

::: answer exr:potential-inside-ball
(b) $v = \sqrt{3GM/R} = \sqrt{3/2}\,v_\text{esc}$, about \qty{13.7}{km/s} for the Earth.
:::

::: hint exr:potential-inside-ball
(a) Inside the ball $\mathrm{d}\Phi/\mathrm{d}r = +GMr/R^3$, by @eq:field-from-potential and @eq:field-uniform-ball. Integrate from $r$ to $R$, and use $\Phi(R) = -GM/R$ so that the potential is continuous at the surface. (b) The ball must reach infinity with $E \ge 0$, so $\tfrac12 v^2 \ge -\Phi(0)$. You should find $\Phi(0) = -\tfrac32 GM/R$, and a speed $\sqrt{3/2} = 1.22$ times the escape speed from the surface.
:::

::: answer exr:plane-weight
(a) About \qty{2.2}{N}. (b) About \qty{0.22}{kg}. (c) Yes in principle, but the motion of the plane in the air moves the reading far more.
:::

::: solution exr:plane-weight
(a) By @eq:g-height-linear the field at $h = \qty{1.0e4}{m}$ is smaller by the fraction $2h/R_\oplus = 0.00314$. The weight on the ground is $mg = \qty{70}{kg} \times \const{g} = \qty{687}{N}$, so the weight in the plane is smaller by $0.00314 \times 687\ \mathrm{N} = \qty{2.2}{N}$.

(b) The scale shows the force divided by the standard $g$, so the reading falls by $0.00314 \times 70\ \mathrm{kg} = \qty{0.22}{kg}$.

(c) The change is twice the step of the scale. So a scale on the floor of a plane in calm air could show it. In real flight each small bump of the air changes the reading by more. When the plane accelerates up or down, the scale measures the force of the floor, not the weight (Chapter 4, apparent weight). Even in level flight the path of the plane curves with the surface of the Earth. At \qty{250}{m/s} its centripetal acceleration $v^2/(R_\oplus + h)$ is \qty{0.0098}{m/s^2}, and that lowers the reading by another \qty{0.07}{kg}.
:::

::: answer exr:pendulum-clock
(a) Hanoi \qty{9.787}{m/s^2}, Oslo \qty{9.819}{m/s^2}. (b) It gains about \qty{142}{s} each day. (c) Longer by 0.33 percent.
:::

::: solution exr:pendulum-clock
(a) At $21.0^\circ$, $\sin^2\lambda = 0.1284$ and $\sin^2 2\lambda = 0.448$, so $g = \qty{9.787}{m/s^2}$. At $59.9^\circ$, $\sin^2\lambda = 0.7485$ and $\sin^2 2\lambda = 0.753$, so $g = \qty{9.819}{m/s^2}$.

(b) $g$ is larger in Oslo by the fraction $0.0321/9.787 = 0.00328$. The period of a pendulum is $T = 2\pi\sqrt{L/g}$, so it is shorter by half that fraction, 0.00164. The clock counts swings, so it runs fast. In one day it gains $0.00164 \times \qty{86400}{s}$, about \qty{142}{s}.

(c) The period stays the same if $L/g$ stays the same, so the pendulum must be longer by the same fraction as $g$, 0.33 percent. For a pendulum near \qty{1}{m} long that is about \qty{3}{mm}.
:::

::: answer exr:mountain-plumb
About 16 seconds of arc.
:::

::: solution exr:mountain-plumb
The mass of the ball is $M = \tfrac43\pi R^3\rho$, about $\tfrac43\pi\times 10^9 \times 2700\ \mathrm{kg} \approx 1.1 \times 10^{13}\ \mathrm{kg}$. At the distance \qty{1}{km} its field is $GM/d^2 \approx 7.5 \times 10^{-4}\ \mathrm{m/s^2}$, horizontal. The plumb line hangs along the sum of this field and $g$, so it turns by the angle $\qty{7.5e-4}{m/s^2}/\const{g} \approx \qty{7.7e-5}{rad}$, about 16 seconds of arc. The model of a ball is rough: a real hill is wide and low, and most of its mass is farther away, so the true angle is smaller. The ratio of the pull of the hill to the pull of the Earth gives the ratio of the density of the hill to the mean density of the Earth. So such a measurement weighs the Earth, as the balance of Cavendish does.
:::

::: answer exr:cavendish-wires
(a) First six: 5.31, $u = 0.12$. Last 23: 5.48, $u = 0.040$. (b) No: the difference 0.171 is 1.4 times its uncertainty 0.126.
:::

::: solution exr:cavendish-wires
(a) The first six values have the mean 5.312 and the standard deviation 0.293, so $u_1 = 0.293/\sqrt6 = 0.12$. The last 23 have the mean 5.483 and the standard deviation 0.190, so $u_2 = 0.190/\sqrt{23} = 0.040$.

(b) The difference is $5.483 - 5.312 = 0.171$, with the uncertainty $\sqrt{u_1^2 + u_2^2} = 0.126$. It is 1.4 times its uncertainty, less than twice. The data do not show that the first wire gave different values.

(c) All 29: nothing in the data shows that the first six are wrong, and more values give a smaller $u$; the mean is 5.448(41). The last 23: the apparatus changed, and an unknown error of the first wire could be in the first six; the mean is 5.483(40). Both are defensible if you state the choice before you look at the result. The value of today, 5.513, lies within one uncertainty of the mean of the last 23 and 1.6 uncertainties from the mean of all 29.
:::

::: answer exr:lab-g-result
(a) $g = \qty{9.786(10)}{m/s^2}$. (b) The normal gravity is \qty{9.787}{m/s^2}; the two agree within 0.1 of the uncertainty. (c) It lowers $g$ by at most 0.1 percent, about one uncertainty.
:::

::: solution exr:lab-g-result
(a) By @eq:phone-pendulum-line the slope is $b = 4\pi^2/g$, so $g = 4\pi^2/b = \qty{9.786}{m/s^2}$. The relative uncertainty of $g$ is that of $b$, $0.004/4.034 = 0.10$ percent, so $u = \qty{0.010}{m/s^2}$.

(b) At $21.0^\circ$, @eq:normal-gravity gives \qty{9.7870}{m/s^2} at sea level. The height of \qty{15}{m} takes off $15 \times \qty{3.086e-6}{m/s^2} = \qty{0.00005}{m/s^2}$, so the normal gravity is \qty{9.787}{m/s^2}. The difference is less than \qty{0.001}{m/s^2}, less than a tenth of $u$. The lab agrees with the formula.

(c) At the amplitude $\theta_0 = 5^\circ = 0.087$ rad the period is longer by $\theta_0^2/16 = 0.05$ percent, and $T^2$ by 0.1 percent. So the $g$ of the lab is too small by at most 0.1 percent, \qty{0.009}{m/s^2}. The amplitude falls during the 20 swings, so the true effect is smaller. It is close to the uncertainty of (a), so a careful reader would start the swings at a smaller amplitude or correct for it.
:::
