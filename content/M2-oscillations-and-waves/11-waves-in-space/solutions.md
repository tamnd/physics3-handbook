---
title: Solutions
---

## Check yourself

::: answer chk:wsp-membrane
1. The unit of $S/\sigma$ is $(\mathrm{N/m})/(\mathrm{kg/m^2}) = \mathrm{N\,m/kg} = (\mathrm{kg\,m/s^2})\,\mathrm{m/kg} = \mathrm{m^2/s^2}$. Its square root has the unit $\mathrm{m/s}$, the unit of a speed.
2. Every frequency is proportional to $v = \sqrt{S/\sigma}$, so every frequency grows by $\sqrt{2} = 1.41$. The ratios between the modes do not change.
3. The mode (4, 1). With $L_x = 2L_y$, $(4/L_x)^2 + (1/L_y)^2 = 4/L_y^2 + 1/L_y^2 = (2/L_x)^2 + (2/L_y)^2$.
4. Three. The factor $\sin(3\pi x/L_x)$ is zero on two lines parallel to the side $L_y$, at $x = L_x/3$ and $x = 2L_x/3$. The factor $\sin(2\pi y/L_y)$ is zero on one line parallel to the side $L_x$, at $y = L_y/2$.
:::

::: answer chk:wsp-drum
1. Two nodal diameters and two nodal circles inside the rim. With the rim, the mode has three nodal circles.
2. $f_{21} = (j_{21}/j_{01})\,f_{01} = (5.136/2.405) \times \qty{120}{Hz} = \qty{256}{Hz}$.
3. By @eq:wsp-drum-frequencies every frequency is proportional to $1/R$, so every frequency is halved. The ratios between the modes do not change.
4. The blow does not excite the modes with $m \ge 1$. For these modes $J_m(0) = 0$, so the centre lies on their nodal diameters and does not move. A force at a point that does not move does no work on the mode. Only the modes $(0, n)$ start to move.
:::

::: answer chk:wsp-plane-spherical
1. The vector $\mathbf{k}$ points along the direction of travel, so the wave travels along $-z$. Its wavelength is $\lambda = 2\pi/|\mathbf{k}| = 2\pi/(\qty{20}{rad/m}) = \qty{0.314}{m}$.
2. The distance is 3 times larger, so the intensity is 9 times smaller: $\qty{0.040}{W/m^2}/9 = \qty{4.4e-3}{W/m^2}$. The power is $P = 4\pi r^2 I = 4\pi(\qty{2.0}{m})^2(\qty{0.040}{W/m^2}) = \qty{2.0}{W}$.
3. The energy fixes the intensity, not the amplitude. The intensity falls as $1/r^2$, because the same power crosses each sphere. The intensity is proportional to the square of the amplitude, so the amplitude falls as $1/r$.
4. The hard ground reflects the sound, so all the power goes into the half space above the ground. It crosses a half sphere of area $2\pi r^2$, and $I = P/(2\pi r^2)$: twice the value in open air.
:::

::: answer chk:wsp-doppler
1. A moving source: $f' = f/(1 - 1/10) = \qty{555.6}{Hz}$. A moving observer: $f' = f(1 + 1/10) = \qty{550}{Hz}$. The two differ because the moving source changes the wavelength in the air and the moving observer does not.
2. No. In the frame of the air the siren moves away from you at $\qty{15}{m/s}$ and you move toward it at $\qty{15}{m/s}$, so $f' = f(v + 15)/(v + 15) = f$. Also, the distance between you does not change, so the crests arrive as often as they leave.
3. No. While the car is far away, the line of sight is almost along the road, $\cos\theta \approx 1$, and the pitch stays near $fv/(v - v_\mathrm{src})$. It falls only while the car passes. The loudness rises as the car comes nearer, and the ear can take this for a rise of pitch.
4. $\theta_\mathrm{M} = \arcsin(1/1.2) = 56.4^\circ$.
:::

## Problems

::: answer exr:wsp-soap-film
(a) $v = \qty{7.07}{m/s}$. (b) $f_{11} = \qty{50.0}{Hz}$ and $f_{21} = \qty{79.1}{Hz}$. (c) The air has 24 times the mass of the film, so the real frequencies are about 5 times lower: near $\qty{10}{Hz}$ for the mode (1, 1).
:::

