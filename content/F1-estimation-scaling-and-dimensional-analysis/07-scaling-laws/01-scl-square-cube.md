---
title: The square-cube law
---

Why can't a tree or a horse be made twice as large in every direction? Galileo asked this in 1638, in his *Two New Sciences*, whose first science was the strength of materials. On the Second Day of the book he argues that nature cannot make trees or animals of any size from one material in one shape. A large animal needs bones that are thicker in proportion than those of a small one [@galilei1914]. Behind his argument is a rule of geometry, and this section gives it.

## Areas and volumes

Make every length of a body larger by the same factor $\lambda$ and keep the angles. The body keeps its shape, and this change of size is **isometric scaling**. Start with cubes, because their sums are easy. A cube of side $s$ has the area $6s^{2}$ and the volume $s^{3}$. So cubes of side 1, 2 and 3 have the areas 6, 24 and 54, but the volumes 1, 8 and 27 (@fig:scl-cubes).

::: figure fig:scl-cubes {fig=f1-07-cubes width=1 interactive=scl-square-cube}
Cubes of side 1, 2 and 3, each made of cubes of side 1. Under each cube: its area, its volume and the area over the volume.
:::

Is this only true of cubes? No. Cut any body into small cubes, and scale it. Each small cube becomes a cube $\lambda$ times larger. So each part of the surface grows by $\lambda^{2}$, and each part of the volume by $\lambda^{3}$. For a body of size $L$ in a fixed shape, this gives the **square-cube law** for the area $A$ and the volume $V$:
$$ A \propto L^{2} , \qquad V \propto L^{3} , \qquad \frac{A}{V} \propto \frac{1}{L} . $$ {#eq:scl-square-cube}
For $L$ you can take any length of the body, its height or its width, since all lengths change by the same factor. The law holds while the shape stays the same. It holds for the area and the volume of one body, not of a body that grows by adding new parts. If the body is of one material, its mass $M$ and its weight $Mg$ grow as $V$. Then $L \propto M^{1/3}$ and $A \propto M^{2/3}$.

## The surface over the volume

Of the three parts of @eq:scl-square-cube, the last has the most effects. A small body has much surface for its volume, and a large body has little. That matters because many processes pass through a surface but act on a volume. Heat leaves through the skin, food and oxygen enter a cell through its wall, and the air pushes on the surface of a falling body. In each case the ratio $A/V$ sets how fast the process goes for each unit of volume.

How large is the effect? @fig:scl-sv plots $A/V$ of a cube against its side, from the size of a bacterium to the size of a whale. On the log axes the line has the slope $-1$, and between the two ends $A/V$ changes by a factor of more than $10^{7}$.

::: figure fig:scl-sv {fig=f1-07-sv width=1}
The area over the volume of a cube against its side, on log axes. The marks are at the sizes of four bodies of the Reynolds ladder of Chapter 6.
:::

::: example ex:scl-ice (One large ice cube or many small ones)
A drink needs 1 L of ice. You can use one cube of side 10 cm, or 1000 cubes of side 1 cm. Find the area of the ice in the two cases. Which one cools the drink faster?

*One cube.* $A = 6 \times (\qty{0.10}{m})^{2} = \qty{0.060}{m^2}$.

*Many cubes.* $A = 1000 \times 6 \times (\qty{0.010}{m})^{2} = \qty{0.60}{m^2}$.

*Meaning.* The volume is the same, but the small cubes have 10 times the area, the factor by which the side is smaller. Heat flows into the ice through its surface, so the small cubes take heat from the drink about 10 times faster at the start. They also melt sooner. The condition is that the small cubes do not touch each other and the drink flows round all of them.
:::

## A scaling exponent

Area and volume are two cases of a general pattern. When a quantity $Y$ of a body changes with its size as a power,
$$ Y \propto L^{\alpha} , $$ {#eq:scl-exponent}
the power $\alpha$ is the **scaling exponent** of $Y$ with $L$. Under isometric scaling the area has $\alpha = 2$, the volume and the mass have $\alpha = 3$, and $A/V$ has $\alpha = -1$. Two bodies of sizes $L_1$ and $L_2$ are enough to find it:
$$ \alpha = \frac{\log(Y_2/Y_1)}{\log(L_2/L_1)} . $$ {#eq:scl-exponent-two}
With many bodies, $\alpha$ is the slope of the line of $\log Y$ against $\log L$, found by least squares as in Chapter 4. Since $L \propto M^{1/3}$, an exponent with respect to the mass is one third of the exponent with respect to the length. So the area has the exponent $\frac{2}{3}$ with the mass.

Real bodies seldom keep their shape over a large range of size. Their measured exponent then differs from that of isometric scaling, and the difference tells how the shape changes. Chapter 8 follows this clue in animals.

::: check chk:scl-square-cube
1. A model of a statue is 5 times smaller than the statue in each length. The model needs 0.20 L of paint. How much paint does the statue need?
2. A person and a child of the same shape have the heights 1.80 m and 1.20 m. Find the ratio of their masses.
3. A cell of side 20 µm grows to the side 40 µm in the same shape. By what factor does its area over its volume change?
:::
