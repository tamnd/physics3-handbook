---
title: What the ether should do
---

If light is a wave in the ether, a laboratory on the moving Earth sits in an ether wind. How strong is that wind, and what would it do to light in the laboratory? This section computes the answer with nothing but the addition of velocities. The answer is a time so small that only the interference of light can find it.

## The Earth in the ether

The Earth goes round the Sun on a nearly round orbit of radius $r = \const{au}$, once in a year of $T = \qty{3.156e7}{s}$. Its speed in the orbit is $v = 2\pi r/T = \qty{29.8}{km/s}$.

Suppose the ether is at rest relative to the Sun. Then the Earth moves through it at \qty{29.8}{km/s}. In the frame of a laboratory on the Earth the ether streams past at that speed: an **ether wind**. Even if the ether moved in some other way, the velocity of the Earth through it would change by twice \qty{29.8}{km/s} in half a year. In that time the Earth goes to the far side of its orbit. So at some time of year the wind must be at least that strong. The turning of the Earth adds less than \qty{0.5}{km/s}, at the equator.

The size of the effect on light depends on the speed of the wind in units of the speed of light. We call that ratio

$$
\beta = \frac{v}{c} .
$$ {#eq:gal-beta}

For the Earth in its orbit, $\beta = (\qty{29.8}{km/s})/c = 0.994 \times 10^{-4}$, which we round to $10^{-4}$. A wind of one part in ten thousand of the speed of light: small, but not hopeless, if the test is done well.

## Two boats on a river

A race on a river shows how a wind changes a round trip. Two boats each move at \qty{2}{m/s} relative to the water, and the river flows at \qty{1}{m/s} (@fig:gal-river). One boat goes \qty{100}{m} upstream and back. The other goes \qty{100}{m} across the river to the far bank and back. Which wins?

::: figure fig:gal-river {fig=r1-01-river width=1 interactive=gal-river}
Two boats on a river that flows to the right at \qty{1}{m/s}. Each boat moves at \qty{2}{m/s} relative to the water. (a) The boat along the river goes \qty{100}{m} upstream at \qty{1}{m/s} over the bank and back at \qty{3}{m/s}: \qty{133.3}{s}. (b) The boat across heads a little upstream, so that it crosses straight at \qty{1.73}{m/s} each way: \qty{115.5}{s}. In still water both would take \qty{100}{s}. In the moving figure, set the speed of the river and watch the two times.
:::

The boat along the river moves at $2 - 1 = \qty{1}{m/s}$ over the bank upstream, and at $2 + 1 = \qty{3}{m/s}$ downstream. It takes $100/1 + 100/3 = \qty{133.3}{s}$.

The boat across must head a little upstream, or the river carries it down. Relative to the water it moves at \qty{2}{m/s}. That velocity is the sum of the velocity of the river, \qty{1}{m/s} downstream, and its velocity over the bank, straight across. These three make a right triangle, so the speed straight across is $\sqrt{2^2 - 1^2} = \qty{1.73}{m/s}$, the same on the way back. It takes $200/1.73 = \qty{115.5}{s}$.

The boat across wins. In still water both would take \qty{100}{s}, and the current slows both, but the boat along the river more. Suppose a person on the bank knows only the speed of the boats in still water. By timing the two trips, she can find the speed of the river.

## Two arms in an ether wind

Now let light make the two trips. A lamp sends light to a mirror at the distance $L$ along the ether wind and back. It also sends light to a mirror at the same distance across the wind and back. In the frame of the laboratory, light moves at $c$ relative to the ether, which streams past at $v$.

::: derivation der:gal-arms (The round trips of light along and across an ether wind)
*Along the wind.* Against the wind, light moves at $c - v$ over the laboratory, and with it at $c + v$, by @eq:gal-velocity. The round trip takes

$$
t_\parallel = \frac{L}{c - v} + \frac{L}{c + v} = \frac{2Lc}{c^2 - v^2} .
$$

Divide the top and bottom by $c^2$ and use $\beta = v/c$:

$$
t_\parallel = \frac{2L/c}{1 - \beta^2} .
$$ {#eq:gal-t-parallel}

*Across the wind.* As with the boat, the light that returns to the lamp must aim a little into the wind. Its velocity relative to the ether, of size $c$, is the sum of the velocity of the wind and its velocity across the laboratory. The speed across is $\sqrt{c^2 - v^2}$ each way, and the round trip takes

$$
t_\perp = \frac{2L}{\sqrt{c^2 - v^2}} = \frac{2L/c}{\sqrt{1 - \beta^2}} .
$$ {#eq:gal-t-perp}
:::

Both times exceed the time $2L/c$ that light would take with no wind, and the trip along the wind takes longest, as for the boats. @fig:gal-arms draws the two paths in the frame of the ether, where the apparatus moves and the light moves at $c$ in every direction. Michelson and Morley drew them in the same way in 1887.

::: figure fig:gal-arms {fig=r1-01-arms width=1 interactive=gal-ether-arms}
The two arms of the apparatus in the frame of the ether. There the apparatus moves to the right at $v$ and light moves at $c$. The speed is drawn at $v = 0.3c$ to make the effect visible. (a) Along the motion, the far mirror runs away from the light on the way out. The near end runs toward it on the way back. (b) Across the motion, the light runs on a slant to meet the mirror and on a slant back. The round trip along takes $t_\parallel = (2L/c)/(1 - \beta^2)$, the one across $t_\perp = (2L/c)/\sqrt{1 - \beta^2}$. In the moving figure, seen from the laboratory, set the speed of the ether wind from 0 to $0.6c$ and turn the apparatus. The two times and their difference follow, in units of $2L/c$.
:::

## Why a round trip gives only the square

The two times differ from $2L/c$ by factors that depend on $\beta^2$, not on $\beta$. That is no accident. On the way out against the wind the light loses time in proportion to $\beta$. On the way back it gains time in proportion to $\beta$. The two first-order terms cancel, and what is left is of second order. The echo of @ex:gal-sound-wind showed the same thing.

For a small $\beta$ the binomial series of math3:N1, $1/(1 - x) \approx 1 + x$ and $1/\sqrt{1 - x} \approx 1 + x/2$, gives with $x = \beta^2$

$$
t_\parallel \approx \frac{2L}{c} \left( 1 + \beta^2 \right), \qquad t_\perp \approx \frac{2L}{c} \left( 1 + \frac{\beta^2}{2} \right) .
$$ {#eq:gal-times-small}

So the difference between the two trips is

$$
t_\parallel - t_\perp \approx \frac{L}{c} \beta^2 .
$$ {#eq:gal-difference}

@fig:gal-beta-squared plots the exact difference against $\beta$. At the speed of the Earth, $\beta^2 = 10^{-8}$. A one-way trip would show a change of $10^{-4}$, ten thousand times more. But a one-way trip needs two clocks, one at each end, set together to well below the time of the trip. Nobody in the nineteenth century could do that, and Chapter 2 shows that it is not even clear what "set together" means. A round trip needs only one clock, at the lamp, and it pays for that with the square.

::: figure fig:gal-beta-squared {fig=r1-01-beta-squared width=0.8}
The difference of the two round trips, in units of $2L/c$, against $\beta$, on logarithmic scales. The solid line is the exact $1/(1 - \beta^2) - 1/\sqrt{1 - \beta^2}$; it follows $\beta^2/2$, a line of slope 2. The dashed line of slope 1 is $\beta/2$, the change that a one-way trip over $L$ would show in the same units. At the speed of the Earth, $\beta = 10^{-4}$, the round trip gives $5 \times 10^{-9}$, ten thousand times less than the $5 \times 10^{-5}$ of the one-way trip.
:::

## The size of the effect

How small is a difference of one part in $10^8$? An example with the numbers of the experiment of 1887 shows it.

::: example ex:gal-ether-size (The arms of Michelson and Morley)
*Problem.* Michelson and Morley folded each arm with mirrors to $L = \qty{11}{m}$. Take $\beta = 10^{-4}$. Find the time of a round trip with no wind, and the difference of @eq:gal-difference. Compare the difference with the period of light of wavelength \qty{550}{nm}.

*Solution.* With no wind, the round trip takes

$$
\frac{2L}{c} = \frac{\qty{22}{m}}{c} = \qty{73.4}{ns} .
$$

The difference is half of $\beta^2$ times this:

$$
t_\parallel - t_\perp \approx \qty{73.4}{ns} \times \frac{10^{-8}}{2} = \qty{3.67e-16}{s} .
$$

The period of the light is its wavelength divided by its speed, $\qty{550e-9}{m} / c = \qty{1.83e-15}{s}$. So the difference is 0.20 of a period.

*Check.* No clock could time \qty{0.37}{fs} in 1887, and few can today. But two beams of light that meet after the two trips compare their delays for free. A delay of a fifth of a period moves their pattern of interference by a fifth of a fringe. Turn the apparatus by $90^\circ$, and the two arms change places, so the pattern should move by twice as much, 0.40 fringe.
:::

The light itself is the clock. Two beams leave the lamp in step and return a fifth of a period apart. They make a pattern of bright and dark bands, the fringes, that shifts by a fifth of a band. E3, Chapter 7, explains how a Michelson interferometer splits one beam into two, sends them along the two arms and brings them back together. R1 uses the result and does not describe the instrument again. A shift of 0.40 fringe as the apparatus turns is easy to see. Michelson and Morley built the apparatus to see it in 1887, and The rest of this chapter tells what they found.

::: check chk:gal-ether-wind
1. A boat moves at \qty{5}{m/s} relative to the water in a river that flows at \qty{3}{m/s}. Find the round-trip times over \qty{200}{m} along and across the river.
2. Find $t_\parallel$ and $t_\perp$ for $L = \qty{1.0}{m}$ and $\beta = 0.6$, a speed that only the moving figure allows.
3. From @eq:gal-times-small, find the difference of the two times for $\beta = 0.01$, and compare it with the exact value.
4. Michelson's first apparatus of 1881 had arms of about \qty{1.2}{m}. What shift of the fringes did a turn of $90^\circ$ promise there, for light of \qty{550}{nm}?
:::
