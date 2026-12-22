---
title: Light as rays
---

Light from a small lamp makes sharp shadows. The beam of a torch in dust and the beam of the Sun through a gap in clouds are straight. A carpenter checks that a plank is straight by looking along its edge. These facts give the oldest picture of light, which is also the simplest one: light goes from a source in straight lines.

## Rays and shadows

In the **ray model** of light, each point of a source sends light along straight lines in all directions, and each line is a [ray]{.idx}. A ray goes on until it meets matter. There it can stop, turn back or bend, and Chapter 2 gives the rules for this. A ray does not feel other rays: two beams that cross go through each other and come out as they went in. The model has no wavelength and no speed. It only tells you where the light goes.

Shadows are the first test. A ball between a point source and a screen stops the rays that meet it. The rays that graze the ball are tangent to it, and they mark the edge of a shadow with a sharp boundary (@fig:lit-shadows a). The shadow is a cone with its tip at the source, so its size on the screen grows with the distance to the screen, as the ratio of the distances.

::: figure fig:lit-shadows {fig=e3-01-shadows width=1}
The shadow of a ball on a screen. (a) A point source: the rays that graze the ball bound a shadow with a sharp edge. (b) A wide source: in the [umbra]{.idx} no point of the source is seen, and in the [penumbra]{.idx} part of it is seen. The rays from the top and the bottom of the source fix the two boundaries. The umbra is smaller and the penumbra larger than the shadow of a point source.
:::

A real source has a size. Each point of it makes its own sharp shadow, and the shadows are a little apart. Where all of them overlap, no light arrives: this is the umbra. Around it is the penumbra, where some points of the source are hidden and others are not, and the light grows from nothing to full (@fig:lit-shadows b). The width of the penumbra is the angle of the source, seen from the edge of the object, times the distance from the edge to the screen.

