---
title: "Lab: the action of a thrown ball"
---

Hamilton's principle makes a claim that a phone can test. Film a thrown ball, and compute the action of the path it took and of paths bent away from it. If the principle holds, the filmed path sits at the bottom of the action, and bends of either sign raise it by the same amount. The ball must fly freely, so the test needs a clear view of the whole flight. @fig:act-lab-setup shows the set-up.

::: figure fig:act-lab-setup {fig=m3-03-lab-setup width=1}
The set-up, not to scale. (a) As the phone sees it: a ball tossed along a plain wall, from one person to another. A metre stick on the wall gives the scale, close behind the plane of the throw. (b) From above: the phone films from about \qty{4}{m} in front, square to the wall.
:::

## What the model leaves out

The action of @sec:act-action has $\mathcal{L} = K - U$ for a ball in uniform gravity, with no air. A tennis ball feels the drag of the air. At \qty{5}{m/s} it is about a twentieth of its weight, so the filmed path is not exactly a parabola. The lab still uses $\mathcal{L}$ without drag, and asks how far the bottom of the action moves.

It moves little. The bends of the lab are $\varepsilon\sin(\pi t/T)$, the same on both halves of the flight. The vertical part of the drag points down while the ball rises and up while it falls. Its effects on the symmetric bend nearly cancel, and the bottom moves by less than a millimetre.

::: lab lab:act-thrown-ball (The action of a thrown ball) {kind=home kit=extras}
*Goal.* Film a thrown ball, compute the action of its path and of paths bent away from it, and find the bend of lowest action.

*Kit.* A tennis ball and a kitchen scale that reads to \qty{1}{g}. A metre stick and tape. A phone that films slow motion at 240 frames a second, and a stand for it. A computer with Tracker, the free video analysis program, and a spreadsheet. A friend.

*Steps.*

1. Weigh the ball.
2. Tape the metre stick level to a plain wall, about \qty{1}{m} above the floor.
3. Stand with your friend about \qty{2.5}{m} apart, both with your shoulders to the wall, so that the throw passes close in front of the stick. Measure the distance $d$ from the wall to the line between your throwing hands, about \qty{0.35}{m}.
4. Set up the phone square to the wall, about \qty{4}{m} in front of it, so that the whole flight and the stick fill the picture. Measure its distance $D$ from the wall.
5. Toss the ball underarm along the wall, so that it rises about \qty{0.8}{m}, and let your friend catch it. Film ten throws.
6. In Tracker, set the frame rate to 240 by hand, set the scale with the stick, and track the ball in each frame of its free flight. The stick is farther from the phone than the ball, so enter its length as $(D - d)/D$ metres.
7. Pick 193 frames of free flight, \qty{0.800}{s}, and keep every fourth frame: 49 points, a sixtieth of a second apart.
8. In the spreadsheet, compute the action of the tracked path with @eq:act-discrete-action. Then compute it for the paths with the heights $z + \varepsilon\sin(\pi t/T)$, for $\varepsilon$ from \qty{-0.10}{m} to \qty{0.10}{m}.

::: safety
Toss underarm and gently, away from windows, lamps and faces. Keep the phone out of the line of the throw.
:::
:::

## The action of a filmed path

The ball moves across and up, so each step of the sum has two parts of the speed. With $\Delta t = 1/60$ of a second the action is

