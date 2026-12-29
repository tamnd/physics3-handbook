---
title: Hydrogen in an electric field
---

In 1913 Johannes Stark sent hydrogen through a strong electric field and photographed its blue-green line. It had split into several parts [@stark1913]. The splitting grew in proportion to the field. But the field first has to pull the atom into a dipole. So the shift should grow with the *square* of the field, as you saw in Section 3. Who is right?

## Four states, one table

Both are right, for different levels. The ground state has its level for itself. The level $n = 2$ has four states, and they can mix without paying anything. (The spin doubles this number, but the electric field does not touch it.)

The small term is $e\mathcal{E}z$ (@eq:ptb-field). Write its table for the states 2s, 2p with $m_l = 0$, 2p with $m_l = 1$ and 2p with $m_l = -1$. It has 16 entries. Most of them are zero, and you can see it before you calculate:

- $z$ commutes with $\hat{L}_z$. So by @eq:ptb-symmetry only states with the same $m_l$ are connected.
- $z$ changes its sign when all places go to the other side of the proton. The states 2s and 2p have a definite [[parity]]. If both states have the same one, the product is antisymmetric and its integral is zero. So all entries on the diagonal vanish, and those between 2p and 2p too.

One pair is left: 2s and 2p with $m_l = 0$.

::: derivation der:ptb-stark (The one integral)
With $\rho = r/a_0$ the two functions are
$$ \psi_{2\mathrm{s}} = \frac{(2 - \rho)\,e^{-\rho/2}}{\sqrt{32\pi a_0^3}} , \qquad \psi_{2\mathrm{p}} = \frac{\rho\cos\theta\;e^{-\rho/2}}{\sqrt{32\pi a_0^3}} . $$
Multiply them with $z = a_0\,\rho\cos\theta$ and integrate over all space. The angles give $\int\cos^2\theta\,\mathrm{d}\Omega = \frac{4\pi}{3}$. What remains is
$$ \langle2\mathrm{s}\rvert z\lvert2\mathrm{p}\rangle = \frac{a_0}{32\pi}\cdot\frac{4\pi}{3}\int_0^\infty(2 - \rho)\,\rho^4e^{-\rho}\,\mathrm{d}\rho = \frac{a_0}{24}\,(2 \times 24 - 120) = -3a_0 . $$
:::

So the whole table is
$$ \begin{pmatrix} 0 & -3ea_0\mathcal{E} & 0 & 0 \\ -3ea_0\mathcal{E} & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix} . $$ {#eq:ptb-stark-table}
The two states with $m_l = \pm1$ do not move. The block of the other two has the eigenvalues
$$ E^{(1)} = \pm3\,e\,a_0\,\mathcal{E} . $$ {#eq:ptb-stark}
The level splits into three, with the distances $3ea_0\mathcal{E}$, @fig:ptb-stark-levels. The splitting of the lines of an atom in an electric field is the **Stark effect**.

::: figure fig:ptb-stark-levels {fig=q2-11-stark-levels width=1}
The levels of hydrogen against the electric field. (a) $n = 2$ splits into three, and two states stay together in the middle. (b) $n = 1$ goes down with the square of the field. Its scale is 100 000 times finer. The fine structure is left out.
:::

## Lopsided clouds

The right states are the sum and the difference, $(\lvert2\mathrm{s}\rangle \mp \lvert2\mathrm{p}\rangle)/\sqrt2$. What do they look like? In 2s the function has the same sign on both sides of the proton. In 2p it has opposite signs. So in the sum they add up on one side and cancel on the other, @fig:ptb-stark-clouds. The mean of $z$ is $\pm3a_0$. The cloud sits next to the proton, and not around it.

::: figure fig:ptb-stark-clouds {fig=q2-11-stark-clouds width=1}
The densities of the four right states of $n = 2$ in a field that points up, in a plane through the proton. (a) The state that goes down in energy. The electron is below the proton. (b) The state that goes up. (c) The two states with $m_l = \pm1$ look alike and do not move.
:::

Such a cloud is a dipole of the size $3ea_0$, and it is there at full strength even in a weak field. The field does not have to make it. It only has to choose between states that cost the same. This is why the shift is proportional to the field.

Does this mean that a hydrogen atom has a dipole moment? In the ground state it does not. For $n = 2$ you could build a state with one. But if you make an atom with $n = 2$ without a field, no direction is preferred, and there is no dipole in the mean.

::: example ex:ptb-stark (Two shifts in one field)
A hydrogen atom is in a field of $\qty{1.0e7}{V/m}$, as in Stark's experiment. Compare the shifts of $n = 2$ and $n = 1$.

*$n = 2$.* $3ea_0\mathcal{E} = 3 \times \qty{5.29e-11}{m} \times \qty{1.0e7}{V/m} \times e = \qty{1.59}{meV}$.

*$n = 1$.* From Section 3 the ground state goes down by $\qty{23}{neV}$.

*Compare.* The ratio is almost 70 000. The first number needs only the field. The second one needs the field twice: once to make the dipole and once to pull at it.

*Look at the light.* The line from $n = 2$ to $n = 1$ lies at $\qty{10.2}{eV}$. It splits into three lines, $\qty{1.59}{meV}$ apart. In wavelength this is $\qty{0.019}{nm}$.
:::

For the higher levels the result is similar. The shifts are $\frac32\,n\,k\,ea_0\mathcal{E}$, where $k$ runs from $-(n - 1)$ to $n - 1$ [@schrodinger1926d]. For $n = 4$ the outer states move by $18\,ea_0\mathcal{E}$, six times as far as for $n = 2$. So Stark's blue-green line, from $n = 4$ to $n = 2$, splits into many parts. Erwin Schrödinger invented his perturbation theory in 1926 to calculate exactly this. Large atoms with $n = 50$ feel fields of far less than one volt per metre, and they are used today as sensors.

There is a limit from below, too. The four states share a level only as long as you do not look too closely. The next section shows that they are split by up to $\qty{45}{\micro eV}$. The field must do much more than this, so it has to be well above $\qty{3e5}{V/m}$. In a weaker field you must first take the finer splitting into account.

::: check chk:ptb-stark
1. How large is the splitting of $n = 2$ in a field of $\qty{2e6}{V/m}$?
2. For sodium the levels 3s and 3p lie $\qty{2.1}{eV}$ apart. Does the ground state shift with $\mathcal{E}$ or with $\mathcal{E}^2$?
3. Into how many levels does $n = 3$ split? How many states are in the middle one? Count with the rule $\frac32nk$, and use that $k$ and the number of states follow the pattern 1, 2, 3, 2, 1.
:::
