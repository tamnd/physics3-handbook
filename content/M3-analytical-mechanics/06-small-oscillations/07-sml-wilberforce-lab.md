---
title: "Lab: the Wilberforce pendulum"
---

M2 showed a bob on a coil spring that trades its bounce for a turn and back (@fig:cpl-wilberforce). The trade is a beat between two modes, and the screws on the bob set how fast and how fully it goes. With the Lagrangian of this chapter the beat becomes a number. One measurement at the tuning fixes the coupling, and the beat at any other setting can then be predicted and tested. This lab builds the pendulum from a soft spring and a bob of about \qty{100}{g}, tunes it, and times the beat.

::: figure fig:sml-wilberforce {fig=m3-06-wilberforce width=1}
The pendulum of the lab. (a) A compact bob of about \qty{100}{g} hangs on a soft spring from a broom handle. A threaded rod runs across it, with a locked pair of nuts on each side at the distance $r$ from the axis. The bob bounces by $z$ and turns by $\theta$. (b) Tuning the turn, computed for the bob of the text: $1/\omega_\theta^2$ grows along a straight line in $r^2$. It meets $1/\omega_z^2$ of the bounce at $r = \qty{3.44}{cm}$.
:::

## The two modes

The bob has two coordinates, its height $z$ from rest and its angle $\theta$ of turn (@fig:sml-wilberforce). A coil spring that stretches also twists a little, so the potential energy has a term in the product $z\theta$. For small motions

