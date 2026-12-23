---
title: Thin films
---

A soap film turns black a moment before it bursts. Yet each face of the film reflects about 2 percent of the light, and a thinner film still has two faces. Why should the thinnest film reflect nothing? The answer lies in the two reflected waves and in the sign of each reflection. This section adds the two waves, and with them it explains soap films, oil stains, Newton's rings and the coating on a camera lens.

## Two reflections

Light that meets a film splits at its front face. Part of it reflects, and part goes on to the back face, where part reflects again. Each face takes a part of the amplitude of the same wave, so the two reflected beams come from one source. Splitting a wave in this way is **amplitude division**. The two beams leave the film side by side and meet in the eye, and their interference is called **thin-film interference**.

Two things set the phase difference of the two beams (@fig:ifr-film-rays). One is the extra path of the second beam, which crosses the film twice, and the other is the sign of each reflection. At normal incidence the reflection coefficient is $r = (n_1 - n_2)/(n_1 + n_2)$ (@eq:frs-normal). Light that reflects from a material of higher index has $r < 0$, so its field is turned over, which is a half turn of phase. Light that reflects from a material of lower index keeps its sign.

::: figure fig:ifr-film-rays {fig=e3-07-film-rays width=1}
The two reflected rays of a thin film, drawn at a slant to keep them apart. (a) A soap film with $n = 1.333$ in air, of thickness $d$. Ray 1 turns over at the front face, and ray 2 keeps its sign at the back face. (b) Oil with $n = 1.47$ on water with $n = 1.333$ gives the same pattern. (c) A layer of MgF₂ with $n = 1.38$ on glass with $n = 1.52$: both rays turn over.
:::

In a soap film in air, ray 1 reflects from water and turns over, with $r_1 = -0.143$. Ray 2 reflects at the back face from air and keeps its sign, with $r_2 = +0.143$ (@fig:ifr-film-rays (a)). The extra path of ray 2 depends on the angle of the light inside the film.

