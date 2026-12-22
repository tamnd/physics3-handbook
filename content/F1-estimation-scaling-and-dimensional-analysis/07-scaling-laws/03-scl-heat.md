---
title: Surface, volume and heat
---

A warm animal makes heat in all of its volume and loses heat through its skin. The square-cube law sets how these two change with its size. The same law sets how long a body takes to warm up or to cool down.

## Heat made and heat lost

Take an animal that keeps its body at a temperature $\Delta T$ above the air. Suppose that each kilogram of its body makes the same power $p$ of heat. It makes the power $pM \propto L^{3}$ and loses a power proportional to $A\,\Delta T \propto L^{2}\,\Delta T$, through a skin and a coat of the same kind. In a steady state the two are equal, so
$$ \Delta T \propto \frac{pM}{A} \propto L . $$ {#eq:scl-heat-balance}
A large animal with the same $p$ is warmer, and a small one is colder. To keep the same $\Delta T$, each kilogram of a small animal must make more heat, with
$$ p \propto \frac{A}{M} \propto \frac{1}{L} \propto M^{-1/3} . $$ {#eq:scl-heat-per-kg}
The law holds for animals of one shape, with the same skin and coat, in the same air. @fig:scl-heat shows the two powers against the size on log axes.

::: figure fig:scl-heat {fig=f1-07-heat width=1}
The heat made in the volume and the heat lost through the surface, for bodies of one shape at one temperature, on log axes. The two lines have the slopes 3 and 2 and cross at one size.
:::

::: example ex:scl-mouse (A mouse and a person)
A mouse has a mass of 20 g and a person 70 kg. If the two had the same shape and the same coat, how much more heat for each kilogram would the mouse need?

*The size.* $L_\text{person}/L_\text{mouse} = (70/0.020)^{1/3} = 3500^{1/3} = 15.2$.

*The heat.* By @eq:scl-heat-per-kg, the mouse needs 15.2 times more heat for each kilogram.

*Meaning.* A mouse eats much more for its mass than a person does. Real animals do not keep one shape and one coat, and Chapter 8 shows that the measured rate of heat for each kilogram follows a different exponent.
:::

## The time to cool

How long does a body take to reach the temperature of its surroundings? Two cases give two laws.

*The surface sets the time.* When heat flows easily inside the body, the body has one temperature at each moment, and the surface holds the heat back. The heat to remove is proportional to $V$, and the power that leaves is proportional to $A$. So the time grows as $V/A \propto L$. This is the case for a small body of metal in still air.

*The inside sets the time.* When the surface is held at the temperature of the surroundings, as in boiling water, the heat must flow from the centre to the surface by conduction. Then the only quantities are the size $L$ and the thermal diffusivity $\kappa$ of the material, in $\mathrm{m^{2}/s}$. It is the thermal conductivity over the heat capacity of each unit of volume. The only time that they give is $L^{2}/\kappa$, so the time to reach a given state is
$$ t_\text{cool} = \beta\,\frac{L^{2}}{\kappa} , $$ {#eq:scl-cooling}
with $\beta$ a number that depends on the shape and on the state. This law needs the surface at the outside temperature, so a body twice as large needs 4 times as long (@fig:scl-cooling). T1 Thermal Physics treats the flow of heat by conduction, and Chapter 6 of B1 gives the Biot number, the ratio that decides between the two cases.

::: figure fig:scl-cooling {fig=f1-07-cooling width=1 interactive=scl-cooling}
The temperature at the centre of two balls of one material, of radii $R$ and $2R$, after their surfaces are put at a higher temperature, against time. The dots mark 90 % of the change.
:::

::: example ex:scl-potato (A potato twice the size)
A round potato of radius 2.5 cm goes into boiling water. Take $\kappa = \qty{1.4e-7}{m^2/s}$, close to the value for water. For a ball whose surface is held at the temperature of the water, the centre reaches 90 % of the change when $\kappa t_\text{cool}/R^{2} = 0.304$. Find the time for this potato and for a potato of twice the radius.

*The small potato.* $t_\text{cool} = 0.304 \times (\qty{0.025}{m})^{2}/(\qty{1.4e-7}{m^2/s}) = \qty{1.36e3}{s}$, or 22.6 min.

*The large potato.* By @eq:scl-cooling, the time is $2^{2} = 4$ times longer: 90.3 min.

*Meaning.* Cut a large potato into pieces before you boil it. Pieces of half the size cook in a quarter of the time. In an oven the air gives the heat to the surface slowly, the surface does not reach the temperature of the oven at once, and the time grows less than 4 times.
:::

::: check chk:scl-heat
1. A shrew and a mouse have one shape and the masses 5 g and 20 g. By @eq:scl-heat-per-kg, which needs more heat for each kilogram, and by what factor?
2. An egg needs 6 min in boiling water. An egg of the same shape that is 1.2 times longer needs how long?
3. A small ball of copper cools in still air. Does its time to cool grow as $L$ or as $L^{2}$? Why?
:::
