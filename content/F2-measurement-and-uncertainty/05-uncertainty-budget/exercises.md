---
title: Exercises
---

## The model and its sources

::: exercise exr:bdg-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) Find the combined standard uncertainty of three independent contributions of 0.3 mm, 0.4 mm and 1.2 mm. (b) Which lowers $u_\mathrm{c}$ more, halving the largest contribution or the second largest? Give the numbers from @ex:bdg-improve. (c) May you drop a correction that is a tenth of $u_\mathrm{c}$, and its uncertainty with it?
:::

::: exercise exr:bdg-coin-density {level=1 kind=context}
You find the density of a coin from its mass and its volume. A kitchen scale weighs a stack of ten coins, and a measuring cylinder gives their volume from the rise of the water when they go in (@fig:bdg-exr-coin). (a) Write the measurement model of the density of one coin, and name its input quantities and its output quantity. (b) Add two corrections to the model, one for the scale and one for the reading of the water level, each with its estimate. (c) Sort five sources of uncertainty into the five families of @fig:bdg-fishbone.
:::

::: figure fig:bdg-exr-coin {fig=f2-05-exr-coin width=0.8}
A density measurement. (a) A stack of ten coins on a kitchen scale. (b) A measuring cylinder with water at the level $V_1$. (c) The same cylinder with the coins at the bottom and the water at the higher level $V_2$; the curved surface of the water is drawn at each level.
:::

::: exercise exr:bdg-free-fall {level=2 kind=context}
The second route of Chapter 1 drops a ball from rest through a height $H$ and finds $g = 2H/t^2$. The time $t$ is the one that the phone hears between the click of the release and the bang of the landing (@fig:bdg-exr-free-fall). (a) Draw a cause-and-effect diagram with at least ten causes. (b) For each cause, say whether it enters the model, is removed by the method, can be evaluated and shown small, or cannot be evaluated yet. (c) Sound travels at about 343 m/s. The phone lies on the floor. Which of the two sounds reaches it late, and by how long, for $H = \qty{1.50}{m}$? Is that a correction or an uncertainty?
:::

::: figure fig:bdg-exr-free-fall {fig=f2-05-exr-free-fall width=0.8}
The free fall route. A ball is held against the edge of a table and released; it falls through the height $H$ to the floor. A phone lies on the floor near the point of landing, and records the sounds of the release and of the landing.
:::

## Evaluating and combining

::: exercise exr:bdg-thermometer {level=1 kind=computation}
A digital thermometer shows 0.01 °C steps. Ten readings of a water bath have the mean 23.46 °C with $s = \qty{0.035}{K}$. The certificate of the thermometer gives a correction of +0.12 °C with an expanded uncertainty of 0.10 K for $k = 2$. The bath itself varies within $\pm 0.05$ K. (a) Write the model, with a correction for the bath of estimate zero. (b) Evaluate each input, and say whether it is Type A or Type B. (c) Find the temperature and its combined standard uncertainty, and the share of each input. (d) Should the resolution of the display have a line of its own, given the scatter of the readings?
:::

::: exercise exr:bdg-bars {level=1 kind=computation}
@fig:bdg-exr-bars shows the budget of a length: four independent contributions of 0.30 mm, 0.12 mm, 0.08 mm and 0.05 mm. (a) Find $u_\mathrm{c}$ and the share of each input. (b) Find the plain sum, and say by how much it overstates $u_\mathrm{c}$. (c) Find $u_\mathrm{c}$ if the largest contribution is halved, and if instead the three smaller ones are removed.
:::

::: figure fig:bdg-exr-bars {fig=f2-05-exr-bars width=0.8}
The budget of a length as four horizontal bars of the contributions, in mm, labelled A to D: 0.30, 0.12, 0.08 and 0.05.
:::

