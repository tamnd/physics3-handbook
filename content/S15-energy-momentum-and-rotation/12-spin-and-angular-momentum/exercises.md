---
title: Problems
---

Give each answer with its unit and the number of significant figures that the data allow. An angular momentum belongs to a body and an axis, so name the axis each time. Use angles of turn in radians and rates in rad/s, and take a counterclockwise turn as positive. You may leave out friction at an axle and the drag of the air unless the problem gives them.

## Angular momentum and torque

::: exercise exr:amo-car-post (A car passes a post) {level=1 kind=computation}
A car of \qty{1200}{kg} drives at a steady \qty{15}{m/s} along a straight road. A lamp post stands beside the road, \qty{8.0}{m} from the line of the car. Seen from above, the car passes the post counterclockwise. Take a vertical axis through the post. (a) Find the momentum of the car, and its angular momentum about the axis, with its sign. (b) Later the car is \qty{60}{m} past the point nearest the post. Find its distance from the post, and its angular momentum about the axis then. (c) A second car of the same mass drives at the same speed straight at the post. Give its angular momentum about the axis.
:::

::: exercise exr:amo-grinder (A grinding wheel) {level=2 kind=computation}
The wheel of a grinder is a solid disc of \qty{2.0}{kg} with a radius of \qty{0.10}{m}. Its motor brings it from rest to \qty{300}{rad/s} with a steady net torque of \qty{0.60}{N m}. (a) Find the moment of inertia of the wheel about its axle, and its angular momentum at full speed. (b) Find the time that the motor takes to bring the wheel to full speed. Check the time with the second law for turning. (c) The motor is then switched off. The friction in the axle gives a steady torque of \qty{0.050}{N m} against the turn. Find the time that the wheel takes to stop.
:::

## Conservation and energy

::: exercise exr:amo-merry-go-round (A child walks in on a merry-go-round) {level=2 kind=context}
A merry-go-round is close to a solid disc of \qty{150}{kg} with a radius of \qty{1.6}{m}. It turns freely on a vertical axle at \qty{1.2}{rad/s}, counterclockwise seen from above. A child of \qty{30}{kg} stands at its rim, and then walks in to \qty{0.40}{m} from the axle. Treat the child as a small body. (a) Find the moment of inertia of the merry-go-round and the child about the axle, before and after the walk. (b) Find the angular velocity after the walk, and state the condition you use. (c) Find the rotational kinetic energy before and after the walk. Say where the extra energy comes from. (d) The child walks back out to the rim. Find the new angular velocity and the work that the child does on the way out.
:::

::: exercise exr:amo-clay-ring (A ring of clay drops on a turntable) {level=2 kind=computation}
A turntable has a moment of inertia of \qty{0.060}{kg m^2} about its axle. It turns at \qty{4.0}{rad/s} on a smooth axle, with no motor. A thin ring of soft clay, \qty{1.0}{kg} with a radius of \qty{0.20}{m}, drops onto it with its centre on the axle. The ring slips for a moment and then turns with the turntable. (a) Find the moment of inertia of the ring about the axle. (b) Find the angular velocity of the turntable and the ring together. (c) Find the rotational kinetic energy before and after the drop, and the share of the energy that is lost, as a percentage. (d) Say why the angular momentum stays the same while the kinetic energy falls. Say where the lost energy goes.
:::

## The spinning Earth

::: exercise exr:amo-one-second (A day one second longer) {level=1 kind=context}
Records of eclipses show that the day grows longer by \qty{1.8}{ms} per century on average. (a) At this rate, find the time in which the day grows \qty{1}{s} longer. (b) The tides by themselves would lengthen the day by \qty{2.3}{ms} per century. Find the time for \qty{1}{s} at that rate. (c) In 1972 the day was \qty{3.1}{ms} longer than \qty{86400}{s}. Each day, the Earth then finished its turn \qty{3.1}{ms} later than an atomic clock. Find how far the turn of the Earth fell behind the clock in one year of 365 days. Clocks add a leap second to keep up with the turn of the Earth. Say how often one was needed then.
:::