::: derivation der:ifr-film-path (The path difference in a film)
Let light meet a film of index $n$ and thickness $d$ at the angle $\theta_1$ in air, with the angle $\theta_\mathrm{t}$ inside the film. Ray 2 enters at A, reflects at the back face at B and leaves at C. Ray 1 reflects at C. When ray 2 enters at A, ray 1 is at the point D, where AD is at a right angle to the rays. Each part AB and BC has the length $d/\cos\theta_\mathrm{t}$, so the optical path of ray 2 in the film is $2nd/\cos\theta_\mathrm{t}$. Meanwhile ray 1 goes from D to C in air. AC is $2d\tan\theta_\mathrm{t}$, so by Snell's law DC $= 2d\tan\theta_\mathrm{t}\sin\theta_1 = 2nd\tan\theta_\mathrm{t}\sin\theta_\mathrm{t}$. The difference of the optical paths is
$$ \Delta L_\mathrm{opt} = \frac{2nd}{\cos\theta_\mathrm{t}} - \frac{2nd\sin^2\theta_\mathrm{t}}{\cos\theta_\mathrm{t}} = 2nd\cos\theta_\mathrm{t} . $$ {#eq:ifr-film-path}
:::

With @eq:ifr-phase and the half turn of ray 1, the two beams of a soap film have the phase difference
$$ \delta = \frac{4\pi n d\cos\theta_\mathrm{t}}{\lambda} + \pi . $$ {#eq:ifr-film-phase}
The film is bright in reflection where $\delta$ is a whole number of turns, and dark where it is an odd number of half turns. The first rule gives the bright reflections and the second the dark ones:
$$ 2nd\cos\theta_\mathrm{t} = \left(m + \tfrac12\right)\lambda , \qquad 2nd\cos\theta_\mathrm{t} = m\lambda , $$ {#eq:ifr-film-rule}
with $m = 0, 1, 2, \ldots$ These rules hold for any film with one reflection turned over and one not.

Now we can explain the black film: as $d$ goes to zero, $\delta$ goes to $\pi$, and the two reflected fields point against each other. Ray 2 loses a little at each pass through the front face, so the reflected irradiances are in the ratio $(1 - 0.0204)^2 = 0.960$. By @eq:ifr-visibility their fringes have $\mathcal{V} = 0.9998$, so the two fields cancel almost wholly. A film \qty{10}{nm} thick reflects 0.2 percent of green light, a tenth of what one face reflects. The film does not run out of material to reflect, because its two reflections cancel.

## Soap films and oil stains

Which colour does a film of a given thickness reflect? Each wavelength of white light has its own phase difference in @eq:ifr-film-phase, so some wavelengths reflect strongly and others hardly at all. The reflected light lacks some colours, and the eye sees the rest as a colour. @fig:ifr-film-colours computes this colour for a soap film, from the spectrum and from the colour vision of the eye.

::: figure fig:ifr-film-colours {fig=e3-07-film-colours width=1 interactive=ifr-film}
The colour of white light reflected by a soap film with $n = 1.333$ at normal incidence, computed from the reflectance at each wavelength. (a) The colour against the thickness $d$ from 0 to \qty{1500}{nm}. The thinnest film is black, and the colours repeat with fading strength until they fade to a pale white above about \qty{1}{\micro m}. (b) The reflectance against the wavelength for $d = \qty{300}{nm}$, with the colour of the reflected light. In the moving figure, drag the thickness and watch the reflected spectrum and the colour change as the film thins to black.
:::

::: example ex:ifr-soap-300 (A soap film 300 nm thick)
A soap film with $n = 1.333$ is \qty{300}{nm} thick. White light falls on it along the normal. Which wavelengths does it reflect most strongly and which least? What colour does it look?

*Estimate.* The extra path is $2nd \approx \qty{800}{nm}$, a little more than one wavelength of visible light, so only one bright order falls in the visible range.

*Solution.* Here $2nd = 2 \times 1.333 \times \qty{300}{nm} = \qty{799.8}{nm}$. By @eq:ifr-film-rule the bright wavelengths are $\lambda = 2nd/(m + \tfrac12)$: 1599.6, 533.2 and \qty{319.9}{nm} for $m = 0$, 1 and 2. The dark wavelengths are $\lambda = 2nd/m$: 799.8, 399.9 and \qty{266.6}{nm}. In the visible range, from 400 to \qty{700}{nm}, the film reflects green light of \qty{533}{nm} most strongly, and almost no violet light near \qty{400}{nm}. The film looks green.

*Check.* @fig:ifr-film-colours (b) gives the largest reflectance, 0.078, at \qty{533}{nm} and zero at \qty{400}{nm}. The largest value is close to $4 \times 0.0204$, since two equal fields in step give four times the irradiance of one.
:::

A drop of oil on a wet road spreads into a layer about as thin as a soap film. Oil has an index of about 1.47, more than water. So ray 1 reflects from oil and turns over, and ray 2 reflects from water, of lower index, and keeps its sign. The pattern is the same as for a soap film, and @eq:ifr-film-rule holds with the index of the oil. The colours show where the layer is thinner than about a micrometre. Each ring of colour marks a line of equal thickness, like the contour lines of a map.

The two faces of oil reflect unequal fields, $r_1 = -0.190$ and $r_2 = +0.049$, so the fringes of an oil stain have a visibility of only about 0.47. Its colours are paler than those of a soap film. They show best on a dark road, which absorbs the light that passes through the oil.

## Wedges and Newton's rings

Lay one flat plate of glass on another, and put a hair under one end of the top plate. A thin wedge of air with the small angle $\alpha$ forms between them (@fig:ifr-wedge). At the distance $x$ from the line of contact the air is $d = \alpha x$ thick. Ray 1 reflects at the lower face of the top plate, from air, and keeps its sign. Ray 2 reflects from the bottom plate, from glass, and turns over. So there is again one half turn, and with $n = 1$ the dark fringes lie where $2\alpha x = m\lambda$. The line of contact is dark, and the dark fringes are straight lines parallel to it, the distance
$$ \Delta x = \frac{\lambda}{2\alpha} $$ {#eq:ifr-wedge}
apart. From one dark fringe to the next, the air grows thicker by half a wavelength.

::: figure fig:ifr-wedge {fig=e3-07-wedge width=1}
A wedge of air. (a) Side view: two glass plates touch at one end, and a hair holds them apart at the other. The angle $\alpha$ is drawn much larger than it is. (b) Top view in light of one colour: straight dark fringes parallel to the dark line of contact, the distance $\lambda/(2\alpha)$ apart.
:::

An optician tests a glass surface in the same way. She lays it on a flat test plate and looks at the fringes, and straight, evenly spaced fringes mean a flat surface. Each fringe marks a step of half a wavelength in the gap. So in green light of \qty{550}{nm}, a bump \qty{0.14}{\micro m} high bends a fringe by half the spacing.

Newton laid a lens with a gently curved face on a flat plate. The air gap between them grows from zero at the point of contact, and its lines of equal thickness are circles. In light of one colour Newton saw dark and bright rings round a black spot [@newton1704]. **Newton's rings** follow from the shape of the gap (@fig:ifr-newton).

::: figure fig:ifr-newton {fig=e3-07-newton width=1}
Newton's rings. (a) The geometry, not to scale. A lens face of radius $R$ rests on a flat plate, with the air gap $d = r^2/(2R)$ at the radius $r$. (b) The rings in reflected light, computed for Newton's lens, $R = \qty{2.3114}{m}$, and $\lambda = \qty{570.8}{nm}$. The centre is dark, and the fifth dark ring has the radius $r_5 = \qty{2.57}{mm}$.
:::

::: derivation der:ifr-newton (The radii of the rings)
Let the lens face be part of a sphere of radius $R$ that touches the plate at its centre. Here $R$ is a radius, not a reflectance. At the distance $r$ from the axis the gap is $d$, and the right triangle of @fig:ifr-newton (a) gives $R^2 = r^2 + (R - d)^2$, so $r^2 = 2Rd - d^2$. The gap is far smaller than $R$, so we can drop $d^2$:
$$ d = \frac{r^2}{2R} . $$ {#eq:ifr-newton-gap}
As in the wedge, ray 2 turns over at the plate and ray 1 does not. The rings are dark where $2d = m\lambda$, at the radii
$$ r_m = \sqrt{m\lambda R} , \qquad m = 0, 1, 2, \ldots $$ {#eq:ifr-newton-rings}
:::

The radii grow as the square root of $m$, so the rings crowd together farther out. Newton measured them with great care, and his numbers still give the wavelength of light.

::: example ex:ifr-newton (Newton's fifth ring and the tenth)
In Book II of the *Opticks*, Newton laid a lens ground to a sphere 182 inches across on a flat glass [@newton1704]. After a small correction for his view through the glass, he found the diameter of the fifth dark ring to be $16/79$ inch. Find the wavelength that these numbers give, and the radius of the tenth dark ring.

*Estimate.* The radii grow as $\sqrt{m}$, so the tenth ring is about $\sqrt{2} \approx 1.4$ times as wide as the fifth. The fifth ring has a radius of about \qty{2.6}{mm}, so the tenth should have about \qty{3.6}{mm}.

*Solution.* One inch is \qty{25.4}{mm}. The lens has $R = 91$ inches $= \qty{2.3114}{m}$, and the fifth dark ring has $r_5 = 8/79$ inch $= \qty{2.572}{mm}$. @eq:ifr-newton-rings with $m = 5$ gives
$$ \lambda = \frac{r_5^2}{5R} = \frac{(\qty{2.572e-3}{m})^2}{5 \times \qty{2.3114}{m}} = \qty{572}{nm} . $$
The tenth dark ring has $r_{10} = r_5\sqrt{10/5} = \qty{3.64}{mm}$.

*Check.* @eq:ifr-newton-gap gives the gap $d = \qty{1.431}{\micro m}$ at the fifth ring, which is $5\lambda/2$. Newton wrote this thickness as $100/1774784$ inch, the same \qty{1.431}{\micro m}.
:::

Newton used white light, so his dark rings were darkest for the colours that the eye sees best, near \qty{570}{nm}. A small correction for the slant of his view gave him $1/89000$ inch for the air at the first dark ring. Twice this is $1/44500$ inch, or \qty{570.8}{nm}, which is the number that Young read as a wavelength (@sec:ifr-young).

## The coating of a lens

Each face of a lens of glass reflects about 4 percent of the light, and a camera lens has many faces. Chapter 6 found that eight bare faces lose 29 percent of the light, and that coated faces lose much less (@sec:frs-energy). A coating is a layer thinner than a wavelength, and it works because its two reflections cancel.

Put a thin layer of magnesium fluoride, MgF₂, on the glass, with the index $n_\mathrm{c} = 1.3785$ at \qty{550}{nm} [@dodge1984]. Ray 1 reflects from MgF₂, of higher index than air, and turns over. Ray 2 reflects from the glass, of higher index than MgF₂, and also turns over (@fig:ifr-film-rays (c)). The two half turns cancel each other, so the phase difference comes from the path by itself. The two rays cancel when $2n_\mathrm{c}d = \lambda/2$, so the layer needs the thickness
$$ d = \frac{\lambda}{4n_\mathrm{c}} , $$ {#eq:ifr-quarter-wave}
a quarter of the wavelength in the layer. Such a layer is an **anti-reflection coating**.

The two reflected fields cancel fully only if they are equal, $r_1 = r_2$. With $r_1 = (1 - n_\mathrm{c})/(1 + n_\mathrm{c})$ and $r_2 = (n_\mathrm{c} - n_\mathrm{g})/(n_\mathrm{c} + n_\mathrm{g})$, this asks for $n_\mathrm{c} = \sqrt{n_\mathrm{g}}$, where $n_\mathrm{g}$ is the index of the glass. When we add the bounces inside the layer, a quarter-wave layer reflects
$$ R = \left(\frac{n_\mathrm{g} - n_\mathrm{c}^2}{n_\mathrm{g} + n_\mathrm{c}^2}\right)^2 , $$ {#eq:ifr-coating-r}
which is zero for $n_\mathrm{c} = \sqrt{n_\mathrm{g}}$ (@exr:ifr-coating-design).

::: example ex:ifr-coating (A coating of MgF₂)
A lens of N-BK7 glass, with $n_\mathrm{g} = 1.51852$ at \qty{550}{nm}, gets a coating of MgF₂ with $n_\mathrm{c} = 1.37851$. Find the thickness of a quarter-wave layer for \qty{550}{nm}, and the reflectance of the coated face. Compare it with the bare face.

*Estimate.* The wavelength in MgF₂ is about $550/1.4 \approx \qty{400}{nm}$, and a quarter of this is about \qty{100}{nm}.

*Solution.* @eq:ifr-quarter-wave gives
$$ d = \frac{\qty{550}{nm}}{4 \times 1.37851} = \qty{99.75}{nm} . $$
Here $n_\mathrm{c}^2 = 1.90029$, so @eq:ifr-coating-r gives $R = (-0.38177/3.41881)^2 = 0.01247$. The bare face has $R = (0.51852/2.51852)^2 = 0.04239$, so the coating cuts the reflection to less than a third.

*Check.* The best index would be $\sqrt{1.51852} = 1.2323$. MgF₂ has a higher index, so the two fields are not equal, and some light still reflects. A durable solid with an index as low as 1.23 is hard to find, while MgF₂ is hard and stable.
:::

The layer is a quarter wave thick for only one wavelength (@fig:ifr-coating). At \qty{400}{nm} the coated face reflects 2.26 percent, and at \qty{700}{nm} it reflects 1.58 percent. Red and violet light reflect more than green, so the reflections in a coated lens look purple. Better lenses use several layers, which can keep the reflection below 0.5 percent across the visible range.

::: figure fig:ifr-coating {fig=e3-07-coating width=1}
An anti-reflection coating. (a) A layer of MgF₂ \qty{99.75}{nm} thick on glass, from which the two reflected waves leave half a wave out of step. (b) The reflectance against the wavelength for bare N-BK7 and for the same glass with the layer, computed from the indices of N-BK7 and MgF₂. The layer reflects 1.25 percent at \qty{550}{nm}, 2.26 percent at \qty{400}{nm} and 1.58 percent at \qty{700}{nm}.
:::

::: check chk:ifr-films
1. A soap film with $n = 1.333$ looks dark in reflected light of \qty{600}{nm}, at normal incidence. Find the two smallest thicknesses that it can have, other than zero.
2. Light reflects from a thin layer of water on glass with $n = 1.52$. Which of the two reflections turn over?
3. Under a microscope, the fringes of an air wedge in light of \qty{550}{nm} are \qty{0.20}{mm} apart. Find the angle of the wedge.
4. Find the radius of the third dark Newton ring for $R = \qty{1.0}{m}$ and $\lambda = \qty{589}{nm}$.
5. Find the thickness of a quarter-wave layer of MgF₂ for red light of \qty{650}{nm}, with $n_\mathrm{c} = 1.377$.
:::
