---
title: A square barrier
---

The tail under a high step dies away, and all electrons return. Now cut the step off behind, before the tail has died. The potential energy is low again there, and what is left of the tail becomes a wave that runs off. Electrons come out on the far side of a wall that they do not have the energy to climb. This is the tunnelling of Q1. Here we compute it exactly.

## Three regions

The barrier has the height $U_0$ and reaches from $x = 0$ to $x = a$, @fig:tnl-barrier. The energy $E$ is below the top. In front there are again an incoming wave $A$ and a reflected wave $B$. Behind there is one wave to the right, $\psi = Fe^{ik_1x}$, with the same wave number as in front. The electron has its old kinetic energy back.

::: figure fig:tnl-barrier {fig=q2-03-barrier width=1 interactive=tnl-barrier}
Above: a barrier of $U_0 = \qty{2.0}{eV}$ and $a = \qty{0.30}{nm}$, electrons of $E = \qty{1.0}{eV}$, and the three waves outside. Below: the density, with $|A|^2 = 1$. Behind the barrier it is $T = 0.169$. In the moving figure, change the energy, the height and the width, and watch $T$.
:::

Inside the barrier the solutions are $e^{-\kappa x}$ and $e^{\kappa x}$, with the $\kappa$ of @eq:tnl-kappa. This time the growing one may stay, because the barrier ends before it gets large. That makes four unknown amplitudes, and two conditions at each edge.

The speed is the same on both sides, so the transmission probability is
$$ T = \frac{|F|^2}{|A|^2} . $$

## Start from the far side

Four equations look like a long calculation. It gets short if we begin where the wave is simplest: behind the barrier, with one wave. From there we go back to the front.

::: derivation der:tnl-barrier (The exact transmission)
At $x = a$ let $\psi$ have the value $\psi_a$. There the wave behind the barrier has the slope $ik_1\psi_a$. Inside, a solution with this value and this slope is
$$ \psi = \psi_a\left[\cosh\kappa(a - x) - \frac{ik_1}{\kappa}\sinh\kappa(a - x)\right] . $$
You can check it: at $x = a$ the bracket is 1, and its slope is $ik_1$. Both functions solve $\psi'' = \kappa^2\psi$, and no other solution fits.

Now go to the front edge. At $x = 0$ the wave in front has the value $A + B$ and the slope $ik_1(A - B)$. So
$$ A + B = \psi_a\left[\cosh\kappa a - \frac{ik_1}{\kappa}\sinh\kappa a\right] , \qquad A - B = \psi_a\left[\cosh\kappa a + \frac{i\kappa}{k_1}\sinh\kappa a\right] . $$
Half of the sum gives $A$, and half of the difference gives $B$:
$$ A = \psi_a\left[\cosh\kappa a + \frac i2\left(\frac{\kappa}{k_1} - \frac{k_1}{\kappa}\right)\sinh\kappa a\right] , \qquad B = -\psi_a\,\frac i2\left(\frac{\kappa}{k_1} + \frac{k_1}{\kappa}\right)\sinh\kappa a . $$
We need the squares of the absolute values. With $\cosh^2 = 1 + \sinh^2$ the first one becomes
$$ \frac{|A|^2}{|\psi_a|^2} = 1 + \frac14\left(\frac{\kappa}{k_1} + \frac{k_1}{\kappa}\right)^2\sinh^2\kappa a , $$
and the second one is the same without the 1. The bracket is $(\kappa^2 + k_1^2)/(k_1\kappa)$. With $\kappa^2 \propto U_0 - E$ and $k_1^2 \propto E$, its square is $U_0^2/[E(U_0 - E)]$.
:::