::: exercise exr:bdg-spring {level=2 kind=computation}
In the spring lab of Chapter 2, a phone of mass $m$ bobs on a spring of mass $m_\mathrm{s}$ with the period $T$ (@fig:bdg-exr-spring). The stiffness is $k = 4\pi^2 (m + m_\mathrm{s}/3)/T^2$, where $m_\mathrm{s}/3$ corrects for the moving spring. A kitchen scale with 1 g steps and a maximum permissible error of $\pm 2$ g gives $m = \qty{191.2}{g}$ and $m_\mathrm{s} = \qty{12}{g}$; take $u(m_\mathrm{s}) = \qty{1}{g}$. The period is $T = \qty{0.8104}{s}$ with $u(T) = \qty{0.4}{ms}$. (a) Find $u(m)$. (b) Find $k$, and the contribution of each input by changing one input at a time. (c) Which input dominates? (d) By how much does $k$ change if you drop the correction $m_\mathrm{s}/3$?
:::

::: figure fig:bdg-exr-spring {fig=f2-05-exr-spring width=0.6}
A phone in a zip bag hangs from a coiled spring fixed to a support and bobs up and down. Labels mark the mass of the phone $m$, the mass of the spring $m_\mathrm{s}$, and the period $T$.
:::

::: exercise exr:bdg-curvature {level=2 kind=derivation}
Let $Y = X^2$. (a) For $x = 2.0$ and $u(x) = 0.1$, find the changes of $y$ for a step of $+u$ and of $-u$, and compare them with $2x\,u(x)$. (b) Repeat for $x = 0.1$ and $u(x) = 0.1$, with the help of @fig:bdg-exr-curvature. Is the model close to linear over the step? (c) At $x = 0$, what does @eq:bdg-step give? For a normal $X$ with mean 0 and standard deviation 0.1, the standard deviation of $X^2$ is 0.0141. Why does the step method miss it?
:::

::: figure fig:bdg-exr-curvature {fig=f2-05-exr-curvature width=0.8}
The curve $y = x^2$. (a) From $x = -0.3$ to 2.3: near $x = 2.0$, the steps to 1.9 and 2.1 change $y$ by $-0.39$ and $+0.41$, almost the same size. (b) Enlarged near the origin: near $x = 0.1$, the steps to 0.0 and 0.2 change $y$ by $-0.01$ and $+0.03$.
:::

## The dominant input

::: exercise exr:bdg-many-lines {level=2 kind=context}
A student hands in the budget of a phone pendulum of @fig:bdg-exr-many-lines, with ten lines. The student used $L = \qty{804}{mm}$ from the pivot to the middle of the phone and $g = 4\pi^2 L/T^2$, and reports $g = \qty{9.7940}{m/s^2}$ with $u_\mathrm{c} = \qty{0.0064}{m/s^2}$. (a) Which line counts one source twice? (b) Which source that dominates the budget of @ex:bdg-g-steps is missing? (c) What else is missing from the model, and by how much does it shift the value? (d) Which lines could each have been one sentence in the record?
:::

::: figure fig:bdg-exr-many-lines {fig=f2-05-exr-many-lines width=1}
A student's budget of a phone pendulum, as ten horizontal bars of the contributions to $g$ in m/s². The first five are the class of the tape, the reading at the top, the reading at the bottom, the temperature of the tape and the clock. The last five are the sampling, the scatter of the runs, the mass of the thread, the damping and the tides. The three bars of the tape are 0.0035 each; the others lie below 0.0013, and the last two are too short to see. The combined value is written as 0.0064.
:::

::: exercise exr:bdg-improve-options {level=2 kind=computation}
After the pencil, the budget of @sec:bdg-pendulum-lab has $u_\mathrm{c}(g) = \qty{0.0187}{m/s^2}$. Three changes are on offer. (i) A tape of class I, with a maximum permissible error of $\pm 0.2$ mm up to 1 m, for both $\ell$ and $d$. (ii) The edge of a steel ruler in place of the pencil, which fixes the balance line to $\pm 0.5$ mm. (iii) A measurement of $r_\mathrm{g}^2$ to 5 percent. (a) Find $u_\mathrm{c}$ for each change on its own. (b) Does any pair of changes reach the target of 0.0098 m/s²? Do all three? (c) Why does the better tape gain so little?
:::

