---
title: Solutions
---

## Check yourself

::: answer chk:rot-ready
1. The circumference is $2\pi r = 2\pi \times \qty{0.30}{m} = \qty{1.88}{m}$.
2. The cyclist rides \qty{1200}{m} in \qty{240}{s}, so the average speed is $\qty{1200}{m}/\qty{240}{s} = \qty{5.0}{m/s}$.
3. The time is $t = (0 - \qty{12}{m/s})/(\qty{-3.0}{m/s^2}) = \qty{4.0}{s}$.
4. $\cos\qty{60}{°} = 0.5$, and since the angle is in degrees, the calculator must be in degree mode.
5. The torque measures the turning effect of a force, and its unit is N m.
:::

::: answer chk:rot-angle
1. \qty{60}{°} is a sixth of a full turn of $2\pi$ rad, so it is $\pi/3\ \mathrm{rad} = \qty{1.05}{rad}$.
2. One radian is \qty{57.30}{°}, so $\qty{3.0}{rad} = 3.0 \times \qty{57.30}{°} = \qty{172}{°}$.
3. Each turn is $2\pi$ rad, so 4 turns give $8\pi\ \mathrm{rad} = \qty{25.1}{rad}$.
4. By @eq:rot-arc, $s = \qty{0.20}{m} \times 2.0 = \qty{0.40}{m}$. The arc grows in proportion to the distance from the axis, so the point at \qty{0.40}{m} moves twice as far, \qty{0.80}{m}.
5. A quarter turn is $\pi/2$ rad, and it is clockwise seen from above. So the angular displacement is negative, $\Delta\theta = -\pi/2\ \mathrm{rad} = \qty{-1.57}{rad}$.
:::

::: answer chk:rot-angular-velocity
1. By @eq:rot-omega, $\omega = \qty{6.0}{rad}/\qty{2.0}{s} = \qty{3.0}{rad/s}$.
2. 3000 turns in \qty{60}{s} give $f = \qty{50.0}{Hz}$, and by @eq:rot-period the angular speed is $2\pi f = \qty{314}{rad/s}$.
3. The second hand makes one turn in \qty{60}{s}, so its angular speed is $2\pi/\qty{60}{s} = \qty{0.105}{rad/s}$. Seen from the front it turns clockwise, so its angular velocity is \qty{-0.105}{rad/s}.
4. By @eq:rot-speed, $v = \qty{4.0}{rad/s} \times \qty{0.30}{m} = \qty{1.2}{m/s}$.
5. Both children have the same angular velocity, because every point of the roundabout turns through the same angle in the same time. By $v = \omega r$, the child at \qty{2.0}{m} moves twice as fast as the child at \qty{1.0}{m}.
:::

::: answer chk:rot-angular-acceleration
1. By @eq:rot-alpha, $\alpha = (\qty{8.0}{rad/s} - \qty{2.0}{rad/s})/\qty{3.0}{s} = \qty{2.0}{rad/s^2}$.
2. By @eq:rot-tangential, $a_t = \qty{2.0}{rad/s^2} \times \qty{0.25}{m} = \qty{0.50}{m/s^2}$.
3. By @eq:rot-omega-t, $\omega = 0 + \qty{4.0}{rad/s^2} \times \qty{5.0}{s} = \qty{20}{rad/s}$. By @eq:rot-theta-t, the angle is $\frac{1}{2} \times \qty{4.0}{rad/s^2} \times (\qty{5.0}{s})^2 = \qty{50}{rad}$.
4. The time is neither known nor needed, so use @eq:rot-omega2 with $\omega = 0$. Then $\alpha = (0 - (\qty{30}{rad/s})^2)/(2 \times \qty{60}{rad}) = \qty{-7.5}{rad/s^2}$, negative because the wheel slows a turn counted as positive.
5. Both are negative: the clockwise turn has $\omega < 0$, and a turn that speeds up has $\alpha$ with the same sign as $\omega$.
:::

