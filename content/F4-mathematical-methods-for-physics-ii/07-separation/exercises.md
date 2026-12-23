---
title: Exercises
---

## The opening

::: exercise exr:sep-predict-check {level=1 kind=computation}
Go back to @fig:sep-predict and to your prediction. The rod is the aluminium rod of @ex:sep-aluminium, and it starts as $\qty{20}{K}\,\sin(\pi x/L) + \qty{4}{K}\,\sin(6\pi x/L)$. (a) Find $\tau_6$, and the factor by which each of the two modes falls in \qty{10}{s}. (b) How high are the hump and the ripple after \qty{10}{s}? Which of the four shapes is the right one? Was your prediction right? (c) When has the ripple fallen to \qty{1}{\%} of its start? (d) Why can the rod never show shape 4?
:::

::: exercise exr:sep-copper-rod {level=1 kind=computation}
A copper rod \qty{20}{cm} long, with $D = \qty{1.16e-4}{m^2/s}$, has both ends in ice water. (a) Find $\tau_1$ and $\tau_2$. (b) How long does the first mode take to fall to \qty{1}{\%} of its weight? (c) By what factor is the aluminium rod of @ex:sep-aluminium slower? Which part of the factor comes from the length, and which from the metal?
:::

::: exercise exr:sep-mode-check {level=2 kind=derivation}
(a) A positive separation constant $k^2$ gives $X = A e^{kx} + B e^{-kx}$. Write out the two conditions $X(0) = X(L) = 0$, and show that they force $A = B = 0$. (b) Show that $T_n$ of @eq:sep-rates solves the heat equation and vanishes at both ends. (c) For any solution with both ends at zero, show that $\dfrac{\mathrm{d}}{\mathrm{d}t}\displaystyle\int_0^L T^2\,\mathrm{d}x = -2D\int_0^L \Bigl(\frac{\partial T}{\partial x}\Bigr)^2\,\mathrm{d}x$. (d) Check (c) for a single mode, where both sides equal $-\lambda_n L\,e^{-2\lambda_n t}$.
:::

::: exercise exr:sep-decay-plot {level=2 kind=computation}
A steel rod \qty{10}{cm} long, with $D = \qty{4.0e-6}{m^2/s}$, has both ends in ice water. It starts as a tent \qty{40}{K} high in the middle, like the tent of @ex:sep-tent. A sensor at the middle reads, once a minute from $t = 0$ to \qty{15}{min}, 40.0, 26.0, 20.2, 15.9, 12.6, 9.9, 7.8, 6.2, 4.9, 3.8, 3.0, 2.4, 1.9, 1.5, 1.2 and \qty{0.9}{°C} (@fig:sep-exr-decay). (a) Find $\tau_1$ and $\tau_3$ from the given $D$. (b) Fit a straight line to $\ln T$ against $t$ for the readings from \qty{5}{min} on. Find $\tau_1$ and $D$ from its slope. (c) Compare the value of the line at $t = 0$ with $8u_0/\pi^2$. (d) Why do the first readings lie above the line, and why does the fit leave them out?
:::

::: figure fig:sep-exr-decay {fig=f4-07-exr-decay width=0.8}
The middle of the steel rod of @exr:sep-decay-plot, read once a minute, on a log scale. From \qty{5}{min} on the readings lie on a straight line (accent), and the first few lie above it.
:::

## The sine series

::: exercise exr:sep-orthogonality {level=1 kind=derivation}
(a) Use the product rule of @sec:sep-series to find $\int_0^L \sin(\pi x/L)\sin(2\pi x/L)\,\mathrm{d}x$. (b) Show that $\int_0^L \cos(m\pi x/L)\cos(n\pi x/L)\,\mathrm{d}x$ is $L/2$ for $m = n \ge 1$, $L$ for $m = n = 0$, and $0$ otherwise. (c) Find $\int_0^{L/2} \sin(\pi x/L)\sin(2\pi x/L)\,\mathrm{d}x$. Why are the modes orthogonal on the whole rod but not on half of it?
:::

