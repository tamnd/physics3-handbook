---
title: "Lab: a phone on a spring"
---

A spring from a toy seldom says how stiff it is, and it has a mass of its own, which @eq:sho leaves out. In this lab you test the equation with your phone and measure both numbers. In the first part, you hang the phone in a bag from a spring. You add water to the bag in steps, and measure the period at each load. A straight line through the squares of the periods gives the spring constant. The place where the line crosses the axis gives the part of the mass of the spring that moves with the load. In the second part, a rubber band takes the place of the spring, and the same method shows that the band is not linear. M1 Chapter 11 measured $g$ with a phone pendulum in @lab:phone-pendulum-g. The timing works in the same way here, so this lab does not repeat its advice. @fig:sho-lab-setup shows the set-up. The tables and the graphs of this section show simulated readings, not a measurement.

::: figure fig:sho-lab-setup {fig=m2-01-lab-setup width=1}
(a) The set-up, to scale. The spring hangs from a hook under a shelf, the phone is in a zip bag on a clip at its lower end, and a bag of water hangs from the zip bag. A tape measure hangs from the shelf beside the spring. (b) A spring of length $\ell$ at the instant when its lower end moves at the speed $v$. The bars show the speed of each part of the spring.
:::

## The mass of the spring

@eq:sho assumes that all the moving mass is in the body at the end. A real spring has its own mass $m_\mathrm{s}$, and its coils move too. They do not all move at the speed of the load: the top coil is fixed, and the bottom coil moves with the load. When the spring is light compared with the load, it stretches evenly along its length at each instant, as @fig:sho-lab-setup (b) shows.

