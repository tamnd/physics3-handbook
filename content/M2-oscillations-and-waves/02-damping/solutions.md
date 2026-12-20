---
title: Solutions
---

## Check yourself

::: answer chk:dmp-ready
1. $\omega_0 = \sqrt{k/m} = \sqrt{\qty{20}{N/m}/\qty{0.50}{kg}} = \qty{6.3}{rad/s}$, and $T = 2\pi/\omega_0 = \qty{0.99}{s}$.
2. $b = F/v$ has the unit $\unit{N}/(\unit{m/s}) = \unit{N s/m} = \unit{kg/s}$.
3. $e^{(-1 + 2i)t} = e^{-t}e^{2it} = e^{-t}(\cos 2t + i\sin 2t)$. Its real part is $e^{-t}\cos 2t$.
4. $y = y_0e^{-t/\tau}$, and $y = y_0/e$ at $t = \tau$.
:::

::: answer chk:dmp-decay
1. $0.90^5 = 0.59$.
2. $\mathrm{Re} = \rho vd/\eta = \qty{1.2}{kg/m^3} \times \qty{0.3}{m/s} \times \qty{0.02}{m}/\qty{1.8e-5}{Pa s} = 400$. This lies between the two laws. By the ratio of M1, Chapter 4, quadratic drag is $C_\mathrm{D}\mathrm{Re}/24 \approx 8$ times the linear drag, so the quadratic law is closer.
3. A larger fraction. The slope of $\ln A$ against the number of the swing is minus the fraction lost in each swing, and it grows as the swing slows. A pivot that rubs does this, because it takes about the same energy in each swing, whatever the amplitude.
:::

::: answer chk:dmp-equation
1. $\omega_0 = \sqrt{\qty{80}{N/m}/\qty{0.20}{kg}} = \qty{20}{rad/s}$, $\gamma = \qty{0.40}{kg/s}/\qty{0.20}{kg} = \qty{2.0}{1/s}$, and $\omega_\mathrm{d} = \sqrt{400 - 1}\,\unit{rad/s} = \qty{19.97}{rad/s}$.
2. $b$ has the unit kg/s and $m$ the unit kg, so $b/m$ has the unit $\unit{1/s}$.
3. The real part of the roots is $-\gamma/2 = \qty{-0.5}{1/s}$, so $\gamma = \qty{1.0}{1/s}$. The imaginary part is $\omega_\mathrm{d} = \qty{3.0}{rad/s}$. Then $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2/4} = \sqrt{9.25}\,\unit{rad/s} = \qty{3.04}{rad/s}$.
:::

::: answer chk:dmp-regimes
1. $b_\mathrm{c} = 2\sqrt{km} = 2\sqrt{\qty{50}{N/m} \times \qty{2.0}{kg}} = \qty{20}{kg/s}$.
2. $s_\pm = -13 \pm \sqrt{169 - 100} = -13 \pm \sqrt{69}$, so $s_+ = \qty{-4.7}{1/s}$ and $s_- = \qty{-21.3}{1/s}$. The slow rate is $\qty{4.7}{1/s}$, while $\omega_0^2/\gamma = \qty{3.8}{1/s}$. The rule is rough here, because $\gamma$ is only 2.6 times $\omega_0$.
3. Close it. A narrower channel gives more damping, and the slam is a sign of weak damping.
:::

::: answer chk:dmp-energy-q
1. $Q = \omega_0/\gamma = 200$, and $\tau = 1/\gamma = \qty{2.0}{s}$.
2. $Q \approx 2\pi E/\Delta E = 2\pi/0.01 = 630$.
3. $\Lambda = \ln(5.0/4.0) = 0.22$, and $Q \approx \pi/\Lambda = 14$.
:::

