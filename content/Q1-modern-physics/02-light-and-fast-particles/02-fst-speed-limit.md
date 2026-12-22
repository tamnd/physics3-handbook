---
title: The speed limit
---

In M1 a force that acts on a body along its motion does work, and the work becomes kinetic energy, $K = \frac{1}{2}mv^2$ (@thm:work-energy). More work gives more speed, with no limit. This section tests that rule with electrons, which an electric field pushes to high speeds with ease, and finds that the speed has a limit.

## Newton's prediction

An electron that starts at rest and passes through the potential difference $V$ gains the kinetic energy $K = eV$. This is the work of the electric force, and it holds at any speed (@eq:pot-electronvolt). If $K = \frac{1}{2}mv^2$, the speed is

$$
v = \sqrt{\frac{2K}{m}}.
$$ {#eq:fst-newton-speed}

For an electron, $v$ reaches $c$ when $K = \frac{1}{2}m_\mathrm{e}c^2 = \qty{255.5}{keV}$, the gain through $\qty{255.5}{kV}$. An X-ray tube of a hospital works at up to about $\qty{150}{kV}$, and a small accelerator gives several megavolts. So the formula predicts electrons faster than light in many laboratories. M1 noted this problem (@sec:fast-electrons). Here we look at the measurement.

## Bertozzi's experiment

::: experiment xp:fst-bertozzi (The speed and the kinetic energy of fast electrons, 1964)
William Bertozzi at MIT measured the speed of electrons of five kinetic energies, from $\qty{0.5}{MeV}$ to $\qty{15}{MeV}$ [@bertozzi1964]. A Van de Graaff accelerator gave the electrons their energy; for the highest energies a linear accelerator after it gave them more. The electrons came in short bursts. Each burst passed a first pickup, flew $L = \qty{8.4}{m}$ through an empty tube, and stopped in an aluminium disc (@fig:fst-opening). The pickup and the disc each gave an electric pulse, and an oscilloscope showed the time $t$ between the two. At two energies Bertozzi also measured the energy that the electrons brought to the disc, as heat. The times of the five runs, as teaching sources quote the paper, are in `data/Q1/bertozzi1964/`.
:::

The speed is $v = L/t$. The table gives the five runs: the kinetic energy $K$, the time of flight $t$, the speed $v$, and the speed that @eq:fst-newton-speed predicts for each energy.

| $K$ (MeV) | $t$ ($10^{-8}$ s) | $v$ ($10^8$ m/s) | $v/c$ | $v/c$ by Newton |
| --- | --- | --- | --- | --- |
| 0.5 | 3.23 | 2.60 | 0.867 | 1.40 |
| 1.0 | 3.08 | 2.73 | 0.910 | 1.98 |
| 1.5 | 2.92 | 2.88 | 0.960 | 2.42 |
| 4.5 | 2.84 | 2.96 | 0.987 | 4.20 |
| 15 | 2.80 | 3.00 | 1.001 | 7.66 |


From the first run to the last, the kinetic energy grows by a factor of 30. By Newton, the speed grows by $\sqrt{30} = 5.5$. The measured speed grows by 15 percent. At $\qty{15}{MeV}$ the electrons take the time that light takes for $\qty{8.4}{m}$, $\qty{2.80e-8}{s}$. The last value of $v/c$, 1.001, is more than 1 by less than the error of the time: an error of one unit in the last digit of $t$ is a change of 0.4 percent in $v$.

::: figure fig:fst-bertozzi-v2 {fig=q1-02-bertozzi-v2 width=0.8 alt="A plot of the square of the speed, in units of 10 to the 16 square metres per square second, against the kinetic energy from 0 to 16 MeV. A straight line from the origin, labelled Newton, rises steeply and leaves the top of the plot at about 0.34 MeV. A dashed horizontal line at 8.99 is labelled c squared. Five measured points lie at 6.76, 7.44, 8.28, 8.75 and 9.00 for 0.5, 1.0, 1.5, 4.5 and 15 MeV: they rise at first and then stay near the dashed line."}
The square of the speed of Bertozzi's electrons against their kinetic energy. Newton's rule $v^2 = 2K/m_\mathrm{e}$ is a straight line through the origin that leaves the plot at $\qty{0.34}{MeV}$. The measured points bend over and approach $c^2$ (dashed), and they do not pass it.
:::

@fig:fst-bertozzi-v2 shows the data as Newton's rule wants them: $v^2$ against $K$ should be a straight line through the origin with the slope $2/m_\mathrm{e}$. The first point is already far below the line, at $v^2 = 0.38$ times Newton's value. The points then flatten toward $c^2$.

## The energy goes in

Perhaps the accelerator did not give the electrons the energy that its voltage says? Bertozzi tested this. The electrons stop in the aluminium disc, and their kinetic energy becomes heat. A thermocouple measured the rise of temperature of the disc, and so the heat. The charge that reached the disc gave the number of electrons. The heat divided by the number is the kinetic energy of one electron, and at both energies where he measured it, it agreed with the energy from the accelerator within the errors of the calorimeter. Bertozzi wrote that the measurement shows that an electric field exerts a force on a moving electron, in its direction of motion, that does not depend on its speed [@bertozzi1964].

So the force acts, the work is done, and the energy arrives at the disc. Only the speed does not follow. The rule that fails is $K = \frac{1}{2}mv^2$, not the work-energy theorem. The electrons of Bertozzi obey a limit that no amount of work removes.

::: law law:fst-speed-limit (The speed limit) {evidence=xp:fst-bertozzi lean="none: an empirical law here; Volume R1 derives it from the two postulates of relativity"}
A body that has mass moves in vacuum slower than light, $v < c$, in each inertial frame, however much work is done on it.
:::

The law holds for every body that has been measured, from electrons to nuclei. The protons of the Large Hadron Collider at CERN have the kinetic energy $\qty{6.8}{TeV}$, 7200 times their energy at rest of the next section, and they move slower than light by a part in $10^8$. No experiment has found a body with mass at the speed $c$ or above it.

Why does the speed stop growing? The next section answers with the momentum and the energy of relativity. A force still changes the momentum at the rate $\mathrm{d}p/\mathrm{d}t = F$, but near $c$ a large change of momentum is only a small change of speed.

::: check chk:fst-speed-limit
1. Through what potential difference must an electron pass so that $K = \frac{1}{2}mv^2$ gives the speed $c$?
2. Bertozzi's energy grew by a factor of 30. By what factor did the speed grow, by Newton and in the measurement?
3. What did the calorimeter at the end of the tube show?
:::
