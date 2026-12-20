---
title: Summary
---

- The Moon test. The Moon moves on a near circle of radius $r = 60.3R_\oplus$ with the period \qty{27.32}{d}, so its acceleration toward the Earth is $4\pi^2 r/T^2 = \qty{2.72e-3}{m/s^2}$ (@eq:moon-acceleration). That is $g/3600$, close to $g(R_\oplus/r)^2$: the pull of the Earth falls as the inverse square of the distance from its centre (@xp:moon-test). The moons of Jupiter give the same law, with the slope $-2$ on a log-log graph.
- The law of gravitation. Two point masses attract each other with the force $\mathbf{F}_\text{1 on 2} = -Gm_1m_2\hat{\mathbf{r}}/r^2$ (@law:gravitation), with $G = \const[3]{G}$ for all pairs. The two forces are an interaction pair of the third law. The pulls of many bodies add as vectors.
- The gravitational field. The field $\mathbf{g} = \mathbf{F}/m$ is the force on a small test body per unit mass (@def:gravitational-field). For a point mass it is $-GM\hat{\mathbf{r}}/r^2$. The fields of many bodies add. Between the Earth and the Moon the field is zero at 0.900 of the distance from the Earth.
- Gravitational and inertial mass. The mass in the law of gravitation and the mass in the second law are equal, to a few parts in $10^{15}$. So all bodies fall with the same acceleration $\mathbf{g}$ where the air does not matter.
- The shell theorem. A thin uniform shell pulls a body outside as if all its mass were at its centre, and gives zero field at every point inside (@eq:shell-theorem). The proof adds the pulls of rings (@der:shell-theorem). So a ball whose density depends only on $r$ pulls a body outside as a point mass at its centre.
- The field inside a ball. At the radius $r$ inside a ball, $g = Gm(r)/r^2$, where $m(r)$ is the mass inside $r$ (@eq:field-inside-ball). For a uniform ball, $g = g_\text{s}r/R$. In the real Earth, with its dense core, $g$ stays near \qty{10}{m/s^2} through the mantle and peaks at \qty{10.7}{m/s^2} at the top of the core.
- The tunnel through the Earth. In a uniform Earth the force along any straight tunnel is $-mg_\text{s}x/R$, so a ball moves in simple harmonic motion with the period $2\pi\sqrt{R/g_\text{s}}$, about 84 minutes. In the Earth of PREM the trip through the centre takes 38.2 minutes, not 42.
- Potential energy. The work of gravity depends only on the end distances (@eq:work-gravitation), so gravity is conservative. With the zero at infinity, $U = -GMm/r$ (@der:gravitational-potential-energy). Near the ground the change is $mg_\text{s}h(1 - h/R + \cdots)$, so $mgh$ is its first term, good to about $h/R$.
- The potential. $\Phi = U/m = -GM/r$ outside a spherical body, and the field is $\mathbf{g} = -\nabla\Phi$. Inside a uniform ball $\Phi = -GM(3R^2 - r^2)/(2R^3)$.
- The escape speed. A body escapes when its energy $\tfrac12 mv^2 - GMm/r$ is not negative, that is when $v \ge v_\text{esc} = \sqrt{2GM/r}$ (@der:escape-speed), whatever its mass and the direction of its velocity: \qty{11.2}{km/s} from the Earth and \qty{2.38}{km/s} from the Moon.
- g on the real Earth. $g$ falls by about \qty{3.1e-6}{m/s^2} for each metre of height, and is 0.88 of its ground value at the height of the ISS. The rotation and the flattened shape make it grow from \qty{9.780}{m/s^2} at the equator to \qty{9.832}{m/s^2} at the poles (@eq:normal-gravity). Buried masses add small anomalies. The standard $g_\text{n} = \const{g_n}$ is fixed by agreement.
- Weighing the Earth. A torsion balance turns by $\theta$ under a torque, and its period gives the torsion constant $\kappa = 4\pi^2I/T^2$. So $G = 2\pi^2Lr^2\theta/(MT^2)$ (@eq:cavendish-g). The 29 values of Cavendish give the mean density 5.448(41) times that of water, and $G = \qty{6.75(5)e-11}{m^3 kg^-1 s^-2}$, 1.1 percent above the value of today. $G$ is the least well known of the fundamental constants, to 2.2 parts in $10^5$.
- The labs. A phone pendulum, with $T^2L$ plotted against $L^2$, gives the local $g$ to about 0.2 percent. The data of Cavendish give the density of the Earth with its uncertainty. @fig:summary-gravitation puts the field, the potential and the balance side by side.

::: figure fig:summary-gravitation {fig=m1-11-summary-gravitation width=1}
The chapter on one page. (a) The field $g(r)$ of the Earth from the centre to four radii: growing inside, with its peak at the core, and falling as $1/r^2$ outside. (b) The potential $\Phi(r)$, with the energy of escape at zero. (c) The torsion balance, which gives $G$ and the mass of the Earth.
:::

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| centripetal acceleration of a circular orbit | $a$ | $4\pi^2 r/T^2$ | $\mathrm{m/s^2}$ |
| force of gravity between point masses | $F$ | $Gm_1m_2/r^2$ | N |
| gravitational constant | $G$ | $\const[3]{G}$ | $\mathrm{N\,m^2/kg^2}$ |
| gravitational field | $\mathbf{g}$ | $\mathbf{F}/m$ | $\mathrm{N/kg} = \mathrm{m/s^2}$ |
| field of a point mass or a ball, outside | $g$ | $GM/r^2$ | $\mathrm{m/s^2}$ |
| field inside a spherical body | $g$ | $Gm(r)/r^2$ | $\mathrm{m/s^2}$ |
| field inside a uniform ball | $g$ | $g_\text{s}r/R$ | $\mathrm{m/s^2}$ |
| period of a tunnel through a uniform ball | $T$ | $2\pi\sqrt{R/g_\text{s}}$ | s |
| potential energy of two masses | $U$ | $-GMm/r$ | J |
| gravitational potential | $\Phi$ | $-GM/r$ | $\mathrm{J/kg}$ |
| escape speed | $v_\text{esc}$ | $\sqrt{2GM/r}$ | $\mathrm{m/s}$ |
| field at the height $h$ | $g$ | $g_\text{s}R^2/(R + h)^2$ | $\mathrm{m/s^2}$ |
| torsion constant from the period | $\kappa$ | $4\pi^2I/T^2$ | $\mathrm{N\,m/rad}$ |
| $G$ from the torsion balance | $G$ | $2\pi^2Lr^2\theta/(MT^2)$ | $\mathrm{m^3\,kg^{-1}\,s^{-2}}$ |
| mean density of the Earth | $\rho$ | $3g_\text{s}/(4\pi GR)$ | $\mathrm{kg/m^3}$ |
