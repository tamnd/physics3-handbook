---
title: Solutions
---

## Check yourself

::: answer chk:dim-ready
1. $x^{6} y^{-3}/(x y^{2}) = x^{5} y^{-5}$.
2. $1000/3600 = 0.278$ m/s.
3. $(0.03\ \mathrm{m})^{2} = 9 \times 10^{-4}$ m².
:::

::: answer chk:dim-si
1. The Planck constant $h$ fixes the kilogram. Its unit is kg m² s⁻¹, so the second and the metre must be fixed first.
2. 1 J = 1 kg m² s⁻² and 1 Pa = 1 N/m² = 1 kg m⁻¹ s⁻².
3. 1 kWh = 1000 W × 3600 s = $3.6 \times 10^{6}$ J.
:::

::: answer chk:dim-dimensions
1. $\mathsf{M} \times \mathsf{L}\mathsf{T}^{-1} = \mathsf{M}\mathsf{L}\mathsf{T}^{-1}$.
2. $\mathsf{M}\mathsf{L}\mathsf{T}^{-2}/\mathsf{L}^{2} = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$.
3. The power, $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}$.
:::

::: answer chk:dim-homogeneity
1. Yes. $\dim(vt) = \mathsf{L}\mathsf{T}^{-1} \times \mathsf{T} = \mathsf{L}$ and $\dim(at^{2}) = \mathsf{L}\mathsf{T}^{-2} \times \mathsf{T}^{2} = \mathsf{L}$. The check passes, but the true equation has $\frac{1}{2}at^{2}$.
2. $\dim(mc^{2}) = \mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}$, the dimension of an energy, so the equation is homogeneous.
3. $t/\tau$ and $v/c$, which are dimensionless. $t$ by itself is a time.
:::

::: answer chk:dim-dimensionless
1. $1.0 \times 10^{-3}/2.000 = 5.0 \times 10^{-4}$.
2. $5.0/4.0 = 1.25$ rad, which is $1.25 \times 180/\pi = 71.6°$.
3. No: the number of $c$ changes with the units of length and time. Yes: $\alpha$ is dimensionless, so its number is the same in all units.
:::

## Exercises

::: answer exr:dim-convert
(a) 62.14 mph. (b) 14.70 lbf/in². (c) 1.000 g/cm³.
:::

::: solution exr:dim-convert
(a) $100\ \mathrm{km/h} \times (1000\ \mathrm{m}/1\ \mathrm{km}) \times (1\ \mathrm{mile}/1609.344\ \mathrm{m}) = 62.14$ mph. The hour stays in place. (b) $101\,325\ \mathrm{N/m^{2}} \times (0.0254\ \mathrm{m}/1\ \mathrm{in})^{2} \times (1\ \mathrm{lbf}/4.448\ \mathrm{N}) = 14.70$ lbf/in². The fraction for the inch is squared, because the metre is squared. (c) $1000\ \mathrm{kg/m^{3}} \times (1000\ \mathrm{g}/1\ \mathrm{kg}) \times (1\ \mathrm{m}/100\ \mathrm{cm})^{3} = 1.000$ g/cm³.
:::

::: answer exr:dim-cs-metre
(a) $\mathsf{L}\mathsf{T}^{-1}/\mathsf{T}^{-1} = \mathsf{L}$. (b) 3.261 cm. (c) 30.66 wavelengths.
:::

::: solution exr:dim-cs-metre
(a) A speed divided by a frequency is $\mathsf{L}\mathsf{T}^{-1} \times \mathsf{T} = \mathsf{L}$. (b) $299\,792\,458/9\,192\,631\,770 = 0.03261$ m, which is 3.261 cm, in the band of microwaves. (c) $9\,192\,631\,770/299\,792\,458 = 30.66$. The metre is not a whole number of these wavelengths, because the metre was fixed long before the definition by caesium, and the 2019 SI kept its size.
:::

