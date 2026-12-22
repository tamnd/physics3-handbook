---
title: Solutions
---

## Check yourself

::: answer chk:fod-ready
1. $\mathrm{d}T/\mathrm{d}t = -(60/\tau)\,e^{-t/\tau}$, by the chain rule.
2. $x = \ln 3 = 1.0986$.
3. $\ln 3 - \ln 1 = 1.0986$.
4. The tangent line gives $1 - 0.1 = 0.9$, low by $0.0048$, close to the next term of the series, $x^2/2 = 0.005$.
5. $e^{-t/\tau} = 1/2$ at $t = \tau\ln 2 = \qty{2.079}{s}$.
:::

::: answer chk:fod-rates
1. $\mathrm{d}y/\mathrm{d}t = y^2$ and $\mathrm{d}v/\mathrm{d}t = g - cv^2/m$ are of first order; $\mathrm{d}^2x/\mathrm{d}t^2 = -x$ is of second order.
2. $-(50 - 20)/25 = \qty{-1.20}{°C/min}$.
3. $y' = 2C\,e^{2t} = 2y$ for every $C$, and $y(0) = C = 3$.
4. The right side and its derivative with respect to $T$, $-1/\tau$, are continuous everywhere, so one solution passes through each point. At a crossing two solutions would pass through one point.
:::

::: answer chk:fod-separable
1. $\mathrm{d}y/y = -2t\,\mathrm{d}t$, so $\ln\lvert y \rvert = -t^2 + C$, and $y = e^{-t^2}$.
2. $e^{-3} = 0.0498$, 5.0 percent.
3. $\tau = \qty{8.0}{d}/0.693147 = \qty{11.54}{d}$. Twenty-four days are three half-lives, so $1/8 = 0.125$ is left.
4. $H = RT/(Mg)$ grows with $T$. Warm air at the same pressure is less dense, so a thicker layer of it is needed to weigh the same.
:::

::: answer chk:fod-linear
1. The first and the third, the third for $t \ne 0$; $y^2$ makes the second nonlinear.
2. $\mu = e^{2t}$, so $(y\,e^{2t})' = 4\,e^{2t}$, $y\,e^{2t} = 2\,e^{2t} + C$, and with $y(0) = 0$, $y = 2(1 - e^{-2t})$.
3. $RC = (\qty{2.2e4}{Ω})(\qty{4.7e-5}{F}) = \qty{1.034}{s}$.
4. A jump of $V = Q/C$ would need a jump of the charge, and so an infinite current. The current $(\mathcal{E} - V)/R$ has no such limit: when the emf jumps, it jumps too.
:::

::: answer chk:fod-drag
1. $b$ in $\unit{N}/(\unit{m/s}) = \unit{kg/s}$, and $c$ in $\unit{N}/(\unit{m/s})^2 = \unit{kg/m}$.
2. $v_\mathrm{t}/g = (\qty{30}{m/s})/(\const{g}) = \qty{3.06}{s}$.
3. With quadratic drag $v_\mathrm{t} = \sqrt{mg/c}$ doubles; with linear drag $v_\mathrm{t} = mg/b$ grows four times.
4. Both start with the slope $g$. With the same terminal speed the linear drag is $mg\,v/v_\mathrm{t}$ and the quadratic drag $mg\,v^2/v_\mathrm{t}^2$, and below $v_\mathrm{t}$ the first is the larger. So the body with linear drag is held back more at every speed, and it is always the slower.
:::

::: answer chk:fod-euler
1. $y_1 = 1 - 0.1 = 0.9$, against $e^{-0.1} = 0.904837$: low by $0.0048$.
2. By 2 for Euler's method and by 4 for the improved method.
3. Steps up to $\tau = \qty{25}{min}$ do not swing; steps up to $2\tau = \qty{50}{min}$ do not grow.
:::

## Exercises

::: answer exr:fod-predict-check
(a) \qty{31.85}{°C} and \qty{25.27}{°C}. (b) $(2/3)^3 = 0.296$; the mug is at \qty{37.78}{°C}. (c) At \qty{61.29}{min}.
:::

::: solution exr:fod-predict-check
(a) Every ten minutes the excess is multiplied by $2/3$. At forty minutes it is $60 \times (2/3)^4 = \qty{11.85}{°C}$, so the mug is at \qty{31.85}{°C}; at sixty minutes $60 \times (2/3)^6 = \qty{5.27}{°C}$, so the mug is at \qty{25.27}{°C}.

