---
title: Images
---

The thin lens equation gives the place of an image. A photographer also wants its size, and needs to know if the image is upright and if a sensor can catch it. The same equation answers all three questions. With it we follow a camera and a projector, two lenses that work in opposite ways.

## Real and virtual images

Move an object towards a converging lens and watch the image (@fig:lns-image-distance). The thin lens equation gives $s_\mathrm{i} = s_\mathrm{o} f/(s_\mathrm{o} - f)$. Far from the lens, the image lies close to $F'$. As the object comes nearer, the image moves away from the lens. At $s_\mathrm{o} = 2f$ the image is at $s_\mathrm{i} = 2f$, and at $s_\mathrm{o} = f$ it goes off to infinity. For $s_\mathrm{o} > f$ the rays meet behind the lens, and a card put there shows the image. This is a **real image**.

::: figure fig:lns-image-distance {fig=e3-03-image-distance width=0.7}
The image distance $s_\mathrm{i}$ against the object distance $s_\mathrm{o}$ for a lens with $f = \qty{100}{mm}$, by the thin lens equation. For $s_\mathrm{o} > f$ the image is real, with $s_\mathrm{i} > 0$. For $s_\mathrm{o} < f$ it is virtual, with $s_\mathrm{i} < 0$. The dotted lines are the asymptotes $s_\mathrm{o} = f$ and $s_\mathrm{i} = f$. The dots mark $s_\mathrm{o} = 300$, 150 and \qty{60}{mm}.
:::

What happens when the object comes inside $F$? Then the lens cannot bend the rays enough to make them meet. They leave it spreading out, but less than before, as if they came from a point farther away in front of the lens. The equation gives $s_\mathrm{i} < 0$. The eye sees an image there, but a card at that place stays dark, because no light goes there. This is a **virtual image**. A plane mirror of Chapter 2 makes a virtual image too.

::: example ex:lns-half-lens (Half a lens)
Answer the question of @fig:lns-predict. A lens throws the image of a lamp onto a card, and a hand covers the top half of the lens. What happens to the image?

*Estimate.* Each point of the lamp sends rays to every part of the lens. So each half of the lens gets light from the whole lamp.

*Solution.* Take one point at the top of the lamp. Its rays fill the whole lens, and the lens brings all of them to one point at the bottom of the image. The hand stops the rays that meet the top half. The rays through the bottom half still reach the same point. The same holds for every point of the lamp. So the whole image stays, in the same place and as sharp as before. It is dimmer, because half of the light is stopped.

*Check.* Draw @fig:lns-principal-rays again with only the rays through the bottom half of the lens. They still meet at the top of the image. Did you predict this?
:::

## The magnification

