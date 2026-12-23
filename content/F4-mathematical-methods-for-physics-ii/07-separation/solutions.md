---
title: Solutions
---

## Check yourself

::: answer chk:sep-ready
1. $\int_0^{2\pi} \sin^2 x\,\mathrm{d}x = \pi$ and $\int_0^{2\pi} \sin x\,\sin 2x\,\mathrm{d}x = 0$.
2. The square wave has the mean square $1$, and the first harmonic has $(4/\pi)^2/2 = 8/\pi^2$, so it carries \qty{81.06}{\%} of the power.
3. $f_1 = \qty{420}{m/s}/(2\times\qty{0.65}{m}) = \qty{323.08}{Hz}$, then \qty{646.15}{Hz} and \qty{969.23}{Hz}.
4. $\partial T/\partial t = -4e^{-4t}\sin 2x$ and $\partial^2 T/\partial x^2 = -4e^{-4t}\sin 2x$. They are equal, so $D = 1$.
5. No heat crosses the foam, so $\partial T/\partial x = 0$ there.
:::

::: answer chk:sep-modes
1. $\partial T/\partial t = -\lambda T$ and $\partial^2 T/\partial x^2 = -(2\pi/L)^2 T$, so $\partial T/\partial t = D\,\partial^2 T/\partial x^2$ when $\lambda = 4\pi^2 D/L^2$. It is zero at $x = 0$, $L/2$ and $L$ at every time.
2. $\tau_4 = \tau_1/16 = \qty{3.75}{s}$.
3. $\tau_1$ grows as $L^2$, so the slowest mode is four times slower.
:::

::: answer chk:sep-series
1. $L/2$ and $0$.
2. $b_1 = \qty{10}{K}$ and $b_4 = \qty{2}{K}$; all the others are zero. The weights of a sum of modes are read off, since @eq:sep-coefficients picks out each one.
3. The even modes are odd about the middle, and the tent is even, so their overlap is zero. Every start that is symmetric about the middle has zero even weights.
:::

::: answer chk:sep-ends
1. $T_\mathrm{s} = \qty{10}{°C} + \qty{20}{K}\,x/L$. The transient is zero at both ends.
2. The mean of the start, $\tfrac{1}{4}\times\qty{30}{°C} + \tfrac{3}{4}\times\qty{10}{°C} = \qty{15}{°C}$.
3. The rod with both ends held, by a factor of $4$: its slowest mode has $\tau_1 = L^2/(\pi^2 D)$, and the rod with one end insulated has $4L^2/(\pi^2 D)$.
:::

::: answer chk:sep-string
1. $f_1 = \qty{420}{m/s}/(2\times\qty{0.65}{m}) = \qty{323.08}{Hz}$, and $f_4 = 4f_1 = \qty{1292.3}{Hz}$.
2. At a node of the third mode: $L/3$ or $2L/3$.
3. $E_n$ goes as $\omega_n^2 A_n^2$, so the ratio is $(1/2)^2\times 2^2 = 1$. The energies are equal.
:::

## Exercises

::: answer exr:sep-predict-check
(a) $\tau_6 = \qty{2.5874}{s}$. The factors are $0.89820$ and $0.020964$. (b) \qty{17.964}{K} and \qty{0.0839}{K}; shape 2. (c) After \qty{11.915}{s}. (d) Each mode keeps its place and only shrinks, and the ends stay at \qty{0}{°C}.
:::

::: solution exr:sep-predict-check
(a) By @eq:sep-rates, $\tau_6 = \tau_1/36 = \qty{93.145}{s}/36 = \qty{2.5874}{s}$. In \qty{10}{s} the first mode falls by $e^{-10/93.145} = 0.89820$, and the sixth by $e^{-10/2.5874} = 0.020964$.

(b) The hump is $\qty{20}{K}\times0.89820 = \qty{17.964}{K}$ high, and the ripple $\qty{4}{K}\times0.020964 = \qty{0.0839}{K}$, too small to see. That is shape 2. Shape 1 shrinks both by the same factor, which would need equal rates, and shape 3 keeps the fast mode and loses the slow one.

