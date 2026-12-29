---
title: Solutions
---

## Check yourself

::: answer chk:ptb-small
1. For a term whose size depends on the place in such a way that the densities of the levels matter. A bump in the middle lifts the levels 1 and 3 and hardly the level 2.
2. No. Here $E_1 = \qty{3.8}{meV}$, and the next level is only $\qty{11}{meV}$ away. The step is more than four times as high.
3. Better. The levels move apart like $1/L^2$, so the same step is smaller compared with their distance.
:::

::: answer chk:ptb-first
1. Zero, because the density of every state is symmetric.
2. The third one. Its state has a node at $x = \frac13L$.
3. With the amplitude $0.02/0.50 = 0.04$. You find it in $0.04^2 = 0.0016$ of all cases, that is, 16 times in 10 000.
:::

::: answer chk:ptb-second
1. Only states with an even $n$ are connected with the state 3. The level 2 pushes it up. The levels 4, 6 and so on push it down. The sum is negative, so those above are stronger.
2. Each one moves by $W^2/D = 0.01/2.0 = \qty{5.0}{meV}$. Exact is $\sqrt{1 + 0.01} - 1 = \qty{4.99}{meV}$.
3. By $4 \times 23 = \qty{93}{neV}$ (without rounding). It stays the same, because the shift depends on $\mathcal{E}^2$. Only the dipole turns round.
:::

::: answer chk:ptb-test
1. By $\frac34 \times 0.001 \times 25 = 0.019$, in units of $\hbar\omega$.
2. After the ninth or tenth term. The error is about 0.0004.
3. No. The ground state always goes down in second order.
:::

::: answer chk:ptb-degenerate
1. The shifts are $+3$ and $-\qty{3}{meV}$. The states are $(\lvert1\rangle + \lvert2\rangle)/\sqrt2$ and $(\lvert1\rangle - \lvert2\rangle)/\sqrt2$.
2. Nothing. Both patterns have a node line through the middle.
3. No. All states move by the same amount, and every mixture is right.
:::

::: answer chk:ptb-stark
1. $3ea_0\mathcal{E} = \qty{0.32}{meV}$. So the three levels lie $\qty{0.32}{meV}$ apart.
2. With $\mathcal{E}^2$. The level 3s has no partner at the same energy.
3. Into five levels. The middle one has three states.
:::

::: answer chk:ptb-fine
1. $j = \frac52$ with 6 states and $j = \frac72$ with 8 states. Together they are 14, and this is $2 \times (2l + 1)$ for $l = 3$.
2. Into three, with $j = \frac12$, $\frac32$ and $\frac52$. The one with $j = \frac52$ lies highest.
3. By $Z^4 = 16$.
:::

::: answer chk:ptb-zeeman
1. Into four. The distance is $\frac43\mu_\mathrm{B}B = \qty{0.77}{\micro eV}$, which is $\qty{187}{MHz}$.
2. Five: $m_l + 2m_s$ takes the values 2, 1, 0, $-1$ and $-2$, and the 0 comes twice.
3. The states with $m_j = \frac32$ and $m_j = -\frac32$. There is only one state with each of these numbers, so there is no partner to mix with.
:::

::: answer chk:ptb-lab
1. With the speed only it is $0.2163 \times (0.4 - 0.25) = \qty{0.0324}{cm^{-1}}$. With both it is $0.2163 \times (0.3333 - 0.25) = \qty{0.0180}{cm^{-1}}$.
2. By about $\qty{0.0004}{nm}$. The wavelength is too small.
3. Again $-\qty{1.04}{GHz}$, because the cause lies in the level 2s.
:::

## Exercises

::: answer exr:ptb-tilt
(a) $\qty{0.050}{eV}$ for both. (b) 0.064; yes. (c) About $-\qty{1.1}{meV}$.
:::

::: solution exr:ptb-tilt
(a) The density of every state is symmetric about the middle. So the mean height of the floor is the height in the middle, $\qty{0.050}{eV}$, for $n = 1$ and for $n = 7$.

