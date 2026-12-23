---
title: The horizontal launch
---

Where does a ball that rolls off a table land? A ball that leaves the edge of a table with a horizontal velocity makes a horizontal launch. Here the launch point is at the height $h$ above a level floor, and the air is left out. The launch speed is $v$, so $v_x = v$. The axes are those of @sec:tdm-independent: $x$ across, $y$ up, the origin at the launch point.

## The range

The time in the air comes from the vertical motion, a fall from rest through the height $h$, so @eq:ffa-fall-time gives $t = \sqrt{2h/g}$. The launch speed does not change this time, but in that time the ball moves the distance $vt$ across. The **range** $R$ is the horizontal distance from the launch point to the landing point. It is measured from the point on the floor straight below the edge.

::: derivation der:tdm-horizontal-range (The range of a horizontal launch)
A ball leaves the launch point horizontally at the speed $v$, at the height $h > 0$ above a level floor, and the air does not matter. By @eq:tdm-x and @eq:ffa-drop-y,
$$ x = vt , \qquad y = -\frac{1}{2} g t^2 . $$
The ball reaches the floor when $y = -h$, so $h = \frac{1}{2} g t^2$ and $t = \sqrt{2h/g}$, with $g > 0$. At this time $x = R$:
$$ R = v \sqrt{\frac{2h}{g}} . $$ {#eq:tdm-range}
:::

The rule holds only under four conditions. The launch is horizontal, the air is left out, the floor is level, and $h$ is measured from the launch point to the floor. The range is proportional to $v$, so twice the speed gives twice the range. It grows as $\sqrt{h}$, so four times the height gives twice the range, @fig:tdm-range-height.

::: figure fig:tdm-range-height {fig=s14-05-range-height width=0.9}
The range $R = v\sqrt{2h/g}$ of a horizontal launch against the height $h$, for three launch speeds, with no air and a level floor. The dot is the ball of @ex:tdm-table-ball.
:::

::: example ex:tdm-table-ball (Where the ball off the table lands)
A ball rolls off a table \qty{0.80}{m} high at \qty{1.5}{m/s}, horizontally, as in @fig:tdm-opening. Where does it land? The floor is level, and the air does not matter.

The time in the air is
$$ t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{2 \times \qty{0.80}{m}}{\const{g}}} = \qty{0.404}{s} . $$
In this time the ball moves across
$$ R = vt = \qty{1.5}{m/s} \times \qty{0.4039}{s} = \qty{0.61}{m} . $$
The ball lands \qty{0.61}{m} from the point on the floor below the edge.

Check: in @fig:tdm-two-balls ball B is \qty{60}{cm} across after \qty{0.40}{s}, and it lands soon after.
:::

The rule also works backward: a measured range gives the launch speed, $v = R / \sqrt{2h/g}$.

::: example ex:tdm-launch-speed (The launch speed from the landing mark)
A marble leaves the same table, \qty{0.80}{m} high, horizontally, and its landing mark is \qty{0.45}{m} from the point below the edge. How fast did it leave the table?

The time in the air is the same as in @ex:tdm-table-ball, \qty{0.4039}{s}, so
$$ v = \frac{R}{t} = \frac{\qty{0.45}{m}}{\qty{0.4039}{s}} = \qty{1.1}{m/s} . $$
Check: a range of \qty{0.45}{m} is 0.74 of \qty{0.61}{m}, and $0.74 \times \qty{1.5}{m/s} = \qty{1.1}{m/s}$.
:::

## The path