How large is the image? The ray through the centre of the lens answers this. It goes straight from the top of the object to the top of the image. With the axis it makes two similar triangles, with the sides $h_\mathrm{o}$ and $s_\mathrm{o}$ on one side and $h_\mathrm{i}$ and $s_\mathrm{i}$ on the other (@fig:lns-real-virtual). The **lateral magnification** is the ratio of the heights,
$$ m = \frac{h_\mathrm{i}}{h_\mathrm{o}} = -\frac{s_\mathrm{i}}{s_\mathrm{o}} . $$ {#eq:lns-magnification}
The minus sign gives the way up. A real image, with $s_\mathrm{i} > 0$, has $m < 0$ and is upside down. A virtual image of a real object has $m > 0$ and is upright.

::: figure fig:lns-real-virtual {fig=e3-03-real-virtual width=1}
Two images made by a lens with $f = \qty{100}{mm}$. (a) An object at \qty{150}{mm} gives a real image at \qty{300}{mm}, upside down, with $m = -2$. (b) An object at \qty{60}{mm}, inside $F$, gives a virtual image at $-\qty{150}{mm}$, upright, with $m = +2.5$. The eye behind the lens sees it. The rays drawn back are dashed.
:::

@fig:lns-image-distance gives the three cases of a converging lens. An object beyond $2f$ gives a real image between $f$ and $2f$, smaller and upside down, such as $m = -0.5$ for $s_\mathrm{o} = \qty{300}{mm}$. An object between $f$ and $2f$ gives a real image beyond $2f$, larger and upside down. An object inside $f$ gives a virtual image, upright and larger. This is a magnifying glass. In @fig:lns-real-virtual (b) an object at \qty{60}{mm} gives an image at \qty{150}{mm} in front of the lens, with $m = +2.5$. A diverging lens gives a virtual image for every real object, upright and smaller.

## The image of a far object

For an object far away, $s_\mathrm{o} \gg f$, the thin lens equation gives $s_\mathrm{i} \approx f$. The images of all far objects lie in the focal plane, the plane through $F'$ at right angles to the axis. An object that covers the small angle $\theta$ gives an image of the height $f\theta$, because the ray through the centre is not turned. A lens with $f = \qty{100}{mm}$ makes an image of the full Moon, about $9.0 \times 10^{-3}$ rad across, that is \qty{0.90}{mm} wide. A lens of longer focal length gives a larger image of the same far object. So long lenses are used for photos of birds and of the Moon.

A camera has to put the image of a nearer object onto the same sensor, so its lens moves away from the sensor to focus. How far must it move? The example shows that this depends on the focal length.

::: example ex:lns-phone (A person on a phone camera)
A phone camera has a lens with $f = \qty{4.25}{mm}$. A person \qty{1.75}{m} tall stands \qty{3.0}{m} away. Where is the image, and how tall is it?

*Estimate.* The person is far away compared with $f$, so $s_\mathrm{i} \approx \qty{4.25}{mm}$ and $m \approx -4.25/3000 \approx -1.4 \times 10^{-3}$. The image is about \qty{2.5}{mm} tall.

*Solution.* @eq:lns-thin-lens gives $1/s_\mathrm{i} = 1/4.25 - 1/3000$, so $s_\mathrm{i} = \qty{4.2560}{mm}$. This is \qty{6.0}{\micro m} behind the focal plane. By @eq:lns-magnification, $m = -4.2560/3000 = -1.419 \times 10^{-3}$. The image is $1750 \times 1.419 \times 10^{-3} = \qty{2.48}{mm}$ tall and upside down.

*Check.* The sensor is about \qty{6}{mm} across. At \qty{3.0}{m} it holds a scene $6/(1.419 \times 10^{-3}) = \qty{4.2}{m}$ across, a whole wall of a room. To focus from far away to \qty{3.0}{m}, the lens moves by only \qty{6}{\micro m}.
:::

## The camera and the projector

A camera and a projector use the same lens in opposite ways (@fig:lns-camera). A camera takes a large scene far away and makes a small real image close behind the lens. A projector takes a small bright slide close in front of the lens and makes a large real image on a far screen. In both the image is upside down. How then does a projector show an upright picture? The slide goes in upside down. A camera reads its sensor in the reverse order, so the photo is upright.

::: figure fig:lns-camera {fig=e3-03-camera width=1}
(a) A camera, not to scale. A far object gives a small real image close to the focal plane, on the sensor. To focus on a near object, the lens moves away from the sensor. (b) A projector. A slide a little outside $F$ gives a large real image on a far screen. Both images are upside down.
:::

::: example ex:lns-projector (A slide projector)
A projector has a lens with $f = \qty{100}{mm}$ and a slide \qty{36}{mm} wide. The screen is \qty{3.0}{m} from the lens. Where must the slide be, and how wide is the picture?

*Estimate.* The screen is far, so $s_\mathrm{o} \approx f = \qty{100}{mm}$ and $m \approx -3000/100 = -30$. The picture is about \qty{1.1}{m} wide.

*Solution.* @eq:lns-thin-lens with $s_\mathrm{i} = \qty{3000}{mm}$ gives $1/s_\mathrm{o} = 1/100 - 1/3000$, so $s_\mathrm{o} = \qty{103.4}{mm}$. The slide sits \qty{3.4}{mm} outside $F$. Then $m = -3000/103.4 = -29.0$, and the picture is $36 \times 29.0 = \qty{1044}{mm}$, or \qty{1.04}{m}, wide.

*Check.* The roles of $s_\mathrm{o}$ and $s_\mathrm{i}$ are those of the camera, the other way round. A screen twice as far gives $m = -59$, so the slide moves by only \qty{1.8}{mm} for a picture twice as wide.
:::

::: check chk:lns-images
1. An object is \qty{0.30}{m} in front of a lens with $f = \qty{0.20}{m}$. Find the image distance and the magnification. Is the image real or virtual?
2. The object moves to \qty{0.10}{m} from the same lens. Find the image distance and the magnification. Is the image upright?
3. Where must an object be for a converging lens to give a real image of the same size?
4. A lens with $f = \qty{50}{mm}$ makes an image of the full Moon, $9.0 \times 10^{-3}$ rad across. How wide is the image?
5. Can a card show a virtual image? Can the eye see it?
:::
