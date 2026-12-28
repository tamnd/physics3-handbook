---
title: Solutions
---

## Check yourself

::: answer chk:tdl-ready
1. $\gamma = 1/\sqrt{1 - 0.36} = 1/0.8 = 1.25$ at $\beta = 0.6$, and $1/\sqrt{1 - 0.990} = 10.0$ at $\beta = 0.995$.
2. $\gamma = 1/0.6 = 1.67$, so one tick takes \qty{1.67}{ns}.
3. $Lv/c^2 = 1800 \times 0.6/(2.998 \times 10^8) = \qty{3.6}{\micro s}$, by @eq:pst-lag.
4. $1000\,e^{-1} = 368$ after \qty{10}{s}, and $1000\,e^{-3} = 50$ after \qty{30}{s}.
5. $2.998 \times 10^8 \times 2.2 \times 10^{-6} = \qty{660}{m}$.
:::

::: answer chk:tdl-dilation
1. $240/(0.8c) = \qty{1.00}{\micro s}$ by the clocks of the laboratory, and $1.00 \times 0.6 = \qty{0.60}{\micro s}$ by the moving clock.
2. The moving clock. Each clock of the laboratory is present at only one of the two events.
3. \qty{8.0}{\micro s}, by the same argument as in @ex:tdl-train. The direction of the motion does not enter @eq:tdl-dilation.
4. The two readings are side by side at one place and one moment. A photograph of the two clocks shows both, and every frame sees the same photograph.
:::

::: answer chk:tdl-muons
1. $e^{-4.4/2.197} = e^{-2.0} = 0.135$.
2. $\gamma\tau_\mu = 5 \times 2.197 = \qty{11.0}{\micro s}$. With $\beta = \sqrt{1 - 1/25} = 0.980$ the muon goes $0.980 \times 2.998 \times 10^8 \times 11.0 \times 10^{-6} = \qty{3.2}{km}$ on average.
3. At sea level the iron replaced the \qty{1907}{m} of air that the muons had crossed. A muon that would stop in the plastic on the summit also stopped in it at sea level. So the two places counted the same band of muons.
4. $563\,e^{-0.711/1.1} = 563 \times 0.524 = 295$.
:::

::: answer chk:tdl-ring
1. \qty{2.197}{\micro s}, thirty times shorter than the measured \qty{64.4}{\micro s}.
2. $20 \times \qty{26.0}{ns} = \qty{520}{ns}$.
3. The muons in the ring have an acceleration of about $10^{18}\,g$ in their own frame. Yet the life still equals $\gamma\tau_\mu$, the value for the speed. So the acceleration does not change the rate of the clock.
:::

::: answer chk:tdl-contraction
1. $1.00 \times 0.6 = \qty{0.60}{m}$.
2. $100 \times 0.8 = \qty{80}{m}$, and it passes a point in $80/(0.6c) = \qty{0.44}{\micro s}$.
3. Only the edge along the motion contracts, so the volume is $1.0 \times 1.0 \times 0.8 = \qty{0.80}{m^3}$.
4. $\gamma = 1000/105.7 = 9.46$, so the air is $15\,000/9.46 = \qty{1.59}{km}$ thick.
:::

::: answer chk:tdl-pictures
1. The near face lies across the line of sight, and the camera is far away. So all its points are at the same distance from the camera, and light that arrives together has gone the same way. It left at one moment.
2. $\beta L_0 = 0.8 \times 2.0 = \qty{1.6}{m}$, by @eq:tdl-terrell-widths.
3. By @eq:tdl-terrell, $\beta = \sin 30^\circ = 0.5$, so at $0.5c$.
:::

::: answer chk:tdl-lab
1. The noise of a light sensor and most gamma rays hit only one slab. A muon crosses both within a fraction of a microsecond. So a count in both at once is a muon.
2. The air pressure and the rate of muons change slowly with the weather. Runs in turn make such changes fall on both places alike, so they cancel in the ratio.
3. $R = 820/1000 = 0.820$ and $\sigma_R = 0.820\sqrt{1/820 + 1/1000} = 0.039$. The ratio supports 0.818, the prediction without dilation, and misses 0.989 by $(0.989 - 0.820)/0.039 = 4.4$ errors. A result like this means that something else stopped muons, such as floors of concrete above the detector at the foot.
:::

