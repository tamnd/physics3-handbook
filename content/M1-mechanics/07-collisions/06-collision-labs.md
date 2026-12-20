---
title: "Labs: a bouncing ball and the DART impact"
---

Two labs measure collisions. The first is a home lab: a phone listens to a ball that bounces, and the times between the clicks give the coefficient of restitution at each speed of impact. The second is a data lab. From the orbit of a small asteroid before and after the DART spacecraft hit it, you find how hard the impact pushed it and how much of the push came from the debris.

::: lab lab:bounce-restitution (The bounce of a ball, by ear) {kind=home kit=phone}
*Goal.* Measure the coefficient of restitution $e$ of three balls on a hard floor, and find how $e$ changes with the speed of impact.

*Kit.* A phone with the app [phyphox]{.idx} [@staacks2018]. Three balls that bounce well, for example a tennis ball, a golf ball and a hard rubber ball. A tape measure and a hard, flat floor of stone, tiles or concrete. A quiet room.

::: safety
Use balls that cannot break, and no glass marbles or steel balls on tiles. Clear the floor around the drop point, so that nobody steps on a rolling ball. Drop the ball, do not throw it, and keep the face away from the line of the bounce.
:::

*Method.* @fig:bounce-lab-setup shows the set-up. Put the phone on the floor about \qty{50}{cm} from the drop point. Open the phyphox experiment "Inelastic collision". It listens for the clicks of the ball on the floor and lists the time of each one. Set the threshold above the noise of the room. Hold the ball with the bottom at $h_0 = \qty{1.00}{m}$ above the floor, start the recording, and let the ball go. Stop the recording when the ball lies still. Export the times. Repeat five times for each ball.

::: figure fig:bounce-lab-setup {fig=m1-07-bounce-lab-setup width=1}
The bounce lab. A ball is dropped from the height $h_0$ onto a hard floor. A phone on the floor nearby records the click of each bounce. The time $\tau_n$ between two clicks is the time of one flight up and down.
:::

