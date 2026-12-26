---
title: Systems that Newton makes long
---

A gantry crane in a port runs its trolley along a rail high above the quay, and a container hangs from the trolley on cables. When the trolley starts, the load swings back; when the load swings, it drags the trolley. The driver needs to know one thing: how fast does the pair swing? Newton's laws need the tension in the cables and the push of the rail. Lagrange's equations need neither. This section works three such systems with the recipe of @sec:lag-recipe. They are an Atwood machine with a heavy pulley, a pendulum on a sliding support, and the double pendulum of rulers from the opening.

## A pulley with mass

The pulley of a real Atwood machine has mass, and it has to be spun up as well as the two loads. Chapter 1 found its effect with an inertial torque in @exr:cns-atwood-pulley. Lagrange's way needs one more term in $K$.

::: example ex:lag-atwood-heavy (An Atwood machine with a heavy pulley)
*Problem.* The machine of @fig:cns-atwood carries $m_1 = \qty{1.0}{kg}$ and $m_2 = \qty{1.5}{kg}$. Its pulley is a uniform disc of mass $M = \qty{0.40}{kg}$ and radius $r$, and the string does not slip on it. Find the acceleration and the tension on each side.

*Solution.* The coordinate is the height $y$ of mass 1, as in @sec:lag-recipe. The string does not slip, so the rim of the pulley moves at $\dot y$ and the pulley turns at $\dot y/r$. Its moment of inertia is $\tfrac12 Mr^2$, and
$$ K = \tfrac12 (m_1 + m_2)\,\dot y^2 + \tfrac12\Bigl(\tfrac12 Mr^2\Bigr)\frac{\dot y^2}{r^2} = \tfrac12\Bigl(m_1 + m_2 + \tfrac12 M\Bigr)\dot y^2 . $$
The pulley does not rise or fall, so $U = (m_1 - m_2)\,g y$ as before. Lagrange's equation gives
$$ \ddot y = \frac{(m_2 - m_1)\,g}{m_1 + m_2 + \tfrac12 M} = \frac{0.5}{2.7}\,g = \qty{1.82}{m/s^2} . $$
The radius cancels. Newton's second law for each load then gives the tensions, if you want them: $T_1 = m_1(g + \ddot y) = \qty{11.63}{N}$ and $T_2 = m_2(g - \ddot y) = \qty{11.99}{N}$.

*Check.* A light pulley, $M \to 0$, gives @eq:atwood-a and $\qty{1.96}{m/s^2}$. An enormous pulley, $M \to \infty$, barely turns, and $\ddot y \to 0$. The two tensions differ by $\qty{0.36}{N}$, which is $\tfrac12 M\ddot y$: this difference, at the rim, gives the torque $(T_2 - T_1)r = I\ddot y/r$ that spins the pulley up.
:::

The heavy pulley adds half its mass to the masses that move. Every wheel, drum or gear that turns with the motion adds a term of the same kind, $\tfrac12 I(\dot q\,\partial\phi/\partial q)^2$, to $K$. The recipe takes it in with no force at all between the string and the wheel.

## A pendulum on a sliding support

The crane of the opening is a pendulum hung from a block that slides. Its kinetic energy was found in @exr:cns-sliding-support. Here the recipe turns it into two equations of motion, and one of them is a conservation law.

::: example ex:lag-sliding-support (A pendulum on a sliding block)
*Problem.* A bob of mass $m = \qty{0.50}{kg}$ hangs on a light rod of length $l = \qty{0.40}{m}$ from a block of mass $M = \qty{2.0}{kg}$. The block slides without friction on a horizontal rail, and the pendulum swings in the plane of the rail (@fig:lag-sliding-support). Find the equations of motion and the period of small swings.

