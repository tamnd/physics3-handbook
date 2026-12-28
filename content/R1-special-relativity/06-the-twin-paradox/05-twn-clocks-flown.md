---
title: "Clocks that travel: Hafele and Keating, the muons of the ring, GPS"
---

No twin has flown to a star. Clocks have travelled and come back, though, and others have been compared without coming back. This section takes three cases: atomic clocks flown round the Earth in 1971, muons that circle a storage ring, and the clocks of the satellites of GPS. In each, the proper time of a world line decides what a clock reads.

## Clocks round the Earth

A clock on an airliner moves at about \qty{250}{m/s}. By @eq:pst-gamma-small it runs slow by $\beta^2/2 = 3.5 \times 10^{-13}$, about \qty{30}{ns} a day. An atomic clock of caesium keeps time to a few nanoseconds a day, so the effect can be measured. Two facts make the sum less simple than in @sec:twn-twins.

First, the ground is not an inertial frame, since the Earth turns. Use instead the frame of the centre of the Earth, with axes that do not turn with the Earth. The centre moves round the Sun, but over a few days and near the Earth this frame serves as an inertial frame. In it the clock on the ground moves too.

Second, gravity changes the rate of a clock. A clock at the height $h$ above another runs fast by $gh/c^2$. Chapter 12 finds this from the equivalence principle; here we take it as given. At \qty{10}{km}, $gh/c^2 = 1.1 \times 10^{-12}$, three times the effect of the speed.

::: derivation der:twn-flight (The time gained by a clock flown round the Earth)
Let a plane fly along the equator at the height $h$ and the speed $v$ over the ground, with $v > 0$ to the east. The ground at the equator moves east at $u = R\Omega$ in the frame of the centre, with the radius $R$ of the Earth and the rate $\Omega$ at which it turns. The plane moves at $u + v$, and we neglect the small extra speed $h\Omega$ that the height gives.

For speeds far below $c$, a clock at the speed $w$ runs at the rate $\sqrt{1 - w^2/c^2} \approx 1 - w^2/2c^2$. The clock on the ground runs at $1 - u^2/2c^2$, and the clock on the plane at $1 - (u + v)^2/2c^2$. The difference of the rates is

$$
-\frac{(u + v)^2 - u^2}{2c^2} = -\frac{2uv + v^2}{2c^2} .
$$

Gravity adds $gh/c^2$ to the rate of the clock on the plane. A flight that lasts $\tau_0$ on the ground leaves the flown clock ahead by