::: solution exr:wsp-soap-film
(a) By @eq:wsp-membrane-speed, $v = \sqrt{S/\sigma} = \sqrt{(\qty{0.050}{N/m})/(\qty{1.0e-3}{kg/m^2})} = \qty{7.07}{m/s}$. (b) By @eq:wsp-rect-frequencies with $L_x = L_y = L$, $f_{mn} = (v/2L)\sqrt{m^2 + n^2}$. Here $v/2L = \qty{35.36}{Hz}$, so $f_{11} = (v/2L)\sqrt{2} = \qty{50.0}{Hz}$ and $f_{21} = (v/2L)\sqrt{5} = \qty{79.1}{Hz}$. (c) The mass of the air, $\qty{0.024}{kg/m^2}$, is 24 times $\sigma$. The tension acts on the film and the air together, so the mass per area in $v = \sqrt{S/\sigma}$ is about $\qty{0.025}{kg/m^2}$, 25 times larger. The frequencies fall by about $\sqrt{25} = 5$, to about $\qty{10}{Hz}$ for the mode (1, 1). For a soap film the air is not a small correction: it sets the frequencies.
:::

::: answer exr:wsp-rect-2to1
(a) $f_{11} = \qty{211}{Hz}$. (c) (1, 1) 1; (2, 1) 1.265; (3, 1) 1.612; (1, 2) 1.844; (4, 1) and (2, 2) 2.000; (3, 2) 2.236. (d) (4, 1) and (2, 2), at $\qty{423}{Hz}$.
:::

::: solution exr:wsp-rect-2to1
(a) By @eq:wsp-rect-frequencies, $f_{11} = (v/2)\sqrt{(1/L_x)^2 + (1/L_y)^2} = \qty{37.8}{m/s} \times \sqrt{6.25 + 25}\ \mathrm{m^{-1}} = \qty{211}{Hz}$. (b) With $L_x = 2L_y$, $(m/L_x)^2 + (n/L_y)^2 = (m^2 + 4n^2)/L_x^2$. The mode (1, 1) has $m^2 + 4n^2 = 5$. The ratio of the square roots is $\sqrt{(m^2 + 4n^2)/5}$. (c) The condition $f_{mn} \le 2.3 f_{11}$ means $m^2 + 4n^2 \le 26.45$. The values of $m^2 + 4n^2$ that pass are 5, 8, 13, 17, 20, 20 and 25, for (1, 1), (2, 1), (3, 1), (1, 2), (4, 1), (2, 2) and (3, 2). The ratios are 1, 1.265, 1.612, 1.844, 2.000, 2.000 and 2.236. The next mode, (5, 1), has 2.408. (d) The modes (4, 1) and (2, 2) both have $m^2 + 4n^2 = 20$, so $f = 2f_{11} = \qty{423}{Hz}$. The mode (4, 1) has three nodal lines parallel to the short side, at $x = \qty{0.10}{m}$, $\qty{0.20}{m}$ and $\qty{0.30}{m}$. The mode (2, 2) has one nodal line at $x = \qty{0.20}{m}$ and one at $y = \qty{0.10}{m}$. The nodal lines cut the frame of (4, 1) into four cells of $\qty{0.10}{m}$ by $\qty{0.20}{m}$, and the frame of (2, 2) into four cells of $\qty{0.20}{m}$ by $\qty{0.10}{m}$. Each cell is a small fixed membrane in its lowest mode. The cells of the two modes are the same rectangle, turned through $90^\circ$, so they have the same frequency.
:::

::: answer exr:wsp-square-13
(a) $f = (v/2L)\sqrt{10} = 1.581\,v/L$. (b) The sum has the closed curve $\sin^2(\pi x/L) + \sin^2(\pi y/L) = 3/2$: pattern A. The difference has the two diagonals: pattern B. (c) See the solution.
:::

