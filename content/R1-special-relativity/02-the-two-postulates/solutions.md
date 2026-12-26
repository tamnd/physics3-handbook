---
title: Solutions
---

## Check yourself

::: answer chk:pst-ready
1. $3000/c = \qty{10.0}{\micro s}$.
2. $499 \times c = \qty{1.496e11}{m}$, one astronomical unit.
3. $\mathcal{E} = vB\ell = 2.0 \times 0.50 \times 0.20 = \qty{0.20}{V}$, by @eq:far-motional.
4. Both at $t' = 0$, since $t' = t$ in the Galilean transformation.
5. No wind at all, within their errors. The rest of Chapter 1 tells the story of the experiment of Michelson and Morley.
:::

::: answer chk:pst-postulates
1. Twice as much in both frames: $4.0 \times 0.50 \times 0.20 = \qty{0.40}{V}$ from the magnetic force, and $E\ell = \qty{2.0}{V/m} \times \qty{0.20}{m} = \qty{0.40}{V}$ from the electric field of the frame of the rod.
2. At $c$ by the postulates, since the speed of light does not depend on its source. By the Galilean rule at $c + 0.5c = 1.5c$.
3. $10^{-3}/(605.78 \times 10^{-9}) = 1650.76$ wavelengths.
4. The value of $c$ is fixed by the definition of the metre. A careful time of flight of light over a path measures the length of the path in metres.
:::

::: answer chk:pst-clocks
1. $L = gT^2/(4\pi^2) = 9.81 \times 2.0^2/(4\pi^2) = \qty{0.994}{m}$.
2. $9\,192\,631\,770 \times 3600 = 3.309 \times 10^{13}$ cycles.
3. $3.0/c = \qty{10.0}{ns}$, so about $1.0 \times 10^{8}$ ticks a second.
4. Light takes $1.496 \times 10^{11}/c = \qty{499}{s}$, so the flare happened at 11:51:41.
:::

::: answer chk:pst-sync
1. The midpoint of 2.0 and 8.0 is \qty{5.0}{\micro s}, which B shows, so B is in step. Light takes \qty{3.0}{\micro s} each way, so the clocks are \qty{0.90}{km} apart.
2. B reads \qty{53.0}{\micro s}, and the flash is back at A at \qty{56.0}{\micro s}.
3. The packet reached the server at $100.0 + 2.0 = \qty{102.0}{\micro s}$ by the clock of the computer, when the server read \qty{250.3}{\micro s}. The true offset is \qty{148.3}{\micro s}, and the rule is wrong by \qty{0.8}{\micro s}, half the difference of the two trips.
4. Each arm measures the time of a round trip on one clock. A faster trip out and a slower trip back give the same sum.
:::

::: answer chk:pst-simultaneity
1. $(c + v)/(c - v) = 3$ gives $v = c/2$.
2. No. The lag depends only on the length and the speed of the train, and on the frame in which the clocks were set. Her walk changes neither.
3. The explosion at the end toward which the train moves, by $400 \times 55.6/c^2 = \qty{0.247}{ps}$, with $\qty{200}{km/h} = \qty{55.6}{m/s}$.
4. Not unless their distances were equal. Each light left its source a time $D/c$ before it arrived, and these times differ by thousands of years. That is the delay of seeing, which a frame of clocks removes. This section is about two frames that disagree after that correction.
:::

::: answer chk:pst-light-clock
1. At rest $0.60/c = \qty{2.0}{ns}$. At $0.6c$, $\gamma = 1.25$, so \qty{2.5}{ns}.
2. $\sqrt{1 - 0.0784} = 0.96$, so $\gamma = 1/0.96 = 1.04$.
3. $\beta = 7700/c = 2.57 \times 10^{-5}$, so $\gamma - 1 = \beta^2/2 = 3.3 \times 10^{-10}$. In \qty{86400}{s} the clocks lose $3.3 \times 10^{-10} \times 86\,400 = \qty{28}{\micro s}$.
4. No. In her frame the clock is at rest and ticks every $T_0$, by the first postulate.
:::

::: answer chk:pst-sync-lab
1. The wait gives B time to note $t_2$ and to raise its pin. It is $t_3 - t_2$, which @eq:pst-ntp takes away, so it does not enter the offset.
2. The crystals are not locked together, so the true moments fall at random places inside the counts. The errors of rounding are then random, and they average out over many exchanges.
3. $20 \times 10^{-6} \times \qty{1}{s} = \qty{20}{\micro s}$, which is $20\,000/8 = 2500$ counts.
:::

## Exercises

::: answer exr:pst-predict-check
(a) and (b): the light reaches the rear door first for the person on the platform, at both doors at once for the passenger. (c) $1.6c$ forward and $0.4c$ backward; it breaks the second postulate.
:::