(b) $E_1 = \qty{0.376}{eV}/4 = \qty{0.094}{eV}$ and $E_2 - E_1 = 3E_1 = \qty{0.282}{eV}$. The amplitude is $-\qty{0.018}{eV}/(-\qty{0.282}{eV}) = 0.064$. This is well below 1, so the slope is a small term.

(c) The level 2 gives $-(\qty{0.018}{eV})^2/\qty{0.282}{eV} = -\qty{1.1}{meV}$. The other levels add little. This is 2 percent of the first order.
:::

::: answer exr:ptb-find-bump
(a) $x = 0.2$, 0.4, 0.6 or $0.8\,L$. (b) 0.2 or $0.8\,L$. (c) $\qty{0.10}{eV}$. (d) No.
:::

::: solution exr:ptb-find-bump
(a) The level 5 does not move, so its state has a node at the bump. The nodes inside the box are at $x/L = 0.2$, 0.4, 0.6 and 0.8. (The walls are nodes too, but no bump there would lift any level.)

(b) The shifts go like $\sin^2(n\pi x/L)$. In the figure they are $\qty{3.5}{meV}$ for $n = 1$ and $\qty{9.0}{meV}$ for $n = 2$. At $x = 0.2\,L$ the two squares are 0.35 and 0.90, which fits. At $x = 0.4\,L$ they would be 0.90 and 0.35. So the bump is at 0.2 or at $0.8\,L$.

(c) For a narrow bump the shift is $V\,b\cdot\frac2L\sin^2(n\pi x/L)$. So $\qty{3.5}{meV} = V \times 0.05 \times 2 \times 0.35$, and $V = \qty{0.10}{eV}$.

(d) No. All densities of the box are symmetric about the middle. In first order the place $x$ and the place $L - x$ give the same shifts for every level. By the symmetry of the box this holds in all orders. You would have to break the symmetry, for instance with a sloping floor.
:::

::: hint exr:ptb-nucleus
In (b) take $|\psi(0)|^2$ out of the integral, and add up shells of the volume $4\pi r^2\,\mathrm{d}r$ from the middle to $r_\mathrm{p}$. For the second form use $|\psi(0)|^2 = 1/(\pi n^3a_0^3)$. In (d) look at how the shift depends on $E_\mathrm{R}$ and on $a_0$.
:::

::: answer exr:ptb-nucleus
(c) $\qty{4.6e-9}{eV}$ or $\qty{1.1}{MHz}$. (d) $\qty{3.7}{meV}$. (e) By 10 percent, $\qty{0.36}{meV}$.
:::

::: solution exr:ptb-nucleus
(a) Outside the shell nothing changes. Inside, the potential energy is $-e^2/4\pi\varepsilon_0r_\mathrm{p}$ and not $-e^2/4\pi\varepsilon_0r$. So for $r < r_\mathrm{p}$
$$ \hat{H}' = \frac{e^2}{4\pi\varepsilon_0}\left(\frac1r - \frac{1}{r_\mathrm{p}}\right) . $$
It is positive: the attraction is weaker than that of a point.

(b) Take $|\psi(0)|^2$ out of the integral. With shells of the volume $4\pi r^2\mathrm{d}r$,
$$ E^{(1)} = \frac{e^2}{\varepsilon_0}\,|\psi(0)|^2\int_0^{r_\mathrm{p}}\left(r - \frac{r^2}{r_\mathrm{p}}\right)\mathrm{d}r = \frac{e^2}{\varepsilon_0}\,|\psi(0)|^2\,\frac{r_\mathrm{p}^2}{6} . $$
With $|\psi(0)|^2 = 1/(\pi n^3a_0^3)$ and $e^2 = 8\pi\varepsilon_0a_0E_\mathrm{R}$ the second form follows.

