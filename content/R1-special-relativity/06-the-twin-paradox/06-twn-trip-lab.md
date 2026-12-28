---
title: "Lab: the proper time of a walk"
---

Every trip that starts and ends at home is a small twin paradox. You leave the twin at home, a clock that stays at the door, and come back to it. In this lab a phone logs a walk round a loop, and you work out how far your own clock falls behind the clock at home, or runs ahead of it. No clock that you own can see the difference. The lab measures the walk, and the lag is calculated from it.

::: lab lab:twn-trip (The proper time of a walk) {kind=home kit=phone}
*Kit.* A phone with the free app phyphox and its experiment "Location (GPS)". A loop of 2 to \qty{3}{km} that starts and ends at your door, with a hill or a few flights of stairs on the way if you can find them. A computer with Python or a spreadsheet. A second phone with a pressure sensor is useful but not needed.

*Steps.*

1. Stand at your door with the sky in view. Open "Location (GPS)" in phyphox, and wait until the accuracy it shows is about \qty{5}{m} or stops improving.
2. If you have the second phone, start its experiment "Pressure" now. Near the ground the pressure falls by about \qty{1}{hPa} for each \qty{8.5}{m} of height.
3. Start the recording, walk the loop at your usual pace, rest for two minutes at the highest point, and stop the recording at the door.
4. Export the data as a CSV file. Each row holds the time $t$ in seconds, the latitude and the longitude, the height $h$, the speed $v$ and the accuracy.
5. For each row $i$, take $\Delta t_i = t_{i+1} - t_i$. Add up the part of the speed, $\sum v_i^2\,\Delta t_i/2c^2$, and the part of the height, $\sum g\,(h_i - h_0)\,\Delta t_i/c^2$, with $h_0$ the height at the door. Your clock falls behind the clock at home by the first and runs ahead by the second.
6. Find how large an error in the mean height would change the part of the height by its own size. Compare it with the accuracy of the heights in your log, and with the heights from the pressure if you have them.

::: safety
Walk on footpaths and pavements, and cross roads only where you would without a phone. Look where you go, not at the phone; it records in a pocket.
:::
:::

## What is measured and what is calculated

The phone measures times, places, heights and speeds. Everything else is calculated, in two steps. The rate of your clock follows from @eq:twn-flight. With the frame of the ground in place of the frame of the centre of the Earth, the rate falls behind by $v^2/2c^2$ and runs ahead by $gh/c^2$. The turning of the Earth acts on you and on the clock at home alike, and over a short loop it adds less than a femtosecond. The lag is then the sum of the rate over the log.

@fig:twn-lab shows a simulated log of a loop of \qty{2.3}{km} in 30 minutes, with a hill of \qty{24}{m}.

::: figure fig:twn-lab {fig=r1-06-lab width=1}
Simulated readings, not a measurement. The log of a walk round a loop, one dot every ten seconds. (a) The speed in metres per second against the time in minutes. The walker goes \qty{8}{min} on the flat at \qty{1.45}{m/s}, climbs for \qty{6}{min} at \qty{1.10}{m/s}, rests \qty{2}{min} at the top, goes down for \qty{5}{min} at \qty{1.30}{m/s} and walks home on the flat at \qty{1.50}{m/s}. (b) The height above the door in metres, which scatters by a few metres about the line of the hill.
:::

::: example ex:twn-lab (The lag of the walk)
*Problem.* Read the log of @fig:twn-lab in five pieces, with the mean speed of each piece and its mean height above the door.

| Piece | Time, s | Speed, m/s | Mean height, m |
| --- | --- | --- | --- |
| Out on the flat | 0 to 480 | 1.45 | 0 |
| Up the hill | 480 to 840 | 1.10 | 12 |
| At the top | 840 to 960 | 0 | 24 |
| Down the hill | 960 to 1260 | 1.30 | 12 |
| Home on the flat | 1260 to 1800 | 1.50 | 0 |

Find the lag from the speed, the gain from the height, and the reading of the walker's clock against the clock at home at the end.

*Solution.* For the speed, $\sum v^2\,\Delta t = 1.45^2 \times 480 + 1.10^2 \times 360 + 1.30^2 \times 300 + 1.50^2 \times 540$. That is $1009.2 + 435.6 + 507.0 + 1215.0 = \qty{3166.8}{m^2/s}$. Divided by $2c^2$,

$$
\frac{3166.8}{1.79751 \times 10^{17}} = \qty{1.762e-14}{s} ,
$$

a lag of \qty{17.6}{fs}. For the height, $\sum h\,\Delta t = 12 \times 360 + 24 \times 120 + 12 \times 300 = \qty{10800}{m.s}$. With $g = \qty{9.81}{m/s^2}$,

$$
\frac{9.81 \times 10\,800}{8.98755 \times 10^{16}} = \qty{1.1788e-12}{s} ,
$$

a gain of \qty{1178.8}{fs}. At the door the walker's clock is ahead by $1178.8 - 17.6 = \qty{1161.2}{fs}$, about \qty{1.16}{ps}.

*Check.* The mean height over the 30 minutes is $10\,800/1800 = \qty{6}{m}$. A clock that stayed \qty{6}{m} up for \qty{1800}{s} gains $9.81 \times 6 \times 1800/(8.98755 \times 10^{16}) = \qty{1.179e-12}{s}$, the same.
:::

The hill wins by a factor of 67. At the speeds of walking, $v^2/2c^2$ is about $10^{-17}$, while every metre of height gives $1.1 \times 10^{-16}$. The heights from the satellites scatter by several metres, and an error of \qty{6}{m} in the mean height would double the result or cancel it. So the part of the height is only as good as the heights, and the pressure gives them better.

No clock you own can check the result. The phone stamps its readings to a millisecond, $10^9$ times coarser than \qty{1}{ps}. Even a caesium clock, which keeps time to a few nanoseconds a day, wanders by a tenth of a nanosecond or more in half an hour. Optical clocks can. In 2010 a pair of them in a laboratory showed the slowing of a clock moved at less than \qty{10}{m/s}, and the speeding up of a clock raised by less than \qty{1}{m} [@chou2010]. So the lab measures the walk, and calculates the proper time from it. The calculation is the one that the clocks of 1971 tested.

::: check chk:twn-trip-lab
1. In @ex:twn-lab, which piece of the walk adds most to the lag from the speed?
2. Why does the rest at the top add nothing to the lag from the speed, yet gain more each second from the height than any other piece?
3. A walker lives on the top of a hill and walks a loop down into the valley and back. Does the walker's clock come home ahead of the clock at home or behind it?
:::
