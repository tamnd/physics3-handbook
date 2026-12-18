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

## Problems

::: answer exr:earth-moon-force
(a) \qty{1.99e20}{N}. (b) Moon \qty{2.70e-3}{m/s^2}, Earth \qty{3.33e-5}{m/s^2}. (c) Neither: the two forces are equal.
:::

::: solution exr:earth-moon-force
(a) $F = GM_\oplus m/r^2 = \qty{1.99e20}{N}$, with the masses and the distance of the problem.

(b) The Moon has $a = F/m = \qty{2.70e-3}{m/s^2}$, the value of the Moon test. The Earth has $a = F/M_\oplus = \qty{3.33e-5}{m/s^2}$, 81 times smaller.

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