(c) $\frac43 \times \qty{13.6}{eV} \times (0.84 \times 10^{-15}/5.29 \times 10^{-11})^2 = \qty{4.6e-9}{eV}$. Divided by $h$ this is $\qty{1.1}{MHz}$. The rest of the ground state in the lab was about $\qty{8}{GHz}$, seven thousand times more. The size of the proton is not the reason.

(d) The ratio $r_\mathrm{p}/a$ grows by 186, and $E_\mathrm{R}$ too. So the shift grows by $186^3 = 6.4 \times 10^6$. With $n = 2$ there is a factor $\frac18$. The result is $\qty{3.7}{meV}$.

(e) The shift goes with $r_\mathrm{p}^2$, and $(0.88/0.84)^2 = 1.10$. So it would be 10 percent larger, by $\qty{0.36}{meV}$. In ordinary hydrogen the same question is about $\qty{0.1}{MHz}$ in the 1s level. The muon makes the effect of the proton's size so large that it cannot be missed.
:::

::: answer exr:ptb-cross
(a) $\qty{0.40}{GHz}$. (b) $\qty{4.0}{GHz}$; $\qty{0.040}{GHz}$, exact 0.0396. (c) Between about 0.2 and $\qty{0.4}{T}$. (d) The sum and the difference with equal shares.
:::

::: solution exr:ptb-cross
(a) At the crossing point $D = 0$, and the distance of the levels is $2W$. The figure shows $\qty{0.80}{GHz}$ there, at $\qty{0.30}{T}$. So $W = \qty{0.40}{GHz}$.

(b) The straight lines are at $+2.0$ and $-\qty{2.0}{GHz}$, so $D = \qty{4.0}{GHz}$. The push is $W^2/D = 0.16/4.0 = \qty{0.040}{GHz}$. Exact is $\sqrt{2.0^2 + 0.4^2} - 2.0 = \qty{0.0396}{GHz}$.

(c) Where $W/D$ is not small. At 0.2 and at $\qty{0.4}{T}$ the distance is $\qty{2.0}{GHz}$, and $W/D = 0.2$. Closer to the middle the second order gets wrong quickly, and at $\qty{0.30}{T}$ it gives no number at all.

(d) There the two old states share a level. The right states are $(\lvert1\rangle \pm \lvert2\rangle)/\sqrt2$, and each old state is found in half of the cases.
:::

::: answer exr:ptb-spring-field
(c) The parabola moves by $F/m\omega^2$ and goes down by $F^2/2m\omega^2$. (d) They are all zero.
:::

::: solution exr:ptb-spring-field
(a) The first order is $-F\langle x\rangle$. The densities of the spring are symmetric, so $\langle x\rangle = 0$.

(b) By @eq:qho-neighbours $x$ connects the state $n$ only with $n + 1$ and $n - 1$. The squares are $\frac12x_0^2(n + 1)$ and $\frac12x_0^2n$. The denominators are $-\hbar\omega$ and $+\hbar\omega$. So
$$ E_n^{(2)} = \frac{F^2x_0^2}{2\hbar\omega}\,\bigl[-(n + 1) + n\bigr] = -\frac{F^2x_0^2}{2\hbar\omega} = -\frac{F^2}{2m\omega^2} , $$
since $x_0^2 = \hbar/m\omega$.

(c) $\frac12m\omega^2x^2 - Fx = \frac12m\omega^2\left(x - \frac{F}{m\omega^2}\right)^2 - \frac{F^2}{2m\omega^2}$. This is the same spring at another place, and all levels are lower by $F^2/2m\omega^2$.

(d) The exact shift is the one of second order. So all higher orders are zero. Here the series ends, which is a rare piece of luck.
:::

::: hint exr:ptb-exact-cloud
For (a) write $\chi = f\,\psi_{1\mathrm{s}}$. Then $\nabla^2(f\psi)$ has three terms, and the one with $\nabla^2\psi$ cancels against the potential and $E_1$. Use $\nabla^2z = 0$ and $\nabla^2(zr) = 4z/r$.
:::

