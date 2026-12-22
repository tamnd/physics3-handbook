---
title: Solutions
---

## Check yourself

::: answer chk:bdg-ready
1. $\qty{1}{mm}/\sqrt{6} = \qty{0.408}{mm}$, from two independent rounding errors of 0.289 mm each.
2. $\qty{1.8}{s} \times 50 \times 10^{-6}/\sqrt{3} = \qty{0.052}{ms}$.
3. $\qty{0.25}{ms}/\sqrt{5} = \qty{0.112}{ms}$, with $\nu = 4$.
4. $\sqrt{0.3^2 + 0.4^2} = \qty{0.5}{mm}$.
5. $1/1.001^2 = 0.998003$: $1/x^2$ falls by about 0.2 percent, twice the change of $x$.
:::

::: answer chk:bdg-model
1. The inputs are the reading $r$, the temperature $\theta$ and the class correction $\delta_\mathrm{c}$; $\alpha$ and $\theta_\mathrm{ref}$ are taken as exact. The output is $L$.
2. Its estimate is zero, but its standard uncertainty, 0.404 mm, is not. Without the input, that uncertainty would have no place in the budget.
3. $r_\mathrm{g}^2 = (0.150^2 + 0.070^2)/12\ \mathrm{m^2} = \qty{0.002283}{m^2}$, and $1 + r_\mathrm{g}^2/L^2 = 1.00406$.
:::

::: answer chk:bdg-sources
1. The clock belongs to the instrument, the centre of mass to the object, and the release of the swing to the person.
2. $\ell$ is read with the phone hanging, so the stretch is in the reading.
3. $\sqrt{1 + 1/16} = 1.031$: by 3.1 percent.
:::

::: answer chk:bdg-evaluating
1. The clock error is the same in every run, so it does not average down. The sampling error changes from run to run, so it shows in the scatter and falls with $\sqrt{n}$.
2. $\theta_0 = \qty{0.130}{rad}$ and $u(\theta_0) = \qty{0.020}{rad}/\sqrt{3} = \qty{0.0115}{rad}$.
3. $d$ before the pencil, $r_\mathrm{g}^2$ and $C_\mathrm{b}$. The pencil measures $d$ (@sec:bdg-dominant). Timing the phone about a second pivot measures $r_\mathrm{g}^2$ (@exr:bdg-radius-gyration). The air that moves with the phone needs the calculation of Chapter 12.
:::

::: answer chk:bdg-combining
1. $\sqrt{0.2^2 + 0.2^2 + 0.4^2 + 0.4^2}\ \mathrm{mm} = \qty{0.632}{mm}$.
2. The changes are $+0.030$ and $-0.032$. They differ by 7 percent, so the model is close to linear; take their mean, 0.031.
3. A step from the last step would carry the earlier changes with it, and each contribution would mix with the others.
:::

::: answer chk:bdg-dominant
1. $\sqrt{0.040^2 + 0.010^2}/0.040 = 1.031$: by 3.1 percent.
2. No. You need how far each input moves the output: its contribution $u_i(y)$ in the unit of the output.
3. $\sqrt{0.018651^2 - \tfrac34 (0.015303^2 + 0.007943^2)}\ \mathrm{m/s^2} = \qty{0.0112}{m/s^2}$.
:::

::: answer chk:bdg-gravimeter
1. $\sqrt{122 - 2 \times 36 + 2 \times 9}\ \mathrm{nm/s^2} = \qty{8.2}{nm/s^2}$.
2. The laser wavelength, the standard of length.
3. At about 30 nm/s² per centimetre, 0.5 cm gives a value about 15 nm/s² smaller than at the height of the record.
:::

## The model and its sources

::: answer exr:bdg-predict-check
(a) 1.3 mm. (b) Halving the largest: 30 percent against 7 percent. (c) The value of a known correction stays; its uncertainty may go.
:::