*Analysis.* Between the clicks $n$ and $n + 1$ the ball flies up and down for the time $\tau_n$. It leaves the floor and lands again at the speed $g\tau_n/2$. Each bounce turns the speed of impact $v$ into $ev$, so the next flight takes $e$ times as long. The coefficient of restitution of the bounce at the end of flight $n$ is therefore
$$ e_n = \frac{\tau_{n+1}}{\tau_n} , \qquad \text{at the speed of impact} \qquad v_n = \frac{g\tau_n}{2} . $$ {#eq:e-from-intervals}
The sound takes the same time from the floor to the phone for each click, so the delay cancels in the differences. Air drag is small for these slow balls, and you may neglect it.

The uncertainty of $e_n$ needs care. Each $e_n$ uses three click times, $t_n$, $t_{n+1}$ and $t_{n+2}$, with $\tau_n = t_{n+1} - t_n$ and $\tau_{n+1} = t_{n+2} - t_{n+1}$. The middle time appears in both intervals, with opposite signs, so the errors of $\tau_n$ and $\tau_{n+1}$ are not independent. If each click time has the uncertainty $\sigma$, the partial derivatives of $e_n$ with respect to the three times give
<!-- phb:allow U003 sigma is the uncertainty of a click time, in seconds; sigma_{e_n} is the uncertainty of the pure number e_n -->
$$ \sigma_{e_n} = \frac{\sigma}{\tau_n}\,\sqrt{1 + (1 + e_n)^2 + e_n^2} . $$ {#eq:e-uncertainty}
Neighbouring values $e_n$ and $e_{n+1}$ share the interval $\tau_{n+1}$, so their errors are correlated too. Do not average them as if they were independent. Over $N$ bounces the product of the $e_n$ is $\tau_{N+1}/\tau_1$, so a safer mean is $(\tau_{N+1}/\tau_1)^{1/N}$, which uses only the first and the last interval.

*Sample record.* The record below is simulated, not measured. It comes from a model of a ball whose $e$ falls slowly with the speed of impact, as in @fig:restitution-vs-speed, with a random error of \qty{1}{ms} in each click time. Use it to test your analysis before you take your own data. For the tennis ball the first click times, in seconds after the first click, are
$$ 0, \quad 0.684, \quad 1.210, \quad 1.622, \quad 1.949, \quad 2.212 . $$
The first two intervals are \qty{0.684}{s} and \qty{0.526}{s}, so $e_1 = 0.769$ at $v_1 = \qty{3.35}{m/s}$, and by @eq:e-uncertainty $\sigma_{e_1} = 0.003$. @fig:bounce-lab-record shows $e_n$ against $v_n$ for the three balls. The model gives at the fastest bounce $e = 0.769 \pm 0.003$ for the tennis ball, $0.873 \pm 0.003$ for the golf ball and $0.904 \pm 0.003$ for the rubber ball. For each ball $e$ grows as the bounces become slower, and the error bars grow because the intervals become shorter.

::: figure fig:bounce-lab-record {fig=m1-07-bounce-lab-record width=1}
A simulated record of the bounce lab. (a) The click times of the tennis ball. The intervals become shorter by a factor of nearly $e$ at each bounce. (b) The coefficient of restitution $e_n = \tau_{n+1}/\tau_n$ against the speed of impact $v_n = g\tau_n/2$ for the three balls, with error bars from @eq:e-uncertainty. The record comes from a model, not from a measurement.
:::

*Comparison.* Compare the first bounce of each ball with a direct test. Drop the ball from \qty{1.00}{m} in front of a tape measure on the wall, film it, and read the top of the first bounce $h_1$. By @eq:e-from-heights, $e = \sqrt{h_1/h_0}$. The speed of impact is a little larger here, $\sqrt{2gh_0} = \qty{4.43}{m/s}$, so this $e$ should be a little smaller than $e_1$ of the clicks. Do your values of $e$ against $v$ lie on one smooth curve for each ball? Does the rubber ball keep its $e$ better at high speed than the tennis ball?
:::

::: lab lab:dart (How hard did DART push?) {kind=data data=dart-dimorphos}
*Goal.* From the measured orbit periods of Dimorphos before and after the DART impact, find the change of its orbital speed. Compare it with the change that DART would cause without ejecta, and find the momentum enhancement factor $\beta$.

*Data.* The file `data/M1/dart-dimorphos/extract/dart.csv` gives the numbers of two papers, each with its source [@thomas2023; @cheng2023]. Before the impact Dimorphos orbited Didymos in $P = \qty{11.92148}{h}$. After it the period was $\qty{11.372}{h}$, with an uncertainty of \qty{0.017}{h} at three standard deviations. The pre-impact distance between the centres of the two asteroids was $a = \qty{1.206}{km} \pm \qty{0.035}{km}$. DART had a mass of \qty{579.4}{kg}, and the component of its velocity along the orbit of Dimorphos, against the motion, was \qty{5.961}{km/s}. @fig:dart-period-change shows the periods.

::: figure fig:dart-period-change {fig=m1-07-dart-period-change width=1}
The orbit period of Dimorphos around Didymos before and after the DART impact [@thomas2023]. The period fell from \qty{11.921}{h} to \qty{11.372}{h}, by \qty{33.0}{min}. The error bars are three standard deviations. The bar before the impact is too short to see. The dashed level is the period that DART, with no push from the ejecta, would have given.
:::

*Method.* (1) Find the change of the period $\Delta P$ in minutes. (2) Find the orbital speed $v = 2\pi a/P$, if the orbit is a circle. (3) For a small push $\Delta v$ along the orbit, the period changes by
$$ \frac{\Delta P}{P} = 3\,\frac{\Delta v}{v} . $$ {#eq:period-change-push}
This follows from two results of Chapter 12. The energy of an orbit depends only on its semi-major axis, $E = -GMm/(2a)$, so $mv\,\Delta v = \Delta E = GMm\,\Delta a/(2a^2)$ and $\Delta a/a = 2\Delta v/v$ on a circle, where $v^2 = GM/a$. Here $M$ is the mass of Didymos. And $P^2$ is proportional to $a^3$, so $\Delta P/P = \tfrac32 \Delta a/a$. Use it to find $\Delta v$. (4) Find the mass $M$ of Dimorphos from its volume, $\qty{1.87e6}{m^3}$, for a density of \qty{2400}{kg/m^3}. Then find the change $\Delta v_0 = mU_T/M$ with no ejecta, and $\beta = \Delta v/\Delta v_0$ by @eq:momentum-enhancement.

*Analysis.* The period fell by $\Delta P = \qty{32.97}{min}$, out of \qty{715.3}{min}. The orbital speed was $v = \qty{0.1766}{m/s}$, less than \qty{18}{cm} in each second. By @eq:period-change-push, $\Delta v = v\,\Delta P/(3P) = \qty{2.71}{mm/s}$. Its uncertainty comes mostly from $a$: the relative uncertainty of $a$ is 2.9 percent, and that of $\Delta P$ is 1.0 percent at one standard deviation. Together they give $\Delta v = \qty{2.71}{mm/s} \pm \qty{0.08}{mm/s}$. The full analysis of @cheng2023, which takes the shapes of the two asteroids into account, gives $\qty{2.70}{mm/s} \pm \qty{0.10}{mm/s}$.

With $M = \qty{4.49e9}{kg}$, DART without ejecta would have changed the speed by $\Delta v_0 = \qty{0.769}{mm/s}$, and the period by about \qty{9}{min}, as the dashed level of @fig:dart-period-change shows. Before the impact, with the estimates of the mass and of the orbit of that time, the expected change was about \qty{7}{min} [@thomas2023]. The measured change is $\beta = 2.71/0.769 = 3.5$ times larger. @fig:dart-beta shows the budget of momentum: DART brought one part, and the ejecta added about two and a half parts more.

::: figure fig:dart-beta {fig=m1-07-dart-beta width=1}
The momentum budget of the DART impact. (a) The momentum along the orbit that Dimorphos gained, in units of the momentum of DART, for a density of \qty{2400}{kg/m^3}. One part comes from DART itself and $\beta - 1$ parts from the recoil of the ejecta. (b) $\beta$ against the unknown density of Dimorphos. The line is the simple model of this lab, and the points are the mean values of the full analysis of @cheng2023.
:::

*Comparison.* Cheng and coworkers find $\beta = 3.61$, with an uncertainty of about $0.2$, for the same density [@cheng2023]. Your simple value is close, but it depends on two things that the simple model cannot fix. The ejecta did not fly straight back along the path of DART, and the density of Dimorphos was not measured. How does $\beta$ change if the density is \qty{1500}{kg/m^3} or \qty{3300}{kg/m^3}? Why does a larger density give a larger $\beta$, although the measured $\Delta v$ is the same?
:::
