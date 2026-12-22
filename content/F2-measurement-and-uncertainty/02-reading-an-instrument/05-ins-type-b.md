---
title: Type B evaluation
---

Every standard uncertainty of this chapter came from knowledge, not from repeated readings. That is what the GUM calls a **Type B evaluation**: an evaluation of a standard uncertainty by any means other than the statistics of a series of readings [@jcgm2012vim]. Chapter 3 gives the other kind, the Type A evaluation, from the scatter of repeated readings.

## The sources

The GUM lists the information that a Type B evaluation may use [@jcgm2008gum]:

- the resolution of the display, as in @sec:ins-resolution;
- a calibration certificate, as in @sec:ins-calibration;
- the specification of the maker, or the maximum permissible error of a class;
- a value from a handbook, with the uncertainty that the handbook gives or the spread between handbooks;
- earlier measurements, and experience of how the instrument behaves.

Each source gives either bounds or a stated uncertainty. The recipe is the same each time. Find the bounds or the stated uncertainty. Choose the shape that the information supports: a rectangle for bare bounds, a triangle for a difference of two roundings, a U for a swing, a normal shape for $U$ and $k$. Divide by the divisor of the shape. Write down the source and the choice, so that a reader can follow them.

## How well is a Type B uncertainty known?

A Type B uncertainty rests on judgement, so it is uncertain itself. A rounding display gives hard bounds, and $u = \delta x/\sqrt{12}$ is known almost exactly. A maker's "$\pm 0.5$ percent" may be a cautious round number, and your judgement of a reading to "a fifth of a division" may be off by half. The GUM puts a number on this doubt. If you think your $u$ is reliable to a relative amount $\Delta u/u$, it counts as an estimate with about
$$ \nu \approx \frac{1}{2} \left( \frac{\Delta u}{u} \right)^{-2} $$
degrees of freedom [@jcgm2008gum]. A $u$ trusted to 25 percent has $\nu \approx 8$; one trusted to 50 percent has $\nu \approx 2$. Chapter 13 uses $\nu$ to choose the coverage factor of the final result.

This rule shows that a Type B uncertainty is not worse than a Type A one by nature. The standard deviation of five readings has $\nu = 4$ degrees of freedom (Chapter 3), so by the same rule it is itself uncertain by about 35 percent. The two types name two ways of reaching a standard uncertainty of the same kind.