::: answer chk:dmp-friction-laws
1. The turning points fall by $\qty{1.4}{cm}$ in each half swing, so the next one is $\qty{7.8}{cm}$ from equilibrium, and $x_\mathrm{f} = \qty{1.4}{cm}/2 = \qty{0.7}{cm}$.
2. The first halving takes $t_1 = \qty{30}{s}$ and the second $2t_1 = \qty{60}{s}$, so it reaches a quarter after $\qty{90}{s}$.
3. Linear drag. Over a factor of 5 in amplitude, dry friction or quadratic drag would bend the line so much that the bend shows.
:::

## Problems

::: answer exr:dmp-swing-count
(a) $\Lambda = 0.051$ and $Q = 61$. (b) After about 14 swings (13.5). (c) 9.8 %.
:::

::: solution exr:dmp-swing-count
(a) Each swing keeps $0.950$ of the amplitude before it, so $\Lambda = \ln(1/0.950) = 0.0513$, and by @eq:dmp-log-decrement $Q \approx \pi/\Lambda = 61$.

(b) After $n$ swings the amplitude is $0.950^n$ of the start. It is $\tfrac12$ when $n = \ln 2/\Lambda = 13.5$.

(c) The energy goes as the square of the amplitude, so each swing keeps $0.950^2 = 0.9025$ of it and loses 9.8 %. @eq:dmp-q-energy gives $2\pi/Q = 10.3\,\%$, larger by about $\pi/Q$ of itself, as @sec:dmp-energy-q says.
:::

::: answer exr:dmp-units
(a) $b$: kg/s; $\gamma$: $\unit{1/s}$. (b) $Q$ has no unit. (c) $\sqrt{km}$ has the unit kg/s.
:::

::: solution exr:dmp-units
(a) Each term of @eq:dmp-equation is a force. So $b\dot{x}$ has the unit N, and $b$ has the unit $\unit{N}/(\unit{m/s}) = \unit{kg\,m\,s^{-2}}\,\unit{s/m} = \unit{kg/s}$. Then $\gamma = b/m$ has the unit $(\unit{kg/s})/\unit{kg} = \unit{1/s}$.

(b) $\omega_0$ has the unit rad/s, which is $\unit{1/s}$, since the radian is a ratio of two lengths. So $\omega_0/\gamma$ has no unit.

(c) $k$ has the unit $\unit{N/m} = \unit{kg/s^2}$, so $km$ has the unit $\unit{kg^2/s^2}$, and its square root has the unit kg/s, the unit of $b$. The factor 2 has no unit.
:::

::: answer exr:dmp-trace
(a) $x_0 = \qty{4.0}{cm}$; the fourth maximum is $\qty{1.40}{cm}$ at $t = \qty{2.00}{s}$; $T_\mathrm{d} = \qty{0.500}{s}$. (b) $\Lambda = 0.262$ and $Q = 12.0$. (c) $\gamma = \qty{1.05}{1/s}$.
:::

::: solution exr:dmp-trace
(a) The trace starts at its first maximum, $x_0 = \qty{4.0}{cm}$ at $t = 0$, since the mass starts from rest. The fourth maximum after it is at $t = \qty{2.00}{s}$, so $T_\mathrm{d} = \qty{2.00}{s}/4 = \qty{0.500}{s}$.

(b) Four periods multiply the amplitude by $e^{-4\Lambda}$, so
$$ \Lambda = \frac14\ln\frac{\qty{4.0}{cm}}{\qty{1.40}{cm}} = 0.262 , \qquad Q \approx \frac{\pi}{\Lambda} = 12.0 . $$
The ratio of the first and the fourth maxima uses more of the trace than the ratio of two neighbours, and it is more precise.

(c) By @eq:dmp-log-decrement, $\gamma = 2\Lambda/T_\mathrm{d} = 2 \times 0.262/\qty{0.500}{s} = \qty{1.05}{1/s}$.
:::

::: answer exr:dmp-roots
A: $\gamma = \qty{2.0}{1/s}$, $\omega_0 = \qty{6.1}{rad/s}$, weak damping, $Q = 3.0$. B: $\gamma = \qty{8.0}{1/s}$, $\omega_0 = \qty{4.0}{rad/s}$, critical damping, $Q = 0.50$. C: $\gamma = \qty{17}{1/s}$, $\omega_0 = \qty{4.0}{rad/s}$, strong damping, $Q = 0.24$.
:::