::: answer exr:ptb-exact-cloud
(b) $E^{(2)} = -\frac98e^2\mathcal{E}^2a_0^2/E_\mathrm{R}$. (c) $\qty{7.42e-41}{C.m^2/V}$. (d) About two thirds.
:::

::: solution exr:ptb-exact-cloud
(a) Write $\chi = f\,\psi$ with $\psi = \psi_{1\mathrm{s}}$. The terms with $\nabla^2\psi$, $U$ and $E_1$ cancel, because $\psi$ solves the old equation. What remains is
$$ (\hat{H}_0 - E_1)\,f\psi = -\frac{\hbar^2}{2m}\left(\psi\,\nabla^2f + 2\,\nabla f\cdot\nabla\psi\right) . $$
The slope of $\psi$ points inwards, $\nabla\psi = -\psi/a_0$ along $r$. Take $f = z(1 + r/2a_0)$. Then $\nabla^2f = 2z/a_0r$, and the slope of $f$ along $r$ is $\frac zr(1 + r/a_0)$. So the bracket is
$$ \psi\left[\frac{2z}{a_0r} - \frac{2}{a_0}\,\frac zr\left(1 + \frac{r}{a_0}\right)\right] = -\frac{2z}{a_0^2}\,\psi . $$
With $\hbar^2/2ma_0^2 = E_\mathrm{R}$ this gives $(\hat{H}_0 - E_1)f\psi = 2E_\mathrm{R}\,z\,\psi$. Multiply by $-e\mathcal{E}/2E_\mathrm{R}$, and the equation is satisfied.

(b) $E^{(2)} = -\frac{e^2\mathcal{E}^2}{2E_\mathrm{R}}\,\bigl\langle z^2(1 + r/2a_0)\bigr\rangle$. In a round cloud $\langle z^2r\rangle = \frac13\langle r^3\rangle = 2.5\,a_0^3$. So the mean is $(1 + 1.25)\,a_0^2$, and $E^{(2)} = -\frac98e^2\mathcal{E}^2a_0^2/E_\mathrm{R}$.

(c) Compare with $-\frac12\alpha_\mathrm{pol}\mathcal{E}^2$: $\alpha_\mathrm{pol} = \frac94e^2a_0^2/E_\mathrm{R}$. With $e^2 = 8\pi\varepsilon_0a_0E_\mathrm{R}$ this is $18\pi\varepsilon_0a_0^3 = 4.5 \times 4\pi\varepsilon_0a_0^3$. The value is $4.5 \times 1.113 \times 10^{-10} \times 1.482 \times 10^{-31} = \qty{7.42e-41}{C.m^2/V}$.

(d) From @ex:ptb-polarizability the state 2p gives 2.96, and $2.96/4.5 = 0.66$. The rest comes from the higher p states and from the free states above the ionization limit.
:::

::: hint exr:ptb-attraction
The square of $\hat{H}'$ has the mean value of a sum of products. All mixed terms such as $\langle x_1y_1\rangle$ vanish.
:::

::: answer exr:ptb-attraction
(b) States in which *both* atoms are in a p state; $1.5\,E_\mathrm{R}$. (c) $16\,E_\mathrm{R}(a_0/R)^6$. (d) $-\qty{0.18}{meV}$.
:::

::: solution exr:ptb-attraction
(a) The mean of $x_1x_2$ is $\langle x_1\rangle\langle x_2\rangle = 0$, and so are the others. Neither atom has a dipole of its own.

(b) Each term contains one coordinate of each electron. So both atoms change to a p state. The cheapest way is 2p in both atoms, and this costs $2 \times \frac34E_\mathrm{R} = 1.5\,E_\mathrm{R}$.

