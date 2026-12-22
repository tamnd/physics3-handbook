---
title: Solutions
---

## Check yourself

::: answer chk:bpi-ready
1. $\eta = F y/(A v)$, so $\dim\eta = \mathsf{M}\mathsf{L}\mathsf{T}^{-2}\,\mathsf{L}/(\mathsf{L}^{2}\,\mathsf{L}\mathsf{T}^{-1}) = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}$.
2. The second row is 2 times the first, so the rank is 1.
3. $\log(a^{2} b^{-3}) = 2\log a - 3\log b$.
:::

::: answer chk:bpi-groups
1. $\dim G = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}$, so $\dim(G M T^{2}/a^{3}) = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}\,\mathsf{M}\,\mathsf{T}^{2}/\mathsf{L}^{3} = 1$.
2. Yes, when $\Pi_2$ is not zero. The second form divides the two sides of the first by $\Pi_2^{2}$.
3. A product with the mass has the dimension $\mathsf{M}$ to the power of the mass. No other quantity can cancel it, so the power must be zero.
:::

::: answer chk:bpi-matrix
1. In the rows $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$ the columns are $(1, 1, -2)$ for $F$, $(-3, 1, 0)$ for $\rho$, $(1, 0, -1)$ for $v$ and $(2, 0, 0)$ for $A$.
2. The columns of $\rho$, $v$ and $A$ are independent, so the rank is 3.
3. $F\rho^{-1}v^{-2}A^{-1} = F/(\rho v^{2} A)$, the constant $C$ of the drag law.
:::

::: answer chk:bpi-theorem
1. $k = 7 - 3 = 4$.
2. $n = 5$, $r = 3$ and $k = 2$. The new group is $m/M$.
3. Its column is zero, so the quantity is dimensionless. The vector with 1 at its place and 0 elsewhere is in the null space, so the quantity is a group by itself, as $\theta_0$ and $\gamma$ are.
:::

::: answer chk:bpi-choosing
1. $T\sqrt{g/L}$ and $\theta_0$. The mass is the only quantity with $\mathsf{M}$, so its power is zero in both groups.
2. $\eta^{2}/\rho$ has the dimension $\mathsf{M}^{2}\mathsf{L}^{-2}\mathsf{T}^{-2}/(\mathsf{M}\mathsf{L}^{-3}) = \mathsf{M}\mathsf{L}\mathsf{T}^{-2}$ of a force, so the group is $\rho F/\eta^{2}$. The power of $D$ is zero.
3. $n = 1$. $C_\mathrm{D}\mathrm{Re}$ is a number times $F/(\eta v D)$, the group of the slow limit.
:::

::: answer chk:bpi-drag
1. $\mathrm{Re} = 1.204 \times 3.0 \times 10^{-3} \times 10^{-5}/(1.81 \times 10^{-5}) = 2.0 \times 10^{-3}$. It is much smaller than 1, so the law of Stokes holds.
2. $F = 3\pi\eta D v$, so the drag doubles.
3. One $\mathrm{Re}$ in one fluid needs one product $vD$. The larger sphere moves at half the speed of the smaller one.
:::

::: answer chk:bpi-trinity
1. $8^{1/5} = 1.52$.
2. $32^{2/5} = 4$.
3. The front is a strong shock. The pressure behind it is much larger than the pressure of the air ahead of it, so the pressure of the air does not change the motion.
:::

## Exercises

::: answer exr:bpi-spring-matrix
(b) $r = 3$ and $k = 2$. (c) $T\sqrt{k_\text{s}/m}$ and $m g/(k_\text{s} A)$.
:::

::: solution exr:bpi-spring-matrix
(a) $\dim k_\text{s} = \mathsf{M}\mathsf{T}^{-2}$. In the rows $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$, the columns of $T$, $m$, $k_\text{s}$, $g$, $A$ are $(0, 0, 1)$, $(0, 1, 0)$, $(0, 1, -2)$, $(1, 0, -2)$ and $(1, 0, 0)$. (b) The columns of $T$, $m$ and $A$ are independent, so $r = 3$ and $k = 5 - 3 = 2$. (c) With $m$, $k_\text{s}$ and $A$ as the repeating quantities, $T$ gives $T\sqrt{k_\text{s}/m}$, and $g$ gives $m g/(k_\text{s} A)$. The law is $T\sqrt{k_\text{s}/m} = f\bigl(mg/(k_\text{s}A)\bigr)$. For a spring that obeys the law of Hooke, the full theory gives $f = 2\pi$: gravity moves the rest position down but does not change the period.
:::

::: answer exr:bpi-star
(a) $n = 4$, $r = 3$, $k = 1$. (b) $T = C/\sqrt{G\rho}$, with no $R$. (c) 3260 s, or 54 min.
:::