::: solution exr:wsp-square-13
(a) By @eq:wsp-rect-frequencies with $L_x = L_y = L$, $f_{mn} = (v/2L)\sqrt{m^2 + n^2}$. Both modes have $m^2 + n^2 = 1 + 9 = 10$, so $f = (v/2L)\sqrt{10} = 1.581\,v/L$. (b) Write $X = \sin(\pi x/L)$ and $Y = \sin(\pi y/L)$. Then $\sin(3\pi y/L) = Y(3 - 4Y^2)$ and $\sin(3\pi x/L) = X(3 - 4X^2)$, and
$$ z_\pm = XY(3 - 4Y^2) \pm XY(3 - 4X^2). $$
For the sum, $z_+ = XY(6 - 4X^2 - 4Y^2)$. Inside the square $X > 0$ and $Y > 0$, so $z_+ = 0$ only where $X^2 + Y^2 = 3/2$. This is a closed curve around the centre: pattern A. For the difference, $z_- = 4XY(X^2 - Y^2)$. Inside the square it is zero only where $X = Y$, that is $y = x$ or $y = L - x$: the two diagonals, pattern B. (c) On the line $y = L/2$, $Y = 1$, so the curve needs $X^2 = 1/2$, $\sin(\pi x/L) = 1/\sqrt{2}$. Inside the square this gives $\pi x/L = \pi/4$ or $3\pi/4$, so $x = L/4$ or $x = 3L/4$.
:::

::: answer exr:wsp-drum-pattern
(a) (4, 1), (2, 2) and (0, 3). (b) 3.155, 3.500 and 3.598. (c) $\qty{609}{Hz}$, $\qty{675}{Hz}$ and $\qty{694}{Hz}$. (d) $0.610R$.
:::

::: solution exr:wsp-drum-pattern
(a) The pattern (a) has four nodal diameters and only the rim as a nodal circle: (4, 1). The pattern (b) has two nodal diameters and one nodal circle inside the rim: (2, 2). The pattern (c) has no nodal diameter and two nodal circles inside the rim: (0, 3). (b) By @eq:wsp-drum-frequencies, $f_{mn}/f_{01} = j_{mn}/j_{01}$: $7.588/2.405 = 3.155$, $8.417/2.405 = 3.500$ and $8.654/2.405 = 3.598$. (c) $3.155 \times \qty{193}{Hz} = \qty{609}{Hz}$, $3.500 \times \qty{193}{Hz} = \qty{675}{Hz}$ and $3.598 \times \qty{193}{Hz} = \qty{694}{Hz}$. The three modes lie within $\qty{90}{Hz}$ of one another. (d) The mode (2, 2) has the radial factor $J_2(j_{22}r/R)$. It is zero inside the rim where $j_{22}r/R = j_{21}$, so $r = (j_{21}/j_{22})R = (5.136/8.417)R = 0.610R$.
:::

::: answer exr:wsp-drum-tune
(a) $v = \qty{69.1}{m/s}$ and $S = \qty{1.67e3}{N/m}$. (b) $\qty{234}{Hz}$, $\qty{314}{Hz}$ and $\qty{337}{Hz}$. The mode (2, 1) is nearest, 6.8 percent above the octave. (c) No. The ratios of the modes do not depend on $S$.
:::

::: solution exr:wsp-drum-tune
(a) By @eq:wsp-drum-frequencies, $v = 2\pi R f_{01}/j_{01} = 2\pi \times \qty{0.18}{m} \times \qty{147}{Hz}/2.405 = \qty{69.1}{m/s}$. Then $S = \sigma v^2 = \qty{0.35}{kg/m^2} \times (\qty{69.1}{m/s})^2 = \qty{1.67e3}{N/m}$. (b) $f_{11} = 1.593 \times \qty{147}{Hz} = \qty{234}{Hz}$, $f_{21} = 2.136 \times \qty{147}{Hz} = \qty{314}{Hz}$ and $f_{02} = 2.295 \times \qty{147}{Hz} = \qty{337}{Hz}$. The mode (2, 1) is nearest to $\qty{294}{Hz}$. It is $\qty{314}{Hz}/\qty{294}{Hz} = 1.068$ times the octave, 6.8 percent too high. A difference of this size is easy to hear. (c) No. A change of $S$ changes $v$, and so every frequency by the same factor. The ratio $f_{21}/f_{01} = j_{21}/j_{01} = 2.136$ comes from the zeros of the Bessel functions and stays the same. To move the ratios, the drum maker must change the head itself, for example by a load on its centre, as on the tabla.
:::