(c) The ripple falls to \qty{1}{\%} when $e^{-t/\tau_6} = 0.01$, at $t = \tau_6\ln 100 = \qty{2.5874}{s}\times4.6052 = \qty{11.915}{s}$.

(d) Each term of @eq:sep-general keeps its shape $\sin(n\pi x/L)$ and only changes its height. A sum of such terms cannot move along the rod. Shape 4 also has a hot end, while the ends are held at \qty{0}{°C}.
:::

::: answer exr:sep-copper-rod
(a) $\tau_1 = \qty{34.938}{s}$ and $\tau_2 = \qty{8.7346}{s}$. (b) \qty{160.90}{s}. (c) By $2.666$: the length gives $2.25$ and the metal $1.185$.
:::

::: solution exr:sep-copper-rod
(a) $\tau_1 = L^2/(\pi^2 D) = (\qty{0.20}{m})^2/(\pi^2\times\qty{1.16e-4}{m^2/s}) = \qty{34.938}{s}$, and $\tau_2 = \tau_1/4 = \qty{8.7346}{s}$.

(b) $t = \tau_1\ln 100 = \qty{34.938}{s}\times4.6052 = \qty{160.90}{s}$.

(c) $\qty{93.145}{s}/\qty{34.938}{s} = 2.666$. The time goes as $L^2/D$. The length gives $(30/20)^2 = 2.25$, and the metal gives $\qty{1.16e-4}{m^2/s}/\qty{9.79e-5}{m^2/s} = 1.185$. The length matters more.
:::

::: answer exr:sep-mode-check
(a) $A + B = 0$ and $A e^{kL} + B e^{-kL} = 0$ give $A(e^{kL} - e^{-kL}) = 0$, so $A = B = 0$. (b) Both sides of the heat equation equal $-\lambda_n T_n$. (c) Integrate by parts once. (d) Both sides are $-\lambda_n L\,e^{-2\lambda_n t}$.
:::

::: solution exr:sep-mode-check
(a) $X(0) = A + B = 0$, so $B = -A$. Then $X(L) = A(e^{kL} - e^{-kL}) = 2A\sinh kL$. For $k > 0$ and $L > 0$ the factor $\sinh kL$ is positive, so $A = 0$ and $B = 0$.

(b) $\partial T_n/\partial t = -\lambda_n T_n$, and $\partial^2 T_n/\partial x^2 = -(n\pi/L)^2 T_n$. With $\lambda_n = D(n\pi/L)^2$ the two sides agree. The sine is zero at $x = 0$ and, since $\sin n\pi = 0$, at $x = L$.

(c) $\dfrac{\mathrm{d}}{\mathrm{d}t}\displaystyle\int_0^L T^2\,\mathrm{d}x = 2\int_0^L T\,\frac{\partial T}{\partial t}\,\mathrm{d}x = 2D\int_0^L T\,\frac{\partial^2 T}{\partial x^2}\,\mathrm{d}x$. Integrate by parts: the boundary term $2D\,[T\,\partial T/\partial x]_0^L$ is zero because $T = 0$ at both ends. What is left is $-2D\int_0^L (\partial T/\partial x)^2\,\mathrm{d}x$, which is never positive. So the squared profile can only shrink, and the start fixes the solution.

(d) For $T = \sin(n\pi x/L)\,e^{-\lambda_n t}$ the left side is $\dfrac{\mathrm{d}}{\mathrm{d}t}\bigl(\tfrac{L}{2}e^{-2\lambda_n t}\bigr) = -\lambda_n L\,e^{-2\lambda_n t}$. The right side is $-2D(n\pi/L)^2\,\tfrac{L}{2}\,e^{-2\lambda_n t} = -\lambda_n L\,e^{-2\lambda_n t}$.
:::

