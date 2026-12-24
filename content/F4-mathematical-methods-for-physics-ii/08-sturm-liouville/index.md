---
title: Sturm-Liouville problems
---

Hang a light chain \qty{80}{cm} long from a hook, such as a ball chain of the kind used for bath plugs. Pull its lower end a little aside and let go. The chain swings almost as one shape, once in \qty{1.49}{s}, and it bends as it swings (@fig:stl-opening). Now hold the top and shake it from side to side, a little faster each time. Near \qty{1.54}{Hz} the chain takes a second shape, with a still point about \qty{15}{cm} above its lower end. On a uniform string the second mode has twice the frequency of the first, but on the chain it has 2.30 times. The modes of the chain are not sines. Which property of its equation still makes them real and orthogonal, and how can you estimate the lowest one without solving?

::: figure fig:stl-opening {fig=f4-08-opening width=1}
A light chain \qty{80}{cm} long hanging from a hook, in its first two modes, computed from the equation of @sec:stl-form. The height is measured up from the lower end, and the sideways swing is drawn much larger than in life. (a) The first mode at \qty{0.670}{Hz}, at its two extremes (accent); the lower end moves most. (b) The second mode at \qty{1.538}{Hz}, with a still point \qty{15.2}{cm} above the lower end. A uniform string would have its second mode at twice the first frequency.
:::

The answer takes a step back from Chapter 7. There the separated equation was always $X'' = -k^2 X$, and its modes were sines. A string of two densities, a hanging chain and a rod of changing section give other equations with other modes. Yet all of them share one form, the form of a Sturm-Liouville problem, and that form is enough. It makes the frequencies real and the modes orthogonal, with a weight inside the integral. It also gives a quick upper bound on the lowest frequency.

The chapter first puts the three problems into that form (@sec:stl-form). The form makes the eigenvalues real and the modes orthogonal with a weight, and it fixes the number of zeros of each mode (@sec:stl-eigen). Any start is then a sum of modes, with weights from overlaps, as in the sine series (@sec:stl-expansion). A guessed shape gives an upper bound on the lowest eigenvalue, the Rayleigh quotient (@sec:stl-rayleigh). A stiff rod is such a guess for the chain, and it swings \qty{1.9}{\%} faster. The polynomials of Legendre, Hermite and Laguerre are the modes of further problems of the same kind. A computer finds the modes of any chain by shooting, and a lab films a chain to test them.

Math 3.0 gives the proofs. The theory of Sturm-Liouville problems is in math3:N12, the spectral theorem behind it in math3:N9, and orthogonal polynomials in math3:N23. Here each result is used on a real chain or string, and each answer ends with a frequency that you can measure.

## Goals

After this chapter you can:

- put the equations of a string of varying density, a hanging chain and a rod of varying section into the Sturm-Liouville form;
- use the reality of the eigenvalues, the orthogonality of the modes with a weight, and the count of their zeros;
- expand a starting shape in modes, and read the mean-square error of a partial sum;
- estimate the lowest eigenvalue with the Rayleigh quotient of a trial shape.
- recognise the Legendre, Hermite and Laguerre polynomials as modes, each orthogonal with its own weight;
- find the eigenvalues of any such problem by shooting and bisection, and check the step size;
- measure the period and the second mode of a hanging chain from a video.

## Are you ready?

This chapter builds on four earlier tools. Integration by parts and eigenvalues come from F3, the physical pendulum from M2, and the separated modes from Chapter 7. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:stl-ready
1. For two functions $u$ and $v$ on $0 \le x \le L$, show that $\int_0^L (u''v - uv'')\,\mathrm{d}x = \bigl[u'v - uv'\bigr]_0^L$. (F3, Chapter 3, Integration by parts)
2. Find the eigenvalues and eigenvectors of the symmetric matrix with the rows $(2, 1)$ and $(1, 2)$. Check that the eigenvectors are perpendicular. (F3, Chapter 11, Real eigenvalues, perpendicular eigenvectors)
3. A uniform stiff rod \qty{80}{cm} long swings about one end, with $I = mL^2/3$. Find its period for small swings. (M2, Chapter 1, The physical pendulum)
4. Separate $\partial T/\partial t = D\,\partial^2 T/\partial x^2$ on a rod with both ends at \qty{0}{°C}. Which equation does the shape obey, and which shapes fit the ends? (Chapter 7, The product guess)
5. A cord with the tension \qty{4.0}{N} has the mass \qty{1.0}{g} per metre. Find its wave speed, and the frequency of the first mode of \qty{1.0}{m} of it held at both ends. (M2, Chapter 8, The modes of a string)
:::

## Predict

::: figure fig:stl-predict {fig=f4-08-predict width=1}
A string \qty{1.0}{m} long, held at both ends, made of a light cord on the left half and a cord four times as heavy per metre on the right half (thick line). Three candidate shapes of its first mode. In A the hump leans into the light half, in B it is symmetric about the knot, and in C it leans into the heavy half.
:::

Before you read on, write down your answer to this question about @fig:stl-predict. Which shape is the first mode, A, B or C? Is its frequency nearer that of a string made all of the light cord, or all of the heavy cord? @exr:stl-predict-check answers it with numbers.
