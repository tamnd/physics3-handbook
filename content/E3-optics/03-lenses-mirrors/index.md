---
title: Lenses and mirrors
---

Point the camera of a phone at a room. The whole room, with the people, the windows and the far wall, appears on a sensor about \qty{6}{mm} across. A few millimetres of curved glass and plastic in front of the sensor do this (@fig:lns-opening). The pinhole camera of Chapter 1 also makes an image, but its hole lets in so little light that the image is dim. A lens takes in a wide cone of rays from each point of the room. It brings them together again at one point of the sensor.

::: figure fig:lns-opening {fig=e3-03-opening width=1}
A phone camera, not to scale. The rays from the head of a person \qty{3.0}{m} away go through the whole width of the lens. They meet again at one point of the sensor, about \qty{4.26}{mm} behind the lens. The rays from the feet meet at another point. So the image of the person on the sensor is upside down and about \qty{2.5}{mm} tall.
:::

How can a piece of curved glass send every ray from one point to one other point? This chapter answers the question with Snell's law of Chapter 2 and one approximation. The rays that make an image stay close to the axis of the lens, so the sines of their angles are close to the angles. With this **paraxial approximation**, one spherical surface already makes an image (@sec:lns-surface). Two surfaces close together make a thin lens, and one equation gives the place of the image for every lens (@sec:lns-thin-lens). With three easy rays you can draw the image, find its size and say if it is real or virtual (@sec:lns-images). Curved mirrors follow the same equation (@sec:lns-mirrors). The second half of the chapter writes a whole system of lenses as a product of matrices. It shows why the edges of a cheap photo are blurred and fringed with colour. Then you measure the focal length of a lens with the torch of a phone.

You need Snell's law and the apparent depth of Chapter 2, similar triangles, and the small-angle forms $\sin\theta \approx \tan\theta \approx \theta$.

## Goals

After this chapter you can:

- find the image of a point made by one spherical surface in the paraxial approximation;
- use the lensmaker's equation and the thin lens equation, and find the optical power of a lens in dioptres;
- draw the principal rays of a converging and of a diverging lens, and find the place, the size and the kind of an image;
- do the same for concave and convex mirrors;
- write a system of lenses as a product of ray matrices, and find its focal length and its principal planes;
- describe spherical and chromatic aberration and the ways to make them smaller;
- measure focal lengths with a phone torch and a card, and test the thin lens equation.

## Are you ready?

This chapter uses Snell's law, the law of reflection and the apparent depth of Chapter 2, and the pinhole camera of Chapter 1. Try the questions. If an answer is wrong, read the section that the question names.

::: check chk:lns-ready
1. A ray goes from air into glass with $n = 1.52$ at $10.0^\circ$ from the normal. Find the angle in the glass, and compare it with the angle from $\theta_2 \approx \theta_1/n$. (Chapter 2, @sec:rfr-snell)
2. A coin lies \qty{30}{cm} below the surface of still water. How deep does it seem from straight above? (Chapter 2, @sec:rfr-plates-prisms)
3. A ray meets a flat mirror at $25^\circ$ from the normal. Find the angle between the incident ray and the reflected ray. (Chapter 2, @sec:rfr-reflection)
4. A pinhole camera is \qty{0.10}{m} deep. Find the height of the image of a tree \qty{8.0}{m} tall at \qty{40}{m}. Is the image upright? (Chapter 1, @sec:lit-rays)
5. Solve $1/x + 1/40 = 1/30$ for $x$. Find the angle in degrees of a ray that rises \qty{2.0}{mm} over \qty{100}{mm}, with $\tan\alpha \approx \alpha$.
:::

## Predict

::: figure fig:lns-predict {fig=e3-03-predict width=0.75}
A lens throws a sharp image of a lamp onto a white card. The image is upside down. A hand covers the top half of the lens.
:::

Before you read on, write down your answer to this question about @fig:lns-predict. A lens throws the image of a lamp onto a card. Now you cover the top half of the lens with your hand. Does the top half of the image go away, does the bottom half go away, or does the whole image stay? @ex:lns-half-lens gives the answer.