::: answer exr:sep-decay-plot
(a) $\tau_1 = \qty{253.30}{s}$ and $\tau_3 = \qty{28.145}{s}$. (b) The fit gives $\tau_1 = \qty{252.99}{s}$ and $D = \qty{4.005e-6}{m^2/s}$. (c) The line starts at \qty{32.47}{K}, against $8u_0/\pi^2 = \qty{32.423}{K}$. (d) The higher modes add to the middle at first.
:::

::: solution exr:sep-decay-plot
(a) $\tau_1 = (\qty{0.10}{m})^2/(\pi^2\times\qty{4.0e-6}{m^2/s}) = \qty{253.30}{s}$, and $\tau_3 = \tau_1/9 = \qty{28.145}{s}$.

(b) The eleven readings from \qty{300}{s} to \qty{900}{s} give, by least squares, the slope $-1/\qty{252.99}{s}$ of $\ln T$. So $\tau_1 = \qty{252.99}{s}$, and $D = L^2/(\pi^2\tau_1) = \qty{4.005e-6}{m^2/s}$, within \qty{0.12}{\%} of the true value. The rounding of the readings to \qty{0.1}{K} causes the small error.

(c) The line gives $e^{\text{intercept}} = \qty{32.47}{K}$ at $t = 0$. The first mode of @eq:sep-tent starts with $b_1 = 8u_0/\pi^2 = 8\times\qty{40}{K}/\pi^2 = \qty{32.423}{K}$.

(d) At the middle all the odd modes add with the sign $+$, because $\sin(n\pi/2)$ and the sign of $b_n$ change together. So early readings lie above the first mode. After \qty{5}{min} the third mode keeps $e^{-300/28.145} = 2.4\times10^{-5}$ of its start, and the readings follow only the first mode. Only those points have the slope $-1/\tau_1$.
:::

::: answer exr:sep-orthogonality
(a) $0$. (b) The same product rule gives the three cases. (c) $2L/(3\pi) = 0.212L$. On half the rod the cosines no longer run over whole periods.
:::

::: solution exr:sep-orthogonality
(a) $\sin a\sin b = \tfrac{1}{2}[\cos(a - b) - \cos(a + b)]$ turns the integral into $\tfrac{1}{2}\int_0^L [\cos(\pi x/L) - \cos(3\pi x/L)]\,\mathrm{d}x$. Each cosine runs over whole half periods and ends at $\sin\pi = \sin 3\pi = 0$, so the integral is $0$.

(b) $\cos a\cos b = \tfrac{1}{2}[\cos(a - b) + \cos(a + b)]$. For $m \ne n$ both cosines integrate to zero over the rod. For $m = n \ge 1$ the first one is $1$ and gives $L/2$, and the second gives $0$. For $m = n = 0$ the integrand is $1$ and the integral is $L$.

(c) $\tfrac{1}{2}\int_0^{L/2}[\cos(\pi x/L) - \cos(3\pi x/L)]\,\mathrm{d}x = \tfrac{1}{2}\bigl[\tfrac{L}{\pi}\sin\tfrac{\pi}{2} - \tfrac{L}{3\pi}\sin\tfrac{3\pi}{2}\bigr] = \tfrac{1}{2}\bigl(\tfrac{L}{\pi} + \tfrac{L}{3\pi}\bigr) = \dfrac{2L}{3\pi} = 0.212L$. Orthogonality needs the whole interval on which the modes meet the end conditions. On half the rod the areas above and below the axis no longer cancel.
:::

::: answer exr:sep-block
(a) $b_1 = \qty{25.465}{K}$, $b_3 = \qty{8.4883}{K}$ and $b_5 = \qty{5.0930}{K}$. (b) \qty{19.972}{°C}, \qty{17.987}{°C} and \qty{13.346}{°C}; the first mode by itself gives \qty{22.873}{°C}, \qty{18.453}{°C} and \qty{13.372}{°C}. (c) After \qty{301.54}{s}. (d) The overshoot of a jump stays near \qty{9}{\%} of the jump; the factor $e^{-n^2 t/\tau_1}$ removes the modes that make it.
:::

