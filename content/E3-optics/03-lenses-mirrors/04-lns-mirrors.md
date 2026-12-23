---
title: Curved mirrors
---

A shaving mirror makes a face look larger, and the mirror on the side of a car makes the road behind look farther away. Both are curved mirrors. A curved mirror brings rays together by reflection, so it has a focus as a lens does. It also obeys the thin lens equation, with one change of sign.

## The focus of a concave mirror

Take a concave mirror, curved like the inside of a spoon, with its centre of curvature $C$ in front of it. Light from the left meets it. A ray parallel to the axis at the height $h$ meets the mirror where the normal goes through $C$ (@fig:lns-concave). Where does the reflected ray cross the axis? The normal makes the angle $\varphi \approx h/|R|$ with the axis. By the law of reflection the reflected ray makes the angle $2\varphi$ with the axis. So it crosses the axis at the distance $h/(2\varphi) = |R|/2$ in front of the mirror. This holds for every paraxial ray. So parallel rays meet at the focal point $F$, halfway between the mirror and $C$.

::: figure fig:lns-concave {fig=e3-03-concave width=1}
A concave mirror with its centre of curvature $C$ and its focal point $F$ halfway to the mirror. (a) Parallel rays near the axis meet at $F$. (b) A shaving mirror with $f = \qty{0.25}{m}$. A face at \qty{0.15}{m}, inside $F$, gives a virtual image \qty{0.375}{m} behind the mirror, upright and 2.5 times as large. The rays drawn back behind the mirror are dashed.
:::

## The mirror equation

What about a point that is not far away? Let a ray from a point $O$ on the axis rise at the angle $\alpha$. It meets the mirror where the normal makes the angle $\varphi$ with the axis. The reflected ray comes back down at the angle $\beta$ and crosses the axis at $I$. The normal halves the angle between the two rays, so $\varphi - \alpha = \beta - \varphi$, or $\alpha + \beta = 2\varphi$. In the paraxial approximation $\alpha \approx h/s_\mathrm{o}$, $\beta \approx h/s_\mathrm{i}$ and $\varphi \approx h/|R|$. The height cancels again, and $1/s_\mathrm{o} + 1/s_\mathrm{i} = 2/|R|$.

A mirror sends the light back to the left, where the object is. So a real image lies in front of the mirror, and there $s_\mathrm{i}$ is positive. With this rule a mirror obeys the thin lens equation,
$$ \frac{1}{s_\mathrm{o}} + \frac{1}{s_\mathrm{i}} = \frac{1}{f} , \qquad f = -\frac{R}{2} . $$ {#eq:lns-mirror}
A concave mirror has its centre to the left, so $R < 0$ and $f > 0$, like a converging lens. A convex mirror has $R > 0$ and $f < 0$, like a diverging lens. The size of the focal length is $|R|/2$ in both. A negative $s_\mathrm{i}$ means a virtual image behind the mirror. The magnification is $m = -s_\mathrm{i}/s_\mathrm{o}$, as for a lens.

The principal rays change a little. A ray parallel to the axis goes back through $F$, and a ray through $F$ comes back parallel. A ray through $C$ meets the mirror along the normal and goes straight back. A ray to the centre of the mirror leaves at the same angle on the other side of the axis.

A concave mirror gives the three cases of a converging lens. An object far beyond $C$ gives a small real image near $F$, upside down. A telescope collects starlight in this way. The headlamp of a car and a torch use the rays the other way round: a lamp at $F$ sends a parallel beam. An object inside $F$ gives a virtual image, upright and larger. For the shaving mirror of @fig:lns-concave (b), with $f = \qty{0.25}{m}$ and the face at \qty{0.15}{m}, $1/s_\mathrm{i} = 1/0.25 - 1/0.15$ gives $s_\mathrm{i} = -\qty{0.375}{m}$. So the image lies behind the mirror, with $m = 0.375/0.15 = +2.5$.

## The convex mirror

Why are the mirrors on shop corners and on cars curved outwards? For a convex mirror $f < 0$, so @eq:lns-mirror gives $s_\mathrm{i} < 0$ for every real object. The image is virtual, upright and smaller, and it lies between the mirror and $F$, behind the mirror (@fig:lns-convex). A small convex mirror shows a wide field: a whole lane of traffic, or a whole aisle of a shop.

::: figure fig:lns-convex {fig=e3-03-convex width=0.85}
A convex mirror with $f = -\qty{0.60}{m}$. The focal point $F$ and the centre $C$ lie behind the mirror. The ray parallel to the axis leaves as if it came from $F$, and the ray aimed at $C$ comes straight back. Drawn back (dashed), they meet at the top of a virtual image behind the mirror, upright and smaller. Not to scale.
:::

::: example ex:lns-car-mirror (The car in the mirror)
The mirror on the side of a car is convex, with $f = -\qty{0.60}{m}$. A car behind is \qty{10}{m} from the mirror, and the eye of the driver is \qty{1.0}{m} from it. Find the image and its magnification. How far away does the car seem?

*Estimate.* The car is far beyond $|f|$, so its image lies close to $F$, about \qty{0.6}{m} behind the mirror. The magnification is about $0.6/10 = 0.06$.

*Solution.* @eq:lns-mirror gives $1/s_\mathrm{i} = 1/(-0.60) - 1/10 = -\qty{1.767}{m^{-1}}$, so $s_\mathrm{i} = -\qty{0.566}{m}$. The magnification is $m = 0.566/10 = +0.0566$. The image is upright, $0.0566$ times as tall as the car, and $1.0 + 0.566 = \qty{1.566}{m}$ from the eye. For a car of height $h$ the image fills the angle $0.0566\,h/1.566 = h/(\qty{27.7}{m})$ at the eye. Seen directly, the car fills this angle at the distance \qty{27.7}{m}. In a flat mirror the car would seem $10 + 1.0 = \qty{11}{m}$ away.

*Check.* The eye judges the distance of a familiar car by its size. So the car seems about \qty{28}{m} away, while it is \qty{11}{m} away by the path of the light. For this reason some mirrors carry the words "objects in mirror are closer than they appear".
:::

::: check chk:lns-mirrors
1. A concave mirror has $R = -\qty{0.40}{m}$. Find its focal length, and the image of a lamp \qty{0.60}{m} in front of it.
2. A torch puts its lamp at the focal point of a concave mirror. What leaves the torch?
3. Why does a convex mirror give a virtual image of every real object?
4. You stand \qty{0.50}{m} in front of a mirror ball of radius \qty{0.10}{m}. Find the image distance and the magnification.
5. Where must a face be in front of a concave mirror with $f = \qty{0.25}{m}$ to give an upright image three times as large?
:::