::: solution exr:bpi-star
(a) $\dim G = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}$. The columns of $T$, $R$ and $\rho$ are independent, so $r = 3$ and $k = 1$. (b) $G\rho$ has the dimension $\mathsf{T}^{-2}$, so the group is $T\sqrt{G\rho}$, and it is a constant: $T = C/\sqrt{G\rho}$. The radius is in no group, so a large star and a small star of one density have one period. (c) With $G = \const{G}$, $1/\sqrt{G \times 1410} = \qty{3260}{s}$.
:::

::: answer exr:bpi-spring-stretch
(b) $r = 2$ and $k = 2$. (c) $x/\ell$ and $F/(k_\text{s}\ell)$, with $x/\ell = F/(k_\text{s}\ell)$.
:::

::: solution exr:bpi-spring-stretch
(a) In the rows $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$ the columns of $x$, $F$, $k_\text{s}$, $\ell$ are $(1, 0, 0)$, $(1, 1, -2)$, $(0, 1, -2)$ and $(1, 0, 0)$. (b) The row of $\mathsf{T}$ is $-2$ times the row of $\mathsf{M}$, because $\mathsf{M}$ and $\mathsf{T}$ come only as $\mathsf{M}\mathsf{T}^{-2}$. The rows of $\mathsf{L}$ and $\mathsf{M}$ are independent, so $r = 2$ and $k = 4 - 2 = 2$. (c) The groups $x/\ell$ and $F/(k_\text{s}\ell)$ give the law $x/\ell = f\bigl(F/(k_\text{s}\ell)\bigr)$. The law of Hooke is the case $f(u) = u$.
:::

::: answer exr:bpi-new-quantity
(a) $n$ grows by 1 and $r$ stays the same. (b) $n$ and $r$ both grow by 1. (c) Two groups, $T\sqrt{g/L}$ and $\theta_0$, and $\Theta$ is in neither.
:::

::: hint exr:bpi-new-quantity
Use $k = n - r$. A column that is a combination of the old columns does not change the rank. A column with a new base dimension adds a row in which only this column is not zero, so the rank grows by 1. In (c) the matrix gets a row for the temperature.
:::

::: answer exr:bpi-pipe-flow
(a) $k = 2$: $Q\eta/\bigl((p_1 - p_2)D^{3}\bigr)$ and $l/D$. (c) $Q = \qty{3.92e-7}{m^3/s}$, about 24 mL each minute, at a mean speed of 0.125 m/s.
:::

::: solution exr:bpi-pipe-flow
(a) $\dim(p_1 - p_2) = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$ and $\dim Q = \mathsf{L}^{3}\mathsf{T}^{-1}$. The columns of $p_1 - p_2$, $D$ and $\eta$ are independent, so $r = 3$ and $k = 2$. With these three as the repeating quantities, $Q$ gives $Q\eta/\bigl((p_1 - p_2)D^{3}\bigr)$ and $l$ gives $l/D$. (b) The list $Q$, $(p_1 - p_2)/l$, $D$, $\eta$ has $\dim\bigl((p_1 - p_2)/l\bigr) = \mathsf{M}\mathsf{L}^{-2}\mathsf{T}^{-2}$ and the rank 3, so it has one group, $Q\eta l/\bigl((p_1 - p_2)D^{4}\bigr)$, and it is a constant. (c) $Q = (\pi/128) \times 1000 \times (0.0020)^{4}/(1.002 \times 10^{-3}) = \qty{3.92e-7}{m^3/s}$. The area is $\qty{3.14e-6}{m^2}$, so the mean speed is 0.125 m/s. Then $\mathrm{Re} = 249$, and the flow is slow and smooth, as the law needs.
:::

::: answer exr:bpi-stokes
(a) $\qty{1.39e-3}{m/s}$. (b) $\mathrm{Re} = 3.9 \times 10^{-4}$, so the law holds. (c) 72 s.
:::

::: solution exr:bpi-stokes
(a) $3\pi\eta D v = (\rho_\text{b} - \rho) g \pi D^{3}/6$ gives $v = D^{2}(\rho_\text{b} - \rho) g/(18\eta) = (0.0020)^{2} \times 6400 \times g/(18 \times 10) = \qty{1.39e-3}{m/s}$, with $g = \const{g_n}$. (b) $\mathrm{Re} = 1400 \times 1.39 \times 10^{-3} \times 0.0020/10 = 3.9 \times 10^{-4}$, much smaller than 1. (c) $0.10/(1.39 \times 10^{-3}) = 72$ s. The same equation solved for $\eta$ gives the viscosity from the measured time of fall: $\eta = D^{2}(\rho_\text{b} - \rho) g t/(18 \times \qty{0.10}{m})$.
:::