::: answer chk:rot-gyroscope-lab
1. A clockwise turn seen from above is negative for a phone face up. By @eq:rot-period, 45 rpm is $2\pi \times 45/\qty{60}{s} = \qty{4.71}{rad/s}$, so $\omega_z = \qty{-4.71}{rad/s}$.
2. Twenty turns are $2\pi \times 20$ rad, so $\omega = 2\pi \times 20/\qty{27.0}{s} = \qty{4.65}{rad/s}$.
3. A phone away from the axis needs an acceleration toward the centre, and friction may not give enough, so it may slide. At the centre it needs almost none. The gyroscope reads the same $\omega$ anywhere on the turntable, so nothing is lost.
4. By @eq:rot-alpha, $\alpha = (0 - \qty{3.6}{rad/s})/\qty{18}{s} = \qty{-0.20}{rad/s^2}$. By @eq:rot-theta-mean, $\Delta\theta = \frac{1}{2} \times \qty{3.6}{rad/s} \times \qty{18}{s} = \qty{32.4}{rad}$, which is $32.4/2\pi = 5.2$ turns.
5. It is the offset of the gyroscope. Take the mean of the readings at rest, and take it away from every reading of the run.
:::

## Problems

::: answer exr:rot-both-ways
(a) $\pi/6\ \mathrm{rad} = \qty{0.524}{rad}$ and $3\pi/2\ \mathrm{rad} = \qty{4.71}{rad}$; (b) \qty{14.3}{°} and \qty{286}{°}. (c) Six whole pieces fit, and \qty{0.283}{rad}, or \qty{16.2}{°}, is left over; (d) one piece marks \qty{1}{rad} on every circle.
:::

::: solution exr:rot-both-ways
(a) A full turn is \qty{360}{°} or $2\pi$ rad, @eq:rot-turn, so one degree is $\pi/180$ rad. Then $\qty{30}{°} = 30\pi/180\ \mathrm{rad} = \pi/6\ \mathrm{rad} = \qty{0.524}{rad}$, and $\qty{270}{°} = 3\pi/2\ \mathrm{rad} = \qty{4.71}{rad}$.

(b) One radian is $\qty{180}{°}/\pi = \qty{57.30}{°}$, so \qty{0.25}{rad} is \qty{14.3}{°}, and \qty{5.0}{rad} is \qty{286}{°}, a little less than a full turn.

(c) Each piece is as long as the radius, so by @eq:rot-radian each piece marks an angle of \qty{1}{rad}. The full circle is $2\pi = 6.28$ rad, so six whole pieces fit and $2\pi - 6 = \qty{0.283}{rad}$ is left over, which in degrees is $0.283 \times \qty{57.30}{°} = \qty{16.2}{°}$. Check: six pieces cover $6 \times \qty{57.30}{°} = \qty{343.8}{°}$, and $\qty{360}{°} - \qty{343.8}{°} = \qty{16.2}{°}$.

(d) The angle of one piece is its length divided by the radius, and this ratio is 1 for a coin and for a wheel. The circumference $2\pi r$ always holds $2\pi$ such pieces, whatever the size of the circle.
:::

::: answer exr:rot-measuring-wheel
(a) \qty{0.999}{m}; (b) $\Delta\theta = \qty{-75.5}{rad}$, which is 12.0 turns clockwise; (c) The counter reads \qty{51.3}{m}, about \qty{1.3}{m} or 2.6 per cent too long.
:::

::: solution exr:rot-measuring-wheel
(a) In one turn, a point on the tyre moves by the circumference, $2\pi r = 2\pi \times \qty{0.159}{m} = \qty{0.999}{m}$. The wheel does not slip, so it rolls on by this distance in each turn. The maker chose the radius so that each turn is almost exactly one metre.

(b) Seen from the side of the figure, the wheel rolls to the right while its bottom stays on the floor. So its top moves to the right, and the wheel turns clockwise. As it rolls \qty{12.0}{m}, the tyre lays an arc of \qty{12.0}{m} on the floor. By @eq:rot-radian, the size of the angle is $\qty{12.0}{m}/\qty{0.159}{m} = \qty{75.5}{rad}$. The turn is clockwise, so $\Delta\theta = \qty{-75.5}{rad}$, which is $75.5/2\pi = 12.0$ turns.

(c) The worn wheel rolls only $2\pi \times \qty{0.155}{m} = \qty{0.974}{m}$ in each turn, so over the true \qty{50.0}{m} it turns more often. The counter adds \qty{0.999}{m} for each turn, so it reads $\qty{50.0}{m} \times \qty{0.159}{m}/\qty{0.155}{m} = \qty{51.3}{m}$, after 51.3 turns. The reading is about \qty{1.3}{m} too long, by the factor $0.159/0.155 = 1.026$, or 2.6 per cent. A worn wheel always reads too long, by the same part of each length.
:::

