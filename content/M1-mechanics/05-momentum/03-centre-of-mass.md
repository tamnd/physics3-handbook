---
title: The centre of mass
---

Throw a hammer so that it spins. Each part of it moves on a complicated curve, but one point, near the heavy head, moves on a smooth parabola, as a thrown stone does. The point that ignores the spin is the centre of mass. In this section we define it, compute it for a few bodies, and prove that it moves as a single particle under the external forces.

## The definition

::: definition def:centre-of-mass (Centre of mass)
A system of particles has masses $m_i$ at positions $\mathbf{r}_i$, and its total mass is $M = \sum_i m_i$. Its **centre of mass** is the point with position
$$ \mathbf{R}_\mathrm{cm} = \frac{1}{M} \sum_i m_i \mathbf{r}_i. $$ {#eq:centre-of-mass}
For a body whose mass is spread out, the sum becomes an integral over the body, $\mathbf{R}_\mathrm{cm} = \frac{1}{M}\int \mathbf{r}\,\mathrm{d}m$.
:::

::: lean def:centre-of-mass
Lean defines the centre of mass of a finite number of particles as $\frac{1}{M}\sum_i m_i\mathbf{r}_i$, as in @eq:centre-of-mass. The integral for a body whose mass is spread out is not in Lean.
:::

The centre of mass is a [weighted average]{.idx} of the positions, with the masses as weights. A heavy particle counts for more than a light one. Each component is an average of its own: $X = \sum_i m_i x_i / M$, and the same for $Y$ and $Z$. For two particles on the $x$ axis,
$$ X = \frac{m_1 x_1 + m_2 x_2}{m_1 + m_2}. $$
The point $X$ lies between $x_1$ and $x_2$. Its distances from the two particles are in the inverse ratio of the masses, $(X - x_1)/(x_2 - X) = m_2/m_1$, so it lies nearer the heavier one. In @fig:cm-two-masses, $m_2 = 3m_1$, and $X$ is three quarters of the way from $x_1$ to $x_2$.

::: figure fig:cm-two-masses {fig=m1-05-cm-two-masses width=1}
(a) Two bodies with $m_2 = 3m_1$: the centre of mass divides the segment in the ratio $3 : 1$, nearer the heavier body. (b) The Earth to scale, with the centre of mass of the Earth and the Moon. It lies inside the Earth, $\qty{4671}{km}$ from the centre.
:::

::: example ex:earth-moon-cm (The Earth and the Moon)
The mean distance from the centre of the Earth to the centre of the Moon is $d = \qty{384400}{km}$ [@williams2024]. The ratio of the mass of the Moon to the mass of the Earth is $m_M/M_E = 0.0123000371$ [@pitjeva2009]. Put the Earth at $x = 0$ and the Moon at $x = d$. Then
$$ X = \frac{m_M d}{M_E + m_M} = \frac{(m_M/M_E)\,d}{1 + m_M/M_E}. $$
With the numbers, $X = 0.0123 \times \qty{384400}{km}/1.0123 = \qty{4671}{km}$. The radius of the Earth is about $\qty{6400}{km}$, so the centre of mass of the pair lies inside the Earth, about $\qty{1700}{km}$ below the surface. The Earth and the Moon both turn about this point once a month, and the Earth wobbles about it on a small circle. The distance $d$ changes by about 5 percent either way in a month, so $X$ moves between about $\qty{4400}{km}$ and $\qty{4900}{km}$.
:::

## Bodies with mass spread out

A rod, a plate or a solid is not a list of particles, but we can make one. We cut the body into small pieces of mass $\mathrm{d}m$ and add their positions with an integral. A rod along the $x$ axis has a [mass per unit length]{.idx} $\lambda(x)$, so a piece of length $\mathrm{d}x$ has the mass $\mathrm{d}m = \lambda\,\mathrm{d}x$. A flat plate has a mass per unit area $\sigma$, and $\mathrm{d}m = \sigma\,\mathrm{d}A$.

::: example ex:rod-cm (A rod that grows heavier)
A rod of length $L$ has the mass per unit length $\lambda(x) = \lambda_0(1 + x/L)$, from $\lambda_0$ at one end to $2\lambda_0$ at the other, as in @fig:cm-rod-density. Its mass is
$$ M = \int_0^L \lambda_0\Bigl(1 + \frac{x}{L}\Bigr)\mathrm{d}x = \lambda_0\Bigl(L + \frac{L}{2}\Bigr) = \frac{3}{2}\lambda_0 L. $$
The integral of $x\,\mathrm{d}m$ is
$$ \int_0^L x\,\lambda_0\Bigl(1 + \frac{x}{L}\Bigr)\mathrm{d}x = \lambda_0\Bigl(\frac{L^2}{2} + \frac{L^2}{3}\Bigr) = \frac{5}{6}\lambda_0 L^2. $$
So $X = \frac{5}{6}\lambda_0 L^2 \big/ \frac{3}{2}\lambda_0 L = 5L/9 \approx 0.556L$. The centre of mass moves from the middle toward the heavy end, by $L/18$. For a check, put $\lambda$ constant: the same steps give $X = L/2$.
:::

::: figure fig:cm-rod-density {fig=m1-05-cm-rod-density width=1}
Top: the mass per unit length $\lambda$ of the rod grows from $\lambda_0$ to $2\lambda_0$. Bottom: the rod, darker where it is denser, with a small piece $\mathrm{d}x$. The centre of mass is at $X = 5L/9$, right of the middle.
:::

The pieces need not be small in every direction. It is enough that all the mass of a piece sits at one height. A flat triangle of uniform $\sigma$ shows how this helps. Put its base of length $b$ on the $x$ axis and its top at the height $h$, as in @fig:cm-triangle. Cut it into thin strips parallel to the base. The strip at height $y$ has the width $b(1 - y/h)$ and the thickness $\mathrm{d}y$, so all its mass is at the height $y$, and
$$ Y = \frac{\int_0^h y\,\sigma b(1 - y/h)\,\mathrm{d}y}{\int_0^h \sigma b(1 - y/h)\,\mathrm{d}y} = \frac{b h^2/6}{b h/2} = \frac{h}{3}. $$
The centre of mass lies at one third of the height. The same argument with any side as the base puts it at one third of each height. It is the point where the three [medians]{.idx key="median of a triangle"} meet, because each median cuts every strip parallel to its side at the middle of the strip.

::: figure fig:cm-triangle {fig=m1-05-cm-triangle width=1}
A triangle cut into strips parallel to its base. Each strip has its mass at one height, so one integral over $y$ gives $Y = h/3$. The dashed lines are the medians; they meet at the centre of mass.
:::

::: example ex:half-disc-cm (A half disc)
A [half disc]{.idx key="centre of mass!of a half disc"} of radius $R$ and uniform $\sigma$ lies above the $x$ axis. By symmetry $X = 0$. For $Y$ we use polar coordinates (math3:N2, Chapter 11): a small piece has the area $\mathrm{d}A = r\,\mathrm{d}r\,\mathrm{d}\theta$ and the height $y = r\sin\theta$, as in @fig:cm-half-disc. The mass is $M = \sigma\pi R^2/2$, and
$$ \int y\,\mathrm{d}m = \sigma\int_0^\pi\int_0^R r\sin\theta\; r\,\mathrm{d}r\,\mathrm{d}\theta = \sigma\,\frac{R^3}{3}\int_0^\pi \sin\theta\,\mathrm{d}\theta = \frac{2}{3}\sigma R^3. $$
So $Y = \frac{2}{3}\sigma R^3 \big/ \frac{1}{2}\sigma\pi R^2 = \frac{4R}{3\pi} \approx 0.424R$. The point is lower than $R/2$, because the half disc has more mass near its flat edge.
:::

::: figure fig:cm-half-disc {fig=m1-05-cm-half-disc width=1}
A half disc in polar coordinates. A piece of area $r\,\mathrm{d}r\,\mathrm{d}\theta$ at the distance $r$ and the angle $\theta$ has the height $r\sin\theta$. The centre of mass lies on the axis of symmetry at $4R/(3\pi)$.
:::

Symmetry saves work: a body with a plane, an axis or a centre of symmetry has its centre of mass on it. A body cut into parts has its centre of mass at the weighted average of the centres of mass of the parts, with the masses of the parts as weights. The centre of mass need not lie inside the body. For a ring it lies at the centre of the hole.

## The motion of the centre of mass

So far the centre of mass is only an average of positions. To see what it is good for, let the particles move, and differentiate @eq:centre-of-mass with respect to time. The masses are constant, so $M\dot{\mathbf{R}}_\mathrm{cm} = \sum_i m_i\mathbf{v}_i = \mathbf{p}_\text{tot}$. The velocity of the centre of mass is $\mathbf{v}_\mathrm{cm} = \dot{\mathbf{R}}_\mathrm{cm}$, and
$$ \mathbf{p}_\text{tot} = M\mathbf{v}_\mathrm{cm}. $$ {#eq:p-equals-mv}
The total momentum of a system is the momentum of one particle with the whole mass, at the centre of mass. One more derivative and @eq:system-momentum give the motion of that point.

::: derivation der:cm-motion (Motion of the centre of mass)
For a system of particles of fixed total mass $M$ whose internal forces obey the third law,
$$ M\ddot{\mathbf{R}}_\mathrm{cm} = \mathbf{F}_\text{ext}. $$ {#eq:cm-motion}
The centre of mass moves as a particle of mass $M$ under the sum of the external forces. If the system is isolated, the centre of mass moves at a constant velocity.
:::

::: proof
By @eq:p-equals-mv, $M\dot{\mathbf{R}}_\mathrm{cm} = \mathbf{p}_\text{tot}$. Differentiate once more: $M\ddot{\mathbf{R}}_\mathrm{cm} = \mathrm{d}\mathbf{p}_\text{tot}/\mathrm{d}t$. By @der:momentum-conservation, $\mathrm{d}\mathbf{p}_\text{tot}/\mathrm{d}t = \mathbf{F}_\text{ext}$. If $\mathbf{F}_\text{ext} = \mathbf{0}$, then $\ddot{\mathbf{R}}_\mathrm{cm} = \mathbf{0}$, and $\dot{\mathbf{R}}_\mathrm{cm}$ is constant.
:::

::: lean der:cm-motion
Lean checks the statement for a finite number of particles with the total mass $M > 0$. Each particle obeys the second law, and the internal forces obey the third law. Lean shows that $\mathbf{R}_\mathrm{cm}(t)$ is the position of a motion that obeys the second law with the mass $M$ and the force $\mathbf{F}_\text{ext}$, and that $\dot{\mathbf{R}}_\mathrm{cm}$ is constant when all the external forces are zero.
:::

The internal forces can be as large and as complicated as you like, and still they do not change the motion of the centre of mass. The person on the skateboard of @fig:skater-throws-ball cannot move the centre of mass of the person and the ball by a throw. Once a diver leaves the board, no twist or tuck changes the parabola of the diver's centre of mass. Only the external forces, here gravity and a little air drag, decide it.

A [high jumper]{.idx} uses this in a way that looks impossible. After take-off, the centre of mass follows a parabola that the jumper can no longer change. In the flop, the jumper arches the back over the bar, so that the head and the legs hang down on both sides. @fig:high-jumper-cm models the body as a uniform band bent into an arc of radius $\qty{0.5}{m}$ that turns through $170^\circ$. A uniform arc of radius $r$ and half angle $\alpha$ has its centre of mass on its axis at the distance $r\sin\alpha/\alpha$ from the centre of the arc (@exr:arc-cm asks for the proof). With $\alpha = 85^\circ$, the centre of mass lies $\qty{0.5}{m} - \qty{0.336}{m} = \qty{16.4}{cm}$ below the top of the arc. When the top of the arc passes $\qty{10}{cm}$ above the bar, the centre of mass is $\qty{6.4}{cm}$ below the bar, while each part of the body passes over the bar in turn. The jumper clears a bar higher than the top of the parabola.

::: figure fig:high-jumper-cm {fig=m1-05-high-jumper-cm width=1}
A model of a high jumper in a flop over a bar at $\qty{2.0}{m}$: the body as a band bent around the bar, seen from the side, with the bar end on. Every part of the body passes over the bar, but the centre of mass passes $\qty{6.4}{cm}$ below it, on the dashed parabola.
:::

::: example ex:shell-burst (A shell that bursts)
A [firework shell]{.idx} leaves the ground at $\qty{40}{m/s}$, $60^\circ$ above the horizontal. At the top of its path it bursts into two halves of equal mass. One half stops and falls straight down. Where does the other half land? Leave out the air.

<!-- phb:allow N001,N002 g has the value 9.81 m/s^2 of the book; the x of the landing point of the centre of mass is a new value of x, after the x of the top of the path -->
The components of the launch velocity are $v_x = \qty{20.0}{m/s}$ and $v_y = \qty{34.6}{m/s}$. The shell reaches the top at $t = v_y/g = \qty{3.53}{s}$, at $x = v_x t = \qty{70.6}{m}$ and the height $\qty{61.2}{m}$. Without the burst it would land at $R = 2v_x t = \qty{141}{m}$. The forces of the burst are internal, so by @der:cm-motion the centre of mass goes on along the same parabola and lands at $x = \qty{141}{m}$. Both halves start from the top with no vertical velocity, so they reach the ground at the same time as the centre of mass. The first half lands at $x = \qty{70.6}{m}$, and the centre of mass is midway between the halves, so the second half lands at $2(\qty{141.2}{m}) - \qty{70.6}{m} = \qty{212}{m}$. The momentum gives the same result: at the top the total momentum is $M v_x$, all of it in the second half, of mass $M/2$, which then moves at $2v_x = \qty{40}{m/s}$.
:::

@fig:shell-bursts shows the paths of the two halves and of their centre of mass.

::: figure fig:shell-bursts {fig=m1-05-shell-bursts interactive=shell-bursts width=1}
The shell of @ex:shell-burst. It bursts at the top into two equal halves. One falls straight down, the other flies on at twice the speed. The centre of mass, midway between them, goes on along the dashed parabola. On the site you set the time of the burst and the split of the mass.
:::

The result @der:cm-motion holds for any system of particles, and so for any body, in Newtonian mechanics. Its use needs care in two cases. If the system gains or loses mass, as a rocket does, $M$ is not constant, and the next section shows what to do. And a body can turn about its centre of mass, but the result says nothing about the turning. The chapters on rotation describe that motion.

::: check chk:centre-of-mass
1. A mass of $\qty{1.0}{kg}$ sits at $x = 0$ and a mass of $\qty{4.0}{kg}$ at $x = \qty{5.0}{m}$. Where is their centre of mass?
2. A thin wire is bent into a half circle of radius $R$. Is its centre of mass on the wire? Use @fig:high-jumper-cm and its formula to find it.
3. A cat falls from a branch and turns its body in the air to land on its feet. Can the turn change the path of the cat's centre of mass?
:::
