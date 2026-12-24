---
title: Bessel functions
---

Pluck a guitar string and you hear one clear note. Its overtones sit at 2, 3 and 4 times the lowest frequency, and the ear hears them as one pitch. Tap a drum head of the same size and you hear a thud with only a hint of pitch. The overtones of an ideal drum head sit at 1.593, 2.136 and 2.295 times the lowest (@fig:bsl-opening). Where do these odd numbers come from? And why does a telescope with a round mirror spread each star into a small disc with faint rings?

::: figure fig:bsl-opening {fig=f4-10-opening width=1}
The first six modes of an ideal drum head, a round membrane held at its rim. (a) Each mode seen from above at one moment: the parts that are up (accent) and down (grey), with the nodal lines between them (thin). Under each mode are its numbers $(n, k)$ and its frequency over the lowest. (b) The frequencies of the first ten modes over the lowest (accent dots), against the harmonics 1, 2, 3 and 4 of a string with the same lowest note (grey lines). No mode above the lowest falls on a harmonic.
:::

The answer starts with separation of variables, as in Chapters 7 and 9. A drum head is a disc, and its rim is the circle $r = a$ in polar coordinates, one coordinate held fixed. So the wave equation separates in $r$ and $\varphi$. The angle part is a cosine, as before. The radial part solves a new equation, Bessel's equation. Its solutions, the Bessel functions, swing up and down like a cosine that fades. Near the centre, though, they differ from any cosine, and their zeros are not evenly spaced. The frequencies of the drum are set by those zeros.

The chapter first separates the wave equation in a disc and in a long cylinder (@sec:bsl-cylinder). It builds the Bessel functions from a series, and finds their form far from the centre and their zeros (@sec:bsl-functions). The rim of a drum then picks out its modes, their frequencies and their nodal lines (@sec:bsl-drum). The same functions describe the hanging chain of Chapter 8 and the heating of a long can (@sec:bsl-chain-cylinder). Spherical Bessel functions, the Airy disc of a telescope and a phone lab on a real drum come in the second half.

Math 3.0 gives the proofs. Bessel functions are in math3:N23, and the Sturm-Liouville theory behind their orthogonality is in math3:N12. Here each result ends with a frequency, a time or an angle that you can measure.

## Goals

After this chapter you can:

- separate the wave equation and the heat equation in polar and cylindrical coordinates, and arrive at Bessel's equation;
- compute $J_n$ from its series, use its form far from the centre, and find its zeros;
- find the modes, the frequencies and the nodal lines of a round drum, and say which modes a strike sets ringing;
- solve the hanging chain and the heating of a long cylinder with $J_0$;
- use the spherical Bessel functions for the sound in a round room or a ball of air;
- find the size of the Airy disc, and the smallest angle that a round lens can resolve.

## Are you ready?

This chapter builds on five earlier tools. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:bsl-ready
1. The Laplacian in polar coordinates is $\nabla^2 f = f_{rr} + f_r/r + f_{\varphi\varphi}/r^2$. Use it to show that $f = r^2\cos 2\varphi$ has $\nabla^2 f = 0$. Check the answer in Cartesian coordinates. (F3, Chapter 9, The Laplacian)
2. A string \qty{65}{cm} long carries waves at \qty{285}{m/s}. Find its first three frequencies. (Chapter 7, The plucked string)
3. Sum the first four terms of $S(z) = \sum (-z)^k/(k!)^2$ at $z = 1.4458$. How close to zero is the sum? (Chapter 8, One form for many problems)
4. Put the equation $(xX')' - (4/x)X + \lambda xX = 0$ into the form of @eq:stl-form. Name $p$, $q$ and $w$. With which weight are two of its modes orthogonal? (Chapter 8, Real and orthogonal modes)
5. A mode of a rod fades as $e^{-\lambda t}$ with $\lambda = \qty{2.0e-3}{s^{-1}}$. How long does it take to fall to a tenth? (Chapter 7, Modes of a rod)
:::

## Predict

Before you read on, write down your answer to this question about @fig:bsl-predict. A drum head is struck once with a stick, first at its centre C and then halfway out to the rim at H. Which of the six modes of @fig:bsl-opening ring after the strike at C? Which ring after the strike at H? @exr:bsl-predict-check answers it with numbers.

::: figure fig:bsl-predict {fig=f4-10-predict width=0.8}
A drum head of radius $a$ seen from above, held at its rim. A stick strikes it once, either at the centre C or at the point H, halfway between the centre and the rim.
:::
