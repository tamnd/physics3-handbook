---
title: Rising liquids and spreading drops
---

Dip the corner of a paper towel into coloured water. The colour climbs the paper fast at first and then more and more slowly. You met a front that slows down in this way in @sec:ssm-diffusion, where it moved as the square root of the time. Here no molecule diffuses. The water flows through the narrow gaps between the fibres, pulled up by the surface tension and held back by the viscosity. This section finds the law of the front, and then the law of a drop of oil that spreads on a plate.

## Water in a narrow tube

Start with a glass tube of the inner radius $r_\text{t}$, held upright with its end in water. Chapter 5 found the height where the water stops, the law of Jurin in @sec:bpi-theorem. Here the question is how the water gets there. The surface of the water is curved in the tube, and the surface tension $\gamma_\mathrm{s}$ pulls it up. When the water wets the glass at the contact angle $\theta$, the pull gives the pressure difference
$$ \Delta p = \frac{2 \gamma_\mathrm{s} \cos\theta}{r_\text{t}} $$ {#eq:ssm-laplace}
across the curved surface. This pressure pushes the column up the tube. The viscosity $\mu$ of the water resists the flow along the wall, and the resistance grows with the length of the column.

Take first a column that is still short, so that its weight is small next to the pull. The flow in a narrow tube is the flow of Poiseuille, with the mean speed $r_\text{t}^{2} \Delta p/(8 \mu h)$ for a column of the height $h$. This mean speed is the speed of the top, $\mathrm{d}h/\mathrm{d}t$. Put in @eq:ssm-laplace:
$$ h\, \frac{\mathrm{d}h}{\mathrm{d}t} = \frac{\gamma_\mathrm{s} r_\text{t} \cos\theta}{4 \mu} . $$
The right side is a constant, so $h^{2}$ grows in proportion to the time. With $h = 0$ at $t = 0$,
$$ h = \sqrt{\frac{\gamma_\mathrm{s} r_\text{t} \cos\theta}{2 \mu}\, t} . $$ {#eq:ssm-washburn}
This is the **law of Lucas and Washburn**. Lucas found it in 1918 [@lucas1918], and Washburn found it again in 1921 [@washburn1921].

The group under the root has the unit of $D$, square metres per second. So the front of the column moves as the front of the ink in @eq:ssm-width, with the coefficient $\gamma_\mathrm{s} r_\text{t} \cos\theta/(2\mu)$ in place of $2D$. The reason is the same as for diffusion. The push is fixed, and the resistance grows in proportion to the distance already covered. Each new millimetre takes longer than the one before.

The law needs one more condition. At the start the water must first get moving, and the flow of Poiseuille needs time to set up. With $\rho$ the density of the water, this start time is about $\rho r_\text{t}^{2}/(8\mu)$. Before it, the inertia of the water limits the rise, and @eq:ssm-washburn holds only after it. In a tube of 0.05 mm the start time is 0.3 ms, but in a tube of 0.5 mm it is 31 ms. That is why the tubes in this section are narrow.

::: example ex:ssm-tube-rise (Water in a thin tube)
Water at 20 °C rises in a clean glass tube of the inner radius 0.05 mm. Find the time to reach 1 cm and the time to reach 4 cm, if the weight of the column is small.

*Solution.* For water, $\gamma_\mathrm{s} = \qty{0.072}{N/m}$ and $\mu = \qty{1.0e-3}{Pa.s}$, and $\theta$ is near zero in clean glass. The coefficient of @eq:ssm-washburn is
$$ \frac{\gamma_\mathrm{s} r_\text{t}}{2 \mu} = \frac{\qty{0.072}{N/m} \times \qty{0.05e-3}{m}}{2 \times \qty{1.0e-3}{Pa.s}} = \qty{1.8e-3}{m^2/s} . $$
For 1 cm, $t = h^{2}/\qty{1.8e-3}{m^2/s} = \qty{0.056}{s}$. For 4 cm, $t$ grows by the factor $4^{2} = 16$, to 0.89 s.

*Check.* The start time $\rho r_\text{t}^{2}/(8\mu)$ is 0.3 ms, far below 0.056 s, so the law holds from the first centimetre on.
:::

## Gravity stops the rise

As the column grows, its weight $w h$ per unit area of the tube comes near the pull $\Delta p$. Here $w$ is the weight per unit volume of the water, its density times the acceleration of free fall. The pressure that drives the flow is then $\Delta p - w h$, and the column stops where the two are equal. That is at the height of Jurin,
$$ h_\text{J} = \frac{2 \gamma_\mathrm{s} \cos\theta}{w r_\text{t}} . $$ {#eq:ssm-jurin}
With the weight, the problem has a length of its own, $h_\text{J}$. It also has a time of its own, the time to cover a good part of it. So the rise is self-similar only while $h$ is much smaller than $h_\text{J}$. The time scale is
$$ \tau_\text{J} = \frac{8 \mu h_\text{J}}{w r_\text{t}^{2}} , $$ {#eq:ssm-tau-jurin}
the time that the column needs to rise a distance of the order of $h_\text{J}$ at the speed of the start.

@fig:ssm-tubes plots the rise in tubes of the radii 0.05 mm and 0.1 mm. In the narrow tube, $h_\text{J} = \qty{29}{cm}$ and $\tau_\text{J} = \qty{96}{s}$. For the wide tube, $h_\text{J}$ is half as large, and $\tau_\text{J}$ is 8 times shorter, 12 s. In the first second the narrow tube stays within 5 % of @eq:ssm-washburn. After 60 s it stands at 22 cm, while @eq:ssm-washburn would give 33 cm. The wide tube fills faster at the start, but it stops lower and sooner.

::: figure fig:ssm-tubes {fig=f1-10-tubes width=0.8}
The height of water in two clean glass tubes against the time, from the equation of the flow with the weight of the column. Dashed: the law of Lucas and Washburn, @eq:ssm-washburn. Dotted: the heights of Jurin, 29 cm and 15 cm.
:::

A paper towel is a tangle of fibres, with gaps of a few tens of micrometres between them. It acts like a bundle of narrow, crooked tubes. The law keeps its form $h \propto \sqrt{t}$. But the coefficient depends on the size and the shape of the gaps, and a ruler cannot give it. You measure it, in @sec:ssm-wicking-lab. The narrow gaps give a high $h_\text{J}$, so the paper stays in the self-similar regime for minutes, and a phone can film it.

::: example ex:ssm-strip-five (Five centimetres of paper)
The wet front in a strip of paper towel is 1 cm above the water after 4 s. Find when it is 5 cm above the water, if the strip stays in the self-similar regime.

*Solution.* By @eq:ssm-washburn, $t$ grows as $h^{2}$. Five times the height takes $5^{2} = 25$ times the time, so $t = 25 \times \qty{4}{s} = \qty{100}{s}$. The coefficient does not have to be known. One reading fixes it, and the law gives all the other times.

*Check.* The front covers the first centimetre in 4 s and the fifth in $100 - 64 = 36$ s. The rise slows down, as the root law says.
:::

## A drop that spreads

Put a small drop of silicone oil on a clean glass plate. The oil wets the glass completely, and the drop spreads into a thin round cap. Its radius $R$ grows for hours, and each hour adds less than the one before. Tanner measured this spreading in 1979 [@tanner1979]. He found that $R$ grows as the tenth root of the time:
$$ R \propto t^{1/10} . $$ {#eq:ssm-tanner}
This is the **law of Tanner**.

Try to find the exponent from the dimensions. The radius depends on the volume $V$ of the drop, on $\gamma_\mathrm{s}/\mu$, which is a speed, and on $t$. The pi theorem gives two groups, $R/V^{1/3}$ and $\gamma_\mathrm{s} t/(\mu V^{1/3})$. Their relation can be any function, so the dimensions by themselves do not give the exponent 1/10. They need one more fact about the physics.

The fact is the law of the moving edge. Near the edge of a spreading drop, the angle $\theta$ between the oil and the plate is small. The edge moves with the speed $\mathrm{d}R/\mathrm{d}t \approx (\gamma_\mathrm{s}/\mu)\, \theta^{3}/C$, where $C$ is a number near 90 that changes slowly with the size of the drop [@degennes1985]. A thin cap of the radius $R$ has the angle $\theta \approx 4V/(\pi R^{3})$ at its edge. So
$$ R^{9} \frac{\mathrm{d}R}{\mathrm{d}t} = \frac{\gamma_\mathrm{s}}{C \mu} \left( \frac{4V}{\pi} \right)^{3} , $$
and $R^{10}$ grows in proportion to the time. The exponent comes from the power 3 in the law of the edge and the power 3 in the angle of the cap.

@fig:ssm-tanner shows how slow this is. For a drop of $\qty{1}{mm^3}$ of an oil with $\gamma_\mathrm{s}/\mu = \qty{0.2}{m/s}$, the radius is 2.3 mm after 100 s and 2.9 mm after 1000 s. Ten times more time gives only 26 % more radius, since $10^{1/10} = 1.26$. The angle at the edge falls from about 6° to about 3° in the same time. The spreading is self-similar, since the shape of the cap stays the same while it widens. But the dimensions do not give its exponent, as @sec:ssm-limits explains.

::: figure fig:ssm-tanner {fig=f1-10-tanner width=0.8}
The radius of a drop of silicone oil of $\qty{1}{mm^3}$ on glass against the time, on log scales. The curve comes from the law of the edge with $C = 90$. The line has the slope 1/10. The angle at the edge is given at four times.
:::

::: check chk:ssm-rising-liquids
1. Water rises 1 cm in a tube in 0.05 s. How long does it take to rise 3 cm, while the weight is small?
2. Find the height of Jurin of a clean glass tube of the inner radius 0.02 mm, for water.
3. A spreading drop has the radius 2 mm. How much longer must you wait for it to reach 4 mm than for it to reach 2 mm?
:::
