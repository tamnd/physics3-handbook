---
title: Three kinds of similarity
---

A model helps only if it behaves like the full-size body. Three conditions make it do so, and each one is stronger than the one before it (@fig:smy-similarity).

::: figure fig:smy-similarity {fig=f1-06-similarity width=1}
The three kinds of similarity for a body and its model. Geometric: the same shape. Kinematic: the same pattern of flow. Dynamic: the forces in one ratio and in the same directions. Not to scale.
:::

- *Geometric similarity.* Every length of the model is the length of the body divided by one number $\lambda$, the scale factor: $L_\text{m} = L/\lambda$. The angles are the same. Then each area of the model is $\lambda^{2}$ times smaller, and each volume is $\lambda^{3}$ times smaller.
- *Kinematic similarity.* At points in the same place on the two bodies, the velocities of the two flows have the same directions, and their sizes have one ratio. The streamlines have the same shape.
- *Dynamic similarity.* At points in the same place, the forces have the same directions, and their sizes have one ratio.

Geometric similarity is a condition on the shape, and the model maker meets it. Kinematic and dynamic similarity are conditions on the flow, and the groups of Chapter 5 give them.

## The law of similarity

::: theorem thm:smy-similarity (The law of similarity)
Take a body and a model of it with the same shape. Suppose that a quantity $Q$ of the body obeys a law between the groups $\Pi_0, \Pi_1, \dots, \Pi_k$, with $Q$ in $\Pi_0$ only, and that the list of the law is complete. If the model has the same values of $\Pi_1, \dots, \Pi_k$ as the body, then it has the same value of $\Pi_0$.
:::

The proof is one line. By the pi theorem, $\Pi_0 = f(\Pi_1, \dots, \Pi_k, s_1, s_2, \dots)$, where the ratios $s_1, s_2, \dots$ of the lengths of the body fix its shape. The ratios are the same for the model, and so are $\Pi_1$ to $\Pi_k$. So $f$ has the same arguments and the same value.

A model and a body with the same shape and the same values of all independent groups have **physical similarity**. A test of the model then measures $f$ at the one point that the body needs, and nobody needs to know $f$ anywhere else. This is why tests of models work.

For a body that moves through a fluid, the force has the group $F/(\rho v^{2} L^{2})$. Under physical similarity it has the same value for the model and the body, so
$$ \frac{F}{F_\text{m}} = \frac{\rho}{\rho_\text{m}} \left(\frac{v}{v_\text{m}}\right)^{2} \lambda^{2} , \qquad \frac{P}{P_\text{m}} = \frac{\rho}{\rho_\text{m}} \left(\frac{v}{v_\text{m}}\right)^{3} \lambda^{2} . $$ {#eq:smy-force-ratio}
The second ratio is for the power $P = Fv$. The ratios hold only when the groups are the same, and the next sections find the speed $v_\text{m}$ that makes them the same.

::: example ex:smy-fans (Two fans of the same shape)
A fan of diameter $D = \qty{0.30}{m}$ turns at $N = 20$ revolutions per second in air. It moves $Q = \qty{0.50}{m^3/s}$ of air and gives the air the power $P = \qty{40}{W}$. A fan of the same shape, with $D = \qty{0.60}{m}$, turns at 15 revolutions per second in the same air and blows into a duct of the same shape, twice as large. Find its flow and its power.

*The groups.* Take the list $Q$, $P$, $N$, $D$, $\rho$. Its rank is 3, so it has two groups, $Q/(N D^{3})$ and $P/(\rho N^{3} D^{5})$. Neither group has a quantity that we can choose, so each one is a constant for this shape.

*The condition.* The viscosity is not on the list. That is correct when $\mathrm{Re}$ of the flow past the blades is large, as @sec:smy-reynolds shows. Here the tip of a blade moves at $\pi N D = \qty{18.8}{m/s}$, and $\mathrm{Re}$ is large.

*The flow.* $Q_2 = Q (N_2/N)(D_2/D)^{3} = 0.50 \times 0.75 \times 8 = \qty{3.0}{m^3/s}$.

*The power.* $P_2 = P (N_2/N)^{3}(D_2/D)^{5} = 40 \times 0.75^{3} \times 32 = \qty{540}{W}$.

*Check.* The speed of the air at each point is in the ratio of the speeds of the tips, $1.5$, and the area is 4 times larger. So the flow is $1.5 \times 4 = 6$ times larger, and the power, as $\rho v^{3} D^{2}$, is $1.5^{3} \times 4 = 13.5$ times larger.
:::

::: check chk:smy-similarity
1. A model of a car has $\lambda = 4$. Find the ratios of the frontal areas and of the volumes of the car and the model.
2. A model with $\lambda = 10$ moves in the same fluid as its body, at 3 times the speed of the body, with the same values of all groups. The force on the model is 2.0 N. Find the force on the body.
3. A model has the shape of the body. Why does that not make the flows similar?
:::