(c) Replace all denominators by $1.5\,E_\mathrm{R}$. The sum of the squares over all states is then the mean of $\hat{H}'^2$ (@eq:brk-closure). The mixed terms vanish, and $\langle x_1^2x_2^2\rangle = a_0^4$. So the mean of the squared bracket is $(1 + 1 + 4)\,a_0^4$. With $e^2/4\pi\varepsilon_0 = 2E_\mathrm{R}a_0$
$$ |E^{(2)}| < \frac{(2E_\mathrm{R}a_0)^2 \times 6a_0^4}{1.5\,E_\mathrm{R}\,R^6} = 16\,E_\mathrm{R}\left(\frac{a_0}{R}\right)^6 . $$

(d) The exact number 13.0 lies below the bound, as it must, and only a fifth below. At $R = 10\,a_0$ the energy is $-13.0 \times 13.6 \times 10^{-6}\,\mathrm{eV} = -\qty{0.18}{meV}$.

(e) It is a shift of second order of a ground state, so it is negative. And it gets larger when the atoms come closer. So energy is set free on the way, and the atoms attract each other. This force holds liquid helium together, and it lets a gecko walk on the ceiling.
:::

::: answer exr:ptb-when-stop
(a) After the sixth and after the eleventh order. (b) About 0.001 and 0.00001. (c) About 33.
:::

::: solution exr:ptb-when-stop
(a) Look for the lowest point of each row. For the red dots it is at the order 6, and 7 is as good. For the black dots it is at 10 or 11.

(b) The error is about as large as the smallest term: $1 \times 10^{-3}$ and $1.4 \times 10^{-5}$, in units of $\hbar\omega$.

(c) The best order is about $1/3b$: this gives 7 for 0.05 and 11 for 0.03. For $b = 0.01$ it is about 33. Nobody goes so far, because a few orders are enough here.
:::

::: answer exr:ptb-circuit
(b) $\omega/2\pi = \qty{5.30}{GHz}$ and $b = -0.019$. (c) About $-\qty{5}{MHz}$.
:::

::: solution exr:ptb-circuit
(a) In @eq:ptb-quartic-first the bracket is $2n^2 + 2n + 1$. For $n + 1$ it is larger by $4(n + 1)$. So the step grows by $\frac34b\hbar\omega \times 4(n + 1) = 3b(n + 1)\,\hbar\omega$.

(b) The second step differs from the first by $3b\hbar\omega$, so $3b\,\omega/2\pi = -\qty{0.30}{GHz}$. The first step is $\omega/2\pi - 0.30 = 5.00$, and $\omega/2\pi = \qty{5.30}{GHz}$. Then $b = -0.30/(3 \times 5.30) = -0.019$.

(c) $-\frac{21}{8}b^2 \times \qty{5.30}{GHz} = -2.625 \times 3.6 \times 10^{-4} \times \qty{5300}{MHz} = -\qty{5}{MHz}$. This is one thousandth of the step.

(d) With $b = 0$ all steps are equal. A microwave that lifts the circuit from 0 to 1 would lift it on to 2, 3 and so on. With $b = -0.019$ the next step is off by $\qty{300}{MHz}$, and the circuit stays in its two lowest levels.
:::

::: answer exr:ptb-ring
(a) $-2W$. (b) Both $+W$. (c) $-\sqrt2\,W$, 0 and $+\sqrt2\,W$. (d) The triangle, with $-4W$ against $-2.83W$.
:::

::: solution exr:ptb-ring
(a) The table and the test are
$$ \begin{pmatrix} 0 & -W & -W \\ -W & 0 & -W \\ -W & -W & 0 \end{pmatrix}\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} = -2W\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} . $$

(b) Take any vector with $c_1 + c_2 + c_3 = 0$. The first row gives $-W(c_2 + c_3) = +W\,c_1$, and the other rows do the same. So all such vectors have the shift $+W$, and there are two independent ones. The sum of all shifts is $-2W + W + W = 0$, the sum of the diagonal.

(c) Now the entries between the atoms 1 and 3 are zero. The vector $(1, \sqrt2, 1)$ gives $-\sqrt2\,W$, the vector $(1, 0, -1)$ gives 0, and $(1, -\sqrt2, 1)$ gives $+\sqrt2\,W$.

