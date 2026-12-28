---
title: "Lab: light tunnels through a gap"
---

The tail of an electron is a tenth of a nanometre deep. The tail of light is a thousand times deeper, and that is enough for a kitchen table. Inside a piece of glass, light that meets the surface at a flat angle is totally reflected. But the wave reaches a little into the air (@sec:frs-tir). If a second piece of glass stands in this tail, some of the light crosses the gap. Here you see the place where it does.

::: lab lab:tnl-prism (A dark spot in a perfect mirror) {kind=home kit=optics}
*Goal.* See light cross a gap of air that it should not cross. Find how wide the gap is where half of the light gets across.

*Kit.* A right-angle prism of glass with three clear faces, the two short faces $\qty{25}{mm}$ wide. A plano-convex lens of glass with the focal length $\qty{1}{m}$, as wide as the prism or wider. Shops for school optics sell both. A phone that fills its screen with a picture of one plain colour: red, green or blue. A magnifier, or a second phone with a close-up camera. Black paper, a lens cloth, a soft brush, a ruler and some books. Do not take a prism with a silvered or painted face.

*Which gap do you need?* Light reaches a few tenths of a micrometre into the air. A hair is about $\qty{70}{\micro m}$ thick, and a grain of house dust 5 to $\qty{50}{\micro m}$. No hand can hold two flat pieces of glass so close. The lens does it for you. It touches the prism at one point, and from there the gap opens slowly: $\qty{0.24}{\micro m}$ at half a millimetre from the contact, and $\qty{0.96}{\micro m}$ at one millimetre.

*Make the gap.*

1. Hold the lens in front of a wall, across the room from a window. Move it until the window is sharp on the wall. The distance from the lens to the wall is the focal length $f$. Write it down.
2. Wash your hands, and hold all glass by its edges. Breathe on the curved face of the lens and on the long face of the prism, and wipe them with the cloth. Brush off the last dust.
3. Lay the lens on the black paper with its flat face down.
4. Set the prism on the middle of the lens, with its long face down, @fig:tnl-lab-setup. It stands there by itself, because the lens is nearly flat.

*See the spot.*

5. Pile up books to a height of about $\qty{8}{cm}$, with their edge $\qty{12}{cm}$ to the left of the prism. One short face of the prism must look to the books, and the other to you.
6. Fill the screen of the phone with green, at full brightness. Lay the phone on the books with its screen down, so that it sticks out by $\qty{7}{cm}$ towards the prism. If it tips, put a book on its other end. Now the screen hangs above the prism, and its light falls at about $45^\circ$ on the near short face.
7. Look straight into the other short face, from above at $45^\circ$. The long face shines in full green, as a mirror. Near its middle there is a dark spot, smaller than a millimetre. Look at it through the magnifier.
8. Raise your head slowly. At some height the mirror turns dull, and thin rings appear around the spot. Go down again. The rings go away, and the spot stays.
9. Press lightly with one finger on the top edge of the prism. The spot grows. Let go, and it shrinks.

*Measure it.*

10. Take a close-up picture through the short face, with the whole length of the prism in it. Change the screen to red and then to blue, and take the same picture. Move nothing else. Do this five times.
11. At the end put a drop of water between the lens and the prism. Now the whole wet place is dark.

::: figure fig:tnl-lab-setup {fig=q2-03-lab-setup width=1}
The lab from the side. The light of the screen enters one short face and meets the long face at $45^\circ$. The curve of the lens is drawn far too strong. In truth the gap under the edge of the prism is only $\qty{0.3}{mm}$.
:::

::: safety
Never look at the Sun through a prism or a lens, and never let the Sun shine on them while you work: a mirror that reflects everything sends all of it into your eye. Glass edges can be sharp. Put the lens away afterwards, because it can focus sunlight on paper.
:::
:::

## What you should see

The long face returns all the light, except in the spot. There the light has gone down through the gap into the lens. Nobody lights the lens from below, so the spot is dark, @fig:tnl-lab-spot. It has no sharp edge, because the light that crosses gets weaker little by little as the gap opens.

::: figure fig:tnl-lab-spot {fig=q2-03-lab-spot width=1}
(a) The spot in green light, computed. You look at the face at $45^\circ$, so the round spot appears as an ellipse. (b) The part of the light that is reflected, against the distance from the middle of the spot. The solid line is for blue light, $\qty{460}{nm}$, and the dashed one for red light, $\qty{625}{nm}$. The line at one half marks the edge that you measure.
:::

