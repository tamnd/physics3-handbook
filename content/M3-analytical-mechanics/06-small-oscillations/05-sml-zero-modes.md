---
title: Zero frequencies
---

@sec:sml-molecule counted six modes of a free molecule with $\omega = 0$ and then left them out. A computer that finds the modes does not leave them out. It prints them among the others, often as tiny numbers like $10^{-15}$ where the exact value is zero. They carry motion and energy, and a start can feed them as well as the vibrations. This section asks what a system does in a mode of zero frequency and which quantity that mode keeps. It also asks how such a mode shares a start with the modes that swing.

## Where a zero comes from

F3 found the zero mode of CO$_2$ on a line from the rows of $\mathsf{K}$, which add up to zero (@sec:eig-molecules). The reason is a symmetry, and it works in any coordinates. Let $U$ stay the same when every coordinate moves along a fixed column $\mathbf{a}$, so that $U(\mathbf{q} + s\mathbf{a}) = U(\mathbf{q})$ for every $\mathbf{q}$ and every $s$. A free body has such columns: a shift of all its parts, or a small turn of all of them about one axis.

Then each force $\partial U/\partial q_j$ is the same at $\mathbf{q}$ and at $\mathbf{q} + s\mathbf{a}$. Its rate of change with $s$ is zero. At the balance that rate is the sum of $K_{jk}a_k$ over $k$, so

