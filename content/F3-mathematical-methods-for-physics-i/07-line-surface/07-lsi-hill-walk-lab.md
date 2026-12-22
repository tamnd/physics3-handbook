---
title: "Lab: two routes up a hill"
---

A hill has one height, whichever way you climb it. This is easy to say, and here you test it with the barometer of a phone. You go up once by the steps and once by a long path, and you add up the rises between the stops on each climb. Near the ground the force of gravity on you is the same all over the hill, so equal rises mean equal work of gravity. This is what @sec:lsi-conservative says, and @fig:lsi-opening shows it for a model hill. @fig:lsi-lab-setup shows the plan.

::: figure fig:lsi-lab-setup {fig=f3-07-lab-setup width=1}
The plan of the lab. (a) A hill in a park seen from above, with the foot A and the top B, about \qty{24}{m} higher. The steps (ink) go nearly straight up, \qty{62}{m} long, with the marks S1, S2 and S3 every \qty{15.5}{m}. The path (accent) winds round the hill, \qty{360}{m} long, with the marks P1 to P4 every \qty{72}{m}. (b) The stops in the order of time: up by the steps, down, up by the path and down, with three stops at A.
:::

::: lab lab:lsi-two-routes (Two routes up a hill) {kind=home kit=phone}
*Goal.* Find the height of the top of a hill above its foot from two climbs by different routes, with the barometer of a phone. Then compare the work of gravity on you along the two routes.

*Kit.* A phone with a barometer and the app phyphox [@staacks2018], which has the experiment "Pressure". A small hill or a high bank with steps and a longer path between the same foot and top, with a rise of 10 to \qty{30}{m}. A map app or a measuring wheel for the lengths of the routes, a thermometer and a watch.

*Steps.*

1. Choose the foot A and the top B at places that you can find again to \qty{0.5}{m}. On each route, choose three or four marks between A and B, and measure the length of the route from A to each mark.
2. Start a record in phyphox at A. Hold the phone still at the height of your chest for \qty{30}{s}, and note the time.
3. Climb the steps. Stop for \qty{30}{s} at each mark and at B, with the phone held in the same way, and note the time of each stop.
4. Go down the steps to A, and take a second reading of \qty{30}{s} there.
5. Climb the path, with a stop of \qty{30}{s} at each mark and at B. Go down the path to A and take a last reading there. Stop the record, and note the temperature of the air.
6. For each stop, take the mean of the pressure over the middle \qty{20}{s}.

The wind on the phone and the change of the weather move the reading by about \qty{1}{Pa}, which is a height of about \qty{9}{cm}. At each stop, keep the phone out of the wind with your body. With the three readings at A you measure the change of the weather, and in the analysis you take it away.

::: safety
Walk, do not run, and keep one hand free on the steps. Stop before you read the screen. Keep off the steps when they are wet, and go with a friend if the place is quiet.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed for a hill \qty{24.0}{m} high, air with the density \qty{1.147}{kg/m^3}, a change of the weather of \qty{0.30}{Pa} per minute, and a random error of \qty{0.8}{Pa} for each mean. Make your own climbs and use your own numbers.

The table gives the mean pressure $p$ at each stop, the length $s$ of the route from A to the stop, the pressure without the drift, and the height $h$ above A from @eq:lsi-lab-height below.

| Stop | Route | Time (min) | $s$ (m) | $p$ (Pa) | $p$ without the drift (Pa) | $h$ (m) |
| --- | --- | --- | --- | --- | --- | --- |
| A | | 0 | 0 | 100900.3 | 100900.3 | 0.00 |
| S1 | steps | 1 | 15.5 | 100833.5 | 100833.2 | 5.97 |
| S2 | steps | 2 | 31.0 | 100765.9 | 100765.3 | 12.00 |
| S3 | steps | 3 | 46.5 | 100697.4 | 100696.5 | 18.12 |
| B | steps | 4 | 62.0 | 100632.0 | 100630.8 | 23.96 |
| A | | 6 | 0 | 100902.2 | 100900.4 | $-0.01$ |
| P1 | path | 8 | 72 | 100845.7 | 100843.3 | 5.07 |
| P2 | path | 10 | 144 | 100796.6 | 100793.6 | 9.49 |
| P3 | path | 12 | 216 | 100810.5 | 100806.8 | 8.31 |
| P4 | path | 14 | 288 | 100724.5 | 100720.2 | 16.01 |
| B | path | 16 | 360 | 100634.9 | 100630.0 | 24.03 |
| A | | 22 | 0 | 100907.0 | 100900.3 | 0.00 |