(b) At thirty minutes the excess is $(2/3)^3 = 0.296$ of the \qty{60}{°C} at the start, \qty{17.78}{°C}: the mug is at \qty{37.78}{°C} when the line says \qty{20}{°C}. The line assumes that the first rate holds for the whole time, but the rate falls with the excess.

(c) The excess must fall to \qty{5}{°C}, by the factor $1/12$. With the time constant of @ex:fod-coffee, $t = \tau\ln 12 = \qty{24.663}{min} \times 2.484907 = \qty{61.29}{min}$, a little after the hour, as (a) shows.
:::

::: answer exr:fod-classify
(a) Both; $N = 0$. (b) Separable, not linear; $v = \pm v_\mathrm{t}$. (c) Linear, not separable; none. (d) Separable, not linear; $y = 0$. (e) Linear, not separable; none. (f) Separable, not linear; $h = 0$.
:::

::: solution exr:fod-classify
(a) $-\lambda N$ is a product of the constant $-\lambda$ and $N$, and it is linear with $p = \lambda$, $q = 0$. Its constant solution is $N = 0$.

(b) The right side is $1 \cdot (g - cv^2/m)$, a product, so the equation is separable; $v^2$ makes it nonlinear. The constant solutions are $v = \pm\sqrt{mg/c} = \pm v_\mathrm{t}$. Only $+v_\mathrm{t}$ belongs to a falling body: the term $-cv^2/m$ is the drag only while $v \ge 0$, and for a body that moves up the drag would point down.

(c) In the form @eq:fod-linear, $p = 1/\tau$ and $q = (\qty{20}{°C} + bt)/\tau$, so it is linear. The right side $-(T - \qty{20}{°C} - bt)/\tau$ is a sum of a function of $T$ and a function of $t$, not a product, so it is not separable. A constant $T$ would need a constant room, so there is no constant solution.

(d) $t \cdot y^2$ is a product, so it is separable; $y^2$ makes it nonlinear. The constant solution is $y = 0$.

(e) Linear with $p = -1$ and $q = t$, not a product. A constant $y$ would need $y + t = 0$ at every $t$, so there is none; the line $y = -t - 1$ is a solution that is not constant.

(f) $-k\sqrt{h}$ is a product of $-k$ and $\sqrt{h}$, so it is separable, and the root makes it nonlinear. The constant solution is $h = 0$, the empty tank.
:::

::: answer exr:fod-tank
(a) $\sqrt{h} = \sqrt{h_0} - kt/2$ up to the time of emptying, and $h = 0$ after it. (b) Empty at \qty{126.5}{s}; half the depth at \qty{37.05}{s}. (c) The derivative of the right side is bounded at the room and unbounded at the empty tank.
:::

::: solution exr:fod-tank
(a) Where $h > 0$, $\mathrm{d}h/\sqrt{h} = -k\,\mathrm{d}t$, so $2\sqrt{h} = 2\sqrt{h_0} - kt$ and $h = (\sqrt{h_0} - kt/2)^2$. The formula holds until $\sqrt{h}$ reaches zero; after it the tank stays empty, the constant solution $h = 0$ that the division lost.

(b) $\sqrt{h_0} = \qty{0.632456}{m^{1/2}}$, so the tank is empty at $t = 2\sqrt{h_0}/k = \qty{126.49}{s}$. Half the depth, \qty{0.20}{m}, has $\sqrt{h} = \qty{0.447214}{m^{1/2}}$, at $t = 2(0.632456 - 0.447214)/0.010$ in seconds, \qty{37.05}{s}. The upper half drains in \qty{37}{s} and the lower half in \qty{89}{s}, since the flow slows as the depth falls.

(c) For the coffee the rate is in proportion to the excess, and the derivative $-1/\tau$ of the right side is finite. The excess falls by the same factor in each equal time and never reaches zero, and by the uniqueness of @sec:fod-rates no solution can meet the room line. For the tank the rate falls only as $\sqrt{h}$, slower than $h$, and the derivative $-k/(2\sqrt{h})$ is unbounded at $h = 0$. The rate stays large enough to empty the tank at a finite time, and uniqueness fails at the empty tank.
:::