::: solution exr:bdg-predict-check
(a) $\sqrt{0.3^2 + 0.4^2 + 1.2^2}\ \mathrm{mm} = \qty{1.3}{mm}$, by @eq:bdg-rss-sum for independent inputs. The plain sum, 1.9 mm, overstates it. (b) In @ex:bdg-improve, halving the contribution of $d$ gives $u_\mathrm{c} = \qty{0.01312}{m/s^2}$, and halving that of $r_\mathrm{g}^2$ gives 0.01734 m/s². (c) A known correction is applied however small (@mis:bdg-drop-correction). Its uncertainty may be left out if it is shown to be below about a tenth of $u_\mathrm{c}$, since it then raises $u_\mathrm{c}$ by 0.5 percent.
:::

::: answer exr:bdg-coin-density
(a) $\rho = m/[10(V_2 - V_1)]$, with the inputs $m$, $V_1$ and $V_2$. (b) A correction of the scale and a correction for reading the curved surface, both of estimate zero. (c) One cause in each of the five families.
:::

::: solution exr:bdg-coin-density
(a) $\rho = m/[10(V_2 - V_1)]$, with $m$ the mass of ten coins. The inputs are $m$, $V_1$ and $V_2$; the output is $\rho$. (b) $m = m_\mathrm{r} + \delta_\mathrm{s}$, with the correction $\delta_\mathrm{s}$ of the scale of estimate 0 and an uncertainty from its maximum permissible error. And $V_i = v_i + \delta_\mathrm{m}$, with a correction $\delta_\mathrm{m}$ for reading the curved surface, of estimate 0. (c) For example: the step of the scale (instrument), air bubbles on the coins (method), coins that are not alike (object), the temperature of the water (surroundings), the eye above or below the surface (person).
:::

::: answer exr:bdg-free-fall
(c) The click of the release, by 4.4 ms. It is a correction, which raises $g$ by 1.6 percent, and it has an uncertainty of its own.
:::

::: solution exr:bdg-free-fall
(a) and (b) Into the model go the reading of $H$ and the class of the tape, in $u(H)$, and the clock and the sampling of the microphone, in $u(t)$. The travel time of sound enters as a correction. Air drag is evaluated and small for a steel ball. The method removes a push at the release, by a release from rest, and the size of the ball, by measuring to its bottom. The bounce, the echo and the noise of the room are handled by the method, or not evaluated yet. (c) The click of the release travels 1.50 m down: it arrives $\qty{1.50}{m}/\qty{343}{m/s} = \qty{4.4}{ms}$ late, while the bang starts next to the phone. So the phone measures $t$ short by 4.4 ms in 0.553 s, which raises $g$ by 1.6 percent. It is a known correction, with an uncertainty from the distances.
:::

## Evaluating and combining

::: answer exr:bdg-thermometer
(c) 23.58 °C with $u_\mathrm{c} = \qty{0.059}{K}$; shares 72, 24 and 4 percent for the certificate, the bath and the scatter. (d) No.
:::

::: solution exr:bdg-thermometer
(a) $\theta = \bar{r} + C + \delta_\mathrm{b}$. (b) $u(\bar{r}) = \qty{0.035}{K}/\sqrt{10} = \qty{0.01107}{K}$, Type A with $\nu = 9$. $u(C) = \qty{0.10}{K}/2 = \qty{0.0500}{K}$, Type B. $u(\delta_\mathrm{b}) = \qty{0.05}{K}/\sqrt{3} = \qty{0.02887}{K}$, Type B. (c) $\theta$ = 23.58 °C, with $u_\mathrm{c} = \sqrt{0.01107^2 + 0.0500^2 + 0.02887^2}\ \mathrm{K} = \qty{0.0588}{K}$. The shares are 72 percent for the certificate, 24 percent for the bath and 4 percent for the scatter. (d) No. The scatter of 0.035 K spans several steps of 0.01 K, so the rounding is already in it. A line of $\qty{0.005}{K}/\sqrt{3} = \qty{0.0029}{K}$ would count it twice, though it would change $u_\mathrm{c}$ only to 0.0589 K.
:::