::: solution exr:dmp-roots
The characteristic equation is $(s - s_+)(s - s_-) = s^2 - (s_+ + s_-)s + s_+s_- = 0$, so $\gamma = -(s_+ + s_-)$ and $\omega_0^2 = s_+s_-$.

A: $s = (-1.0 \pm 6.0i)\,\unit{1/s}$, so $\gamma = \qty{2.0}{1/s}$ and $\omega_0^2 = 1 + 36 = \qty{37}{1/s^2}$, $\omega_0 = \qty{6.1}{rad/s}$. The roots are complex, so the damping is weak, and $Q = 6.08/2.0 = 3.0$.

B: the double root $\qty{-4.0}{1/s}$ gives $\gamma = \qty{8.0}{1/s}$ and $\omega_0 = \qty{4.0}{rad/s}$. Then $\gamma = 2\omega_0$: critical damping, with $Q = 0.50$.

C: $\gamma = 1 + 16 = \qty{17}{1/s}$ and $\omega_0^2 = 1 \times 16 = \qty{16}{1/s^2}$, so $\omega_0 = \qty{4.0}{rad/s}$. Then $\gamma > 2\omega_0$: strong damping, with $Q = 4.0/17 = 0.24$. The slow root, $\qty{-1.0}{1/s}$, is close to $-\omega_0^2/\gamma = \qty{-0.94}{1/s}$.
:::

::: answer exr:dmp-shift
$Q = 3.6$. The approximation gives $Q = 3.5$.
:::

::: solution exr:dmp-shift
The period is longer by the factor $\omega_0/\omega_\mathrm{d} = 1/\sqrt{1 - 1/4Q^2}$, since $\gamma/\omega_0 = 1/Q$. Set it to 1.010: $1 - 1/4Q^2 = 1/1.010^2 = 0.9803$, so $1/4Q^2 = 0.0197$ and $Q = 3.56$. @eq:dmp-shift says that the period is longer by about $1/8Q^2$. Setting this to 0.010 gives $Q = 3.54$, close to the exact value. Even with $Q$ as low as 4, the damping changes the period by less than 1 %.
:::

::: answer exr:dmp-critical-check
(a) $C = x_0$ and $D = v_0 + \omega_0x_0$. (b) See the solution. (c) At $t = 1/\omega_0$.
:::

::: solution exr:dmp-critical-check
(a) At $t = 0$, $x = C$, so $C = x_0$. The velocity is $\dot{x} = (D - \omega_0C - \omega_0Dt)e^{-\omega_0t}$, which is $D - \omega_0C$ at $t = 0$. So $D = v_0 + \omega_0x_0$.

(b) The exponential is never zero, so $x = 0$ only where $C + Dt = 0$, at $t = -x_0/D$. This time is positive only if $D < 0$, that is $v_0 < -\omega_0x_0$. So the motion crosses zero at most once, and only if it is thrown toward zero fast enough.

(c) $D = -2\omega_0x_0 + \omega_0x_0 = -\omega_0x_0$, so the door reaches the frame at $t = x_0/(\omega_0x_0) = 1/\omega_0$. Its velocity there is $D\,e^{-1} = -\omega_0x_0/e$, so it hits the frame. A door closer set to critical damping still slams a door that is pushed hard.
:::

::: answer exr:dmp-bounce
(a) Overshoot $0.25\,x_0$, $T_\mathrm{d} = \qty{0.90}{s}$. (b) $\gamma = \qty{6.2}{1/s}$, $\omega_0 = \qty{7.6}{rad/s}$, $b/b_\mathrm{c} = 0.40$. (c) $k = \qty{2.0e4}{N/m}$, $b = \qty{2.2e3}{kg/s}$. (d) No.
:::

