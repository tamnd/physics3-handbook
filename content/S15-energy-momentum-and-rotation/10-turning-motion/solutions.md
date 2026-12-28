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
(a) \qty{0.999}{m}; (b) $\Delta\theta = \qty{-75.5}{rad}$, which is 12.0 turns clockwise; (c) The counter reads \qty{51.3}{m}, about \qty{1.3}{m} or 2.6 % too long.
:::

::: solution exr:rot-measuring-wheel
(a) In one turn, a point on the tyre moves by the circumference, $2\pi r = 2\pi \times \qty{0.159}{m} = \qty{0.999}{m}$. The wheel does not slip, so it rolls on by this distance in each turn. The maker chose the radius so that each turn is almost exactly one metre.

(b) Seen from the side of the figure, the wheel rolls to the right while its bottom stays on the floor. So its top moves to the right, and the wheel turns clockwise. As it rolls \qty{12.0}{m}, the tyre lays an arc of \qty{12.0}{m} on the floor. By @eq:rot-radian, the size of the angle is $\qty{12.0}{m}/\qty{0.159}{m} = \qty{75.5}{rad}$. The turn is clockwise, so $\Delta\theta = \qty{-75.5}{rad}$, which is $75.5/2\pi = 12.0$ turns.

(c) The worn wheel rolls only $2\pi \times \qty{0.155}{m} = \qty{0.974}{m}$ in each turn, so over the true \qty{50.0}{m} it turns more often. The counter adds \qty{0.999}{m} for each turn, so it reads $\qty{50.0}{m} \times \qty{0.159}{m}/\qty{0.155}{m} = \qty{51.3}{m}$, after 51.3 turns. The reading is about \qty{1.3}{m} too long, by the factor $0.159/0.155 = 1.026$, or 2.6 %. A worn wheel always reads too long, by the same part of each length.
:::

::: answer exr:rot-drum
(a) $f = \qty{23.3}{Hz}$, $T = \qty{0.0429}{s}$ and $\omega = \qty{-147}{rad/s}$; (b) \qty{36.7}{m/s}, or \qty{132}{km/h}; (c) \qty{1.31}{m/s}, 28 times slower than in (b).
:::

::: solution exr:rot-drum
(a) The drum makes 1400 turns in \qty{60}{s}, so $f = 1400/\qty{60}{s} = \qty{23.3}{Hz}$ and the period is $T = 1/f = \qty{0.0429}{s}$. By @eq:rot-period, the angular speed is $2\pi f = \qty{146.61}{rad/s}$. The drum turns clockwise seen from the front, so $\omega = \qty{-147}{rad/s}$ to three figures.

(b) By @eq:rot-speed, the wall moves at $\qty{146.61}{rad/s} \times \qty{0.250}{m} = \qty{36.7}{m/s}$. Times 3.6, this is \qty{132}{km/h}, the speed of a car on a fast road. The speed of a point needs no sign: it is the same for either sense of the turn.

(c) At 50 rpm, $\omega = 2\pi \times 50/\qty{60}{s} = \qty{5.24}{rad/s}$, and the wall moves at $\qty{5.24}{rad/s} \times \qty{0.250}{m} = \qty{1.31}{m/s}$. The speed is in proportion to the rate, so the wall moves $1400/50 = 28$ times slower than in (b).
:::

::: answer exr:rot-earth-orbit
(a) \qty{1.99e-7}{rad/s}; (b) about \qty{30}{km/s}; (c) about 64 times as fast as the ground at the equator. (d) The line turns \qty{0.0172}{rad}, or about \qty{1}{°}. The extra spin takes \qty{236}{s}, about 4 min: the gap between the solar day and the sidereal day (one spin against the stars).
:::

::: solution exr:rot-earth-orbit
Estimate: the orbit is about $2\pi \times \qty{1.5e11}{m} \approx \qty{9e11}{m}$ long, and a year is about \qty{3e7}{s}. So the Earth moves at about \qty{3e4}{m/s}.

(a) One turn takes $T = 365.25 \times \qty{86400}{s} = \qty{3.156e7}{s}$. By @eq:rot-period, $\omega = 2\pi/T = \qty{1.991e-7}{rad/s}$, positive since the line turns counterclockwise seen from above the north pole.

(b) By @eq:rot-speed, $v = \qty{1.991e-7}{rad/s} \times \qty{1.50e11}{m} = \qty{2.99e4}{m/s}$, about \qty{30}{km/s}, as the estimate gave.

(c) The ratio is $\qty{2.99e4}{m/s} / \qty{465}{m/s} = 64$. The angular velocity of the orbit is 366 times smaller than that of the spin, but its radius is far larger.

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