::: exercise exr:amo-powers (The Earth and a car wheel) {level=2 kind=estimation}
This problem asks for estimates, not exact values. The spin angular momentum of the Earth is \qty{5.85e33}{kg m^2/s}. (a) Write this number as a power of ten, to the nearest power. (b) Treat a car wheel with its tyre as a solid disc of \qty{20}{kg} with a radius of \qty{0.30}{m}. Estimate its angular momentum about its axle when the car moves at \qty{25}{m/s}. (c) Estimate how many such wheels have the angular momentum of the Earth, as a power of ten. (d) The tides by themselves would make the day longer by \qty{2.3}{ms} per century. The angular velocity of the Earth then falls by the same share as the day grows. Estimate the angular momentum that the Earth loses in one century, and the torque of the tides on it.
:::

::: exercise exr:amo-lod-years (Seven years of the record) {level=2 kind=data}
@fig:amo-exr-lod-years shows the yearly means of the excess length of the day from the IERS record [@iers-eop20c04]. The table gives the means for every tenth year.

| Year | 1965 | 1975 | 1985 | 1995 | 2005 | 2015 | 2025 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Excess length (ms) | 2.20 | 2.69 | 1.45 | 2.31 | 0.44 | 1.26 | -0.07 |

(a) Find the change of the excess length from 1965 to 2025, and its mean rate in ms per century. (b) Find the growth that the eclipse rate of \qty{1.8}{ms} per century gives over the same 60 years. (c) Find the ten years of the table with the largest fall, and the mean rate in that time in ms per century. Compare it with the rate from the eclipses. (d) Over those ten years, the moment of inertia of the solid Earth hardly changed. Say what gave the solid Earth more angular momentum.
:::

::: figure fig:amo-exr-lod-years {fig=s15-12-exr-lod-years width=0.8}
The yearly means of the excess length of the day, the length of the day minus \qty{86400}{s}, from 1962 to 2025, for @exr:amo-lod-years [@iers-eop20c04]. Each grey dot is the mean of the 12 monthly means of one year. Look at the larger dots: they are the seven years of the table.
:::

::: exercise exr:amo-mars-areas (Mars at its nearest and furthest points) {level=3 kind=derivation}
Kepler found his second law from the places of Mars. Mars is nearest the Sun at about \qty{2.07e11}{m}, where it moves at \qty{26.5}{km/s}, and furthest at about \qty{2.49e11}{m}, @fig:amo-exr-mars-areas [@williams2025mars]. (a) Find the speed of Mars at its furthest point. (b) In one day, the line from the Sun sweeps out a thin triangle. Its height is the distance from the Sun, and its base is the distance that Mars moves in that day. Find the area of this triangle at each point, and show that the two areas are equal. (c) The angle that the line turns through in one day is the base divided by the distance. Find this angle at each point, and the ratio of the two angles. (d) Use @eq:amo-kepler to show that this ratio equals $(r_2/r_1)^2$.
:::

::: figure fig:amo-exr-mars-areas {fig=s15-12-exr-mars-areas width=0.5}
The orbit of Mars about the Sun to scale, for @exr:amo-mars-areas. It is almost a circle, but the Sun is not at its centre. The two thin triangles are swept in the same time, here 40 days so that they show. Look at their shapes: the near one is short and wide, the far one long and narrow, and their areas are equal.
:::

## The lab

::: exercise exr:amo-lab-tilt (A phone that does not lie flat) {level=1 kind=computation}
A phone on a lap lies at a tilt of \qty{15}{°}, so it reads only $\omega\cos 15°$ of the angular velocity of the chair. (a) Find the reading when the chair turns at \qty{2.0}{rad/s}. (b) In a run at this tilt, the phone reads \qty{1.45}{rad/s} immediately before a pull and \qty{2.10}{rad/s} immediately after it, and find the true rates. (c) Find the ratio of the readings and the ratio of the true rates. Say why the tilt does not change the ratio, as long as it stays the same.
:::