## Exercises

::: answer exr:tdl-predict-check
(a) 31 without dilation and 421 with it. (b) The count with dilation. (c) The muons lose energy in the air, and their $\gamma$ falls below 10 on the way down.
:::

::: solution exr:tdl-predict-check
(a) Without dilation, $563\,e^{-6.4/2.197} = 563 \times 0.054 = 31$. At $0.995c$, $\gamma = 10.0$, so each muon's clock advances $6.4/10.0 = \qty{0.64}{\micro s}$, and $563\,e^{-0.64/2.197} = 421$. (b) The measured $408 \pm 9$ is near 421, and far from 31. (c) The muons slow down in the air. Their $\gamma$ falls from about 10 on the summit to about 7 at sea level. So the average dilation is less than 10, and fewer muons survive.
:::

::: answer exr:tdl-reciprocal
(a) B reads \qty{10.0}{\micro s} and the train clock \qty{6.0}{\micro s}. (b) \qty{3.6}{\micro s}. (c) \qty{6.4}{\micro s}. (d) $3.6 + 6.4 = 10.0$.
:::

::: solution exr:tdl-reciprocal
(a) The trip takes $2400/(0.8 \times 2.998 \times 10^8) = \qty{10.0}{\micro s}$ for the platform. At $0.8c$, $\gamma = 1/0.6$, so the train clock reads $10.0 \times 0.6 = \qty{6.0}{\micro s}$. (b) In the frame of the train the platform clocks run slow by the same factor, so A advances $6.0 \times 0.6 = \qty{3.6}{\micro s}$. (c) By @eq:pst-lag, B is ahead by $2400 \times 0.8/(2.998 \times 10^8) = \qty{6.4}{\micro s}$. (d) In the frame of the train B starts at \qty{6.4}{\micro s} and advances \qty{3.6}{\micro s}. It reads \qty{10.0}{\micro s} at the meeting, as in (a).
:::

::: answer exr:tdl-iss
(a) About \qty{9.6}{ms}. (b) About 97 years.
:::

::: solution exr:tdl-iss
(a) $\beta = 7660/(2.998 \times 10^8) = 2.56 \times 10^{-5}$, so $\beta^2/2 = 3.26 \times 10^{-10}$. In \qty{340}{d}, which is \qty{2.94e7}{s}, the watch falls behind by $3.26 \times 10^{-10} \times 2.94 \times 10^{7} = \qty{9.6}{ms}$. (b) One second needs $1/(3.26 \times 10^{-10}) = \qty{3.1e9}{s}$, about 97 years.
:::

::: answer exr:tdl-pion
(a) \qty{184}{ns}. (b) 0.58. (c) 0.020.
:::

::: solution exr:tdl-pion
(a) At $0.99c$, $\gamma = 1/\sqrt{1 - 0.9801} = 7.09$, so the mean life is $7.09 \times 26.0 = \qty{184}{ns}$. (b) The flight takes $30/(0.99 \times 2.998 \times 10^8) = \qty{101}{ns}$, and @eq:tdl-decay-moving gives $e^{-101/184} = 0.58$. (c) $e^{-101/26.0} = 0.020$.
:::

::: answer exr:tdl-fs-errors
(a) 3378 in all, average $563 \pm 10$. (b) 2039 in all, average $408 \pm 9$. (c) A spread of about 24 against a standard deviation of 22: the runs scatter as counting predicts.
:::

::: solution exr:tdl-fs-errors
(a) $568 + 554 + 582 + 527 + 588 + 559 = 3378$. The average is $3378/6 = 563$, and the error $\sqrt{3378}/6 = 9.7$. (b) $412 + 403 + 436 + 395 + 393 = 2039$. The average is $2039/5 = 407.8$, and the error $\sqrt{2039}/5 = 9.0$. (c) $\sqrt{563} = 24$. The standard deviation of the six runs is 22, close to 24. So the runs differ from each other by about as much as counting makes them differ.
:::

::: answer exr:tdl-fs-gamma
(a) $\gamma = 8.8$. (b) $\gamma = 8.1$. (c) A fraction of 0.056, or 32 of 563.
:::

