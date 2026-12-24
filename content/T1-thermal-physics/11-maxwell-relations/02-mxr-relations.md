---
title: The four relations
---

The way entropy changes with volume seems to have nothing to do with the way pressure changes with temperature. Yet both come from one function of state, and the slopes of one function are tied to each other. This section finds the tie.

## Two slopes of one surface

Draw a function $z(x, y)$ as a surface above the $x$-$y$ plane. At each point it has a slope along $x$ and a slope along $y$. Move a little along $y$, and the slope along $x$ changes. Move a little along $x$, and the slope along $y$ changes. For a smooth function the two changes agree (math3:N2):
$$ \frac{\partial}{\partial y}\left(\frac{\partial z}{\partial x}\right)_y = \frac{\partial}{\partial x}\left(\frac{\partial z}{\partial y}\right)_x . $$ {#eq:mxr-mixed}
Try it on $z = x^2y^3$: the slope along $x$ is $2xy^3$, and its slope along $y$ is $6xy^2$. The slope along $y$ is $3x^2y^2$, and its slope along $x$ is also $6xy^2$.

The energy of a gas is such a function, of its entropy and its volume. By @eq:ent-fundamental its slopes are
$$ \left(\frac{\partial U}{\partial S}\right)_V = T , \qquad \left(\frac{\partial U}{\partial V}\right)_S = -p . $$
@fig:mxr-surface draws the surface $U(S, V)$ of one mole of nitrogen, with the two slopes at the state A of @fig:mxr-held. By @eq:mxr-mixed, the slope of $T$ along $V$ at a fixed $S$ must then equal the slope of $-p$ along $S$ at a fixed $V$.

::: figure fig:mxr-surface {fig=t1-11-surface width=0.8 interactive=mxr-surface}
The energy $U(S, V)$ of one mole of nitrogen, as an ideal gas with $C_V = 5R/2$. The entropy is counted from the state A at \qty{300}{K} and \qty{24.94}{L}. Through A run a line at a fixed volume, whose slope is $T = \qty{300}{K}$, and a line at a fixed entropy, whose slope is $-p = \qty{-100}{J/L}$.
:::

## The four relations

The same step works for each of the four energies of @sec:fre-gibbs. Each has its own two variables, and each gives one relation.

::: theorem thm:mxr-maxwell (The Maxwell relations)
For a body whose state is fixed by two variables, such as a fluid of fixed mass,
$$ \left(\frac{\partial T}{\partial V}\right)_S = -\left(\frac{\partial p}{\partial S}\right)_V , \qquad \left(\frac{\partial T}{\partial p}\right)_S = \left(\frac{\partial V}{\partial S}\right)_p , $$ {#eq:mxr-maxwell-us}
$$ \left(\frac{\partial S}{\partial V}\right)_T = \left(\frac{\partial p}{\partial T}\right)_V , \qquad \left(\frac{\partial S}{\partial p}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_p . $$ {#eq:mxr-maxwell-ft}
These are the four **Maxwell relations**, and they come from $U$, $H$, $F$ and $G$ in that order.
:::

::: derivation der:mxr-maxwell (The four relations)
Each energy has a change with two terms, from @eq:ent-fundamental, @eq:fre-df and @eq:fre-dg. For the enthalpy, add $\mathrm{d}(pV) = p\,\mathrm{d}V + V\,\mathrm{d}p$ to $\mathrm{d}U$, as in @sec:fre-gibbs:
$$ \mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V , \qquad \mathrm{d}H = T\,\mathrm{d}S + V\,\mathrm{d}p , $$
$$ \mathrm{d}F = -S\,\mathrm{d}T - p\,\mathrm{d}V , \qquad \mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p . $$
Compare each line with @eq:mxr-dz: the factor of each step is a slope. From $\mathrm{d}U$, $(\partial U/\partial S)_V = T$ and $(\partial U/\partial V)_S = -p$. By @eq:mxr-mixed, the slope of the first along $V$ equals the slope of the second along $S$:
$$ \left(\frac{\partial T}{\partial V}\right)_S = -\left(\frac{\partial p}{\partial S}\right)_V . $$
From $\mathrm{d}H$, the slopes are $T$ and $V$, and the same step gives $(\partial T/\partial p)_S = (\partial V/\partial S)_p$. From $\mathrm{d}F$ they are $-S$ and $-p$, so $-(\partial S/\partial V)_T = -(\partial p/\partial T)_V$. From $\mathrm{d}G$ they are $-S$ and $V$, so $-(\partial S/\partial p)_T = (\partial V/\partial T)_p$. These are the four lines of @eq:mxr-maxwell-us and @eq:mxr-maxwell-ft.
:::

::: lean der:mxr-maxwell
Lean checks the four relations at one state. The four energies must be twice continuously differentiable near it, and they must change by their equations $\mathrm{d}U$, $\mathrm{d}H$, $\mathrm{d}F$ and $\mathrm{d}G$. These are assumptions here. The equality of the two mixed derivatives comes from Mathlib.
:::

Test the third relation on an ideal gas. By @eq:ent-ideal-gas the entropy grows with the volume as $nR\ln V$, so $(\partial S/\partial V)_T = nR/V$. From $p = nRT/V$, $(\partial p/\partial T)_V = nR/V$ as well. The fourth works the same way. The entropy changes as $-nR\ln p$ at a fixed $T$, so $(\partial S/\partial p)_T = -nR/p$, and $-(\partial V/\partial T)_p = -nR/p$.

## What the relations are good for

The relations hold no new physics. They follow from the first and the second law, which say that $U(S, V)$ exists, and from the rule of mixed slopes. What they do is turn a slope that nobody can measure into one that anybody can.

Look at the two relations of @eq:mxr-maxwell-ft: on the left stands the entropy, for which no meter exists. On the right stand $p$, $V$ and $T$, which a gauge, a scale and a thermometer read. The slope $(\partial p/\partial T)_V$ is the pressure rise of the sealed bottle of @ex:mxr-vessel. The slope $(\partial V/\partial T)_p$ is $V\alpha_V$, the expansion of the body in the open air, and @sec:mxr-uses uses both.

## The square

Four relations with their signs are easy to mix up. The square of @fig:fre-square, which gave the four changes in @sec:fre-gibbs, gives the relations too. Its corners hold $V$ and $T$ above, $S$ and $p$ below, and the arrows run from $S$ to $T$ and from $p$ to $V$.

Pick three corners in a row around the square. Call them the top, the bottom and the held variable of a slope. For instance $S$, $V$, $T$ reads $(\partial S/\partial V)_T$. Its partner starts at the fourth corner, takes the held variable of the first as its bottom and holds the bottom of the first. Here that is $(\partial p/\partial T)_V$. The two tops are always neighbours. The sign is plus when they share the top or the bottom edge, and minus when they share a side. Here $S$ and $p$ share the bottom edge, so the sign is plus. The two paths share one edge, $V$ to $T$, and the potential on it, $F$, is the one that gives the relation. @fig:mxr-square draws all four.

::: figure fig:mxr-square {fig=t1-11-square width=1 interactive=mxr-square}
The four Maxwell relations on the square of @fig:fre-square, with $V$ and $T$ above and $S$ and $p$ below. In each panel the first slope runs along the solid path and its partner along the dashed one. The potential that gives them stands on the edge that both paths share. (a) From $U$. (b) From $H$. (c) From $F$. (d) From $G$.
:::

::: check chk:mxr-relations
1. Show that $z = x\sin y$ obeys @eq:mxr-mixed.
2. Derive the relation that comes from $\mathrm{d}H$, step by step.
3. Use the square to find the partner of $(\partial V/\partial T)_p$, with its sign.
4. Check the relation $(\partial S/\partial p)_T = -(\partial V/\partial T)_p$ for two moles of an ideal gas at \qty{300}{K} and \qty{1.0}{bar}, with numbers.
:::