::: answer exr:rot-drum
(a) $f = \qty{23.3}{Hz}$, $T = \qty{0.0429}{s}$ and $\omega = \qty{-147}{rad/s}$; (b) \qty{36.7}{m/s}, or \qty{132}{km/h}; (c) \qty{1.31}{m/s}, 1/28 of the speed in (b).
:::

::: solution exr:rot-drum
(a) The drum makes 1400 turns in \qty{60}{s}, so $f = 1400/\qty{60}{s} = \qty{23.3}{Hz}$ and the period is $T = 1/f = \qty{0.0429}{s}$. By @eq:rot-period, the angular speed is $2\pi f = \qty{146.61}{rad/s}$. The drum turns clockwise seen from the front, so $\omega = \qty{-147}{rad/s}$ to three figures.

(b) By @eq:rot-speed, the wall moves at $\qty{146.61}{rad/s} \times \qty{0.250}{m} = \qty{36.7}{m/s}$. Times 3.6, this is \qty{132}{km/h}, the speed of a car on a fast road. The speed of a point needs no sign: it is the same for either sense of the turn.

(c) At 50 rpm, $\omega = 2\pi \times 50/\qty{60}{s} = \qty{5.24}{rad/s}$, and the wall moves at $\qty{5.24}{rad/s} \times \qty{0.250}{m} = \qty{1.31}{m/s}$. The speed is in proportion to the rate, so the wall moves at $50/1400 = 1/28$ of the speed in (b).
:::

::: answer exr:rot-earth-orbit
(a) \qty{1.99e-7}{rad/s}; (b) about \qty{30}{km/s}; (c) about 64 times as fast as the ground at the equator. (d) The line turns \qty{0.0172}{rad}, or about \qty{1}{°}. The extra spin takes \qty{236}{s}, about 4 min: the gap between the solar day and the sidereal day (one spin against the stars).
:::

::: solution exr:rot-earth-orbit
Estimate: the orbit is about $2\pi \times \qty{1.5e11}{m} \approx \qty{9e11}{m}$ long, and a year is about \qty{3e7}{s}. So the Earth moves at about \qty{3e4}{m/s}.

(a) One turn takes $T = 365.25 \times \qty{86400}{s} = \qty{3.156e7}{s}$. By @eq:rot-period, $\omega = 2\pi/T = \qty{1.991e-7}{rad/s}$, positive since the line turns counterclockwise seen from above the north pole.

(b) By @eq:rot-speed, $v = \qty{1.991e-7}{rad/s} \times \qty{1.50e11}{m} = \qty{2.99e4}{m/s}$, about \qty{30}{km/s}, as the estimate gave.

(c) The ratio is $\qty{2.99e4}{m/s} / \qty{465}{m/s} = 64$. The angular velocity of the orbit is 1/366 of that of the spin, but its radius is far larger.

(d) In one day the line turns through $2\pi/365.25 = \qty{0.0172}{rad}$, which is \qty{0.99}{°}, about one degree. The Earth spins at \qty{7.292e-5}{rad/s}, so it needs $\qty{0.0172}{rad}/\qty{7.292e-5}{rad/s} = \qty{236}{s}$ to turn through this angle. After one spin, the Sun is not yet back in the same place in the sky, so the Earth must spin about 4 min more. This is why the sidereal day of \qty{86164}{s} in @ex:rot-equator is shorter than the solar day of \qty{86400}{s}.
:::

::: answer exr:rot-potter
(a) \qty{9.4}{rad/s} and \qty{2.4}{rad/s^2}; (b) \qty{19}{rad}, which is 3.0 turns; (c) \qty{1.4}{m/s} and \qty{0.35}{m/s^2}.
:::

::: solution exr:rot-potter
(a) 90 rpm is 1.5 turns in each second, so by @eq:rot-period the final angular velocity is $2\pi \times \qty{1.5}{Hz} = \qty{9.425}{rad/s}$. It is positive, counterclockwise from above. By @eq:rot-omega-t with $\omega_0 = 0$, $\alpha = \qty{9.425}{rad/s}/\qty{4.0}{s} = \qty{2.356}{rad/s^2}$. To the two figures of the data, $\omega = \qty{9.4}{rad/s}$ and $\alpha = \qty{2.4}{rad/s^2}$.

