---
title: Notes
---

## History

::: note {for=history}
Brook Taylor printed the series that bears his name in 1715, in a book on the calculus of finite differences [@taylor1715]. He reached it from a formula for interpolation with equal steps, by letting the step go to zero. So the series of @sec:drv-differences was born from differences, and the chapter uses it to go back the other way. The remainder in the form used here is due to Lagrange, late in the same century.
:::

::: note {for=history}
Lewis Fry Richardson solved equations of stress in a masonry dam on a grid, by hand, in 1911 [@richardson1911]. He saw that the results on two grids differed by an amount that shrank as the square of the spacing. He combined them to remove that term, as @eq:drv-richardson-step does for a derivative. He returned to the idea in 1927 with J. A. Gaunt, under the name "the deferred approach to the limit". Applied to the trapezoidal rule, the same table became the method of Romberg in 1955.
:::

::: note {for=history}
The laser instruments of Berlin 2009 measured the distance to each runner many times a second [@graubner2011]. The split times of @fig:drv-opening come from that record. The team gave Bolt's top speed as 12.34 m/s, reached at 67.9 m. His mean speed over the last 10 m, 11.90 m/s, is 3.6 percent below his best mean over 10 m. A speed from a laser record is itself a derivative of sampled positions, so it faces the questions of this chapter.
:::

## Where it goes

The second half of this chapter fits polynomials and splines through tabulated points, takes derivatives of noisy data, and measures a velocity with a phone. Chapter 5 applies Richardson extrapolation to the trapezoidal rule, which gives the method of Romberg. Chapter 6 replaces the derivatives in an equation of motion by differences, and its errors have the orders found here. Chapter 9 writes the second derivative of a wave function as @eq:drv-second on a grid. Floating-point round-off, the cause of the V shapes, is treated in Chapter 2. Taylor's theorem with its remainder is treated as mathematics in math3:N1.

## Other books

Press and his coauthors [@press2007] treat numerical derivatives in their Section 5.7. They give the best steps, Richardson's table and a practical routine with an error estimate. Newman [@newman2013] treats derivatives in his Chapter 5, with the balance of truncation and round-off and short programs in Python. Higham [@higham2002] gives the rounding model behind @eq:drv-forward-bound, and the lemma of Sterbenz, with full proofs.