::: answer exr:wsp-timpani-data
(a) The ideal ratios are 1, 1.340, 1.665 and 1.980. The measured ratios exceed them by the factors 1.119, 1.189 and 1.232. (b) $c = 0.493$. The deviations are $+1.4$, $+1.4$, $+0.4$ and $-1.0$ percent. (c) See the hint.
:::

::: hint exr:wsp-timpani-data
(a) By @eq:wsp-drum-frequencies the ideal ratios are $j_{m1}/j_{11}$. Divide each measured ratio by the ideal one. (b) Write $r_k$ for the measured ratios and $k = 2, 3, 4, 5$. The sum $\sum (r_k - kc)^2$ is smallest where its derivative with respect to $c$ is zero, which gives $c = \sum k r_k/\sum k^2$. Here $\sum k r_k = 26.62$ and $\sum k^2 = 54$. (c) In the mode (1, 1) each half of the head is a large region that moves one way, so it must push a large volume of air out of the way. In the mode (4, 1) the head has eight narrow regions, and the air only flows sideways from each region to its neighbour. The mode (1, 1) carries the most air, so the air lowers its frequency the most. When you divide by $f_{11}$, all the other ratios rise, and the higher $m$ is, the less air the mode carries and the more its ratio rises.
:::

::: answer exr:wsp-plane-wave-vector
(a) $k = \qty{20.0}{rad/m}$, $\lambda = \qty{0.314}{m}$. (b) $f = \qty{1.09}{kHz}$. (c) $53.1^\circ$. (d) $\psi = A\cos(\omega t - k_x x - k_y y)$ with $k_x = \qty{12}{rad/m}$, $k_y = \qty{16}{rad/m}$ and $\omega = \qty{6860}{rad/s}$.
:::

::: solution exr:wsp-plane-wave-vector
(a) $k = |\mathbf{k}| = \sqrt{12^2 + 16^2}\ \mathrm{rad/m} = \qty{20.0}{rad/m}$, so $\lambda = 2\pi/k = \qty{0.314}{m}$. (b) $\omega = vk = \qty{6860}{rad/s}$, and $f = \omega/2\pi = \qty{1.09}{kHz}$. (c) The direction of travel is $\hat{\mathbf{n}} = \mathbf{k}/k = (0.6, 0.8, 0)$, at $\arctan(16/12) = 53.1^\circ$ from the axis $x$, in the plane $xy$. (d) By @eq:wsp-plane-wave, $\psi = A\cos(\omega t - \mathbf{k}\cdot\mathbf{r}) = A\cos(\omega t - k_x x - k_y y)$, with the values above.
:::

::: answer exr:wsp-two-meters
(a) $r_\mathrm{A} = \qty{4.0}{m}$. (b) $P = \qty{0.40}{W}$.
:::

::: solution exr:wsp-two-meters
(a) By @eq:wsp-inverse-square, $I_\mathrm{A} r_\mathrm{A}^2 = I_\mathrm{B} r_\mathrm{B}^2$, so $r_\mathrm{B}/r_\mathrm{A} = \sqrt{I_\mathrm{A}/I_\mathrm{B}} = \sqrt{4.0} = 2.0$. With $r_\mathrm{B} = r_\mathrm{A} + \qty{4.0}{m}$, this gives $r_\mathrm{A} = \qty{4.0}{m}$ and $r_\mathrm{B} = \qty{8.0}{m}$. (b) $P = 4\pi r_\mathrm{A}^2 I_\mathrm{A} = 4\pi(\qty{4.0}{m})^2(\qty{2.0e-3}{W/m^2}) = \qty{0.40}{W}$. The meter B gives the same: $4\pi(\qty{8.0}{m})^2(\qty{5.0e-4}{W/m^2}) = \qty{0.40}{W}$.
:::

