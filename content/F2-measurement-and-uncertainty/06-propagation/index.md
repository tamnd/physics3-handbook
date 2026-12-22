---
title: Propagation of uncertainty
---

::: figure fig:prp-opening {fig=f2-06-opening width=1}
The height of a tree from an angle. (a) You stand at the distance $d$ from the foot of a tree, hold your phone at your eye, and tilt it until its edge points at the top. The phone reads the angle $\theta$, and the top is $H = d \tan\theta$ above the phone. (b) The standard uncertainty $u(H) = d\,u(\theta)/\cos^2\theta$ against $\theta$ for $d = \qty{20}{m}$ and $u(\theta) = 0.5$ degree. It is small at small angles and grows fast beyond 70 degrees; at 40 degrees, $H = \qty{16.78}{m}$ with $u(H) = \qty{0.30}{m}$.
:::

Stand 20 m from a tree, sight its top along the edge of your phone, and read the angle on the phone: 40 degrees. The top is $\qty{20}{m} \times \tan 40^\circ = \qty{16.78}{m}$ above your eye. Your hand shakes, and the angle is known to about half a degree. How well do you know the height?

The answer is not "to half a degree". The angle and the height have different units, and the formula turns one into the other. A step of half a degree moves $\tan\theta$ more at 80 degrees than at 40. The same unsteady hand thus gives a height known to 0.30 m from 20 m away and far worse from close up. @fig:prp-opening shows the uncertainty of the height grow with the angle. The tool that turns an uncertainty of an input into an uncertainty of the output is a derivative.

Chapter 5 found each contribution by changing one input at a time. This chapter finds it from the slope of the model, the sensitivity coefficient. It starts with one input and the tangent line, then derives the law of propagation of uncertainty for many independent inputs. For products and powers the law becomes a rule for relative uncertainties, with the factor 2 on the period of a pendulum. The same law also designs a measurement: how many swings to time, and where to stand to sight a tree. Then it finds where the law fails, at steep angles and near a zero, and gives the check that catches it. Cavendish's density of the Earth becomes a value of the gravitational constant $G$. The lab measures a tree from three distances.

## Goals

After this chapter you can:

- propagate the uncertainty of one input through a function with its derivative, $u(y) = \lvert f'(x) \rvert u(x)$, and see it as the slope of a tangent line;
- derive the law of propagation of uncertainty for independent inputs from a first-order Taylor expansion, and state its conditions;
- use the rule for the relative uncertainties of products and powers, and derive it from the law;
- design a measurement by propagation: the number of periods to time, the best angle to sight a tree, the length of a pendulum;
- find where the linear law fails, by the second-order term and by the check with $f(x \pm u)$;
- propagate Cavendish's density of the Earth to a value of $G$, with the contribution of each input.

## Are you ready?

This chapter uses Chapter 5, the measurement model and the combined standard uncertainty (@sec:bdg-measurement-model, @sec:bdg-combining), and Chapter 3, the density of the Earth (@sec:rep-cavendish). It uses the derivatives of a power, of $\sin$ and of $\tan$. Try the questions.

::: check chk:prp-ready
1. Find the derivatives of $x^3$, $\sqrt{x}$, $1/x$ and $\tan x$.
2. For $y = 5x$, $x$ has $u(x) = 0.2$. Find $u(y)$. (@sec:bdg-combining)
3. Two independent inputs contribute 0.24 and 0.22 to $u_\mathrm{c}(y)$. Find $u_\mathrm{c}(y)$. (@sec:bdg-combining)
4. Find $\tan 40^\circ$, $\tan 45^\circ$ and $\tan 85^\circ$ to three digits.
5. Cavendish's 23 values of the second wire have the mean 5.483 and $s(\bar{q}) = 0.040$. Find the relative standard uncertainty of the mean in percent. (@sec:rep-cavendish)
:::

## Predict

Before you read on, write down your answers. (1) The side of a square is known to 1 percent. Is its area known to 1, 2 or 4 percent? (2) You sight a tree with an angle known to half a degree. Should you stand close, so that the angle is steep, or far? (3) A pendulum length is known to 0.25 percent and its period to 0.11 percent. Which input contributes more to $u_\mathrm{c}(g)$? @sec:prp-products, @sec:prp-design and @sec:prp-misconceptions give the answers, and @exr:prp-predict-check asks you to check yours.