::: solution exr:tdl-fs-gamma
(a) $1907/(2.998 \times 10^8 \times 2.211 \times 10^{-6}) = 2.877$. Then $2.877/\gamma = \ln(1/0.722) = 0.326$, so $\gamma = 8.8$. (b) $\ln(1/0.70) = 0.357$, so $\gamma = 2.877/0.357 = 8.1$. (c) $e^{-2.877} = 0.056$, and $563 \times 0.056 = 32$.
:::

::: answer exr:tdl-rossi
(a) See the solution. (b) 0.61 for $\beta\gamma = 5$, and 0.78 for $\beta\gamma = 10$. (c) 0.081 and 0.084. The fractions with dilation differ, and they show it.
:::

::: solution exr:tdl-rossi
(a) The fall takes $h/(\beta c)$ for the ground, and the mean life is $\gamma\tau_\mu$, so @eq:tdl-decay-moving gives $e^{-h/(\beta c \gamma\tau_\mu)}$. (b) The height difference is $3240 - 1616 = \qty{1624}{m}$, and $c\tau_\mu = \qty{658.6}{m}$. For $\beta\gamma = 5$, $e^{-1624/(5 \times 658.6)} = e^{-0.493} = 0.61$. For $\beta\gamma = 10$, $e^{-0.247} = 0.78$. (c) Without dilation the fraction is $e^{-h/(\beta c\tau_\mu)}$. With $\beta = 0.981$ and $0.995$ it is 0.081 and 0.084, nearly the same. With dilation the slower muons lose 39 percent and the faster 22 percent, as Rossi and Hall saw.
:::

::: answer exr:tdl-decay-length
(a) $\beta\gamma c\tau$. (b) $p/(mc) = \gamma\beta$, because $v = \beta c$. (c) \qty{6.2}{km}. (d) Only 9 percent reach the ground.
:::

::: hint exr:tdl-decay-length
For (a), find the mean life in the laboratory first, then the speed during it. For (d), write the decay law with the distance $x = \beta c t$ in place of the time $t$.
:::

::: solution exr:tdl-decay-length
(a) In the laboratory the particle lives $\gamma\tau$ on average (@def:tdl-mean-life), and it moves at $\beta c$ all that time. On average it goes $\beta c \times \gamma\tau = \beta\gamma c\tau$. (b) With $v = \beta c$ the momentum is $p = \gamma m \beta c$. Divide both sides by $mc$: $p/(mc) = \beta\gamma$. (c) Multiply the top and the bottom by $c$: $\beta\gamma = pc/(mc^2) = 1000/105.7 = 9.46$. For the muon $c\tau_\mu = 2.998 \times 10^8 \times 2.197 \times 10^{-6} = \qty{658.6}{m}$. So the average distance is $9.46 \times \qty{658.6}{m} = \qty{6.2}{km}$. (d) After the distance $x = \beta c t$ the exponent of @eq:tdl-decay-moving is $t/(\gamma\tau) = x/(\beta\gamma c\tau)$. So the fraction left at the ground is $e^{-15/6.23} = 0.09$. Most muons of this momentum decay on the way, and many muons at sea level started with more energy.
:::

::: answer exr:tdl-ring-time
(a) 0.045. (b) About 1360 turns. (c) About $10^{-40}$.
:::

::: solution exr:tdl-ring-time
(a) $e^{-200/64.44} = e^{-3.10} = 0.045$. (b) The muon covers $0.99942 \times 2.998 \times 10^8 \times 200 \times 10^{-6} = \qty{59.9}{km}$, and $59\,900/44 = 1360$ turns. (c) $e^{-200/2.197} = e^{-91.0}$. Since $91.0/\ln 10 = 39.5$, that is about $10^{-40}$.
:::

::: answer exr:tdl-ship
(a) \qty{72}{m}. (b) \qty{0.30}{\micro s}. (c) \qty{0.50}{\micro s}. (d) The clock of the station; $0.50 = 0.30 \times \gamma$, with $\gamma = 1.67$.
:::