::: answer exr:wsp-voice-estimate
(a) About $\qty{1e-5}{W}$ for talk and $\qty{1e-2}{W}$ for a shout. (b) About $\qty{600}{W}$, ten lamps of $\qty{60}{W}$.
:::

::: solution exr:wsp-voice-estimate
(a) The power crosses a sphere of radius $\qty{1}{m}$, so $P = 4\pi r^2 I$. For talk, $P = 4\pi(\qty{1}{m})^2(\qty{1e-6}{W/m^2}) = \qty{1.3e-5}{W}$. For a shout, $P = \qty{1.3e-2}{W}$. (b) The intensities of many voices add, so the powers add: $50\,000 \times \qty{1.3e-2}{W} = \qty{630}{W}$. That is about ten lamps of $\qty{60}{W}$, from the loudest crowd there is. Sound carries little power: the ear is a sensitive detector.
:::

::: answer exr:wsp-air-absorption
(a) $2.5 \times 10^{-5}$. (b) $0.118$ at $\qty{1}{kHz}$, and $9.6 \times 10^{-22}$ at $\qty{8}{kHz}$. (c) Over $\qty{2}{km}$ the high frequencies are lost; only the low ones arrive.
:::

::: solution exr:wsp-air-absorption
(a) By @eq:wsp-inverse-square the factor is $(\qty{10}{m}/\qty{2000}{m})^2 = 2.5 \times 10^{-5}$, the same at all frequencies. (b) The absorption multiplies the intensity by $e^{-\alpha r}$. At $\qty{1}{kHz}$, $\alpha r = 2.14$ and $e^{-2.14} = 0.118$. At $\qty{8}{kHz}$, $\alpha r = 48.4$ and $e^{-48.4} = 9.6 \times 10^{-22}$: nothing arrives. (c) The crack of near thunder has many high frequencies. Over $\qty{2}{km}$ the spreading lowers all frequencies by the same factor, but the absorption removes the high ones. What arrives is the low part of the sound. The channel of the lightning is also long, so its parts are at different distances. Their sounds arrive at different times and draw the sound out into a rumble.
:::

::: answer exr:wsp-ambulance
(a) $\qty{755.0}{Hz}$. (b) $\qty{652.4}{Hz}$. (c) $\qty{751.0}{Hz}$.
:::

::: solution exr:wsp-ambulance
(a) By @eq:wsp-doppler with $v_\mathrm{obs} = 0$ and $v_\mathrm{src} = \qty{25}{m/s}$: $f' = fv/(v - v_\mathrm{src}) = (\qty{700}{Hz})(343)/(318) = \qty{755.0}{Hz}$. (b) Now $v_\mathrm{src} = \qty{-25}{m/s}$: $f' = (\qty{700}{Hz})(343)/(368) = \qty{652.4}{Hz}$. (c) Now $v_\mathrm{src} = 0$ and $v_\mathrm{obs} = \qty{25}{m/s}$: $f' = f(v + v_\mathrm{obs})/v = (\qty{700}{Hz})(368)/(343) = \qty{751.0}{Hz}$. The moving ambulance makes the wavelength in the air shorter. A moving listener does not change the wavelength; the listener only meets the crests more often. The air is the frame of the sound, so the two cases differ (@sec:wsp-medium-frame).
:::

::: answer exr:wsp-bat-echo
(a) $\qty{40.59}{kHz}$. (b) $\qty{41.18}{kHz}$, a shift of $\qty{1.18}{kHz}$. (c) $2uf/v = \qty{1.17}{kHz}$, about $1.5\,\%$ less than the exact shift.
:::