(b) By @eq:rot-theta-mean, $\Delta\theta = \frac{1}{2}(0 + \qty{9.425}{rad/s}) \times \qty{4.0}{s} = \qty{18.85}{rad}$, about \qty{19}{rad}, and divided by $2\pi$ this is 3.0 turns. Check: the wheel turns at 45 rpm on average, or 0.75 turns in each second, and so makes 3.0 turns in \qty{4.0}{s}.

(c) By @eq:rot-speed, the rim ends at $\qty{9.425}{rad/s} \times \qty{0.15}{m} = \qty{1.414}{m/s}$, or \qty{1.4}{m/s}. By @eq:rot-tangential, $a_t = \qty{2.356}{rad/s^2} \times \qty{0.15}{m} = \qty{0.35}{m/s^2}$. Check: the rim speeds up steadily from rest to \qty{1.414}{m/s} in \qty{4.0}{s}, and $\qty{1.414}{m/s}/\qty{4.0}{s} = \qty{0.35}{m/s^2}$ too.
:::

::: answer exr:rot-centrifuge
(a) \qty{628}{rad/s}, or 6000 rpm; (b) \qty{-62.8}{rad/s^2}; (c) \qty{50.3}{m/s} and \qty{-5.03}{m/s^2}; (d) 5.00 turns, in \qty{1.00}{s}.
:::

::: hint exr:rot-centrifuge
Neither the start rate nor the angular acceleration is given, so start with @eq:rot-theta-mean, where the end rate is zero. For (d), use @eq:rot-omega2 with $\omega = 0$ to see how the angle to the stop grows with the start rate.
:::

::: solution exr:rot-centrifuge
(a) The rotor turns through $500 \times 2\pi\ \mathrm{rad} = \qty{3141.6}{rad}$. The rate falls steadily to zero, so by @eq:rot-theta-mean $\Delta\theta = \frac{1}{2}\omega_0 t$. Then $\omega_0 = 2\Delta\theta/t = 2 \times \qty{3141.6}{rad}/\qty{10.0}{s} = \qty{628.3}{rad/s}$, about \qty{628}{rad/s}. This is $628.3/2\pi = 100$ turns in each second, or 6000 rpm. Check: at half this rate on average, 50 turns in each second for \qty{10.0}{s} give 500 turns.

(b) By @eq:rot-omega-t, $\alpha = (0 - \qty{628.3}{rad/s})/\qty{10.0}{s} = \qty{-62.83}{rad/s^2}$, about \qty{-62.8}{rad/s^2}, negative because it slows a counterclockwise turn.

(c) By @eq:rot-speed, the bottom of the tube starts at $\qty{628.3}{rad/s} \times \qty{0.080}{m} = \qty{50.3}{m/s}$. By @eq:rot-tangential, its tangential acceleration is $\qty{-62.83}{rad/s^2} \times \qty{0.080}{m} = \qty{-5.03}{m/s^2}$.

(d) With $\omega = 0$, @eq:rot-omega2 gives the angle to the stop as $\omega_0^2/(2|\alpha|)$, so it grows as the square of the start rate. The rate of 600 rpm is a tenth of 6000 rpm, so the rotor still turns through a hundredth of the angle, $500/100 = 5.00$ turns. The time to the stop grows as the rate itself, so these turns take $\qty{10.0}{s}/10 = \qty{1.00}{s}$. Check: 600 rpm is 10 turns in each second, and at half that rate on average the rotor makes 5.00 turns in \qty{1.00}{s}.
:::

::: answer exr:rot-spin-data
(a) Yes, since the points lie close to a straight line. (b) About \qty{-0.46}{rad/s^2}. (c) The wheel stops after about \qty{26}{s}, in about 25 turns. (d) The drag of the air gets smaller at low speed, so the slowing may change.
:::

::: solution exr:rot-spin-data
(a) In each step of \qty{2.0}{s}, the readings fall by 1.1, 0.8, 0.9, 1.0 and \qty{0.8}{rad/s}. These steps are nearly equal, so the points lie close to a straight line, and the angular acceleration is about constant. The scatter of about \qty{0.1}{rad/s} is the noise of the readings.