::: answer exr:fod-probe
(a) \qty{70.6}{°C} at about \qty{7.5}{s}, so $\tau \approx \qty{7.5}{s}$. (b) About \qty{10.7}{°C/s}, so $\tau \approx \qty{7.5}{s}$. (c) After \qty{38.1}{s}.
:::

::: solution exr:fod-probe
(a) The probe has gone 63.2 percent of the way at $20 + 0.632 \times 80 = \qty{70.6}{°C}$, which the curve of @fig:fod-exr-probe crosses midway between the grid lines at 5 and \qty{10}{s}: $\tau \approx \qty{7.5}{s}$.

(b) The tangent at the start leaves $(0, \qty{20}{°C})$ and passes near $(\qty{5}{s}, \qty{73}{°C})$, so its slope is about \qty{10.7}{°C/s}. By @eq:fod-cooling the slope at the start is $\qty{80}{°C}/\tau$, so $\tau \approx 80/10.7$ in seconds, \qty{7.5}{s}. The tangent reaches \qty{100}{°C} at $t = \tau$.

(c) The reading is within \qty{0.5}{°C} when $80\,e^{-t/\tau} = 0.5$, at $t = \tau\ln 160 = \qty{7.5}{s} \times 5.0752 = \qty{38.1}{s}$, about five time constants. A cook who reads the probe after ten seconds gets about \qty{79}{°C}.
:::

::: answer exr:fod-milk
(a) \qty{50.0}{°C}. (b) \qty{49.0}{°C}. (c) The hot black coffee loses more heat in the ten minutes. (d) No; it makes the difference larger.
:::

::: solution exr:fod-milk
(a) The mix is at $(200 \times 80 + 50 \times 5)/250 = \qty{65.0}{°C}$, with the excess \qty{45}{°C}. After ten minutes the excess is $45 \times 2/3 = \qty{30}{°C}$: the drink is at \qty{50.0}{°C}.

(b) The black coffee falls to $20 + 40 = \qty{60}{°C}$. Then the mix is at $(200 \times 60 + 50 \times 5)/250 = \qty{49.0}{°C}$.

(c) By the rate law, a body loses heat faster the hotter it is. In (b) the coffee stays hot for the ten minutes while the milk waits cold in the fridge. Take the heat that cools one gram by one degree as the unit. Then the coffee loses $200 \times 20 = 4000$, against $250 \times 15 = 3750$ for the mix of (a). The drink of (b) has lost more heat, and it is cooler.

(d) In (a) the mug holds \qty{250}{g} for the ten minutes, and with a longer time constant it loses less than \qty{15}{°C}, so the drink of (a) is warmer still. The milk added late gives the cooler drink, by more than \qty{1}{°C}.
:::

::: answer exr:fod-radon-counts
(a) $\lambda = \qty{0.18120}{d^{-1}}$, $t_{1/2} = \qty{3.825}{d}$. (b) $0.0442$, and $t_{1/2} = \qty{3.83(47)}{d}$, 12 percent. (c) They agree.
:::

::: solution exr:fod-radon-counts
(a) Ten minutes are short against $\tau \approx \qty{5.5}{d}$, so each count is in proportion to the activity during its window, and the ratio of the counts is $e^{\lambda \times \qty{2.00}{d}}$. With $\ln(1250/870) = 0.362406$, $\lambda = \qty{0.18120}{d^{-1}}$ and $t_{1/2} = 0.693147/\lambda = \qty{3.825}{d}$.

(b) The uncertainty of $\ln N$ is $\sqrt{N}/N = 1/\sqrt{N}$, and the two counts are independent, so the uncertainty of the logarithm of their ratio is $\sqrt{1/1250 + 1/870} = \sqrt{0.000800 + 0.001149} = 0.0442$. That is 12.2 percent of $0.362406$, and the half-life has the same relative uncertainty: $t_{1/2} = \qty{3.83(47)}{d}$.

(c) The table value \qty{3.8232}{d} lies within a hundredth of the uncertainty of the measurement. To reach 1 percent, the uncertainty must fall 12 times, which needs about 150 times as many counts.
:::

::: answer exr:fod-troposphere
(a) $n = 5.2558$. (b) \qty{54020}{Pa} and \qty{26437}{Pa}, 0.05 and 0.24 percent below the data; the isothermal model gives \qty{56011}{Pa} and \qty{30962}{Pa}, 3.6 and 16.8 percent above. (c) See the solution.
:::

