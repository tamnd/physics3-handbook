---
title: Polarization
---

Stand by a lake on a sunny afternoon and look across the water. A bright glare lies on the surface and hides what is below it. Put on polarizing sunglasses, and the glare fades so that you see the stones on the bottom. Tilt your head on one side, and the glare comes back, while the trees, the sky and the far shore hardly change (@fig:pol-opening).

::: figure fig:pol-opening {fig=e3-05-opening width=1}
A lake in the afternoon sun, as it looks through a sheet of polarizer. (a) The axis of the sheet is horizontal, as in sunglasses turned on one side, and a bright glare covers the water. (b) The axis is vertical, as in sunglasses worn the usual way, so the glare is much weaker and the stones on the bottom show. The trees and the far shore look much the same in both panels. Short lines on each sheet show its axis.
:::

To the eye the glare and the light from the trees look alike, since both are white and both can be bright. The difference lies in a property that the eye does not see: the direction in which the electric field of the light swings. E1 called this property the polarization of the wave (@def:emw-polarization). In the glare from the water the field swings mostly in the horizontal direction. The sheet in the sunglasses passes the vertical part of the field and absorbs the horizontal part. So it removes most of the glare but only half of the other light.

So what is different about the glare, and how can a sheet of plastic sort light that looks the same to the eye? This chapter takes the answer further than E1 did. It first describes every state of polarization with three numbers (@sec:pol-states), and then measures what a real polarizer does (@sec:pol-polarizers). Next it writes each state as a vector of two complex numbers and each optical element as a matrix (@sec:pol-jones). Last, it explains why a crystal of calcite shows two images of one dot (@sec:pol-birefringence). Thin plates of crystal then change one state into another (@sec:pol-wave-plates). The chapter looks for polarized light in the sky and in animals (@sec:pol-nature), and measures Malus's law with a phone and a laptop (@sec:pol-malus-lab).

## Goals

After this chapter you can:

- describe linear, circular and elliptical light as the path of the tip of $\mathbf{E}$, name its handedness, and write it as a Jones vector;
- use Malus's law for ideal and real polarizers, and Jones matrices for polarizers, rotators and plates;
- explain birefringence with the ordinary and the extraordinary ray, the indices $n_\mathrm{o}$ and $n_\mathrm{e}$, and the phase difference of a plate;
- make circular light from linear light with a quarter-wave plate, and explain the colours of stressed plastic between polarizers;
- measure Malus's law with the light sensor of a phone and a liquid-crystal screen.

## Are you ready?

This chapter uses the plane wave and the polarizer of E1 Chapter 13 and complex numbers. It also uses the $2 \times 2$ matrices of Chapter 3 and the optical path of Chapter 1. Try the questions, and if an answer is wrong, read the section that the question names.

::: check chk:pol-ready
1. Two ideal polarizers have their axes at $30^\circ$. Unpolarized light with the irradiance \qty{8.0}{W/m^2} falls on the first. Find the irradiance behind each sheet. (E1, Chapter 13, @sec:emw-plane-waves)
2. A wave moves along $z$ with $E_x = E_0\cos(\omega t - kz)$ and $E_y = E_0\cos(\omega t - kz)$. Along which direction does $\mathbf{E}$ swing, and what is the amplitude of the swing? (E1, Chapter 13, @sec:emw-plane-waves)
3. Write $i$, $-1$ and $(1 + i)/\sqrt{2}$ in the form $e^{i\varphi}$. Find $\lvert 3 + 4i \rvert$ and $(1 + i)(1 - i)$. (F3, Chapter 1)
4. Find the products $\mathsf{A}\mathsf{B}$ and $\mathsf{B}\mathsf{A}$ of the matrices $\mathsf{A}$ with the rows $(1,\ 0)$ and $(0,\ 0)$, and $\mathsf{B}$ with the rows $(\tfrac12,\ \tfrac12)$ and $(\tfrac12,\ \tfrac12)$. (Chapter 3, @sec:lns-matrices)
5. Red light of \qty{633}{nm} crosses a sheet of glass \qty{1.00}{mm} thick with $n = 1.515$. Find the optical path through the sheet, and the number of wavelengths that fit in the glass. (Chapter 1, @sec:lit-matter)
:::

## Predict

::: figure fig:pol-predict {fig=e3-05-predict width=0.75}
A clear crystal of calcite lies on a page with one black dot. (a) Seen from above, the dot shows twice, with the two images close together. (b) The same crystal turned by $90^\circ$ on the page, with the dots left out.
:::

Before you read on, write down your answer to this question about @fig:pol-predict. First you turn the crystal slowly on the page, and then you turn a polarizer sheet above it. What do the two dots do in each case? @sec:pol-birefringence gives the answer.
