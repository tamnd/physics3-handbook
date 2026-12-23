---
title: Average velocity
---

How fast did an object move? Its displacement says how far and in which direction, but not how fast. For that, divide the displacement by the time that the motion took.

## Average velocity and average speed

An object has the displacement $\Delta x$ in the time interval $\Delta t = t_\text{final} - t_\text{initial}$. Its **average velocity** over the interval is
$$ \bar v = \frac{\Delta x}{\Delta t}. $$
The bar over the $v$ means "the average", and the unit is the metre per second, m/s. The time interval is always positive, so the average velocity has the sign of the displacement. It is positive if the object ends on the positive side of its start, and negative if it ends on the negative side.

The **average speed** over the same interval is the distance travelled divided by the time:
$$ \text{average speed} = \frac{s}{\Delta t}. $$
It is never negative, and it has no direction. It equals the size of the average velocity only if the object never turns back during the interval. If it turns back, the average speed is larger.

::: example ex:vel-dog-average (The dog, again)
The dog of @fig:vel-there-and-back runs \qty{30}{m} out to the ball in \qty{6.0}{s} and \qty{20}{m} back in \qty{6.5}{s}. Find its average velocity and its average speed over the whole trip.

The whole trip takes $\Delta t = \qty{6.0}{s} + \qty{6.5}{s} = \qty{12.5}{s}$. From @ex:vel-dog-trip, $\Delta x = +\qty{10}{m}$ and $s = \qty{50}{m}$. So
$$ \bar v = \frac{+\qty{10}{m}}{\qty{12.5}{s}} = +\qty{0.80}{m/s}, \qquad \text{average speed} = \frac{\qty{50}{m}}{\qty{12.5}{s}} = \qty{4.0}{m/s}. $$
The average speed is five times the size of the average velocity. The dog ran fast, but it ended only \qty{10}{m} from where it started.

Check: on the way out the dog did not turn back, so over that part its average velocity and its average speed agree: $\qty{30}{m} / \qty{6.0}{s} = \qty{5.0}{m/s}$ for both.
:::

## The chord on a graph

Where does the average velocity show on a position-time graph? Take the two points at the start and at the end of an interval. The straight line through them is a *chord* of the graph. Its run is $\Delta t$ and its rise is $\Delta x$, so the slope of the chord is the average velocity over the interval. This holds for any position-time graph, straight or curved.

@fig:vel-chord shows the graph of a cart that rolls down a slope from rest (a made-up motion). The graph bends upward, because the cart goes faster and faster. At \qty{2.0}{s} the cart is at \qty{2.0}{m}, and at \qty{5.0}{s} it is at \qty{12.5}{m}.

::: figure fig:vel-chord {fig=s14-02-chord width=0.9}
The position-time graph of a cart that rolls down a slope from rest (a made-up motion). The chord joins the points of the graph at \qty{2.0}{s} and \qty{5.0}{s}. The shaded triangle shows its run $\Delta t$ and its rise $\Delta x$.
:::

The slope of the chord is
$$ \bar v = \frac{\qty{12.5}{m} - \qty{2.0}{m}}{\qty{5.0}{s} - \qty{2.0}{s}} = \frac{\qty{10.5}{m}}{\qty{3.0}{s}} = \qty{3.5}{m/s}. $$
A chord over a later interval of \qty{3.0}{s} is steeper, and one over an earlier interval is less steep. On a curved graph the average velocity depends on the interval. On a straight graph, as in @fig:vel-table-graph, every chord lies on the graph itself, so the average velocity is the same for every interval.

## Metres per second and kilometres per hour

Road signs and speedometers use km/h, and one metre per second is \qty{3.6}{km/h}, because $\qty{1}{m/s} = \qty{3600}{m} / \qty{1}{h} = \qty{3.6}{km/h}$, as in @sec:msr-units. To change m/s to km/h, multiply by 3.6; to change km/h to m/s, divide by 3.6.

## Bolt's 10 m splits

The splits of Bolt in the final in Berlin in 2009 give his position at each 10 m mark [@graubner2011]. @fig:vel-bolt-average shows his position-time graph and the average velocity of each 10 m, the slope of each chord. The times have an uncertainty of \qty{0.02}{s}, as in @sec:msr-graphs.

::: example ex:vel-bolt-average (Bolt's average velocity)
Bolt reached the finish \qty{9.58}{s} after the gun, and the 60 m and 80 m marks at \qty{6.29}{s} and \qty{7.92}{s}. Find his average velocity from 0 to 100 m and from 60 m to 80 m, in m/s and in km/h.

Take the positive direction toward the finish. From the gun to the finish,
$$ \bar v = \frac{\qty{100}{m}}{\qty{9.58}{s}} = \qty{10.44}{m/s} = 10.44 \times 3.6\ \mathrm{km/h} = \qty{37.6}{km/h}. $$
From 60 m to 80 m, the displacement is \qty{20}{m} and the time is $\qty{7.92}{s} - \qty{6.29}{s} = \qty{1.63}{s}$, so
$$ \bar v = \frac{\qty{20}{m}}{\qty{1.63}{s}} = \qty{12.27}{m/s} = \qty{44.2}{km/h}. $$

Check: Bolt ran in one direction and did not turn back, so these are also his average speeds. The average over the whole race is smaller than the average from 60 m to 80 m, because he started from rest. If you start the clock at his push from the blocks, \qty{0.146}{s} after the gun, the average from 0 to 100 m is $\qty{100}{m} / \qty{9.434}{s} = \qty{10.60}{m/s}$.
:::

::: figure fig:vel-bolt-average {fig=s14-02-bolt-average width=1}
Bolt's run in the 100 m final in Berlin in 2009, from the 10 m splits of Graubner and Nixdorf (2011). (a) The position against the time from the gun. The first point is the push from the blocks, and the segments are the chords of each 10 m. (b) The average velocity of each 10 m, the slope of its chord, as a bar over those 10 m.
:::

The first 10 m took \qty{1.73}{s} from the push, an average of \qty{5.77}{m/s}. From 50 m to 90 m each 10 m took between \qty{0.81}{s} and \qty{0.82}{s}, about \qty{12.2}{m/s}. The bar from 60 m to 70 m is the highest, at \qty{12.35}{m/s}, but was Bolt fastest there? An error of \qty{0.02}{s} in each of its two split times can change \qty{0.81}{s} by up to \qty{0.04}{s}, and the average by about \qty{0.6}{m/s}. So the splits cannot show in which of these 10 m Bolt was fastest.

::: check chk:vel-average
1. A cyclist rides along a straight road from $x = \qty{200}{m}$ to $x = \qty{1100}{m}$ in \qty{3.0}{min}. Find the average velocity in m/s and in km/h.
2. Under which condition are the average speed and the size of the average velocity equal?
3. On a position-time graph, which line has the average velocity over an interval as its slope?
:::
