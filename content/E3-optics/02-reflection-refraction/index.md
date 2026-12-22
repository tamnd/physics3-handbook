---
title: Reflection and refraction
---

Put a straw in a glass of water and look at it from the side. The straw seems to break at the surface, and the part under the water looks shorter and closer to the surface than it is. Now shine a laser pointer through the side of a plastic bottle into a jet of water that leaves a hole in the bottle. The light does not go on in a straight line. It follows the jet down its curve, and a red spot shines where the jet breaks up in the sink (@fig:rfr-opening).

::: figure fig:rfr-opening {fig=e3-02-opening width=1}
(a) A straw in a glass of water, seen from the side. The rays from the part under the water bend at the surface, so that part seems to lie higher and the straw seems broken. (b) The beam of a pointer goes through the wall of a bottle into the jet of water that leaves a hole in the bottle. The light meets the surface of the jet at a large angle and is reflected back into the water each time. So it follows the jet down to the sink.
:::

These two sights hold the questions of this chapter. Why does light bend where it goes from water into air, and by how much? And why does the light in the jet stay in the water? The water is clear, and there is no mirror on it.

Both answers start from one number of Chapter 1, the refractive index $n$. First we look at mirrors, where a ray leaves at the angle at which it arrives (@sec:rfr-reflection). Then we cross into water or glass. There a ray bends by Snell's law, because the waves are slower, at $c/n$ (@sec:rfr-snell). Why should light obey these two rules? Both follow from one principle: light goes from one point to another along the path of least time (@sec:rfr-least-time). With them you can find how deep a pool seems from above, and how a window and a prism move a ray (@sec:rfr-plates-prisms). The second half of the chapter finds the angle at which light stays trapped in the water. The same trap works in prisms, in diamonds and in the optical fibres that carry the internet.

You need the sine and the tangent of an angle, similar triangles and, in one place, the derivative of a function of one variable.

## Goals

After this chapter you can:

- use the law of reflection to find the image in a plane mirror and the path of a ray between two mirrors;
- state Snell's law, use it at a boundary, and derive it from Huygens' wavefronts and from the principle of least time;
- find the apparent depth of a pool and the shift of a ray through a glass plate;
- find the deviation of a prism and its minimum, and use the minimum to measure an index;
- find the critical angle, explain total internal reflection, and use it in prisms and fibres;
- compute the numerical aperture of a fibre and the spread of a pulse in a step-index fibre;
- measure Snell's law in a water tank with a laser and compare with the index of water.

## Are you ready?

This chapter uses the refractive index and the optical path of Chapter 1 and the reflection of waves in M2. Try the questions. If an answer is wrong, read the section that the question names.

::: check chk:rfr-ready
1. Light goes from air into water, with $n = 1.333$. Find its speed in the water. What happens to its frequency and to its wavelength? (Chapter 1, @sec:lit-matter)
2. Light crosses \qty{3.0}{mm} of glass with $n = 1.52$ and then \qty{10.0}{mm} of air. Find the optical path and the time. (Chapter 1, @sec:lit-matter)
3. A wave on a rope meets a fixed end. Which way does the reflected pulse go, and is it upright or inverted? (M2, Chapter 7, Reflection and transmission)
4. Find $\sin 30^\circ$, $\sin 45^\circ$ and the angle whose sine is $0.75$. For a small angle in radians, how do $\sin\theta$ and $\tan\theta$ compare with $\theta$?
5. Find the value of $x$ at which $f(x) = (x - 2)^2 + 3$ has its least value, by setting the derivative to zero.
:::

## Predict

::: figure fig:rfr-predict {fig=e3-02-predict width=0.7}
A coin \qty{1.8}{cm} across lies on the bottom of an empty mug, \qty{8.0}{cm} deep and \qty{8.0}{cm} wide inside. Its centre is \qty{6.0}{cm} from the near wall. The eye looks down past the near rim at $45^\circ$ and sees the bottom only at the far corner, so the coin is hidden.
:::

Before you read on, write down your answer to this question about @fig:rfr-predict. You keep your eye where it is and pour water into the mug up to the rim. Does the coin stay hidden, does part of it come into view, or does the whole coin come into view? @ex:rfr-coin gives the answer.
