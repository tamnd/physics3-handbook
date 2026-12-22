---
title: The square-cube law
---

In 1638 Galileo published his *Two New Sciences*. The first of the two sciences was the strength of materials. On the Second Day of the book, he argues that nature cannot make trees or animals of any size from the same material and in the same shape. A large animal needs bones that are thicker in proportion than the bones of a small one [@galilei1914]. This section gives the rule of geometry behind his argument.

## Areas and volumes

Take a body and make every length of it larger by the same factor $\lambda$, with the angles kept. This change of size is **isometric scaling**: the body keeps its shape. A cube of side $s$ has the area $6s^{2}$ and the volume $s^{3}$. Cubes of side 1, 2 and 3 have the areas 6, 24 and 54, and the volumes 1, 8 and 27 (@fig:scl-cubes).

::: figure fig:scl-cubes {fig=f1-07-cubes width=1 interactive=scl-square-cube}
Cubes of side 1, 2 and 3, each made of cubes of side 1. Under each cube: its area, its volume and the area over the volume.
:::

The same holds for every shape, not only for cubes. Cut the body into very small cubes. Under isometric scaling, each small cube becomes a cube $\lambda$ times larger, so each part of the surface grows by $\lambda^{2}$ and each part of the volume by $\lambda^{3}$. For a body of size $L$ in a fixed shape, its area $A$ and its volume $V$ obey the **square-cube law**:
$$ A \propto L^{2} , \qquad V \propto L^{3} , \qquad \frac{A}{V} \propto \frac{1}{L} . $$ {#eq:scl-square-cube}
The size $L$ can be any length of the body, as its height or its width, because under isometric scaling all lengths change by the same factor. The law has two conditions. The shape stays the same, and the area and the volume are those of one body, not of a body that grows by new parts. For a body of one material, the mass $M$ and the weight $Mg$ grow as $V$, so $L \propto M^{1/3}$ and $A \propto M^{2/3}$.

## The surface over the volume

The last part of @eq:scl-square-cube is the one with the most effects. A small body has much surface for its volume, and a large body has little. Many processes go through a surface but act on a volume. Heat leaves a body through its skin, food and oxygen enter a cell through its wall, and the air pushes on the surface of a falling body. For each one, the ratio $A/V$ sets how fast the process is for each unit of volume.

@fig:scl-sv shows $A/V$ of a cube against its side, from the size of a bacterium to the size of a whale. The line has the slope $-1$ on the log axes. Between the bacterium and the whale, $A/V$ changes by a factor of more than $10^{7}$.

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

When a quantity $Y$ of a body changes with its size as a power,
$$ Y \propto L^{\alpha} , $$ {#eq:scl-exponent}
the power $\alpha$ is the **scaling exponent** of $Y$ with $L$. For isometric scaling, the area has $\alpha = 2$, the volume and the mass have $\alpha = 3$, and $A/V$ has $\alpha = -1$. From two bodies of sizes $L_1$ and $L_2$, the exponent is
$$ \alpha = \frac{\log(Y_2/Y_1)}{\log(L_2/L_1)} . $$ {#eq:scl-exponent-two}
From many bodies, $\alpha$ is the slope of the line of $\log Y$ against $\log L$, found by least squares as in Chapter 4. An exponent with respect to the mass is one third of the exponent with respect to the length, because $L \propto M^{1/3}$. So the area has the exponent $\frac{2}{3}$ with the mass.

Real bodies seldom keep their shape over a large range of size. Then the measured exponent differs from the exponent of isometric scaling, and the difference shows how the shape changes. Chapter 8 treats this case for animals.

::: check chk:scl-square-cube
1. A model of a statue is 5 times smaller than the statue in each length. The model needs 0.20 L of paint. How much paint does the statue need?
2. A person and a child of the same shape have the heights 1.80 m and 1.20 m. Find the ratio of their masses.
3. A cell of side 20 µm grows to the side 40 µm in the same shape. By what factor does its area over its volume change?
:::
