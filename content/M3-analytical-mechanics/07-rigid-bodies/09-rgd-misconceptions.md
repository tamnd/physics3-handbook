---
title: Misconceptions
---

Five [wrong ideas]{.idx key="misconceptions!about rigid bodies"} about turning bodies are common, also among students who can work the examples of this chapter. Each one below comes with the evidence against it.

::: misconception mis:rgd-l-along-omega (The angular momentum always points along the spin)
It does so only when the spin lies along a principal axis (@sec:rgd-principal-axes). In general $\mathbf{L} = \mathsf{I}\boldsymbol\omega$ leans away from $\boldsymbol\omega$. In the crooked grinder disc the two are $0.50^\circ$ apart, and that small angle needs a torque of \qty{2.26}{N m} (@ex:rgd-crooked-disc). In a free body $\mathbf{L}$ stays put while $\boldsymbol\omega$ moves. During a flip of the phone the spin swings from axis 2 into the plane of axes 1 and 3, with $0.99\,\Omega$ about axis 1 and $0.79\,\Omega$ about axis 3. It then goes on to the far end of axis 2. The angular momentum does not move at all.
:::

::: misconception mis:rgd-torque (The flip needs a torque)
Nothing pushes the phone in the air, and gravity gives no torque about its centre of mass. Euler's equations with $\boldsymbol\tau = \mathbf{0}$ produce the flips by themselves (@sec:rgd-intermediate-axis). The products $(I_j - I_k)\,\omega_j\omega_k$ come from the turning of the body axes, not from a push. Through each flip $K$ and $L$ stay the same, @eq:rgd-conserved. What turns over is the body, under an angular momentum that stays fixed in the room (@fig:rgd-euler).
:::

::: misconception mis:rgd-air (The middle axis is unstable because of the air)
The proof of @eq:rgd-growth uses a rigid body with no air, no friction and no flexing parts. Air drag on a tossed phone is small, and it slows all three parts of the spin. It cannot pick out the middle axis. A computer solution of @eq:rgd-euler with no air at all gives @fig:rgd-opening, with a flip every \qty{1.61}{s}. Losses do change one thing. A body that flexes slides toward its axis of greatest moment. So even a spin about its axis of least moment slowly goes over into a spin about the axis of greatest moment (@sec:rgd-kinetic-energy).
:::

::: misconception mis:rgd-no-symmetry (A body with no symmetry has no principal axes)
Every rigid body has three principal axes at right angles through any point. They are the eigenvectors of the real symmetric matrix $\mathsf{I}$, which always has three such eigenvectors (@sec:eig-symmetric). Symmetry only helps to find them, as in @sec:rgd-principal-axes. A potato has principal axes, and so does a phone about the corner of its face. There two of them lie $21.8^\circ$ from the edges, where no mirror plane points (@ex:rgd-phone-corner).
:::

::: misconception mis:rgd-moon (The axis of the Earth wanders because of the Moon)
The Moon and the Sun pull on the bulge of the Earth. Their torque turns the axis slowly in space, which is the precession and the nutation of the next chapter. The wandering of the pole across the ground is another motion. Its main part, with a period of about 433 days, is the free wobble of @sec:rgd-free-top, which needs no torque. A second part, with a period of one year, comes from air and water that move with the seasons [@gross2015]. Neither of the two follows the month of the Moon.
:::
