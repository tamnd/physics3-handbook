---
title: Exercises
---

## Cyclic coordinates

::: exercise exr:noe-bowl-circle {level=1 kind=computation}
A marble goes round the bowl of @ex:noe-bowl, of radius \qty{0.15}{m}, at one height. (a) Use the minimum of @eq:noe-bowl-ueff to show that at the angle $\theta$ its speed is $v^2 = gR\sin^2\theta/\cos\theta$. (b) Find the speed at half height. (c) Check (a) with the forces on the marble: the push of the bowl along the radius, and gravity.
:::

::: exercise exr:noe-wrong-sign {level=2 kind=derivation}
A student puts $\dot\phi = p_\phi/(mR^2\sin^2\theta)$ into the Lagrangian @eq:noe-bowl-lagrangian of the marble, instead of into its equation of motion. (a) Show that this gives $\mathcal{L}' = \tfrac12 mR^2\dot\theta^2 + p_\phi^2/(2mR^2\sin^2\theta) + mgR\cos\theta$. (b) Find Lagrange's equation of $\mathcal{L}'$ for $\theta$, and compare it with the true one. (c) Where would the marble of @ex:noe-bowl go by the wrong equation? (d) Why may $p_\phi$ not be put into $\mathcal{L}$ before its derivatives are taken?
:::

::: exercise exr:noe-hole {level=2 kind=computation}
A puck of \qty{0.10}{kg} slides on a smooth level table. A string from it passes through a small hole in the table and holds a block of \qty{0.20}{kg} that hangs below (@fig:noe-exr-hole). The string stays taut. (a) Write the Lagrangian with the distance $r$ of the puck from the hole and its angle $\phi$, and find the cyclic coordinate. (b) At what speed does the puck go round in a circle of \qty{0.30}{m}? (c) Instead it moves at \qty{1.5}{m/s} at right angles to the string at \qty{0.30}{m}. How close to the hole does it come, and how fast does it go there?
:::

::: figure fig:noe-exr-hole {fig=m3-04-exr-hole width=0.6}
A puck on a smooth table, tied by a string through a hole to a block that hangs below. The puck is at the distance $r$ from the hole and the angle $\phi$; the block rises by as much as the puck moves out.
:::

::: exercise exr:noe-boat {level=1 kind=computation}
A person of \qty{70}{kg} stands at the back of a boat of \qty{140}{kg} that floats at rest on still water. The person walks \qty{3.0}{m} to the front. Ignore the drag of the water. (a) Which shift leaves the Lagrangian of person and boat unchanged, and what does it keep? (b) How far does the boat move, and which way?
:::

## Shifts and turns

::: exercise exr:noe-helix {level=3 kind=derivation}
A bead moves without friction on a wire bent into a helix of radius $a$, with the axis along $z$. The wire rises by $2\pi b$ in each turn, so on it $z = b\phi$. A field of force is unchanged by a turn $\varepsilon$ about the $z$ axis together with a rise $b\varepsilon$, a screw motion (@fig:noe-exr-helix). (a) Show that for a particle with $U(\rho, \phi - z/b)$ the quantity $L_z + bP_z$ is kept, though neither $L_z$ nor $P_z$ need be kept by itself. (b) For a bead on the helical wire in uniform gravity along $-z$, write $\mathcal{L}$ with $\phi$ as the coordinate. Is $\phi$ cyclic? Find $\ddot\phi$. (c) Compare the bead with a block on a slope: what plays the part of the slope's angle?
:::

::: figure fig:noe-exr-helix {fig=m3-04-exr-helix width=0.5}
A helix of radius $a$ that rises by $2\pi b$ in each turn. A turn by $\varepsilon$ about its axis together with a rise of $b\varepsilon$ carries the helix into itself.
:::

::: exercise exr:noe-comet {level=1 kind=context}
Halley's comet comes within \qty{0.586}{au} of the Sun and goes out to \qty{35.1}{au}. At both points it moves at right angles to the line from the Sun. (a) Which symmetry fixes the ratio of its speeds there? (b) Find that ratio. (c) Would the ratio change if the Sun were twice as heavy?
:::

::: exercise exr:noe-cone-circle {level=1 kind=computation}
A bead goes round inside the cone of @ex:noe-cone at \qty{1.2}{m/s}, level. (a) At what height above the tip does it stay? (b) It is given a small push down the cone. Explain with $L_z$ and the energy why it comes back up.
:::

## Time and the energy function

::: exercise exr:noe-euler-k {level=2 kind=derivation}
Let $K = \tfrac12\sum_{jk}a_{jk}(q)\,\dot q_j\dot q_k + \sum_j b_j(q, t)\,\dot q_j + c(q, t)$, the sum $K_2 + K_1 + K_0$ of @eq:noe-h-split. (a) Show that $\sum_j\dot q_j\,\partial K_2/\partial\dot q_j = 2K_2$ and $\sum_j\dot q_j\,\partial K_1/\partial\dot q_j = K_1$. (b) Hence derive @eq:noe-h-split. (c) Find $K_2$, $K_1$ and $K_0$ for a particle in a plane, with $x$ measured from a point that moves along $x$ at the steady speed $u$.
:::

::: exercise exr:noe-rod {level=2 kind=computation}
A bead of \qty{5.0}{g} slides without friction on a straight rod. A motor turns the rod in a level plane at the steady rate $\Omega = \qty{5.0}{rad/s}$ about one end (@fig:noe-exr-rod). It starts at rest on the rod, \qty{0.050}{m} from the axis. (a) Write $\mathcal{L}$ with the distance $r$ along the rod, and find $h$ and $E$. (b) Show that $r = r_0\cosh\Omega t$. (c) When the bead is \qty{0.20}{m} out, find the time, its speed along the rod, and the work the motor has done.
:::

::: figure fig:noe-exr-rod {fig=m3-04-exr-rod width=0.6}
A bead on a rod that a motor turns at the steady rate $\Omega$ in a level plane, seen from above. The bead is at the distance $r$ along the rod; its path on the table is a spiral.
:::

::: exercise exr:noe-hoop-slow {level=1 kind=computation}
The hoop of @ex:noe-hoop-energy turns at \qty{6.0}{rad/s} instead. The bead is let go at rest on the hoop at $30^\circ$. (a) Is the rate above or below $\Omega_\mathrm{c}$? (b) Where does the bead turn back? (c) How much work does the motor do as the bead goes from $30^\circ$ to the bottom? Who does work on whom?
:::

::: exercise exr:noe-rising-support {level=3 kind=derivation}
The support of a pendulum of length $l$ rises at the steady speed $u$, so the bob is at $(l\sin\theta,\ ut - l\cos\theta)$. (a) Show that $\mathcal{L} = \tfrac12 ml^2\dot\theta^2 + mul\sin\theta\,\dot\theta + \tfrac12 mu^2 - mg(ut - l\cos\theta)$. (b) Find $h$ and $\mathrm{d}h/\mathrm{d}t$ from @eq:noe-energy-rate. (c) Show that $\mathcal{L}$ differs by a total derivative from the Lagrangian of a pendulum on a fixed support. So the swings are the same (@sec:act-constraints). (d) Is the change of $h$ in (b) a sign that the motion is new? What does it measure?
:::
