---
title: Exercises
---

## One curved surface

::: exercise exr:lns-fish-bowl {level=1 kind=computation}
A round fish bowl of radius \qty{15}{cm} is full of water, with $n = 1.333$, and its glass is thin. A fish is \qty{5.0}{cm} from the near wall, on the line from the centre to your eye (@fig:lns-exr-bowl). Light goes from the fish to the eye, so take the water on the left and the air on the right. (a) Find the sign of $R$, and the place of the image of the fish. (b) For one surface the magnification is $m = -n_1 s_\mathrm{i}/(n_2 s_\mathrm{o})$. How much larger does the fish seem? (c) Repeat for a fish at the centre of the bowl.

::: figure fig:lns-exr-bowl {fig=e3-03-exr-bowl width=0.6}
A round bowl of water of radius \qty{15}{cm} with its centre $C$. A fish $O$ is \qty{5.0}{cm} inside the near wall, on the line from $C$ to the eye. Its image $I$ lies a little closer to the wall.
:::
:::

::: exercise exr:lns-glass-rod {level=2 kind=computation}
A long glass rod with $n = 1.50$ has a round end of radius \qty{2.0}{cm}, which bulges out towards the object. A small object is \qty{8.0}{cm} in front of the end, on the axis. (a) Find the image in the rod when the rod is in air. Is it real? (b) Find the image when the rod and the object are under water, with $n = 1.333$. (c) Find the magnification in both cases with $m = -n_1 s_\mathrm{i}/(n_2 s_\mathrm{o})$.
:::

::: exercise exr:lns-bead {level=2 kind=context}
Some early microscopes had only one lens, a small glass bead. (a) Use the formula $nD/\big(4(n - 1)\big)$ for the distance from the centre to the focus of a ball. Find the focus of a bead with $D = \qty{1.0}{mm}$ and $n = 1.52$, measured from its back surface. (b) Do the same for a drop of water \qty{4.0}{mm} across. (c) In such a microscope the object must sit close to the bead. Explain why, with the rays reversed.
:::

::: exercise exr:lns-ball-formula {level=3 kind=derivation}
(a) Follow the steps of @ex:lns-ball with symbols for a ball of diameter $D$ and index $n$. Show that the paraxial focus lies at the distance
$$ \frac{nD}{4(n - 1)} $$
from the centre of the ball. (b) Find the distance $s_\mathrm{i}$ of the focus behind the back surface. Show that $s_\mathrm{i} < 0$ if $n > 2$, and explain what the rays do then.

*Hint.* The front surface has $R = D/2$ and makes an image at $nD/\big(2(n - 1)\big)$. For the back surface, with $R = -D/2$, that image is a virtual object at $s_\mathrm{o} = D - nD/\big(2(n - 1)\big)$.
:::

## The thin lens

::: exercise exr:lns-lens-flip {level=1 kind=computation}
A lens with $n = 1.50$ has $R_1 = +\qty{40}{mm}$ and $R_2 = -\qty{60}{mm}$. (a) Find its focal length and its power. (b) Turn the lens round, so that the face of radius \qty{60}{mm} meets the light first. Find the new $R_1$ and $R_2$, and show that the focal length stays the same.
:::

::: exercise exr:lns-reading-glasses {level=1 kind=context}
Reading glasses have a power of $+2.5\ \mathrm{D}$. (a) Find their focal length. (b) A reader holds a book \qty{0.25}{m} from the glasses. Where is the image of the page, and is it real or virtual? (c) The eye of this reader cannot focus closer than about \qty{0.6}{m}. Explain how the glasses help.
:::

::: exercise exr:lns-water-lens {level=2 kind=computation}
In a material of index $n_\mathrm{m}$, the lensmaker's equation has $n/n_\mathrm{m}$ in place of $n$. (a) A glass lens with $n = 1.52$ has $f = \qty{100}{mm}$ in air. Find its focal length under water, with $n_\mathrm{m} = 1.333$. (b) Explain why you see a blur when you open your eyes under water, and why a diving mask with a flat glass front helps.
:::

