---
title: Energy and rest energy
---

@sec:emc-momentum found the momentum that a collision conserves in every frame. The energy that goes with it follows from Newton's second law in the form $\mathbf{F} = d\mathbf{p}/dt$. The work that a force does on a body is the kinetic energy that the body gains.

## Kinetic energy from work

A force $F$ along $x$ acts on a body that starts at rest. In each short step $dx$ it does the work $F\,dx$, and the kinetic energy $K$ grows by that much.

::: derivation der:emc-kinetic (The kinetic energy)
Write the force as $dp/dt$, and use $dx/dt = u$:

$$
dK = F\,dx = \frac{dp}{dt}\,dx = u\,dp .
$$

Sum the steps from rest to the speed $u$. The product rule gives $d(pu) = u\,dp + p\,du$, so

$$
K = \int_0^p u\,dp = pu - \int_0^u p\,du .
$$

Put in $p = \gamma_u m u$ from @eq:emc-momentum. The last integral is

$$
\int_0^u \frac{m u\,du}{\sqrt{1 - u^2/c^2}} = \left[ -mc^2 \sqrt{1 - u^2/c^2} \right]_0^u = mc^2 - \frac{mc^2}{\gamma_u} .
$$

So $K = \gamma_u m u^2 + mc^2/\gamma_u - mc^2$. In the middle term write $1/\gamma_u = \gamma_u(1 - u^2/c^2)$. The first two terms then add up to $\gamma_u m\,(u^2 + c^2 - u^2) = \gamma_u mc^2$, and

