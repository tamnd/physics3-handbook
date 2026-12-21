---
title: Lab
---

This chapter has two labs. In the first you roll a marble past the axis of a turntable and film it from the ground and from the turntable. Its path is straight in one frame and curved in the other, and you measure the curve against the Coriolis force. In the second you read the published tests of the equivalence principle and ask how fast they have improved.

::: lab lab:rotating-marble (A marble seen from a turntable) {kind=home kit=phone}
*Goal.* Film one motion in two frames: the frame of the room and the frame of a turntable. Measure the curvature of the path in the turning frame and compare it with $2\Omega/v$, the value that the Coriolis force gives near the axis. Then measure the centrifugal acceleration $\Omega^2 r$ with the sensors of a phone.

*Kit.* A turntable for the kitchen table, a lazy Susan, about 30 cm across. A clear sheet of acrylic plastic, at least 4 mm thick and about 20 cm wider than the turntable: 50 cm square for a turntable of 30 cm. Two piles of books of the same height, 20 to 25 cm, to hold the sheet. A glass marble. Two phones: phone A films at 120 frames per second or more, and phone B can be any phone, on a stand or a pile of books. Tape, a marker pen and a ruler. The free program Tracker, or any program that gives the position of a point in each frame of a video. The free app phyphox for the second part.

*Set-up.* @fig:marble-turntable-setup shows the set-up.

1. Put the turntable on a level table. Put the two piles of books on either side of it, and lay the sheet on them, over the turntable. The sheet does not touch the turntable and does not turn. Check with a marble that the sheet is level: the marble must stay where you put it.
2. Tape the edges of the sheet to the books.
3. Lay phone A on the turntable, screen down, with its main camera near the centre and looking up through the sheet. Tape it down.
4. Draw a small cross on the sheet, over the axis of the turntable. Start a video on phone A and turn the turntable by hand. Move the cross until it stays still in the video, while the room turns around it. Then the cross is on the axis.
5. Draw two dots 10.0 cm apart on the sheet, near the cross, to set the scale.
6. Put a strip of tape on the rim of the turntable, where phone B can see it. Put phone B on its stand, about 60 cm above the sheet, looking down at the cross.

::: figure fig:marble-turntable-setup {fig=m1-13-marble-turntable-setup width=1.0}
The set-up of the lab, from the side. A clear sheet lies on two piles of books over a turntable, and it does not turn. Phone A lies on the turntable, screen down, and films up through the sheet: it sees the motion in the frame of the turntable. Phone B on a stand looks down: it sees the motion in the frame of the room. A marble rolls on the sheet past the cross over the axis.
:::

*Method.*

1. Start the videos on both phones. Turn the turntable anticlockwise, seen from above, with a push of the hand, at about one turn in 2.5 to 6 s. Let it turn freely.
2. Roll the marble across the sheet at about 0.3 m/s, aimed at the cross. Keep the runs in which it passes within 3 mm of the cross.
3. Stop the videos. Write down which run of phone A goes with which run of phone B.
4. Repeat for five runs or more, at different rates of the turn and different speeds of the marble.

*Analysis.*

1. In the video of phone B, find the time of 3 turns of the tape mark with the frame numbers. The rate of the turn is $\Omega = 3 \times 2\pi$ divided by that time. Track the marble over 20 cm centred on the cross, and fit a straight line to $x(t)$ for its speed $v$.
2. The camera of phone A looks up, so its video is a mirror image. Flip it left to right in Tracker before you track the marble. Then the turntable turns anticlockwise in the video too.
3. In the video of phone A, set the scale with the two dots and the frame rate to 120 frames per second. Track the marble while it is within 4 cm of the cross.
4. Put the points into a spreadsheet. Turn the axes so that the line from the first point to the last point lies along $x'$, and fit the parabola $y' = c_0 + c_1x' + c_2x'^2$, with LINEST or the fit of your program. The curvature of the path is $\kappa = 2|c_2|$, and the program gives its uncertainty.
5. Compare $\kappa$ with $2\Omega/v$ for each run. Find the ratio and its uncertainty.