::: hint exr:fod-troposphere
Separate as $\mathrm{d}p/p = -(Mg/R)\,\mathrm{d}z/(T_0 - Lz)$. The integral of $1/(T_0 - Lz)$ over $z$ is $-(1/L)\ln(T_0 - Lz)$. For (c), take the logarithm of $(1 - Lz/T_0)^n$ and use @eq:ser-log.
:::

::: solution exr:fod-troposphere
(a) By the hint, $\ln(p/p_0) = (Mg/(RL))\ln\bigl((T_0 - Lz)/T_0\bigr)$, so $p = p_0\,(T/T_0)^{n}$ with $n = Mg/(RL)$. With $M = \qty{0.0289644}{kg/mol}$, $g = \const{g_n}$, $R = \const{R}$ and $L = \qty{0.0065}{K/m}$, $n = 5.2558$.

(b) At \qty{5}{km}, $T = \qty{255.65}{K}$ and $p = \const{atm} \times (255.65/288.15)^{5.2558} = \qty{54020}{Pa}$, 0.05 percent below \qty{54048.3}{Pa}. At \qty{10}{km}, $T = \qty{223.15}{K}$ and $p = \qty{26437}{Pa}$, 0.24 percent below \qty{26499.9}{Pa}. The isothermal model gives \qty{56011}{Pa} and \qty{30962}{Pa}, 3.6 and 16.8 percent too high, since it keeps the warm air of the ground all the way up. A small gap is left because $g$ falls with height. The standard takes this into account: its straight line is drawn in the geopotential height $r_0z/(r_0 + z)$, with $r_0 = \qty{6356.766}{km}$. At \qty{10}{km} this height is \qty{9.984}{km}, and with it the formula gives \qty{26500.5}{Pa}.

(c) $\ln(p/p_0) = n\ln(1 - Lz/T_0) = n\bigl(-Lz/T_0 - L^2z^2/(2T_0^2) - \dots\bigr)$ by @eq:ser-log. With $n = Mg/(RL)$ the first term is $-Mgz/(RT_0) = -z/H$, and the next ones have the factors $L$, $L^2$ and so on. These vanish as $L \to 0$. So $p \to p_0\,e^{-z/H}$, @eq:fod-barometric.
:::

::: answer exr:fod-bleeder
(a) \qty{47.0}{s}. (b) \qty{108.2}{s}. (c) \qty{21.15}{J} and \qty{0.90}{W}.
:::

::: solution exr:fod-bleeder
(a) $RC = (\qty{1.0e5}{Ω})(\qty{4.70e-4}{F}) = \qty{47.0}{s}$.

(b) With no source, @eq:fod-rc-solution gives $V = V_0\,e^{-t/RC}$, and $V = V_0/10$ at $t = RC\ln 10 = \qty{108.2}{s}$, almost two minutes.

(c) $\tfrac12 CV^2 = \tfrac12 (\qty{4.70e-4}{F})(\qty{300}{V})^2 = \qty{21.15}{J}$. The power at the start is $V^2/R = \qty{0.90}{W}$. It falls as $e^{-2t/RC}$, and its integral, $0.90 \times 47.0/2$ in joules, is the stored \qty{21.15}{J}.
:::

::: answer exr:fod-house
(a) See the solution. (b) $r = 0.537$, $\varphi = \qty{1.004}{rad}$, a delay of \qty{3.83}{h}; inside from \qty{24.78}{°C} to \qty{31.22}{°C}, warmest at \qty{18.83}{h}. (c) It dies away as $e^{-t/\tau}$, to $3.4 \times 10^{-4}$ of its size in two days.
:::

::: hint exr:fod-house
Write $s = t - \qty{15}{h}$ and try $T = 28 + A\cos\omega s + B\sin\omega s$. Put it into the equation, and set the terms in $\cos\omega s$ and in $\sin\omega s$ equal on the two sides.
:::

::: solution exr:fod-house
(a) With the trial of the hint, $T' = -A\omega\sin\omega s + B\omega\cos\omega s$ and $-(T - T_\mathrm{out})/\tau = -\bigl((A - 6)\cos\omega s + B\sin\omega s\bigr)/\tau$. The cosines give $B\omega\tau = 6 - A$ and the sines $A\omega\tau = B$. So $A = 6/(1 + \omega^2\tau^2)$ and $B = 6\omega\tau/(1 + \omega^2\tau^2)$. The sum $A\cos + B\sin$ is $\sqrt{A^2 + B^2}\cos(\omega s - \varphi)$ with $\tan\varphi = B/A = \omega\tau$ and $\sqrt{A^2 + B^2} = 6/\sqrt{1 + \omega^2\tau^2} = 6r$.

