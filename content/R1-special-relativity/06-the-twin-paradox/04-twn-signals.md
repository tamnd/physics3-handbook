---
title: "What each twin sees: the signals of each year"
---

Lines of simultaneity are drawn, not seen. Neither twin can look at the clock of the other "now", because light takes time to cross the distance between them. What each twin can do is watch. Let each twin send a radio signal at each birthday by its own clock, once a year of its own proper time. Each twin counts the signals that arrive. The counts need no choice of frame, and they settle the paradox a third time.

## The rate of the signals

::: derivation der:twn-signal-rate (The time between two signals)
Take a source and a receiver, each at rest in an inertial frame, moving apart at the speed $\beta c$. The source sends a signal every $T$ by its own clock. Work in the frame of the receiver. There the clock of the source runs slow (@eq:tdl-dilation), so the source sends the signals $\gamma T$ apart.

In that time the source moves $\beta c \cdot \gamma T$ farther away. The next signal has this much farther to go, and it needs the extra time $\beta\gamma T$. The signals therefore arrive

$$
T_{\text{received}} = \gamma T + \beta\gamma T = \gamma\,(1 + \beta)\,T
$$

apart. With $\gamma = 1/\sqrt{(1 - \beta)(1 + \beta)}$ the factor is

$$
\gamma\,(1 + \beta) = \frac{1 + \beta}{\sqrt{(1 - \beta)(1 + \beta)}} = \sqrt{\frac{1 + \beta}{1 - \beta}} .
$$

When the two come closer, each signal has $\beta\gamma T$ less to go, and the same steps give $\gamma\,(1 - \beta) = \sqrt{(1 - \beta)/(1 + \beta)}$. With

