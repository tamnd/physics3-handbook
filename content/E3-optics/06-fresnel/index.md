---
title: The Fresnel equations
---

Stand in a lit room by day and look out of the window. You see the street, and only a faint ghost of the room lies on the glass. After dark the same window turns into a mirror: you see the room and yourself, and the street is gone. Go out to a lake at sunset, and the water is a bright sheet of light. At noon the same water lets you see the stones on the bottom (@fig:frs-opening).

::: figure fig:frs-opening {fig=e3-06-opening width=1}
Reflection from glass and water. (a) A window by day: the street outside is bright, and the faint image of the room on the glass is hard to see. (b) The same window at night: the street is dark, and the image of the lit room is plain. (c) A lake with the Sun high: the light falls on the water near the normal, and most of it goes in. (d) A lake at sunset: the light meets the water near grazing, and much of it comes back.
:::

Chapter 2 told us where reflected and refracted light goes (@sec:rfr-reflection, @sec:rfr-snell). It did not tell us how much goes each way. So does the window reflect more at night, and how much of the sunset comes back from the lake? Chapter 5 found that the glare of a lake is polarized but did not say why (@sec:pol-nature). The answers come from the fields of the light wave. At the surface the fields on the two sides must fit together, and this fit fixes the reflected and the transmitted waves.

This chapter first finds the rules that the fields obey at a boundary (@sec:frs-boundary). From these rules it derives the Fresnel equations for the reflected and the transmitted amplitudes (@sec:frs-coefficients). Then it turns amplitudes into powers, and finds how much light a window, a lake and a camera lens reflect (@sec:frs-energy). Next it finds the angle at which one polarization is not reflected at all (@sec:frs-brewster), and looks inside total internal reflection (@sec:frs-tir). It ends with a lab that finds this angle with a laptop screen (@sec:frs-brewster-lab).

## Goals

After this chapter you can:

- state the boundary conditions for the fields of light, and derive the laws of reflection and refraction from them;
- sort light at a surface into its s and p parts, and derive the Fresnel equations for each;
- find the reflectance and the transmittance of a surface, and check that they add to 1;
- estimate how much light a window, a lake, a stack of plates and a camera lens reflect;
- find Brewster's angle, and explain why glare is polarized;
- describe the phase change and the evanescent wave in total internal reflection.

## Are you ready?

This chapter uses Snell's law and the critical angle of Chapter 2, the irradiance of Chapter 1 and the plane waves of E1. Try the questions, and if an answer is wrong, read the section that the question names.

::: check chk:frs-ready
1. Light in air meets glass with $n = 1.52$ at $50^\circ$ from the normal. Find the angle of refraction. (Chapter 2, @sec:rfr-snell)
2. Find the critical angle for light that goes from the same glass into air. (Chapter 2, @sec:rfr-tir)
3. A plane wave in vacuum has the field amplitude $E_0 = \qty{100}{V/m}$. Find its irradiance. (Chapter 1, @sec:lit-em-wave)
4. The same field amplitude, $E_0 = \qty{100}{V/m}$, is in glass with $n = 1.50$. Find the amplitude $B_0$ of the magnetic field. (E1, Chapter 13, @sec:emw-wave-equation)
5. Write $\sin(\alpha - \beta)$ and $\cos(\alpha + \beta)$ in terms of the sines and cosines of $\alpha$ and $\beta$. (F3, Chapter 1)
:::

## Predict

::: figure fig:frs-predict {fig=e3-06-predict width=0.75}
A lamp and a sheet of clear glass. (a) The eye looks at the sheet along its normal and sees a faint image of the lamp. (b) The eye looks at the sheet near grazing, at $85^\circ$ from the normal, and the lamp is moved to reflect into the eye.
:::

Before you read on, write down your answer to this question about @fig:frs-predict. In each case, what fraction of the light of the lamp does the sheet reflect into the eye? Make a guess for each, and say which image is brighter and by how much. @sec:frs-energy gives the answer.