::: solution exr:dmp-bounce
(a) The body dips to $-0.25\,x_0$ at $t = \qty{0.45}{s}$, half a period after the release, so $T_\mathrm{d} = \qty{0.90}{s}$.

(b) From rest the turning points come every half period, @sec:dmp-equation, and each is $e^{-\gamma T_\mathrm{d}/4}$ times the one before, with the sign reversed. So $e^{-\gamma T_\mathrm{d}/4} = 0.25$, and
$$ \gamma = \frac{4\ln 4}{T_\mathrm{d}} = \frac{5.55}{\qty{0.90}{s}} = \qty{6.2}{1/s} . $$
With $\omega_\mathrm{d} = 2\pi/T_\mathrm{d} = \qty{6.98}{rad/s}$, @eq:dmp-omega-d gives $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2/4} = \qty{7.6}{rad/s}$, and $b/b_\mathrm{c} = \gamma/2\omega_0 = 0.40$.

(c) $k = m\omega_0^2 = \qty{350}{kg} \times (\qty{7.63}{rad/s})^2 = \qty{2.0e4}{N/m}$ and $b = m\gamma = \qty{350}{kg} \times \qty{6.16}{1/s} = \qty{2.2e3}{kg/s}$.

(d) A damping ratio of 0.40 is above the 0.3 of a typical passenger car, and far above the 0.1 of a worn damper [@slaski2011]. The damper is good.
:::

::: answer exr:dmp-meter
(a) $\qty{0.46}{s}$. (b) $\gamma = \qty{20}{1/s}$, settling in $\qty{0.29}{s}$, which saves $\qty{0.18}{s}$. (c) See the hint.
:::

::: hint exr:dmp-meter
Use $\omega_0 = 2\pi f_0$ and the row for 2 % in the table of @sec:dmp-regimes. For (c), look at @fig:dmp-return-time a little to the left of the minimum. The damping of a real needle is not known exactly, and it changes as the oil warms.
:::

::: answer exr:dmp-cross
(a) and (b) See the hint. (c) Only $v_0 = -3\omega_0x_0$ crosses, at $t = 0.86/\omega_0$.
:::

::: hint exr:dmp-cross
Write $x = C_+e^{s_+t} + C_-e^{s_-t}$. Then $x = 0$ where $e^{(s_+ - s_-)t} = -C_-/C_+$, and the left side grows steadily from 1 at $t = 0$. Find $C_\pm$ from $x_0$ and $v_0$, and ask when $-C_-/C_+ > 1$. For $\gamma = 3\omega_0$ the roots are $-0.382\,\omega_0$ and $-2.618\,\omega_0$.
:::

::: answer exr:dmp-energy-rate
(a), (b) and (c): see the solution.
:::

::: solution exr:dmp-energy-rate
(a) The drag force is $-b\dot{x}$ and the velocity is $\dot{x}$, so its power is $(-b\dot{x})\dot{x} = -b\dot{x}^2$. This is @eq:dmp-energy-rate.

(b) With $\dot{x} = -\omega_0A\sin(\omega_0t - \varphi)$, the mean of $\sin^2$ over one cycle is $\tfrac12$, so the mean of $b\dot{x}^2$ is $\tfrac12 b\omega_0^2A^2$. With $\omega_0^2 = k/m$ this is $(b/m)\tfrac12 kA^2 = \gamma E$.

(c) In one period $T = 2\pi/\omega_0$ the energy lost is $\gamma E \times 2\pi/\omega_0 = 2\pi E/Q$, since $Q = \omega_0/\gamma$. This is @eq:dmp-q-energy.
:::

::: answer exr:dmp-tuning-fork
(a) $\gamma = \qty{0.69}{1/s}$, $\tau = \qty{1.4}{s}$, $Q = 4.0 \times 10^3$. (b) By a factor of 1000.
:::

