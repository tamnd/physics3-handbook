---
title: Energy bar charts
---

A table of numbers can hide the story of a motion. A picture of the energy shows at a glance which store fills, which store empties, and whether the total stays the same. This section draws such pictures for a fall, a throw and a spring, first with no numbers and then with them.

## Drawing a bar chart

An **energy bar chart** shows the energy stores of a system at chosen moments of a motion, one bar for each store. In this chapter the stores are the kinetic energy $K$, the gravitational potential energy $U_g$ and the elastic energy $U_s$. Each store keeps its own colour in every chart of the chapter, and the bars stand on one base line, the zero of energy.

To draw a chart, follow these steps.

1. Name the system: the moving body, the Earth if the body rises or falls, and any spring that pushes it.
2. Choose the moments that you compare, as "before" and "after".
3. Choose the level of zero for $U_g$, and mark it on the sketch of the motion.
4. Draw one bar for each store at each moment. A store with no energy gets no bar, but it keeps its name.
5. Compare the heights: taller, shorter or the same.

Start with no numbers, because the heights only need to be right compared with each other, and that is the hard part. When the bars look right, the numbers follow with little effort.

The Earth belongs to the system because $U_g$ belongs to the body and the Earth together (@sec:kpe-gravity). So the work of gravity does not get a bar of its own. It is already in the chart as the change of $U_g$, since $W_g = -\Delta U_g$ (@eq:kpe-work-gravity). A bar for it as well would count gravity twice.

In the charts of this section, the total height of the bars stays the same from moment to moment. That happens only under two conditions: there is no drag or friction, and nothing outside the system does work on it. The air that drags breaks the first condition, and a hand that throws or a rope that pulls breaks the second. Chapter 4 states the rule and shows what changes when the conditions fail.

## A falling ball

Let a ball fall from rest through \qty{2.0}{m} to the floor, with no drag, @fig:kpe-drop-bars. Put the level of zero at the floor. At the top the ball is at rest, so all the energy is in $U_g$. As the ball falls, $U_g$ shrinks and $K$ grows by the same amount. Halfway down the two bars are equal, and as the ball reaches the floor all the energy is in $K$.

::: figure fig:kpe-drop-bars {fig=s15-03-drop-bars width=1 interactive=kpe-bars}
A ball falls from rest through \qty{2.0}{m} to the floor, the level of zero, with no drag. The bars of $K$ and $U_g$ at the top, halfway down and at the floor, with no numbers. The dashed line marks the total, the same at all three moments.
:::

In the moving version of @fig:kpe-drop-bars, the ball falls step by step, and the two bars trade height while their total stays the same.

::: example ex:kpe-drop (The bars of a falling ball)
A ball of \qty{0.50}{kg} falls from rest through \qty{2.0}{m} to the floor, with no drag. Put the level of zero at the floor. Find $K$ and $U_g$ at the top, after a fall of \qty{1.0}{m}, and as the ball reaches the floor. Then find the speed at the floor.

Inputs: $m = \qty{0.50}{kg}$; $h = \qty{2.0}{m}$ at the top; $v_0 = 0$; $g = \const{g}$.

Estimate: $m g h$ is about $0.5 \times 10 \times 2 = 10$ joules, so the bars run from 0 to about \qty{10}{J}.

*At the top.* By @eq:kpe-gravity, $U_g = m g h = \qty{0.50}{kg} \times \const{g} \times \qty{2.0}{m} = \qty{9.81}{J}$, and $K = 0$.

*After \qty{1.0}{m}.* The ball is \qty{1.0}{m} above the floor, so $U_g = \qty{4.905}{J}$. Gravity has done \qty{4.905}{J} of work on the ball, so $K = \qty{4.905}{J}$.

*At the floor.* $U_g = 0$ and $K = \qty{9.81}{J}$, @fig:kpe-ex-drop. From $K = \tfrac12 m v^2$ (@eq:kpe-kinetic),
$$ v = \sqrt{\frac{2 K}{m}} = \sqrt{\frac{2 \times \qty{9.81}{J}}{\qty{0.50}{kg}}} = \qty{6.264}{m/s} \approx \qty{6.3}{m/s} . $$

Units: kilograms times metres per second squared times metres give joules.

Check: the speed matches $\sqrt{2 g h}$ of S14, @eq:ffa-fall-speed. The mass cancels, so a ball of any mass lands at the same speed with no drag. Twice the height gives twice the energy, but only $\sqrt2$ times the speed, \qty{8.859}{m/s}.
:::

::: figure fig:kpe-ex-drop {fig=s15-03-ex-drop width=1}
The bars of the ball of @ex:kpe-drop, with their values in joules. The level of zero is the floor. The total stays at \qty{9.81}{J}.
:::

## A throw straight up