::: exercise exr:sep-block {level=2 kind=computation}
The aluminium rod of @ex:sep-aluminium is at \qty{20}{°C} when both its ends are dipped into ice water. (a) Show with @eq:sep-coefficients that $b_n = 4\times\qty{20}{K}/(n\pi)$ for odd $n$ and $0$ for even $n$. Give $b_1$, $b_3$ and $b_5$. (b) Find the temperature of the middle after \qty{10}{s}, \qty{30}{s} and \qty{60}{s}, from the full series and from the first mode by itself. (c) When does the middle reach \qty{1}{°C}? (d) The sums at $t = 0$ in @fig:sep-exr-block overshoot near the ends, to \qty{24.008}{°C}, \qty{23.647}{°C} and \qty{23.582}{°C} for the modes up to $n = 3$, $9$ and $49$. Why does the overshoot not shrink, and why does it not matter after a second?
:::

::: figure fig:sep-exr-block {fig=f4-07-exr-block width=0.8}
The aluminium rod at \qty{20}{°C} with its ends dipped into ice water. (a) The start (dashed) and the sums of the odd modes up to $n = 3$, $9$ and $49$ (accent). (b) The profile after \qty{10}{s}, \qty{30}{s} (accent) and \qty{60}{s}.
:::

::: exercise exr:sep-half {level=2 kind=computation}
The aluminium rod of @ex:sep-aluminium has its left half at \qty{40}{°C} and its right half at \qty{0}{°C}, and both ends are in ice water (@fig:sep-exr-half). (a) Show that $b_n = \qty{80}{K}\,\bigl(1 - \cos(n\pi/2)\bigr)/(n\pi)$, and give $b_1$ to $b_8$. (b) Which modes are missing, and why? (c) The first two modes start with equal weights. When has the second fallen below \qty{1}{\%} of the first? (d) The hottest point is at \qty{8.40}{cm} after \qty{10}{s} and at \qty{12.53}{cm} after a minute. Explain why it moves toward the middle, and where it ends up.
:::

::: figure fig:sep-exr-half {fig=f4-07-exr-half width=0.8}
The aluminium rod with its left half at \qty{40}{°C} and both ends at \qty{0}{°C}. The start (dashed) and the profile after \qty{10}{s}, \qty{60}{s} (accent) and \qty{150}{s}, with a dot at the hottest point of each.
:::

## Ends

::: exercise exr:sep-steady-check {level=1 kind=computation}
Take the rod of @fig:sep-steady, with one end at \qty{0}{°C} and the other at \qty{100}{°C}, starting at \qty{20}{°C}. (a) Check the weights $b_1$, $b_2$ and $b_3$ given in @sec:sep-ends. (b) Use the first and third modes to find the middle after \qty{300}{s}. Why does the second mode not count there? (c) After \qty{10}{s} the middle still reads \qty{20.0}{°C}. Use the spreading length $\sqrt{2Dt}$ of Chapter 6 to explain why. (d) How much heat flows along the rod each second in the steady state, if its cross section is \qty{1.0}{cm^2}?
:::

::: exercise exr:sep-ends-cosine {level=2 kind=computation}
The aluminium rod of @ex:sep-aluminium, with both ends insulated, starts at \qty{30}{°C} on the quarter $0 < x < L/4$ and at \qty{10}{°C} elsewhere. (a) Show that $a_0 = \qty{15}{°C}$ and $a_n = (\qty{40}{K}/(n\pi))\sin(n\pi/4)$, and give $a_1$ to $a_5$. (b) Find the temperature of the far end, $x = L$, after \qty{60}{s}, \qty{120}{s} and \qty{300}{s}. Do the same for the near end, $x = 0$. (c) When does the far end come within \qty{0.5}{K} of the final value? (d) Why is $a_4$ zero?
:::

::: exercise exr:sep-sensors {level=2 kind=computation}
Make the rod of @fig:sep-opening of copper, \qty{25}{cm} long, with $D = \qty{1.16e-4}{m^2/s}$. The lower end sits in water at \qty{70}{°C}, the top is insulated, and the rod starts at \qty{20}{°C}. (a) Find $\tau_1$ and $\tau_2$ with @eq:sep-quarter. (b) When does the top come within \qty{1}{K} of the water? (c) The top sensor reads, every \qty{2}{min} from $t = 0$, 20.0, 33.4, 48.8, 57.8, 62.9, 65.9, 67.6, 68.6, 69.2, 69.5 and \qty{69.7}{°C} (@fig:sep-exr-sensors). Use the gaps to \qty{70}{°C} at \qty{6}{min} and \qty{12}{min} to find $\tau_1$ and $D$. (d) Do the same with the readings at $t = 0$ and \qty{2}{min}. Why is this value so far off?
:::

