---
title: Two states that talk to each other
---

Hang two equal pendulums on one slack string and push the first one. After a while it stands still, and the second one swings. Then the motion comes back. You saw this in the lab of M2 (@lab:cpl-coupled-pendulums). A quantum system with two states does the same, and what goes to and fro is the probability.

## Two equations

Take a system that has two states with sharp energies. State 1 has $E_1$ and state 2 has $E_2$. We call the upper one 2, so that $E_2 - E_1 = \hbar\omega_0$ is not negative. Any state of the system is $c_1\lvert1\rangle + c_2\lvert2\rangle$.

Now something couples the two. It puts a number beside the diagonal of the table of $\hat{H}$. We write this number as $\frac12\hbar\Omega$, where $\Omega$ is an angular frequency. The factor $\frac12$ makes the results short. The Schrödinger equation $i\hbar\,\mathrm{d}\lvert\psi\rangle/\mathrm{d}t = \hat{H}\lvert\psi\rangle$ becomes
$$ i\hbar\,\frac{\mathrm{d}c_1}{\mathrm{d}t} = E_1c_1 + \tfrac12\hbar\Omega\,c_2 , \qquad i\hbar\,\frac{\mathrm{d}c_2}{\mathrm{d}t} = \tfrac12\hbar\Omega\,c_1 + E_2c_2 . $$ {#eq:tdp-two}
Read the second line. If $c_2$ is zero, its rate of change is not zero, as long as $c_1$ is there. State 1 feeds state 2. As soon as $c_2$ has grown, state 2 feeds state 1 in return.

Without the coupling, state 1 has a sharp energy and stays for ever. With it, states 1 and 2 are no longer states of sharp energy. You can solve the problem in the old way: find the new eigenstates and let their hands turn. But there is a shorter way, and it gives you a picture.

## Turn an arrow

In Chapter 9 you saw that every table with two rows is a number $c_0$ and an arrow $\mathbf{c}$ (@eq:spn-values). So every system with two states is a spin in disguise. Draw its state as a point on a ball. State 1 is the upper pole and state 2 the lower pole. Between them lie all the sums of the two.

::: derivation der:tdp-two (The turn of the state)
*Read the table.* The rows of $\hat{H}$ are $(E_1, \frac12\hbar\Omega)$ and $(\frac12\hbar\Omega, E_2)$. Half of the sum of the diagonal is $c_0$. It only gives a common phase, and we drop it. Half of the difference is $c_z = -\frac12\hbar\omega_0$. The number beside the diagonal gives $c_x = \frac12\hbar\Omega$ and $c_y = 0$.

*Read the motion.* For a spin the operator $\frac12\hbar\omega_\mathrm{L}\hat{\sigma}_z$ turns the state around $z$ by the angle $\omega_\mathrm{L}t$. So $\mathbf{c}\cdot\hat{\boldsymbol{\sigma}}$ turns it around the direction of $\mathbf{c}$ with the angular frequency $2|\mathbf{c}|/\hbar$. Here this is
$$ \Omega_\mathrm{eff} = \sqrt{\Omega^2 + \omega_0^2} . $$

*Write the turn as a table.* A turn by the angle $\alpha$ around the direction $\mathbf{n}$ is $\cos\frac\alpha2 - i\sin\frac\alpha2\,\hat{\sigma}_{\mathbf{n}}$ (@der:spn-turn). The start is $c_1 = 1$, $c_2 = 0$. The operator $\hat{\sigma}_{\mathbf{n}}$ takes state 1 to state 2 with the factor $n_x = \Omega/\Omega_\mathrm{eff}$. So
$$ c_2(t) = -i\,\frac{\Omega}{\Omega_\mathrm{eff}}\,\sin\tfrac12\Omega_\mathrm{eff}t . $$

*Square it*, and you have the probability to find the system in state 2.
:::

$$ P_2(t) = \frac{\Omega^2}{\Omega^2 + \omega_0^2}\,\sin^2\!\Bigl(\tfrac12\sqrt{\Omega^2 + \omega_0^2}\;t\Bigr) . $$ {#eq:tdp-exchange}

::: figure fig:tdp-axis {fig=q2-13-axis width=1}
The turn of a state that starts at the upper pole. The ball is seen from the side, and the red arrow is the axis of the turn. (a) Equal levels. The axis is level, and the state goes through the lower pole. (b) $\omega_0 = \Omega$. The axis is tilted by $45°$, and the state gets down to the equator. (c) $\omega_0 = 3\Omega$. The axis is nearly upright, and the state stays near the pole.
:::

@fig:tdp-axis shows what the formula says. The coupling pulls the axis to the side, and the distance of the levels pulls it upright. If the axis is level, the state runs over the lower pole. If the axis is steep, the state runs around it in a small circle and never gets far.

## Equal levels pass everything

::: figure fig:tdp-exchange {fig=q2-13-exchange width=1}
The probability of state 2 for a steady coupling. (a) Against the time, for three distances of the levels. (b) The largest probability against the distance of the levels, in units of the coupling.
:::

Look at the two factors of @eq:tdp-exchange, @fig:tdp-exchange. The fraction in front says how much goes over. The sine says how fast.

*Equal levels.* For $\omega_0 = 0$ the fraction is 1. All the probability goes over, *however weak the coupling is*. A weak coupling only takes longer: the first full exchange comes after the time $\pi/\Omega$.

*Unequal levels.* The fraction drops as soon as $\hbar\omega_0$ is larger than the coupling $\hbar\Omega$. For $\omega_0 = 3\Omega$ only a tenth goes over, and for $\omega_0 = 10\,\Omega$ a hundredth. Waiting does not help. The state goes to and fro faster than before, but with a small swing.

So a small coupling between unequal levels does almost nothing. This is good news. Each atom around you is coupled a little to everything else. It keeps its state because the levels do not fit.

The pendulums do the same. @eq:cpl-beat-energy gives $\sin^2$ for two equal pendulums, and $\frac12(\omega_2 - \omega_1)$ plays the part of $\frac12\Omega$. In the lab you make them unequal and measure the share that goes over.

::: example ex:tdp-ammonia (Ammonia in a field)
In ammonia the nitrogen atom sits above or below the plane of the hydrogen atoms (@eq:brk-ammonia). The two places are coupled by tunnelling, with $\frac12\hbar\Omega = \qty{49.4}{\micro eV}$. The nitrogen atom starts above. (a) When is it below for the first time? (b) An electric field makes one place lower by $\qty{98.7}{\micro eV}$ than the other. What changes?

*(a)* The two places have equal energies. $\Omega = \qty{98.7}{\micro eV}/\hbar = \qty{1.50e11}{s^{-1}}$. The exchange takes $\pi/\Omega = \qty{21}{ps}$, half of the period $\qty{42}{ps}$ that you know from Chapter 5.

*(b)* Now $\hbar\omega_0 = \hbar\Omega$. The fraction is $\frac12$, so the nitrogen atom is found below with the probability $\frac12$ at most. This happens after $\pi/(\sqrt2\,\Omega) = \qty{15}{ps}$. The nitrogen atom is held by the field, and it moves faster, not slower.

*Read it.* In a field ten times as strong the share is at most $1/101$. The atom stays where it is.
:::

::: check chk:tdp-two-states
1. The coupling gets half as large, and the levels are equal. How do the share and the time of the exchange change?
2. In a system $\omega_0 = 2\Omega$. How large is the largest probability of state 2? Compared with equal levels, is the first maximum earlier or later?
3. The system starts in state 2. What is the largest probability of state 1?
:::