::: solution exr:sep-block
(a) $b_n = \dfrac{2}{L}\displaystyle\int_0^L \qty{20}{K}\,\sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{\qty{40}{K}}{n\pi}\,(1 - \cos n\pi)$. This is $\qty{80}{K}/(n\pi)$ for odd $n$ and $0$ for even $n$. So $b_1 = \qty{25.465}{K}$, $b_3 = \qty{8.4883}{K}$ and $b_5 = \qty{5.0930}{K}$.

(b) At the middle $\sin(n\pi/2) = \pm1$, so $T(L/2, t) = \sum_{n\ \text{odd}} (\pm1)\,b_n e^{-n^2 t/\tau_1}$. Summed to $n = 4000$, it gives \qty{19.972}{°C} at \qty{10}{s}, \qty{17.987}{°C} at \qty{30}{s} and \qty{13.346}{°C} at \qty{60}{s}. The first mode by itself, $\qty{25.465}{K}\,e^{-t/\tau_1}$, gives \qty{22.873}{°C}, \qty{18.453}{°C} and \qty{13.372}{°C}. It is \qty{2.9}{K} off after \qty{10}{s}, when the cold has not yet reached the middle, and only \qty{0.03}{K} off after a minute.

(c) Only the first mode is left, so $\qty{25.465}{K}\,e^{-t/\tau_1} = \qty{1}{K}$ gives $t = \tau_1\ln 25.465 = \qty{301.54}{s}$. The insulated rod of @ex:sep-even took the same time, because its weight $a_1$ and its rate are the same.

(d) The start jumps from \qty{20}{°C} to \qty{0}{°C} at each end, and the odd extension jumps by \qty{40}{K}. A partial sum overshoots by about \qty{9}{\%} of the jump, \qty{3.6}{K}, however many terms it has. More terms only squeeze the overshoot closer to the end, as in F3, Chapter 14. The overshoot is made of the high modes. After one second the mode $n = 49$ keeps the factor $e^{-49^2/93.145} = 6\times10^{-12}$, and the profile is smooth.
:::

::: answer exr:sep-half
(a) $b_1$ to $b_8$ are \qty{25.465}{K}, \qty{25.465}{K}, \qty{8.4883}{K}, $0$, \qty{5.0930}{K}, \qty{8.4883}{K}, \qty{3.6378}{K} and $0$. (b) The modes $n = 4, 8, 12, \dots$ (c) After \qty{142.98}{s}. (d) The second mode tilts the hump to the left and dies four times as fast as the first. The hottest point ends at the middle.
:::

::: solution exr:sep-half
(a) $b_n = \dfrac{2}{L}\displaystyle\int_0^{L/2} \qty{40}{K}\,\sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{\qty{80}{K}}{n\pi}\Bigl(1 - \cos\frac{n\pi}{2}\Bigr)$. The factor in brackets is $1$, $2$, $1$, $0$ for $n = 1, 2, 3, 4$ and then repeats. So $b_1 = \qty{25.465}{K}$, $b_2 = \qty{25.465}{K}$, $b_3 = \qty{8.4883}{K}$, $b_4 = 0$, $b_5 = \qty{5.0930}{K}$, $b_6 = \qty{8.4883}{K}$, $b_7 = \qty{3.6378}{K}$ and $b_8 = 0$.

(b) For $n = 4, 8, 12, \dots$ the mode has whole waves on the left half. Its overlap with the hot half is zero.

(c) The ratio of the second mode to the first is $e^{-(4 - 1)t/\tau_1}$. It is $0.01$ at $t = \tau_1\ln 100/3 = \qty{93.145}{s}\times4.6052/3 = \qty{142.98}{s}$.

(d) The first mode is centred, and the second is positive on the left half and negative on the right. Together they make a hump leaning to the left. The second mode dies four times as fast, so the lean fades. The hottest point moves toward the middle: \qty{14.85}{cm} after \qty{150}{s} and \qty{15.0}{cm} after \qty{300}{s}. There the rod is a single sine arch, \qty{1.02}{K} high, with its top at $L/2$.
:::