::: figure fig:sep-exr-sensors {fig=f4-07-exr-sensors width=0.8}
The top of the copper rod of @exr:sep-sensors, read every \qty{2}{min}, and the curve of @eq:sep-quarter (accent). The thin line marks the water at \qty{70}{°C}.
:::

::: exercise exr:sep-mixed-ends {level=3 kind=computation}
A copper rod \qty{0.50}{m} long, with $D = \qty{1.16e-4}{m^2/s}$, $\rho = \qty{8960}{kg/m^3}$ and $c_p = \qty{385}{J/(kg.K)}$, is at \qty{10}{°C}. Its left end stays at \qty{10}{°C}, and at $t = 0$ its right end is brought to \qty{30}{°C}. (a) Find the steady line and the start of the transient. (b) Show that $b_n = \qty{40}{K}\,(-1)^n/(n\pi)$, and give $b_1$, $b_2$ and $b_3$. (c) Find the temperature of the middle after \qty{60}{s}, \qty{300}{s} and \qty{600}{s}. When does it come within \qty{0.1}{K} of its final value? (d) How much heat enters the rod in all, if its cross section is \qty{1.0}{cm^2}?
:::

## The string

::: exercise exr:sep-harmonics {level=1 kind=computation}
Take the guitar string of @ex:sep-fifth, plucked at $d = L/5$. (a) Give the frequencies of its first three modes. (b) Find $A_2/A_1$ with @eq:sep-pluck. (c) Which modes are missing for a pluck at $L/4$? (d) A player touches the string lightly at its middle, which holds a node there. Which modes can still ring, and which note sounds?
:::

::: exercise exr:sep-pluck-energy {level=2 kind=computation}
The guitar string of @ex:sep-fifth, with $\mu = \qty{3.9777e-4}{kg/m}$ and $F_\mathrm{T} = \qty{72.592}{N}$, is plucked at its middle to $h = \qty{2.0}{mm}$. (a) Find the work of the pluck. (b) Find $A_1$ and the energy $E_1$ of the first mode with @eq:sep-mode-energy. What share of the work is that? (c) Show that the shares of all the modes add up to $1$. (d) Why is the share of the first mode larger for the pluck at the middle than for the pluck at $L/5$?
:::

::: exercise exr:sep-struck {level=3 kind=derivation}
A hammer \qty{1.0}{cm} wide strikes the guitar string of @ex:sep-fifth at $d = L/8$, while the string is straight and at rest. It gives the string the velocity $v_0 = \qty{1.0}{m/s}$ over its width and none elsewhere. (a) Show that all the $A_n$ vanish and that $\omega_n B_n = (4v_0/(n\pi))\sin(n\pi d/L)\sin(n\pi w/(2L))$, with $w$ the width. (b) Find the energy that the blow gives the string, and $B_1$. (c) Find the shares of the first four modes. (d) Compare with a pluck at the same place, using @fig:sep-exr-struck. Why does a struck string keep so much energy in its high modes?
:::

::: figure fig:sep-exr-struck {fig=f4-07-exr-struck width=0.8}
The energy of each mode relative to the first, for the guitar string excited at $L/8$. The struck string (accent bars) peaks at mode 4 and rises again after mode 8; the plucked string (dots) falls off fast. Mode 8, with a node at $L/8$, gets nothing in either.
:::

## The plate

::: exercise exr:sep-plate-centre {level=1 kind=computation}
Take the square plate of @ex:sep-square-plate, \qty{20}{cm} on a side, with the hot edge at \qty{70}{°C} and the other three at \qty{20}{°C}. (a) Use the first mode of @eq:sep-plate to find the temperature on the centre line \qty{15}{cm} from the hot edge. The full series gives \qty{24.771}{°C} there; how large is the error? (b) The full series puts the \qty{50}{°C} point of the centre line \qty{4.25}{cm} from the hot edge. Where does the first mode put it? (c) Why is the first mode good at the first point and poor at the second?
:::

::: exercise exr:sep-plate-opposite {level=2 kind=computation}
The square plate of @ex:sep-square-plate now has two opposite edges at \qty{70}{°C} and the other two at \qty{20}{°C}. (a) Find the temperature at the centre without any series. (b) The plate of one hot edge has $u = \qty{27.026}{K}$ on the centre line \qty{5}{cm} from the hot edge and $u = \qty{4.771}{K}$ at \qty{15}{cm}. Find the temperature of the new plate at the point \qty{5}{cm} from one hot edge. (c) Where on the centre line is the new plate coolest, and why?
:::

