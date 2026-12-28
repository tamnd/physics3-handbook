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

::: note {for=history}
Carl Runge published his function in 1901, in a paper on interpolation at equally spaced ordinates [@runge1901]. He showed that the polynomials through more and more points of $1/(1 + 25x^2)$ diverge near the ends, while they converge in the middle. He traced the effect to the complex points where the function has poles, as @sec:drv-interpolation does. Chebyshev had studied the polynomial of least maximum size, which gives the nodes of @eq:drv-chebyshev, half a century before.
:::

::: note {for=history}
Draughtsmen and shipbuilders bent thin strips of wood, called splines, through pegs to draw the lines of hulls. Isaac Schoenberg took the name for piecewise polynomials joined with continuous derivatives, in a paper of 1946 on smoothing tables of data [@schoenberg1946]. The cubic spline is close to the shape of a bent strip, which takes the least energy of bending. Splines and their relatives spread with computers, into the design of car bodies and of typefaces.
:::

::: note {for=history}
Abraham Savitzky and Marcel Golay were chemists who smoothed spectra recorded at equal steps. In 1964 they printed tables of fixed weights for local least-squares polynomials, for the smoothed value and for its derivatives [@savitzky1964]. The line through a window in @sec:drv-noisy-data is the simplest case. The weights let a small computer smooth a record with a few multiplications per point. The paper became one of the most cited in its journal.
:::

## Where it goes

Chapter 5 asks how far the phone of @sec:drv-phone-lab moved, from its accelerometer. @exr:drv-phone-sum gives a first taste of the answer. It also applies Richardson extrapolation to the trapezoidal rule, which gives the method of Romberg. Chapter 6 replaces the derivatives in an equation of motion by differences, and its errors have the orders found here. Chapter 9 writes the second derivative of a wave function as @eq:drv-second on a grid. Floating-point round-off, the cause of the V shapes, is treated in Chapter 2. Chapter 10 treats filters, of which the line through a window is a simple case. Taylor's theorem with its remainder is treated as mathematics in math3:N1, and interpolation and splines in math3:C1.

## Other books

Press and his coauthors [@press2007] treat numerical derivatives in their Section 5.7. They give the best steps, Richardson's table and a practical routine with an error estimate. Newman [@newman2013] treats derivatives in his Chapter 5, with the balance of truncation and round-off and short programs in Python. Higham [@higham2002] gives the rounding model behind @eq:drv-forward-bound, and the lemma of Sterbenz, with full proofs. Trefethen [@trefethen2019] explains interpolation at Chebyshev points and the Runge phenomenon in short chapters, each with a few lines of code. Press and his coauthors give the spline of @eq:drv-spline-system with a routine in their Section 3.3. Their Section 14.9 treats the filter of Savitzky and Golay.