(d) Two electrons with opposite spins have room in the lowest state. The triangle gives $2 \times (-2W) = -4W$, the line gives $-2.83W$. So the triangle wins, and H₃⁺ is indeed a triangle.
:::

::: answer exr:ptb-where-grain
(a) 3.0. (b) $\qty{206.5}{Hz}$, at the four dots. (c) On the edge and in the middle.
:::

::: solution exr:ptb-where-grain
(a) By @eq:ptb-grain the lower tone moves by $-\frac12\frac mM(u_{21}^2 + u_{12}^2)f$. So the value is $2 \times \frac{2.8}{211.0} \times \frac{56}{0.50} = 3.0$. The grain sits somewhere on the closed lines with the number 3.

(b) The highest value is 4.74. It gives $\Delta f = -\frac12 \times \frac{0.50}{56} \times 4.74 \times 211 = -\qty{4.5}{Hz}$, and the tone is $\qty{206.5}{Hz}$. The grain sits at one of the four dots, on the diagonals.

(c) Where both patterns have a node: on the edge and exactly in the middle.

(d) The pattern (1, 1) belongs to a level of its own. Its shift tells $u_{11}^2$ at the grain, and this value belongs to another set of closed lines around the middle. The grain sits where the two lines cross. Because of the symmetry of the square up to eight such places are left.
:::

::: answer exr:ptb-fan
(a) $n = 4$. (b) 1, 2, 3, 4, 3, 2, 1. (c) The splitting is only about $\qty{0.02}{eV}$ wide.
:::

::: solution exr:ptb-fan
(a) A level splits into $2n - 1$ lines. The figure shows seven, so $n = 4$. Test it with the slope: neighbouring lines are $\frac32n\,ea_0\mathcal{E} = 6\,ea_0\mathcal{E}$ apart. At $\qty{1.0e7}{V/m}$ this is $\qty{3.2}{meV}$, and the figure shows the same.

(b) The pattern is 1, 2, 3, 4, 3, 2, 1. The sum is $16 = n^2$.

(c) At $\qty{1.0e7}{V/m}$ the outer lines are at $\pm\qty{9.5}{meV}$. The next level is more than 30 times farther away. So its states come in with small amplitudes, and they matter only in second order.
:::

::: answer exr:ptb-large-atoms
(a) $\qty{47}{MHz}$. (b) $\qty{0.04}{MHz}$. (c) $\qty{0.21}{meV}$; at about $\qty{530}{V/m}$. (d) By about $\qty{5}{GHz}$. The atoms need metal walls around them.
:::

::: solution exr:ptb-large-atoms
(a) The highest state has $k = n - 1 = 49$. The shift is $\frac32 \times 50 \times 49 \times ea_0\mathcal{E} = 3675 \times \qty{5.29e-11}{eV} = \qty{1.9e-7}{eV}$. Divided by $h$ this is $\qty{47}{MHz}$.

(b) For $n = 2$ the factor is 3 and not 3675. The shift is $\qty{0.04}{MHz}$.

(c) $\qty{13.6}{eV} \times (1/2500 - 1/2601) = \qty{0.21}{meV}$. The highest state of $n = 50$ goes up with the factor 3675, and the lowest one of $n = 51$ goes down with $\frac32 \times 51 \times 50 = 3825$. They meet at $\mathcal{E} = \qty{0.21}{meV}/(7500\,ea_0) = \qty{530}{V/m}$. Above this field it makes no sense to treat $n$ as separate.

(d) The level would move by $100 \times \qty{47}{MHz} = \qty{4.7}{GHz}$, and lasers can measure less than $\qty{1}{MHz}$. So even weak stray fields must be kept away with metal walls. The other side of the coin is that such an atom is an excellent sensor for fields.
:::

::: answer exr:ptb-deuterium
(a) At $\qty{656.2879}{nm}$. (b) $\qty{0.179}{nm}$, 13 times more.
:::