$$
\kappa = \sqrt{\frac{1 + \beta}{1 - \beta}} ,
$$ {#eq:twn-signal-rate}

the signals arrive $\kappa T$ apart while the two move apart, and $T/\kappa$ apart while they come closer.
:::

The result depends only on the speed at which the two move apart or come closer. By the first postulate it is the same for either one as the receiver. At $0.8c$, $\kappa = \sqrt{1.8/0.2} = 3$. A twin moving away at $0.8c$ is seen to age one year in every three, and a twin coming closer three years in every one. Chapter 10 meets the same factor in the Doppler shift of light.

## The counts

::: example ex:twn-signals (The signals of each year)
*Problem.* The twins of @ex:twn-ages send each other a signal at each birthday of their own clocks. How many signals does each twin receive during the trip, and when?

*Solution.* The traveller first. On the outbound leg the Earth moves away at $0.8c$, so the signals from home arrive 3 years apart by the clock of the traveller. In the 3 years of that leg one signal arrives, the signal of the first year at home, and it reaches the traveller at the turn. On the inbound leg the Earth comes closer, and the signals arrive $1/3$ of a year apart. In 3 years that makes 9 more. The traveller receives $1 + 9 = 10$ signals and sees the twin at home age 10 years.

Now the twin at home. The signals of the traveller arrive 3 years apart while the traveller moves away. The last of them, sent at the turn, still has to cross 4 light years. The turn is at $ct = 5$ years, so this signal reaches the Earth at $ct = 5 + 4 = 9$ years. Up to then the twin at home receives $9/3 = 3$ signals. In the last year the traveller comes closer, the signals arrive $1/3$ of a year apart, and 3 more arrive. The twin at home receives $3 + 3 = 6$ signals and sees the traveller age 6 years.

*Check.* Each twin counts the years of the other and gets the reading of the other's clock: 10 years at home and 6 for the traveller.
:::

@fig:twn-signals draws the signals as rays of light on the diagram of the Earth.

::: figure fig:twn-signals {fig=r1-06-signals width=1 interactive=twn-signals}
The signals of each year on the diagram of the Earth, in years and light years. (a) The signals from home, sent at each year of the clock at home, run along $45^\circ$ lines to the traveller. One arrives on the outbound leg, at the turn, and the other nine on the inbound leg. (b) The signals of the traveller, sent at each year of the traveller's clock, run back to the Earth. Three arrive by 9 years at home, and three in the last year.
:::

The two counts are not mirror images. The traveller sees the slow rate for 3 years and the fast rate for 3 years. The switch comes at the traveller's half time, because the traveller turns there. The twin at home sees the slow rate for 9 years and the fast rate for 1 year. The switch comes only when the light from the turn arrives. The twin who turns sees the change at once. The twin who stays sees it late, and so spends most of the trip watching the slow years of the other.

::: derivation der:twn-signal-counts (The counts for any trip)
Let the star be at the distance $D$ and the trip go at $\beta c$ both ways, so that each leg has the proper time $\tau_{\text{leg}} = D/(\beta\gamma)$ (@eq:twn-trip). First note that

$$
\kappa + \frac{1}{\kappa} = \frac{(1 + \beta) + (1 - \beta)}{\sqrt{(1 - \beta)(1 + \beta)}} = 2\gamma .
$$

The traveller receives $\tau_{\text{leg}}/\kappa$ signals on the way out and $\tau_{\text{leg}}\,\kappa$ on the way back. The sum is $\tau_{\text{leg}}\,(\kappa + 1/\kappa) = 2\gamma\,\tau_{\text{leg}} = 2D/\beta$, the time at home.

The twin at home sees the slow rate until the light from the turn arrives, at $D/\beta + D$, and the fast rate for the remaining $D/\beta - D$. Since $(1 + \beta)/\kappa = \sqrt{(1 + \beta)(1 - \beta)} = 1/\gamma$, the first part gives

$$
\frac{D\,(1 + \beta)}{\beta \kappa} = \frac{D}{\beta\gamma} = \tau_{\text{leg}} .
$$

Since $(1 - \beta)\,\kappa = 1/\gamma$ as well, the second part gives $D\,(1 - \beta)\,\kappa/\beta = \tau_{\text{leg}}$. The twin at home receives $2\tau_{\text{leg}}$ signals, the proper time of the traveller.
:::

## No jump

The signals arrive one by one, in the order in which they were sent. Nothing jumps. At the turn the traveller sees the clock at home tick faster from then on, but the reading the traveller sees does not change at the turn. It is 1 year, from the first signal, a moment before the turn and a moment after it. The 6.4 years of @sec:twn-not-symmetric are not skipped. The traveller watches them, together with the other years at home, in the 3 years of the inbound leg.

The jump appears only when the traveller works out what the clock at home reads "now". To do so the traveller takes the reading seen and adds the time that the signal needed, in the frame of the leg. Take the signal of the first year at home, which arrives at the turn.

- In the outbound frame $S'$ the event $(x, ct) = (0, 1)$ is at $x' = -4/3$ and $ct' = 5/3$ (@eq:lrt-boost). The signal crosses $4/3$ light years to the traveller at $x' = 0$, $ct' = 3$, in $4/3$ years. The clock at home moves at $0.8c$ in $S'$, so in that time it gains $0.6 \times 4/3 = 0.8$ year. For $S'$ the clock at home reads $1 + 0.8 = 1.8$ years "now".
- In the inbound frame $S''$, which moves at $-0.8c$, the same event is at $x'' = 4/3$ and $ct'' = 5/3$. The turn is at $x'' = \tfrac{5}{3}(4 + 0.8 \times 5) = 13.33$ and $ct'' = \tfrac{5}{3}(5 + 0.8 \times 4) = 13.67$. The signal needs 12 years, and in that time the clock at home gains $0.6 \times 12 = 7.2$ years. For $S''$ it reads $1 + 7.2 = 8.2$ years "now".

One signal and one reading give 1.8 years in one frame and 8.2 years in the other. These are the ends of the jump of @fig:twn-jump. The jump comes from the change of frame in the calculation, not from the signals.

::: check chk:twn-signals
1. Find $\kappa$ for $0.6c$. A twin moves away at $0.6c$ and sends a signal once a year. How often do the signals arrive?
2. In @ex:twn-signals, which signal from home reaches the traveller at the meeting?
3. The traveller of @fig:twn-signals stops at the star instead of turning. How often do the signals from home arrive once the traveller rests there?
4. Why does the twin at home see the change of rate later than the traveller does?
:::
