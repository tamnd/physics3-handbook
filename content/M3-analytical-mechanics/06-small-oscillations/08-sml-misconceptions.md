---
title: Misconceptions
---

Five [wrong ideas]{.idx key="misconceptions!about small oscillations"} about small oscillations are common, also among students who can work the examples of this chapter. Each one below comes with the evidence against it.

::: misconception mis:sml-count (A system has as many oscillating modes as coordinates)
It has as many modes as coordinates, but some of them may not oscillate. A symmetry of $U$ gives a zero mode, @eq:sml-zero, and its normal coordinate drifts at a steady rate, @eq:sml-drift (@sec:sml-zero-modes). The pendulum on a free cart has two coordinates and one swing (@ex:sml-cart). A molecule of $N$ atoms has $3N$ coordinates and only $3N - 6$ vibrations, @eq:sml-count. For CO$_2$ that is nine coordinates and four vibrations (@fig:sml-count).
:::

::: misconception mis:sml-right-angles (Normal modes are at right angles in the plain sense)
They are orthogonal with the weight $\mathsf{M}$, not in the plain sense (@sec:sml-modes). The two shapes of the double pendulum of rulers meet at $119.6^\circ$ in the plane of the two angles. Their product with the weight $\mathsf{M}$ is zero (@ex:sml-ruler-shapes). In @ex:sml-cart the two shapes are $(1, 0)$ and $(\qty{-0.143}{m}, 1)$, in a metre and a radian. A plain angle between them has no meaning at all.
:::

::: misconception mis:sml-any-balance (Small oscillations happen about any balance)
They happen where every $\omega^2$ is greater than zero, at a minimum of $U$ (@sec:sml-stability). One value below zero makes the balance unstable. At the bottom of a hoop turning at $1.5\,\Omega_\mathrm{c}$, $\omega^2 = -1.25\,\Omega_\mathrm{c}^2$, and a shift of \qty{1}{mm} grows like a cosh to \qty{24}{mm} in \qty{0.38}{s} (@ex:sml-hoop-runaway). At the fork itself $\omega^2 = 0$ and the potential is quartic. The bead still swings, but its period grows as the swing shrinks, @eq:sml-quartic, so no small oscillation exists.
:::

::: misconception mis:sml-bonds (The frequencies of a molecule are those of each bond by itself)
Each mode moves the whole molecule. A single C=O bond with the reduced mass of carbon and oxygen would vibrate at $\omega_\mathrm{s}\sqrt{1 + m_\mathrm{O}/m_\mathrm{C}} = 1.53\,\omega_\mathrm{s}$, with $\omega_\mathrm{s}$ of @eq:cpl-co2. That is near \qty{2036}{cm^-1}, where CO$_2$ has none of its three fundamental bands. The two stretches of the molecule share the two bonds, and they sit at 1333 and \qty{2349}{cm^-1}. The bend at \qty{667}{cm^-1} moves all three atoms across the line (@sec:sml-molecule).
:::

::: misconception mis:sml-large (Linear modes stay separate for large swings)
The modes are separate only while the terms of third and higher order are small. Those terms couple the modes and pass energy between them. In CO$_2$ the symmetric stretch and twice the bend mix, as M2 noted in @sec:cpl-examples. They push each other apart into two lines near 1285 and \qty{1388}{cm^-1} [@shimanouchi1972]. A double pendulum let go from large angles no longer moves as a sum of two modes. Its motion is chaotic, and two runs that start one degree apart soon part (@fig:lag-parting).
:::
