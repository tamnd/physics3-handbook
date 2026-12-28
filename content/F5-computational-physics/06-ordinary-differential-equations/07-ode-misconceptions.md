---
title: Misconceptions
---

Four wrong ideas about differential equations on a computer, each with the evidence against it.

::: misconception mis:ode-stiff-fast (A stiff equation is one whose solution changes fast)
A solution that changes fast needs short steps for accuracy, and any method must take them. Stiffness is a different thing. The decay of bismuth-214 changes on the scale of 1723 s, yet Euler's method needs steps below 0.47 ms (@sec:ode-stiff). The limit comes from polonium, whose decay is over within a few milliseconds. Encke at perihelion turns fast, and needs steps of 0.374 days there. RK4 would stay stable with steps up to about 24 days, so the comet is not stiff. An equation is stiff when stability, not accuracy, sets the step of an explicit method.
:::

::: misconception mis:ode-small-forces (A force a million times weaker than gravity can be left out)
The jets of Encke are at most $3.55 \times 10^{-7}$ of the pull of the Sun, and the term of relativity $6.86 \times 10^{-8}$. Yet the jets cut the error after ten years from 25,741 km to 1132 km, and relativity cuts it to 114 km (@sec:ode-comet). A small force that changes the period moves every later return, and the shift grows with time. Even Uranus, whose pull in @tbl:ode-pulls never passes $2 \times 10^{-10}\ \mathrm{m/s^2}$, costs 2954 km when it is left out. Whether a force matters depends on the accuracy wanted and the length of the run, not on its size by itself.
:::

::: misconception mis:ode-adaptive-cheaper (An adaptive step is always cheaper than a fixed one)
On the orbit of Encke about the Sun, the adaptive step was 16 times cheaper than the fixed step for the same error (@exr:ode-tol-steps). With the Sun and the eight planets, it is the dearer of the two. Fixed steps of 0.125 days end 4 km off for 116,800 slopes. The adaptive step with $\mathrm{Tol} = 10^{-13}$ ends 13 km off for 121,968 (@sec:ode-encke-lab). The error of Mercury holds the step between 0.38 and 0.80 days throughout, so adapting gains nothing. Each adaptive step costs 12 slopes against 4. An adaptive step pays when the time scale changes along the run.
:::

::: misconception mis:ode-agree-sky (A code that matches the ephemeris to a few km knows the comet to a few km)
With short steps, the model of this chapter matches Horizons to within 6 km for ten years (@sec:ode-encke-lab). But Horizons itself knows the position of the comet only to 96 to 476 km, from the fit of its orbit to observations. The match tests the code and its model against the model of JPL, which uses the same data and almost the same forces. It says nothing about errors that both share, such as the fitted values of $A_1$ and $A_2$. Only new observations of the comet can test those.
:::