What shape is the path? To find it, take the time out of the two equations. From $x = vt$, $t = x/v$. Put this into $y = -\frac{1}{2} g t^2$:
$$ y = -\frac{g}{2v^2}\, x^2 . $$ {#eq:tdm-path}
The number $g/(2v^2)$ is the same at each point, so the path is a parabola with its top at the launch point. @fig:tdm-parabola draws it with a dot every \qty{0.05}{s}, as in the strobe picture. Galileo proved this in the Fourth Day of his *Two New Sciences* [@galilei1914, p. 245]. A faster ball gives a wider parabola, because $v^2$ is larger.

::: figure fig:tdm-parabola {fig=s14-05-parabola width=0.9 interactive=tdm-launch}
The path of the ball of @ex:tdm-table-ball, drawn to scale, with a dot every \qty{0.05}{s}. The dots are equally spaced across and farther apart down at each step. The ball falls \qty{0.80}{m} and lands \qty{0.61}{m} across.
:::

## The velocity at landing

The two parts of the velocity at landing come from the two motions. Across, $v_x = v$, and down, @eq:ffa-drop-v gives $v_y = -gt$. @eq:tdm-pythagoras adds them, @fig:tdm-landing-velocity.

::: example ex:tdm-landing-velocity (The velocity at landing)
Find the velocity of the ball of @ex:tdm-table-ball when it reaches the floor.

Across, $v_x = \qty{1.5}{m/s}$, and down, $v_y = -gt = -\const{g} \times \qty{0.4039}{s} = \qty{-3.96}{m/s}$. The speed is
$$ v = \sqrt{v_x^2 + v_y^2} = \sqrt{(\qty{1.5}{m/s})^2 + (\qty{3.962}{m/s})^2} = \qty{4.24}{m/s} . $$
The direction is 1.5 across for 3.96 down, or about 1 across for 2.6 down: forward and steeply down.

Check: @eq:ffa-fall-speed gives $|v_y| = \sqrt{2gh} = \sqrt{2 \times \const{g} \times \qty{0.80}{m}} = \qty{3.96}{m/s}$.
:::

::: figure fig:tdm-landing-velocity {fig=s14-05-landing-velocity width=0.9}
The velocity of the ball of @ex:tdm-table-ball at the floor, to scale. The horizontal part is \qty{1.5}{m/s} and the vertical part is \qty{3.96}{m/s} down; their sum, \qty{4.24}{m/s}, points along the path.
:::

## A launch with given parts

The same method works for a ball that starts with a vertical part too. Treat each part on its own axis.

::: example ex:tdm-parts (A ball thrown up and forward)
A ball leaves level ground with $v_x = \qty{4.0}{m/s}$ and $v_y = \qty{3.0}{m/s}$ up (made up). How long is it in the air, how high does it rise, and how far away does it land?

The launch speed is $\sqrt{4.0^2 + 3.0^2} = \qty{5.0}{m/s}$, in the direction 3 up for 4 across. Up and down, the ball is a ball thrown straight up at \qty{3.0}{m/s}, as in @sec:ffa-throw-up. It reaches the top after $\qty{3.0}{m/s} / g = \qty{0.306}{s}$, at the height
$$ \frac{v_y^2}{2g} = \frac{(\qty{3.0}{m/s})^2}{2 \times \const{g}} = \qty{0.46}{m} , $$
and it is back on the ground after twice that time, \qty{0.612}{s}. Across, it lands at $\qty{4.0}{m/s} \times \qty{0.6116}{s} = \qty{2.4}{m}$.
:::

@eq:tdm-range does not apply here, because the launch is not horizontal.

## Galileo's folio 116v

Near 1608, by the date that Drake gives, Galileo rolled a ball down a sloping plane from a start height $h$ above the table. The ball then ran off the table horizontally [@drake1973; @naylor1976]. He wrote down the distance $d$ from the foot of the table to the landing point. His unit of length was the punto, a small unit of his own. Drake reads the height of the table as 828 punti. The page is folio 116v of his notes on motion. @fig:tdm-folio redraws the five paths from his numbers.

| $h$ (punti) | 300 | 600 | 800 | 828 | 1000 |
| --- | --- | --- | --- | --- | --- |
| $d$ on the folio (punti) | 800 | 1172 | 1328 | 1340 | 1500 |
| $d$ predicted (punti) | 800 | 1131 | 1306 | 1329 | 1461 |
| difference (percent) | 0 | +3.6 | +1.7 | +0.8 | +2.7 |
| $d/\sqrt{h}$ ($\sqrt{\text{punti}}$) | 46.2 | 47.8 | 47.0 | 46.6 | 47.4 |

The third row is a check of this book, not Galileo's. If the ramp keeps the same slope, the ball has the same constant acceleration $a$ down it each time, and it starts from rest. By @eq:acc-v2, $v^2 = 2as$, where $s$ is the length along the ramp, and $s$ is proportional to $h$, so $v$ grows as $\sqrt{h}$. The table is the same each time, so the fall time is the same, and by @eq:tdm-range $d$ grows as $\sqrt{h}$ too. From the first column, $d = 800\sqrt{h/300}$ punti.

::: example ex:tdm-folio (Galileo's second column)
Predict $d$ for $h = 600$ punti from the first column, and compare.

Twice the height gives $\sqrt{2}$ times the distance: $800 \times \sqrt{2} = 1131$ punti. The folio gives 1172 punti, 41 punti or 3.6 percent more.
:::

All five values of $d/\sqrt{h}$ lie within 2 percent of 47.0. So the distances grow as the square root of the height, to about 2 percent. The first column has the smallest ratio, so every prediction from it comes out a little short.

::: figure fig:tdm-folio {fig=s14-05-folio width=1}
Galileo's folio 116v redrawn to scale from its numbers, as read by Drake [@drake1973]. The ball leaves a table 828 punti high and lands at the dots. The triangles below the floor are the landing points that $d = 800\sqrt{h/300}$ punti predicts from the first column.
:::

::: check chk:tdm-horizontal-launch
1. A ball leaves a table horizontally. How does its time in the air change if the launch speed is doubled? How does its range change?
2. Two balls leave tables of \qty{0.45}{m} and \qty{1.80}{m} at the same horizontal speed. Compare their ranges.
3. Why does @eq:tdm-range not give the range of a ball thrown up at a slant from the ground?
:::