The rings of step 8 are the rings of Newton (@sec:ifr-films). They appear when the light meets the long face more steeply than at the critical angle of $41^\circ$. Then a real wave runs through the gap, and the waves from its two sides add or cancel. At $45^\circ$ there is no such wave. The light only gets weaker with the gap, and there are no rings. So the spot is not a pattern of interference.

Water in the gap makes the critical angle $61^\circ$. At $45^\circ$ the light then passes into the water as a real wave, and from there into the lens. No tail is needed, and the thickness of the water does not matter.

## The analysis

Measure the spot in the pictures along the length of the prism. The other direction looks shorter than it is. The known length of the prism gives the scale. As the edge take the place where the light is half as strong as in the bright mirror close by. A phone does not store the light itself. For half the light the number in the picture is about 73 % of the full number.

At the distance $y$ from the middle, the gap between the prism and a lens with the radius of curvature $R_\mathrm{L}$ is
$$ d = \frac{y^2}{2R_\mathrm{L}} , \qquad R_\mathrm{L} = (n - 1)f . $$ {#eq:tnl-lab-gap}
A flat face and one curved face make a lens with this $f$ (@sec:ifr-films has the gap). For $n = 1.52$ and $f = \qty{1.00}{m}$ the radius is $R_\mathrm{L} = \qty{0.52}{m}$.

*Simulated readings.* The widths in @tbl:tnl-lab come from a computer model of the lab, not from a measurement. The model has the prism of $\qty{25}{mm}$ standing on the lens with its own weight. Use your own readings in the same way.

| Light | Wavelength (nm) | Width of the spot (mm) | Gap at the edge, @eq:tnl-lab-gap (nm) | Gap for one half, theory (nm) |
| --- | --- | --- | --- | --- |
| blue | 460 | 0.81 | 158 | 134 |
| green | 530 | 0.87 | 182 | 157 |
| red | 625 | 0.94 | 212 | 187 |

: Simulated readings of the lab. The wavelengths are typical of phone screens. {#tbl:tnl-lab}

*What the theory says.* In the gap the light has the same kind of tail as an electron under a barrier. By @eq:frs-evanescent its density falls by the factor $e$ over
$$ \delta = \frac{1}{2\kappa} = \frac{\lambda}{4\pi\sqrt{n^2\sin^2 45^\circ - 1}} . $$ {#eq:tnl-lab-depth}
For green light this is $\qty{107}{nm}$. For light with its electric field along the faces, the transmission is @eq:tnl-barrier word for word. It has $\sinh^2\kappa d$ with a fixed number in front. Averaged over all directions of the field, half of the light crosses a gap of $0.30\,\lambda$, about one and a half times $\delta$. The light of many phone screens has one direction of the field only. Then the gap lies between $0.25\,\lambda$ and $0.35\,\lambda$. A gap of a whole micrometre passes 2 parts in 10 000.

*Is it the contact?* You may suspect that the spot is only the place where the two pieces of glass touch. Your three colours decide this. A contact has one size, whatever the light. But the spot is wider in red than in blue. The longer wave has the longer tail, and it crosses a wider gap. So at the rim of the spot light goes through air.

*A constant error.* All three gaps are about $\qty{25}{nm}$ larger than the theory says. A constant error has a reason, and here it is the weight of the prism. It weighs $\qty{0.2}{N}$. That is enough to flatten the glass at the contact to a small disc, $\qty{0.24}{mm}$ across. So the two faces come closer around it, by $\qty{28}{nm}$ at most. A finger presses with some newtons and makes the disc three times as wide. That is what you saw in step 9, and that is why nobody touches the prism while you measure.

*If it fails.* No spot at all: a grain of dust holds the two pieces apart, so clean them again. If a spot appears only while you press, it is dust too. The mirror is dull, with rings: you look from too high up. Many spots or a crooked one: there is grease or water in the gap. The spot does not change with the colour: something pressed on the prism, or the camera moved.

::: check chk:tnl-lab
1. Why must the lens be weak? What would you see with a lens of $f = \qty{5}{cm}$?
2. The spot has the same width in red and in blue in your pictures. Which gap of air does this suggest at its edge?
3. In which way is the gap for the light like the barrier for the electrons in @ex:tnl-barrier? Name what stands for $E < U_0$ and for the width $a$.
:::
