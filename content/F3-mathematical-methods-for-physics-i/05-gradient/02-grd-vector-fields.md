---
title: Vector fields
---

Stand on a bridge and drop a few leaves on the water. In the middle of the river they hurry away, and near the banks they hardly move. Behind a pier they turn slowly in the still water. The water has a speed and a direction at each point, so the current is a vector at each point: a vector field, $\mathbf{v}(\mathbf{r})$. The wind, the pull of gravity and the flow of heat in a wall are vector fields too. A vector field in a plane is two scalar fields, one for each component:
$$ \mathbf{v}(x, y) = v_x(x, y)\,\hat{\mathbf{x}} + v_y(x, y)\,\hat{\mathbf{y}} , $$ {#eq:grd-vector-field}
and in space it has a third component along $\hat{\mathbf{z}}$. The field has a size and a direction at each point of its region, whether or not a map draws an arrow there.

## Arrows on a grid

One way to draw a vector field is the way a weather map draws the wind. Choose a grid of points, compute the vector at each point, and draw it as an arrow that starts at the point or has its middle there. The length of each arrow is the size of the vector times one scale for the whole map, so a short arrow means a weak field. Give the scale on the map, as \qty{1}{cm} for \qty{10}{m/s}, so that a reader can measure a speed with a ruler. @fig:grd-wind is a map of this kind.

::: figure fig:grd-wind {fig=f3-05-wind width=0.85}
The wind near the ground round a region of low pressure in the northern hemisphere. The grey lines are isobars, every \qty{4}{hPa} from \qty{996}{hPa} at the centre to \qty{1012}{hPa}. The arrows show the wind on a grid: it blows round the low counterclockwise and a little in toward its centre, and it is fastest where the isobars are closest together.
:::

The map shows a low, a region where the pressure of the air is lower than round it. The wind does not blow straight into the low. The Earth turns under it and bends its path, so in the northern hemisphere the air goes round the low counterclockwise, close to the isobars. Friction with the ground slows the lowest air, and it turns a little in toward the low. The map holds two fields at once: the scalar field of the pressure, as isobars, and the vector field of the wind, as arrows. @sec:grd-force-potential shows that the push of the air comes from the scalar field of the pressure.

An arrow map has two limits. On a grid that is too fine, the arrows run into each other. And you see the field only at the grid points. The field is there between them too. To find it there, use the formula of the field, or the arrows near the point, which change little over a short step.

## Field lines

Now follow one leaf down the river and draw its path. A field line is a curve whose direction at each point is the direction of the field there. Start at a point, take a short step along the field, find the field at the new point, and take the next step. The steps make a curve that follows the arrows, as in @fig:grd-river. Such a line shows the direction of the field at every one of its points, not only at the points of a grid.

::: figure fig:grd-river {fig=f3-05-river width=1}
The current of a river as a vector field. (a) A straight river \qty{20}{m} wide: the arrows are longest in the middle and zero at the banks, but the field lines (accent) are straight, parallel and equally spaced. (b) The water flows past the round pier of a bridge. The field lines crowd together beside the pier, where the water is fastest, and spread out in front of it and behind it, where the water is slow.
:::

When the flow of a river does not change with time, a field line is the path of a small leaf on the water. Engineers call these lines streamlines. By themselves, the lines do not always give the size of a field. In the straight river of @fig:grd-river a, the water is fastest in the middle and at rest at the banks, but the lines are evenly spaced. The arrows show the speed, and the lines show only the direction. Near the pier of @fig:grd-river b, the lines do crowd together where the water is fast. The water between two lines cannot leave them, so a narrow channel between two lines must carry the water faster. Chapter 6 shows when the spacing of the lines gives the size of the field. The field must have no sources, as the flow of water that you cannot squeeze.

A field line is not always the path of a body. The field lines of gravity point straight down, but a thrown ball follows a curve. Gravity gives the direction of the acceleration of the ball, not of its velocity. Only when the field is the velocity of a steady flow is a field line a path.

::: example ex:grd-river (The current of a river)
A straight river has the width $W = \qty{20}{m}$. Across the river, with $y$ from the middle, the speed of the water is $v = v_\text{max}(1 - 4y^2/W^2)$, with $v_\text{max} = \qty{1.5}{m/s}$, and the water flows along $\hat{\mathbf{x}}$. Find the current at $y = \qty{5.0}{m}$, halfway from the middle to a bank, and the mean speed across the river.

*Estimate.* The speed falls from \qty{1.5}{m/s} in the middle to zero at a bank. Halfway, it is between the two, and the mean is a little more than half the largest speed, because the curve is flat in the middle.

*Current.* The field is $\mathbf{v} = v\,\hat{\mathbf{x}}$, with $v_y = 0$ everywhere. At $y = \qty{5.0}{m}$,
$$ v = v_\text{max}\left(1 - \frac{4y^2}{W^2}\right) = \qty{1.125}{m/s} . $$
*Mean.* The mean of $1 - 4y^2/W^2$ from $y = -W/2$ to $W/2$ is $\tfrac23$, by the mean of a function of @eq:itg-mean, so the mean speed is $\tfrac23 v_\text{max} = \qty{1.0}{m/s}$.

*Check.* Halfway to the bank the water still moves at three quarters of its largest speed: the profile is flat in the middle and falls fast near the banks. A stick that floats in the middle travels \qty{1.5}{m} each second, and a stick near a bank much less, so a line of sticks thrown across the river bends into a parabola.
:::

## The field of gravity

The pull of gravity on a body of mass $m$ is $m\mathbf{g}$, where $\mathbf{g}(\mathbf{r})$ is the field of gravity at the place of the body. Near the ground, in a room or on a hill, $\mathbf{g}$ is the same at every point: it points down and has the size $g = \const{g}$. A uniform field of this kind has parallel arrows of one length, as in @fig:grd-gravity a.

Far from the ground, the field of the Earth points to its centre and falls as the square of the distance $r$ from the centre:
$$ \mathbf{g}(\mathbf{r}) = -\frac{GM}{r^2}\,\hat{\mathbf{r}} = -\frac{GM}{r^3}\,\mathbf{r} , $$ {#eq:grd-gravity-field}
where $\hat{\mathbf{r}} = \mathbf{r}/r$ is the unit vector that points away from the centre, and $GM = \const{GM_E}$ for the Earth. The second form gives the components at once: $g_x = -GMx/r^3$, and the same for $y$ and $z$. At twice the radius of the Earth the field is a quarter of its value at the ground, and at three times the radius it is a ninth (@fig:grd-gravity b). Near the ground, in a region much smaller than the Earth, the arrows are almost parallel and almost equal. The uniform field is the field of the Earth seen from close up.

::: figure fig:grd-gravity {fig=f3-05-gravity width=1}
The field of gravity of the Earth. (a) In a region of \qty{1}{km} near the ground, the field is uniform: the arrows are parallel and of one length. (b) Far from the Earth, the arrows point to the centre and their lengths fall as $1/r^2$; the circles are at two and at three times the radius $R$ of the Earth.
:::

::: example ex:grd-gravity-orbit (Gravity at the height of a space station)
A space station circles the Earth at the height $z = \qty{420}{km}$ above the ground. Find the size of the field of gravity there, with $GM = \const{GM_E}$ and the mean radius $R = \const{R_E_mean}$ of the Earth.

*Estimate.* The height is about 7 percent of the radius, so $r^2$ is about 14 percent more than $R^2$, and the field is about 12 percent less than at the ground, near \qty{8.6}{m/s^2}.

*Field.* The distance from the centre is $r = R + z = \qty{6791}{km}$, and by @eq:grd-gravity-field
$$ g = \frac{GM}{r^2} = \qty{8.643}{m/s^2} . $$
*Check.* The ratio to the value at the ground is $(R/r)^2 = 0.8801$, and $0.8801\,g = \qty{8.63}{m/s^2}$ with $g = \const{g}$, close to the result. The small difference comes from $g$ at the ground, which includes the effect of the turning Earth. The station and the astronauts in it float because they fall freely in this field, not because the field is zero.
:::

::: check chk:grd-vector-fields
1. A field in the plane is $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$. Draw its arrows at the four points $(1, 0)$, $(0, 1)$, $(-1, 0)$ and $(0, -1)$. What shape do its field lines have?
2. Find the field of gravity of the Earth at $r = 2R$, as a fraction of $g$ at the ground.
3. A ball is thrown sideways in a room. Does it follow a field line of $\mathbf{g}$? Explain.
:::