::: answer exr:bdg-bars
(a) 0.337 mm; 79.4, 12.7, 5.6 and 2.2 percent. (b) 0.55 mm, 63 percent too large. (c) 0.214 mm and 0.300 mm.
:::

::: solution exr:bdg-bars
(a) $u_\mathrm{c} = \sqrt{0.30^2 + 0.12^2 + 0.08^2 + 0.05^2}\ \mathrm{mm} = \qty{0.337}{mm}$. The shares are the squares divided by $u_\mathrm{c}^2$: 79.4, 12.7, 5.6 and 2.2 percent. (b) The plain sum is 0.55 mm, 63 percent above $u_\mathrm{c}$. (c) With the largest halved, $\sqrt{0.15^2 + 0.12^2 + 0.08^2 + 0.05^2}\ \mathrm{mm} = \qty{0.214}{mm}$. With the three smaller removed, 0.300 mm: three inputs, 21 percent of the variance, and only 11 percent of $u_\mathrm{c}$.
:::

::: answer exr:bdg-spring
(a) 1.190 g. (b) $k = \qty{11.734}{N/m}$, $u_\mathrm{c} = \qty{0.075}{N/m}$. (c) The mass of the phone. (d) By 0.240 N/m.
:::

::: solution exr:bdg-spring
(a) $u(m) = \sqrt{(0.5/\sqrt{3})^2 + (2/\sqrt{3})^2}\ \mathrm{g} = \qty{1.190}{g}$, from the step of the scale and its maximum permissible error. (b) $k = 4\pi^2 \times \qty{0.1952}{kg}/(\qty{0.8104}{s})^2 = \qty{11.734}{N/m}$. The steps give 0.0716 N/m for $m$, 0.0200 N/m for $m_\mathrm{s}$ and $-0.0116$ N/m for $T$, so $u_\mathrm{c}(k) = \qty{0.0752}{N/m}$. (c) The mass of the phone, with 90 percent of the variance, from the class of the scale. (d) Without the correction, $k = \qty{11.493}{N/m}$, lower by 0.240 N/m, more than three times $u_\mathrm{c}$. The correction stays.
:::

::: answer exr:bdg-curvature
(a) $+0.41$ and $-0.39$: close to linear. (b) $+0.03$ and $-0.01$: not linear. (c) A change of $+0.01$ both ways, and no contribution from the slope, which is zero.
:::

::: solution exr:bdg-curvature
(a) $2.1^2 - 2.0^2 = 0.41$ and $1.9^2 - 2.0^2 = -0.39$, against $2x\,u(x) = 0.40$. (b) $0.2^2 - 0.1^2 = 0.03$ and $0 - 0.1^2 = -0.01$: a factor of 3 apart, so the model is far from linear over the step. (c) Both steps give $+0.01$, since $y$ rises on both sides of $x = 0$. The slope is zero there, so the straight-line picture behind @eq:bdg-step fails. It sees neither the spread of $X^2$ nor the shift of its mean to 0.01. Chapter 6 adds the next term, and Chapter 11 simulates.
:::

## The dominant input

::: answer exr:bdg-many-lines
(a) The sampling. (b) The centre of mass. (c) The three correction factors, 0.063 m/s². (d) The temperature of the tape, the clock, the damping and the tides.
:::

::: solution exr:bdg-many-lines
(a) The sampling: it is already in the scatter of the runs (@sec:bdg-evaluating). (b) The centre of mass: the guess of $\pm 10$ mm gives 0.070 m/s². (c) The three corrections for the size of the phone, the amplitude and the air. Together they raise $g$ by 0.063 m/s², or 0.64 percent, ten times the student's $u_\mathrm{c}$; their uncertainties are missing too. (d) The lines below a tenth of $u_\mathrm{c}$: the temperature of the tape, the clock, the damping and the tides. Each can be one sentence with its number, "evaluated and found small".
:::

