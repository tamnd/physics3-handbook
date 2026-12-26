---
title: The dimensionless numbers
---

A dimensionless number has the same value in every system of units (@sec:dim-dimensionless). The ones in this table each compare two effects, or fix the form of a law. The last column names the place where the book brings each one in.

| Number | Definition | What it compares or fixes | Where |
| --- | --- | --- | --- |
| angle | $\theta = s/r$ | an arc and its radius | @sec:dim-dimensionless |
| group of the pendulum | $T\sqrt{g/L}$ | the period and the time of a fall through $L$; fixed for small swings | @eq:bpi-pendulum-groups |
| drag coefficient | $C_\mathrm{D} = F/(\frac{1}{2}\rho v^{2} A)$ | the drag and the momentum that the fluid brings to the body | @eq:bpi-cd |
| Reynolds number | $\mathrm{Re} = \rho v L/\eta = vL/\nu$ | inertia and viscosity | @eq:smy-re |
| Froude number | $\mathrm{Fr} = v^{2}/(gL)$ | inertia and gravity; a walk needs $\mathrm{Fr} \le 1$ | @eq:smy-fr, @eq:smy-walk-limit |
| group of the blast | $E t^{2}/(\rho_0 R^{5})$ | the energy of a blast and the energy of the air it has moved; 0.851 for $\gamma = 1.4$ | @eq:bpi-blast, @eq:ssm-alpha |
| ratio of the heat capacities | $\gamma$ | 1.4 for air; it sets the constant of the blast | @sec:bpi-trinity |
| similarity variable of diffusion | $\eta = x/\sqrt{Dt}$ | a distance and the length that diffusion covers in the time $t$ | @eq:ssm-eta |
| similarity variable of the blast | $\xi = r/R(t)$ | a radius and the radius of the front | @eq:ssm-xi |
| Bond number | $\mathrm{Bo} = \rho g L^{2}/\gamma$ | weight and surface tension; 1 at the capillary length, 2.7 mm for water | @eq:phe-bond |

In the blast, $\gamma$ is the ratio of the heat capacities. In the Bond number, $\gamma$ is the surface tension. The two rows use the letter as their chapters do.

Two rules from Chapters 5 and 6 go with the table. A law between $n$ quantities with a dimension matrix of rank $r$ is a law between $n - r$ groups (@eq:bpi-pi). And a model behaves like the body that it models only when every group of the problem has the same value for both (@sec:smy-similarity). When two groups cannot both match, as the Reynolds and the Froude numbers of a ship, the test of the model needs a correction (@sec:smy-model-tests).