(b) $\omega\tau = (2\pi/\qty{24}{h})(\qty{6.0}{h}) = \pi/2 = 1.5708$. Then $r = 1/\sqrt{1 + 2.4674} = 0.5370$ and $\varphi = \arctan 1.5708 = \qty{1.0039}{rad}$, a delay of $\varphi/\omega = \qty{3.835}{h}$. The inside swings by $6 \times 0.5370 = \qty{3.222}{°C}$ about \qty{28}{°C}, from \qty{24.78}{°C} to \qty{31.22}{°C}, and is warmest at \qty{18.83}{h}, near ten to seven in the evening.

(c) Each solution is the steady one plus $C\,e^{-t/\tau}$, a solution of the homogeneous equation. After two days, eight time constants, $e^{-8} = 3.4 \times 10^{-4}$ of it is left. The house has forgotten the temperature at which it started.
:::

::: answer exr:fod-square
(a) $V_\mathrm{hi} = \mathcal{E}/(1 + e^{-1}) = \qty{6.580}{V}$ and $V_\mathrm{lo} = \qty{2.420}{V}$. (b) \qty{4.500}{V}, half the emf. (c) From the fourth peak on, at \qty{7}{s}.
:::

::: solution exr:fod-square
(a) In the second with the battery, @eq:fod-rc-solution gives $V_\mathrm{hi} = \mathcal{E} + (V_\mathrm{lo} - \mathcal{E})\,e^{-1}$; in the second without it, $V_\mathrm{lo} = V_\mathrm{hi}\,e^{-1}$. Put the second into the first: $V_\mathrm{hi}(1 - e^{-2}) = \mathcal{E}(1 - e^{-1})$, so $V_\mathrm{hi} = \mathcal{E}/(1 + e^{-1}) = \qty{9.0}{V}/1.367879 = \qty{6.580}{V}$, and $V_\mathrm{lo} = 0.367879\,V_\mathrm{hi} = \qty{2.420}{V}$.

(b) $(V_\mathrm{hi} + V_\mathrm{lo})/2 = \mathcal{E}(1 + e^{-1})/\bigl(2(1 + e^{-1})\bigr) = \mathcal{E}/2 = \qty{4.500}{V}$: the battery is in the loop half of the time. The swing is $\qty{4.159}{V}$.

(c) The first peak, at \qty{1}{s}, is $\mathcal{E}(1 - e^{-1}) = \qty{5.689}{V}$, \qty{0.890}{V} short of $V_\mathrm{hi}$. Each period of two seconds multiplies the gap by $e^{-2} = 0.1353$: the peaks at 3, 5 and \qty{7}{s} are short by \qty{0.121}{V}, \qty{0.016}{V} and \qty{0.0022}{V}. From the fourth peak on, at \qty{7}{s}, they are within \qty{0.01}{V}.
:::

::: answer exr:fod-fog
(a) \qty{1.211e-2}{m/s}. (b) \qty{1.235}{ms}. (c) \qty{2.29}{h}. (d) $0.016$; yes.
:::

::: solution exr:fod-fog
(a) The weight $\tfrac43\pi r^3\rho g$ equals the drag $6\pi\eta r v_\mathrm{t}$ at $v_\mathrm{t} = 2r^2\rho g/(9\eta) = 2(\qty{1.0e-5}{m})^2(\qty{1000}{kg/m^3})(\const{g})/\bigl(9 \times \qty{1.8e-5}{Pa.s}\bigr) = \qty{1.211e-2}{m/s}$, about a centimetre per second. The push of the air on the droplet, 0.12 percent of its weight, is left out.

(b) $\tau = v_\mathrm{t}/g = \qty{1.235e-3}{s}$. The droplet reaches its terminal speed within a few milliseconds, and it moves at $v_\mathrm{t}$ for all of its fall.

(c) $\qty{100}{m}/(\qty{1.211e-2}{m/s}) = \qty{8257}{s} = \qty{2.29}{h}$. An air current that rises gently, by a centimetre per second, is enough to keep the fog up.