::: exercise exr:lns-newton {level=2 kind=derivation}
Measure the object distance from $F$ and the image distance from $F'$: $x_\mathrm{o} = s_\mathrm{o} - f$ and $x_\mathrm{i} = s_\mathrm{i} - f$. (a) Show that the thin lens equation becomes $x_\mathrm{o}x_\mathrm{i} = f^2$. This is Newton's form. (b) Show that $m = -f/x_\mathrm{o} = -x_\mathrm{i}/f$. (c) A lens with $f = \qty{50}{mm}$ makes an image of an object \qty{1.0}{m} away. By how much is the image farther than $F'$?
:::

## Images

::: exercise exr:lns-phone-close {level=2 kind=computation}
The phone lens of @ex:lns-phone, with $f = \qty{4.25}{mm}$, takes a close photo of a coin \qty{23}{mm} across at \qty{10}{cm}. (a) Find the image distance. By how much must the lens move from its place for a far object? (b) Find the magnification and the size of the image of the coin. (c) Compare the movement with that for a person at \qty{3.0}{m}.
:::

::: exercise exr:lns-projector-design {level=2 kind=context}
A small projector has an image panel \qty{24}{mm} wide. It must make a picture \qty{2.0}{m} wide on a screen \qty{5.0}{m} from the lens. (a) Find the magnification. (b) Find the distance of the panel from the lens and the focal length of the lens. (c) The projector moves closer to the screen. Must the panel move towards the lens or away from it?
:::

::: exercise exr:lns-bessel {level=3 kind=derivation}
An object and a screen stand at the fixed distance $L$ apart, and a converging lens moves between them (@fig:lns-exr-bessel). (a) Show that the lens makes a sharp image on the screen only if $L \ge 4f$. (b) For $L > 4f$ there are two places of the lens, the distance $d$ apart. Show that $f = (L^2 - d^2)/(4L)$. (c) Find the two places for $L = \qty{500}{mm}$ and $f = \qty{100}{mm}$. Find $m$ at each place, and the product of the two values of $m$.

*Hint.* Put $s_\mathrm{i} = L - s_\mathrm{o}$ into the thin lens equation. You get a quadratic equation for $s_\mathrm{o}$, which has real roots only if its discriminant is not negative.

::: figure fig:lns-exr-bessel {fig=e3-03-exr-bessel width=0.85}
An object $O$ and a screen at the fixed distance $L$ apart. A lens gives a sharp image on the screen at two places, the distance $d$ apart. At the first place the image is large, and at the second it is small. The two object distances are each other's image distances.
:::
:::

## Curved mirrors

::: exercise exr:lns-spoon {level=1 kind=context}
The bowl of a soup spoon is part of a sphere of radius \qty{3.0}{cm}. You look into it from \qty{30}{cm} (@fig:lns-exr-spoon). (a) Find the image of your face in the inside of the bowl. Is it upright? (b) Find the image in the back of the spoon. (c) Compare the sizes of the two images.

::: figure fig:lns-exr-spoon {fig=e3-03-exr-spoon width=0.85}
A face \qty{30}{cm} from a spoon, not to scale. (a) The inside of the bowl is a concave mirror and gives a small real image, upside down, in front of it. (b) The back of the bowl is a convex mirror and gives a small virtual image, upright, behind it.
:::
:::

::: exercise exr:lns-mirror-surface {level=2 kind=derivation}
A mirror acts like a surface between two materials with $n_2 = -n_1$, because the reflected ray goes back. In @eq:lns-surface an image to the right of the surface has $s_\mathrm{i} > 0$. For a mirror the real image lies in front of it, on the left, so use $-s_\mathrm{i}$ in place of $s_\mathrm{i}$. (a) Put $n_2 = -n_1$ and $-s_\mathrm{i}$ into @eq:lns-surface. Show that you get @eq:lns-mirror with $f = -R/2$. (b) A flat mirror has $R \to \infty$. Show that the result gives the image of Chapter 2.
:::

::: exercise exr:lns-dentist {level=2 kind=computation}
A dentist holds a small concave mirror \qty{1.5}{cm} from a tooth and wants an upright image twice as large. (a) Find the image distance. (b) Find the focal length and the radius of the mirror. (c) The mirror moves to \qty{2.5}{cm} from the tooth. What does the dentist see?
:::
