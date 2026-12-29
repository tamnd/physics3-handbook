---
title: A weak and a strong magnetic field
---

In Q1 a magnetic field split a line into three (@eq:stg-zeeman-levels). Most lines do not obey. The yellow lines of sodium split into four and six parts, and for more than twenty-five years nobody knew why. Now you have all the pieces: an orbit with one kind of magnetism, a spin with another, and a coupling between them. In a field $B$ along $z$ the small term is
$$ \hat{H}' = \xi\,\frac{\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}}{\hbar^2} + \frac{\mu_\mathrm{B}B}{\hbar}\,\bigl(\hat{L}_z + 2\hat{S}_z\bigr) . $$ {#eq:ptb-zeeman}
The number 2 is the g-factor of the spin. The energy $\xi$ is the strength of the coupling. For 2p in hydrogen it is $\qty{30.2}{\micro eV}$, two thirds of the splitting. There are two easy cases, and one in between.

## A weak field

If $\mu_\mathrm{B}B$ is much smaller than $\xi$, the coupling comes first. The right states have sharp $j$ and $m_j$, and the field is a small term on top. Each level splits into $2j + 1$ lines at equal distances:
$$ \Delta E = g_j\,m_j\,\mu_\mathrm{B}B . $$ {#eq:ptb-weak}
How large is the number $g_j$? For 2p you can find it without an integral.

::: example ex:ptb-lande (Two numbers from two easy states)
Find $g_j$ for $2\mathrm{p}_{3/2}$ and $2\mathrm{p}_{1/2}$.

*The top state.* In $j = \frac32$, $m_j = \frac32$ both arrows point up, $m_l = 1$ and $m_s = \frac12$. The field gives $(1 + 2 \times \frac12)\,\mu_\mathrm{B}B = 2\mu_\mathrm{B}B$. This must be $\frac32g_{3/2}\,\mu_\mathrm{B}B$, so $g_{3/2} = \frac43$.

*The states with $m_j = \frac12$.* There are two of them, one from each $j$. They are mixtures of $m_l = 1$ with the spin down and $m_l = 0$ with the spin up. The field gives these two the shifts $0$ and $1$, in units of $\mu_\mathrm{B}B$. The sum of the diagonal of a table is the same in every basis. So $\frac12g_{3/2} + \frac12g_{1/2} = 0 + 1$, and $g_{1/2} = \frac23$.

*Compare.* For $2\mathrm{s}_{1/2}$ only the spin counts, and $g = 2$.
:::

The three levels of $n = 2$ have three different numbers: $2$, $\frac43$ and $\frac23$. So the lines between two levels no longer fall on top of each other. This is why the pattern has more than three lines. It was called the anomalous Zeeman effect, and it led Uhlenbeck and Goudsmit to the spin [@uhlenbeck1926].

## A strong field

If $\mu_\mathrm{B}B$ is much larger than $\xi$, the field comes first. It tears the two arrows apart, and each one keeps its own component along $z$. The right states have sharp $m_l$ and $m_s$, and
$$ \Delta E = (m_l + 2m_s)\,\mu_\mathrm{B}B + \xi\,m_l\,m_s . $$ {#eq:ptb-strong}
The last term is the mean value of the coupling, now the smaller partner. A state with six settings gives five lines here, because $m_l = 1$ with the spin down and $m_l = -1$ with the spin up nearly meet.

## In between

In between neither term is small beside the other. But $\hat{J}_z$ commutes with both, so only states with the same $m_j$ can mix. The table of six rows falls into blocks of one and two rows, and you can solve it exactly. @fig:ptb-zeeman shows the result.

::: figure fig:ptb-zeeman {fig=q2-11-zeeman width=1}
The six states of 2p in hydrogen against the magnetic field. The red dashed lines are the approximation for a weak field on the left and the one for a strong field on the right. The vertical dashed line marks the field $\qty{0.52}{T}$.
:::

Where does the change happen? Set $\mu_\mathrm{B}B = \xi$, and you get $B = \qty{0.52}{T}$. This is the inner field of the last section. It makes sense: the outer field wins when it is stronger than the field of the proton's current. In heavy atoms the inner field is much stronger, since the electron dives close to a large charge. For the level 3p of sodium it is about $\qty{25}{T}$. So in every normal magnet sodium is in a weak field, while hydrogen is in between.

::: check chk:ptb-zeeman
1. Into how many lines does $2\mathrm{p}_{3/2}$ split in a weak field? How far apart are they in $\qty{10}{mT}$?
2. How many different energies has 2p in a strong field, if you leave out $\xi$ completely?
3. Two curves in @fig:ptb-zeeman are straight lines from beginning to end. Which states are they, and why?
:::