::: derivation der:sho-spring-mass (The effective mass of a spring)
Let the spring have the length $\ell$ and the mass $m_\mathrm{s}$, spread evenly, and let its lower end move at the speed $v$. A small piece at the distance $s$ from the fixed top has the mass $(m_\mathrm{s}/\ell)\,\mathrm{d}s$ and, because the spring stretches evenly, the speed $(s/\ell)v$. The kinetic energy of the spring is
$$ K_\mathrm{s} = \int_0^\ell \frac12\,\frac{m_\mathrm{s}}{\ell}\left(\frac{s}{\ell}\,v\right)^2 \mathrm{d}s = \frac12\,\frac{m_\mathrm{s}}{\ell^3}\,v^2\,\frac{\ell^3}{3} = \frac12\,\frac{m_\mathrm{s}}{3}\,v^2 . $$
The energy of the load and the spring is then $\tfrac12 (m + m_\mathrm{s}/3)\dot{x}^2 + \tfrac12 kx^2$, measured from the position of rest as in @der:sho-hanging. The weight of the spring moves the position of rest, as the weight of the load does, and does not change the motion about it. The energy is constant, so its time derivative is zero: $(m + m_\mathrm{s}/3)\ddot{x} + kx = 0$. This is @eq:sho with the mass $m + m_\mathrm{eff}$ in place of $m$, where
$$ m_\mathrm{eff} = \frac{m_\mathrm{s}}{3} . $$ {#eq:sho-spring-mass}
:::

::: lean der:sho-spring-mass
Lean checks the integral of this derivation for $\ell \ne 0$ and any $m_\mathrm{s}$ and $v$. With the integral of Mathlib, it shows that $\int_0^\ell \tfrac12 (m_\mathrm{s}/\ell)((s/\ell)v)^2\,\mathrm{d}s = \tfrac12 (m_\mathrm{s}/3) v^2$. The step from the energy to the equation of motion is not in Lean.
:::

The period is $T = 2\pi\sqrt{(m + m_\mathrm{eff})/k}$. Square it:
$$ T^2 = \frac{4\pi^2}{k}\,m + \frac{4\pi^2}{k}\,m_\mathrm{eff} . $$ {#eq:sho-lab-line}
Plot $T^2$ against the hanging mass $m$. If the spring obeys Hooke's law, the points lie on a straight line. The slope is $4\pi^2/k$, and the line meets the axis $T^2 = 0$ at $m = -m_\mathrm{eff}$. The method needs no value of $m_\mathrm{eff}$ in advance, and it does not need to know which part of the load is the phone. The notes give the exact theory, which changes @eq:sho-spring-mass by less than 2 percent for the spring of this lab.

::: lab lab:sho-phone-spring (A phone on a spring) {kind=home kit=phone}
*Goal.* Measure the period of a phone on a spring at six loads. From a straight line through $T^2$ against $m$, find the spring constant to about 1 percent and the [effective mass]{.idx key="spring!effective mass of"} of the spring. Compare the spring constant with the value from the stretch at rest.

*Kit.* A phone with the free app [phyphox]{.idx} [@staacks2018]. A soft steel spring that stretches by 5 to \qty{20}{cm} under the weight of the phone, such as a spring from a toy or from a hardware shop. A zip bag that holds the phone, a second zip bag for water, a strong clip or a hook of bent wire, and tape. A [kitchen scale]{.idx} that reads to \qty{1}{g}. A tape measure. A hook or a strong screw under a shelf or in a door frame, and a cushion on the floor below.

*Steps.*

1. Weigh the spring on the kitchen scale. Its mass is $m_\mathrm{s}$.
2. Hang the spring from the hook and tape the tape measure beside it, with its zero at the hook. Read the position of the lower end of the spring with no load.
3. Put the phone in its zip bag, and tape the empty water bag under it. Weigh the phone, the two bags and the clip together. This is the first load $m$.
4. Open "Spring" in phyphox; it finds the period from the acceleration. If your version has no such experiment, use "Acceleration with g" and time 20 swings on the record. Start the measurement and hang the phone on the spring.
5. When the phone is at rest, read the new position of the lower end of the spring. The stretch is the difference from step 2.
6. Pull the phone down by about \qty{1}{cm} and let it go. A larger swing makes the bags jump and swing from side to side. Read the period after 20 swings, and read it three times.
7. Take the phone down, pour about \qty{50}{g} of water into the water bag, close it with no air inside, and weigh the load again. Repeat steps 4 to 6.
8. Repeat step 7 until the load is about twice the first load, or until the spring is stretched to twice its first stretch. Do not stretch it further.

::: safety
Check that the hook and the clip hold more than twice the largest load before you hang the phone. Keep the cushion under the phone. Do not overstretch the spring: a spring that does not come back to its first length is damaged, and its constant has changed. Keep the water bag closed and away from the charging port of the phone.
:::
:::

## The analysis of the period

*Simulated readings.* The readings in the tables of this section are simulated readings, not a measurement. They were computed with random errors from @eq:sho-lab-line and from Hooke's law. Make your own runs and use your own numbers.

In the simulated run, the spring has the mass $m_\mathrm{s} = \qty{45}{g}$. Each period has a random error of \qty{2}{ms}, and each stretch an error of \qty{1}{mm}. The six loads give these simulated readings:

| $m$ (kg) | $T$ (s) | stretch (cm) |
| --- | --- | --- |
| 0.205 | 0.603 | 8.4 |
| 0.255 | 0.665 | 10.4 |
| 0.306 | 0.726 | 12.6 |
| 0.355 | 0.781 | 14.5 |
| 0.404 | 0.833 | 16.6 |
| 0.455 | 0.876 | 18.4 |

The first row is the phone of @fig:sho-opening. @fig:sho-lab-fit (a) shows $T^2$ against $m$. An error of \qty{2}{ms} in $T$ gives the error $2T \times \qty{2}{ms}$ in $T^2$, between \qty{2.4e-3}{s^2} and \qty{3.5e-3}{s^2}. The straight line that fits best has the slope \qty{1.636}{s^2/kg}, with a standard error of \qty{0.019}{s^2/kg}, and the intercept \qty{0.0275}{s^2}, with a standard error of \qty{0.0063}{s^2}. By @eq:sho-lab-line,
$$ k = \frac{4\pi^2}{\qty{1.636}{s^2/kg}} = \qty{24.13}{N/m} , \qquad m_\mathrm{eff} = \frac{\qty{0.0275}{s^2}}{\qty{1.636}{s^2/kg}} = \qty{16.8}{g} . $$
The two standard errors give $k = (24.13 \pm 0.27)$ N/m and $m_\mathrm{eff} = (16.8 \pm 3.9)$ g. @eq:sho-spring-mass predicts $m_\mathrm{s}/3 = \qty{15}{g}$, which is inside this range.

::: figure fig:sho-lab-fit {fig=m2-01-lab-fit width=1}
Simulated readings of the lab, not a measurement. (a) The square of the period against the hanging mass, with the straight line that fits best, drawn back to the point where it meets the mass axis. (b) The residuals, the differences between the points and the line, with the same error bars.
:::

A straight line can fit six points well and still be the wrong model. The [residuals]{.idx key="residual"} in @fig:sho-lab-fit (b) test this. They lie on both sides of zero with no pattern, and the largest is about 1.6 times its error bar. If the spring got stiffer or softer as it stretched, the residuals would make a curve: negative at the two ends and positive in the middle, or the reverse. The second part of the lab shows such a curve in its extreme form.

## Static and dynamic

The stretch at rest gives a second value of $k$. At rest $kx = mg$, so a plot of the stretch against $m$ is a straight line with the slope $g/k$. The simulated stretches give the slope \qty{0.404}{m/kg}, with a standard error of \qty{0.005}{m/kg}, so $k = \const{g}/(\qty{0.404}{m/kg}) = \qty{24.3}{N/m}$, with a standard error of \qty{0.3}{N/m}. The two methods agree to within their errors. They do not measure the same thing. The [static method]{.idx key="spring constant!static method"} compares the force with the stretch. The [dynamic method]{.idx key="spring constant!dynamic method"} compares the force with the acceleration, through the period. Their agreement tests Hooke's law and Newton's second law together.

Each method has its own weak point. The static method needs the stretch, and a tape measure beside a spring is hard to read to better than \qty{1}{mm}: that is more than 1 percent of the smallest stretch. The dynamic method needs no length at all, and the phone gives the period to a few milliseconds. On the other hand, the static method needs no correction for the mass of the spring, because the weight of the spring is there with no load and with every load.

## The uncertainty

The slope gives $k$ to 1.1 percent. The masses add little: the kitchen scale reads to \qty{1}{g}, which is 0.5 percent of the smallest load and less for the others. A [systematic error]{.idx key="error!systematic"} in the scale changes all the loads by the same fraction and changes $k$ by that fraction. The intercept is harder to measure. It is the small difference between $T^2$ and a long extrapolation, so $m_\mathrm{eff}$ comes out with an error of 23 percent. To measure it better, add lighter loads, closer to the axis, or use a heavier spring. If you leave $m_\mathrm{eff}$ out and divide $4\pi^2 m$ by $T^2$ for one load, the error in $k$ is the ratio $m_\mathrm{eff}/m$, which is 8 percent for the first row.

::: lab lab:sho-band (A rubber band in place of the spring) {kind=home kit=phone}
*Goal.* Repeat the first part with a rubber band and see how a restoring force that is not linear changes the results.

*Kit.* The kit of the first part, and two or three long rubber bands looped into a chain about \qty{15}{cm} long.

*Steps.*

1. Hang the chain of bands from the hook in place of the spring, and read the position of its lower end with no load.
2. Hang the first load, wait one minute, and read the stretch. [Rubber creeps]{.idx key="creep of rubber"}: its stretch grows slowly for some time after the load goes on.
3. Measure the period as in steps 4 to 6 of the first part, with a swing of about \qty{1}{cm}.
4. Add water in the same steps as in the first part, and repeat. Go only up, to larger loads. Rubber does not come back along the same curve when the load comes off.

::: safety
Rubber bands can break and snap back. Wear glasses, and keep your face away from the band when you add a load. Use a new band, with no cracks.
:::
:::

## The analysis of the band

The simulated band has a force that grows faster than the stretch, $F = (\qty{15}{N/m})x + (\qty{400}{N/m^3})x^3$, and its own mass is left out. A real band can bend the other way over part of its range. The method below works for either. With the same loads as the spring, the simulated readings are these:

| $m$ (kg) | stretch (cm) | $T$ (s) |
| --- | --- | --- |
| 0.205 | 10.3 | 0.538 |
| 0.255 | 12.1 | 0.557 |
| 0.306 | 13.3 | 0.573 |
| 0.355 | 14.8 | 0.587 |
| 0.404 | 15.7 | 0.592 |
| 0.455 | 17.0 | 0.605 |

@fig:sho-lab-band compares the band with the spring. The force on the band against its stretch is a curve, not a line. The period of the band hardly changes while the load more than doubles, from \qty{0.538}{s} to \qty{0.605}{s}. A spring would give a period that grows as $\sqrt{m + m_\mathrm{eff}}$, as the spring of the first part does.

::: figure fig:sho-lab-band {fig=m2-01-lab-band width=1}
Simulated readings of the band, with the spring of the first part for comparison. Not a measurement. (a) The weight of the load against the stretch at rest. (b) The period against the hanging mass. The curve through the spring points is $T = 2\pi\sqrt{(m + m_\mathrm{eff})/k}$ with the values of the fit.
:::

The reason is in @sec:sho-restoring-force. A small swing about the position of rest feels the slope of the force curve there, $\mathrm{d}F/\mathrm{d}x$, and not the ratio $F/x$. Each load stretches the band to a steeper part of the curve, so a heavier load also has a stiffer restoring force, and the two nearly cancel. From the first row, the period gives $4\pi^2 m/T^2 = \qty{28.0}{N/m}$. The ratio of the force to the stretch is $mg/x = \qty{19.5}{N/m}$, much smaller. A plot of $T^2$ against $m$ for the band is not a straight line, and a slope through it does not give a constant of the band, because the band has no single constant.

::: check chk:sho-phone-spring
1. In the simulated run, why is the error of $m_\mathrm{eff}$ so much larger than the error of $k$, as a fraction?
2. A reader uses a spring with the same constant and the mass \qty{120}{g}, with the same loads. How does the line of @fig:sho-lab-fit change?
3. Why does the static method need no correction for the mass of the spring?
:::
