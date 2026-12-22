---
title: The energy of the Trinity test
---

Now the question of the chapter. An explosion puts the energy $E$ into a small volume of air in a short time. A shock front runs out into the air, and behind it is the hot fireball. Taylor took the radius $R$ of the front at the time $t$ to depend on three quantities [@taylor1950a]. They are $E$, the density $\rho_0$ of the air before the shock and the ratio $\gamma$ of the heat capacities of the air.

## The groups of the blast

The list $R$, $t$, $E$, $\rho_0$, $\gamma$ has $n = 5$. The dimension of $E$ is $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}$, and $\gamma$ has the dimension 1. The columns of $R$, $t$ and $\rho_0$ are independent, so $r = 3$ and $k = 2$. Take $\rho_0$, $R$ and $t$ as the repeating quantities. The energy $\rho_0 R^{5} t^{-2}$ has the dimension of $E$, so the two groups are
$$ \Pi_1 = \frac{E t^{2}}{\rho_0 R^{5}} , \qquad \Pi_2 = \gamma . $$
The law is $\Pi_1 = f(\gamma)$. Solve it for the radius:
$$ R = S(\gamma) \left( \frac{E t^{2}}{\rho_0} \right)^{1/5} , $$ {#eq:bpi-blast}
with a dimensionless function $S$ of $\gamma$ [@taylor1950a]. For one explosion in air, $S$ is a fixed number, and the radius grows as $t^{2/5}$.

The law holds under three conditions.

- *A point release.* The energy comes out in a volume much smaller than the fireball and in a time much shorter than $t$. The size and the mass of the bomb are then not on the list.
- *A strong shock.* The pressure behind the front is much larger than the pressure $p_0$ of the air ahead of it, so $p_0$ is not on the list. With $p_0$ on the list, a third group $p_0 t^{6/5}/(E^{2/5}\rho_0^{3/5})$ comes in, and the law is no longer a power law.
- *Uniform air.* The air has one density and one $\gamma$, with no wind and no layers.

## Taylor's data

The data set `taylor-trinity` holds the 25 radii and times of Table 1 of Taylor, from 11.1 m at 0.10 ms to 185 m at 62 ms [@taylor1950b]. On log-log axes @eq:bpi-blast is a line of slope $\frac{2}{5}$, and @fig:bpi-trinity-loglog shows the points. As Taylor did, fit the points from 19.9 m on, which leaves out the first point [@taylor1950b]. The fit by least squares to the 24 points gives the slope $0.390 \pm 0.002$.

::: figure fig:bpi-trinity-loglog {fig=f1-05-trinity-loglog width=1 interactive=bpi-trinity-front}
The radius of the Trinity fireball against the time, on log-log axes, from Table 1 of Taylor. The first point is hollow. The line has the slope $\frac{2}{5}$ of @eq:bpi-blast and the energy of the mean of @ex:bpi-trinity-energy.
:::

The slope is close to $\frac{2}{5}$, over a range of 260 in the time. It is still 5 standard uncertainties below $\frac{2}{5}$, so the law is not exact over the whole range. The uncertainty of the fit comes from the scatter of the points only, and it does not include a slow change of the conditions. The front slows down, and its pressure falls. At 62 ms the speed of the front is about $\frac{2}{5}R/t = \qty{1.2}{km/s}$, and $\rho_0$ times its square is 1.7 MPa, about 17 times the pressure of the air, 0.1 MPa. The strong shock is weaker at the end of the range, and the late points fall a little below the line.

The first point is far below the line. At 0.10 ms the fireball has a radius of 11 m only, and the energy may not yet be all in the motion of the air. The condition of a point release does not hold well that early.

::: example ex:bpi-trinity-energy (The energy from one frame)
At $t = \qty{25.0}{ms}$ the radius is $R = \qty{130}{m}$. Take $\rho_0 = \qty{1.2}{kg/m^3}$ and $S = 1$. Find $E$ in joules and in kilotons of TNT, where one kiloton is $\qty{4.184e12}{J}$.

*The energy.* From @eq:bpi-blast with $S = 1$, $E = \rho_0 R^{5}/t^{2} = 1.2 \times 130^{5}/0.0250^{2} = \qty{7.13e13}{J}$.

*In kilotons.* $7.13 \times 10^{13}/(4.184 \times 10^{12}) = 17.0$ kt.

*All the points.* Each point of the data gives one value of $E$ in the same way. The geometric mean of the 24 points of the fit is $\qty{8.15e13}{J}$, or 19.5 kt. The values of single points differ from the mean by a factor of 1.12 as a standard deviation. The standard uncertainty of the mean from this scatter is 0.5 kt.

*Check.* A radius 10 % too large gives an energy $1.1^{5} = 1.61$ times too large. The energy depends strongly on $R$, so a small error of a radius makes a large error of $E$.
:::

@fig:bpi-trinity-energy shows the energy from each point. The values rise to about 22 kt near 1 ms and fall slowly to about 16 kt at 62 ms. That is the trend of the slope of 0.390.

::: figure fig:bpi-trinity-energy {fig=f1-05-trinity-energy width=1}
The energy from each point of Taylor's table with $S = 1$, in kilotons of TNT, against the time on a log axis. The first point is hollow. The dashed line is the geometric mean of the other points. The dotted line is the estimate of Taylor, and the band is the yield of Selby and colleagues with its uncertainty.
:::

## The constant and the yield

The groups cannot give $S(\gamma)$. Taylor found it from a numerical solution of the equations of the flow for air, and Chapter 10 finds it as a self-similar solution. For air $S$ is near 1. The energy goes as $S^{-5}$, so a constant 3 % larger than 1 lowers the mean of 19.5 kt by 14 %. Taylor gave 16.8 kt [@taylor1950b]. In 2021 Selby and colleagues measured the fission products in the glass of the site, and found $24.8 \pm 2.0$ kt [@selby2021]. This value is 27 % above the estimate with $S = 1$, and a constant of 0.95 would give it.

So one page of dimensional analysis and a table of radii give the energy of the explosion to about 30 %. Taylor needed neither the secret yield nor secret data, because the photographs were public. The groups also answer the question of the opening. By @eq:bpi-blast the time goes as $R^{5/2}$, so the time to double the radius is $2^{5/2} = 5.66$ times longer. A front at 25 m at 0.38 ms comes to 50 m at 2.15 ms. Taylor's table gives 48.7 m at 1.93 ms.

::: check chk:bpi-trinity
1. The energy is 8 times larger and the air is the same. By what factor is the radius larger at one time?
2. By what factor does the radius grow from 1 ms to 32 ms?
3. Why does the pressure of the air ahead of the front not come in the law?
:::