::: answer exr:dim-impulse
(a) 44.5 N s. (b) 4.448. (c) The unit.
:::

::: solution exr:dim-impulse
(a) $10.0\ \mathrm{lbf\,s} \times (4.448\ \mathrm{N}/1\ \mathrm{lbf}) = 44.5$ N s. (b) The second program uses 10.0 N s in place of 44.5 N s, too small by the factor 4.448. (c) It should write the unit with each number, for example `10.0 lbf s`. The second program can then convert the number, or stop when the unit is not the one it expects.
:::

::: answer exr:dim-columns
(a) A: $\mathsf{M}\mathsf{L}^{-3}$. B: $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-1}$. C: $\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$. D: $\mathsf{M}\mathsf{L}\mathsf{T}^{-1}$. (b) A density, B angular momentum, C pressure, D momentum. (c) B.
:::

::: solution exr:dim-columns
(a) Read the exponents of $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$ from the bars: A is $(-3, 1, 0)$, B is $(2, 1, -1)$, C is $(-1, 1, -2)$ and D is $(1, 1, -1)$. (b) A density is a mass per volume, $\mathsf{M}\mathsf{L}^{-3}$, so it is A. A pressure is a force per area, $\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$, so it is C. A momentum $mv$ is $\mathsf{M}\mathsf{L}\mathsf{T}^{-1}$, so it is D, and $mvr$ adds a length, $(2, 1, -1)$, so it is B. (c) An energy, $(2, 1, -2)$, times a time, $(0, 0, 1)$, gives $(2, 1, -1)$, the column B. The Planck constant has the dimension of an angular momentum.
:::

::: answer exr:dim-rc-time
(a) $\dim V = \mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-1}$, $\dim R = \mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-2}$, $\dim C = \mathsf{M}^{-1}\mathsf{L}^{-2}\mathsf{T}^{4}\mathsf{I}^{2}$. (b) $\dim(RC) = \mathsf{T}$. (c) 1.0 s.
:::

::: solution exr:dim-rc-time
(a) A power is an energy per time, $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}$, and $V = P/I$, so $\dim V = \mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-1}$. Then $R = V/I$ gives $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-2}$. The charge is $\dim Q = \mathsf{I}\mathsf{T}$, and $C = Q/V$ gives $\mathsf{I}\mathsf{T}/(\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-1}) = \mathsf{M}^{-1}\mathsf{L}^{-2}\mathsf{T}^{4}\mathsf{I}^{2}$. (b) In the product the exponents of $\mathsf{M}$, $\mathsf{L}$ and $\mathsf{I}$ add to 0, and those of $\mathsf{T}$ add to $-3 + 4 = 1$. So $RC$ is a time, and an ohm times a farad is a second. (c) $10 \times 10^{3}\ \Omega \times 100 \times 10^{-6}\ \mathrm{F} = 1.0$ s.
:::

::: answer exr:dim-kepler
(a) $\mathsf{T}^{2}\mathsf{L}^{-3}$, in s²/m³. (b) $k = 2.975 \times 10^{-19}$ s²/m³. (c) 1.000 yr²/AU³.
:::

::: solution exr:dim-kepler
(a) $k = T^{2}/a^{3}$, so $\dim k = \mathsf{T}^{2}\mathsf{L}^{-3}$, and its unit is s²/m³. (b) $\dim(G M_\odot) = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2} \times \mathsf{M} = \mathsf{L}^{3}\mathsf{T}^{-2}$, and $4\pi^{2}$ is a pure number, so $\dim k = \mathsf{T}^{2}\mathsf{L}^{-3}$, as in (a). The value is $k = 4\pi^{2}/(1.327 \times 10^{20}) = 2.975 \times 10^{-19}$ s²/m³. (c) Multiply by $(1.496 \times 10^{11}\ \mathrm{m}/1\ \mathrm{AU})^{3}$ and by $(1\ \mathrm{yr}/3.156 \times 10^{7}\ \mathrm{s})^{2}$: $k = 1.000$ yr²/AU³. The Earth has $T = 1$ year and $a = 1$ AU, so the law for the Earth reads $1 = k \times 1$. The units of the Earth make the constant 1.
:::

