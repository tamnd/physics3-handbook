---
title: Summary
---

- Flight without air. With no air a ball from flat ground lands at $R_0 = v_0^2 \sin 2\theta/g$ (@sec:kck-flight-without-air). The drag on a ball at the speed $v$ is $(v/v_t)^2$ times its weight (@eq:kck-drag-weight). From $\qty{30}{°}$ to $\qty{60}{°}$, with quadratic drag, a constant $C_\mathrm{D}$ and no spin, the air takes less than 10 percent of the range when $(v_0/v_t)^2$ is less than about $0.13$ (@est:kck-air-small). The shot passes the test; a football, a ping-pong ball and a beach ball do not. A kick at $\qty{25}{m/s}$ goes $\qty{40.1}{m}$ at best with $C_\mathrm{D} = 0.25$, against $\qty{63.7}{m}$ with no air.
- The drag length. On a level path with a constant $C_\mathrm{D}$, the speed falls as $v = v_0 e^{-x/L_\mathrm{D}}$ with $L_\mathrm{D} = 2m/(\rho C_\mathrm{D} A) = v_t^2/g$ (@der:kck-drag-length). A football has $L_\mathrm{D} = \qty{75.4}{m}$ and a shot $\qty{2140}{m}$ (@sec:kck-drag).
- The drag crisis. The flow round a ball depends on $\mathrm{Re} = \rho v d/\eta$. For a smooth sphere $C_\mathrm{D}$ is about 0.4 to 0.5 from $\mathrm{Re} = 10^3$ to $2 \times 10^5$. It falls to about a quarter of that near $3 \times 10^5$, when the boundary layer turns turbulent and the wake narrows. The panels of a football move the crisis to $\mathrm{Re} = \qty{2.2e5}{}$ to $\qty{3.0e5}{}$, and the dimples of a golf ball move it lower still, below the speed of a drive.
- The Magnus force. A spinning ball turns its wake to one side and is pushed to the other: $\vec F_\mathrm{M} = \tfrac12 \rho C_\mathrm{L} A v^2 (\hat\omega \times \hat v)$, with $C_\mathrm{L}$ a function of the spin parameter $S = r\omega/v$ (@mod:kck-magnus). For a football $C_\mathrm{L}$ is about 0.25 near $S = 0.18$ (@sec:kck-magnus). Backspin lifts, topspin pushes down, and spin about a vertical axis pushes to the side toward which the front of the ball turns.
- The curve. The Magnus force does no work. With a constant $C_\mathrm{L}$ and no other force in the plane of the turn, it turns the ball on a circle of radius $R = 2m/(\rho C_\mathrm{L} A)$ (@der:kck-no-work). The sideways shift is $y = R - \sqrt{R^2 - x^2} \approx x^2/(2R)$ (@der:kck-shift). A free kick with $C_\mathrm{L} = 0.25$ has $R = \qty{75.4}{m}$ and bends about $\qty{4}{m}$ over $\qty{25}{m}$. Near the drag crisis, at a low spin, the force can reverse.

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| range with no air | $R_0$ | $v_0^2 \sin 2\theta/g$ | $\mathrm{m}$ |
| ratio of drag to weight | $F_\mathrm{D}/mg$ | $(v/v_t)^2$ | $1$ |
| drag length | $L_\mathrm{D}$ | $2m/(\rho C_\mathrm{D} A)$ | $\mathrm{m}$ |
| speed on a level path | $v$ | $v_0 e^{-x/L_\mathrm{D}}$ | $\mathrm{m/s}$ |
| Reynolds number | $\mathrm{Re}$ | $\rho v d/\eta$ | $1$ |
| spin parameter | $S$ | $r\omega/v$ | $1$ |
| Magnus force | $F_\mathrm{M}$ | $\tfrac12 \rho C_\mathrm{L} A v^2$ | $\mathrm{N}$ |
| radius of the curve | $R$ | $2m/(\rho C_\mathrm{L} A)$ | $\mathrm{m}$ |
| sideways shift | $y$ | $x^2/(2R)$ | $\mathrm{m}$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C_\mathrm{D}$ | the drag coefficient | @sec:kck-flight-without-air |
| $L_\mathrm{D}$ | the drag length | @sec:kck-drag |
| $\mathrm{Re}$ | the Reynolds number | @sec:kck-drag |
| $\eta$ | the viscosity of the air | @sec:kck-drag |
| $S$ | the spin parameter | @sec:kck-magnus |
| $C_\mathrm{L}$ | the lift coefficient | @sec:kck-magnus |
| $F_\mathrm{M}$ | the Magnus force | @sec:kck-magnus |