::: answer exr:bpi-sand
$\mathrm{Re} = 5.3$ and $v = \qty{0.027}{m/s}$. The law of Stokes gives 0.036 m/s, 34 % too fast.
:::

::: hint exr:bpi-sand
The weight less the buoyancy is $F = (2650 - 998) \times g \times \pi (2.0 \times 10^{-4})^{3}/6 = \qty{6.79e-8}{N}$, with $g = \const{g_n}$. With @eq:bpi-cd, $C_\mathrm{D}\mathrm{Re}^{2} = (8/\pi)\rho F/\eta^{2} = 172$, and this group holds no speed. Try values of $\mathrm{Re}$ on the curve until $C_\mathrm{D}\mathrm{Re}^{2} = 172$. Then $v = \mathrm{Re}\,\eta/(\rho D)$.
:::

::: answer exr:bpi-ship
(a) $P/(\rho v^{3} L^{2}) = f\bigl(v^{2}/(gL)\bigr)$. (b) $v_\text{m} = v/5 = \qty{2.0}{m/s}$. (c) $1/78\,125 = 1.28 \times 10^{-5}$. (d) No.
:::

::: solution exr:bpi-ship
(a) The columns of $\rho$, $v$ and $L$ are independent, so $k = 5 - 3 = 2$. With them as the repeating quantities, $P$ gives $P/(\rho v^{3} L^{2})$ and $g$ gives $gL/v^{2}$, the inverse of $v^{2}/(gL)$. (b) The waves have the same shape when $v^{2}/(gL)$ is the same, so $v_\text{m} = v\sqrt{L_\text{m}/L} = v/5$. (c) The two groups are the same for the ship and the model, so $P \propto \rho v^{3} L^{2}$ in the same water. The ratio is $(1/5)^{3} \times (1/25)^{2} = 1/78\,125$. (d) $\mathrm{Re}$ of the model is $(1/5) \times (1/25) = 1/125$ of the ship in the same water. Both groups cannot match at once, and Chapter 6 shows how the tests of ships deal with this.
:::

::: answer exr:bpi-trinity-density
(a) 17.2 kt. (b) 1.025, so 2.5 % too large.
:::

::: solution exr:bpi-trinity-density
(a) $E$ is proportional to $\rho_0$, so $19.5 \times 1.06/1.2 = 17.2$ kt. (b) $E$ goes as $R^{5}$, so the factor is $(1.2/1.06)^{1/5} = 1.025$.
:::

::: answer exr:bpi-trinity-time
(a) 21.1 kt. (b) 226 m. (c) The point is outside the range of the data, and the shock is weaker there.
:::

::: solution exr:bpi-trinity-time
(a) $E = 1.2 \times 48.7^{5}/(1.93 \times 10^{-3})^{2} = \qty{8.82e13}{J}$, or 21.1 kt. (b) At one energy $R \propto t^{2/5}$, so $R = 130 \times (100/25)^{2/5} = \qty{226}{m}$. (c) The fit tests the law only from 0.24 ms to 62 ms. After 62 ms the pressure behind the front comes nearer to the pressure of the air, so the condition of a strong shock holds less well, and the late points already fall below the line.
:::

::: answer exr:bpi-supernova
(a) 4.6 pc. (b) 2.51. (c) The point release.
:::

::: solution exr:bpi-supernova
(a) $t = 1000 \times 3.156 \times 10^{7} = \qty{3.156e10}{s}$, and $R = (10^{44} \times t^{2}/1.67 \times 10^{-21})^{1/5} = \qty{1.43e17}{m}$, or 4.6 pc. (b) $10^{2/5} = 2.51$, so the radius is 11.6 pc at 10 000 years. (c) The mass of the gas from the star is not on the list. The law needs the energy to come from a point with no mass of its own, so it holds only after the shock has swept up much more gas than the star threw out.
:::

::: answer exr:bpi-tin-data
(a) $\frac{1}{2}$. (b) 0.505. (c) They agree within one standard uncertainty. (d) 902, 920, 906, 919 and 909: the same to within 2 %.
:::

::: solution exr:bpi-tin-data
(a) With $h_2 = 0$, @eq:bpi-drain gives $t \propto \sqrt{H}$ at one $d$ and one $D$. (b) $\log(129.8/57.6)/\log(0.20/0.04) = 0.505$. (c) $0.505 - 0.500 = 0.005$, less than the uncertainty 0.007. (d) For $H = 0.04$ m, $57.6 \times \sqrt{g/0.04} = 902$ with $g = \const{g_n}$, and the other points give 920, 906, 919 and 909. The group is constant, as the law says for one tin. @eq:bpi-drain gives the constant $(D/d)^{2}\sqrt{2}/c$, so $c$ is near 0.62.
:::