Near the axis the centrifugal force is small, because it grows with the distance from the axis. The Coriolis force has the size $2\Omega v$ at right angles to the path. A path with the curvature $\kappa$ at the speed $v$ has the acceleration $\kappa v^2$ across it. So near the axis

$$ \kappa = \frac{2\Omega}{v}. $$ {#eq:marble-curvature}

@fig:marble-turntable-paths shows run 4 of the simulated sample record below in the two frames. @fig:marble-coriolis-balance shows the two inertial forces near the axis for this run.

::: figure fig:marble-turntable-paths {fig=m1-13-marble-turntable-paths width=1.0}
Run 4 of the simulated sample record: the turntable turns anticlockwise at 1.92 rad/s, and the marble rolls at 0.28 m/s. (a) In the frame of the room, from phone B, the marble moves on a straight line, one dot each 1/30 s. (b) In the frame of the turntable, from phone A, after the flip, the same dots lie on a curve that bends to the right. The grey disc is the window, within 4 cm of the axis, and the dashed curve is the fitted parabola.
:::

::: figure fig:marble-coriolis-balance {fig=m1-13-marble-coriolis-balance width=1.0 alt="A simulated run, not a measurement. Two panels. Left: the frame of the turntable seen from above, with a cross at the axis, a grey disc of 4 centimetres around it and a curved arrow Omega, anticlockwise. The path of the marble passes over the axis from left to right and bends to the right, clockwise. At the axis the velocity v points right, the Coriolis acceleration 2 Omega v points down, at right angles to it, toward the centre of the circle of the path, and a dashed line of length 1 over kappa, equal to v over 2 Omega, 7.3 centimetres, joins them. Right: a graph of the accelerations against the distance from the axis, from 0 to 4 centimetres. The Coriolis acceleration is a level line at 1.08 metres per second squared; the centrifugal acceleration, Omega squared r, rises from 0 to 0.15."}
Run 4 of the simulated sample record, with $\Omega = \qty{1.92}{rad/s}$ and $v = \qty{0.28}{m/s}$, in the frame of the turntable. (a) The Coriolis acceleration $2\Omega v$ is at right angles to the velocity. It points to the centre of the circle of the path, at the distance $1/\kappa = v/2\Omega = \qty{7.3}{cm}$. (b) Within the window, the Coriolis acceleration is \qty{1.08}{m/s^2}. The centrifugal acceleration $\Omega^2 r$ grows from 0 at the axis to \qty{0.15}{m/s^2} at \qty{4}{cm}. So near the axis the Coriolis force bends the path.
:::

*A sample record.* The table gives five runs. The record is computed from a model of such runs; it is not a measurement. In the model the marble rolls on a straight line and slows by $\qty{0.02}{m/s^2}$. The camera films at 120 frames per second, with an error of 1 mm in each position. Each uncertainty is one standard uncertainty. The ratio is computed before the rounding, so it can differ by 0.01 from the ratio of the printed values.

| Run | $\Omega$ (rad/s) | $v$ (m/s) | $\kappa$ (1/m) | $2\Omega/v$ (1/m) | Ratio |
| --- | --- | --- | --- | --- | --- |
| 1 | 1.07 | 0.26 | $8.2 \pm 0.8$ | 8.2 | 0.99 |
| 2 | 1.38 | 0.31 | $9.6 \pm 0.9$ | 8.9 | 1.07 |
| 3 | 1.62 | 0.36 | $8.3 \pm 0.7$ | 9.0 | 0.93 |
| 4 | 1.92 | 0.28 | $14.4 \pm 0.7$ | 13.7 | 1.05 |
| 5 | 2.17 | 0.39 | $11.8 \pm 0.9$ | 11.1 | 1.06 |

The ratios scatter about 1 by about their uncertainties, near 0.08. Their mean, with each run weighted by the inverse square of its uncertainty, is $1.02 \pm 0.03$. @fig:marble-curvature-results (a) plots $\kappa$ against $2\Omega/v$. The points lie on the line of slope 1, so the simulated record agrees with the Coriolis force: the curvature grows with the rate of the turn and falls with the speed, as @eq:marble-curvature says.

The fit of a parabola within 4 cm of the axis is not exact. The path is not a parabola, and the centrifugal force and the slowing of the marble bend it a little more. The model gives a bias of $+2$ to $+5$ percent for these runs, with a mean of 3 percent. With the bias removed, the mean ratio is $0.99 \pm 0.03$.

::: figure fig:marble-curvature-results {fig=m1-13-marble-curvature-results width=1.0}
(a) The curvature $\kappa$ of the path in the frame of the turntable against $2\Omega/v$, for the five runs of the simulated sample record, with error bars of one standard uncertainty. The line has the slope 1. (b) The centrifugal acceleration from phyphox against $\Omega^2$, for phone A at 0.12 m from the axis. The fitted line through the origin has the slope $r = 0.122 \pm 0.001$ m.
:::

*The centrifugal acceleration.* Phone A cannot film and run phyphox at one time, so measure the centrifugal acceleration in separate runs. Lay phone A face up on the turntable with its middle 0.12 m from the axis, and tape it down. @fig:phone-turntable-tilt shows the set-up. Start the experiment "Centripetal acceleration" of phyphox. It reads the rate of the turn from the gyroscope and the acceleration toward the axis from the accelerometer. Turn the turntable at five steady rates, for a few turns each. A small tilt of the turntable makes the reading swing once each turn, so take the mean over whole turns. Plot the acceleration against $\Omega^2$, as in @fig:marble-curvature-results (b), and fit a line through the origin. Its slope is the distance $r$ of the sensor from the axis. In the simulated sample record the rates are 0.80 to 2.40 rad/s, the accelerations are 0.074 to 0.698 m/s², and the slope is $r = 0.122 \pm 0.001$ m. This agrees with the 0.12 m of the ruler: the accelerometer need not be in the middle of the phone.

::: figure fig:phone-turntable-tilt {fig=m1-13-phone-turntable-tilt width=1.0 alt="Two panels. Left: a turntable seen from above, with a cross at the axis and a curved arrow Omega, anticlockwise. Phone A lies on it with its middle at r equal to 0.12 metres from the axis; an arrow from the middle of the phone points to the axis, Omega squared r. Right: a cut through the axis of a turntable that is tilted, with the tilt alpha drawn far too large, down to the right. The phone on the low side reads a long arrow toward the axis, Omega squared r plus g sine alpha; the same phone half a turn later, drawn dashed on the high side, reads a short arrow, Omega squared r minus g sine alpha."}
Phone A on the turntable. (a) Seen from above, to scale. The middle of the phone is 0.12 m from the axis. The gyroscope reads $\Omega$, and the accelerometer reads $\Omega^2 r$ toward the axis. (b) A cut through the axis of a tilted turntable. The tilt $\alpha$ is drawn far too large. On the low side the phone reads $\Omega^2 r + g\sin\alpha$ toward the axis. Half a turn later, on the high side, it reads $\Omega^2 r - g\sin\alpha$. The mean over whole turns is $\Omega^2 r$.
:::

*Your record.* Make the table of your runs. Do your ratios scatter about 1 within their uncertainties? If all your ratios are larger than 1, look at the window: a larger window gives a larger bias. If your paths are not curved at all, check that the sheet does not touch the turntable. Note that the marble must roll on the sheet and not on the turntable itself. A ball that rolls on a turning table is pushed by the friction of the table, and it moves on circles at only $2\Omega/7$ in the frame of the room. That is a different motion, and not the one of this lab.

::: safety
Turn the turntable slowly, at one turn in 2.5 s or slower, and never with a motor. Tape both phones down, so that they cannot fly off. Tape the edges of the sheet, and check that the piles of books stand firmly and cannot slide. Keep the marble away from small children, who could swallow it.
:::
:::

::: lab lab:equivalence-tests (Tests of the equivalence principle) {kind=data data=equivalence-tests}
*Goal.* Read the published tests of the weak equivalence principle from Newton to MICROSCOPE. Find how fast the bound on $\eta$ has improved, and whether any test found a difference in the free fall of two materials.

*Data.* The data set `equivalence-tests` holds one row for each of eight tests. A row gives the year, the source, the method, the two bodies, and either the measured $\eta$ with its standard uncertainty $\sigma$ or only a bound. The values come from the papers themselves and from the review of Will [@will2014]. They are facts, and the data set cites each source. As in @fig:equivalence-tests, the bound of a test that measured $\eta$ is $|\eta| + 2\sigma$.

| Year | Test | $\eta$ | $\sigma$ | Bound |
| --- | --- | --- | --- | --- |
| 1687 | Newton, pendulums | | | $1 \times 10^{-3}$ |
| 1922 | Eötvös, Pekár and Fekete | | | $5 \times 10^{-9}$ |
| 1964 | Roll, Krotkov and Dicke | $1.3 \times 10^{-11}$ | $1.0 \times 10^{-11}$ | $3.3 \times 10^{-11}$ |
| 1972 | Braginsky and Panov | | | $9 \times 10^{-13}$ |
| 2008 | Eöt-Wash | $3 \times 10^{-14}$ | $1.8 \times 10^{-13}$ | $3.9 \times 10^{-13}$ |
| 2012 | Lunar laser ranging | $-8 \times 10^{-14}$ | $1.3 \times 10^{-13}$ | $3.4 \times 10^{-13}$ |
| 2017 | MICROSCOPE, first result | $-1 \times 10^{-15}$ | $1.3 \times 10^{-14}$ | $2.7 \times 10^{-14}$ |
| 2022 | MICROSCOPE, final result | $-1.5 \times 10^{-15}$ | $2.7 \times 10^{-15}$ | $6.9 \times 10^{-15}$ |

*Analysis.*

1. For the five tests that measured $\eta$, compute the pull $\eta/\sigma$. A test that found a real difference would give a pull far from zero, beyond 2 or 3.
2. Take the logarithm $\log_{10}$ of each bound. Fit a straight line to it against the year, from 1922 to 2022. Newton's test is of another kind, so leave it out.
3. From the slope, find by how many orders of magnitude the bound has fallen in each decade, with the uncertainty of the fit.
4. Look at the residuals of the fit. Which tests lie far from the line?

*Results.* The pulls are 1.3 for Roll, Krotkov and Dicke, 0.17 for Eöt-Wash, $-0.62$ for lunar laser ranging, and $-0.08$ and $-0.56$ for the two results of MICROSCOPE. None is beyond 2, so no test found a difference. @fig:equivalence-pulls (b) shows them. The fit gives the slope $-0.051 \pm 0.007$ in $\log_{10}$ each year: the bound has fallen by $0.51 \pm 0.07$ orders of magnitude each decade, a factor of about 3 each decade for a century. The residuals scatter by about half an order of magnitude. Braginsky and Panov lie an order of magnitude below the line, and Eöt-Wash in 2008 and lunar laser ranging in 2012 lie above it. @fig:equivalence-pulls (a) shows the fit. A bound has no error bar, so the fit gives each test the same weight, and the uncertainty of the slope comes from the scatter of the residuals.

::: figure fig:equivalence-pulls {fig=m1-13-equivalence-pulls width=1.0}
(a) The bound on $|\eta|$ against the year, on a log scale, from 1922 to 2022, with the fitted line. Its slope is $-0.51 \pm 0.07$ orders of magnitude each decade. (b) The pull $\eta/\sigma$ of the five tests that measured $\eta$, with the band from $-2$ to $2$ shaded. All five lie in the band.
:::

*Doubts.* The bounds are not of one kind. Some papers give a bound at about 95 percent and others give $\eta$ and $\sigma$, and our bound $|\eta| + 2\sigma$ only roughly matches the first kind. The tests of 1922 and 1972 give only a bound, with no stated uncertainty. The tests compare different pairs of materials, and a theory that broke the equivalence principle could act on one pair and not on another. Lunar laser ranging tests the fall of the Earth and the Moon, which differ also in their gravitational energy. A straight line through seven tests over a century is a description, not a law: the next step depends on new satellites, and nobody can say when they will fly.
:::