::: exercise exr:sep-plate-sine {level=2 kind=computation}
A plate of width $a = \qty{20}{cm}$ has its edge $y = 0$ held at $u = u_0\sin(\pi x/a)$ with $u_0 = \qty{50}{K}$, warmest in the middle, and the other three edges at $u = 0$. (a) Show that a single term of @eq:sep-plate solves the problem. (b) Find $u$ at the centre of the square plate. (c) For a long strip of the same width, find how far in the centre line comes within \qty{1}{K} of the cold edges.
:::

::: exercise exr:sep-strip-closed {level=3 kind=derivation}
On the long strip of width $a$, with its end at $u_0$ and its sides at zero, @eq:sep-plate becomes $u = \sum_{n\ \mathrm{odd}} (4u_0/(n\pi))\sin(n\theta)\,e^{-n\eta}$, with $\theta = \pi x/a$ and $\eta = \pi y/a$. (a) Show that the series sums to
$$ u = \frac{2u_0}{\pi}\arctan\frac{\sin\theta}{\sinh\eta} . $$
(b) Take $a = \qty{20}{cm}$ and $u_0 = \qty{50}{K}$. Find $u$ on the centre line one width in, and compare it with the first mode. (c) Find the depth of the \qty{30}{°C} point of the centre line, with the edges at \qty{20}{°C}. (d) Use @fig:sep-exr-strip to say from what depth the first mode by itself will do.
:::

::: figure fig:sep-exr-strip {fig=f4-07-exr-strip width=0.8}
The centre line of the long strip of @exr:sep-strip-closed, \qty{20}{cm} wide, on a log scale: the closed form (accent) and the first mode (dashed). At the end the closed form starts at \qty{50}{K}, and the first mode above it.
:::

## The lab

::: exercise exr:sep-lab-predict {level=2 kind=computation}
Use the results of @lab:sep-heated-rod, $D = \qty{9.799e-5}{m^2/s}$, $m = \qty{3.0303}{m^{-1}}$, $T_\mathrm{a} = \qty{19.936}{°C}$ and $U = \qty{49.984}{K}$, for a rod of the same stock and foam, now \qty{45}{cm} long above the water. (a) Predict the steady temperature of its top with @eq:sep-lab-steady. (b) Predict the time in which its gaps fall by $e$, with @eq:sep-lab-rate. (c) What would that time be with perfect foam? (d) At what length does the loss halve the steady excess at the top?
:::

::: exercise exr:sep-lab-noloss {level=2 kind=computation}
A student ignores the loss of @lab:sep-heated-rod. She takes the rate $\lambda = \qty{3.5864e-3}{s^{-1}}$ of the fit and the rod of perfect foam of @sec:sep-ends, with $\kappa_1 = \qty{5.2360}{m^{-1}}$. (a) What diffusivity does she find? (b) Her model runs from \qty{19.936}{°C} to \qty{69.92}{°C}. With its first mode, find what it predicts for the top at \qty{10}{min} and at \qty{20}{min}. The corrected readings are \qty{49.00}{°C} and \qty{53.94}{°C} (@fig:sep-exr-noloss). (c) Repeat (b) with the handbook value $D = \qty{9.79e-5}{m^2/s}$, from \qty{20}{°C} to \qty{70}{°C}. (d) What in the readings shows the loss before any fit?
:::

::: figure fig:sep-exr-noloss {fig=f4-07-exr-noloss width=0.8}
The top sensor of @lab:sep-heated-rod every minute (dots) against three models. The model with the loss is in accent. Without the loss, the diffusivity from the rate gives the dashed curve, and the handbook value the dotted one. The thin line marks the water at \qty{70}{°C}.
:::

::: exercise exr:sep-sensor-lag {level=3 kind=derivation}
A DS18B20 taped to the rod follows it with a lag: its reading $s$ obeys $\tau_\mathrm{s}\,\mathrm{d}s/\mathrm{d}t = T - s$, with $\tau_\mathrm{s} = \qty{3}{s}$. (a) The rod follows $T = S - A\,e^{-\lambda t}$. Show that, once the start has faded, the reading is $s = S - A\,e^{-\lambda t}/(1 - \lambda\tau_\mathrm{s})$. (b) With $\lambda = \qty{3.5864e-3}{s^{-1}}$, by what factor does the fit overstate $A$? Does it change $\lambda$ or $S$? (c) How long does the start take to fade? (d) For what lag would the error in $A$ reach \qty{10}{\%}?
:::
