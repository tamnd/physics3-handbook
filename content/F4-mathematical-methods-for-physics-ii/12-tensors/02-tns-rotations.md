---
title: Turning the axes
---

A wind of \qty{10.0}{m/s} blows from the north across an airport. To the weather office it is one vector, $(0, -10.0)$ in metres per second, with $x$ east and $y$ north. To a pilot landing on a runway that points $30^\circ$ east of north it is a headwind and a crosswind, and the crosswind decides whether the landing is safe. The wind is the same, and only the axes differ. This section finds how the components of a vector change when the axes turn. It then finds the rule for a table that links two vectors, and that rule is what makes a table a tensor.

## Components in turned axes

Let $\hat{\mathbf{e}}_1$, $\hat{\mathbf{e}}_2$, $\hat{\mathbf{e}}_3$ be the unit vectors of one set of axes, and $\hat{\mathbf{e}}'_1$, $\hat{\mathbf{e}}'_2$, $\hat{\mathbf{e}}'_3$ those of a set turned from it, with the same origin (@fig:tns-axes). A vector has the components $v_j = \mathbf{v}\cdot\hat{\mathbf{e}}_j$ in the first set and $v'_i = \mathbf{v}\cdot\hat{\mathbf{e}}'_i$ in the second. Write $\mathbf{v} = v_j\hat{\mathbf{e}}_j$ and take the dot product with $\hat{\mathbf{e}}'_i$:
$$ v'_i = R_{ij}\,v_j , \qquad R_{ij} = \hat{\mathbf{e}}'_i\cdot\hat{\mathbf{e}}_j . $$ {#eq:tns-vector-rule}
The entry $R_{ij}$ is the cosine of the angle between the new axis $i$ and the old axis $j$, and row $i$ of $\mathsf{R}$ holds the old components of $\hat{\mathbf{e}}'_i$. The new unit vectors have length 1 and are at right angles, so the rows of $\mathsf{R}$ are too:
$$ R_{ik}\,R_{jk} = \delta_{ij} , \qquad \mathsf{R}\,\mathsf{R}^\mathsf{T} = \mathsf{R}^\mathsf{T}\mathsf{R} = 1 . $$ {#eq:tns-orthogonal}
A matrix of this kind is orthogonal. Its inverse is its transpose, so the old components come back as $v_j = R_{ij}v'_i$. Lengths do not change: $v'_iv'_i = R_{ij}R_{ik}v_jv_k = \delta_{jk}v_jv_k = v_jv_j$. For axes in a plane turned by the angle $\phi$ counterclockwise,
$$ \mathsf{R} = \begin{pmatrix} \cos\phi & \sin\phi \\ -\sin\phi & \cos\phi \end{pmatrix} . $$ {#eq:tns-turn-plane}
This is the transpose of the matrix in F3, Chapter 10, that turns a vector by $\phi$. Turning the axes one way looks, from the axes, like turning the vector the other way. In space, a turn of the axes about $x_3$ has this block in its first two rows and columns, a 1 in the corner, and zeros elsewhere.

::: figure fig:tns-axes {fig=f4-12-axes width=1 interactive=tns-turn}
One wind and two sets of axes. (a) The wind of \qty{10.0}{m/s} from the north, with the axes east and north. Its components are $0$ and $-10.0$ in metres per second. (b) The same wind with the axes of a runway that points $30^\circ$ east of north, turned by $\phi = 60^\circ$ from east. Its components, the dashed projections, are $-8.66$ along the runway and $-5.00$ across it. In the moving figure, turn the axes: the components change, and the length of the wind and the trace of the table $\rho v_iv_j$ stay.
:::

::: example ex:tns-runway (A crosswind)
A small aircraft lands on a runway that points $30^\circ$ east of north. The wind blows from the north at \qty{10.0}{m/s}. Its manual allows a crosswind of up to \qty{7}{m/s}. Find the headwind and the crosswind. Is the landing within the limit?

*Estimate.* The wind comes $30^\circ$ off the line of the runway. Most of it, $\cos 30^\circ$ or about \qty{9}{m/s}, is along the runway, and the part across it is $\sin 30^\circ$, half the wind, \qty{5}{m/s}.

*Solution.* With $x_1$ east and $x_2$ north the wind is $\mathbf{v} = (0, -10.0)$ in metres per second. The runway points $30^\circ$ east of north, that is $60^\circ$ counterclockwise from east, so $\hat{\mathbf{e}}'_1 = (\cos 60^\circ, \sin 60^\circ)$ points along it and $\hat{\mathbf{e}}'_2 = (-\sin 60^\circ, \cos 60^\circ)$ to its left. By @eq:tns-vector-rule and @eq:tns-turn-plane with $\phi = 60^\circ$,
$$ v'_1 = \cos 60^\circ\times 0 + \sin 60^\circ\times(-10.0) = \qty{-8.66}{m/s} , \qquad v'_2 = -\sin 60^\circ\times 0 + \cos 60^\circ\times(-10.0) = \qty{-5.00}{m/s} . $$
The wind blows \qty{8.66}{m/s} against the aircraft, a headwind, and \qty{5.00}{m/s} toward its right, from its left. The crosswind is below the limit of \qty{7}{m/s}.

*Check.* The length is $\sqrt{8.66^2 + 5.00^2} = 10.0$, as it must be. A wind $90^\circ$ off the runway would be all crosswind, and one along it none. Pilots read the same two numbers from a chart of $\cos$ and $\sin$ of the angle between the wind and the runway.
:::

## The rule for a table

Many laws of physics link two vectors by a table of nine numbers: $u_i = T_{ij}v_j$. The angular momentum of a body and its spin are linked so, and so are the force on a plane and the direction of the plane. The law holds in every set of axes, but the table has different entries in each. How do they change? Turn the axes. The vector $\mathbf{u}$ obeys @eq:tns-vector-rule, and so does $\mathbf{v}$, whose old components are $v_l = R_{jl}v'_j$:
$$ u'_i = R_{ik}u_k = R_{ik}T_{kl}v_l = R_{ik}R_{jl}T_{kl}\,v'_j . $$
The law reads $u'_i = T'_{ij}v'_j$ in the new axes, so
$$ T'_{ij} = R_{ik}\,R_{jl}\,T_{kl} , \qquad \mathsf{T}' = \mathsf{R}\,\mathsf{T}\,\mathsf{R}^\mathsf{T} . $$ {#eq:tns-tensor-rule}
Each index of the table turns with its own factor of $\mathsf{R}$, as the one index of a vector does. This is the **tensor transformation rule**. A table that has entries in every set of axes, linked by @eq:tns-tensor-rule, is a tensor of rank 2 (math3:A2). A vector, with one index, is a tensor of rank 1, and a number that is the same in all axes is a tensor of rank 0.

Some numbers built from a tensor do not change when the axes turn. The simplest is the trace, the sum of the diagonal entries. By @eq:tns-orthogonal,
$$ T'_{ii} = R_{ik}\,R_{il}\,T_{kl} = \delta_{kl}\,T_{kl} = T_{kk} . $$ {#eq:tns-trace}
The diagonal entries move about as the axes turn, but their sum stays. For the inertia tensor that sum is the sum of the moments about the three axes, so it must be the same for the edges of a phone and for any other three perpendicular axes through its centre.

## A tensor and a table that is not

Wind carries momentum. Through a small window at right angles to $x_j$ it carries, each second and for each square metre, the momentum $\Pi_{ij} = \rho v_iv_j$ in the direction $i$. For the wind of @ex:tns-runway, with $\rho = \qty{1.20}{kg/m^3}$, east and north give $\Pi_{22} = \qty{1.20}{kg/m^3}\times(\qty{10.0}{m/s})^2 = \qty{120}{Pa}$, and the other three entries are zero. This table is a tensor, since in the runway axes it is built in the same way from $v'_i$, which obeys @eq:tns-vector-rule. The rule @eq:tns-tensor-rule gives
$$ \Pi'_{11} = R_{12}R_{12}\Pi_{22} = \qty{90.0}{Pa} , \qquad \Pi'_{12} = R_{12}R_{22}\Pi_{22} = \qty{52.0}{Pa} , \qquad \Pi'_{22} = R_{22}R_{22}\Pi_{22} = \qty{30.0}{Pa} , $$
and $\rho v'_iv'_j$ gives the same: $1.20\times 8.66^2 = 90.0$, $1.20\times 8.66\times 5.00 = 52.0$ and $1.20\times 5.00^2 = 30.0$. The trace is \qty{120}{Pa} in both axes.

Now take a different recipe. In each set of axes, write $\rho v_1^2$ and $\rho v_2^2$ on the diagonal and zeros off it. In east and north it gives the same table as $\Pi$, with \qty{120}{Pa} in one corner. In the runway axes it gives \qty{90.0}{Pa} and \qty{30.0}{Pa} on the diagonal and zeros off it, but the rule, applied to the table of east and north, demands \qty{52.0}{Pa} off the diagonal (@fig:tns-table). The two tables agree in one set of axes and disagree in another. So the recipe does not describe one object seen from different axes, and its table is not a tensor. A table is a tensor only if its entries in each set of axes come from those in any other by @eq:tns-tensor-rule. Any table that links two vectors in a law true in all axes passes this test, as the derivation of @eq:tns-tensor-rule shows.

::: figure fig:tns-table {fig=f4-12-table width=1}
The test of a tensor, for the wind of @fig:tns-axes. (a) The momentum flux $\rho v_iv_j$ in east and north, and in the runway axes, where its entries follow from the first by @eq:tns-tensor-rule. (b) The recipe "squares on the diagonal, zeros off it" gives the same table in east and north, but in the runway axes its zeros off the diagonal disagree with the $52.0$ that the rule demands. Entries in pascals.
:::

::: check chk:tns-rotations
1. Show that the matrix @eq:tns-turn-plane obeys @eq:tns-orthogonal.
2. The runway of @ex:tns-runway is used in the other direction, pointing $210^\circ$ from north. What are the headwind and the crosswind?
3. A tensor has $T_{11} = 3$, $T_{22} = 5$ and $T_{12} = T_{21} = 0$ in one set of axes in the plane. What is $T'_{11} + T'_{22}$ in axes turned by $40^\circ$?
:::
