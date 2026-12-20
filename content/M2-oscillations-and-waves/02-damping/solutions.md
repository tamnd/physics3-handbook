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
