---
title: How big is the nucleus?
---

Rutherford's formula treats the nucleus as a point. The counts of 1913 agree with it, so the nucleus is small, but how small? A point and a small ball differ only for the particles that come close to them. So the size shows up where the formula fails. This section pushes alpha particles closer until it does. Then it measures the size with electrons, which feel no nuclear force.

## The closest approach as a limit

A count that agrees with the formula says only that the particle stayed outside the nucleus. An alpha particle turned through $\theta$ comes no closer than $r_\mathrm{min}$ of @eq:rth-rmin. At $150°$, alpha particles of $\qty{7.7}{MeV}$ on gold have $r_\mathrm{min} = \qty{30.07}{fm}$. The formula holds at this angle, so up to this distance the alpha particle feels only the Coulomb force. The radii of the gold nucleus and the alpha particle add up to less than $\qty{30}{fm}$. This is an upper limit, not a size.

To find the size, the particle must come closer. A larger energy or a smaller charge makes $d$ smaller, by @eq:rth-closest. In 1954 Farwell and Wegner sent alpha particles of 13 to $\qty{42}{MeV}$ onto heavy nuclei, and counted them at $60°$ [@farwell1954]. Up to an energy $E_0$ the count fell as $1/K^2$, as @eq:rth-rutherford says. Above $E_0$ it fell faster, by about the factor $\exp(-0.26\,(K - E_0)/\mathrm{MeV})$, @fig:rth-departure. $E_0$ grew with the charge of the nucleus. For lead the departure begins near $\qty{27.5}{MeV}$ [@eisberg1961].

::: figure fig:rth-departure {fig=q1-06-departure width=0.8 alt="A plot on a logarithmic scale of the count divided by the Rutherford count, from 0.01 to 2, against the kinetic energy of the alpha particles from 10 to 45 MeV. A horizontal line at 1 runs from 10 MeV to a dashed vertical line at 27.5 MeV. From there the curve falls as a straight line on this scale to about 0.02 at 42 MeV. The dashed line is labelled r min = 12.9 fm."}
A sketch of the departure from @eq:rth-rutherford for alpha particles on lead at $60°$. The curve is the rule of Farwell and Wegner, $\exp(-0.26\,(K - E_0)/\mathrm{MeV})$ above $E_0 = \qty{27.5}{MeV}$, not their data [@farwell1954; @eisberg1961]. At $E_0$ the alpha particle comes within $\qty{12.9}{fm}$ of the centre of the nucleus.
:::

At $\qty{27.5}{MeV}$ on lead, @eq:rth-closest gives $d = \qty{8.59}{fm}$, and the angle of $60°$ gives $r_\mathrm{min} = 1.5d = \qty{12.88}{fm}$. The recoil of the nucleus changes this by 1 percent. So the nucleus of lead acts on the alpha particle with a force other than the Coulomb force at about $\qty{13}{fm}$. This distance is not the radius of lead. It is the radius of lead plus the radius of the alpha particle, plus the reach of the force that holds nuclei together. Below we find $\qty{7.1}{fm}$ for lead and $\qty{2.2}{fm}$ for the alpha particle. The remaining $\qty{3.6}{fm}$ is the reach of that force and the soft edges of the two nuclei.

## Electrons as a probe

An alpha particle feels the nuclear force, so it measures where this force begins. An electron feels only the electric force of the nucleus, so it can measure where the charge is.

In the 1950s Robert Hofstadter scattered electrons of up to $\qty{550}{MeV}$ from the linear accelerator at Stanford [@hofstadter1956]. Such an electron has the wavelength $hc/E = \qty{2.25}{fm}$, smaller than a nucleus. At large angles the electrons came less often than from a point charge, and the counts against the angle gave the spread of the charge. Inside a heavy nucleus the density of charge is nearly constant. At the edge it falls to zero over a few femtometres. Hofstadter found about the same density of charge in the middle of every heavier nucleus that he measured.