::: answer exr:sep-steady-check
(a) $b_1 = \qty{-38.197}{K}$, $b_2 = \qty{31.831}{K}$ and $b_3 = \qty{-12.732}{K}$. (b) \qty{48.47}{°C}; $\sin\pi = 0$. (c) The heat has spread only about \qty{4.4}{cm} from each end. (d) \qty{7.90}{W}.
:::

::: solution exr:sep-steady-check
(a) For $n = 1$: $\qty{80}{K}/\pi - \qty{200}{K}/\pi = \qty{-38.197}{K}$. For $n = 2$: $0 + \qty{200}{K}/(2\pi) = \qty{31.831}{K}$. For $n = 3$: $\qty{80}{K}/(3\pi) - \qty{200}{K}/(3\pi) = \qty{-12.732}{K}$.

(b) At the middle $\sin(\pi/2) = 1$ and $\sin(3\pi/2) = -1$. So $T = \qty{50}{°C} - \qty{38.197}{K}\,e^{-300/93.145} + \qty{12.732}{K}\,e^{-2700/93.145} = \qty{50}{°C} - \qty{1.526}{K} = \qty{48.47}{°C}$. The third term is only \qty{3e-12}{K}. The second mode has a node at the middle, since $\sin\pi = 0$.

(c) $\sqrt{2Dt} = \sqrt{2\times\qty{9.79e-5}{m^2/s}\times\qty{10}{s}} = \qty{4.4}{cm}$. The changes at the ends have not yet reached the middle, \qty{15}{cm} away. In the series this shows as a cancellation among many modes.

(d) By Fourier's law the flux is $k\,\Delta T/L = \qty{237}{W/(m.K)}\times\qty{100}{K}/\qty{0.30}{m} = \qty{7.90e4}{W/m^2}$. Through \qty{1.0}{cm^2} that is \qty{7.90}{W}.
:::

::: answer exr:sep-ends-cosine
(a) $a_1$ to $a_5$ are \qty{9.0032}{K}, \qty{6.3662}{K}, \qty{3.0011}{K}, $0$ and \qty{-1.8006}{K}. (b) Far end: \qty{10.747}{°C}, \qty{12.554}{°C} and \qty{14.641}{°C}. Near end: \qty{20.221}{°C}, \qty{17.519}{°C} and \qty{15.359}{°C}. (c) After \qty{269.26}{s}. (d) The fourth cosine runs over half a period on the hot quarter, where its areas cancel.
:::

::: solution exr:sep-ends-cosine
(a) The mean is $a_0 = \qty{10}{°C} + \tfrac{1}{4}\times\qty{20}{K} = \qty{15}{°C}$. The start is \qty{10}{°C} plus \qty{20}{K} on the first quarter. The constant has no cosine weights, so $a_n = \dfrac{2}{L}\displaystyle\int_0^{L/4} \qty{20}{K}\,\cos\frac{n\pi x}{L}\,\mathrm{d}x = \frac{\qty{40}{K}}{n\pi}\,\sin\frac{n\pi}{4}$. This gives $a_1 = \qty{9.0032}{K}$, $a_2 = \qty{6.3662}{K}$, $a_3 = \qty{3.0011}{K}$, $a_4 = 0$ and $a_5 = \qty{-1.8006}{K}$.

(b) At $x = L$ the cosines are $(-1)^n$, and at $x = 0$ they are $1$. With $\tau_n = \tau_1/n^2$ and 400 terms, the far end reads \qty{10.747}{°C} after \qty{60}{s}, \qty{12.554}{°C} after \qty{120}{s} and \qty{14.641}{°C} after \qty{300}{s}. The near end reads \qty{20.221}{°C}, \qty{17.519}{°C} and \qty{15.359}{°C}. The two ends close in on \qty{15}{°C} from both sides.

(c) Late on, the far end is $\qty{15}{°C} - \qty{9.0032}{K}\,e^{-t/\tau_1}$. The gap is \qty{0.5}{K} at $t = \tau_1\ln(9.0032/0.5) = \qty{93.145}{s}\times2.89072 = \qty{269.26}{s}$. The full series gives \qty{14.5003}{°C} at \qty{269.3}{s}, so the other modes are gone.