$$ \mathcal{L} = \tfrac12 m\dot z^2 + \tfrac12 I\dot\theta^2 - \tfrac12 kz^2 - \tfrac12 k_\theta\theta^2 - \tfrac12\epsilon\,z\theta , $$ {#eq:sml-wilberforce}

where $k$ and $k_\theta$ are the stiffness of the spring to a stretch and to a twist. $I$ is the moment of inertia of the bob about the axis, and $\epsilon$ is the coupling. The coupling sits in $\mathsf{K}$. The mass matrix is diagonal, but its entries $m$ and $I$ do not even share a unit. Scale the coordinates to $\sqrt m\,z$ and $\sqrt I\,\theta$, as F3 did with $\mathsf{M}^{-1/2}$ (@eq:eig-mass-weighted). The mass matrix becomes the unit matrix, and the stiffness matrix becomes

$$ \begin{pmatrix} \omega_z^2 & \beta \\ \beta & \omega_\theta^2 \end{pmatrix} , \qquad \omega_z^2 = \frac{k}{m} , \quad \omega_\theta^2 = \frac{k_\theta}{I} , \quad \beta = \frac{\epsilon}{2\sqrt{mI}} . $$

This is the matrix of the [[avoided-crossing|avoided crossing]] of M2, @eq:cpl-avoided, with $\beta$ in place of $\Omega_\mathrm{c}^2$. Its two modes have

$$ \omega_\pm^2 = \bar\omega^2 \pm \sqrt{\Delta^2 + \beta^2} , \qquad \bar\omega^2 = \frac{\omega_z^2 + \omega_\theta^2}{2} , \quad \Delta = \frac{\omega_z^2 - \omega_\theta^2}{2} . $$ {#eq:sml-wilberforce-modes}

Start the bob bouncing with no turn. Both modes start, and the motion beats as in @sec:sml-normal-coordinates, with the beat period $T_\mathrm{b} = 2\pi/(\omega_+ - \omega_-)$. In the scaled plane the two shapes are the axes turned by an angle $\phi$, with $\tan 2\phi = \beta/\Delta$. A bounce of unit size is $\cos\phi$ of one shape and $\sin\phi$ of the other. The turn it makes is $\sin\phi\cos\phi\,(\cos\omega_-t - \cos\omega_+t)$, whose largest value is $\sin 2\phi$. Its square is the largest share of the energy that reaches the turn:

$$ \frac{\beta^2}{\beta^2 + \Delta^2} . $$ {#eq:sml-share}

This holds closely for a weak coupling, $\beta \ll \bar\omega^2$, which is the case for every real spring. At the tuning, $\Delta = 0$, the share is one, and the beat period is $T_\mathrm{b} \approx 2\pi\bar\omega/\beta$. Away from the tuning the share falls and the beat speeds up. A faster beat moves less of the energy.

::: example ex:sml-wilberforce-detune (Tuned within 2 percent)
*Problem.* A bob of $m = \qty{0.10}{kg}$ hangs on a spring with $k = \qty{5.0}{N/m}$. Tuned with care, it beats with $T_\mathrm{b} = \qty{20.0}{s}$. The nuts are then moved so that $\omega_\theta$ is 2.0 percent below $\omega_z$. Find the new beat period and the largest share of the energy that reaches the turn.

*Solution.* $\omega_z^2 = k/m = \qty{50.0}{s^-2}$ and $\omega_z = \qty{7.071}{rad/s}$. At the tuning $\omega_\pm = \sqrt{\omega_z^2 \pm \beta}$, and $\omega_+ - \omega_- = 2\pi/T_\mathrm{b} = \qty{0.3142}{rad/s}$. For a weak coupling the difference is $\beta/\omega_z$, so $\beta = (\qty{0.3142}{rad/s})(\qty{7.071}{rad/s}) = \qty{2.22}{s^-2}$.

Detuned, $\omega_\theta = 0.98\,\omega_z = \qty{6.930}{rad/s}$ and $\omega_\theta^2 = \qty{48.02}{s^-2}$. So $\bar\omega^2 = \qty{49.01}{s^-2}$, $\Delta = \qty{0.990}{s^-2}$, and $\sqrt{\Delta^2 + \beta^2} = \qty{2.432}{s^-2}$. Then $\omega_+ = \sqrt{\qty{51.44}{s^-2}} = \qty{7.172}{rad/s}$ and $\omega_- = \sqrt{\qty{46.58}{s^-2}} = \qty{6.825}{rad/s}$. Their difference is \qty{0.347}{rad/s}, and $T_\mathrm{b} = \qty{18.1}{s}$. By @eq:sml-share the share is $4.93/(4.93 + 0.98) = 0.83$.

An error of 2 percent in the tuning shortens the beat by 10 percent, and the turn gets five sixths of the energy at most. The bounce never stops. At each beat it keeps $\Delta/\sqrt{\Delta^2 + \beta^2} = 0.41$ of its first amplitude.

*Check.* Solve the equations of @eq:sml-wilberforce by computer from a pure bounce. The largest share in the turn comes out 0.82, close to the formula. With $\Delta = 0$ the same numbers give back $T_\mathrm{b} = \qty{20.0}{s}$.
:::

## Tuning the turn

The nuts set $I$. They sit in pairs, two nuts screwed hard against each other, so that they cannot creep along the rod. Each pair of mass $m_\mathrm{nut}$ at the distance $r$ from the axis adds $m_\mathrm{nut}r^2$. With $I_0$ for the bob and the rod, $I = I_0 + 2m_\mathrm{nut}r^2$ and

$$ \frac{1}{\omega_\theta^2} = \frac{I_0 + 2m_\mathrm{nut}r^2}{k_\theta} . $$

A plot of $1/\omega_\theta^2$ against $r^2$ is a straight line (@fig:sml-wilberforce b). The tuning is where it meets the level $1/\omega_z^2$. The rod counts for more than the bob. A steel bob of \qty{85}{g} and \qty{16}{mm} across has $\tfrac12 mR^2 = \qty{2.7e-6}{kg.m^2}$. A threaded rod of \qty{4}{mm} and \qty{10}{cm} has \qty{7.8}{g} and $mL^2/12 = \qty{6.5e-6}{kg.m^2}$. So $I_0 = \qty{9.2e-6}{kg.m^2}$, and a pair of nuts of that size has $m_\mathrm{nut} = \qty{1.6}{g}$. A steel coil of mean width $D$ has $k_\theta \approx 0.325\,D^2k$. With $D = \qty{20}{mm}$ and $k = \qty{5.0}{N/m}$ that is $k_\theta = \qty{6.5e-4}{N.m}$, which asks for $I = k_\theta/\omega_z^2 = \qty{1.3e-5}{kg.m^2}$. The tuning is then at $r = \qty{3.44}{cm}$. That leaves room on both sides, since the pairs wound in sit at \qty{1.1}{cm} and the end of the rod is at \qty{5}{cm}. With the pairs wound in, $\omega_\theta$ is 16 percent above $\omega_z$ and $\Delta$ is four times $\beta$, so the turn takes only 6 percent of the energy. A change of 2 percent in $\omega_\theta$ is a change of 4 percent in $I$, here a move of the nuts by \qty{2.4}{mm}. On a rod with a thread of \qty{0.7}{mm} that is more than three turns of each pair.

The turn is large enough to film. A bounce of \qty{3}{cm} holds $\tfrac12 kz^2 = \qty{2.25}{mJ}$. Passed in full to the turn, it turns the bob by up to $\sqrt{2\times\qty{2.25}{mJ}/k_\theta} = \qty{2.63}{rad}$, about $150^\circ$. A phone on the bob would record both motions with its sensors. Its moment of inertia, near \qty{4e-4}{kg.m^2}, is thirty times what this spring can match at this bounce, so the lab films the bob instead.

::: lab lab:sml-wilberforce (The Wilberforce pendulum) {kind=home kit=extras}
*Goal.* Build a Wilberforce pendulum and tune its turn to its bounce. Measure the beat period at the tuning and at three other settings of the nuts. Test @eq:sml-wilberforce-modes and @eq:sml-share with the coupling found at the tuning.

*Kit.* A soft coil spring about \qty{20}{mm} across that stretches about \qty{20}{cm} under \qty{100}{g}, so $k$ near \qty{5}{N/m}. A narrower coil cannot be tuned with this bob. A steel or brass round bar \qty{16}{mm} across and about \qty{5}{cm} long, with a hole of \qty{4}{mm} drilled across its middle. A threaded rod of \qty{4}{mm} and \qty{10}{cm}, with four nuts to match. A broom handle, two chairs, tape, a ruler, a kitchen scale and a stopwatch. A phone on a stand, and a computer with Tracker or a frame-by-frame player.

*Steps.*

1. Lay the broom handle across the backs of two chairs. Hang the spring from it and the bob from the spring, with the rod through the bob and centred. Put a flag of tape on one end of the rod.
2. Screw two nuts onto each half of the rod and lock each pair by turning its two nuts hard against each other. Move a pair only as a whole from now on. Wind both pairs in against the bob. Pull the bob down \qty{2}{cm} and let it go with no turn. Time 20 bounces and find $\omega_z$. Far from the tuning the bounce stays a bounce.
3. Turn the bob by about $90^\circ$ and let it go with no bounce. Time 20 turns and find $\omega_\theta$. Repeat with both pairs at four distances $r$ from the axis, the same on both sides, chosen away from the tuning, for example 1.5, 2.0, 2.5 and \qty{4.6}{cm}. There the turn stays a turn and can be timed.
4. Plot $1/\omega_\theta^2$ against $r^2$ and draw the line. Read off the $r$ where it meets $1/\omega_z^2$. Set both pairs there.
5. Pull the bob down \qty{3}{cm} and let it go. Film it from the side for two minutes. Find the times at which the bounce is smallest, and take $T_\mathrm{b}$ from the first three or four beats. Find $\beta$ from $T_\mathrm{b}$ with $\Delta = 0$.
6. Move both pairs out by \qty{2}{mm}, then to \qty{3}{mm} inside the tuning, then to \qty{5}{mm} outside it. Near the tuning the turn beats as well and cannot be timed. So at each setting read $\omega_\theta$ off the line of step 4 at the new $r$. Predict $T_\mathrm{b}$ and the share from $\beta$, and film the beat. Read the smallest bounce as a fraction of the first one.

::: safety
Hang the bob no higher than \qty{50}{cm} above the floor, over a cushion or a soft mat, in case it slips off the handle. Make sure the chairs cannot slide apart. Do not stretch the spring to more than twice its hanging stretch, or it stays bent.
:::
:::

## What to expect

::: figure fig:sml-exchange {fig=m3-06-exchange interactive=sml-wilberforce width=1}
The beat of @ex:sml-wilberforce-detune, computed. (a) The bounce of the bob over \qty{40}{s}. Tuned, it stops at each beat of \qty{20.0}{s}. With $\omega_\theta$ 2 percent low, it beats every \qty{18.1}{s} and keeps 0.41 of its first amplitude. (b) The beat period and the largest share of the energy that reaches the turn, against $\omega_\theta/\omega_z$, for $\beta = \qty{2.22}{s^-2}$.
:::

Your traces should look like @fig:sml-exchange (a). At the tuning the bounce dies to nothing and comes back, while the flag on the rod swings round and back. Away from it the bounce only dips. In panel (b) both curves peak at the tuning and are flat there. So small errors in the nuts hardly matter at the tuning, and the beat period measured there gives $\beta$ well. The share falls to one half where $\Delta = \beta$, at $\omega_\theta$ about 4.4 percent from $\omega_z$.

In the moving version of @fig:sml-exchange, you set $\omega_\theta/\omega_z$ and the time, and watch the bob, its bounce and its turn. Only at the tuning does the bounce die out completely, after \qty{10}{s}.

A real bob loses its swing in a few minutes, so read the first beats. The spring has mass of its own, which adds to both $m$ and $I$. That is why the steps measure $\omega_z$ and $\omega_\theta$ and never compute them. If your beat periods away from the tuning fall below the curve, the likely cause is a tuning that was off to begin with. A slow beat that never fully empties the bounce points the same way.

::: check chk:sml-lab
1. Why does step 2 measure $\omega_z$ with the nuts wound in, far from the tuning?
2. Your bob beats every \qty{30}{s} at the tuning, with $\omega_z = \qty{7.07}{rad/s}$. Find $\beta$.
3. A pendulum beats every \qty{8}{s}, and its bounce never falls below half of its first size. What has gone wrong?
:::