$$ \mathsf{K}\,\mathbf{a} = \mathbf{0} . $$ {#eq:sml-zero}

This is @eq:sml-mode with $\omega = 0$. The column $\mathbf{a}$ is the shape of a [[zero-mode]], and $\omega^2 = 0$ is a root of @eq:sml-det. In a chain of masses joined by springs, $U$ depends only on the differences of neighbours. The shift $(1, 1, \dots, 1)$ changes none of them, and that is why the rows of $\mathsf{K}$ add up to zero.

A zero mode does not break the expansion of @sec:sml-linearize. Along $\mathbf{a}$ the potential is flat to every order, not only to the second. Each point of the line $\mathbf{q}^0 + s\mathbf{a}$ is a balance. The system can move along it as far as it likes and stay at a balance.

## A coordinate that drifts

Scale the shape to $\mathbf{a}_0^\mathsf{T}\mathsf{M}\,\mathbf{a}_0 = 1$ and put it among the columns of $\mathsf{A}$. Its term in @eq:sml-normal-lagrangian is $\tfrac12\dot\zeta_0^2$, with no potential energy. So $\zeta_0$ is a [[cyclic-coordinate|cyclic coordinate]], as in @sec:noe-cyclic, and its momentum $\dot\zeta_0$ stays constant. The coordinate does not swing, but drifts at a steady rate:

$$ \zeta_0(t) = \zeta_0(0) + \dot\zeta_0(0)\,t . $$ {#eq:sml-drift}

By @eq:sml-project this momentum is $\dot\zeta_0 = \mathbf{a}_0^\mathsf{T}\mathsf{M}\,\dot{\boldsymbol\eta}$. For the shift of a chain with masses $m_i$ on the diagonal of $\mathsf{M}$, it is a fixed multiple of $\sum_i m_i\dot\eta_i$, the total momentum. For a turn it is the angular momentum. The symmetry that makes the frequency zero is the symmetry that @sec:noe-translations and @sec:noe-rotations tied to a conserved momentum.

Every other mode is orthogonal to the zero mode with the weight $\mathsf{M}$. For the shift of a chain this reads $\sum_i m_ib_i = 0$, so in each vibration the centre of mass stays still. This is how the six zero modes of a molecule are taken out. Follow the centre of mass and the orientation on their own, and the vibrations live in the $3N - 6$ coordinates that are left.

## A pendulum on a free cart

A zero mode can share a start with a vibration. A cart that rolls freely on a level track is the simplest case. Nothing pushes it along the track, and $U$ does not depend on where the cart is.

::: example ex:sml-cart (A pendulum on a free cart)
*Problem.* A cart of mass $M = \qty{0.50}{kg}$ rolls without friction on a level track. From it hangs a bob of $m = \qty{0.20}{kg}$ on a light rod of length $l = \qty{0.50}{m}$. Find the modes, with $g = \qty{9.81}{m/s^2}$. The cart and the bob are at rest when a flick gives the cart \qty{0.20}{m/s} and leaves the bob at rest. Find the drift, the swing, and the share of the energy in each mode.

*Solution.* Use the position $x$ of the cart and the angle $\theta$ of the rod. The bob is at $(x + l\sin\theta, -l\cos\theta)$, so
$$ K = \tfrac12(M + m)\dot x^2 + ml\cos\theta\,\dot x\dot\theta + \tfrac12 ml^2\dot\theta^2 , \qquad U = -mgl\cos\theta . $$
At the balance, $\theta = 0$, the mass matrix has the rows $(M + m, ml)$ and $(ml, ml^2)$. The only entry of $\mathsf{K}$ is $mgl$, in the second row and column, because $x$ does not appear in $U$. Then
$$ \det(\mathsf{K} - \omega^2\mathsf{M}) = -\omega^2\left[(M + m)\,mgl - \omega^2 Mml^2\right] = 0 , \qquad \omega^2 = \frac{g}{l}\left(1 + \frac{m}{M}\right) , $$ {#eq:sml-cart}
besides the root $\omega = 0$. Here $\omega^2 = (\qty{19.62}{s^-2})(1.40) = \qty{27.47}{s^-2}$, so $\omega = \qty{5.24}{rad/s}$, against \qty{4.43}{rad/s} for a pendulum on a fixed pivot.

The zero mode has the shape $(1, 0)$: cart and bob slide together, with the rod hanging straight. The swing is orthogonal to it with the weight $\mathsf{M}$, so $(M + m)b_1 + ml\,b_2 = 0$. Its shape is $(-ml/(M + m), 1) = (\qty{-0.143}{m}, 1)$. For each radian of swing the cart moves \qty{0.143}{m} one way and the bob $l - \qty{0.143}{m} = \qty{0.357}{m}$ the other way. Their ratio is $-m/M = -0.40$, and the centre of mass stays still.

After the flick, $\dot x = \qty{0.20}{m/s}$, and the bob at rest needs $\dot x + l\dot\theta = 0$, so $\dot\theta = \qty{-0.40}{rad/s}$. The total momentum is $M\times\qty{0.20}{m/s} = \qty{0.10}{kg.m/s}$, and the drift is $V = \qty{0.10}{kg.m/s}/(M + m) = \qty{0.143}{m/s}$. The zero mode has no $\dot\theta$, so the swing gets all of it, with the amplitude $(\qty{0.40}{rad/s})/\omega = \qty{0.0763}{rad}$, or $4.4^\circ$. Then
$$ \theta = -0.0763\sin\omega t , \qquad x = Vt + \qty{1.09}{cm}\,\sin\omega t . $$
The energy of the flick is $\tfrac12 M(\qty{0.20}{m/s})^2 = \qty{10.0}{mJ}$. The drift holds $\tfrac12(M + m)V^2 = \qty{7.14}{mJ}$, or 71.4 percent, and the swing holds the other \qty{2.86}{mJ}.

*Check.* For a heavy cart, $M \gg m$, @eq:sml-cart gives back $\omega^2 = g/l$, and the shape of the swing has no move of the cart. The speed of the cart swings between $V - \qty{0.057}{m/s} = \qty{0.086}{m/s}$ and $V + \qty{0.057}{m/s} = \qty{0.200}{m/s}$, the speed of the flick.
:::

::: figure fig:sml-cart {fig=m3-06-cart width=1}
The cart and pendulum of @ex:sml-cart. (a) The two modes. Cart and bob slide together at zero frequency, and the bob swings against the cart at \qty{5.24}{rad/s}, the cart moving 0.4 times as far. (b) The speed of the cart over \qty{3}{s} after the flick. It swings between 0.086 and \qty{0.200}{m/s} about the steady \qty{0.143}{m/s} of the centre of mass (dashed), and it never stops.
:::

@fig:sml-cart (b) shows the result. The cart surges and slows, but it never stops or turns back, and the centre of mass moves at a steady pace. The swing cannot change the drift, and the drift cannot change the swing. Seven tenths of the energy of the flick goes into a motion that does not oscillate at all. A molecule hit by another one does the same. Most of the energy of the blow can go into its motion as a whole, and only the rest makes it vibrate.

::: check chk:sml-zero-modes
1. Two beads slide without friction on a fixed horizontal ring, joined by a spring that lies along the ring. How many zero modes are there, and which quantity does each keep?
2. A free molecule of two atoms on a line has $m_1$ and $m_2$ on the diagonal of $\mathsf{M}$. Its $\mathsf{K}$ has the rows $(k, -k)$ and $(-k, k)$. Find its zero mode and its other frequency.
3. Why is the first column of $\mathsf{K}$ zero in @ex:sml-cart?
4. The approximation of @sec:sml-linearize drops all terms above the second order. Why does the drift of a zero mode not spoil it, though the shift grows without limit?
:::