The wave behind has the same size everywhere, $|F|^2 = |\psi_a|^2$. So we have both probabilities. The transmission is
$$ T = \left[1 + \frac{U_0^2}{4E(U_0 - E)}\sinh^2\kappa a\right]^{-1} . $$ {#eq:tnl-barrier}
The derivation also gives $|A|^2 = |F|^2 + |B|^2$, and this is $R + T = 1$ again.

@fig:tnl-barrier shows a small riddle. Inside the barrier the density falls from 1.83 to 0.17, and yet the beam is steady. Do electrons get lost on the way? None does. The same current passes each place in the barrier. The falling and the growing part together carry it, although each of them has no current by itself. Where many electrons are, nearly as many go back as go forward.

## The short form

For most barriers $\kappa a$ is larger than 1. Then $\sinh\kappa a \approx \frac12e^{\kappa a}$, and the 1 in the bracket is too small to matter. What remains is
$$ T \approx 16\,\frac{E}{U_0}\left(1 - \frac{E}{U_0}\right)e^{-2\kappa a} . $$ {#eq:tnl-thick}
Its error is at most about $2e^{-2\kappa a}$ of the result. So the short form is good to 4 % as soon as $\kappa a$ is 2.

The factor in front is at most 4. The exponential function does the real work: $2\kappa a$ is the thickness of the barrier counted in the depths $1/(2\kappa)$ of the last section.

::: example ex:tnl-barrier (One electron in 42)
Electrons of $\qty{1.0}{eV}$ meet a barrier of $U_0 = \qty{2.0}{eV}$ and $a = \qty{0.50}{nm}$. How many get through? The beam carries $\qty{1.0}{nA}$.

With $m = \const{m_e}$ and $U_0 - E = \qty{1.0}{eV}$, $\kappa = \qty{5.123e9}{m^{-1}}$ and $\kappa a = 2.562$. Then $\sinh^2\kappa a = 41.5$. The fraction in front of it is $4/4 = 1$. So
$$ T = \frac{1}{1 + 41.5} = 0.0235 , $$
one electron in 42. The short form gives $4e^{-5.123} = 0.0238$, larger by 1.2 %.

A current of $\qty{1.0}{nA}$ is $6.2 \times 10^9$ electrons a second. Of these, $1.5 \times 10^8$ come out behind the barrier each second. A ball with half of the energy that it needs never gets over.
:::

Behind the barrier the electrons still have $\qty{1.0}{eV}$. They are fewer, and none of them is slower. The state has one energy at all places, and nothing in the barrier takes energy away.

How does $T$ change with the thickness? @tbl:tnl-width has the answer, and @fig:tnl-barrier-graphs shows it. Each $\qty{0.1}{nm}$ more makes $T$ almost three times smaller. In a barrier of twice the thickness, $T$ is not half as large: it drops from 0.0235 to 0.000142. Of 10 000 electrons 235 pass the first barrier, and one or two pass the second.

| $a$ in nm | $T$, exact | $T$, short form |
| --- | --- | --- |
| 0.1 | 0.777 | 1.44 |
| 0.2 | 0.404 | 0.515 |
| 0.3 | 0.169 | 0.185 |
| 0.5 | 0.0235 | 0.0238 |
| 1.0 | $1.42 \times 10^{-4}$ | $1.42 \times 10^{-4}$ |
| 2.0 | $5.0 \times 10^{-9}$ | $5.0 \times 10^{-9}$ |

: Electrons of $\qty{1.0}{eV}$ at a barrier of $\qty{2.0}{eV}$. For a thin barrier the short form is wrong, and can even be larger than 1. {#tbl:tnl-width}

::: figure fig:tnl-barrier-graphs {fig=q2-03-barrier-graphs width=1}
Transmission through a barrier of $\qty{2.0}{eV}$, on a logarithmic scale. (a) Against the energy, exact (solid) and in the short form (dashed). The dot is @ex:tnl-barrier. Close to the top $\kappa a$ is small, and the short form fails. (b) Against the thickness at $E = \qty{1.0}{eV}$, for an electron (e) and a proton (p).
:::

## Why walls hold

Now send protons of the same energy at the same barrier. A proton is 1836 times as heavy, so $\kappa$ is 42.9 times larger. For $\qty{0.50}{nm}$ the exponent $2\kappa a$ grows from 5.12 to 220, and
$$ T \approx 4e^{-220} \approx 2 \times 10^{-95} . $$
Let as many protons arrive each second as electrons in our beam, and let the beam run since the start of the universe, 13.8 billion years. About $3 \times 10^{27}$ protons have come. The chance that a single one is through is about 1 in $10^{67}$.

That is why tunnelling is part of the daily life of electrons and hardly ever shows in heavier things. An electron crosses the space between two atoms with ease. A proton can only do it over a few hundredths of a nanometre, as in @exr:tnl-hydrogen. A grain of sand never does.

The exponent also explains why small changes matter so much. It contains the thickness, and the root of the mass and of the missing energy $U_0 - E$. When the exponent is large, a few per cent more or less in any of these make a large factor. In Section 6 the exponent for the thorium in the drawer is far larger than for polonium 212.

::: check chk:tnl-barrier
1. Electrons are $\qty{1.0}{eV}$ below the top of a thick barrier. How much thicker must it be so that ten times fewer get through?
2. Behind a barrier the wave has 0.15 of the amplitude of the incoming wave. The electrons came with $\qty{0.80}{eV}$. Find $T$, and the energy of the electrons behind the barrier.
3. For $E = U_0/2$ and $\kappa a = 0.5$ the short form gives 1.47. Why is this impossible? Find the right value.
:::