(d) $\sin(4\pi/4) = \sin\pi = 0$. The fourth cosine runs over half a period on the hot quarter, from $1$ down to $-1$, so its overlap with the hot part is zero.
:::

::: answer exr:sep-sensors
(a) $\tau_1 = \qty{218.36}{s}$ and $\tau_2 = \qty{24.263}{s}$. (b) After \qty{907.0}{s}. (c) $\tau_1 = \qty{221.4}{s}$ and $D = \qty{1.144e-4}{m^2/s}$. (d) $\tau_1 = \qty{384.67}{s}$; at the start all the modes count, and they cancel part of the gap.
:::

::: solution exr:sep-sensors
(a) $\tau_1 = 4L^2/(\pi^2 D) = 4\times(\qty{0.25}{m})^2/(\pi^2\times\qty{1.16e-4}{m^2/s}) = \qty{218.36}{s}$, and $\tau_2 = \tau_1/9 = \qty{24.263}{s}$.

(b) Late on, the gap at the top is $(\qty{200}{K}/\pi)\,e^{-t/\tau_1}$. It reaches \qty{1}{K} at $t = \tau_1\ln 63.662 = \qty{218.36}{s}\times4.1536 = \qty{907.0}{s}$, about \qty{15}{min}.

(c) The gaps are $\qty{70}{°C} - \qty{57.8}{°C} = \qty{12.2}{K}$ at \qty{6}{min} and $\qty{70}{°C} - \qty{67.6}{°C} = \qty{2.4}{K}$ at \qty{12}{min}. Their ratio is $e^{\qty{360}{s}/\tau_1}$, so $\tau_1 = \qty{360}{s}/\ln(12.2/2.4) = \qty{221.4}{s}$. Then $D = 4L^2/(\pi^2\tau_1) = \qty{1.144e-4}{m^2/s}$, \qty{1.4}{\%} low. The readings to \qty{0.1}{K} cause this: the gap of \qty{2.4}{K} is uncertain by \qty{2}{\%}.

(d) The gaps are \qty{50}{K} and \qty{36.6}{K}, so $\tau_1 = \qty{120}{s}/\ln(50/36.6) = \qty{384.67}{s}$, far too long. At the start the first mode by itself would give a gap of $\qty{200}{K}/\pi = \qty{63.662}{K}$ at the top. The higher modes, with signs that alternate there, cancel \qty{13.7}{K} of it, and they die within the first two minutes. At \qty{2}{min} the second mode keeps $e^{-120/24.263} = 0.0071$ of its weight, \qty{0.15}{K} at the top, so from then on the readings follow the first mode.
:::

::: hint exr:sep-mixed-ends
Put $x = 0$ at the left end. The transient starts as $T(x, 0) - T_\mathrm{s}(x) = -\qty{20}{K}\,x/L$. Integrate $x\sin(n\pi x/L)$ by parts once. At the middle only the odd modes count. For (d), the heat raises the mean temperature of the rod.
:::

::: answer exr:sep-mixed-ends
(a) $T_\mathrm{s} = \qty{10}{°C} + \qty{20}{K}\,x/L$, and the transient starts as $-\qty{20}{K}\,x/L$. (b) $b_1 = \qty{-12.732}{K}$, $b_2 = \qty{6.3662}{K}$ and $b_3 = \qty{-4.2441}{K}$. (c) \qty{10.682}{°C}, \qty{16.777}{°C} and \qty{19.184}{°C}; within \qty{0.1}{K} of \qty{20}{°C} after \qty{1058.4}{s}. (d) \qty{1724.8}{J}.
:::

::: solution exr:sep-mixed-ends
(a) The steady line runs from \qty{10}{°C} to \qty{30}{°C}, $T_\mathrm{s} = \qty{10}{°C} + \qty{20}{K}\,x/L$. The rod starts at \qty{10}{°C}, so the transient starts as $w(x, 0) = -\qty{20}{K}\,x/L$. It is zero at both ends for $t > 0$.

