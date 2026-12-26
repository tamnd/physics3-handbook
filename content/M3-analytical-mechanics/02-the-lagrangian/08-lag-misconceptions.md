---
title: Misconceptions
---

Six [wrong ideas]{.idx key="misconceptions!about the Lagrangian"} about the Lagrangian are common, also among students who can work the examples of this chapter. Each one below comes with the evidence against it.

::: misconception mis:lag-is-energy (The Lagrangian is the energy)
The Lagrangian $\mathcal{L} = K - U$ has the unit of energy, but the energy is $K + U$. For a ball thrown straight up, $K + U$ stays the same in flight, while $\mathcal{L}$ falls as the ball rises and grows as it falls (@chk:lag-from-dalembert). On the turning hoop even $K + U$ changes, because the motor does work, and the constant of the motion is a third quantity (@sec:lag-turning-hoop). The minus sign comes from moving $Q_j = -\partial U/\partial q_j$ to the left of @eq:lag-lagrange-k.
:::

::: misconception mis:lag-from-nowhere ($\mathcal{L} = K - U$ is a rule from nowhere)
The rule follows from Newton's laws, through d'Alembert's principle and two facts about velocities (@der:lag-lagrange). In Cartesian coordinates Lagrange's equations are Newton's second law, term by term (@sec:lag-from-dalembert). What the derivation adds is that the same form holds in every set of coordinates that fits the constraints. Chapter 3 finds the rule a second way, from the integral of $\mathcal{L}$ over time.
:::

::: misconception mis:lag-needs-potential (Lagrange's equations need all forces to come from a potential)
Only the forces inside $\mathcal{L}$ need a potential. Any other applied force stays on the right side as a generalized force $Q_j'$ (@eq:lag-nonpotential). The push of a finger on the rulers went in that way (@sec:lag-worked-systems). Drag that grows with the speed goes in through the dissipation function $\mathcal{F}$ (@eq:lag-dissipation). Friction in a bolt kills the fast mode of the rulers (@ex:lag-bolt-friction).
:::

::: misconception mis:lag-no-constraint-forces (The Lagrangian method cannot give the forces of constraint)
It leaves them out by choice, when the coordinates fit the constraints. Keep a coordinate that a constraint fixes, add a multiplier, and the force comes back (@eq:lag-multiplier in @sec:lag-multipliers). The multiplier of the hoop is the push of the wire (@ex:lag-hoop-lambda), and that of a rope is its tension (@eq:lag-tension). The sign of the multiplier even tells you when a dome lets a marble go (@ex:lag-dome).
:::

::: misconception mis:lag-unique (The Lagrangian of a system is unique)
Adding the time derivative of any function $F(q, t)$ to the $\mathcal{L}$ of @sec:lag-from-dalembert gives the same equations of motion (@exr:lag-total-derivative). So does multiplying $\mathcal{L}$ by a constant, or adding a constant to $U$. A ball thrown up has the Lagrangians $\tfrac12 m\dot z^2 - mgz$ and $\tfrac12 m\dot z^2 + mgt\dot z$, and both give $\ddot z = -g$. What is unique is the motion, not the function.
:::

::: misconception mis:lag-chaos-random (The double pendulum is random)
Its equations hold no chance at all (@eq:lag-rulers in @sec:lag-worked-systems). The same start gives the same run every time, on a computer to the last digit. What the motion does is magnify small differences in the start: one degree grows to thirty in under three seconds (@fig:lag-parting). A real start is never known exactly, so a long run cannot be predicted, though every step of it follows the equations. That is chaos, and it is not randomness. For small swings the same pendulum is as regular as a clock (@fig:lag-modes).
:::
