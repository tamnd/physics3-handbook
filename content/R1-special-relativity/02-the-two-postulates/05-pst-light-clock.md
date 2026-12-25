---
title: The light clock
---

The lag of @sec:pst-simultaneity rested on an assumption: a clock in the coach keeps its rate while it moves. Does it? The light clock of @sec:pst-clocks can answer, because the second postulate fixes how its light moves in every frame. Its answer is a factor that appears in every chapter after this one.

## A clock of two mirrors

Two mirrors face each other a distance $L$ apart, and a pulse of light bounces between them. A counter adds one at each return to the lower mirror. In the frame of the clock, one round trip takes

$$
T_0 = \frac{2L}{c} .
$$ {#eq:pst-tick-rest}

This is the tick of the clock at rest. With $L = \qty{0.15}{m}$ the tick is $0.30/c = \qty{1.0}{ns}$, as in @sec:pst-clocks.

Now put the clock in the coach, with one mirror above the other. The light then runs at right angles to the motion. The passenger sees nothing new. In her frame the clock is at rest, the light goes straight up and straight down, and each tick still takes $T_0$. This follows from the first postulate. A light clock that ticked at another rate in a smooth coach would tell the passenger her speed.

## The tick seen from the platform

For the person on the platform the mirrors move sideways while the light is between them. The light leaves the lower mirror and meets the upper mirror after the clock has moved forward. Then it comes down and meets the lower mirror further along again. Its path is two slanted sides of a triangle, as in @fig:pst-light-clock.

::: figure fig:pst-light-clock {fig=r1-02-light-clock width=1 interactive=pst-light-clock}
A light clock with mirrors \qty{0.15}{m} apart, in two frames. (a) In its own frame the light goes up and down, and one tick takes $T_0 = \qty{1.0}{ns}$. (b) On the platform the clock moves to the right at $0.6c$. In one tick it moves \qty{0.225}{m}. The light runs along two slanted sides, each \qty{0.1875}{m} long, and the tick takes $T = \qty{1.25}{ns}$. In the moving figure, set the speed of the clock.
:::

Two facts fix the length of the path. First, the light moves at $c$ along each slanted side, by the second postulate. A ball thrown in the coach would gain the speed of the coach, but light does not. Second, the distance $L$ between the mirrors is the same on the platform as in the coach. Lengths at right angles to the motion cannot change, for a reason given after the box below.

::: derivation der:pst-tick (The tick of a moving light clock)
Let $T$ be one tick as the clocks of the platform measure it. During half a tick the light runs along one slanted side, a distance $cT/2$. In the same time the clock moves forward by $vT/2$. The height of the triangle is $L$. By Pythagoras,

$$
\left(\frac{cT}{2}\right)^2 = L^2 + \left(\frac{vT}{2}\right)^2 .
$$

So $(c^2 - v^2)\,T^2 = 4L^2$, and with @eq:pst-tick-rest

$$
T = \frac{2L}{c\sqrt{1 - v^2/c^2}} = \frac{T_0}{\sqrt{1 - v^2/c^2}} .
$$ {#eq:pst-tick-moving}
:::

Why can $L$ not change? Hold two equal rods upright, one on the platform and one in the coach, and give each a paint brush at its top. As the coach passes, each brush marks the other rod. Suppose that moving rods got shorter. On the platform, the brush of the coach rod would then pass below the top of the platform rod and leave a mark on it. By the first postulate the passenger may say the same of the platform rod, which moves for her. For her the platform rod is the shorter one, so her brush passes above it and leaves no mark. Every frame must agree on whether a mark is there, so moving rods are not shorter. The same argument rules out longer rods. It fails along the motion, and Chapter 3 shows what happens there.

::: example ex:pst-light-clock (A light clock in the fast coach)
*Problem.* The light clock of @fig:pst-light-clock has $L = \qty{0.15}{m}$ and rides in the coach of @sec:pst-simultaneity at $v = 0.6c$. How long does one tick take for the clocks of the platform?

*Solution.* At rest, $T_0 = 0.30/c = \qty{1.0007}{ns}$. At $v/c = 0.6$, $\sqrt{1 - 0.36} = 0.8$, so @eq:pst-tick-moving gives

$$
T = \frac{\qty{1.0007}{ns}}{0.8} = \qty{1.2509}{ns} .
$$

The moving clock takes \qty{1.25}{ns} for a tick that takes \qty{1.00}{ns} at rest.

*Check.* In half a tick, \qty{0.6254}{ns}, the clock moves $0.6c \times \qty{0.6254}{ns} = \qty{0.1125}{m}$. The slanted side is then $\sqrt{0.15^2 + 0.1125^2} = \qty{0.1875}{m}$. Light covers that in $0.1875/c = \qty{0.6254}{ns}$, which is half a tick, as it must be. The triangle has sides in the ratio $3 : 4 : 5$.
:::

## The Lorentz factor

The factor in @eq:pst-tick-moving depends only on the speed. It will appear in time dilation, in length contraction, in the Lorentz transformation, and in energy and momentum. So it gets a name and a letter. The **Lorentz factor** of a speed $v$ is

$$
\gamma = \frac{1}{\sqrt{1 - v^2/c^2}} = \frac{1}{\sqrt{1 - \beta^2}} , \qquad \beta = \frac{v}{c} .
$$ {#eq:pst-gamma}

With it, @eq:pst-tick-moving reads $T = \gamma\,T_0$. The factor is 1 at rest and larger than 1 at every other speed. At $\beta = 0.6$ it is $1/0.8 = 1.25$, and at $\beta = 0.8$ it is $1/0.6 = 1.67$. As $v$ comes near $c$, the root goes to zero and $\gamma$ grows without limit (@fig:pst-gamma). At $v = c$ the formula has no value. Chapter 8 shows that no body with mass reaches that speed.

The light clock is an odd clock, so does the result hold only for light clocks? Put a quartz watch beside the light clock in the coach. In the coach the two keep the same rate, as they would at home. If the watch ran at another rate on the platform, the two clocks would drift apart there. Then the passenger could compare them and learn her speed, against the first postulate. So every clock in the coach runs slow by the factor $\gamma$ for the platform: watches, atoms, hearts. That is a statement about time, not about clocks. Chapter 3 names it time dilation and tests it on muons.

## From a car to the LHC

At the speeds of daily life $\gamma$ is close to 1, and its excess is easier to read. The series $(1 - x)^{-1/2} = 1 + \tfrac{1}{2}x + \cdots$ for small $x$ (math3:N1) gives

$$
\gamma - 1 \approx \frac{\beta^2}{2} \qquad (\beta \ll 1) .
$$ {#eq:pst-gamma-small}

| Body | Speed | $\beta$ | $\gamma$ |
| --- | --- | --- | --- |
| A car | \qty{30}{m/s} | $1.0 \times 10^{-7}$ | $1 + 5.0 \times 10^{-15}$ |
| A jet airliner | \qty{250}{m/s} | $8.3 \times 10^{-7}$ | $1 + 3.5 \times 10^{-13}$ |
| A GPS satellite | \qty{3.87}{km/s} | $1.29 \times 10^{-5}$ | $1 + 8.3 \times 10^{-11}$ |
| A muon of a cosmic ray | | $0.998$ | $15.8$ |
| A proton of the LHC | | $1 - 9.5 \times 10^{-9}$ | $7250$ |

::: example ex:pst-gamma-values (The Lorentz factor from an airliner to the LHC)
*Problem.* Find $\gamma$ for a jet airliner at $v = \qty{250}{m/s}$, a GPS satellite at $v = \qty{3.87}{km/s}$ and a muon at $\beta = 0.998$. A proton of the LHC falls short of $c$ by 9.5 parts in a billion. Find its $\gamma$ too.

*Solution.* For the airliner, $\beta = 250/(2.998 \times 10^8) = 8.34 \times 10^{-7}$. Then @eq:pst-gamma-small gives $\gamma - 1 = 3.5 \times 10^{-13}$. For the satellite, $\beta = 3870/(2.998 \times 10^8) = 1.29 \times 10^{-5}$, and $\gamma - 1 = 8.3 \times 10^{-11}$. The muon is too fast for the series, so use @eq:pst-gamma:

$$
\gamma = \frac{1}{\sqrt{1 - 0.998^2}} = \frac{1}{\sqrt{0.003996}} = 15.8 .
$$

For the proton, write $1 - \beta^2 = (1 - \beta)(1 + \beta) \approx 2(1 - \beta) = 1.9 \times 10^{-8}$. So $\gamma = 1/\sqrt{1.9 \times 10^{-8}} = 7250$.

*Check.* For the airliner, $\beta^2 = 7.0 \times 10^{-13}$. A calculator that keeps ten digits gives $1 - \beta^2 = 1$ and $\gamma = 1$, since the excess sits at the thirteenth digit. The series is the practical route there. For the proton, the energy of \qty{6.8}{TeV} divided by the rest energy of \qty{0.938}{GeV} is also about 7250, as Chapter 8 explains.
:::

::: figure fig:pst-gamma {fig=r1-02-gamma width=1}
The Lorentz factor. (a) $\gamma$ against $\beta$ from 0 to 0.995. The dots mark $\beta = 0.6$, $0.8$, $0.9$ and $0.99$, with $\gamma = 1.25$, $1.67$, $2.29$ and $7.09$. The dashed line is $\beta = 1$. (b) $\gamma - 1$ against $\beta$ on logarithmic scales, with the car, the airliner, the GPS satellite and the muon of the table. The black dashed line, drawn on top of the curve, is $\beta^2/2$. Below $\beta = 0.1$ it is within one percent of the curve, and near $\beta = 1$ the curve leaves it.
:::

The tiny values matter. A GPS satellite clock loses $8.3 \times 10^{-11}$ of each second against the ground. In a day of \qty{86400}{s} that adds up to \qty{7.2}{\micro s}. Light covers \qty{2.2}{km} in that time, and positions from GPS would drift by kilometres a day. Gravity makes the satellite clock gain more than this, and the net gain is \qty{38}{\micro s} a day [@ashby2003]. Chapter 12 explains the gain from gravity. The system corrects both effects.

::: check chk:pst-light-clock
1. A light clock has mirrors \qty{0.30}{m} apart. Find its tick at rest, and its tick on the platform when it moves at $0.6c$.
2. Find $\gamma$ at $\beta = 0.28$.
3. The International Space Station moves at \qty{7.7}{km/s}. Find $\gamma - 1$, and the time that its clocks lose against the ground in a day of \qty{86400}{s}, from the speed only.
4. Does the passenger find that the light clock in her coach runs slow?
:::
