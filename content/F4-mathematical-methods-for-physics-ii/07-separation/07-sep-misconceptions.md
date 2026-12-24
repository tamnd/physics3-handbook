---
title: Misconceptions
---

Separation turns a partial differential equation into two ordinary ones, and the answers look so tidy that some wrong ideas follow easily. Six common ones are below. Each comes with the section or the lab that answers it.

::: misconception mis:sep-rise-together (Along a heated rod the temperature rises everywhere at once, at the same rate)
At the start the rod holds many modes, and the high ones have not yet died. The top sensor of @fig:sep-opening rises by \qty{0.5}{K} only after \qty{58.5}{s}, while the lowest one moves within seconds. Only after a few minutes, when the first mode is left, do the four gaps shrink at one rate (@sec:sep-ends). The lab fits that rate only after \qty{300}{s} for this reason (@sec:sep-rod-lab).
:::

::: misconception mis:sep-middle-last (The middle of a rod is always the last place to cool)
The middle is last only when the first mode peaks there, as it does with both ends in ice water. With the top in foam, the first mode is a quarter wave with its largest gap at the top, so the insulated end changes last (@sec:sep-ends). Early on the hottest point is where the start was hottest, and it moves toward the peak of the first mode as the others fade (@exr:sep-half).
:::

::: misconception mis:sep-many-terms (A sum of modes is an approximation that needs many terms at every time)
The full series is exact, and the number of terms it needs falls fast. After a minute the first mode of the tent is within \qty{0.02}{K} of the full series (@sec:sep-series). A rod dipped into ice water needs the modes up to $n = 17$ after \qty{1}{s}, but only up to $n = 3$ after \qty{30}{s}. In the plate the same holds in space: away from the hot edge the first mode is enough (@sec:sep-plate).
:::

::: misconception mis:sep-middle-pluck (A string plucked at its middle has every harmonic)
Every even mode has a node at the middle of the string, so a pluck there gives it no weight (@sec:sep-string). The pluck at the middle puts \qty{81.1}{\%} of the energy into the first mode and none into modes 2, 4 and 6 (@fig:sep-energy). That is why it sounds round and hollow. A pluck at a fifth leaves out modes 5 and 10 instead.
:::

::: misconception mis:sep-every-boundary (Separation works for every boundary)
Separation needs a boundary that lies along lines on which one coordinate is fixed. It also needs a zero condition on the pair of edges that carry the sines. A rectangle, a disc and a sphere work. A plate of irregular shape does not separate at all, and there the grids of @sec:pde-grids take over. Ends at fixed temperatures need the steady part first, before the modes can start (@sec:sep-ends).
:::

::: misconception mis:sep-insulated-fixed (An insulated end has a fixed temperature)
Foam fixes the slope, not the temperature: no heat flows through it, so $\partial T/\partial x = 0$ there (@sec:sep-ends). The top of the rod of the opening rises from \qty{20}{°C} to nearly \qty{70}{°C} while its slope stays zero. In the lab, the loss through the side holds the top at \qty{54.6}{°C}. The end itself fixes nothing but the flat top of the profile (@sec:sep-rod-lab).
:::