::: exercise exr:amo-lab-friction (Readings taken too late) {level=2 kind=computation}
A person and a chair with bottles have $I = \qty{4.0}{kg m^2}$ with the arms out and \qty{2.6}{kg m^2} with the arms in. The chair turns at \qty{1.60}{rad/s} immediately before a pull that takes \qty{0.50}{s}. Friction gives a steady torque of \qty{0.12}{N m} against the turn. (a) Find $L$ at the start of the pull, and the rate with the arms in if there were no friction. Find the ratio of the two rates. (b) A student reads the rate \qty{2.0}{s} before the pull starts and \qty{2.0}{s} after it ends. Find $L$ at each reading and the two readings. (c) Find the ratio of these readings, and by how many per cent friction lowers it. (d) Do the same for readings \qty{0.1}{s} before and after the pull.
:::

::: exercise exr:amo-lab-second (A second person on the chair) {level=2 kind=data}
The readings below are simulated: a computer made them for a second person on the chair. The bottles of \qty{0.52}{kg} each move from \qty{0.65}{m} to \qty{0.20}{m}, and the arm motion is the same in all six runs.

| Run | Bottles | $\omega_\text{out}$ (rad/s) | $\omega_\text{in}$ (rad/s) |
| --- | --- | --- | --- |
| 1 | yes | 1.60 | 2.45 |
| 2 | yes | 1.51 | 2.36 |
| 3 | yes | 1.44 | 2.38 |
| 4 | no | 1.57 | 2.17 |
| 5 | no | 1.49 | 2.07 |
| 6 | no | 1.41 | 2.13 |

(a) Find $B_\text{out}$ and $B_\text{in}$ for the two bottles. (b) Find the ratio $\omega_\text{in}/\omega_\text{out}$ of each run, and the mean ratios $k_\text{b}$ and $k_0$. (c) Use @eq:amo-chair-i to find $I$ of the person and chair with the arms in. (d) The difference of the mean ratios is good to about 0.05. Find how well $I$ is known. (e) Find $I$ by the method that leaves out the arms, and say why it is far too small.
:::

::: exercise exr:amo-lab-one-bottle (One bottle or two) {level=3 kind=derivation}
In the lab, $k_0 I + B_\text{out} = k_\text{b}(I + B_\text{in})$. (a) Show that $k_\text{b} - k_0 = (B_\text{out} - k_0 B_\text{in})/(I + B_\text{in})$. (b) Take the model of @sec:amo-chair-lab, with $I = \qty{3.0}{kg m^2}$ and $k_0 = 1.40$. Two bottles give $B_\text{out} = \qty{0.51}{kg m^2}$ and $B_\text{in} = \qty{0.042}{kg m^2}$. Find $k_\text{b} - k_0$ for two bottles and for one; the column of the chair keeps the axis in place. (c) The difference is good to about 0.05. Find the share of $I$ that this gives in each case. (d) Find the mass of each of two bottles that makes $k_\text{b} - k_0 = 0.50$, so that $I$ is good to about a tenth. Start at \qty{1.5}{rad/s}, and say why such bottles are a poor choice.
:::

## Misconceptions

::: exercise exr:amo-mis-skaters (Two skaters on straight lines) {level=2 kind=context}
Two skaters of \qty{60}{kg} each glide at \qty{2.0}{m/s} in opposite directions, on two straight parallel lines \qty{1.5}{m} apart. Treat each skater as a small body, and take a vertical axis through the point midway between the lines. (a) Find their total momentum. (b) Find the angular momentum of each skater about the axis, and their total. (c) As they pass, they join hands and turn about the axis, each \qty{0.75}{m} from it. Find their angular velocity, and check that $I\omega$ gives the same $L$. (d) They pull in to \qty{0.50}{m} from the axis. Find the new angular velocity, and the rotational kinetic energy before and after the pull.
:::

::: exercise exr:amo-mis-wheel (A wheel on a stand) {level=2 kind=context}
A bicycle wheel on a stand has $I = \qty{0.10}{kg m^2}$ about its axle. Spun to \qty{12}{rad/s} and let go, it slows steadily and stops after \qty{90}{s}. (a) Find its angular momentum at the start and the torque of the friction. (b) Find the angular momentum and the angular velocity \qty{30}{s} after the let-go. (c) Find the torque of a small motor that keeps the wheel at a steady \qty{12}{rad/s}, and the net torque on the wheel. (d) Say what the torque of the motor does, and what torque the wheel would need with no friction at all.
:::