*Solution.* The coordinates are the position $x$ of the block and the angle $\theta$ of the rod. With $K$ of @exr:cns-sliding-support and $U = -mgl\cos\theta$,
$$ \mathcal{L} = \tfrac12 (M + m)\,\dot x^2 + ml\cos\theta\,\dot x\dot\theta + \tfrac12 ml^2\dot\theta^2 + mgl\cos\theta . $$
The coordinate $x$ does not appear in $\mathcal{L}$, only $\dot x$ does. So $\partial\mathcal{L}/\partial x = 0$, and Lagrange's equation for $x$ says that
$$ p_x = \frac{\partial\mathcal{L}}{\partial\dot x} = (M + m)\,\dot x + ml\cos\theta\,\dot\theta $$
stays the same. For $\theta$, $\partial\mathcal{L}/\partial\dot\theta = ml\cos\theta\,\dot x + ml^2\dot\theta$ and $\partial\mathcal{L}/\partial\theta = -ml\sin\theta\,\dot x\dot\theta - mgl\sin\theta$. The terms in $\dot x\dot\theta$ cancel, and after division by $ml$,
$$
l\ddot\theta + \cos\theta\,\ddot x + g\sin\theta = 0 .
$$ {#eq:lag-sliding-support}
For small swings that start with $p_x = 0$, the first equation gives $(M + m)\,\ddot x = -ml\ddot\theta$ to first order. Put this into @eq:lag-sliding-support with $\cos\theta \approx 1$ and $\sin\theta \approx \theta$:
$$ \frac{M}{M + m}\,l\ddot\theta + g\theta = 0 , \qquad \omega^2 = \frac{g}{l}\,\frac{M + m}{M} . $$
With the numbers, $\omega = \qty{5.54}{rad/s}$ and the period is $\qty{1.13}{s}$. On a fixed support the same pendulum has $\omega_0 = \qty{4.95}{rad/s}$ and the period $\qty{1.27}{s}$.

*Check.* An enormous block, $M \to \infty$, stays still, and $\omega^2 \to g/l$, the fixed pendulum. The quantity $p_x$ is the horizontal momentum of the block and the bob, $M\dot x + m(\dot x + l\cos\theta\,\dot\theta)$. No horizontal force acts on the pair from outside, so Newton's laws keep it too.
:::

::: figure fig:lag-sliding-support {fig=m3-02-sliding-support width=0.6}
A pendulum of length $l$ on a block of mass $M$ that slides on a smooth rail, with the coordinates $x$ and $\theta$. The centre of mass of the pair, marked with the quartered circle, lies on the rod at $lM/(M + m)$ from the bob. It stays on one vertical line, and the bob swings about it.
:::

The pendulum on a sliding block swings faster than on a fixed support, and @fig:lag-sliding-support shows why. Treat the block as a point at the top of the rod. Then the centre of mass of block and bob lies on the rod, at the distance $l_\mathrm{e} = lM/(M + m)$ from the bob, \qty{0.32}{m} here. When $p_x = 0$ it can move only up and down, on one vertical line. For small swings that motion is of second order, so the bob swings about it as about a fixed point. A pendulum of length $l_\mathrm{e}$ has $\omega = \sqrt{g/l_\mathrm{e}} = \qty{5.54}{rad/s}$, as found. For the crane, the load is much heavier than the trolley, and $\omega$ grows far above $\sqrt{g/l}$ unless the drive holds the trolley.

A coordinate that does not appear in $\mathcal{L}$ always gives a conserved quantity in this way. Here it is the momentum along the rail. In @ex:lag-polar it was the angular momentum. Chapter 4 makes this a rule and links it to the symmetries of $\mathcal{L}$.

## The double pendulum of rulers

Now the toy of @fig:lag-opening. Two equal uniform rulers, each of mass $m$ and length $l$, hang one below the other. The upper ruler turns on a nail through its top end, and the lower ruler hangs from a bolt through the lower end of the upper one. The angles $\theta_1$ and $\theta_2$ of the rulers are measured from the downward vertical (@fig:lag-rulers).

::: figure fig:lag-rulers {fig=m3-02-rulers width=0.5}
The double pendulum of two equal rulers, with the angles $\theta_1$ and $\theta_2$ from the downward vertical. The centre of mass $C_1$ of the upper ruler is at $l/2$ from the nail, and the centre of mass $C_2$ of the lower ruler is at $l/2$ below the bolt.
:::

::: example ex:lag-rulers (The equations of the double pendulum of rulers)
*Problem.* Find the Lagrangian of the double pendulum of rulers and its two equations of motion.

*Solution.* The upper ruler turns about the fixed nail, so its kinetic energy is $\tfrac16 ml^2\dot\theta_1^2$, as in @ex:lag-ruler. The lower ruler moves and turns. Its centre of mass is at
$$ \mathbf{r}_2 = l(\sin\theta_1, -\cos\theta_1) + \tfrac12 l(\sin\theta_2, -\cos\theta_2) , $$
and the square of its velocity is $l^2\dot\theta_1^2 + \tfrac14 l^2\dot\theta_2^2 + l^2\cos(\theta_1 - \theta_2)\,\dot\theta_1\dot\theta_2$, as for the point masses of @eq:cns-double-pendulum-k. Add $\tfrac12\bigl(\tfrac{1}{12}ml^2\bigr)\dot\theta_2^2$ for its turning about its centre of mass. With the heights of $C_1$ and $C_2$ in $U$,
$$
\mathcal{L} = \tfrac23 ml^2\dot\theta_1^2 + \tfrac16 ml^2\dot\theta_2^2 + \tfrac12 ml^2\cos(\theta_1 - \theta_2)\,\dot\theta_1\dot\theta_2 + \tfrac32 mgl\cos\theta_1 + \tfrac12 mgl\cos\theta_2 .
$$ {#eq:lag-rulers-lagrangian}
Write $\Delta = \theta_1 - \theta_2$. Then $\partial\mathcal{L}/\partial\dot\theta_1 = \tfrac43 ml^2\dot\theta_1 + \tfrac12 ml^2\cos\Delta\,\dot\theta_2$. Its time derivative holds $\ddot\theta_1$, $\ddot\theta_2$ and a term $-\tfrac12 ml^2\sin\Delta\,(\dot\theta_1 - \dot\theta_2)\,\dot\theta_2$. The derivative $\partial\mathcal{L}/\partial\theta_1$ is $-\tfrac12 ml^2\sin\Delta\,\dot\theta_1\dot\theta_2 - \tfrac32 mgl\sin\theta_1$. The terms in $\dot\theta_1\dot\theta_2$ cancel. Do the same for $\theta_2$, and multiply both equations by $6/(ml^2)$:
$$ \begin{aligned} 8\ddot\theta_1 + 3\cos\Delta\,\ddot\theta_2 + 3\sin\Delta\,\dot\theta_2^2 + 9\,\frac{g}{l}\sin\theta_1 &= 0 , \\ 3\cos\Delta\,\ddot\theta_1 + 2\ddot\theta_2 - 3\sin\Delta\,\dot\theta_1^2 + 3\,\frac{g}{l}\sin\theta_2 &= 0 . \end{aligned} $$ {#eq:lag-rulers}

*Check.* Each term has the unit $\mathrm{s^{-2}}$. Weld the bolt, so that $\theta_1 = \theta_2 = \theta$ and $\Delta = 0$. Then $\mathcal{L}$ becomes $\tfrac43 ml^2\dot\theta^2 + 2mgl\cos\theta$, the Lagrangian of one ruler of mass $2m$ and length $2l$, by @ex:lag-ruler.
:::

That is the whole of the work. No force at the bolt or at the nail appears, and the six equations of Newton's way shrink to two. The terms in $\dot\theta^2$ are the centripetal parts of the accelerations, which Newton's way would need to resolve along each ruler.

## Two modes

For small swings, $\cos\Delta \approx 1$, $\sin\theta \approx \theta$, and the terms in $\sin\Delta\,\dot\theta^2$ are of third order. Then @eq:lag-rulers becomes linear, with the mass and stiffness matrices of M2, Chapter 4. Do the two rulers then swing like one welded ruler? Not exactly: the bolt lets them share the motion in two ways, the two normal modes.

::: example ex:lag-ruler-modes (The normal modes of the rulers)
*Problem.* Find the two normal angular frequencies of the double pendulum of rulers, and the shape of each mode, for $l = \qty{0.30}{m}$.

*Solution.* To first order @eq:lag-rulers reads
$$ \begin{pmatrix} 8 & 3 \\ 3 & 2 \end{pmatrix}\begin{pmatrix} \ddot\theta_1 \\ \ddot\theta_2 \end{pmatrix} + \frac{g}{l}\begin{pmatrix} 9 & 0 \\ 0 & 3 \end{pmatrix}\begin{pmatrix} \theta_1 \\ \theta_2 \end{pmatrix} = 0 . $$
Try $\theta_j = A_j\cos\omega t$, and write $\omega^2 = \beta g/l$. The condition @eq:cpl-det becomes
$$ (9 - 8\beta)(3 - 2\beta) - 9\beta^2 = 7\beta^2 - 42\beta + 27 = 0 , $$
with the roots $\beta = 3 \mp 6/\sqrt7$, or $0.732$ and $5.268$. With $\sqrt{g/l} = \qty{5.72}{rad/s}$, the two modes have
$$ \omega_1 = \qty{4.89}{rad/s} , \qquad \omega_2 = \qty{13.1}{rad/s} , $$
the periods $\qty{1.28}{s}$ and $\qty{0.479}{s}$. The second row gives the shape, $A_2/A_1 = 3\beta/(3 - 2\beta)$: $1.43$ in the slow mode and $-2.10$ in the fast mode.

*Check.* A welded double pendulum is one ruler of length $2l$, with $\omega^2 = 3g/(4l)$ by @ex:lag-ruler, or $\qty{4.95}{rad/s}$. The slow mode is close to it, with the rulers turning the same way and the lower one a little more. A free bolt gives the system one more way to move, and the slow mode uses it to swing a little more slowly than the welded ruler.
:::

::: figure fig:lag-modes {fig=m3-02-modes width=0.75}
The two normal modes of the double pendulum of rulers, drawn at the largest swing to each side. (a) The slow mode, $\omega_1 = 0.856\sqrt{g/l}$: both rulers lean the same way, with $\theta_2 = 1.43\,\theta_1$. (b) The fast mode, $\omega_2 = 2.30\sqrt{g/l}$: the rulers lean opposite ways, with $\theta_2 = -2.10\,\theta_1$, and the lower ruler turns about a point near its middle.
:::

@fig:lag-modes draws the two shapes. In the fast mode the lower ruler turns about a point near its middle, so the bolt and the lower end move opposite ways by about the same distance. Any small swing is a sum of the two modes, as in M2. The point masses of M2 give $0.765$ and $1.848$ times $\sqrt{g/l}$ by @eq:cpl-double-pendulum. The rulers give $0.856$ and $2.30$, because part of their mass sits near the pivots, where it moves less.

## The push from the predict

The Lagrangian also answers the question of @fig:lag-predict. A finger pushes the lower end of the hanging rulers sideways with a small force $F$. That force comes from no potential, so it stays on the right side, as $Q_j$ in @eq:lag-lagrange-k, while the weights go into $\mathcal{L}$.

The lower end is at $x = l\sin\theta_1 + l\sin\theta_2$, so by @eq:cns-generalized-force $Q_1 = Fl\cos\theta_1$ and $Q_2 = Fl\cos\theta_2$, both equal to $Fl$ at rest. At the first instant all angles and rates are zero, and @eq:lag-rulers with these forces gives
$$ 8\ddot\theta_1 + 3\ddot\theta_2 = \frac{6F}{ml} , \qquad 3\ddot\theta_1 + 2\ddot\theta_2 = \frac{6F}{ml} , $$
$$ \ddot\theta_1 = -\frac67\,\frac{F}{ml} , \qquad \ddot\theta_2 = +\frac{30}{7}\,\frac{F}{ml} . $$
The lower ruler turns with the push, and fast. The upper ruler turns the other way, so the bolt starts to move against the finger, with the acceleration $l\ddot\theta_1 = -6F/(7m)$ (@fig:lag-push).

::: figure fig:lag-push {fig=m3-02-push width=0.55}
The first motion of the double pendulum of rulers under a push $F$ at its lower end, from rest. The arrows show the accelerations: the lower end moves with the finger, and the bolt moves against it.
:::

A limit makes this believable. If the upper ruler had no mass, the bolt could slide sideways freely, and the lower ruler would start like a free ruler hit at one end. A free ruler pushed at one end has its centre accelerate at $F/m$ and turns at $\tfrac12 Fl/\bigl(\tfrac{1}{12}ml^2\bigr) = 6F/(ml)$. Its other end moves backward at $3F/m - F/m = 2F/m$. The upper ruler, with its mass, resists that backward motion, and cuts it from $2F/m$ to $6F/(7m)$.

## Large swings

At large angles @eq:lag-rulers has no solution in formulas, but a computer solves it in a moment. @fig:lag-parting shows two runs that start with both rulers level with the nail, at rest. In one, the lower ruler starts at $90^\circ$; in the other, at $91^\circ$. For the first second the two curves lie on top of each other. By $\qty{2.6}{s}$ they differ by more than $30^\circ$, and after that they have nothing in common.

::: figure fig:lag-parting {fig=m3-02-parting interactive=lag-double-pendulum width=0.85}
The angle $\theta_2$ of the lower ruler against time, from @eq:lag-rulers with $l = \qty{0.30}{m}$, for two starts at rest: $\theta_1 = \theta_2 = 90^\circ$ (solid), and $\theta_1 = 90^\circ$, $\theta_2 = 91^\circ$ (dashed). The two runs part after about two seconds, and in the second run the lower ruler goes over the top at \qty{4.3}{s}.
:::

The equations are exact and the start differs by one degree. The run does not lose its energy: the computed $K + U$ changes by less than a billionth of $mgl$. The parting comes from the motion itself, which magnifies small differences in the start. This is chaos, and it is why the lab of this chapter compares only the first second of a large swing with the equations. The Lagrangian gives the right equations at once. What their solutions do can still be hard.

In the moving version of @fig:lag-parting, sliders set the two angles of the start and the time. A grey ghost starts $0.1^\circ$ away in the lower ruler, and the figure gives how far the two runs have drifted apart. From small angles the ghost stays on the rulers; from large ones it leaves them within seconds.

::: check chk:lag-worked-systems
1. Find the acceleration of the Atwood machine of @ex:lag-atwood-heavy if its pulley is a thin ring of mass \qty{0.40}{kg}, with all its mass at the rim.
2. In @ex:lag-sliding-support, the bob is pulled aside and let go with the block at rest. How far does the block move while the bob goes from $10^\circ$ on one side to $10^\circ$ on the other?
3. Both rulers hang at rest, but the upper one is turned by a small angle $\theta_1$ and the lower one is vertical. Use @eq:lag-rulers to find $\ddot\theta_1$ and $\ddot\theta_2$ at that instant.
4. A double pendulum of rulers of \qty{0.30}{m} swings in its slow mode. How many swings does it make in ten seconds?
:::