::: solution exr:dmp-tuning-fork
(a) $e^{-\gamma t} = 10^{-6}$ at $t = \qty{20}{s}$, so $\gamma = \ln 10^6/\qty{20}{s} = 13.8/\qty{20}{s} = \qty{0.69}{1/s}$, and $\tau = 1/\gamma = \qty{1.4}{s}$. Then $Q = \omega_0/\gamma = 2\pi \times \qty{440}{Hz}/\qty{0.691}{1/s} = 4.0 \times 10^3$.

(b) The energy goes as the square of the amplitude, so the amplitude falls by $\sqrt{10^6} = 1000$.
:::

::: answer exr:dmp-ligo
(a) $\tau = \qty{6.4e5}{s} = 7.4$ days. (b) 5.1 days, about $2 \times 10^8$ cycles. (c) It loses only $3 \times 10^{-9}$ of its energy in each cycle.
:::

::: solution exr:dmp-ligo
(a) $\tau = Q/\omega_0 = 2 \times 10^9/(2\pi \times \qty{500}{Hz}) = \qty{6.4e5}{s}$. A day is $\qty{86400}{s}$, so $\tau = 7.4$ days.

(b) $e^{-t/\tau} = \tfrac12$ at $t = \tau\ln 2 = \qty{4.4e5}{s} = 5.1$ days. In that time the fibre makes $\qty{500}{Hz} \times \qty{4.4e5}{s} = 2.2 \times 10^8$ cycles.

(c) By @eq:dmp-q-energy the fibre loses only $2\pi/Q = 3 \times 10^{-9}$ of its energy in each cycle. The earthquake gave it energy in a few seconds, and the fibre needs days to give it away. For this reason the LIGO detectors damp the two lowest violin modes of each fibre on purpose while they observe [@cumming2020].
:::

::: answer exr:dmp-coulomb-record
(a) 8.0, 6.5, 5.1, 3.6, 2.1 and 0.64 cm, alternately on the two sides: each is \qty{1.47}{cm} below the one before. (b) $x_\mathrm{f} = \qty{0.74}{cm}$ and $\mu_k = 0.030$. (c) At $\qty{0.64}{cm}$ on the side opposite to the release, after five half swings, at $t = \qty{2.5}{s}$. (d) $T = \qty{0.99}{s}$.
:::

::: solution exr:dmp-coulomb-record
(a) The turning points read from the record are 8.0, 6.5, 5.1, 3.6, 2.1 and 0.64 cm from equilibrium. The differences are all close to \qty{1.47}{cm}, as @eq:dmp-coulomb-step predicts.

(b) Each half swing takes off $2x_\mathrm{f}$, so $x_\mathrm{f} = \qty{1.47}{cm}/2 = \qty{0.74}{cm}$. Then $F_\mathrm{f} = kx_\mathrm{f} = \qty{8.0}{N/m} \times \qty{0.0074}{m} = \qty{0.059}{N}$, and $\mu_k = F_\mathrm{f}/mg = \qty{0.059}{N}/(\qty{0.20}{kg} \times \const{g}) = 0.030$.

(c) The fifth turning point is \qty{0.64}{cm} from equilibrium, inside the dead zone $|x| \le \qty{0.74}{cm}$, so the block stops there. After an odd number of half swings it is on the side opposite to the release. Each half swing takes $T/2$, so it stops at $t = 2.5T = \qty{2.5}{s}$.

(d) Dry friction does not change the period, so $T = 2\pi\sqrt{m/k} = 2\pi\sqrt{\qty{0.20}{kg}/\qty{8.0}{N/m}} = \qty{0.99}{s}$. On the record, five half swings take \qty{2.5}{s}.
:::

::: answer exr:dmp-which-law
(a) Record 1: dry friction. Record 2: quadratic drag. Record 3: linear drag. (b) Record 1 loses $\qty{2.0}{mm}$ per second; record 2 has $\kappa = \qty{0.50}{1/(m s)}$; record 3 has $\gamma = \qty{0.071}{1/s}$. (c) Record 1, at about \qty{50}{s}.
:::