(b) The angular acceleration is the slope of the line, @sec:rot-angular-acceleration. The line of least squares starts at \qty{12.02}{rad/s} and has the slope \qty{-0.457}{rad/s^2}. The two end points give $(\qty{7.5}{rad/s} - \qty{12.1}{rad/s})/\qty{10.0}{s} = \qty{-0.46}{rad/s^2}$ too. A line drawn by eye may give a slope between \qty{-0.43}{rad/s^2} and \qty{-0.49}{rad/s^2}. The sign is negative, because the wheel slows a counterclockwise turn.

(c) With $\omega = 0$, @eq:rot-omega-t gives $t = (0 - \qty{12.02}{rad/s})/(\qty{-0.457}{rad/s^2}) = \qty{26.3}{s}$, about \qty{26}{s}. By @eq:rot-theta-mean, $\Delta\theta = \frac{1}{2} \times \qty{12.02}{rad/s} \times \qty{26.3}{s} = \qty{158}{rad}$, and divided by $2\pi$ this is about 25 turns.

(d) The prediction runs far beyond the readings, from \qty{10}{s} to \qty{26}{s}. The drag of the air on the spokes and the tyre gets smaller as the wheel slows, and friction in the bearings may change too. So the angular acceleration may shrink at low speed, and the wheel may run longer than the line says. Readings down to the stop would test the line.
:::

::: answer exr:rot-half-stop
(a) The mean angular velocity is $3\omega_0/4$ in the first half and $\omega_0/4$ in the second half. (b) The areas are $3\omega_0 t/8$ and $\omega_0 t/8$, and the fan makes 60 and 20 turns. (c) The last quarter holds $\omega_0 t/32$ of the whole $\omega_0 t/2$. (d) The car covers three quarters of its braking distance in the first half of the time.
:::

::: hint exr:rot-half-stop
At half the time, the angular velocity is $\omega_0/2$, so use @eq:rot-theta-mean for each half on its own.
:::

::: solution exr:rot-half-stop
(a) The angular velocity falls steadily, so at the time $t/2$ it is $\omega_0/2$. By @eq:rot-theta-mean, the first half gives $\Delta\theta_1 = \frac{1}{2}(\omega_0 + \omega_0/2) \times t/2 = 3\omega_0 t/8$. The second half gives $\Delta\theta_2 = \frac{1}{2}(\omega_0/2 + 0) \times t/2 = \omega_0 t/8$. So $\Delta\theta_1 = 3\Delta\theta_2$, whatever the values of $\omega_0$ and $t$.

(b) The graph of $\omega$ against time is a straight line from $\omega_0$ down to zero at the time $t$. The area under it is the angle. The second half is a triangle of base $t/2$ and height $\omega_0/2$, with the area $\omega_0 t/8$. The whole triangle has the area $\omega_0 t/2$, so the first half holds $\omega_0 t/2 - \omega_0 t/8 = 3\omega_0 t/8$. The fan of @ex:rot-fan makes 80 turns, with 60 in the first \qty{4.0}{s} and 20 in the last \qty{4.0}{s}, and $60 = 3 \times 20$.

(c) In the last quarter of the time, $\omega$ falls from $\omega_0/4$ to zero in the time $t/4$. The angle is $\frac{1}{2} \times \omega_0/4 \times t/4 = \omega_0 t/32$. The whole angle is $\omega_0 t/2$, so the last quarter holds $(\omega_0 t/32)/(\omega_0 t/2) = 1/16$ of it. For the fan this is $80/16 = 5.0$ turns in the last \qty{2.0}{s}. Check: at \qty{6.0}{s} the fan turns at \qty{31.4}{rad/s}, and $\frac{1}{2} \times \qty{31.4}{rad/s} \times \qty{2.0}{s} = \qty{31.4}{rad}$, which is 5.0 turns.

(d) A car that brakes steadily follows the same rules, with $x$ for $\theta$ and $v$ for $\omega$, @tbl:rot-twins. So it covers three quarters of its braking distance in the first half of the braking time. In the second half it moves slowly, and covers only a quarter.
:::

::: answer exr:rot-chair-data
(a) $\alpha = \qty{-0.500}{rad/s^2}$, so the chair slows. (b) At about \qty{6.0}{s}. (c) About 1.44 turns. (d) The drops in each second are all close to \qty{0.5}{rad/s}.
:::