(b) $\displaystyle\int_0^L x\sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{L^2}{n\pi}(-1)^{n+1}$. So $b_n = \dfrac{2}{L}\times\Bigl(-\dfrac{\qty{20}{K}}{L}\Bigr)\times\dfrac{L^2}{n\pi}(-1)^{n+1} = \dfrac{\qty{40}{K}\,(-1)^n}{n\pi}$. This gives $b_1 = \qty{-12.732}{K}$, $b_2 = \qty{6.3662}{K}$ and $b_3 = \qty{-4.2441}{K}$.

(c) The rod has $\tau_1 = (\qty{0.50}{m})^2/(\pi^2\times\qty{1.16e-4}{m^2/s}) = \qty{218.36}{s}$. At the middle $T_\mathrm{s} = \qty{20}{°C}$, and the series gives \qty{10.682}{°C} after \qty{60}{s}, \qty{16.777}{°C} after \qty{300}{s} and \qty{19.184}{°C} after \qty{600}{s}. After a minute the heat has spread only $\sqrt{2Dt} = \qty{12}{cm}$ from the hot end, so the middle has barely moved. Late on, only $b_1\,e^{-t/\tau_1}$ is left, and it falls to \qty{0.1}{K} at $t = \tau_1\ln(127.32) = \qty{1058.4}{s}$, about \qty{18}{min}.

(d) The mean temperature rises from \qty{10}{°C} to \qty{20}{°C}. The heat is $\rho c_p A L\,\Delta T = \qty{8960}{kg/m^3}\times\qty{385}{J/(kg.K)}\times\qty{1.0e-4}{m^2}\times\qty{0.50}{m}\times\qty{10}{K} = \qty{1724.8}{J}$. The same heat follows from the transient: its integral over the rod starts at $-\qty{20}{K}\times L/2$ and ends at zero.
:::

::: answer exr:sep-harmonics
(a) \qty{329.63}{Hz}, \qty{659.26}{Hz} and \qty{988.89}{Hz}. (b) $A_2/A_1 = 0.40451$. (c) The modes 4, 8, 12 and so on. (d) The even modes; the note is \qty{659.26}{Hz}, an octave up.
:::

::: solution exr:sep-harmonics
(a) $f_n = n f_1$, with $f_1 = \qty{329.63}{Hz}$, so \qty{329.63}{Hz}, \qty{659.26}{Hz} and \qty{988.89}{Hz}.

(b) By @eq:sep-pluck, $A_2/A_1 = \sin(2\pi/5)/(4\sin(\pi/5)) = 0.95106/(4\times0.58779) = 0.40451$.

(c) A mode is missing when $\sin(n\pi/4) = 0$, for $n = 4, 8, 12, \dots$

(d) A finger at the middle allows only modes with a node there, $\sin(n\pi/2) = 0$, so the even ones. The lowest is the second mode, at \qty{659.26}{Hz}, an octave above the open string. Guitarists call this a harmonic.
:::

::: answer exr:sep-pluck-energy
(a) \qty{0.89620}{mJ}. (b) $A_1 = \qty{1.6211}{mm}$ and $E_1 = \qty{0.72643}{mJ}$, \qty{81.06}{\%} of the work. (c) The odd $1/n^2$ add to $\pi^2/8$. (d) The tent is closer in shape to the first mode.
:::

::: solution exr:sep-pluck-energy
(a) With $d = L/2$, $F_\mathrm{T} h^2 L/(2d(L - d)) = 2F_\mathrm{T} h^2/L = 2\times\qty{72.592}{N}\times(\qty{2.0e-3}{m})^2/\qty{0.648}{m} = \qty{0.89620}{mJ}$.

(b) By @eq:sep-pluck with $d = L/2$, $A_1 = 8h/\pi^2 = \qty{1.6211}{mm}$. With $\omega_1 = 2\pi\times\qty{329.63}{Hz}$, @eq:sep-mode-energy gives $E_1 = \tfrac{1}{4}\mu L\,\omega_1^2 A_1^2 = \qty{0.72643}{mJ}$. That is $0.72643/0.89620 = \qty{81.06}{\%}$ of the work, the value $8/\pi^2$.