::: solution exr:pst-predict-check
(a) and (b) @ex:pst-coach gives \qty{25.0}{ns} for the rear door and \qty{100.1}{ns} for the front door on the platform. The passenger finds the two arrivals at the same time. (c) The rule $u' = u - v$, used from the coach, gives $c + 0.6c = 1.6c$ for the light going forward and $c - 0.6c = 0.4c$ for the light going backward on the platform. The light would then reach both doors at once on the platform too. That breaks the second postulate, which gives the light the speed $c$ on the platform in both directions.
:::

::: answer exr:pst-binary
(a) About 73 days. (b) Light from different parts of the orbit would arrive out of order, and the star would seem to be in several places at once. (c) $k < 1.4 \times 10^{-3}$.
:::

::: solution exr:pst-binary
(a) The distance is $D = c \times \qty{1000}{yr}$, so $D/c = \qty{3.156e10}{s}$. The difference is

$$
\frac{2Dv}{c^2} = 2 \times \frac{v}{c} \times \frac{D}{c} = 2 \times 1.0 \times 10^{-4} \times \qty{3.156e10}{s} = \qty{6.3e6}{s} ,
$$

about 73 days. (b) In an orbit of a few days the light of approach would overtake the light of several earlier orbits. The star would seem to move back and forth in jumps, or to be in several places at once. Its changes of brightness and of speed would not follow the laws of an orbit. (c) With $c + kv$ the difference is $k$ times 73 days. A difference below a tenth of a day needs $k < 0.1/73 = 1.4 \times 10^{-3}$. De Sitter found a limit of this size.
:::

::: answer exr:pst-rod-current
(a) \qty{0.50}{A}, \qty{0.10}{W}. (b) \qty{0.050}{N}, \qty{0.10}{W}. (c) \qty{0.20}{V} and \qty{0.50}{A}; the frames agree.
:::

::: solution exr:pst-rod-current
(a) $I = \mathcal{E}/R = 0.20/0.40 = \qty{0.50}{A}$, and the heat is $I^2R = 0.25 \times 0.40 = \qty{0.10}{W}$. (b) The push balances $I\ell B = 0.50 \times 0.20 \times 0.50 = \qty{0.050}{N}$. Its power is $Fv = 0.050 \times 2.0 = \qty{0.10}{W}$, the heat of (a). (c) The field $E = vB = \qty{1.0}{V/m}$ along \qty{0.20}{m} gives \qty{0.20}{V}, and the current is again \qty{0.50}{A}. The frames tell different stories about the forces, and they agree on every reading of a meter.
:::

::: answer exr:pst-gps-clock
(a) \qty{0.30}{m}. (b) \qty{300}{km}. (c) Its own clock offset is a fourth unknown.
:::

::: solution exr:pst-gps-clock
(a) $c \times \qty{1}{ns} = \qty{0.30}{m}$. (b) $c \times \qty{1}{ms} = \qty{3.0e5}{m}$, which is \qty{300}{km}. (c) The receiver does not know the offset of its cheap clock. With four satellites it has four times of arrival for four unknowns: the three coordinates and the offset. In effect it sets its own clock by the clocks of the satellites.
:::

::: answer exr:pst-moon
(a) \qty{3.84e8}{m}. (b) 21:59:58.72. (c) Yes, within the hundredths of a second given.
:::

::: solution exr:pst-moon
(a) The pulse covers twice the distance in \qty{2.56}{s}, so the distance is $2.56 \times c/2 = \qty{3.84e8}{m}$. (b) The light of the flash took \qty{1.28}{s}, so the flash happened at 21:59:58.72. (c) The Moon moves at about \qty{1}{km/s} relative to the Earth. By @eq:pst-lag the clocks of the two frames could differ by about $3.84 \times 10^{8} \times 10^{3}/c^2 = \qty{4}{\micro s}$, far below a hundredth of a second.
:::

::: answer exr:pst-three-clocks
(a) B is ahead by \qty{2.5}{\micro s}. (b) C is behind by \qty{3.0}{\micro s}. (c) C reads \qty{15.5}{\micro s}, B reads \qty{22.0}{\micro s} at the return; C is behind B by \qty{5.5}{\micro s}. (d) $-3.0 - 2.5 = -5.5$.
:::

::: solution exr:pst-three-clocks
(a) The midpoint of 0 and 2.0 is 1.0, so B is ahead by $3.5 - 1.0 = \qty{2.5}{\micro s}$. (b) The midpoint of 10.0 and 14.0 is 12.0, so C is behind by $9.0 - 12.0 = \qty{-3.0}{\micro s}$. (c) The reading of \qty{20.0}{\micro s} on B is \qty{17.5}{\micro s} on A. The flash reaches C after \qty{1.0}{\micro s}, at \qty{18.5}{\micro s} on A, when C reads $18.5 - 3.0 = \qty{15.5}{\micro s}$. It returns to B at \qty{19.5}{\micro s} on A, which is \qty{22.0}{\micro s} on B. By the rule C shows $15.5 - (20.0 + 22.0)/2 = \qty{-5.5}{\micro s}$ relative to B. (d) The offset of C relative to B is the offset of C relative to A minus the offset of B: $-3.0 - 2.5 = -5.5$. The rule gives one time for the whole frame.
:::