::: solution exr:tdl-ship
(a) At $0.8c$, $\gamma = 1/0.6$, so the ship is $120 \times 0.6 = \qty{72}{m}$ long. (b) The clock at the point sees \qty{72}{m} of ship go by at $0.8c$: $72/(0.8 \times 2.998 \times 10^8) = \qty{0.30}{\micro s}$. (c) For the ship the point moves past its full \qty{120}{m}: $120/(0.8 \times 2.998 \times 10^8) = \qty{0.50}{\micro s}$, on two clocks at the bow and the stern. (d) The clock of the station is present at both events, so it reads the shorter time. By @eq:tdl-dilation, $0.30 \times 1.67 = 0.50$.
:::

::: answer exr:tdl-two-frames
(a) $\gamma = 9.46$, $\beta = 0.99440$. (b) \qty{50.3}{\micro s}, \qty{20.8}{\micro s}, 0.089. (c) \qty{1.59}{km}, \qty{5.32}{\micro s}, 0.089. (d) The same fraction.
:::

::: solution exr:tdl-two-frames
(a) $\gamma = 1000/105.7 = 9.46$ and $\beta = \sqrt{1 - 1/9.46^2} = 0.99440$. (b) The fall takes $15\,000/(0.99440 \times 2.998 \times 10^8) = \qty{50.3}{\micro s}$. The mean life is $9.46 \times 2.197 = \qty{20.8}{\micro s}$, and the fraction is $e^{-50.3/20.8} = 0.089$. (c) The air is $15\,000/9.46 = \qty{1.59}{km}$ thick and moves up at $0.99440c$, so the crossing takes $1586/(0.99440 \times 2.998 \times 10^8) = \qty{5.32}{\micro s}$. The fraction is $e^{-5.32/2.197} = 0.089$. (d) The frames tell different stories and give the same count.
:::

::: answer exr:tdl-earth
(a) See the solution. (b) About \qty{6}{cm}. (c) About 5 parts in a billion.
:::

::: solution exr:tdl-earth
(a) For $\beta \ll 1$, $\sqrt{1 - \beta^2} \approx 1 - \beta^2/2$, so $L_0 - L \approx L_0\beta^2/2$. (b) $\beta = 29.8/299\,792 = 9.94 \times 10^{-5}$, and $\beta^2/2 = 4.9 \times 10^{-9}$. So the diameter is shorter by $1.2742 \times 10^{7} \times 4.9 \times 10^{-9} = \qty{0.063}{m}$. (c) $4.9 \times 10^{-9}$ of the diameter.
:::

::: answer exr:tdl-terrell-cube
(a) \qty{0.87}{m} and \qty{1.80}{m}. (b) $64.2^\circ$. (c) $0.87^2 + 1.80^2 = 4.0 = 2.0^2$.
:::

::: solution exr:tdl-terrell-cube
(a) At $\beta = 0.9$, $\gamma = 1/\sqrt{1 - 0.81} = 2.294$. By @eq:tdl-terrell-widths the near face looks $2.0/2.294 = \qty{0.87}{m}$ wide, and the rear face $0.9 \times 2.0 = \qty{1.80}{m}$. (b) By @eq:tdl-terrell, $\alpha = \arcsin 0.9 = 64.2^\circ$. (c) A cube of side $L_0$ at rest, turned by $\alpha$, shows $L_0\cos\alpha$ and $L_0\sin\alpha$, and the squares of these add up to $L_0^2$. Here $0.87^2 + 1.80^2 = 0.76 + 3.24 = 4.0$, which is $2.0^2$.
:::

::: answer exr:tdl-terrell-car
(a) About \qty{0.4}{\micro m}. (b) About $6 \times 10^{-6}$ degrees. (c) About $2 \times 10^{-14}$ m. Both effects are far too small to see at the speeds of cars.
:::

::: solution exr:tdl-terrell-car
(a) $\beta = 30/(2.998 \times 10^8) = 1.0 \times 10^{-7}$, so the rear face looks $\beta L_0 = 4 \times 10^{-7}$ m wide, \qty{0.4}{\micro m}. (b) For so small an angle $\sin\alpha \approx \alpha$ in radians, so $\alpha = 1.0 \times 10^{-7}$ rad, or $5.7 \times 10^{-6}$ degrees. (c) For $\beta \ll 1$ the side is shorter by about $L_0\beta^2/2 = 4 \times (1.0 \times 10^{-7})^2/2 = 2 \times 10^{-14}$ m (@exr:tdl-earth). The rotation and the contraction both need speeds near $c$, and no camera had seen a body that fast. Physicists only thought about the photograph, and they assumed that it would show the measured length.
:::