::: solution exr:wsp-bat-echo
(a) The bat is a source that moves toward the wall at $u = \qty{5.0}{m/s}$, and the wall is an observer at rest: $f_\mathrm{w} = fv/(v - u) = (\qty{40.0}{kHz})(343)/(338) = \qty{40.59}{kHz}$. (b) Now the wall is a source at rest of the frequency $f_\mathrm{w}$, and the bat is an observer that moves toward it at $u$: $f_\mathrm{b} = f_\mathrm{w}(v + u)/v = \qty{41.18}{kHz}$. The shift is $f_\mathrm{b} - f = \qty{1.18}{kHz}$. (c) Together, $f_\mathrm{b} = f(v + u)/(v - u) = f(1 + u/v)/(1 - u/v)$. For $u \ll v$, $1/(1 - u/v) \approx 1 + u/v$, so $f_\mathrm{b} \approx f(1 + u/v)^2 \approx f(1 + 2u/v)$, and the shift is $2uf/v = 2(\qty{5.0}{m/s})(\qty{40.0}{kHz})/(\qty{343}{m/s}) = \qty{1.17}{kHz}$. The bat can use the shift of its echo to find how fast it closes on the wall.
:::

::: answer exr:wsp-car-closest
(a) The sound heard at $t = d/v$ left the car at $t = 0$, at $\theta = 90^\circ$. (b) See the hint. (c) $\qty{400}{Hz}$ at $t = \qty{14.6}{ms}$, and $\qty{403.1}{Hz}$ at $t = 0$.
:::

::: hint exr:wsp-car-closest
(a) Which sound left the car with $\cos\theta = 0$, and how long did it take to reach the listener? (b) Put the car at $x = v_\mathrm{src}t_\mathrm{e}$ on the axis $x$ at the time $t_\mathrm{e}$, and the listener at the distance $d$ from the origin. The sound heard at $t = 0$ left at $t_\mathrm{e} < 0$, with $-t_\mathrm{e} = R/v$, where $R$ is the distance from the car to the listener at $t_\mathrm{e}$. The angle obeys $\cos\theta = -v_\mathrm{src}t_\mathrm{e}/R$. Use the first relation to write $\cos\theta$ without $t_\mathrm{e}$ and $R$. (c) The car of the example has $f = \qty{400}{Hz}$ and $v_\mathrm{src} = \qty{30}{m/s}$.
:::

::: answer exr:wsp-sonic-boom
(a) $\theta_\mathrm{M} = 41.8^\circ$. (b) $\qty{2.24}{km}$. (c) $\qty{4.35}{s}$.
:::

::: solution exr:wsp-sonic-boom
(a) By @eq:wsp-mach-angle, $\sin\theta_\mathrm{M} = v/v_\mathrm{src} = 1/1.5$, so $\theta_\mathrm{M} = 41.8^\circ$. (b) The edge of the cone runs from the jet to you at the angle $\theta_\mathrm{M}$ below the flight path, so $\tan\theta_\mathrm{M} = h/x$ and $x = h/\tan\theta_\mathrm{M} = \qty{2.0}{km}/0.894 = \qty{2.24}{km}$. (c) The jet flies at $v_\mathrm{src} = 1.5 \times \qty{343}{m/s} = \qty{514.5}{m/s}$, so it covers $x$ in $t = x/v_\mathrm{src} = \qty{4.35}{s}$. You hear nothing until then, even though the jet passed above you $\qty{4.35}{s}$ before.
:::

::: answer exr:wsp-lab-semitone
(a) $1.0370$, or 0.63 semitone. (b) $\qty{9.82}{m/s}$. (c) About $\qty{0.96}{s}$: faster than one turn each second, which is not safe. (d) The interval to the ear stays the same, but the shift in hertz doubles and the speed from the readings becomes twice as precise.
:::

::: solution exr:wsp-lab-semitone
(a) The ratio is $4074.8/3929.4 = 1.0370$. In semitones it is $12\log_2 1.0370 = 0.63$. (b) The ratio is $(v + u)/(v - u)$, so $u = v(\rho - 1)/(\rho + 1)$ with $\rho = 2^{1/12} = 1.05946$. Then $u = \qty{340}{m/s} \times 0.05946/2.05946 = \qty{9.82}{m/s}$. (c) With $\cos\theta_\mathrm{c} \approx 1$, $T = 2\pi\ell/u = 2\pi \times \qty{1.50}{m}/\qty{9.82}{m/s} = \qty{0.96}{s}$. With the angle of the cord the turn takes $\qty{0.95}{s}$. Faster than one turn each second, you soon feel dizzy and the cord pulls with about $\qty{16}{N}$ on a phone of $\qty{0.25}{kg}$: keep to the slower runs of the lab. (d) The ratio $(v + u)/(v - u)$ does not depend on $f$, so the ear hears the same interval. She is wrong on that point. But the difference $f'_\mathrm{max} - f'_\mathrm{min}$ is $\qty{291}{Hz}$ in place of $\qty{145}{Hz}$, while a reading still has an error of about $\qty{1.5}{Hz}$. By @eq:wsp-lab-speed the error of $u_\mathrm{D}$ from the readings is then half as large. She is right on that point.
:::