::: solution exr:rot-chair-data
(a) By @eq:rot-alpha, $\alpha = (\qty{0.51}{rad/s} - \qty{3.01}{rad/s})/\qty{5.0}{s} = \qty{-0.500}{rad/s^2}$. Its sign differs from the sign of $\omega$, so the chair slows (@sec:rot-angular-acceleration).

(b) By @eq:rot-omega-t with $\omega = 0$, the stop comes at $t = \qty{3.01}{rad/s}/\qty{0.500}{rad/s^2} = \qty{6.02}{s}$, about \qty{6.0}{s}.

(c) By @eq:rot-theta-mean, $\Delta\theta = \frac{1}{2} \times \qty{3.01}{rad/s} \times \qty{6.02}{s} = \qty{9.06}{rad}$. Divide by $2\pi$ to get 1.44 turns.

(d) In each second, $\omega$ falls by 0.55, 0.41, 0.54, 0.48 and \qty{0.52}{rad/s}. These drops scatter about one value, so the points lie near a straight line. A line fitted to all six points gives \qty{-0.495}{rad/s^2}, \qty{3.00}{rad/s}, a stop at \qty{6.06}{s} and 1.45 turns. Both methods agree within the scatter.
:::

::: answer exr:rot-phone-grip
(a) Yes: it needs \qty{3.11}{m/s^2}, more than \qty{2.94}{m/s^2}. (b) About \qty{0.13}{m}. (c) About \qty{0.24}{m}, beyond the edge of a record at \qty{0.15}{m}. (d) \qty{1.33}{m/s^2}, but $\mu_s$ is not sure and the platter jerks.
:::

::: solution exr:rot-phone-grip
(a) By @eq:rot-period, 45 rpm is \qty{4.71}{rad/s}, and $\omega^2 = \qty{22.2}{s^{-2}}$. At \qty{0.14}{m} the coin needs $\qty{22.2}{s^{-2}} \times \qty{0.14}{m} = \qty{3.11}{m/s^2}$. Friction gives at most $0.30 \times \qty{9.81}{m/s^2} = \qty{2.94}{m/s^2}$. So the coin slides.

(b) The coin stays while $\omega^2 d \le \mu_s \const{g}$. So $d \le \qty{2.94}{m/s^2}/\qty{22.2}{s^{-2}} = \qty{0.13}{m}$.

(c) At $33\frac13$ rpm, $\omega = \qty{3.49}{rad/s}$ and $\omega^2 = \qty{12.2}{s^{-2}}$. Then $d \le \qty{2.94}{m/s^2}/\qty{12.2}{s^{-2}} = \qty{0.24}{m}$. This is more than \qty{0.15}{m}, so the coin holds anywhere on a record.

(d) At \qty{0.06}{m}, the phone needs $\qty{22.2}{s^{-2}} \times \qty{0.06}{m} = \qty{1.33}{m/s^2}$, well below \qty{2.94}{m/s^2}. Tape it all the same. The value of $\mu_s$ is not sure, since dust or a smooth case can make it smaller, and the platter jerks as it starts. A phone that slides gives wrong readings.
:::

::: answer exr:rot-slow-record
(a) 43.9 rpm. (b) 2.4 per cent. (c) \qty{27.32}{s} and \qty{26.67}{s}. Yes, the difference of \qty{0.65}{s} is about three times as large as the error of about \qty{0.2}{s}.
:::

::: solution exr:rot-slow-record
(a) The reading is negative because the turn is clockwise seen from above. The rate is $\qty{4.60}{rad/s} \times \qty{60}{s}/2\pi = 43.9$ turns in a minute, so 43.9 rpm.

(b) The player is slow by $(45 - 43.9)/45$, which is 2.4 per cent.

(c) Twenty turns are $2\pi \times 20$ rad. At \qty{4.60}{rad/s} they take $2\pi \times 20/\qty{4.60}{rad/s} = \qty{27.32}{s}$. At 45 rpm they take $20 \times \qty{60}{s}/45 = \qty{26.67}{s}$. The difference is \qty{0.65}{s}. A late start and an early stop of about \qty{0.1}{s} each make the interval wrong by about \qty{0.2}{s}. The difference is about three times as large as this error, so the stopwatch shows it.
:::