$$
K = (\gamma_u - 1)\,mc^2 .
$$ {#eq:emc-kinetic}
:::

The electron of the Predict question has $K = \qty{10}{MeV}$ and $mc^2 = \qty{0.51100}{MeV}$. By @eq:emc-kinetic its Lorentz factor is $\gamma_u = 1 + 10/0.51100 = 20.570$. Its speed is $u/c = \sqrt{1 - 1/\gamma_u^2} = 0.99882$, about 354 km/s below $c$. Newton's answer, $6.26c$, is more than six times too large.

At low speed the binomial expansion gives $\gamma_u - 1 = \tfrac{1}{2}\beta_u^2 + \tfrac{3}{8}\beta_u^4 + \dots$, so

$$
K = \tfrac{1}{2}mu^2 + \tfrac{3}{8}\,\frac{mu^4}{c^2} + \dots
$$ {#eq:emc-k-series}

The first term is Newton's kinetic energy. The second term is $\tfrac{3}{4}\beta_u^2$ times the first. For a rifle bullet at \qty{1000}{m/s}, $\beta_u = 3.34 \times 10^{-6}$ and $\tfrac{3}{4}\beta_u^2 = 8.3 \times 10^{-12}$, one part in $1.2 \times 10^{11}$. At $0.1c$ the true kinetic energy exceeds Newton's by 0.76%, at $0.5c$ by 24%, and at $0.9c$ it is 3.2 times as large. @fig:emc-curves draws the momentum and the kinetic energy against the speed, with Newton's curves dashed.

::: figure fig:emc-curves {fig=r1-08-curves width=1}
The momentum and the kinetic energy of a body against its speed $\beta_u = u/c$. (a) The momentum $p/mc = \beta_u\gamma_u$, solid, and Newton's $\beta_u$, dashed. At $0.6c$ they are 0.75 and 0.6. (b) The kinetic energy $K/mc^2 = \gamma_u - 1$, solid, and Newton's $\tfrac{1}{2}\beta_u^2$, dashed. At $0.8c$ they are 0.67 and 0.32. The solid curves rise without bound as the speed nears $c$, shown by the dotted line.
:::

## Rest energy

The kinetic energy is the energy $\gamma_u mc^2$ less the constant $mc^2$. Call the first the energy of the body:

$$
E = \gamma_u mc^2 = K + mc^2 .
$$ {#eq:emc-energy}

The energy $E$ is the time part of the four-momentum, times $c$ (@eq:fvc-p-energy). At rest it is the rest energy $E_0 = mc^2$. For a particle, $mc^2$ might seem a constant that bookkeeping adds and that no experiment can see. A second collision shows that it is more than that.

::: derivation der:emc-sticky (Two lumps that stick)
In the frame $S$ two equal lumps of mass $m$ move along $x$ at $+u$ and $-u$. They meet and stick, and form one lump at rest, of mass $M$.

Watch the same collision from a frame $S'$ that moves at the speed $w$ along $y$. In $S'$ the final lump moves along $-y'$ at the speed $w$. Each small lump moves along $-y'$ at $w$ too, and across at $\pm u/\gamma_w$. This is @eq:lrt-add-across with the roles of $x$ and $y$ swapped. As in @der:emc-momentum, the Lorentz factor of each small lump in $S'$ is $\gamma_w\gamma_u$.

The momentum along $y'$ is conserved in $S'$. Before the collision it is $-2\gamma_w\gamma_u m w$, and after it is $-\gamma_w M w$. So

$$
M = 2\gamma_u m .
$$ {#eq:emc-sticky}
:::

The lump has more mass than its two parts. Multiply @eq:emc-sticky by $c^2$:

$$
Mc^2 = 2mc^2 + 2(\gamma_u - 1)\,mc^2 = 2mc^2 + K ,
$$

where $K$ is the kinetic energy of the two lumps before they met. The kinetic energy has not gone. It heats the lump, and the warm lump has more mass by $K/c^2$.

This is the **mass-energy equivalence**: the mass of a body is its rest energy divided by $c^2$, $m = E_0/c^2$. A body at rest that takes in the energy $\Delta E$, as heat, as the energy of a stretched spring or as the energy of a chemical bond, gains the mass $\Delta E/c^2$. A body that gives off energy loses mass. Einstein found this in 1905 from a body that sends out light [@einstein1905e]. A nucleus that captures a neutron sends out gamma rays, and its mass drops by their energy divided by $c^2$ to about 4 parts in 10 million [@rainville2005].

The $m$ in the momentum, the energy and the four-momentum is the mass in the frame in which the body rests. Every frame agrees on it, since it is the norm of the four-momentum divided by $c$ (@eq:fvc-p-norm). This number is the **invariant mass of a particle**. Some older books call $\gamma_u m$ the "relativistic mass", which grows with the speed. This book does not use that name, since $\gamma_u m$ is the energy divided by $c^2$ and needs no second name [@okun1989].

::: example ex:emc-sun (The Sun gets lighter)
The Sun sends out $\qty{3.828e26}{W}$. How much mass does it lose each second and each year? How much has it lost in 4.57 billion years, if it always shone as brightly as today?

*Solution.* Each second the Sun loses the mass $\qty{3.828e26}{J}/c^2 = \qty{3.828e26}{J}/(\qty{8.988e16}{m^2/s^2}) = \qty{4.259e9}{kg}$. A year has $\qty{3.156e7}{s}$, so in a year it loses $\qty{1.344e17}{kg}$. Over 4.57 billion years this comes to $\qty{6.14e26}{kg}$. The Earth has $\qty{5.97e24}{kg}$, so the Sun has lost 103 masses of the Earth. That is $3.1 \times 10^{-4}$ of the mass of the Sun, $\qty{1.99e30}{kg}$.

*Check.* The young Sun was fainter than it is today, so the true loss is somewhat less. This does not change the conclusion: the Sun has burnt less than one part in a thousand of its mass.
:::

::: example ex:emc-battery (A charged phone)
A phone battery is labelled 5000 milliampere hours, which is a charge of \qty{18000}{C}, at \qty{3.85}{V}. How much mass does it gain when it is charged from empty to full?

*Solution.* One milliampere hour is \qty{3.6}{C}, which gives the charge. The energy is the charge times the voltage, $\qty{18000}{C} \times \qty{3.85}{V} = \qty{69300}{J}$. The gain in mass is $\qty{69300}{J}/c^2 = \qty{7.7e-13}{kg}$, less than a nanogram.

*Check.* The battery has a mass of about \qty{70}{g}. The gain is one part in $9 \times 10^{10}$ of it, far below what any balance can weigh. A chemical reaction changes the mass by the same rule as a nuclear one, but by a part that is a million times smaller.
:::

::: check chk:emc-energy
1. Find the kinetic energy of an electron at $0.8c$ in MeV, and the value Newton would give.
2. At what speed is the kinetic energy of a body equal to its rest energy?
3. A toy spring is pressed and stores \qty{1}{J}. By how much does its mass grow?
4. Is a cup of hot tea heavier than the same cup when it has cooled?
:::
