---
title: When air matters
---

@sec:ffa-galileo states that all bodies fall with the same acceleration when there is no air, but a room is full of air. Drop a coin and a feather together, and the coin reaches the floor long before the feather. Is the cause the air, or the mass of the body? This section shows that it is the air. It ends on the Moon, where there is no air, and finds $g$ of the Moon from a film.

## The push of the air

A body that moves through the air pushes the air out of its way, and the air pushes back on the body. This push of the air is the drag, and it acts against the motion, so on a falling body it points up. The drag grows with the speed, and it grows with the area of the body that faces the motion. Chapter 11 measures it.

A coin is small and heavy for its size. When it falls for a metre or two, the drag on it stays small, and it falls with almost the acceleration $g$. A feather is light and has a large area, so the drag on it soon becomes as large as its weight. Then it stops speeding up and drifts down at a slow, steady speed. @fig:ffa-feather-coin (a) shows the two falls in air.

To remove the air, put the coin and the feather in a long glass tube and pump the air out. Turn the tube upside down, and the coin and the feather now fall together, side by side, as @fig:ffa-feather-coin (b) shows. The weights of the two bodies did not change when the air went out; only the drag went away.

::: figure fig:ffa-feather-coin {fig=s14-04-feather-coin width=1}
A coin and a feather released together from rest, shown at equal times. (a) In air, the coin falls with almost the acceleration $g$, and the feather drifts down slowly. (b) In a glass tube with the air pumped out, the two fall side by side.
:::

You can see the same effect with a sheet of paper, as in @fig:ffa-paper. Drop a book and a flat sheet of paper from the same height: the book lands first, and the paper slides and flutters. Now crumple the same sheet into a tight ball and drop it with the book, and the two land almost together. The mass of the paper is the same in both drops, but the crumpled sheet shows a much smaller area to the air. Last, put the flat sheet on top of the book and drop them. The book pushes the air out of the way of the paper, and the paper stays on the book all the way down.

::: figure fig:ffa-paper {fig=s14-04-paper width=1}
Three drops of a sheet of paper with a book, each shown at the instant when the book lands. (a) A flat sheet is still high in the air. (b) The same sheet crumpled into a ball is almost on the floor beside the book. (c) A flat sheet on top of the book lands with it.
:::

## When can you leave out the air?

The drag is small while a body moves much more slowly than the steady speed that the drag allows it, its terminal speed (Chapter 11). For a small, dense body over a short fall this is true. A glass marble \qty{16}{mm} across has a terminal speed of about \qty{30}{m/s} in air. Over a fall of \qty{1.5}{m} it reaches only \qty{5.4}{m/s}, and the air makes the fall about 0.3 percent longer than with no air. This is less than the scatter of a hand timer, and less than the scatter of the lab in @sec:ffa-sound-lab.

So this book leaves out the air for a stone, a ball, a coin or a phone that falls a few metres. It does not leave it out for a feather, a sheet of paper, a balloon, a falling leaf or a skydiver. In this chapter, free fall means the fall of a body when the air has no effect that you can measure.

## The hammer and the feather on the Moon

The Moon has no air. On 2 August 1971, near the end of the last moonwalk of Apollo 15, the commander David Scott stood in front of the television camera. He held a geological hammer in his right hand and a falcon feather in his left [@jones1996]. He said that the Moon was a good place to confirm a discovery of Galileo about falling bodies. He released the two together, and they hit the ground at the same time. "How about that!", said Scott, and he added that the result agreed with the findings of "Mr. Galileo".

The hammer had a mass of \qty{1.32}{kg} [@jones1996]. A gyrfalcon feather that matches the one Scott used has a mass of \qty{1.19}{g} [@jones1996], so the hammer was about 1100 times heavier than the feather. In air the feather would drift down for many seconds, but on the Moon the two fell side by side, as @fig:ffa-apollo-drop shows.

::: figure fig:ffa-apollo-drop {fig=s14-04-apollo-drop width=1}
The hammer and the feather dropped together on the Moon by David Scott of Apollo 15 in 1971 [@jones1996]. They are shown at five times of the fall of \qty{1.20}{s}. These are frames 0, 9, 18, 27 and 36 of the film, at 30 frames per second. The release height is 2.9 hammer lengths, each \qty{0.39}{m}. The drawing shows the places that a constant acceleration gives, not places read from the film.
:::

The film of the drop also gives the acceleration. The Apollo Lunar Surface Journal reports that the hammer took 36 frames of the film to fall, at 30 frames per second. It started 2.9 hammer lengths above the ground [@jones1996], and the hammer is \qty{0.39}{m} long. The worked example uses these values, with the uncertainties that a reader of a film must allow. These are one frame at each end of the count, and a tenth of a hammer length in the height.

::: example ex:ffa-moon-g (The acceleration of free fall on the Moon)
The hammer of Apollo 15 falls from rest for 36 frames of a film that takes 30 frames per second. It starts 2.9 hammer lengths above the ground, and the hammer is \qty{0.39}{m} long. Find the acceleration of free fall on the Moon, $g_\mathrm{M}$, with its uncertainty.

Inputs. The time of the fall is 36 frames divided by 30 frames per second, $t = \qty{1.20}{s}$. The height of the fall is $h = 2.9 \times \qty{0.39}{m} = \qty{1.131}{m}$.