::: answer exr:rot-offset
(a) Every reading rises by the same amount, so the slope stays. (b) \qty{0.25}{s} later, at \qty{21.25}{s}. (c) 7.19 turns, about 2.4 per cent too many. (d) They level out at \qty{0.05}{rad/s}, not at zero.
:::

::: hint exr:rot-offset
Write each raw reading as the true reading plus \qty{0.05}{rad/s}, and put this into @eq:rot-omega-t.
:::

::: solution exr:rot-offset
(a) The true readings follow $\omega = \omega_0 + \alpha t$. Each raw reading is $\omega_0 + \alpha t + \qty{0.05}{rad/s}$. This is a line with the same slope $\alpha$ and the start value $\omega_0 + \qty{0.05}{rad/s}$. So a fit gives the same $\alpha = \qty{-0.200}{rad/s^2}$.

(b) The new line starts at \qty{4.25}{rad/s}. It reaches zero at $t = \qty{4.25}{rad/s}/\qty{0.200}{rad/s^2} = \qty{21.25}{s}$. The true line reaches zero at \qty{21.0}{s}. The difference is $\qty{0.05}{rad/s}/\qty{0.200}{rad/s^2} = \qty{0.25}{s}$, the offset divided by the size of $\alpha$.

(c) By @eq:rot-theta-mean, the new angle is $\frac{1}{2} \times \qty{4.25}{rad/s} \times \qty{21.25}{s} = \qty{45.2}{rad}$, or 7.19 turns. The true angle is \qty{44.1}{rad}, or 7.02 turns. The offset adds about 2.4 per cent.

(d) After the true stop, the raw readings stay at \qty{0.05}{rad/s}. The graph levels out above zero and never reaches it. This flat part shows the offset, and it gives a second way to find it.
:::

::: answer exr:rot-mis-speeds
(a) Both \qty{3.0}{rad/s}. (b) \qty{0.30}{m/s} and \qty{0.60}{m/s}. (c) \qty{2.09}{s}, with \qty{0.628}{m} and \qty{1.26}{m}.
:::

::: solution exr:rot-mis-speeds
(a) The lazy Susan turns as one body, so both cups have its angular velocity, \qty{3.0}{rad/s} (@sec:rot-angular-velocity).

(b) By @eq:rot-speed, the near cup moves at $\qty{3.0}{rad/s} \times \qty{0.10}{m} = \qty{0.30}{m/s}$. The far cup moves at $\qty{3.0}{rad/s} \times \qty{0.20}{m} = \qty{0.60}{m/s}$.

(c) By @eq:rot-period, one turn takes $T = 2\pi/\qty{3.0}{rad/s} = \qty{2.09}{s}$. In it the near cup moves $2\pi \times \qty{0.10}{m} = \qty{0.628}{m}$, and the far cup \qty{1.26}{m}. Your friend is right that the cups go round together, with one angular velocity and one period. But the far cup covers twice the distance in the same time, so it moves twice as fast.
:::

::: answer exr:rot-mis-radian
(a) Both are \qty{1.5}{rad}, or \qty{85.9}{°}. (b) Again \qty{1.5}{rad}. (c) \qty{3.5}{m}, or \qty{350}{cm}.
:::

::: solution exr:rot-mis-radian
(a) By @eq:rot-radian, the hoop gives $\theta = \qty{1.5}{m}/\qty{1.0}{m} = \qty{1.5}{rad}$. The big circle gives $\qty{1.5}{km}/\qty{1.0}{km} = \qty{1.5}{rad}$. In degrees, by @eq:rot-turn, each is $1.5 \times \qty{180}{°}/\pi = \qty{85.9}{°}$.

(b) The hoop has the arc \qty{0.0015}{km} and the radius \qty{0.0010}{km}. Their ratio is again 1.5, so the angle is \qty{1.5}{rad}. The radian is a length divided by a length, so the unit of length drops out.

(c) By @eq:rot-arc, $s = \qty{0.35}{m} \times 10 = \qty{3.5}{m}$. In centimetres, $s = \qty{35}{cm} \times 10 = \qty{350}{cm}$. The radian is a ratio, so the arc takes the unit of the radius. Your friend's bigger arc comes from the bigger radius, not from a bigger radian.
:::
