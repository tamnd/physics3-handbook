---
title: Misconceptions
---

The three equations of this chapter look alike on paper, and the eye is used to motion at a speed. Six common wrong ideas grow from this. Each one below comes with the section or the lab that answers it.

::: misconception mis:pde-heat-speed (Heat flows at a speed)
The diffusion equation has no speed in it, only $D$ in \unit{m^2/s} (@sec:pde-diffusion). A spread over $L$ takes a time of order $L^2/D$, so the reach grows as $\sqrt{t}$ and slows as it grows. The point release of @sec:pde-spreading reaches every distance at once, though with tiny amounts far out. The crests of the yearly wave in the ground move down about \qty{7}{cm} a day. They are a pattern kept up by the seasons, and they die out within a few skin depths.
:::

::: misconception mis:pde-same-motion (A wave equation and a diffusion equation give the same kind of motion)
Both have a second derivative in space, but the wave equation has a second derivative in time and the diffusion equation a first one (@sec:pde-wave). A bump on a string splits into two halves that keep their shape and run apart at $c$. The same bump on a copper rod stays where it is, widens and falls. The wave keeps its energy, and diffusion only smooths.
:::

::: misconception mis:pde-steady-still (A steady state means that nothing moves)
In a steady state the profile does not change, but the flux need not be zero (@sec:pde-laplace). The brick wall between \qty{20}{°C} and \qty{5}{°C} loses \qty{54}{W/m^2} for as long as the two temperatures hold. Every slice passes on the heat that it gets, so its temperature stays. Only a uniform temperature has no flux.
:::

::: misconception mis:pde-any-condition (Any boundary condition gives an answer)
The data must fit the equation (@sec:pde-conditions). The heat equation needs one start and the wave equation two, and too many or too few spoil the answer. With fluxes only on every edge, a steady answer exists only if the fluxes balance, and even then any constant can be added to it. The heat equation run backwards from a measured profile grows every small ripple, so the data fix no useful answer.
:::

::: misconception mis:pde-finer-grid (A finer grid in space never hurts)
For the explicit method the time step must obey $D\,\Delta t/h^2 \le 1/2$ (@sec:pde-grids). Halve the spacing at a fixed step, and $r$ grows four times, so a stable run can blow up. To keep it stable the step must shrink four times, and a run in one dimension then costs eight times as much. On a plate, Jacobi sweeps need four times as many sweeps when the spacing is halved.
:::

::: misconception mis:pde-scale-free (Diffusion is fast at small and large scales alike)
The time grows as the square of the length (@sec:pde-diffusion). Oxygen crosses a cell of \qty{10}{\mu m} in water in about \qty{24}{ms}, but it would need seven and a half years to cross \qty{1}{m}. The dye of the lab spreads to the width \qty{14.4}{mm} in three days, and to twice that only in twelve (@sec:pde-dye-lab). That is why large animals pump blood, and why a stirred cup mixes in seconds.
:::