::: answer exr:bdg-improve-options
(a) 0.0181, 0.0128 and 0.0170 m/s². (b) No pair; all three give 0.0091 m/s². (c) The class is a small part of $u(d)$ and $u(\ell)$.
:::

::: solution exr:bdg-improve-options
(a) (i) The class gives $\qty{0.2}{mm}/\sqrt{3} = \qty{0.115}{mm}$ in place of 0.289 mm, so $u(\ell) = \qty{0.424}{mm}$ and $u(d) = \qty{1.230}{mm}$, and $u_\mathrm{c} = \qty{0.0181}{m/s^2}$. (ii) The balance line gives 0.289 mm in place of 1.155 mm, so $u(d) = \qty{0.577}{mm}$ and $u_\mathrm{c} = \qty{0.0128}{m/s^2}$. (iii) $u(r_\mathrm{g}^2)$ falls to a quarter, and $u_\mathrm{c} = \qty{0.0170}{m/s^2}$. (b) No pair does: the best, (ii) with (iii), gives 0.0102 m/s². All three give 0.0091 m/s², under the target. (c) The class is one of three terms of $u(d)$ and of $u(\ell)$, and not the largest of either.
:::

::: answer exr:bdg-length-choice
(a) As $1/L$ and as $1/L^2$. (b) 0.0332 m/s² at 0.5 m and 0.0098 m/s² at 1.5 m. (c) 1.5 m.
:::

::: solution exr:bdg-length-choice
(a) $d$ enters through $L$, so its contribution falls as $1/L$. $r_\mathrm{g}^2$ enters through $r_\mathrm{g}^2/L^2$, so its contribution falls as $1/L^2$. (b) For $L = \qty{0.5}{m}$, $u_\mathrm{c} = \qty{0.0332}{m/s^2}$, with $d$ at 0.0242 and $r_\mathrm{g}^2$ at 0.0202. For $L = \qty{1.5}{m}$, $u_\mathrm{c} = \qty{0.0098}{m/s^2}$, with $d$ at 0.0082 and $r_\mathrm{g}^2$ at 0.0023. (c) 1.5 m, close to the target. A longer pendulum needs a higher room and a longer tape, whose class grows with length. The terms that do not fall with $L$, the period, the amplitude and the air, set a floor.
:::

::: answer exr:bdg-fg5
(a) $1.13 \times 10^{-9}$ of $g$. (b) 10.30 nm/s². (c) 6.6 percent; removing them gains 3.3 percent.
:::

::: solution exr:bdg-fg5
(a) The squares add to 122 in units of (nm/s²)², and $u_\mathrm{c} = \qty{11.05}{nm/s^2}$, or $1.13 \times 10^{-9}$ of $g$. (b) $\sqrt{122 - 16}\ \mathrm{nm/s^2} = \qty{10.30}{nm/s^2}$. (c) 8 of 122, or 6.6 percent. Removing all eight would give 10.68 nm/s², a gain of 3.3 percent for eight separate efforts.
:::

## Corrections and the lab

::: hint exr:bdg-buoyancy
In (a), write the net downward force on the bob, of volume $V$, and divide it by the mass $\rho_\mathrm{p} V$. In (b), expand $1/(1 - x)$ for small $x$. In (c), find the density of the ball from its mass and its volume; the first neglected term is $(\rho_\mathrm{a}/\rho_\mathrm{p})^2$.
:::

::: hint exr:bdg-radius-gyration
In (a), use $T = 2\pi\sqrt{I/(MgL)}$ for a body that swings about a pivot at the distance $L$ from its centre of mass. In (b), multiply $T^2$ by $L$. In (d), $u(L^2) = 2L\,u(L)$.
:::

::: answer exr:bdg-lab-own
The answers depend on your phone.
:::

::: solution exr:bdg-lab-own
The answers depend on your phone. A share far from the simulated one usually has a cause in the set-up. A thick thread round a hook makes $\ell$ dominate. A phone with a heavy case moves the centre of mass and changes $r_\mathrm{g}^2$.
:::
