---
title: Contour integration
---

White light that passes through a glass prism leaves it as a fan of colours, with the blue bent more than the red (@fig:ctr-opening). The refractive index of the glass is a little larger for blue light than for red, and it grows faster as the colour moves on toward the ultraviolet. In the ultraviolet the glass stops being clear and absorbs the light. The two facts are tied. A material whose index changes with the frequency must absorb at some frequency, and the absorption fixes how the index changes. The tie comes from causality: the charges of a material cannot answer a light wave before the wave arrives. An answer that never comes before its cause is a **causal response**.

::: figure fig:ctr-opening {fig=f4-02-opening width=1}
(a) A glass prism turns a ray of white light into a fan of colours; the red ray (accent) is bent less than the blue one (ink). (b) A model medium with one absorption line at the angular frequency $\omega_0$: the refractive index $n$ (ink) and the extinction index $\kappa$ (accent) against $\omega/\omega_0$, computed from the response @eq:ctr-opening-response with $\omega_\mathrm{p} = 0.6\,\omega_0$ and $\gamma = 0.05\,\omega_0$. Below the line $n$ rises with the frequency, and $\kappa$ is large only near the line. (c) The two poles of the response in the plane of a complex frequency, at $\omega = \pm\omega_\mathrm{d} + i\gamma$ (dots), both in the upper half plane.
:::

A model makes the tie concrete. Each charge of the medium is a damped oscillator of F3, Chapter 13, with its own frequency $\omega_0$ and the damping rate $\gamma$. Driven by the field of a light wave as $e^{i\omega t}$, it answers with the factor
$$ \chi(\omega) = \frac{\omega_\mathrm{p}^2}{\omega_0^2 - \omega^2 + 2i\gamma\omega} , $$ {#eq:ctr-opening-response}
where the constant $\omega_\mathrm{p}$ measures how many charges there are. The factor $\chi(\omega)$, the ratio of the answer to the push at each frequency, is the **response function** of the medium. Panel (b) of @fig:ctr-opening shows the index and the absorption that follow from $\chi$. Panel (c) shows something that the graph against a real $\omega$ hides. As a function of a complex $\omega$, $\chi$ is analytic everywhere but at two points, its poles, where the denominator is zero, and both poles lie on one side of the real axis. This chapter shows that the side is set by causality, and that the position of the poles ties the index to the absorption.

The tool is the integral of an analytic function along a path in the complex plane. Round a closed path the integral is zero, unless the path encloses a point where the function blows up. Then the integral is $2\pi i$ times one number that belongs to the point, its residue. These two facts compute real integrals that resist the methods of F3, and they turn the answer of a system to a push into a statement about where the poles of its response lie.

The chapter first integrates along paths and finds when the integral does not depend on the path (@sec:ctr-paths). Cauchy's formula then gives the value of an analytic function inside a closed path from its values on the path, and the mean value of a potential on a circle (@sec:ctr-cauchy-formula). Poles and their residues come next (@sec:ctr-laurent), and then the residue theorem, which computes real integrals by closing the path at infinity (@sec:ctr-residues). The second half of the chapter finds the poles of the response of an oscillator (@sec:ctr-response), turns causality into the **Kramers-Kronig relations**, two integrals that give the index from the absorption and the absorption from the index (@sec:ctr-kramers-kronig), and computes the index of water in the visible from its measured absorption (@sec:ctr-water-lab).

Math 3.0 gives the proofs. Contour integrals, Cauchy's theorem and formula, Laurent series and residues are in math3:N5, and the Hilbert transform, which the Kramers-Kronig relations use, is in math3:N8. Here each result comes with a picture or a short argument, and each method ends with a number that you can check.

## Goals

After this chapter you can:

- compute integrals along paths in the complex plane, and say when the integral does not depend on the path;
- use Cauchy's integral formula to find the value of an analytic function from its values on a closed path, and use the mean-value rule of a potential;
- find the Laurent series and the residue of a function at a pole;
- evaluate real integrals of physics with the residue theorem, closing the path at infinity;
- read the causality of a response in the half plane where its poles lie, and derive the Kramers-Kronig relations;
- compute the refractive index of water in the visible from its measured absorption.

## Are you ready?

This chapter uses the complex numbers of F3, Chapter 1, the geometric series of F3, Chapter 2, the line integrals of F3, Chapter 7, Green's theorem of F3, Chapter 8, and the complex derivative of Chapter 1. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:ctr-ready
1. Write the circle of radius 2 round the point $1 + i$ as a moving point $z(t)$, $0 \le t \le 2\pi$, and find $\mathrm{d}z/\mathrm{d}t$. (F3, Chapter 1, Complex numbers)
2. Sum the geometric series $1 + w + w^2 + \cdots$ for $|w| < 1$, and write $1/(1 - z/2)$ as a power series. For which $z$ does it converge? (F3, Chapter 2, Series)
3. Compute the line integral of $\mathbf{F} = (-y, x)$ once round the unit circle, counterclockwise. (F3, Chapter 7, Circulation)
4. Compute the same integral with Green's theorem in the plane. (F3, Chapter 8, Stokes' theorem)
5. Find the derivative of $1/(z - 2)$. Where is the function analytic? (Chapter 1, The complex derivative)
:::

## Predict

::: figure fig:ctr-predict {fig=f4-02-predict width=0.8}
Three closed paths, each run once counterclockwise: the unit circle round $0$, the square with the corners $\pm 1 \pm i$ round $0$, and the square with the corners $2 \pm i$ and $4 \pm i$, which leaves $0$ outside. The point $0$ (dot), where $1/z$ blows up.
:::

Before you read on, write down your answer to this question about @fig:ctr-predict. @sec:ctr-paths finds that the integral of $1/z$ once round the unit circle is $2\pi i$. What is the integral of $1/z$ once round the square that encloses $0$: larger, because the path is longer, or the same? And what is it round the square that leaves $0$ outside? @ex:ctr-square answers the first question, and @exr:ctr-predict-check the second.