$$ S_\mathrm{d} = \sum_{k=0}^{N-1}\Delta t\left[\frac{m}{2}\,\frac{(x_{k+1} - x_k)^2 + (z_{k+1} - z_k)^2}{\Delta t^2} - \frac{mg}{2}\,(z_k + z_{k+1})\right] . $$ {#eq:act-lab-action}

A bend changes only the heights, by $\varepsilon\sin(\pi k/N)$ at point $k$, and keeps the two ends.

Why every fourth frame? Each tracked mark scatters by about \qty{1}{mm}. A speed from two marks $\Delta t$ apart carries a scatter of $\sqrt2\,\sigma/\Delta t$, and its square adds a bias to the kinetic term. In each coordinate the bias is about $m\sigma^2N/\Delta t$, which grows as the frames get closer. In the readings below it is \qty{5.8}{mJ.s} with every frame, 8 percent of the action, and \qty{0.6}{mJ.s} with every fourth. The bias is nearly the same for every bend, so it lifts the whole curve and barely moves the bottom.

## The readings

*Simulated readings.* The numbers below are simulated readings, not a measurement. They come from a model of the ball with the drag of the air, and a scatter of \qty{1.0}{mm} in each tracked mark. Make your own run and use your own numbers.

The ball has $m = \qty{58}{g}$, and the tracked flight lasts $T = \qty{0.800}{s}$. It covers \qty{2.33}{m} across and rises \qty{0.80}{m}. The action of the tracked path is $S_0 = \qty{73.1}{mJ.s}$.

| $\varepsilon$ (m) | $S_\mathrm{d} - S_0$ (mJ s) | $\pi^2 m\varepsilon^2/(4T)$ (mJ s) |
| --- | --- | --- |
| -0.10 | 1.775 | 1.789 |
| -0.05 | 0.440 | 0.447 |
| -0.02 | 0.069 | 0.072 |
| 0 | 0 | 0 |
| 0.02 | 0.074 | 0.072 |
| 0.05 | 0.454 | 0.447 |
| 0.10 | 1.802 | 1.789 |

Every bend raises the action, and the rise is nearly the same on both sides (@fig:act-lab-path). It follows the $\pi^2 m\varepsilon^2/(4T)$ of @eq:act-sine-bend to within 1 percent at \qty{0.10}{m}. Fit $S_\mathrm{d} - S_0 = b\varepsilon + c\varepsilon^2$ to the readings. It gives $c = \qty{0.1788}{J.s/m^2}$, and the bottom at $\varepsilon^* = -b/(2c) = \qty{-0.37}{mm}$.

::: figure fig:act-lab-path {fig=m3-03-lab-path width=1}
Simulated readings, not a measurement. (a) The tracked heights of the ball against time, every fourth frame (dots), and the paths bent by $\varepsilon = \pm\qty{0.10}{m}$ (grey). (b) The rise of the action against the bend. The error bars, of one standard deviation from the scatter of the marks, are smaller than the dots. The curve is $\pi^2 m\varepsilon^2/(4T)$. Its bottom sits at the filmed path.
:::

Read the result with care. The curvature $c$ is fixed by $m$ and $T$, whatever the path. The bend is added to the readings, and the kinetic term is a square, so $c$ checks only the arithmetic. The physics is in the slope $b$ at $\varepsilon = 0$. It vanishes only if the filmed path makes the action stationary. The bottom lies \qty{0.4}{mm} from the filmed path, for bends of \qty{100}{mm}.

## The uncertainty

The slope $b$ is a sum over the tracked heights, so the scatter of the marks makes it scatter too. From throw to throw the bottom moves by about \qty{0.9}{mm}, and \qty{-0.37}{mm} lies well inside that. The error bars of @fig:act-lab-path (b) come from the same sum. Drag moves the bottom by \qty{-0.24}{mm} in the model, less than the scatter.

The scale matters more. A scale wrong by 10 percent makes the heights 0.9 of the true ones, as if gravity were $0.9\,g$. The tracked path is then a parabola for the wrong $g$, and the bottom moves by $4T^2(0.1\,g)/\pi^3 = \qty{81}{mm}$ (@exr:act-lab-scale). The stick on the wall is behind the ball, so it looks too short. Entered as a full metre, with $D = \qty{4.0}{m}$ and $d = \qty{0.35}{m}$, it makes every length 1.10 times the true one. The bottom then moves by \qty{78}{mm} the other way. Entered as $(D - d)/D = 0.91$ metres, it leaves only the error of $d$: \qty{2}{cm} in \qty{4}{m} is half a percent, or \qty{4}{mm} at the bottom. The simulated readings have no such error; yours will. The frame rate matters most. Many phones store slow motion as a video that plays at 30 frames a second. Left at 30, every time is eight times too long, the ball seems to fall at $g/64$, and the bottom moves by about \qty{50}{m}.

The mass scales every action by the same factor. A scale off by \qty{1}{g} in \qty{58}{g} changes the numbers of the table by 1.7 percent and leaves the bottom where it is.

::: check chk:act-lab
1. Why does the curvature of $S_\mathrm{d}(\varepsilon)$ not test Hamilton's principle, while the place of its bottom does?
2. Why does the lab use every fourth frame and not all of them?
3. The ball is \qty{1}{g} heavier than you think. What happens to the numbers of the table and to the bottom?
:::
