---
title: The real tray on a grid
---

The cylinder of @sec:bnd-cylinders stands in water that reaches to infinity. The tray of the lab is \qty{36}{cm} long and \qty{30}{cm} wide, and a tin of \qty{73}{mm} fills a fair part of it. Its boundary has three pieces. The foils at the two ends are equipotentials at $\pm V_0/2$. The side walls carry no current, so $\partial V/\partial n = 0$ on them. The tin is at $V = 0$ if it is bare, and has $\partial V/\partial n = 0$ if it is taped. By @thm:bnd-first these conditions fix the potential, but no short formula meets them all. A grid on a computer does.

## Kirchhoff on a grid

Cover the tray with a square grid of step $h$ and cut the water into squares, one round each node. Between two neighbouring nodes the water acts as a resistor. A square of water of depth $d$ has the same resistance $1/(\sigma d)$ between two opposite sides whatever its size, so every link of the grid has the same resistor. Kirchhoff's law of currents says that the four currents into a node add to zero, and with four equal resistors that makes the potential of each node the mean of its four neighbours. That is the five-point formula of F4 (@eq:pde-five-point), and here it is the circuit of the water itself.

Each piece of the boundary enters the circuit in its own way. A node on a foil is held at $\pm V_0/2$. A node on a side wall has water on one side only. The two links along the wall hold half as much water and carry half the current, so the node is the mean of its neighbours with the inner one counted twice. That is the same as a mirror at the wall. A node inside a bare tin is held at zero. Where a link ends on the round surface it is shorter than $h$, and its resistor is smaller in the same ratio, so the formula uses the true length of the link. A link into a taped tin carries no current and drops out.

## Relaxation, faster

F4 relaxed a grid by Jacobi's method, in which every node takes the mean of the old values of its neighbours (@sec:pde-grids). On a grid of $n$ steps the slowest error shrinks by $\cos(\pi/n)$ each sweep, so it needs about $n^2$ sweeps. Two changes make it much faster. In the Gauss-Seidel method each node uses the new values of the neighbours already done in the same sweep, which halves the number of sweeps. In over-relaxation each node goes past the mean, by the factor $\omega$ times the change:
$$ V_{ij} \leftarrow V_{ij} + \omega\left(\bar{V}_{ij} - V_{ij}\right) , \qquad \omega = \frac{2}{1 + \pi/n} , $$ {#eq:bnd-sor}
where $\bar{V}_{ij}$ is the mean of the neighbours. With this $\omega$ the slowest error shrinks by about $1 - 2\pi/n$ each sweep, so the number of sweeps grows as $n$ and not as $n^2$. For the tray with $h = \qty{1}{mm}$, a grid of $361 \times 301$ nodes, over-relaxation needed 1144 sweeps to bring the largest change below $10^{-12}$ of the voltage. Jacobi's method would have needed about 700000.

## The result

@tbl:bnd-tray gives the field at the front of the bare tin and at the side of the taped tin, in units of the field $E_0 = V_0/L$ of the empty tray. A second method checks the grid: a series of the separated solutions of @sec:bnd-cylinders, $s^k\cos k\phi$ and $s^{-k}\cos k\phi$ for odd $k$ up to 81, fitted to the foils and the walls. At five points in front of the bare tin, where a pair of probes \qty{5}{mm} apart would read the field, the grid with $h = \qty{1}{mm}$ and the series agree to 0.01 %. With $h = \qty{0.5}{mm}$ they agree to better than 0.005 %. By uniqueness each of them is the answer, to its accuracy.

| where the tin stands | bare tin, front | taped tin, side |
| --- | --- | --- |
| open water | 2 | 2 |
| side walls only | 1.910 ($-4.5$ %) | 2.105 ($+5.3$ %) |
| foils only | 2.071 ($+3.6$ %) | 1.936 ($-3.2$ %) |
| the tray, both | 2.064 ($+3.2$ %) | 1.946 ($-2.7$ %) |

: The field at the surface of a tin of \qty{73}{mm} in units of $E_0$: at the front of the bare tin and at the side of the taped tin, in open water, between the two side walls only (an endless channel \qty{30}{cm} wide), between the two foils only (an endless strip \qty{36}{cm} long), and in the tray with both. {#tbl:bnd-tray}

The two effects do not add. For the bare tin, the walls only lower the field by 4.5 % and the foils only raise it by 3.6 %, so a sum would give $-0.9$ %. The tray gives $+3.2$ %, close to the foils only. The reason is in the image picture of @sec:bnd-images. A foil holds the potential fixed, and between two foils the images of the tin form a row along the field, spaced by $L$. The field of such a row dies across the tray as $e^{-2\pi|y|/L}$, so at the walls, \qty{15}{cm} from the tin, the disturbance of the tin is weak, and the walls change the result by $-0.4$ % only. Between the walls only the images form a column across the field, spaced by $W$, and nothing weakens their effect.

The size of the tray decides which limit it is near. A tray \qty{45}{cm} wide instead of 30 gives $+3.5$ %, and a wider one $+3.6$ %. A tray \qty{90}{cm} long gives $-1.6$ %, and only an endless channel reaches $-4.5$ %. The duality of @sec:bnd-cylinders links the two columns of the table: the taped tin between walls \qty{30}{cm} apart has the same factor as the bare tin between foils \qty{30}{cm} apart, $+5.3$ %. For the lab the corrections are small but not negligible, a few per cent, and of opposite sign for the two tins (@fig:bnd-tray).

::: figure fig:bnd-tray {fig=e4-01-tray width=1}
The tray of \qty{36}{cm} by \qty{30}{cm} with a bare tin of \qty{73}{mm} at its centre. (a) The equipotentials (grey) and the lines of current (ink) from the computed potential, with the foils at the two ends; the lines of current run along the side walls. (b) The change of the field at the surface from its open-water value $2E_0$, in per cent, for the bare tin at its front and the taped tin at its side: with the side walls only, with the foils only, and in the tray with both. The tray is close to the foils only.
:::

::: check chk:bnd-relaxation
1. Why does every link of the grid carry the same resistor, whatever the step $h$?
2. A node lies on a side wall. Which neighbours enter its mean, and why?
3. A grid has 500 steps along its length. About how many sweeps does over-relaxation need for each factor $e$ by which the slowest error falls, and how many does Jacobi's method need?
4. The walls of a tray are moved farther apart. Does the field at the front of the bare tin go up or down, and by about how much at most?
:::