::: solution exr:dmp-which-law
(a) Record 1 falls by \qty{20}{mm} in each \qty{10}{s}, the same amount, so it is straight on a plot of $A$: dry friction. Record 3 keeps 0.70 of its amplitude in each \qty{10}{s}, the same fraction, so $\ln A$ is straight: linear drag. For record 2, $1/A$ is 10.0, 15.0, 20.0, 25.0 and 30.0 per metre, a straight line: quadratic drag.

(b) Record 1: $\mathrm{d}A/\mathrm{d}t = \qty{-20}{mm}/\qty{10}{s} = \qty{-2.0}{mm/s}$. Record 2: by @eq:dmp-quadratic-envelope, $\kappa$ is the slope of $1/A$, $\kappa = (\qty{5.0}{1/m})/\qty{10}{s} = \qty{0.50}{1/(m s)}$. Record 3: $e^{-\gamma \times \qty{10}{s}/2} = 0.70$, so $\gamma = 2\ln(1/0.70)/\qty{10}{s} = \qty{0.071}{1/s}$.

(c) Only dry friction stops in a finite time. At \qty{2.0}{mm/s} record 1 reaches its dead zone at about \qty{50}{s}. The other two go on getting smaller forever; after a minute record 2 is at \qty{25}{mm} and record 3 at \qty{12}{mm}.
:::

::: answer exr:dmp-quadratic-halving
(a) See the solution. (b) \qty{510}{s}, and then a further \qty{1030}{s}. (c) \qty{630}{s} for each halving. Quadratic drag wins at large amplitude, and linear drag at small.
:::

::: solution exr:dmp-quadratic-halving
(a) By @eq:dmp-quadratic-envelope, $1/A$ grows by $\kappa$ each second. To go from $A$ to $A/2$, $1/A$ must grow by $1/A$, which takes the time $1/(\kappa A)$. The first halving, from $A_0$, takes $t_1 = 1/(\kappa A_0)$. The next starts from $A_0/2$ and takes $2t_1$, the next $4t_1$, and so on.

(b) $t_1 = 1/(\qty{0.013}{1/(m s)} \times \qty{0.15}{m}) = \qty{510}{s}$. The next halving, to \qty{3.75}{cm}, takes $2t_1 = \qty{1030}{s}$.

(c) The linear loss makes $A$ fall as $e^{-\gamma t/2}$, so each halving takes $\ln 2/(\gamma/2) = 0.693/\qty{0.0011}{1/s} = \qty{630}{s}$, whatever the amplitude. At \qty{15}{cm} the quadratic loss halves the amplitude sooner, so it wins. The two rates are equal where $\kappa A = \gamma/2$, at $A = \qty{8.5}{cm}$. Below that the linear loss wins.
:::

::: answer exr:dmp-coulomb-period
(a), (b) and (c): see the solution.
:::

::: solution exr:dmp-coulomb-period
(a) During a half swing the friction has a fixed direction, and @eq:dmp-coulomb-force is the equation of the free oscillator about the centre $\pm x_\mathrm{f}$. The block goes from rest at one turning point to rest at the next, half a cycle of that oscillator, which takes $\pi/\omega_0$ for any amplitude.

(b) By @eq:dmp-coulomb-step each half swing takes $2F_\mathrm{f}/k$ off the turning point in a time $\pi/\omega_0$. The turning points on each side therefore fall at the rate $(2F_\mathrm{f}/k)/(\pi/\omega_0) = 2F_\mathrm{f}\omega_0/\pi k$, and they lie on two lines with the slopes $\mp 2F_\mathrm{f}\omega_0/\pi k$, one above and one below the axis.

(c) In one cycle the block slides about $4A$, and the friction takes $4F_\mathrm{f}A$. With $E = \tfrac12 kA^2$ and $x_\mathrm{f} = F_\mathrm{f}/k$, $2\pi E/\Delta E = 2\pi \times \tfrac12 kA^2/(4kx_\mathrm{f}A) = \pi A/4x_\mathrm{f}$. It grows with the amplitude, as @sec:dmp-friction-laws found.
:::

