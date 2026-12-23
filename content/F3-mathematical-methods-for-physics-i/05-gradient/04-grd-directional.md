---
title: Directional derivatives
---

Watch a cyclist on a steep street who swings from one side of the road to the other. The way is longer, but each metre of it is less steep. A road, a trail or a ski run uses the same trick: it crosses the slope at an angle. The gradient gives the slope in every direction, with one dot product.

## The slope in a direction

Pick a direction on the map, with a unit vector $\hat{\mathbf{u}}$, and walk along it from the point P. After a distance $s$ you are at $\mathbf{r}_P + s\hat{\mathbf{u}}$, and the field there is a function of $s$ only. Its derivative at $s = 0$ is the directional derivative of $f$ along $\hat{\mathbf{u}}$, written $D_{\hat{\mathbf{u}}} f$. Divide @eq:grd-df by the step $\mathrm{d}s$, with $\mathrm{d}\mathbf{r} = \hat{\mathbf{u}}\,\mathrm{d}s$:
$$ D_{\hat{\mathbf{u}}} f = \frac{\mathrm{d}f}{\mathrm{d}s} = \hat{\mathbf{u}} \cdot \nabla f = \lvert \nabla f \rvert \cos\theta . $$ {#eq:grd-directional}
This is the chain rule (@eq:ser-chain) for a function of two variables, each of which depends on $s$. Math 3.0 gives its proof in math3:N2, Chapter 5. The partial derivatives are two cases of @eq:grd-directional: $\partial f/\partial x$ is the directional derivative along $\hat{\mathbf{x}}$, and $\partial f/\partial y$ is the one along $\hat{\mathbf{y}}$.

The directional derivative is the projection of the gradient on the direction (@eq:vec-projection). Cut the surface of the field with a vertical plane through P along $\hat{\mathbf{u}}$, and the cut is a curve. The directional derivative is the slope of that curve at P, as in @fig:grd-cut. Now turn the plane about P. The slope of the cut is $+\lvert \nabla f \rvert$ along the gradient, zero along the contour line, and $-\lvert \nabla f \rvert$ against the gradient.

::: figure fig:grd-cut {fig=f3-05-cut width=1 interactive=directional-slope}
The directional derivative as the slope of a cut. (a) The map of the round hill, with the gradient at P and a direction $\hat{\mathbf{u}}$ at the angle $\theta$ to it. (b) The height along the line through P in the direction $\hat{\mathbf{u}}$, with the tangent at P. Its slope is $\hat{\mathbf{u}} \cdot \nabla h = \lvert \nabla h \rvert \cos\theta$.
:::

::: example ex:grd-slope-north-east (The slope toward the north-east)
On the round hill of @ex:grd-steepest-climb, at P, the gradient is $\nabla h = -0.1331\,\hat{\mathbf{x}} - 0.1997\,\hat{\mathbf{y}}$. A path leaves P toward the north-east. Find its slope.

*Estimate.* The top is to the south-west, so a path toward the north-east goes down, nearly the steepest way. Its slope is a little less than 0.24 in size, and negative.

*Direction.* The unit vector toward the north-east is $\hat{\mathbf{u}} = (\hat{\mathbf{x}} + \hat{\mathbf{y}})/\sqrt{2}$.

*Slope.* By @eq:grd-directional,
$$ D_{\hat{\mathbf{u}}} h = \frac{-0.1331 - 0.1997}{\sqrt{2}} = -0.2353 . $$
The path falls by about \qty{24}{cm} for each metre.

*Check.* The size $0.2353$ is less than the steepest slope 0.2400. The angle between the path and $-\nabla h$ is $\arccos(0.2353/0.2400) = 11.3^\circ$, which is the angle between the north-east and the line from the top through P.
:::

## Switchbacks

A trail for walkers seldom climbs at more than a slope of about 0.10, and many hillsides are steeper than that. So the trail crosses the slope at an angle and turns back at the end of each leg. Such a turn is a switchback. Let the steepest slope be $\lvert \nabla h \rvert$, and give the trail the slope $G$. Then @eq:grd-directional gives the angle $\theta$ between the trail and the gradient:
$$ \cos\theta = \frac{G}{\lvert \nabla h \rvert} . $$ {#eq:grd-switchback}
On a slope of 0.40 (an angle of $21.8^\circ$) a trail with $G = 0.10$ runs at $\theta = 75.5^\circ$ to the gradient, $14.5^\circ$ off the contour line. Each metre of height then needs \qty{10}{m} of trail in place of \qty{2.5}{m} straight up. @fig:grd-hiker shows the trail on a map. A road for cars has a smaller $G$ and longer legs.

::: figure fig:grd-hiker {fig=f3-05-hiker width=1}
A trail with switchbacks. (a) The map of a hillside, with the gradient and a trail (accent) that crosses the contour lines at the angle $\theta$ to the gradient, with $\cos\theta = G/\lvert \nabla h \rvert$. (b) The height along the trail and along the fall line: the trail climbs the same height over a longer distance.
:::

The rule works both ways. Read the angle $\theta$ between a trail and the fall line from a map, and the slope of the trail is $\lvert \nabla h \rvert \cos\theta$. A trail that runs along a contour line is level, however steep the hillside is.

## The rate along a path

Walk from the window toward the heater with a thermometer in your hand. Its reading rises, and it rises faster if you walk faster. Let a probe move through a field with the velocity $\mathbf{v}$. In the time $\mathrm{d}t$ it moves by $\mathrm{d}\mathbf{r} = \mathbf{v}\,\mathrm{d}t$, and by @eq:grd-df its reading changes by $\nabla f \cdot \mathbf{v}\,\mathrm{d}t$. So the rate of change of its reading is
$$ \frac{\mathrm{d}f}{\mathrm{d}t} = \nabla f \cdot \mathbf{v} = \lvert \mathbf{v} \rvert \, D_{\hat{\mathbf{v}}} f , $$ {#eq:grd-rate-path}
for a field that does not change in time. The rate is the speed times the directional derivative along the motion. A probe that moves along a level surface reads a constant value, however fast it moves.

::: example ex:grd-drone (A drone in warm air)
On a calm morning a drone carries a thermometer over flat ground near a town. The town is to the east, and the air is warmer toward it, with $\partial T/\partial x = \qty{0.0020}{K/m}$. The air cools with height, with $\partial T/\partial z = \qty{-0.0065}{K/m}$. The drone climbs toward the east at $\qty{5.0}{m/s}$, at $30^\circ$ above the ground. Find the rate at which its reading changes.

*Estimate.* The climb is \qty{2.5}{m/s}, and the cooling with height is three times as large per metre as the warming toward the town. So the reading falls at about $(\qty{0.0065}{K/m})(\qty{2.5}{m/s}) = \qty{0.016}{K/s}$ from the climb, less a part from the motion east.

*Velocity.* With $x$ to the east and $z$ up, $v_x = (\qty{5.0}{m/s})\cos 30^\circ = \qty{4.330}{m/s}$ and $v_z = (\qty{5.0}{m/s})\sin 30^\circ = \qty{2.5}{m/s}$.

*Rate.* By @eq:grd-rate-path,
$$ \frac{\mathrm{d}T}{\mathrm{d}t} = (\qty{0.0020}{K/m})(\qty{4.330}{m/s}) + (\qty{-0.0065}{K/m})(\qty{2.5}{m/s}) = \qty{-0.00759}{K/s} . $$
In one minute the reading falls by \qty{0.455}{K}.

*Check.* The units: K/m times m/s gives K/s. The motion east by itself gives $+\qty{0.0087}{K/s}$ and the climb by itself $-\qty{0.0163}{K/s}$; the dot product adds the two parts.
:::

A slow thermometer lags behind the rate of @eq:grd-rate-path. For this reason, the pilot of a drone survey flies slowly where the gradient is large.

::: check chk:grd-directional
1. At a point where $\nabla f = 3\,\hat{\mathbf{x}} - 4\,\hat{\mathbf{y}}$, find the directional derivative along $\hat{\mathbf{u}} = (3\,\hat{\mathbf{x}} + 4\,\hat{\mathbf{y}})/5$.
2. A hillside has a steepest slope of 0.30. A path crosses the slope at $60^\circ$ to the fall line. Find the slope of the path.
3. A boat moves at \qty{2.0}{m/s} along a contour line of the depth on a chart. How fast does its depth reading change?
:::
