---
title: Summary
---

- For one input, $u(y) = \lvert f'(x) \rvert u(x)$: a band of the input goes up to the tangent and across. The rule drops the second-order term of a Taylor expansion, so it holds where the slope changes little across $\pm u(x)$ and is not zero. An angle enters in radians. A square doubles a relative uncertainty, a square root halves it, and a reciprocal keeps it. The tile of side 300.0(5) mm has the area 90 000 mm² with $u = \qty{300}{mm^2}$.
- For many independent inputs, the sensitivity coefficient $c_i = \partial f/\partial X_i$, taken at the estimates, is the slope of the model along each input. The tangent plane and the variance of a linear sum give the law of propagation of uncertainty, $u_\mathrm{c}^2(y) = \sum_i c_i^2 u^2(x_i)$. It needs independent inputs, a model nearly linear across the uncertainties, and coefficients taken at the estimates. For the pendulum with $L = 0.800(2)$ m and $T = 1.794(2)$ s, $g = \qty{9.813}{m/s^2}$ with $u_\mathrm{c}(g) = \qty{0.033}{m/s^2}$; the length holds 55.7 percent of the variance.
- For a product of powers, $Y = c X_1^{p_1} \cdots X_N^{p_N}$, the relative standard uncertainties add in quadrature, each times its power: $u_\mathrm{r}^2(y) = \sum_i p_i^2 u_\mathrm{r}^2(x_i)$. The factor 2 on $T$ makes a period known to 0.11 percent contribute 0.22 percent to $g$. A ball of diameter 25.40(2) mm has a volume known to 0.236 percent.
- Propagation designs a measurement. Timing $n$ periods by hand gives $u(T) = u_\mathrm{run}/n$, and 32 periods match the period to a length known to 0.25 percent. The angle of sight contributes $2u(\theta)/\sin 2\theta$ to the height of a tree, smallest at 45 degrees and flat from 30 to 60. A tree at 40 degrees from 20.00 m is 16.78 m above the phone with $u_\mathrm{c} = \qty{0.30}{m}$. A longer pendulum is always better by hand, but beyond 0.32 m the timing dominates.
- The line fails where the curve bends across the band. The mean shifts by $\tfrac{1}{2} f'' u^2$, and for a normal input the variance gains $\tfrac{1}{2} f''^2 u^4 + f' f''' u^4$. A tower at 85 degrees from 5 m has steps of $+6.38$ and $-5.22$ m against 5.74 m from the law, and 100 000 simulated angles give a standard deviation of 6.01 m. The test is to step each input by $\pm u$: if the two changes differ by more than about 10 percent, or have the same sign, the law fails.
- Cavendish's density of the Earth, 5483.5 kg/m³ with $u = \qty{39.7}{kg/m^3}$, gives $G = 3g/(4\pi R\rho) = \qty{6.71e-11}{N m^2/kg^2}$ with $u_\mathrm{r} = 0.73$ percent, 97.7 percent of it from the density. It lies 0.74 combined standard uncertainties from CODATA 2022.
- In the simulated lab, a tree sighted from 8, 15 and 40 m gives 16.80(17), 16.59(14) and 16.33(27) m. The smallest uncertainty is at 15 m, near 45 degrees, as predicted. The three results share the eye height and the zero of the inclination, so they are correlated.
- Six misconceptions are to be avoided. Relative uncertainties of a product do not add, and a square does not keep the relative uncertainty of its root. Small input uncertainties can give a large output uncertainty, and the law is not exact. The angle of sight matters, and a step of one uncertainty does not always match the derivative.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $c_i$ | the change of $y$ per unit change of $x_i$ | @sec:prp-law |
| $u_\mathrm{r}(x)$ | the relative standard uncertainty of $x$ | @sec:prp-products |
| $p_i$ | the power of the input $X_i$ in a product of powers | @sec:prp-products |
| $n$ | the number of periods timed in one run | @sec:prp-design |
| $H$ | the height of a top above the phone | @sec:prp-design |
| $d$ | the distance along the ground to the point under the top | @sec:prp-design |
| $\theta$ | the angle of sight above the horizontal | @sec:prp-design |
| $h_\mathrm{e}$ | the height of the phone at the eye above the ground | @sec:prp-height-lab |
| $G$ | the Newtonian constant of gravitation | @sec:prp-cavendish-g |
| $R$ | the mean radius of the Earth | @sec:prp-cavendish-g |
| $\rho$ | the mean density of the Earth | @sec:prp-cavendish-g |