::: solution exr:ptb-deuterium
(a) All terms of @eq:ptb-depth are proportional to $R$. So the wavelength changes by the factor $109677.583/109707.427$, and the line lies at $\qty{656.2879}{nm}$.

(b) The distance is $\qty{0.179}{nm}$. This is 13 times as large as the splitting in one gas. You can see it with a simple grating.

(c) Compare several lines. Between isotopes $\Delta\lambda/\lambda$ is the same for all lines, $2.7 \times 10^{-4}$ here. For the fine structure the distance in *frequency* is nearly the same for all lines that end on $n = 2$. And two isotopes have a ratio of strengths that depends on the mixture in the lamp.
:::

::: answer exr:ptb-which-line
(b) 3.2 and $\qty{1.4}{GHz}$. (c) $n = 3$ and $n = 4$. (d) The weaker one, at the lower frequency.
:::

::: solution exr:ptb-which-line
(a) The atom comes from a p level, because $l$ must change by 1. This level has the two parts $j = \frac32$ and $j = \frac12$. There are 4 states with $j = \frac32$ and 2 with $j = \frac12$, so the first part is twice as strong.

(b) In the left plot the parts are $\qty{3.2}{GHz}$ apart, in the right one $\qty{1.4}{GHz}$.

(c) By @eq:ptb-fine the distance of $j = \frac12$ and $j = \frac32$ is $\alpha^2E_\mathrm{R}/2n^3$. For $n = 2$ this is $\qty{10.95}{GHz}$. For $n = 3$ you get $10.95 \times \frac{8}{27} = \qty{3.24}{GHz}$, and for $n = 4$ $10.95 \times \frac18 = \qty{1.37}{GHz}$. So the line on the left comes from 3p and the line on the right from 4p.

(d) The level with $j = \frac12$ is deeper, so its photon has less energy.
:::

::: answer exr:ptb-no-spin
(a) $-147.1$ and $-\qty{26.4}{\micro eV}$. (b) $\qty{29.2}{GHz}$, almost three times too much.
:::

::: solution exr:ptb-no-spin
(a) See @ex:ptb-fine: $-\qty{147.1}{\micro eV}$ for 2s and $-\qty{26.4}{\micro eV}$ for 2p.

(b) The distance is $\qty{120.7}{\micro eV}$, and divided by $h$ it is $\qty{29.2}{GHz}$. The measured splitting is $\qty{10.97}{GHz}$. So a theory without spin gives 2.7 times too much. For a particle without spin the blur is missing as well, so this is the whole answer of such a theory.

(c) You use @eq:ptb-speed, with no spin term, and $E_\mathrm{R}$ with the mass of the pion. It is better still to take the reduced mass. The pion is 273 times heavier than an electron. So $E_\mathrm{R}$ is a few thousand electronvolts, and the lines are X-rays. Their fine structure follows the formula without spin. This is a good test that the pion has none.
:::

::: answer exr:ptb-middle
(a) Zero. (c) The coupling does not move it, the speed does.
:::

::: solution exr:ptb-middle
(a) There are $2l + 2$ states with $j = l + \frac12$ and $2l$ states with $j = l - \frac12$. The sum is
$$ \frac{2l + 2}{(l + 1)(2l + 1)} - \frac{2l}{l\,(2l + 1)} = \frac{2 - 2}{2l + 1} = 0 . $$

(b) The sum of the diagonal of a table is the same in every basis. In states with sharp $m_l$ and $m_s$ the mean of $\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$ is $\hbar^2m_lm_s$. For each $m_l$ there are the two values $m_s = \pm\frac12$, and they cancel.

(c) All states of the level are equally frequent in a lamp. So the mean place of the line does not feel the coupling. The speed term is negative for all states, so it does move the middle.
:::

::: answer exr:ptb-inner
(a) $\qty{0.15}{T}$. (b) $\qty{0.062}{T}$. (c) $\qty{8.9}{\micro eV}$, at $\qty{0.15}{T}$.
:::

