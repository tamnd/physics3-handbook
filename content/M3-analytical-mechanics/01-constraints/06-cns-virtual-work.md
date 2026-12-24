---
title: The principle of virtual work
---

A pulley block of four strands lets you hold a bottle of water with a quarter of its weight. Newton's laws explain it, but only after you draw each pulley and the tension in each strand. Can the answer come from the hand and the bottle, with no strand in the calculation? For a body at rest it can, and @eq:cns-ideal is the reason.

## Balance without the forces of constraint

Suppose that every particle of a system is at rest and stays at rest. Then $\ddot{\mathbf{r}}_i = 0$, and Newton's second law gives $\mathbf{F}_i^{(\mathrm{a})} + \mathbf{F}_i^{(\mathrm{c})} = 0$ for each particle. Take the dot product with a virtual displacement $\delta\mathbf{r}_i$ and add over the particles. The forces of ideal constraints drop out by @eq:cns-ideal, and what is left is the **principle of virtual work**:

$$
\delta W = \sum_{i=1}^{N} \mathbf{F}_i^{(\mathrm{a})}\cdot\delta\mathbf{r}_i = 0 \quad \text{for every virtual displacement.}
$$ {#eq:cns-virtual-work}

The converse also holds for ideal constraints: if the virtual work of the applied forces is zero for every virtual displacement, a system that starts at rest stays at rest. So @eq:cns-virtual-work is the condition of balance. It holds the applied forces only, the ones that you know in advance. The pushes of the wires, the rods and the strings never enter.

::: example ex:cns-pulley-block (A pulley block of four strands)
*Problem.* A bottle of mass $m = \qty{1.5}{kg}$ hangs from the lower block of a pulley block. Four strands of one cord hold the lower block, and the cord leaves the upper block to your hand (@fig:cns-lever-block, right). The pulleys are light and smooth. Find the pull $F$ that holds the bottle at rest, and the reading of a luggage scale in the cord.

*Solution by Newton's laws.* The cord is light and runs over smooth pulleys, so its tension is the same everywhere, equal to your pull $F$. The lower block and the bottle feel four strands pulling up and the weight pulling down. At rest, $4F = mg$, so $F = mg/4 = \qty{3.68}{N}$. The upper block feels five strands pulling down: four to the lower block and one to your hand. So its hook carries $5F = \qty{18.4}{N}$.

*Solution by virtual work.* Move your hand down by $\delta s$. Each of the four strands shortens by $\delta s/4$, so the bottle rises by $\delta s/4$. Your pull does the virtual work $F\,\delta s$, and the weight does $-mg\,\delta s/4$. @eq:cns-virtual-work gives
$$ F\,\delta s - mg\,\frac{\delta s}{4} = 0 , \qquad F = \frac{mg}{4} = \qty{3.68}{N} . $$
The tension in each strand and the push of each axle never appeared.

*Check.* A luggage scale reads a force as a mass, so it shows $F/g = m/4 = \qty{0.375}{kg}$. Your hand moves four times as far as the bottle, and the work you do equals the work done on the bottle, as M1 found for every machine with no friction.
:::

The virtual work method gave the pull in one line, but not the load on the upper hook, $5F$. The load on the hook is a force of constraint, and the method throws such forces away. To find one, free the constraint that carries it and treat its force as applied. Chapter 2 does this in a general way, with Lagrange multipliers.

## The lever

A lever is a rigid bar on a fixed pivot. Push down with the force $F_1$ at the distance $d_1$ from the pivot, and let the load push down with $F_2$ at the distance $d_2$ on the other side. The bar has one degree of freedom, the angle $\theta$ through which it turns. A virtual turn $\delta\theta$ moves your end down by $d_1\,\delta\theta$ and the load up by $d_2\,\delta\theta$. The pivot does not move, so its force does no virtual work. @eq:cns-virtual-work gives

$$ F_1 d_1\,\delta\theta - F_2 d_2\,\delta\theta = 0 , $$

which is the law of the lever, @eq:lever-law. In M1 it came from the torques about the pivot; here it comes from one virtual turn.

::: figure fig:cns-lever-block {fig=m3-01-lever-block interactive=cns-virtual width=1}
Balance by virtual work. Left: a lever turns through a small angle $\delta\theta$; your end moves down by $d_1\,\delta\theta$ and the load rises by $d_2\,\delta\theta$. Right: a pulley block of four strands; your hand moves down by $\delta s$ and the bottle rises by $\delta s/4$. The dotted arrows are virtual displacements. The forces of the pivot, the axles and the hook do no virtual work.
:::

In the moving version of @fig:cns-lever-block, sliders set the number of strands, your pull and the virtual displacement of your hand. Three bars show the virtual work of the pull, the virtual work of the weight and their sum. The sum is zero for every displacement only when the pull is $mg/n$.

## Generalized forces

Write the virtual displacements in the generalized coordinates with @eq:cns-virtual-displacement. The virtual work becomes

$$
\delta W = \sum_{j=1}^{n} Q_j\,\delta q_j , \qquad Q_j = \sum_{i=1}^{N} \mathbf{F}_i^{(\mathrm{a})}\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} .
$$ {#eq:cns-generalized-force}

The number $Q_j$ is the **generalized force** of the coordinate $q_j$. It is the virtual work per unit change of $q_j$ when the other coordinates stay fixed. Its unit depends on the unit of $q_j$. For a length it is a force in newtons, and for an angle it is a torque in newton metres.

For holonomic constraints the coordinates are independent, so each $\delta q_j$ can be chosen on its own. Then $\delta W = 0$ for all of them holds only when every $Q_j$ is zero. A system with $n$ degrees of freedom is in balance when its $n$ generalized forces vanish, and these are $n$ equations for $n$ unknowns.

When the applied forces come from a potential energy $U(q_1, \ldots, q_n)$, the virtual work is $-\delta U$, so

$$ Q_j = -\frac{\partial U}{\partial q_j} . $$

For the bead on the hoop, with $\theta$ from the bottom, $U = -mgR\cos\theta$ and $Q_\theta = -mgR\sin\theta$. This is the torque of the weight about the centre of the hoop. It vanishes at the bottom and at the top, the two places where the bead can rest.

## A linkage that Newton's way makes long

Virtual work saves the most on a machine of many parts. A scissor lift has stages of two bars crossed like the letter X and pinned at their middles (@fig:cns-scissor). The ends of the bars of one stage are pinned to the ends of the next. The lowest stage has one foot on a fixed pin and the other on a roller, and a ram pushes the roller toward the pin. The platform on top carries the load.

::: example ex:cns-scissor-lift (The scissor lift)
*Problem.* A scissor lift has $N = 3$ stages of bars of length $L = \qty{1.0}{m}$. Its platform carries a load whose weight $mg$ is \qty{2.0}{kN}. The bars, the platform and the ram are light, and the pins and the roller are smooth. Each bar makes the angle $\alpha$ with the ground. Find the horizontal push $F$ of the ram that holds the load at $\alpha = 15^\circ$ and at $\alpha = 45^\circ$.

*Solution by virtual work.* The lift has one degree of freedom, $\alpha$. The height of the platform is $h = NL\sin\alpha$, and the distance between the two feet is $w = L\cos\alpha$. A virtual change $\delta\alpha$ gives
$$ \delta h = NL\cos\alpha\,\delta\alpha , \qquad \delta w = -L\sin\alpha\,\delta\alpha . $$
The ram pushes the roller toward the pin, so its virtual work is $-F\,\delta w$. The load does $-mg\,\delta h$. Then
$$ \delta W = (FL\sin\alpha - NmgL\cos\alpha)\,\delta\alpha = 0 , \qquad F = \frac{Nmg}{\tan\alpha} . $$
At $15^\circ$ the platform is at the height $3\,(\qty{1.0}{m})\sin 15^\circ = \qty{0.776}{m}$, and the push is $3\,(\qty{2.0}{kN})/\tan 15^\circ = \qty{22.4}{kN}$. At $45^\circ$ the height is \qty{2.12}{m} and the push \qty{6.00}{kN}.

*Solution by Newton's laws, in outline.* The lift has seven bodies: six bars and the platform. Each body in a plane gives three equations, two for the forces and one for the torques, so there are 21 equations. The unknowns are the forces at the joints, with $F$. There are two at each of the three middle pins and two at each of the four joints between the stages. The top has three (a pin and a slider), and so has the base (a pin and a roller). That makes 21 unknowns. The 21 equations do give $F = Nmg/\tan\alpha$, after 20 forces of constraint have been found and thrown away.

*Check.* The ram moves the roller by $|\delta w|$ while the load rises by $\delta h = N\,|\delta w|/\tan\alpha$. At small angles the load rises much more than the ram moves, so the push must be much larger than the load, 11 times at $15^\circ$.
:::

::: figure fig:cns-scissor {fig=m3-01-scissor width=0.6}
A scissor lift of three stages, with the bars at the angle $\alpha$ to the ground. The ram pushes the roller toward the fixed pin with the force $F$, and the platform carries the load of weight $mg$. A virtual change $\delta\alpha$ moves the roller by $\delta w$ and the platform by $\delta h$.
:::

The generalized force of the lift is $Q_\alpha = FL\sin\alpha - NmgL\cos\alpha$, and the balance is $Q_\alpha = 0$. One equation replaced 21, because the lift has one degree of freedom and 20 forces of constraint. Newton's way finds those 20 forces as well, and an engineer who sizes the pins needs them. The principle of virtual work is the fast way to the balance, not a way to the loads on the parts.
