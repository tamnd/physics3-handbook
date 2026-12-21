---
title: Scalar fields
---

A weather report gives the temperature of a whole country on one map. Each town has its own number, and so does each point between the towns, even where no thermometer stands. The temperature is a function of the position: give it a point $\mathbf{r}$, and it gives back one number, $T(\mathbf{r})$. A **scalar field** is a quantity that has one number at each point of a region of space, as the temperature $T(\mathbf{r})$ of a room or the pressure $p(\mathbf{r})$ of the air. The word scalar says that the value is a number with a unit and no direction. The word field says that the number belongs to each point of the region, not only to the points where we measure it or draw it.

The height of the ground is a scalar field on a flat map. Each point $(x, y)$ of the map, with $x$ to the east and $y$ to the north, has the height $h(x, y)$ of the ground above the sea. The field has two variables, and it is easy to draw. The temperature of a room depends on three, $T(x, y, z)$, because the air near the ceiling is warmer than the air near the floor. A field can also change with time, as the temperature of the room after you switch on the heater. In this chapter the fields hold still, and the time does not appear.

## Contour lines

A map cannot show a number at every point, but it can show where the field has a given value. A **field map** of a scalar field on a plane draws its contour lines: each line joins the points where the field has one value. On a map for hikers, the contour lines of the height are often \qty{20}{m} apart in height, the contour interval. On a weather map, the lines of equal pressure are the isobars, and the lines of equal temperature are the isotherms. A field map also shades the region between the lines, darker for a larger value, so that you see at once where the field is high and where it is low. @fig:grd-contour-maps shows two field maps: a round hill, and the temperature of the room of @fig:grd-opening.

::: figure fig:grd-contour-maps {fig=f3-05-contour-maps width=1}
Two field maps. (a) A round hill, $h = h_0 e^{-(x^2 + y^2)/w^2}$ with $h_0 = \qty{120}{m}$ and $w = \qty{400}{m}$, with contour lines every \qty{20}{m}. The point P is the point of @ex:grd-hill-slopes. (b) The temperature of the room of @fig:grd-opening, with an isotherm every \qty{1}{°C}. In both maps darker grey means a larger value.
:::

Read a contour map in three steps. First, find the high and the low places: the top of the hill is the centre of the smallest closed line, and in the room the heater is a top and the window a valley. Second, read a value at a point between two lines: it lies between the values of the two lines. Third, read the slope from the space between the lines. Where the lines are close together, the field changes fast with the position, and the ground is steep. Where they are far apart, the field changes slowly. On the hill, the lines are closest about halfway up, so the hill is steepest there, not at the top.

Two contour lines of a field never cross, because a point has only one value. A contour line of a smooth field on a plane is a closed curve, or it runs to the edge of the map. In space, the points with one value of a field form a surface, not a line: the air at \qty{20}{°C} in a room fills a surface that bends round the heater. These surfaces are the level surfaces of the field, and a contour line is the cut of a level surface by a plane.

## The surface of a field

A scalar field of two variables also has a picture in space. Over each point $(x, y)$ of the map, raise a point to the height $z = f(x, y)$. The points form a surface, and for the field $h(x, y)$ of a hill, the surface is the shape of the hill. @fig:grd-surface shows the surface of the hill of @fig:grd-contour-maps a, and its contour map on the floor below it. Each contour line is the cut of the surface by a level plane at the height of the line, seen from straight above.

::: figure fig:grd-surface {fig=f3-05-surface width=1 interactive=contour-surface}
The surface $z = h(x, y)$ of the round hill of @fig:grd-contour-maps a, seen from the side, with its height drawn three times as large and its contour lines drawn on it every \qty{20}{m}. The same lines, seen from straight above, make the contour map on the floor. Where the surface is steep, the lines on the floor are close together.
:::

For the temperature of a room, the surface has nothing to do with a shape in the room. Its height is a temperature, not a length. Still, the picture helps: the hot places are tops, the cold places are valleys, and the steep parts are the places where the temperature changes fast.

## Partial derivatives