::: answer exr:wsp-lab-one-phone
(b) Moving observer: $\qty{4073.3}{Hz}$ and $\qty{3927.9}{Hz}$. Moving source: $\qty{4074.7}{Hz}$ and $\qty{3929.2}{Hz}$. (c) Both values are $\qty{1.3}{Hz}$ higher for the moving source. Only a separate measurement of $f$ to better than about $\qty{1}{Hz}$ tells the two cases apart; run 2 fits the moving source.
:::

::: solution exr:wsp-lab-one-phone
(a) At the two points of @fig:wsp-lab-setup (a) the observer moves toward the speaker or away from it at the speed $u$, and the source is at rest. @eq:wsp-doppler with $v_\mathrm{src} = 0$ and $v_\mathrm{obs} = \pm u$ gives $f'_\mathrm{max} = f(v + u)/v$ and $f'_\mathrm{min} = f(v - u)/v$. Then $f'_\mathrm{max} - f'_\mathrm{min} = 2fu/v$ and $f'_\mathrm{max} + f'_\mathrm{min} = 2f$. The ratio of the two is $u/v$, the first formula of @eq:wsp-lab-speed, and the second gives $f = (f'_\mathrm{max} + f'_\mathrm{min})/2$. (b) For the observer, $f(v + u)/v = 4000.6 \times 346.18/340 = \qty{4073.3}{Hz}$ and $f(v - u)/v = \qty{3927.9}{Hz}$. For the source, $fv/(v - u) = \qty{4074.7}{Hz}$ and $fv/(v + u) = \qty{3929.2}{Hz}$. (c) For the source, $fv/(v \mp u) = f(v \pm u)v/(v^2 - u^2)$. So the source gives the values of an observer that hears the tone $f/(1 - u^2/v^2) \approx f(1 + u^2/v^2)$, higher by $fu^2/v^2 = \qty{1.3}{Hz}$. Both values move up by $\qty{1.3}{Hz}$, so the pattern looks like a moving observer with a slightly higher tone. Only $f$, measured with the phones at rest, can tell the two apart. In run 2, the mean of $f'_\mathrm{max}$ and $f'_\mathrm{min}$ is $\qty{4002.1}{Hz}$, $\qty{1.5}{Hz}$ above the reading at rest, and the second formula of @eq:wsp-lab-speed gives $\qty{4000.8}{Hz}$, close to it. The mean has an uncertainty of about $\qty{0.5}{Hz}$, so it lies three times its uncertainty from the value of a moving observer and within it from the value of a moving source. The readings favour the moving source, but not by much.
:::

::: answer exr:wsp-lab-inside
(a) The tone $f$ at all times, with no shift. (b) See the hint. (c) $\qty{4037.3}{Hz}$.
:::

::: hint exr:wsp-lab-inside
(a) Which way does the velocity point, relative to the line from the phone to $O$? (b) Put $O$ at the origin, phone B at $(D, 0)$ and the phone at $r(\cos\alpha, \sin\alpha)$ with the velocity $u(-\sin\alpha, \cos\alpha)$. Show that the part of the velocity toward phone B is $-uD\sin\alpha/s$, where $s^2 = r^2 + D^2 - 2rD\cos\alpha$ is the square of the distance between them. Find the largest value of $\sin^2\alpha/s^2$ as a function of $c = \cos\alpha$: the derivative is zero when $rDc^2 - (r^2 + D^2)c + rD = 0$, so $c = r/D$ or $c = D/r$. Take the root with $|c| \le 1$. (c) Use @eq:wsp-doppler with the speed $uD/r$.
:::