The Sun is a wide source. Its diameter is \qty{1.392e9}{m} and its distance is \qty{1.496e11}{m}, so from the Earth its disc fills the angle
$$ \alpha_\odot = \frac{1.392 \times 10^9\ \mathrm{m}}{1.496 \times 10^{11}\ \mathrm{m}} = 9.30 \times 10^{-3}\ \mathrm{rad} , $$ {#eq:lit-sun-angle}
or a little more than half a degree. The shadow of a pole \qty{4}{m} high has a blurred top, with a penumbra $4 \times 9.30 = \qty{37}{mm}$ wide. The shadow of a pencil held a metre above a desk has no umbra at all. In @exr:lit-penumbra you turn the argument round and measure the angle of the Sun from a shadow.

## The pinhole camera

Make a small hole in one wall of a dark box, and put a screen on the opposite wall. Each point of an object outside sends a narrow bundle of rays through the hole, and the bundle makes a small patch on the screen. The patches of all the points together make an image of the object, upside down and left to right (@fig:lit-pinhole). This is the **pinhole camera**, the camera obscura of the painters, and it has no lens.

::: figure fig:lit-pinhole {fig=e3-01-pinhole width=0.85}
The pinhole camera. The ray from the top of an object of height $h$ at the distance $d$ goes through the hole and meets the screen at the distance $d'$ behind it, below the axis. The two triangles with their tips at the hole are similar, so the image has the height $h' = h\,d'/d$ and is upside down.
:::

The ray from the top of the object and the ray from its foot cross at the hole. The two triangles that they make with the object and with the image are similar, so
$$ \frac{h'}{h} = \frac{d'}{d} . $$ {#eq:lit-pinhole}
A tree \qty{10}{m} tall at \qty{50}{m}, in a box \qty{0.20}{m} deep, gives an image \qty{40}{mm} tall. The image is sharp at every distance from the hole, because a pinhole has no focus. A longer box gives a larger image, but the same light is spread over a larger area, so the image is dimmer.

::: example ex:lit-pinhole-sun (The image of the Sun in a pinhole camera)
A box is \qty{1.0}{m} deep and has a round hole of \qty{1.0}{mm}. How large is the image of the Sun on the back wall? Then answer the question of @fig:lit-predict: a square hole of \qty{2}{mm} at \qty{2.0}{m} above the floor.

*Estimate.* The Sun fills about half a degree, or $1/100$ of a radian. At \qty{1}{m} that is about \qty{1}{cm}, and a hole of \qty{1}{mm} adds a little.

*Solution.* By @eq:lit-pinhole, with $h/d = \alpha_\odot$, the image has the diameter $d'\alpha_\odot = 1.0 \times 9.30 \times 10^{-3} = \qty{9.3}{mm}$. Each point of the Sun's disc makes a patch the size of the hole, so the patch of light has the diameter of the image plus about the width of the hole: $9.3 + 1.0 \approx \qty{10.3}{mm}$. For the card of @fig:lit-predict, the image of the Sun at \qty{2.0}{m} is $2.0 \times 9.30 = \qty{18.6}{mm}$ wide, and the hole adds \qty{2}{mm}: the patch is about \qty{20.6}{mm} wide. It is round, because the round image of the Sun is nine times wider than the square hole, and only a narrow rim at its edge shows the square. If the Sun is not overhead, the patch on the floor is an ellipse, longer in the direction of the Sun.

*Check.* The units: metres times radians give metres. The shape: a patch that is much larger than the hole has the shape of the source, not of the hole.
:::

The same thing happens under a tree. The gaps between the leaves are small holes, and the round patches of light on the ground are images of the Sun, not images of the gaps. During a partial eclipse of the Sun the patches are crescents.

## The limits of the ray model

A smaller hole gives a sharper image, because each point of the object makes a smaller patch. So a hole of \qty{0.1}{mm} should be better than a hole of \qty{1}{mm}. It is not. Below about a millimetre, the image becomes more blurred as the hole becomes smaller, and the ray model cannot explain this.

The cause is the wave nature of light, the subject of @sec:lit-waves. Light that goes through a hole of width $a$ spreads by an angle of about $\lambda/a$, where $\lambda$ is its wavelength. For a round hole, the patch of a point at the distance $d'$ has a central disc of diameter $2.44\lambda d'/a$, a result of Chapter 10. The blur of the image is about the sum of the geometric patch and the diffraction patch:
$$ b(a) = a + \frac{2.44\,\lambda d'}{a} . $$ {#eq:lit-pinhole-blur}
The first term grows with the hole and the second falls with it, so there is a best hole (@fig:lit-pinhole-blur). The sum is smallest where the two terms are equal, at $a^* = \sqrt{2.44\,\lambda d'}$, and there $b = 2a^*$. For $d' = \qty{1.0}{m}$ and green light of \qty{550}{nm}, $a^* = \qty{1.16}{mm}$ and the blur is \qty{2.32}{mm}. You prove this rule in @exr:lit-best-pinhole.

::: figure fig:lit-pinhole-blur {fig=e3-01-pinhole-blur width=0.75 interactive=lit-pinhole}
The blur $b$ of a pinhole camera with $d' = \qty{1.0}{m}$ and $\lambda = \qty{550}{nm}$ against the width $a$ of the hole. The geometric patch grows as $a$ (dashed line), and the diffraction spot falls as $1/a$ (dashed curve). Their sum, @eq:lit-pinhole-blur, is smallest, \qty{2.32}{mm}, for $a = \qty{1.16}{mm}$. In the moving figure, change the hole and the distance, and watch the image of the Sun become sharp and then blur.
:::

So the ray model holds when the openings and the objects are large compared with the wavelength of light, and it fails when they are not. Light is less than a micrometre long, so the model holds for windows, lenses and most cameras. It fails for slits, fine holes, hairs and the tracks of a disc. The best hole of a pinhole camera is the place where the two pictures of light meet.

::: check chk:lit-rays
1. A lamp \qty{2.0}{m} from a wall throws the shadow of a hand held \qty{0.50}{m} from the lamp. The lamp is small. How many times larger than the hand is its shadow?
2. Why does a small lamp give sharper shadows than a large frosted bulb at the same distance?
3. A pinhole camera \qty{0.30}{m} deep shows a person \qty{1.8}{m} tall, \qty{6.0}{m} away. How tall is the image, and which way up is it?
4. The Moon fills about the same angle as the Sun. How wide is its image in a pinhole camera \qty{2.0}{m} deep?
5. Why do the round patches of light under a tree not have the shapes of the gaps between the leaves?
:::