(d) $(\qty{1.2}{kg/m^3})(\qty{1.211e-2}{m/s})(\qty{2.0e-5}{m})/(\qty{1.8e-5}{Pa.s}) = 0.016$, far below 1, so the linear law holds.
:::

::: answer exr:fod-skydiver
(a) \qty{0.2594}{kg/m} and \qty{31.39}{kg/m}. (b) $x_0 = 0.09116$; \qty{0.565}{s}. (c) $120\,g$, \qty{1177}{m/s^2}.
:::

::: solution exr:fod-skydiver
(a) $c = mg/v_\mathrm{t}^2 = (\qty{80}{kg})(\const{g})/(\qty{55}{m/s})^2 = \qty{0.2594}{kg/m}$ before, and $(\qty{784.8}{N})/(\qty{5.0}{m/s})^2 = \qty{31.39}{kg/m}$ after, 121 times as much.

(b) The derivative of $\coth x$ is $1 - \coth^2 x$, so $\mathrm{d}v/\mathrm{d}t = v_\mathrm{t}(g/v_\mathrm{t})(1 - \coth^2) = g(1 - v^2/v_\mathrm{t}^2)$, the equation; and $\coth > 1$ gives $v > v_\mathrm{t}$. At the start $\coth x_0 = 55/5.0 = 11$, so $x_0 = \operatorname{artanh}(1/11) = 0.09116$. At \qty{6.0}{m/s}, $\coth x = 1.2$ and $x = \operatorname{artanh}(1/1.2) = 1.19895$. The time is $(v_\mathrm{t}/g)(x - x_0) = (\qty{0.5097}{s})(1.10779) = \qty{0.565}{s}$.

(c) Right after the opening, $\mathrm{d}v/\mathrm{d}t = g(1 - 11^2) = -120\,g = \qty{-1177}{m/s^2}$. The straps would pull with 120 times the weight of the skydiver. So the model of a canopy that opens at once fails. A real one must open over a time much longer than $v_\mathrm{t}/g = \qty{0.51}{s}$, so that the drag grows while the speed falls.
:::

::: answer exr:fod-euler-hand
\qty{0.4905}{m/s}, \qty{0.8990}{m/s} and \qty{1.1142}{m/s}, against \qty{0.4649}{m/s}, \qty{0.8084}{m/s} and \qty{1.0098}{m/s}.
:::

::: solution exr:fod-euler-hand
The slope is $f(v) = g(1 - v^2/v_\mathrm{t}^2)$. From $v_0 = 0$: $f = \const{g}$, $v_1 = \qty{0.4905}{m/s}$. Then $f = g(1 - 0.16708) = \qty{8.1710}{m/s^2}$ and $v_2 = 0.4905 + 0.4085 = \qty{0.8990}{m/s}$. Then $f = g(1 - 0.56131) = \qty{4.3035}{m/s^2}$ and $v_3 = 0.8990 + 0.2152 = \qty{1.1142}{m/s}$. @eq:fod-tanh gives \qty{0.4649}{m/s}, \qty{0.8084}{m/s} and \qty{1.0098}{m/s} at 0.05, 0.10 and \qty{0.15}{s}, so the chain is high by 0.026, 0.091 and \qty{0.104}{m/s}.

The speed curve bends down: its slope $f$ falls as $v$ grows. A step that keeps the slope of its start climbs too steeply and lands above the curve. The coffee curve bends up: its slope is negative and rises toward zero, so a step with the slope of its start falls too steeply and lands below. In both cases each step lies along the tangent at its start. The step $h = \qty{0.05}{s}$ is large, with $h/(v_\mathrm{t}/g) = 0.41$, and so is the error.
:::

::: answer exr:fod-heun-order
(a) See the solution. (b) $x^3/6$ times $y$. (c) $T/h$ steps of the size $h^3$. (d) $0.8857586$ against $0.8854675$, a difference of $2.91 \times 10^{-4}$ against $x^3/6 = 3.00 \times 10^{-4}$. (e) For $0 < x < 2$; it never swings.
:::

::: hint exr:fod-heun-order
Write $k_1$, the trial value $y_n + hk_1$ at the end of the step and $k_2$, each as a multiple of $y_n$.
:::

::: solution exr:fod-heun-order
(a) $k_1 = -y_n/\tau$, the trial value is $y_n(1 - x)$, and $k_2 = -y_n(1 - x)/\tau$. Then $y_{n+1} = y_n - (x/2)\bigl(y_n + y_n(1 - x)\bigr) = y_n(1 - x + x^2/2)$.