(c) For the pluck at the middle the share of mode $n$ is $(8/\pi^2)/n^2$ for odd $n$ and $0$ for even $n$. The sum of $1/n^2$ over odd $n$ is $\pi^2/8$, so the shares add up to $1$.

(d) The share of the first mode measures how close the start is to a sine arch. The tent with its corner at the middle has the same symmetry as the arch. A corner at $L/5$ is lopsided, and it takes the second and higher modes to build the lean.
:::

::: hint exr:sep-struck
With the start straight, the weights $A_n$ come from $u(x, 0) = 0$. The velocity at $t = 0$ is $\sum \omega_n B_n \sin(n\pi x/L)$, so @eq:sep-coefficients applies to the velocity. Use $\cos(a - b) - \cos(a + b) = 2\sin a\sin b$ for the integral over the hammer. The energy of the blow is all kinetic at the start.
:::

::: answer exr:sep-struck
(a) The start is straight, so $A_n = 0$; integrate the velocity against each sine. (b) \qty{1.9888}{\mu J} and $B_1 = \qty{5.7022}{\mu m}$. (c) \qty{0.4519}{\%}, \qty{1.5420}{\%}, \qty{2.6298}{\%} and \qty{3.0768}{\%}. (d) The pluck has $E_2/E_1 = 0.854$, and the strike $E_4/E_1 = 6.81$.
:::

::: solution exr:sep-struck
(a) At $t = 0$ the string is straight, $\sum A_n\sin(n\pi x/L) = 0$, so every $A_n$ vanishes. The velocity at $t = 0$ is $\sum \omega_n B_n\sin(n\pi x/L)$. By @eq:sep-coefficients, $\omega_n B_n = \dfrac{2}{L}\displaystyle\int_{d - w/2}^{d + w/2} v_0\sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{2v_0}{n\pi}\Bigl[\cos\frac{n\pi(d - w/2)}{L} - \cos\frac{n\pi(d + w/2)}{L}\Bigr] = \frac{4v_0}{n\pi}\sin\frac{n\pi d}{L}\,\sin\frac{n\pi w}{2L}$.

(b) The blow gives the kinetic energy $\tfrac{1}{2}\mu w v_0^2 = \tfrac{1}{2}\times\qty{3.9777e-4}{kg/m}\times\qty{0.010}{m}\times(\qty{1.0}{m/s})^2 = \qty{1.9888}{\mu J}$. For $n = 1$, $\omega_1 B_1 = (4v_0/\pi)\sin(\pi/8)\sin(\pi w/(2L)) = \qty{0.011810}{m/s}$, and $\omega_1 = \qty{2071.1}{s^{-1}}$, so $B_1 = \qty{5.7022}{\mu m}$.

(c) $E_n = \tfrac{1}{4}\mu L(\omega_n B_n)^2$, the same form as @eq:sep-mode-energy. Divided by the energy of the blow, the first four modes take \qty{0.4519}{\%}, \qty{1.5420}{\%}, \qty{2.6298}{\%} and \qty{3.0768}{\%}. The shares sum to $1$ only over thousands of modes.

(d) For the strike $E_n$ goes as $\sin^2(n\pi d/L)\sin^2(n\pi w/(2L))/n^2$. While $nw \ll L$ the second sine is close to $n\pi w/(2L)$, which cancels the $1/n^2$. So the energy does not fall off until $n$ nears $L/w = 65$, and $E_4/E_1 = 6.81$. For the pluck $E_n$ goes as $\sin^2(n\pi d/L)/n^2$, which falls fast, with $E_2/E_1 = 0.854$ and the first mode \qty{27.1}{\%} of the total. A pluck sets a shape, whose corner needs only a few modes. A blow sets a velocity over a narrow strip, and a narrow strip needs many modes. Mode 8 has a node at $L/8$ and gets nothing in either case. A piano hammer is soft and wide for this reason: it keeps the energy out of the highest modes.
:::
