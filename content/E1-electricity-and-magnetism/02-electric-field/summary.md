---
title: Summary
---

- The field. A charge changes the space round it: it makes an electric field there. The field at a point is the force on a small test charge $q_0$ at that point, divided by $q_0$: $\mathbf{E} = \mathbf{F}/q_0$, in N/C (@def:efl-field). A charge $q$ at that point feels $\mathbf{F} = q\mathbf{E}$, along $\mathbf{E}$ for $q > 0$ and against it for $q < 0$.
- Point charges. A point charge $q$ gives $\mathbf{E} = kq\,\hat{\mathbf{r}}/r^2$ (@eq:efl-point), away from a positive charge and toward a negative one. The fields of several charges add as vectors (@eq:efl-superposition). Midway between $\pm \qty{5.0}{nC}$ \qty{10}{cm} apart, the two fields add to $\qty{3.6e4}{N/C}$.
- How strong. Fields in nature go from about \qty{100}{N/C} in fair weather to $\qty{5e11}{N/C}$ at the electron of a hydrogen atom and about $\qty{2e21}{N/C}$ at the surface of a uranium nucleus. Air breaks down near $\qty{3e6}{N/C}$, and a spark jumps.
- Field lines. A field line follows the direction of $\mathbf{E}$ at each point (@def:efl-field-line). Lines start on positive charges and end on negative ones or go away to large distances. Their number is in proportion to the charge, they never cross where $\mathbf{E} \neq 0$, and their density shows the strength of the field. A computer draws them by solving $\mathrm{d}\mathbf{r}/\mathrm{d}s = \mathbf{E}/|\mathbf{E}|$ (@eq:efl-line-ode).
- The dipole. Two charges $\pm q$ at the distance $d$ have the dipole moment $\mathbf{p} = q\mathbf{d}$, from $-q$ to $+q$ (@def:efl-dipole). Far away, the field is $2kp/r^3$ on the axis, along $\mathbf{p}$, and $kp/r^3$ on the bisector, against $\mathbf{p}$ (@eq:efl-dipole-far). At $5d$ these limits are within 2 % of the exact field. A water molecule is a dipole with $p = \qty{6.2e-30}{C m}$.
- Continuous charge. Cut the body into pieces $\mathrm{d}q = \lambda\,\mathrm{d}l$, $\sigma\,\mathrm{d}A$ or $\rho\,\mathrm{d}V$, and integrate the fields of the pieces (@eq:efl-continuous). Use the symmetry to drop the parts that cancel, and check the result far away and close up.
- Four shapes. A rod gives $kQ/(x\sqrt{x^2 + L^2/4})$ on its bisector (@eq:efl-rod), and close to a long line $2k\lambda/x$ (@eq:efl-line). A ring gives $kQz/(z^2 + R^2)^{3/2}$ on its axis (@eq:efl-ring). A disc gives $(\sigma/2\varepsilon_0)(1 - z/\sqrt{z^2 + R^2})$ (@eq:efl-disc), and an infinite plane $\sigma/2\varepsilon_0$ at every distance (@eq:efl-plane). Two planes with $\pm\sigma$ give $\sigma/\varepsilon_0$ between them and zero outside.
- Motion. A uniform field has the same size and direction everywhere (@def:efl-uniform-field). In it a charge has the constant acceleration $q\mathbf{E}/m$, and a charge that enters at right angles to $\mathbf{E}$ moves on the parabola $y = qEx^2/(2mv_0^2)$ (@eq:efl-parabola). Plates of length $l$ turn it by $\tan\theta = qEl/(mv_0^2)$ (@eq:efl-deflection). A cathode-ray tube and an ink-jet printer steer electrons and drops this way. Thomson balanced this deflection against a magnetic one and found $m/e$ for cathode rays, a thousand times less than for the hydrogen ion (@eq:efl-thomson).
- A dipole in a field. A uniform field gives a dipole no net force but the torque $\boldsymbol{\tau} = \mathbf{p} \times \mathbf{E}$ (@eq:efl-dipole-torque) and the energy $U = -\mathbf{p}\cdot\mathbf{E}$ (@eq:efl-dipole-energy). A non-uniform field pulls a dipole along $\mathbf{E}$ toward the stronger field, $F_z = p\,\mathrm{d}E/\mathrm{d}z$ (@eq:efl-dipole-force). At room temperature a field of $10^5\ \mathrm{N/C}$ hardly lines up water molecules, but the field near an ion does.
- The can meter. A foil leaf on a soda can stands out with $\sin\theta \propto E^2$ (@eq:efl-can-meter). A log-log fit of the angle against the distance of a charged balloon gives the field as $r^{-1.95 \pm 0.11}$, in agreement with $1/r^2$.

@fig:efl-summary-laws shows how the field falls with the distance for the shapes of the chapter.

::: figure fig:efl-summary-laws {fig=e1-02-summary-laws width=0.8}
How the field falls with the distance $r$, each set to 1 at $r = 1$, on log-log axes. An infinite plane gives the same field at every distance, a long line $1/r$, a point charge $1/r^2$ and a dipole far away $1/r^3$. The slope of each line is the power of $r$.
:::

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| electric field | $\mathbf{E}$ | $\mathbf{F}/q_0$ | N/C |
| field of a point charge | $E$ | $k\lvert q\rvert/r^2$ | N/C |
| Coulomb constant | $k$ | $1/(4\pi\varepsilon_0) = 8.99 \times 10^9$ | N m²/C² |
| dipole moment | $\mathbf{p}$ | $q\mathbf{d}$ | C m |
| dipole field far away, on the axis | $E$ | $2kp/r^3$ | N/C |
| dipole field far away, on the bisector | $E$ | $kp/r^3$ | N/C |
| line charge density | $\lambda$ | $\mathrm{d}q/\mathrm{d}l$ | C/m |
| surface charge density | $\sigma$ | $\mathrm{d}q/\mathrm{d}A$ | C/m² |
| volume charge density | $\rho$ | $\mathrm{d}q/\mathrm{d}V$ | C/m³ |
| field near a long line | $E$ | $2k\lambda/x$ | N/C |
| field of an infinite plane | $E$ | $\sigma/2\varepsilon_0$ | N/C |
| path in a uniform field | $y$ | $qEx^2/(2mv_0^2)$ | m |
| deflection angle | $\tan\theta$ | $qEl/(mv_0^2)$ | none |
| torque on a dipole | $\boldsymbol{\tau}$ | $\mathbf{p} \times \mathbf{E}$ | N m |
| energy of a dipole | $U$ | $-\mathbf{p}\cdot\mathbf{E}$ | J |