::: exercise exr:bdg-length-choice {level=2 kind=computation}
The same phone hangs on a thread so that $L = \qty{0.5}{m}$ or $L = \qty{1.5}{m}$, with the same uncertainties of the inputs as in @sec:bdg-pendulum-lab and the same relative uncertainty of the period. (a) How do the contributions of $d$ and of $r_\mathrm{g}^2$ change with $L$? Argue from @eq:bdg-pendulum-model before you compute. (b) Find $u_\mathrm{c}(g)$ at both lengths by changing one input at a time. (c) Which length meets the target of 1 part in 1000 most nearly, and what limits a still longer pendulum in a room?
:::

::: exercise exr:bdg-fg5 {level=1 kind=computation}
Use the table of @sec:bdg-gravimeter. (a) Check that the fifteen terms give $u_\mathrm{c} = \qty{11.05}{nm/s^2}$, and find its relative value. (b) Find $u_\mathrm{c}$ without the Coriolis term, if a better set-up removed it. (c) What share of the variance do the eight terms of 1 nm/s² hold? Would removing them all be worth the effort?
:::

## Corrections and the lab

::: exercise exr:bdg-buoyancy {level=3 kind=derivation}
A bob of density $\rho_\mathrm{p}$ swings in air of density $\rho_\mathrm{a}$. (a) Show that the buoyancy reduces the pull back to the centre by the factor $1 - \rho_\mathrm{a}/\rho_\mathrm{p}$, while the mass to be moved stays the same, so that the pendulum swings as if $g$ were $g(1 - \rho_\mathrm{a}/\rho_\mathrm{p})$. (b) Show that $C_\mathrm{b} = 1/(1 - \rho_\mathrm{a}/\rho_\mathrm{p}) \approx 1 + \rho_\mathrm{a}/\rho_\mathrm{p}$. (c) Find $C_\mathrm{b}$ for the phone, for a steel bob of 7800 kg/m³, and for a table-tennis ball of 2.7 g and 40 mm diameter. For which is the approximation of (b) not good enough at the level of 1 part in $10^4$?
:::

::: exercise exr:bdg-radius-gyration {level=3 kind=derivation}
A rigid body of mass $M$ swings about a pivot at the distance $L$ above its centre of mass. Its moment of inertia about the pivot is $M(L^2 + r_\mathrm{g}^2)$. (a) Show that $T = 2\pi\sqrt{(L^2 + r_\mathrm{g}^2)/(gL)}$, and so that the equivalent length is $L + r_\mathrm{g}^2/L$. (b) Show that $T^2 L$ is a straight-line function of $L^2$, and that the slope and the intercept give $g$ and $r_\mathrm{g}^2$. (c) For $r_\mathrm{g}^2 = \qty{0.00245}{m^2}$, by what fraction does $r_\mathrm{g}^2$ lengthen the period at $L = \qty{0.8}{m}$ and at $L = \qty{0.2}{m}$? (d) At $L = \qty{0.2}{m}$, find $u(L^2)$ for $u(L) = \qty{1.354}{mm}$, and compare it with $r_\mathrm{g}^2$. What must you measure better to find $r_\mathrm{g}^2$ this way?
:::

::: exercise exr:bdg-lab-own {level=2 kind=context}
Do the lab of @sec:bdg-pendulum-lab with your own phone. (a) Give your budget table with all seven columns, and your $g$ with $u_\mathrm{c}$. (b) Name your dominant input, and say what you would change to halve it. (c) Compare your shares with those of the simulated readings. If one of your shares is far from the simulated one, find the reason.
:::
