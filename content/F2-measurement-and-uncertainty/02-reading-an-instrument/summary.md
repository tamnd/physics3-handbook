---
title: Summary
---

- A reading is one value from the list an instrument can show; behind it lies an interval of values that all give the same reading. A ruler, a caliper and a phone read one coin with intervals that differ in width by a factor of 100.
- The resolution $\delta x$ is the smallest change of the quantity that changes the reading. Rounding leaves the half-width $a = \delta x/2$ about the reading. Truncation leaves it about $r + \delta x/2$, so the reading needs the correction $+\delta x/2$. On an analogue scale the half-width is a judgement, widened by the marks and by parallax.
- The standard uncertainty is the uncertainty written as a standard deviation. If the value lies for sure in an interval centred on the reading and nothing favours any part of it, the distribution is rectangular and $u = a/\sqrt{3}$. Then $\pm u$ holds 57.7 percent, not 68 percent.
- The difference of two independent rounded readings is triangular, with $u = a_\mathrm{T}/\sqrt{6}$ and $a_\mathrm{T} = 2a$. A sine swing read at an unrelated time is U-shaped, with $u = a/\sqrt{2}$. A certificate that states $U$ and $k$ gives $u = U/k$.
- Calibration compares an instrument with standards. The correction $C$ is minus the error of indication, $y = r + C$, and $u^2(y) = u^2(r) + u^2(C)$ if the two errors are independent, the reading is near a calibration point, and the instrument has not changed. A maximum permissible error bounds a whole class and gives only a rectangle, with no correction.
- A Type B evaluation finds a standard uncertainty from knowledge rather than repeated readings: bounds, shape, divisor, and a record of each choice. If it is trusted to a relative amount $\Delta u/u$, it has about $\tfrac12 (\Delta u/u)^{-2}$ degrees of freedom.
- A phone samples at the rate $f_\mathrm{s}$, $\Delta t = 1/f_\mathrm{s}$ apart. A period from $N$ periods has $u(T) = \Delta t/(N\sqrt{6})$ if the noise is small against the drop of the signal over one interval, the period is not a whole number of intervals, and the phase is unknown. Once the noise decides, a faster rate is worse. Time comes from the timestamps, not the nominal rate.
- In the simulated lab the spring period is 0.8110(4) s at 50 Hz, where sampling decides, and 0.8115(8) s at 200 Hz, where noise decides. The two results are compatible.
- Six misconceptions are to be avoided. A reading is not uncertain by its smallest division, nor by half of it, and a digital display is not exact. Type B is not a guess, not every distribution is normal, and a faster rate is not always better.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $r$ | a reading of an instrument | @sec:ins-resolution |
| $\delta x$ | the resolution of an instrument, the step of its display | @sec:ins-resolution |
| $a$ | the half-width of the interval behind a reading | @sec:ins-resolution |
| $u$ | a standard uncertainty | @sec:ins-rectangular |
| $p(x)$ | a probability density | @sec:ins-rectangular |
| $a_\mathrm{T}$ | the half-width of a triangular distribution | @sec:ins-other-shapes |
| $U$ | an expanded uncertainty from a certificate | @sec:ins-other-shapes |
| $k$ | a coverage factor | @sec:ins-other-shapes |
| $C$ | a correction | @sec:ins-calibration |
| $y$ | a corrected result | @sec:ins-calibration |
| $a_0$ | the constant term of the maximum permissible error of a tape | @sec:ins-calibration |
| $b_0$ | the length term of the maximum permissible error of a tape | @sec:ins-calibration |
| $\nu$ | the degrees of freedom of an uncertainty | @sec:ins-type-b |
| $f_\mathrm{s}$ | a sampling rate | @sec:ins-clock-sampling |
| $\Delta t$ | a sampling interval | @sec:ins-clock-sampling |
| $N$ | the number of periods timed at once | @sec:ins-clock-sampling |
| $A$ | the amplitude of an acceleration | @sec:ins-clock-sampling |
| $\omega$ | an angular frequency | @sec:ins-clock-sampling |
| $\sigma$ | the RMS noise of a sensor | @sec:ins-clock-sampling |
| $\delta$ | the half-width of a peak time set by the noise | @sec:ins-clock-sampling |
| $T$ | a period | @sec:ins-clock-sampling |