::: solution exr:ptb-inner
(a) By @eq:ptb-one-over-cube the mean of $1/r^3$ goes like $1/n^3$ for a fixed $l$. So the field is $0.52 \times \frac{8}{27} = \qty{0.15}{T}$.

(b) For 3d the formula gives $\langle1/\rho^3\rangle = 2/(27 \times 6 \times 5) = 1/405$. For 2p it was $1/24$. With the double $L$ the field is $0.52 \times 2 \times \frac{24}{405} = \qty{0.062}{T}$.

(c) $\xi$ goes with $\langle1/r^3\rangle$ too, so it is $30.2 \times \frac{8}{27} = \qty{8.9}{\micro eV}$. The field with $\mu_\mathrm{B}B = \xi$ is again the inner field, $\qty{0.15}{T}$.
:::

::: answer exr:ptb-strong
(a) $\mu_\mathrm{B}B$ is 9.6 times larger; strong. (b) $+594$, $+289$, $-15$ (twice), $-289$ and $-\qty{564}{\micro eV}$. (c) $\qty{15}{\micro eV}$.
:::

::: solution exr:ptb-strong
(a) $\mu_\mathrm{B}B = 5.79 \times 10^{-5} \times 5.0\,\mathrm{eV} = \qty{289}{\micro eV}$. This is 9.6 times $\xi$, so the field is strong.

(b)

| $m_l$ | $m_s$ | field part ($\mu$eV) | coupling part ($\mu$eV) | shift ($\mu$eV) |
| --- | --- | --- | --- | --- |
| 1 | $+\frac12$ | $+579$ | $+15$ | $+594$ |
| 0 | $+\frac12$ | $+289$ | 0 | $+289$ |
| $-1$ | $+\frac12$ | 0 | $-15$ | $-15$ |
| 1 | $-\frac12$ | 0 | $-15$ | $-15$ |
| 0 | $-\frac12$ | $-289$ | 0 | $-289$ |
| $-1$ | $-\frac12$ | $-579$ | $+15$ | $-564$ |

(c) Up to $\frac12\xi = \qty{15}{\micro eV}$. Beside it stands the second order, which is of the size $\xi^2/\mu_\mathrm{B}B$, about $\qty{2}{\micro eV}$.
:::

::: answer exr:ptb-sodium
(a) $\pm\frac23$ and $\pm\frac43$; $\pm\frac13$, $\pm1$ and $\pm\frac53$. (b) The left one belongs to $3\mathrm{p}_{1/2}$ and the right one to $3\mathrm{p}_{3/2}$. (c) $\qty{1.5}{T}$. (d) Yes.
:::

::: solution exr:ptb-sodium
(a) The place of a part is $g_jm_j$ of the upper state minus $2m_j$ of the lower state. The lower state has $+1$ or $-1$.

From $3\mathrm{p}_{1/2}$ the upper states are at $\pm\frac13$. Minus $\pm1$ this gives $-\frac23$, $+\frac43$, $-\frac43$ and $+\frac23$: four parts.

From $3\mathrm{p}_{3/2}$ the upper states are at $\pm2$ and $\pm\frac23$. From $+2$ only the step to $+1$ is allowed, which gives $+1$. From $+\frac23$ you get $-\frac13$ and $+\frac53$. The same with the other signs makes six parts.

(b) The left pattern has four parts and the right one has six. So the left one is the line from $3\mathrm{p}_{1/2}$.

(c) In the left pattern the outer parts lie at $\pm\qty{28}{GHz}$, and this is $\frac43\mu_\mathrm{B}B/h$. So $\mu_\mathrm{B}B/h = \qty{21}{GHz}$. With $\qty{14.0}{GHz}$ for each tesla the field is $\qty{1.5}{T}$. In the right pattern the outer parts at $\pm\qty{35}{GHz}$ give the same.

(d) $\qty{21}{GHz}$ is about one twenty-fifth of $\qty{515}{GHz}$. So the field is weak, though it is as strong as in a hospital scanner.
:::
