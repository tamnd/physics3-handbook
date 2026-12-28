---
title: Space is the same everywhere
---

M1 got the conservation of momentum from Newton's third law: inside a system the forces come in equal and opposite pairs, so they cancel in the total (@sec:conservation-of-momentum). Why should forces come in pairs? This section finds the reason underneath. A lab moved a metre to the left gives the same results, because space has no special places. That sameness keeps the total momentum, with no word about pairs of forces.

## Shift every position

Take $N$ particles with the masses $m_i$ at the places $\mathbf{r}_i$, with the Lagrangian

$$ \mathcal{L} = \sum_i \tfrac12 m_i\dot{\mathbf{r}}_i^2 - U(\mathbf{r}_1, \dots, \mathbf{r}_N) . $$

Shift every particle by the same small step $\varepsilon\mathbf{n}$, with $\mathbf{n}$ a unit vector (@fig:noe-shift). The velocities do not change. Suppose $U$ does not change either. This holds when $U$ depends only on the differences $\mathbf{r}_i - \mathbf{r}_k$, as it does for springs, for gravity between the bodies and for electric forces between them. Then the change of $\mathcal{L}$ is zero:

$$ \delta\mathcal{L} = \varepsilon\sum_i \frac{\partial\mathcal{L}}{\partial\mathbf{r}_i}\cdot\mathbf{n} = 0 . $$

Here $\partial\mathcal{L}/\partial\mathbf{r}_i$ is the vector of the three derivatives along $x_i$, $y_i$ and $z_i$. By Lagrange's equations each of them is the rate of $\partial\mathcal{L}/\partial\dot{\mathbf{r}}_i = m_i\dot{\mathbf{r}}_i$. So

$$ \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(\mathbf{n}\cdot\sum_i m_i\dot{\mathbf{r}}_i\Bigr) = 0 , \qquad \mathbf{n}\cdot\mathbf{P} = \text{constant} , $$ {#eq:noe-momentum-kept}

with $\mathbf{P}$ the total momentum @eq:system-momentum. If $\mathcal{L}$ is unchanged by shifts in every direction, all three parts of $\mathbf{P}$ are constant.

::: figure fig:noe-shift {fig=m3-04-shift width=0.7}
Three bodies joined by springs (grey), and the same system shifted by $\varepsilon\mathbf{n}$ (ink). Every distance between two bodies stays the same, so the potential energy and the Lagrangian stay the same.
:::

The third law comes out on the way. The total force on the particles is $-\sum_i\partial U/\partial\mathbf{r}_i$. When $U$ depends only on differences, a shift does not change it, and this sum is zero. Equal and opposite pairs are one way to get a zero sum. The sameness of space is the reason for it.

## The shift as a coordinate

The same result follows from @eq:noe-cyclic with a good choice of coordinates. Use the place of the centre of mass, $\mathbf{R} = \sum_i m_i\mathbf{r}_i/M$, with $M$ the total mass, and the places of the particles measured from it. A shift of the system changes $\mathbf{R}$ and nothing else. M1 showed that the kinetic energy splits as $\tfrac12 M\dot{\mathbf{R}}^2$ plus the kinetic energy about the centre of mass (@eq:k-cm-rel). If $U$ depends only on differences, $\mathbf{R}$ is missing from $\mathcal{L}$. Its three parts are cyclic, and their momenta are the three parts of $M\dot{\mathbf{R}} = \mathbf{P}$. The centre of mass moves in a straight line at a steady speed, as @eq:cm-motion says.

## A system on a slope

A symmetry in one direction only keeps one part of the momentum. Near the ground, gravity makes the vertical special: a shift up changes $U$, and a level shift does not. So a thrown ball keeps its level momentum and loses its vertical one, as the throw of Chapter 3 did.

::: example ex:noe-slope (Two pucks on a slope)
*Problem.* Two pucks of $m_1 = \qty{0.20}{kg}$ and $m_2 = \qty{0.30}{kg}$ sit on a smooth slope at $\alpha = 10^\circ$, such as a tilted air table. A spring of stiffness \qty{20}{N/m} joins them along a level line on the slope. Puck 1 is flicked along that line, away from puck 2, at \qty{0.50}{m/s}. Which parts of the momentum stay constant, and where is the centre of mass \qty{0.50}{s} later?

*Solution.* Take $x$ level across the slope and $y$ down it. A shift along $x$ keeps every height, so $U$ is unchanged and $P_x$ is constant. A shift $\varepsilon$ along $y$ lowers both pucks by $\varepsilon\sin\alpha$, so $\delta\mathcal{L} = Mg\sin\alpha\,\varepsilon$, and @eq:noe-lagrange-p gives $\dot P_y = Mg\sin\alpha$. Thus $P_x = \qty{0.10}{kg.m/s}$ for all time, and the centre of mass moves across at $P_x/M = \qty{0.20}{m/s}$. Down the slope it speeds up at $g\sin\alpha = \qty{1.70}{m/s^2}$. After \qty{0.50}{s} it is \qty{0.10}{m} across and \qty{0.21}{m} down from where it started.

*Check.* The spring does not enter $\dot P_y$ or $P_x$, as the forces between the pucks cancel. It sets only the motion of the pucks about their centre of mass: an oscillation along the spring with $\omega = \sqrt{k(m_1 + m_2)/(m_1 m_2)} = \qty{12.9}{rad/s}$.
:::

::: figure fig:noe-slope {fig=m3-04-slope width=1}
The pucks of @ex:noe-slope, computed. (a) The slope, with the level direction $x$ and the direction $y$ down it. (b) Seen square on to the slope, the paths of the two pucks for \qty{0.50}{s} (grey) and of their centre of mass (ink), with $y$ to the right and $x$ up the page. The centre of mass moves on a parabola, steadily across and faster and faster down; the pucks swing about it.
:::

The pucks show the rule at work. One symmetry, the level shift, keeps one number, $P_x$. The shift down the slope is not a symmetry, and $P_y$ changes at the rate of the weight's part along the slope. The motion of the pucks about their centre of mass does not feel the slope. Its Lagrangian is unchanged also by turns in the plane of the slope, and @sec:noe-rotations finds what that keeps.

::: check chk:noe-translations
1. A uniform electric field points along $z$. Which parts of the momentum of a charged particle in it stay constant?
2. Two stars orbit each other far from all other bodies. Why does their centre of mass move in a straight line at a steady speed?
3. In @ex:noe-slope, what is $P_y$ after \qty{0.50}{s}, if it was zero at the start?
4. A potential energy $U = \tfrac12 k(x_1 - x_2)^2 + \tfrac12 k' x_1^2$ joins two masses on a line. Is the total momentum kept? Which term decides?
:::