(b) By @eq:ser-exp, $e^{-x} = 1 - x + x^2/2 - x^3/6 + \dots$. The factor agrees in the first three terms, and the error of one step is $y_n(x^3/6) + \dots$, of the size $h^3$.

(c) A fixed time $T$ takes $T/h$ steps, each with an error of the size $h^3$, and for this equation each step shrinks the errors made before it. So the error at $T$ is of the size $(T/h)h^3 = Th^2$, and the method is of order 2.

(d) $x = \qty{3}{min}/\qty{24.663}{min} = 0.121640$. The factor is $0.8857586$ and $e^{-x} = 0.8854675$, which differ by $2.911 \times 10^{-4}$; $x^3/6 = 3.000 \times 10^{-4}$, and the next term, $-x^4/24 = -9.1 \times 10^{-6}$, closes the gap.

(e) $1 - x + x^2/2 = \tfrac12\bigl((1 - x)^2 + 1\bigr)$ is positive for every $x$, so the chain never changes sign. It is below 1 where $x^2/2 < x$, for $0 < x < 2$: the same limit $h < 2\tau$ as Euler's method, but without the swings.
:::

::: answer exr:fod-stable
(a) Below \qty{15}{s} it does not grow, below \qty{7.5}{s} it does not swing. (b) About 240. (c) $-7$, and $7^{10} = 2.8 \times 10^8$ in ten steps. (d) The time constant of the probe.
:::

::: solution exr:fod-stable
(a) An error $e$ in the probe reading obeys $\mathrm{d}e/\mathrm{d}t = -e/\tau_\mathrm{p}$, so each Euler step multiplies it by $1 - h/\tau_\mathrm{p}$, as in @sec:fod-euler. It does not grow for $h < 2\tau_\mathrm{p} = \qty{15}{s}$ and does not swing for $h < \tau_\mathrm{p} = \qty{7.5}{s}$.

(b) $\qty{3600}{s}/\qty{15}{s} = 240$ steps; a step a little shorter than \qty{15}{s} is needed, since at \qty{15}{s} the factor is $-1$ and the error stays.

(c) $1 - \qty{60}{s}/\qty{7.5}{s} = -7$. After ten steps an error has grown by $7^{10} = 2.8 \times 10^8$, and the chain is nonsense.

(d) The fastest time constant in the problem, the \qty{7.5}{s} of the probe, sets the step for the whole chain, although the coffee changes over half an hour. Such equations, with time constants that lie far apart, are called stiff, and they need methods made for them.
:::


::: answer exr:fod-convection
(b) \qty{15.14}{min}, \qty{33.14}{min} and \qty{54.54}{min}; the halving times are \qty{15.14}{min}, \qty{18.00}{min} and \qty{21.41}{min}. (d) \qty{6.40}{°C} against \qty{2.99}{°C}.
:::

::: hint exr:fod-convection
Write the equation as $\Delta^{-5/4}\,\mathrm{d}\Delta = -\mathrm{d}t/(\tau_0\Delta_0^{1/4})$; the integral of $\Delta^{-5/4}$ is $-4\Delta^{-1/4}$.
:::

::: solution exr:fod-convection
(a) Separating, $\Delta^{-5/4}\,\mathrm{d}\Delta = -\mathrm{d}t/(\tau_0\Delta_0^{1/4})$. Integrating from $0$ to $t$, $-4\Delta^{-1/4} + 4\Delta_0^{-1/4} = -t/(\tau_0\Delta_0^{1/4})$, so $\Delta^{-1/4} = \Delta_0^{-1/4}\bigl(1 + t/(4\tau_0)\bigr)$ and $\Delta = \Delta_0(1 + t/(4\tau_0))^{-4}$. Check: the derivative is $-\Delta_0(1 + t/(4\tau_0))^{-5}/\tau_0 = -(\Delta/\tau_0)(\Delta/\Delta_0)^{1/4}$.

(b) $\Delta = \Delta_0/2^n$ when $1 + t/(4\tau_0) = 2^{n/4}$, at $t_n = 4\tau_0(2^{n/4} - 1)$. With $4\tau_0 = \qty{80}{min}$: $t_1 = 80 \times 0.189207 = \qty{15.14}{min}$, $t_2 = 80 \times 0.414214 = \qty{33.14}{min}$, $t_3 = 80 \times 0.681793 = \qty{54.54}{min}$. The halving times are \qty{15.14}{min}, \qty{18.00}{min} and \qty{21.41}{min}.