A spread-out charge has no sharp radius, so the data give its root mean square radius, $r_\mathrm{rms} = \sqrt{\langle r^2\rangle}$. A uniform ball of radius $R$ has $\langle r^2\rangle = 3R^2/5$, so the ball with the same $r_\mathrm{rms}$ has

$$
R = \sqrt{\frac{5}{3}}\,r_\mathrm{rms}.
$$ {#eq:rth-equivalent-radius}

We call this $R$ the **nuclear radius**. Today the radii come from electron scattering and from small shifts of the lines of atoms. They also come from the X-rays of atoms in which a muon replaces an electron. Angeli and Marinova collected them in 2013 for 908 nuclei [@angeli2013].

## The law of the radius

Does the radius grow with the number of nucleons in a simple way? @fig:rth-charge-radii plots $R$ from @eq:rth-equivalent-radius for all 908 nuclei against $A^{1/3}$, where $A$ is the mass number of @sec:rth-protons-neutrons. The points lie close to a line through the origin:

$$
R = r_0A^{1/3}.
$$ {#eq:rth-radius-law}

A least-squares fit to the 834 nuclei with $A \ge 40$ gives $r_0 = \qty{1.2248}{fm}$. The scatter of the points about the line is $\qty{0.091}{fm}$, and 98 percent of them lie within 5 percent of it. The standard error of $r_0$ is only $\qty{0.0006}{fm}$, but this number means little here. The points depart from the line because of the structure of each nucleus, its shells and its shape, not because of random errors. Light nuclei lie above the line: helium 4 has $R = \qty{2.16}{fm}$, 11 percent above $r_0A^{1/3}$. Many books round $r_0$ to $\qty{1.2}{fm}$.

::: figure fig:rth-charge-radii {fig=q1-06-charge-radii width=1 alt="A plot of the radius R in femtometres, from 0 to 8, against the cube root of the mass number, from 0 to 7. About nine hundred small dots form a narrow band that rises from about 1 at the left to about 7.6 at the right. A straight line from the origin with the slope 1.2248 runs through the band. Labels mark the dots of helium 4, carbon 12, calcium 40, lead 208 and uranium 238. The dots of helium 4 and carbon 12 lie a little above the line."}
The radii of 908 nuclei, $R = \sqrt{5/3}\,r_\mathrm{rms}$ from the charge radii of Angeli and Marinova [@angeli2013], against $A^{1/3}$. The line is @eq:rth-radius-law with $r_0 = \qty{1.2248}{fm}$, fitted to the nuclei with $A \ge 40$. The data set is `data/Q1/charge-radii`.
:::

The law has a plain meaning. The volume $\frac{4}{3}\pi R^3 = \frac{4}{3}\pi r_0^3A$ is in proportion to $A$. Each nucleon takes the same volume, whatever the nucleus, as the molecules of a drop of water do. So all nuclei have about the same density, which @sec:rth-protons-neutrons computes.

::: example ex:rth-uranium (The radius of uranium 238)
Find the radius of the nucleus of uranium 238 from @eq:rth-radius-law, and compare it with the charge radius $r_\mathrm{rms} = \qty{5.8571}{fm}$ [@angeli2013].

*Solution.* $238^{1/3} = 6.197$, so $R = \qty{1.2248}{fm} \times 6.197 = \qty{7.59}{fm}$. @eq:rth-equivalent-radius gives $R = 1.2910 \times \qty{5.8571}{fm} = \qty{7.56}{fm}$, 0.4 percent less. The nucleus is about $\qty{15}{fm}$ across. A gold nucleus has a radius of $\qty{7.0}{fm}$, and an alpha particle of $\qty{7.7}{MeV}$ comes no closer than $\qty{29.5}{fm}$ to it. So the counts of 1913 never saw the size.
:::

::: check chk:rth-size
1. Why is the closest approach at the largest angle of 1913 an upper limit of the size, not a measure of it?
2. An alpha particle departs from the formula on lead at $\qty{13}{fm}$, and an electron gives $R = \qty{7.1}{fm}$. Why do the two differ?
3. By what factor does the radius grow from $A = 27$ to $A = 216$?
:::