::: answer exr:dim-find-error
(a) Wrong. (b) Right. (c) Right. (d) Wrong.
:::

::: solution exr:dim-find-error
(a) $\dim(\frac{1}{2} m v) = \mathsf{M}\mathsf{L}\mathsf{T}^{-1}$, a momentum, and an energy is $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}$. The formula is wrong: it should have $v^{2}$. (b) $\dim(v^{2}/g) = \mathsf{L}^{2}\mathsf{T}^{-2}/(\mathsf{L}\mathsf{T}^{-2}) = \mathsf{L}$, a height. (c) $\dim(Fv) = \mathsf{M}\mathsf{L}\mathsf{T}^{-2} \times \mathsf{L}\mathsf{T}^{-1} = \mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}$, a power. (d) $\dim(\rho g h^{2}) = \mathsf{M}\mathsf{L}^{-3} \times \mathsf{L}\mathsf{T}^{-2} \times \mathsf{L}^{2} = \mathsf{M}\mathsf{T}^{-2}$, and a pressure is $\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$. The formula is wrong: it should have $h$ in place of $h^{2}$.
:::

::: answer exr:dim-sin-degrees
(a) About 0.02 at 30° and 0.18 at 60°. (b) 0.51 % at 10° and 4.7 % at 30°. (c) About 14°.
:::

::: solution exr:dim-sin-degrees
(a) At 30° the line is at 0.524 and the curve at 0.500, a gap of 0.024. At 60° the line is at 1.047 and the curve at 0.866, a gap of 0.181. (b) At 10°, $\theta = 0.17453$ rad and $\sin\theta = 0.17365$, so $\theta$ is 0.51 % above $\sin\theta$. At 30°, $\theta = 0.5236$ rad and $\sin\theta = 0.5000$, an error of 4.7 %. (c) The error is close to $\theta^{2}/6$, which is 1 % at $\theta = \sqrt{0.06} = 0.245$ rad. A numerical solution gives 0.244 rad, which is 14.0°.
:::

::: answer exr:dim-kmh-rule
(a) $d = (0.1894\ \mathrm{m\,h/km})\, v + (0.005884\ \mathrm{m\,h^{2}/km^{2}})\, v^{2}$. (b) 52.8 m, against 53 m in the table.
:::

::: solution exr:dim-kmh-rule
(a) One km/h is $1000/3600 = 0.2778$ m/s. The first constant is $0.6818\ \mathrm{s} \times 0.2778\ \mathrm{m/s}$ per km/h $= 0.1894$ m per km/h. The second is $(0.2778\ \mathrm{m/s})^{2}/(13.11\ \mathrm{m/s^{2}}) = 0.005884$ m per (km/h)². (b) At 80 km/h the rule gives $0.1894 \times 80 + 0.005884 \times 80^{2} = 15.15 + 37.66 = 52.81$ m. The row of 50 mph has 53 m. 50 mph is 80.47 km/h, 0.6 % above 80 km/h, and at that speed the rule gives 53.3 m. The table also rounds to whole metres.
:::

::: answer exr:dim-check-program
On the equations of @exr:dim-find-error the program finds (a) and (d) not homogeneous, and (b) and (c) homogeneous.
:::

::: hint exr:dim-check-program
Store a column as a tuple of three integers, as `(1, 1, -2)` for a force. The column of $x^{p} y^{q}$ is `p*col(x) + q*col(y)`, element by element. A term is a list of pairs of a quantity and a power. Compute the column of each term, put the columns in a set, and print that the equation is homogeneous when the set has one element. Pure numbers such as $\frac{1}{2}$ do not enter the columns.
:::