Throw a ball straight up and catch it again at the same height. Which bars would you draw at the top? Try a sketch of the three moments before you look at @fig:kpe-throw-bars. Take the ball of @ex:kpe-drop, thrown up at \qty{8.0}{m/s}, with the level of zero at the hand. The chart starts as the ball leaves the hand, so the work of the hand in the throw is already done and needs no bar.

::: example ex:kpe-throw (The height of a throw)
The ball of \qty{0.50}{kg} leaves the hand straight up at \qty{8.0}{m/s}. With no drag, find its kinetic energy at the hand and the height of its top above the hand. Then find its kinetic energy back at the hand.

Inputs: $m = \qty{0.50}{kg}$; $v_0 = \qty{8.0}{m/s}$; the level of zero at the hand.

Estimate: $\tfrac12 \times 0.5 \times 64 = 16$ joules. With $m g \approx \qty{5}{N}$, the ball rises about $16 / 5 \approx \qty{3}{m}$.

*At the hand.* $K = \tfrac12 m v_0^2 = \tfrac12 \times \qty{0.50}{kg} \times (\qty{8.0}{m/s})^2 = \qty{16}{J}$, and $U_g = 0$.

*At the top.* The ball stops for a moment, so $K = 0$ and $U_g = \qty{16}{J}$. From $U_g = m g h$,
$$ h = \frac{U_g}{m g} = \frac{\qty{16}{J}}{\qty{0.50}{kg} \times \const{g}} = \qty{3.262}{m} \approx \qty{3.3}{m} . $$

*Back at the hand.* The ball is at the level of zero again, so $U_g = 0$ and $K = \qty{16}{J}$. It comes back at \qty{8.0}{m/s}.

Units: joules per newton are metres.

Check: $h = v_0^2 / (2 g)$ is the height of S14, @eq:ffa-max-height. The mass cancels again. A faster throw goes higher, and twice the speed gives four times the height.
:::

::: figure fig:kpe-throw-bars {fig=s15-03-throw-bars width=1}
The ball of @ex:kpe-throw, thrown straight up at \qty{8.0}{m/s} with the level of zero at the hand. The bars as it leaves the hand, at the top and back at the hand, with their values in joules.
:::

On the way up, the two bars are equal at half the top height, \qty{1.631}{m}, where each holds \qty{8.0}{J}. The speed there is \qty{5.657}{m/s}, not half of \qty{8.0}{m/s}. Half the kinetic energy means $1/\sqrt2$ of the speed, because $K$ grows as the square of the speed.

## A ball on a spring

Now combine the two kinds of potential energy. Stand the launcher spring of @ex:kpe-launcher upright, press the ball of \qty{50}{g} down on it by \qty{5.0}{cm}, and let go. How high does the ball rise? Put the level of zero at the lowest point of the ball, @fig:kpe-spring-bars.

At the start the ball is at rest and low, so all the energy is elastic: $U_s = \qty{0.50}{J}$. The spring pushes the ball up until the spring reaches its natural length, and there the ball leaves it. By then the ball has risen \qty{5.0}{cm}, so its gravitational potential energy is
$$ U_g = m g x = \qty{0.050}{kg} \times \const{g} \times \qty{0.050}{m} = \qty{0.024525}{J} . $$

The rest, $\qty{0.50}{J} - \qty{0.024525}{J} = \qty{0.475475}{J}$, is the kinetic energy of the ball as it leaves the spring. Its speed is then $\sqrt{2 K / m} = \qty{4.361}{m/s}$, a little less than the \qty{4.472}{m/s} of the level launcher. At the top all \qty{0.50}{J} is in $U_g$, at the height $U_g / (m g) = \qty{1.019}{m}$ above the lowest point.

::: figure fig:kpe-spring-bars {fig=s15-03-spring-bars width=1}
The ball of \qty{50}{g} pressed \qty{5.0}{cm} down on the upright spring of \qty{400}{N/m}, with the level of zero at its lowest point. The bars of $K$, $U_g$ and $U_s$ in joules, with the ball held down, as it leaves the spring, and at the top.
:::

The small bar of $U_g$ at the moment the ball leaves shows the size of the height effect that @ex:kpe-launcher left out. Here it takes about \qty{0.025}{J} of the \qty{0.50}{J}, or 5 percent, and it lowers the launch speed by only about 2.5 percent.

::: check chk:kpe-bar-charts
1. A book slides off a shelf and falls \qty{1.5}{m} to the floor. Sketch its bars at the shelf and as it reaches the floor, with the level of zero at the floor.
2. Why does an energy bar chart of a falling ball have no bar for the work of gravity?
3. Redraw the chart of @ex:kpe-throw with the level of zero at the top. Which values change, and which change of $U_g$ stays the same?
4. The ball of @fig:kpe-spring-bars is pressed down twice as far. About how many times higher does it rise?
5. A ball falls with drag. Does the total height of its bars stay the same? Give a reason.
:::