::: answer exr:pst-ntp-path
(a) Offset \qty{25.0}{ms}, delay \qty{15.0}{ms}. (b) True offset \qty{20.0}{ms}; the rule is wrong by \qty{5.0}{ms}. (c) $(20.0 - 10.0)/2 = \qty{5.0}{ms}$.
:::

::: solution exr:pst-ntp-path
(a) $\delta = [(40.0 - 0) - (30.5 - 40.5)]/2 = (40.0 + 10.0)/2 = \qty{25.0}{ms}$ and $t_\mathrm{d} = [(30.5 - 0) - (40.5 - 40.0)]/2 = \qty{15.0}{ms}$. (b) The packet reached the server at \qty{20.0}{ms} by the clock of the computer, when the server read \qty{40.0}{ms}. So the true offset is \qty{20.0}{ms}. Check: the reply left at $40.5 - 20.0 = \qty{20.5}{ms}$ and arrived \qty{10.0}{ms} later, at \qty{30.5}{ms}. The rule is wrong by \qty{5.0}{ms}. (c) Let the trips take $a$ out and $b$ back, and let the true offset be $\delta_0$. Then $t_2 - t_1 = a + \delta_0$ and $t_4 - t_3 = b - \delta_0$, so the rule gives $\delta_0 + (a - b)/2$. Here $(a - b)/2 = \qty{5.0}{ms}$.
:::

::: answer exr:pst-one-way
(a) Out $\varepsilon \cdot 2L/c$, back $(1 - \varepsilon) \cdot 2L/c$. (b) $2L/c$. (c) Every one-clock experiment times round trips, which do not depend on $\varepsilon$.
:::

::: hint exr:pst-one-way
With the new rule, clock B is set so that the trip from A to B lasts $\varepsilon(t_4 - t_1)$ and the trip back $(1 - \varepsilon)(t_4 - t_1)$. A round trip timed on A is $t_4 - t_1 = 2L/c$ whatever $\varepsilon$ is, since no reading of B enters it.
:::

::: answer exr:pst-fast-coach
(a) Rear \qty{27.8}{ns}, front \qty{250.2}{ns}. (b) The rear door, by \qty{222.4}{ns}. (c) $30 \times 0.8/(0.36c) = \qty{222.4}{ns}$.
:::

::: solution exr:pst-fast-coach
(a) $t_\mathrm{r} = 15/(1.8c) = \qty{27.8}{ns}$ and $t_\mathrm{f} = 15/(0.2c) = \qty{250.2}{ns}$, by @eq:pst-arrivals. (b) The rear door is reached first, $250.2 - 27.8 = \qty{222.4}{ns}$ earlier. (c) $Lv/(c^2 - v^2) = L\beta/((1 - \beta^2)c) = 30 \times 0.8/(0.36c) = \qty{222.4}{ns}$.
:::

::: answer exr:pst-plane-lightning
(a) The second strike, toward which the plane flies. (b) \qty{27.8}{ps}. (c) No.
:::

::: solution exr:pst-plane-lightning
(a) The plane moves toward the second strike, which lies further along its motion, so that strike happens first in its frame (@def:pst-simultaneity). (b) $Lv/c^2 = 10^{4} \times 250/c^2 = \qty{2.78e-11}{s}$, which is \qty{27.8}{ps}. (c) No: the difference is forty times smaller than \qty{1}{ns}.
:::

::: answer exr:pst-equator
(a) \qty{465}{m/s}. (b) \qty{207}{ns}. (c) \qty{207}{ns}.
:::

::: solution exr:pst-equator
(a) $v = 40\,074\,000/86\,164 = \qty{465}{m/s}$. (b) Each clock is set by the rule in the frame of the ground. In the frame of the axis it lags its western neighbour by $\ell v/c^2$ for a distance $\ell$. Over the whole equator the lags add up to $Lv/c^2 = 4.0074 \times 10^{7} \times 465/c^2 = \qty{2.07e-7}{s}$, which is \qty{207}{ns}. (c) The chain of clocks returns to the first clock, and the last clock disagrees with it by \qty{207}{ns}. In a frame that turns, the rule cannot be carried all the way round. Satellite navigation and the comparison of clocks round the Earth correct this Sagnac effect [@ashby2003].
:::