How steep is the hill at a point P? Walk east from P, along the $x$ axis, and keep $y$ fixed. The height then depends on $x$ only, and its rate of change is an ordinary derivative. This is the partial derivative of $h$ by $x$ [@boas2006, Chapter 4]:
$$ \frac{\partial h}{\partial x} = \lim_{\Delta x \to 0} \frac{h(x + \Delta x, y) - h(x, y)}{\Delta x} . $$ {#eq:grd-partial}
The round $\partial$ says that the other variables stay fixed. In the same way, $\partial h/\partial y$ is the rate of change as you walk north, with $x$ fixed. To compute a partial derivative, treat the other variables as constants and take the derivative as in Chapter 2. Math 3.0 gives the full theory in math3:N2, Chapter 4.

@fig:grd-partials shows what the two numbers mean. Cut the surface of the hill with a vertical plane through P along the $x$ axis. The cut is a curve, and $\partial h/\partial x$ is its slope at P. A cut along the $y$ axis gives a second curve, with the slope $\partial h/\partial y$. A partial derivative has the unit of the field divided by the unit of the position. For the height it is a metre per metre, a number with no unit: a slope of $-0.13$ means that the ground falls by \qty{0.13}{m} for each metre that you walk. For the temperature, $\partial T/\partial x$ is in K/m.

::: figure fig:grd-partials {fig=f3-05-partials width=1}
The two partial derivatives at the point P of the hill. (a) The vertical cut along the $x$ axis through P, and its tangent at P, with the slope $\partial h/\partial x$. (b) The cut along the $y$ axis, with the slope $\partial h/\partial y$. Both slopes are negative at P, because the top of the hill is to the south-west of P.
:::

::: example ex:grd-hill-slopes (The slopes of a round hill)
A round hill has the height $h = h_0 e^{-(x^2 + y^2)/w^2}$, with $h_0 = \qty{120}{m}$ and $w = \qty{400}{m}$, and its top at the origin. Find the height and the two partial derivatives at the point P with $x = \qty{200}{m}$ and $y = \qty{300}{m}$.

*Estimate.* P is $\sqrt{(\qty{200}{m})^2 + (\qty{300}{m})^2} = \qty{361}{m}$ from the top, a little less than $w$. At the distance $w$ the height is $h_0/e = \qty{44}{m}$, so the height at P is a little more, about \qty{50}{m}. The top lies to the south-west, so the ground falls as you walk east or north.

*Height.* The exponent is $(x^2 + y^2)/w^2 = 130000/160000 = 0.8125$, so
$$ h = h_0 e^{-(x^2 + y^2)/w^2} = \qty{53.25}{m} . $$
*Slopes.* With $y$ fixed, the chain rule (@eq:ser-chain) gives the derivative of the exponent, $-2x/w^2$, times the exponential:
$$ \frac{\partial h}{\partial x} = -\frac{2x}{w^2}\,h = -0.1331 , \qquad \frac{\partial h}{\partial y} = -\frac{2y}{w^2}\,h = -0.1997 . $$
*Check.* Both slopes are negative, as the estimate said. Walk \qty{10}{m} east from P, and you go down by about \qty{1.33}{m}; walk \qty{10}{m} north, and you go down by about \qty{2.00}{m}. The ratio of the two slopes is $y/x = 1.5$, because the hill is round: the slope depends only on the distance from the top and points to it. The units: m divided by $\mathrm{m^2}$, times m, is a pure number.
:::

The slope along the $y$ axis is larger than the slope along the $x$ axis, but neither is the steepest slope at P. If you walk straight toward the top, you climb faster than along either axis. @sec:grd-gradient combines the two partial derivatives into one vector, which gives the steepest slope and its direction.

## The slopes of a map

A partial derivative can also be read from a contour map with a ruler. Near P, measure the distance $\Delta x$ along the $x$ axis from one contour line to the next. The height changes by the contour interval $\Delta h$, so $\partial h/\partial x \approx \Delta h/\Delta x$, with the sign of the change. On the map of @fig:grd-contour-maps a, the line of \qty{60}{m} crosses the line $y = \qty{300}{m}$ at $x = \qty{145}{m}$, and the line of \qty{40}{m} at $x = \qty{293}{m}$. So $\partial h/\partial x \approx -20/148 = -0.135$ between them, close to the value of @ex:grd-hill-slopes. The reading is a mean over the step, and @sec:grd-maps makes it exact in the limit and computes its error.

::: check chk:grd-scalar-fields
1. The temperature of a metal plate is $T = 20 + 3x^2 y$, in °C with $x$ and $y$ in metres. Find $\partial T/\partial x$ and $\partial T/\partial y$ at $(1, 2)$, with their units.
2. On a map with a contour interval of \qty{10}{m}, two contour lines are \qty{25}{m} apart on the ground. Find the slope between them.
3. Can two isobars of a weather map cross? Explain.
:::