::: answer exr:dmp-heavy-light
$Q \approx 16$; it swings for about 30 s.
:::

::: solution exr:dmp-heavy-light
The same drag on a body of mass $m$ gives the damping rate $b/m$, or $\kappa = 4B\omega_0/3\pi m$ for quadratic drag. The two bottles have the same $\omega_0$, because a pendulum's period does not depend on its mass. So $Q$ goes as $m$, and the empty bottle has $Q \approx 620 \times \qty{0.025}{kg}/\qty{0.95}{kg} \approx 16$. In $Q$ cycles the amplitude falls to $e^{-\pi} = 4$ percent (@sec:dmp-energy-q), so it swings for about 16 periods of \qty{2.0}{s}, half a minute. This is the estimate of @mis:dmp-heavy-bob.
:::

::: answer exr:dmp-lab-q
(a) $\Lambda = 0.00499$ and $Q = 630$, with an error of about 13. (b) $Q = 566$ from swings 0 and 50, and 709 from swings 50 and 100. (c) See the solution.
:::

::: solution exr:dmp-lab-q
(a) $\Lambda = \ln(150.7/91.5)/100 = 0.00499$, and $Q = \pi/\Lambda = 630$. The error of $\ln A$ is $0.8/A$, so the error of the difference of the two logarithms is $\sqrt{(0.8/150.7)^2 + (0.8/91.5)^2} = 0.0102$. Divided by 100 swings, $\Lambda$ has the error 0.00010, 2 percent, and $Q$ the error 13.

(b) Swings 0 and 50: $\Lambda = \ln(150.7/114.2)/50 = 0.00555$ and $Q = 566$. Swings 50 and 100: $\Lambda = \ln(114.2/91.5)/50 = 0.00443$ and $Q = 709$. Their errors are 3 and 5 percent.

(c) The value from the two ends agrees with the fit, $Q \approx 620$, within its error. The two halves differ by far more than their errors, as the fit of the two halves did in @sec:dmp-decay-lab, where it gave 573 and 663. Two points use only two of the 101 readings, so they are less precise than the fit. They also hide the shape: a single pair of points always lies on some straight line, and only the points in between can show the bow.
:::

::: answer exr:dmp-lab-water-period
(a) $m_\mathrm{a} = \qty{0.34}{kg}$, or $0.68\,\rho V$, between the sphere, 0.5, and the long cylinder, 1. (b) About \qty{2.32}{s}. (c) See the hint.
:::

::: hint exr:dmp-lab-water-period
Solve @eq:dmp-lab-period for $m_\mathrm{a}$, with $\rho V = \qty{0.50}{kg}$. In (b) the added mass stays the same, because it depends on the shape and the volume of the bottle and not on what is inside it. In (c) compare $m_\mathrm{a}$ and $\rho V$ with $m$ in @eq:dmp-lab-period, and remember that air is 800 times less dense than water.
:::

::: answer exr:dmp-lab-mixed
(a) See the hint. (b) The line $\Lambda \approx 0.0013 + (\qty{3.1e-5}{1/mm})\bar{A}$ gives $\gamma/2 \approx \qty{0.0007}{1/s}$ and $\kappa \approx \qty{0.016}{1/(m s)}$, with standard errors of about $\qty{0.0004}{1/s}$ and $\qty{0.003}{1/(m s)}$. (c) $C_\mathrm{D} \approx 1.4 \pm 0.3$, within the errors of the value 1.2 from the two halves.
:::

::: hint exr:dmp-lab-mixed
Over a block of swings the amplitude changes little, so the rate of decay $\gamma/2 + \kappa A$ is nearly that at $\bar{A}$, and the decrement of one swing is that rate times $T$. The intercept of the line at $\bar{A} = 0$ gives $\gamma T/2$ and its slope gives $\kappa T$. For the errors, notice how far the line must be drawn back to reach $\bar{A} = 0$, and how small the range of $\bar{A}$ is.
:::
