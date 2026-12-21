---
title: The sky from your window
---

::: figure fig:sky-opening {fig=a1-01-opening width=1}
The sky to the north of Hanoi on the night of 1 January 2027, from 20:00 to 23:00, as a camera on a tripod records it in a stack of photos. The trails are computed with `skychart`, for the bright stars of the Bright Star Catalogue. Each star draws an arc of a circle, and all the circles have one centre, the north pole of the sky, $\qty{21}{°}$ above the horizon. Polaris, near the centre, hardly moves.
:::

Set a phone on a tripod, aim it north on a clear night and let it take a photo every 30 s for three hours. Stack the photos, and the stars draw arcs, as in @fig:sky-opening. The arcs are not random. They are parts of circles, and all the circles have the same centre. A star near the centre draws a short arc, and a star far from it draws a long one. In three hours each arc turns through the same angle, about $\qty{45}{°}$, an eighth of a full turn. The sky turns as one rigid body, about one point.

The question of this chapter is: why do the stars turn around one point? The short answer is that the Earth turns and we turn with it. The point is the place on the sky toward which the axis of the Earth points. The longer answer is the subject of the chapter. It gives you a model of the sky, a way to name every point on it, and a clock that keeps time by the stars and not by the Sun. With them you can say where a star stands at any time from any place. You can explain why the Sun is high in June and low in December, and you can find your latitude from the pole with a phone.

## Goals

After this chapter you can:

- describe the sky as a celestial sphere, and say what the model gets right and what it hides;
- give a position on the sky in altitude and azimuth and in right ascension and declination, and change one into the other by a rotation of vectors;
- show that the altitude of the celestial pole equals the latitude, and measure your latitude to about $\qty{1}{°}$ with a phone;
- tell the sidereal day from the solar day, explain the 3 min 56 s between them, and compute the local sidereal time;
- follow the Sun through the year on the ecliptic, and explain the seasons by the tilt of the axis, not by the distance;
- state that the axis of the Earth moves on a cone, the precession of the equinoxes, with a period of about 25 800 years.

## Are you ready?

This chapter uses angles in degrees and radians, the sine and the cosine of an angle, unit vectors and the dot product, and the turning of the Earth from M1. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:sky-ready
1. Write $\qty{1}{°}$ in radians, and $\qty{1}{rad}$ in degrees. (math3:S16)
2. A right triangle has the hypotenuse 1 and the angle $\qty{30}{°}$ at one corner. Find the side opposite that angle and the side next to it. (math3:S19)
3. Two unit vectors make the angle $\qty{60}{°}$. Find their dot product. The vectors $(1, 0, 0)$ and $(\cos\theta, \sin\theta, 0)$ are both unit vectors: what is their dot product? (math3:S19)
4. The Earth turns once in about 24 hours. Find its angular speed in degrees per hour and in radians per second. (M1, Chapter 8)
5. A point on a circle of radius $R$ turns through the angle $\theta$ about the centre. How long is the arc that it draws? (math3:S16)
:::

## Predict

@fig:sky-predict shows the sky of Hanoi at 20:00 on a night in January, with three stars marked. Star 1 is Kochab, low in the north and $\qty{16}{°}$ from the pole. Star 2 is Betelgeuse, high in the east. Star 3 is Canopus, low above the horizon in the south.

::: figure fig:sky-predict {fig=a1-01-predict width=0.9}
The sky of Hanoi at 20:00 on 1 January 2027, drawn as a band of the horizon all the way round, with north at both ends. Star 1 is Kochab in the north, star 2 is Betelgeuse in the east and star 3 is Canopus low in the south. The cross marks the north pole of the sky.
:::

Before you read on, write down your answers. Which of the three stars set before dawn, and which stays up all night? Of the two that set, which is above the horizon for the longer time, and about how long is it up? @sec:sky-celestial-sphere answers the first question, and @sec:sky-coordinates the other two.