$$
\Delta\tau = \left[\frac{gh}{c^2} - \frac{2uv + v^2}{2c^2}\right]\tau_0 .
$$ {#eq:twn-flight}

To this precision it does not matter which clock measures $\tau_0$. Hafele and Keating wrote the same equation, with $u = R\Omega$ [@hafele1972a].
:::

The sign of $v$ matters. To the east, the plane adds its speed to the speed of the ground, so the flown clock runs slower than the clock on the ground. To the west it takes speed away, and the flown clock runs faster. In the frame of the centre the clock on the ground is the traveller, and the westward plane is closer to rest.

::: example ex:twn-equator (A flight round the equator)
*Problem.* A plane flies round the equator at \qty{250}{m/s} over the ground and at a height of \qty{10}{km}. Take $R = \qty{6378}{km}$, $\Omega = \qty{7.292e-5}{rad/s}$ and $g = \qty{9.8}{m/s^2}$. Find the time gained by the flown clock on the trip east and on the trip west.

*Solution.* The ground moves at $u = R\Omega = 6.378 \times 10^6 \times 7.292 \times 10^{-5} = \qty{465.1}{m/s}$. One lap takes $\tau_0 = 2\pi R/v = \qty{1.6030e5}{s}$, or 44.5 hours. With $2c^2 = \qty{1.79751e17}{m^2/s^2}$, the term of the speed to the east is

$$
\frac{2uv + v^2}{2c^2} = \frac{232\,550 + 62\,500}{1.79751 \times 10^{17}} = 1.6414 \times 10^{-12} .
$$

Over the lap it gives $1.6414 \times 10^{-12} \times 1.6030 \times 10^5 = \qty{2.6312e-7}{s}$, a loss of \qty{263.1}{ns}. To the west $v = \qty{-250}{m/s}$, and the term is $(-232\,550 + 62\,500)/(1.79751 \times 10^{17}) = -9.460 \times 10^{-13}$. That is a gain of \qty{151.6}{ns} over the lap. Gravity gives

$$
\frac{gh}{c^2}\,\tau_0 = \frac{9.8 \times 10^4}{8.98755 \times 10^{16}} \times 1.6030 \times 10^5 = \qty{1.748e-7}{s} ,
$$

a gain of \qty{174.8}{ns} in both directions. The trip east ends at $-263.1 + 174.8 = \qty{-88.3}{ns}$, and the trip west at $151.6 + 174.8 = \qty{326.4}{ns}$.

*Check.* The two trips differ by $4uv\,\tau_0/2c^2$, which is $2 \times 232\,550/(1.79751 \times 10^{17}) \times 1.6030 \times 10^5 = \qty{4.148e-7}{s}$, the gap between $-263.1$ and $151.6$ ns.
:::

## The flights of 1971

In October 1971 Joseph Hafele and Richard Keating took four caesium clocks round the world on airliners, first to the east and then to the west [@hafele1972a; @hafele1972b]. Before and after each trip they compared the clocks with the clocks of the US Naval Observatory in Washington. The trip east began on 4 October and took 65.4 hours, 41.2 of them in the air. The trip west began on 13 October and took 80.3 hours, 48.6 of them in the air. The planes did not fly along the equator, nor at one height and speed. So the prediction took the logged route of each flight and added up @eq:twn-flight over it, with $R\Omega\cos\lambda$ for the speed of the ground at the latitude $\lambda$.

| Time gained, ns | East | West |
| --- | --- | --- |
| Predicted, gravity | $144 \pm 14$ | $179 \pm 18$ |
| Predicted, speed | $-184 \pm 18$ | $96 \pm 10$ |
| Predicted, sum | $-40 \pm 23$ | $275 \pm 21$ |
| Observed, mean of four clocks | $-59 \pm 10$ | $273 \pm 7$ |

The predictions are from the first paper and the observed values from the second. The errors of the observed values are the spread of the four clocks. A negative value means that the flown clocks read less than the clocks at the Naval Observatory. @fig:twn-flights shows each clock against the predictions.

::: figure fig:twn-flights {fig=r1-06-flights width=0.75}
The flights of 1971, in nanoseconds gained by the flown clocks. For each trip the small dots are the four clocks, and the bar marked "observed" is their mean with its spread. The bar marked "predicted" is the sum of the predicted effects of gravity and of speed, with its error. The dashed line is the effect of gravity only. The trip east lies below it and the trip west above it, by the effect of speed.
:::

If only gravity acted, both clocks would gain, by 144 and 179 ns. The clocks flown east lost 59 ns. So the speed took about 200 ns from them, as @eq:twn-flight predicts. The clocks flown west gained 273 ns, about 100 ns more than gravity gives. Both results agree with the predictions within their errors. The authors called them an "unambiguous empirical resolution of the famous clock paradox with macroscopic clocks" [@hafele1972b]. In the frame of the centre the clock at the Naval Observatory moved east at about \qty{360}{m/s}. The clocks flown west moved slower than it and came back older, as the inertial twin does.

## The muons of the ring as twins

The storage ring of @sec:tdl-storage-ring makes a cleaner pair of twins [@bailey1977]. A muon at rest in the laboratory, at a point of the ring, is the twin at home. A muon in the ring passes it once a lap. The ring is \qty{44}{m} round, and the muons move at nearly $c$, so a lap takes \qty{146.9}{ns} in the laboratory. With $\gamma = 29.33$ a muon in the ring ages $146.9/29.33 = \qty{5.008}{ns}$ in each lap.

Each lap is a meeting. At every meeting the muon of the ring is younger, and it falls behind by the same \qty{141.9}{ns} in each lap. In 440 laps the muon at rest ages \qty{64.6}{\micro s}, and the muon in the ring about \qty{2.2}{\micro s}. The muons in the ring move on a circle, with an acceleration of about $10^{18}\,g$. Their mean life is still $\gamma$ times that at rest, to 2 parts in a thousand. The rate of a clock depends on its speed and not on its acceleration, as the clock hypothesis says. A world line that bends all the time ages less only because of its speed along the way.

## The clocks of GPS

The clocks of the satellites of GPS do not come back to the ground, but they are compared with the clocks on the ground through their signals all the time. In the frame of the centre of the Earth both kinds of clock move, and each runs at the rate set by its speed and its height.

::: example ex:twn-gps (The daily loss of a GPS clock by its speed)
*Problem.* A satellite of GPS circles the Earth at $a = \qty{26562}{km}$ from its centre. One orbit takes \qty{43082}{s}, half the time in which the Earth turns once. (a) Find its speed in the frame of the centre. (b) How much does its clock lose in a day of \qty{86400}{s} by its speed, against a clock at rest in that frame? (c) With gravity included, the clocks of the satellites gain $4.4647 \times 10^{-10}$ of each second against the clocks on the ground [@ashby2003]. Their clocks are made to tick at a frequency set lower before launch, so that they keep the time of the ground in orbit. What frequency replaces the \qty{10.23}{MHz} of the system?

*Solution.* (a) In one orbit the satellite covers $2\pi a = 2\pi \times 2.6562 \times 10^7 = \qty{1.6689e8}{m}$. Its speed is $1.6689 \times 10^8/43\,082 = \qty{3874}{m/s}$.

(b) The clock runs slow by

$$
\frac{v^2}{2c^2} = \frac{3874^2}{1.79751 \times 10^{17}} = 8.349 \times 10^{-11} .
$$

In a day it loses $8.349 \times 10^{-11} \times 86\,400 = \qty{7.214e-6}{s}$, or \qty{7.2}{\micro s}. The clocks on the ground also move in this frame, at up to \qty{465}{m/s} at the equator. That changes the loss by at most $465^2/(1.79751 \times 10^{17}) \times 86\,400 = \qty{1.0e-7}{s}$, or \qty{0.1}{\micro s}.

(c) The net gain of $4.4647 \times 10^{-10}$ is $4.4647 \times 10^{-10} \times 86\,400 = \qty{3.8575e-5}{s}$, or \qty{38.6}{\micro s} a day. The frequency is lowered by $4.4647 \times 10^{-10} \times 10.23 \times 10^6 = \qty{4.567e-3}{Hz}$, to \qty{10229999.99543}{Hz}, which is \qty{10.22999999543}{MHz}.

*Check.* The gain from gravity is the net gain plus the loss from speed, $38.6 + 7.2 = \qty{45.8}{\micro s}$ a day. Chapter 12 finds it from the heights of the orbit and of the ground.
:::

A satellite clock that ran at \qty{10.23}{MHz} in orbit would run fast by \qty{38.6}{\micro s} a day. Light covers \qty{11.6}{km} in that time, so positions would drift by kilometres a day. The clocks of GPS are twins that never meet again, yet the system keeps their difference in proper time to a few nanoseconds.

::: check chk:twn-clocks-flown
1. Why do Hafele and Keating use the frame of the centre of the Earth, and not the frame of the ground?
2. In @ex:twn-equator, which clock is closest to rest in the frame of the centre: the clock on the ground, the clock flown east or the clock flown west?
3. Without the effect of speed, would the clocks flown east in 1971 have gained or lost time?
4. A muon in the ring ages \qty{5.008}{ns} in a lap. Why does its acceleration of $10^{18}\,g$ not change this?
:::