(c) $t_n - t_{n-1} = 4\tau_0\,2^{(n-1)/4}(2^{1/4} - 1)$, so each is $2^{1/4} = 1.189$ times the one before: $15.14 \times 1.189 = 18.00$ and $18.00 \times 1.189 = 21.41$.

(d) Free convection: $60 \times 1.75^{-4} = \qty{6.40}{°C}$. Newton: $60\,e^{-3} = \qty{2.99}{°C}$. Both start with the same rate. But the local time constant of free convection, $\tau_0(\Delta_0/\Delta)^{1/4}$, is longer than $\tau_0$ once $\Delta < \Delta_0$. So at every excess below the first one it loses heat more slowly, and its excess stays above that of Newton's law.
:::

::: answer exr:fod-two-mugs
(a) \qty{40.07}{min}, \qty{39.79}{min}, \qty{39.92}{min} and \qty{40.05}{min}. (b) \qty{23.03}{min} and \qty{30.02}{min}. (d) The open mug at \qty{16.6}{min}, the covered one at \qty{27.3}{min}.
:::

::: solution exr:fod-two-mugs
(a) Between two readings ten minutes apart, $\tau = \qty{10}{min}/\ln(\Delta_1/\Delta_2)$ with $\Delta = T - \qty{21.4}{°C}$. The excesses are 56.6, 44.1, 34.3, 26.7 and \qty{20.8}{°C}, which give $10/\ln(56.6/44.1) = \qty{40.07}{min}$, then \qty{39.79}{min}, \qty{39.92}{min} and \qty{40.05}{min}. A reading error of \qty{0.05}{°C} changes each by up to about \qty{0.5}{min}, so the four agree.

(b) Open: $10/\ln(56.5/36.6) = \qty{23.03}{min}$ from 0 to 10 minutes and $10/\ln(18.0/12.9) = \qty{30.02}{min}$ from 30 to 40 minutes.

(c) The time constant of the covered mug stays the same, near \qty{40}{min}, so this mug follows Newton's law over the run. The open mug starts with a time constant near 0.6 of that and ends with three quarters of it. The lid stops the evaporation and changes little else, so the extra loss of the open mug, largest when it is hot, is evaporation. In these simulated readings we put it in, with the model of @sec:fod-limits. With two real mugs the same comparison measures it.

(d) Covered: from the readings at 0 and 40 minutes, $\tau = \qty{40}{min}/\ln(56.6/20.8) = \qty{39.96}{min}$, and $T = \qty{50}{°C}$ when $\Delta = \qty{28.6}{°C}$, at $39.96\ln(56.6/28.6) = \qty{27.3}{min}$. Open: the table passes \qty{50}{°C} between \qty{50.7}{°C} at 16 minutes and \qty{49.6}{°C} at 17, at $16 + 0.7/1.1 = \qty{16.6}{min}$. The lid keeps the drink hot for more than ten minutes longer.
:::

::: answer exr:fod-room-error
(a) $-0.0177$, $-0.0395$ and $-0.0775$. (b) About $-0.0356$ per minute and \qty{28.1}{min}, against \qty{29.71}{min}. (c) Down at the end.
:::

::: solution exr:fod-room-error
(a) $\ln(T - T_\mathrm{a} - \delta) - \ln(T - T_\mathrm{a}) \approx -\delta/(T - T_\mathrm{a})$. With $\delta = \qty{1.0}{°C}$ and the excesses 56.5, 25.3 and \qty{12.9}{°C}: $-0.0177$, $-0.0395$ and $-0.0775$.

(b) The points at 20 and 40 minutes move down by 0.0395 and 0.0775, so the slope changes by about $(-0.0775 + 0.0395)/20 = -0.0019$ per minute, from $-0.03366$ to $-0.0356$, and $\tau = 1/0.0356 = \qty{28.1}{min}$. A full fit with $T_\mathrm{a} = \qty{22.4}{°C}$ gives \qty{28.04}{min}.

(c) A room read too high pulls the late points down, the more so the smaller the excess. So the plot bends down at the end, and the time constant from the end comes out too short. Evaporation bends the plot at the start: it makes the early slope steeper and leaves the late points close to a line. A room read too low bends the end up.
:::