*The drift.* At the end, A reads \qty{6.7}{Pa} more than at the start, after \qty{22}{min}. We take the drift as steady, \qty{0.305}{Pa} per minute, and take away $0.305\,t$ pascals from each reading, with $t$ in minutes. The middle reading at A then agrees with the first to \qty{0.1}{Pa}, so a steady drift fits.

*The heights.* The gas law at \qty{30}{°C}, \qty{100.9}{kPa} and a humidity of 70 percent gives the density of the air $\rho = \qty{1.147}{kg/m^3}$. Over \qty{24}{m} it changes by 0.3 percent, and we take it as constant. By @eq:grd-pressure-force the pressure falls upward by $\rho g$ per metre, so the height above A is
$$ h = -\frac{p - p_A}{\rho g} , $$ {#eq:lsi-lab-height}
with $p_A = \qty{100900.3}{Pa}$, the first reading at A, and $\rho g = \qty{11.25}{Pa/m}$ for $g = \const{g}$.

*The top by two routes.* The steps give the top B at \qty{23.96}{m} above A, and the path gives \qty{24.03}{m}. Each height has an uncertainty of \qty{0.10}{m}, from the errors of \qty{0.8}{Pa} of the readings at B and at A. The difference, \qty{0.07(11)}{m}, is less than one standard uncertainty. Within the noise, the height of B does not depend on the route (@fig:lsi-lab-results).

::: figure fig:lsi-lab-results {fig=f3-07-lab-results width=1}
Simulated readings of @lab:lsi-two-routes. (a) The pressure against the time, as read. The three readings at A (open dots) lie on the line of the drift (dashed), and the two readings at B lie about \qty{270}{Pa} below that line. (b) The work of gravity on a walker of \qty{60}{kg}, $-mgh$, at each stop against the length walked from A. The steps (ink) and the path (accent) end at the same work, \qty{-14.1}{kJ}, within the error bars of \qty{0.06}{kJ}.
:::

*The work of gravity.* For a walker of \qty{60}{kg}, @eq:lsi-track-work gives $W = -mg\,h_B$. The steps give $W = \qty{-14.10}{kJ}$ and the path gives $W = \qty{-14.14}{kJ}$, each with an uncertainty of \qty{0.06}{kJ}. The density of the air is known to about 0.5 percent, from \qty{1.5}{K} in the temperature. This error changes both works by the same factor, so it does not enter the comparison.

*The lengths.* The path is \qty{360}{m} long, almost six times the \qty{62}{m} of the steps. The rise per metre walked is 0.39 on the steps and 0.067 on the path. The part of the force of gravity along the route is $mg$ times this rise per metre, about \qty{230}{N} on the steps and \qty{39}{N} on the path. A large force over a short route and a small force over a long route give the same work.

*The total climb.* The path goes down by \qty{1.2}{m} between P2 and P3. The rises between the stops on the path add up to \qty{25.2}{m}, and the falls add up to \qty{1.2}{m}. The work of gravity uses only their difference, the net rise of \qty{24.0}{m}, as in @ex:lsi-track-work.

*What the lab shows.* The gravity near the ground is a field with the potential energy $mgh$, as @sec:lsi-conservative says. The two routes differ by a factor of six in length, and their works of gravity agree to 0.3 percent, within the noise. The lab does not measure the force: it takes $mg$ as constant and tests the sum of the rises. Your body spends more energy than this on the long path, because each step loses some in the muscles, and that part does depend on the route. @exr:lsi-lab-heights asks you to do the analysis, @exr:lsi-lab-noise asks how small a difference the lab can see, and @exr:lsi-lab-drag adds the drag of the air.