::: answer exr:pst-clock-08
(a) $\gamma = 1.67$; \qty{1.67}{ns}. (b) \qty{0.400}{m}; \qty{0.250}{m}. (c) $0.250/c = \qty{0.834}{ns}$, half a tick.
:::

::: solution exr:pst-clock-08
(a) $\gamma = 1/\sqrt{1 - 0.64} = 1/0.6 = 1.67$. The tick at rest is $0.30/c = \qty{1.0007}{ns}$, so on the platform it is $1.0007/0.6 = \qty{1.67}{ns}$ by @eq:pst-tick-moving. (b) In one tick the clock moves $0.8c \times \qty{1.668}{ns} = \qty{0.400}{m}$. Each slanted side has the height \qty{0.15}{m} and the base \qty{0.200}{m}, so it is $\sqrt{0.15^2 + 0.200^2} = \qty{0.250}{m}$ long. (c) Light covers \qty{0.250}{m} in $0.250/c = \qty{0.834}{ns}$, which is half of \qty{1.668}{ns}.
:::

::: answer exr:pst-gamma-speeds
(a) $0.140c$. (b) $0.866c$. (c) $0.995c$. (d) The speed of (a).
:::

::: solution exr:pst-gamma-speeds
From @eq:pst-gamma, $\beta = \sqrt{1 - 1/\gamma^2}$. (a) $\sqrt{1 - 1/1.0201} = 0.140$. (b) $\sqrt{1 - 1/4} = 0.866$. (c) $\sqrt{1 - 1/100} = 0.995$. (d) At $\gamma = 1.01$ a tick of the moving clock lasts 1.01 times as long, so the clock falls behind by about one percent.
:::

::: answer exr:pst-airliner
(a) \qty{12.5}{ns}. (b) No. (c) Yes, with little to spare.
:::

::: solution exr:pst-airliner
(a) $\beta = 250/c = 8.34 \times 10^{-7}$, so $\gamma - 1 = \beta^2/2 = 3.48 \times 10^{-13}$. In \qty{36000}{s} the clock on board falls behind by $3.48 \times 10^{-13} \times 36\,000 = \qty{1.25e-8}{s}$, which is \qty{12.5}{ns}. (b) No. The difference is less than two counts. Worse, the crystals of two boards differ in rate by some parts in a million. In \qty{10}{h} that adds up to a fraction of a second. (c) A caesium clock drifts by about $10^{-13} \times 36\,000 = \qty{3.6}{ns}$ in the same time. That is below \qty{12.5}{ns}, so a pair of such clocks could show the effect, with care.
:::

::: answer exr:pst-clock-along
(a) $L/(c - v) + L/(c + v) = \gamma^2 T_0$. (b) Side by side they cannot drift apart in one frame and stay together in another. (c) $L/\gamma$.
:::

::: hint exr:pst-clock-along
(a) Add the times out and back, as for the boats on the river of Chapter 1, and use $1/(1 - \beta^2) = \gamma^2$. (b) The two clocks lie side by side in the coach, where by the first postulate both tick every $T_0$. The number of ticks that each has made, read when they sit together, is the same for every frame. (c) A length $L'$ gives $\gamma^2 (2L'/c)$, which must equal $\gamma (2L/c)$.
:::

::: answer exr:pst-lab-drift
(a) 12.4 parts per million. (b) $5\,352\,498.5$ counts. (c) Yes, within one count.
:::

::: solution exr:pst-lab-drift
(a) The offset grew by 775 counts, which is $775 \times \qty{8}{ns} = \qty{6.2}{\micro s}$ in \qty{0.50}{s}. That is a drift of \qty{12.4}{\micro s} each second, so the crystals differ by 12.4 parts in a million. (b) In \qty{0.80}{s} the offset grows by $775 \times 0.80/0.50 = 1240$ counts, to $5\,351\,258.5 + 1240 = 5\,352\,498.5$. (c) The press gives $5\,352\,499$, which is half a count from the prediction. The rule found the offset within the resolution of the boards.
:::

::: answer exr:pst-lab-cables
(a) \qty{143.0}{ns} out, \qty{252.7}{ns} back. (b) \qty{197.8}{ns}. (c) \qty{54.9}{ns}, about 6.9 counts, too small.
:::

::: solution exr:pst-lab-cables
(a) Out, $\qty{30}{m}/(0.70c) = \qty{143.0}{ns}$. Back, $\qty{50}{m}/(0.66c) = \qty{252.7}{ns}$. (b) The rule takes half the sum, $(143.0 + 252.7)/2 = \qty{197.8}{ns}$. (c) The offset is $t_2 - t_1$ minus the trip out. The rule takes away \qty{197.8}{ns} in place of \qty{143.0}{ns}, so its offset is too small by \qty{54.9}{ns}, which is $54.9/8 = 6.9$ counts. As in @exr:pst-ntp-path, the error is half the difference of the two trips.
:::
