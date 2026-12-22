---
title: The thin lens
---

Spectacles, a magnifying glass and the lens of a projector are each a piece of glass with two curved faces. They are thin compared with the distances to the object and to the image. Then the thickness hardly matters, and two applications of @eq:lns-surface give one simple rule for every lens.

## The lensmaker's equation

Let a lens of index $n$ in air have the radii $R_1$ at its first face and $R_2$ at its second (@fig:lns-lensmaker). The first face makes an image $I_1$ of the object, at the distance $s_1$ behind the face, as if the glass went on for ever:
$$ \frac{1}{s_\mathrm{o}} + \frac{n}{s_1} = \frac{n - 1}{R_1} . $$
The second face meets the rays before they reach $I_1$. For a thin lens the second face is at the same place as the first, so $I_1$ is a virtual object for it, with $s_\mathrm{o} = -s_1$. The light goes from glass into air, and
$$ -\frac{n}{s_1} + \frac{1}{s_\mathrm{i}} = \frac{1 - n}{R_2} . $$
Add the two equations. The terms in $s_1$ cancel, and the intermediate image drops out:
$$ \frac{1}{s_\mathrm{o}} + \frac{1}{s_\mathrm{i}} = (n - 1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right) . $$

::: figure fig:lns-lensmaker {fig=e3-03-lensmaker width=0.85}
A thin lens as two surfaces, drawn thick to show them. The first face, of radius $R_1$, would bring the rays from the object $O$ to $I_1$ in glass that went on for ever. The second face, of radius $R_2$, meets the rays before that point and brings them to the final image $I$. The centres $C_1$ and $C_2$ lie on opposite sides, so $R_1 > 0$ and $R_2 < 0$.
:::

The right side depends only on the lens. For parallel rays, $s_\mathrm{o} \to \infty$, the image lies at the distance $f$ behind the lens, where
$$ \frac{1}{f} = (n - 1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right) . $$ {#eq:lns-lensmaker}
This is the lensmaker's equation, and $f$ is the **focal length** of the lens. With it the result above becomes the **thin lens equation**,
$$ \frac{1}{s_\mathrm{o}} + \frac{1}{s_\mathrm{i}} = \frac{1}{f} . $$ {#eq:lns-thin-lens}
A lens that is thicker in the middle than at the edge has $f > 0$ and is converging. A lens that is thinner in the middle has $f < 0$ and is diverging. Parallel rays meet at the focal point $F'$, at the distance $f$ behind a converging lens. Rays from the focal point $F$, at the distance $f$ in front of it, leave parallel. Is the focal length the same on both sides? Rays can be reversed, so the two focal lengths are the same, even when the two faces differ.

::: example ex:lns-plano-convex (A plano-convex lens)
A lens of crown glass, with $n = 1.52$, has one flat face and one face with a radius of \qty{50}{mm}. Find its focal length. Does it change if you turn the lens round?

*Estimate.* For $n - 1 \approx 0.5$ and one curved face, $1/f \approx 0.5/R$, so $f \approx 2R = \qty{100}{mm}$.

*Solution.* With the curved face towards the light, $R_1 = +\qty{50}{mm}$ and $R_2 = \infty$. @eq:lns-lensmaker gives $1/f = 0.52 \times (1/50 - 0) = \qty{0.0104}{mm^{-1}}$, so $f = \qty{96.2}{mm}$. Turned round, the flat face comes first, so $R_1 = \infty$. The curved face is now second, with its centre to the left, so $R_2 = -\qty{50}{mm}$. Then $1/f = 0.52 \times (0 + 1/50)$, the same as before, and $f = \qty{96.2}{mm}$.

*Check.* A lens with two curved faces of radius \qty{50}{mm}, with $R_1 = +50$ and $R_2 = -\qty{50}{mm}$, bends twice as much: $f = \qty{48.1}{mm}$, half the value.
:::

## The optical power

Why do opticians speak of dioptres and not of focal lengths? A lens that bends rays more has a shorter focal length, so they use its reciprocal. The **optical power** of a lens is
$$ P = \frac{1}{f} , $$ {#eq:lns-power}
measured in dioptres, $\mathrm{D} = \mathrm{m}^{-1}$. A lens of $f = \qty{0.25}{m}$ has $P = +4.0\ \mathrm{D}$, and the plano-convex lens of @ex:lns-plano-convex has $+10.4\ \mathrm{D}$. A diverging lens has a negative power. The prescription for spectacles is written in dioptres. Reading glasses of $+2.5\ \mathrm{D}$ have $f = \qty{0.40}{m}$, and the glasses of a short-sighted person have a negative power.

Powers have one more advantage: the powers of thin lenses in contact add. The first lens makes an image at $s_1$, with $1/s_\mathrm{o} + 1/s_1 = P_1$. That image is a virtual object for the second lens, with $s_\mathrm{o} = -s_1$, so $-1/s_1 + 1/s_\mathrm{i} = P_2$. The sum is
$$ \frac{1}{s_\mathrm{o}} + \frac{1}{s_\mathrm{i}} = P_1 + P_2 . $$ {#eq:lns-contact}
So two lenses of $+5.0\ \mathrm{D}$ in contact act as one lens of $+10.0\ \mathrm{D}$, with $f = \qty{0.10}{m}$. The eye has a power of about $+60\ \mathrm{D}$, and a lens in front of it adds or takes away a few dioptres.

## The principal rays

Where is the image of an object that is not a point on the axis? Three rays from the top of the object are easy to draw, and any two of them find the top of the image (@fig:lns-principal-rays).

1. A ray parallel to the axis goes through the focal point $F'$ behind the lens.
2. A ray through the centre of the lens goes on in a straight line.
3. A ray through the focal point $F$ in front of the lens leaves parallel to the axis.

The first and the third rays follow from the meaning of the focal points. The second holds because the two faces are parallel at the centre of the lens. There the lens is a thin plate, which shifts a ray by a small amount (@eq:rfr-plate) but does not turn it.

::: figure fig:lns-principal-rays {fig=e3-03-principal-rays width=1}
The principal rays from the top of an object $O$. (a) A converging lens with $f > 0$. The ray parallel to the axis goes through $F'$, the ray through the centre goes straight on, and the ray through $F$ leaves parallel. The three meet at the top of a real image $I$, upside down. (b) A diverging lens with $f < 0$. The ray parallel to the axis leaves as if it came from $F'$, now in front of the lens. The ray aimed at $F$, behind the lens, leaves parallel. Drawn back (dashed), the rays meet at the top of a virtual image $I$, upright and smaller.
:::

For a diverging lens the focal points change sides. The ray parallel to the axis leaves as if it came from $F'$, which now lies in front of the lens. The ray aimed at $F$, behind the lens, leaves parallel to the axis. The rays that leave the lens spread out, so they never meet. Drawn back, they seem to come from an image in front of the lens. The thin lens equation gives the same result with $f < 0$.

::: check chk:lns-thin-lens
1. A lens with $n = 1.50$ has $R_1 = +\qty{100}{mm}$ and $R_2 = -\qty{100}{mm}$. Find its focal length.
2. A lens has $P = -4.0\ \mathrm{D}$. Is it converging or diverging, and what is its focal length?
3. Lenses of $+5.0\ \mathrm{D}$ and $-2.0\ \mathrm{D}$ touch. Find the focal length of the pair.
4. Which principal ray goes through a thin lens without a turn, and why?
5. A magnifying glass with $f = \qty{0.10}{m}$ focuses sunlight on a sheet of paper. How far from the lens is the paper?
:::