::: answer exr:tdl-lab-time
(a) About 1700 muons, or about 1.7 hours at each place. (b) About $1.5 \times 10^5$ muons, or about 6 days at each place.
:::

::: solution exr:tdl-lab-time
(a) Five errors must span $0.989 - 0.818 = 0.171$, so $\sigma_R = 0.0342$. With $R \approx 0.989$, $\sqrt{2/N} = 0.0342/0.989$, so $N = 2 \times (0.989/0.0342)^2 = 1670$. At 0.28 muons each second that takes $1670/0.28 = \qty{5960}{s}$, about 1.7 hours. The six runs of 30 minutes in the lab give 3 hours at each place, enough. (b) Now $\sigma_R = 0.011/3 = 0.0037$, and $N = 2 \times (0.989/0.0037)^2 = 1.5 \times 10^5$. That takes $1.5 \times 10^5/0.28 = 5.2 \times 10^5$ s, about 144 hours or 6 days at each place.
:::

::: answer exr:tdl-lab-mountain
(a) 777 with dilation and 28 without it, out of 1008 on the summit. (b) Most muons are faster than the band of Frisch and Smith, so they live longer in the frame of the ground. (c) Down: more slow muons would decay or stop on the way.
:::

::: solution exr:tdl-lab-mountain
(a) In one hour the summit counts $0.28 \times 3600 = 1008$ muons. Sea level counts $0.771 \times 1008 = 777$ with dilation, and $0.028 \times 1008 = 28$ without it. (b) The band of Frisch and Smith had $\gamma \approx 10$, a momentum near $\qty{1}{GeV}/c$. The mean momentum of all the muons is about $\qty{6.4}{GeV}/c$ (@sec:tdl-muon-lab). With dilation a muon covers $\gamma\beta c\tau_\mu$ on average, which grows with the momentum, so the faster muons survive the fall better. (c) Slow muons survive the fall worst, by decay and by the loss of energy. A spectrum with more of them loses a larger share, so the true ratio with dilation is lower than 0.771.
:::

::: answer exr:tdl-lab-floors
(a) About \qty{11.5}{km} of air. (b) About \qty{2.8}{GeV}. (c) The ratio lies far below both predictions, so she would wrongly reject time dilation.
:::

::: solution exr:tdl-lab-floors
(a) The floors weigh $30 \times 46 = \qty{1380}{g/cm^2}$. Air at \qty{1.2}{kg/m^3} is \qty{1.2e-3}{g/cm^3}, so one metre of it weighs \qty{0.12}{g/cm^2}. The floors weigh as much as $1380/0.12 = \qty{11500}{m}$ of air. (b) $2 \times 1380 = \qty{2760}{MeV}$, about \qty{2.8}{GeV}. A muon with less stops in the concrete. (c) For \qty{100}{m} of air the predictions are 0.989 with dilation and 0.818 without it. A ratio of 0.40 lies far below both. She might conclude that moving clocks do not run slow, but the muons were not lost by decay. The concrete stopped them. The lab compares two places with only air between them for this reason.
:::

::: answer exr:tdl-ticks
(a) \qty{1.25}{s}. (b) \qty{0.50}{s}. (c) \qty{2.0}{s}. (d) \qty{1.25}{s} both ways.
:::

::: solution exr:tdl-ticks
(a) At $0.6c$, $\gamma = 1.25$, so by @eq:tdl-dilation the flashes leave \qty{1.25}{s} apart in your frame. (b) In \qty{1.25}{s} the clock comes nearer by $0.6c \times 1.25 = 0.75$ light seconds. So each flash has \qty{0.75}{s} less to travel than the one before, and the flashes arrive $1.25 - 0.75 = \qty{0.50}{s}$ apart. The clock looks fast. (c) Going away, each flash has \qty{0.75}{s} more to travel, so they arrive $1.25 + 0.75 = \qty{2.0}{s}$ apart. The clock looks slow. (d) Taking out the time of travel leaves the times at which the flashes left, \qty{1.25}{s} apart both ways. That interval is time dilation. The delay of light changes how the clock looks, and Chapter 10 treats it as the Doppler effect.
:::