Take the axis $y$ up, with the origin on the ground, so $a_y = -g_\mathrm{M}$. The hammer starts from rest at $y = h$, and @eq:acc-x gives $\Delta y = -\frac{1}{2} g_\mathrm{M} t^2$. It lands at $y = 0$, so $\Delta y = -h$, and
$$ h = \frac{1}{2} g_\mathrm{M} t^2, \qquad g_\mathrm{M} = \frac{2h}{t^2}. $$

Estimate: $2 \times \qty{1.1}{m} / \qty{1.44}{s^2} \approx \qty{1.5}{m/s^2}$.

Result: $g_\mathrm{M} = 2 \times \qty{1.131}{m} / (\qty{1.20}{s})^2 = \qty{1.571}{m/s^2}$, or \qty{1.57}{m/s^2} to three figures.

Uncertainty. The count is 36 frames, give or take one frame at each end, so it lies between 34 and 38 frames: $t$ lies between \qty{1.133}{s} and \qty{1.267}{s}. The height lies between 2.8 and 3.0 hammer lengths, \qty{1.092}{m} and \qty{1.170}{m}. The largest $g_\mathrm{M}$ comes from the largest height and the shortest time: $2 \times \qty{1.170}{m} / (\qty{1.133}{s})^2 = \qty{1.82}{m/s^2}$. The smallest comes from the smallest height and the longest time: $2 \times \qty{1.092}{m} / (\qty{1.267}{s})^2 = \qty{1.36}{m/s^2}$. Half the difference is \qty{0.23}{m/s^2}, so
$$ g_\mathrm{M} = \qty{1.57}{m/s^2} \pm \qty{0.23}{m/s^2}. $$

Units: $\mathrm{m} / \mathrm{s}^2$ is the unit of an acceleration.

Check: NASA gives \qty{1.62}{m/s^2} for the acceleration of free fall at the surface of the Moon [@williams2024]. This value lies inside the interval from \qty{1.36}{m/s^2} to \qty{1.82}{m/s^2}. The uncertainty is about 15 percent, and most of it comes from the count of frames.
:::

@fig:ffa-moon-fit shows the result as a graph of the height fallen against the time. The curve $\frac{1}{2} g_\mathrm{M} t^2$ through the measured point is a parabola, as in @sec:ffa-g (math3:S15, Chapters 9 and 10). The curve for the NASA value passes through the error box of the point. The curve for the Earth is much steeper: a body falls the same height in a much shorter time.

::: figure fig:ffa-moon-fit {fig=s14-04-moon-fit width=1}
The height fallen from rest against the time. The filled point is the hammer of Apollo 15, \qty{1.13}{m} in \qty{1.20}{s}, with its uncertainties [@jones1996]. The solid curve through it has $g_\mathrm{M} = \qty{1.57}{m/s^2}$, and the dashed curve has the NASA value \qty{1.62}{m/s^2} [@williams2024]. The steep curve is a fall on the Earth. The open point is the height of \qty{1.6}{m} of an early NASA report.
:::

The graph also tests the data. An early NASA report gave the height of the drop as about \qty{1.6}{m}, and the Journal calls this value an error [@jones1996]. With \qty{1.20}{s}, a height of \qty{1.6}{m} gives $g_\mathrm{M} = 2 \times \qty{1.6}{m} / (\qty{1.20}{s})^2 = \qty{2.2}{m/s^2}$. Even with 38 frames it gives \qty{1.99}{m/s^2}, far from the accepted value. The open point in @fig:ffa-moon-fit lies far from the dashed curve, so the height of \qty{1.6}{m} and the time of \qty{1.20}{s} cannot both be right.

## The same drop on the Earth and on the Moon

How much longer does the same drop take on the Moon? $g$ on the Earth is \const{g}, about six times $g_\mathrm{M}$. For a drop from rest through a height $h$, the time is $t = \sqrt{2h/g}$ (@sec:ffa-g, math3:S15, Chapter 2). The same drop of \qty{1.13}{m} takes $t = \sqrt{2 \times \qty{1.131}{m} / \const{g}} = \qty{0.480}{s}$ on the Earth, and $\sqrt{2 \times \qty{1.131}{m} / \qty{1.62}{m/s^2}} = \qty{1.18}{s}$ on the Moon. @fig:ffa-moon-earth shows the two drops side by side. In the moving version you set the height and watch the two drops.

::: figure fig:ffa-moon-earth {fig=s14-04-moon-earth width=1 interactive=ffa-moon-earth}
The same drop of \qty{1.13}{m} from rest on the Earth and on the Moon, with the place of the body each \qty{0.1}{s}. On the Earth the body lands after \qty{0.480}{s}, and on the Moon after \qty{1.18}{s}. The acceleration on the Moon is about one sixth of $g$, and the time is about 2.5 times longer.
:::

The ratio of the times is the square root of the ratio of the accelerations: $\sqrt{\const{g} / \qty{1.62}{m/s^2}} = 2.46$. The time does not grow six times, because the time goes as the square root of $1/g$. Astronauts on the Moon saw a dropped tool fall slowly. It still fell with a constant acceleration, though, the same for the hammer and the feather.

::: check chk:ffa-air
1. A coin and a sheet of paper fall in air. Name the force that makes the paper fall more slowly, and say how crumpling the paper changes it.
2. In a tube with no air, a coin and a feather fall together. Did the weight of the feather change when the air was pumped out?
3. A stone falls \qty{2.0}{m} from rest on the Moon, where $g_\mathrm{M} = \qty{1.62}{m/s^2}$. How long does the fall take?
:::
