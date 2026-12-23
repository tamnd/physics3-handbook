---
title: Brewster's angle
---

Turn a polarizer sheet in front of the glare of a lake, and at one angle of view the glare almost goes out. The tangent law of @eq:frs-sine-forms showed that $r_\mathrm{p} = 0$ when $\theta_1 + \theta_2 = 90^\circ$. This section finds that angle, explains it with the electrons in the glass, and puts it to work in sunglasses, lasers and old polarizers.

## The angle

Put $\theta_2 = 90^\circ - \theta_1$ into Snell's law. Then $n_1\sin\theta_1 = n_2\sin(90^\circ - \theta_1) = n_2\cos\theta_1$, and the ratio of sine to cosine is a tangent.

::: definition def:frs-brewster-angle (Brewster's angle)
**Brewster's angle** $\theta_\mathrm{B}$ is the angle of incidence at which a surface reflects no p-polarized light. For light from a material of index $n_1$ into one of index $n_2$,
$$ \tan\theta_\mathrm{B} = \frac{n_2}{n_1} . $$ {#eq:frs-brewster}
At this angle the reflected and the refracted rays are at a right angle to each other.
:::

Light from the other side meets the same surface at $\theta'_\mathrm{B}$ with $\tan\theta'_\mathrm{B} = n_1/n_2$. The two angles add to $90^\circ$, so $\theta'_\mathrm{B}$ is the angle of refraction for light that arrives at $\theta_\mathrm{B}$. A beam that meets a parallel sheet at Brewster's angle meets the second face at its Brewster's angle too. So p light crosses the whole sheet with no reflection at all.

The s wave still reflects at $\theta_\mathrm{B}$: with $\theta_1 + \theta_2 = 90^\circ$, the sine law of @eq:frs-sine-forms gives $r_\mathrm{s} = -\sin(2\theta_\mathrm{B} - 90^\circ) = \cos 2\theta_\mathrm{B}$. So light reflected at Brewster's angle is wholly s light, whatever light came in, which is why Brewster called it the polarizing angle.

::: example ex:frs-brewster (Brewster's angle of water and of glass)
Find Brewster's angle for light from air on water with $n = 1.3334$ and on glass with $n = 1.5168$. Find the angle of refraction and $R_\mathrm{s}$ at this angle, and the reflectance for unpolarized light.

*Estimate.* $\tan 45^\circ = 1$ and $\tan 60^\circ = 1.73$, so for indices of 1.3 to 1.5 the angle lies between $50^\circ$ and $60^\circ$. Water has the smaller index, so it has the smaller angle.

*Solution.* For water, $\theta_\mathrm{B} = \arctan 1.3334 = 53.131^\circ$ and $\theta_2 = 90^\circ - \theta_\mathrm{B} = 36.869^\circ$. Then $r_\mathrm{s} = \cos 106.263^\circ = -0.28005$ and $R_\mathrm{s} = 0.07843$. For glass, $\theta_\mathrm{B} = \arctan 1.5168 = 56.604^\circ$ and $\theta_2 = 33.396^\circ$. Then $r_\mathrm{s} = \cos 113.208^\circ = -0.39407$ and $R_\mathrm{s} = 0.15529$. Unpolarized light carries half of its power as s light, and $R_\mathrm{p} = 0$, so $R = \tfrac12 R_\mathrm{s}$: 0.0392 for water and 0.0776 for glass.

*Check.* Snell's law for water: $\sin 53.131^\circ = 0.80000$ and $1.3334 \times \sin 36.869^\circ = 1.3334 \times 0.60000 = 0.80004$. The angles agree with the zeros of $R_\mathrm{p}$ in @fig:frs-reflectance, $53.1^\circ$ and $56.6^\circ$.
:::

The index changes a little with the colour, and so does $\theta_\mathrm{B}$. N-BK7 glass has $n = 1.52238$ in blue light at \qty{486.1}{nm} and 1.51432 in red light at \qty{656.3}{nm} [@schott2014nbk7]. Its Brewster's angle moves only from $56.70^\circ$ to $56.56^\circ$, so one angle works for the whole visible range.

## The electrons in the glass

The Fresnel equations give the angle, but why does the p wave have a dark angle while the s wave has none? A picture of the electrons gives the reason. The transmitted wave makes the electrons in the glass swing along its field $\mathbf{E}$, and those near the surface send out the reflected wave. A swinging charge sends no light along the line of its swing (@sec:pol-nature).

For s light the electrons swing along $y$, across every ray in the plane of incidence, so they always send light along the reflected ray. For p light they swing in the plane of incidence, across the refracted ray (@fig:frs-dipole). The reflected ray leaves at $\theta_1$ on the other side of the normal. When $\theta_1 + \theta_2 = 90^\circ$, it points along the line of the swing, where the electrons send nothing.

::: figure fig:frs-dipole {fig=e3-06-dipole width=1}
The swinging electrons near the surface send out the reflected wave. (a) Away from Brewster's angle, the electrons in the glass swing across the refracted ray, and part of their light goes along the reflected ray. (b) At Brewster's angle the reflected ray would point along the line of the swing, where a swinging charge sends no light. The lobes show how much light each electron sends in each direction.
:::

The picture is not a derivation, but it gets the angle right and explains why only p light has a dark angle. The electrons that matter are those in the material, driven by the field that has entered it.

## Glare and sunglasses

A lake, a wet road and a car bonnet all have a horizontal surface, with a vertical plane of incidence. The field of the s light lies across this plane, so it is horizontal. When the Sun stands $36.9^\circ$ above the horizon, its light meets a lake at $53.1^\circ$ from the normal, and the glare is wholly horizontal. It carries 3.9 percent of the sunlight that falls on the water, as @ex:frs-brewster found.

Polarized sunglasses pass the vertical field, so an ideal pair stops all of this glare. It still passes half of the light from the stones under the water, so anglers wear such glasses to see the fish. At other angles the glare is only partly polarized and the glasses remove less of it, though at $60^\circ$ they still remove 96 percent (@ex:frs-water60).

A photographer uses the same trick with a polarizing filter on the lens. A shop window seen at about $56^\circ$ from its normal reflects only s light. The filter turned to pass the p field removes the reflection, and the goods behind the glass appear. Seen along the normal the window reflects both polarizations alike, and no filter helps.

## Windows of a laser

A helium-neon laser holds its gas in a glass tube between two mirrors. The light runs back and forth through the gas many times and grows by only a few percent on each pass. Each end of the tube is closed by a window. At normal incidence the four window surfaces would cost about 16 percent on each pass, more than the gas gives. So the windows are tilted to Brewster's angle (@fig:frs-laser-window).

Fused silica has $n = 1.4570$ at \qty{632.8}{nm} [@malitson1965], so $\theta_\mathrm{B} = 55.54^\circ$. The p light crosses both windows with no loss, while the s light loses $R_\mathrm{s} = 0.1293$ at each of the four surfaces. One pass keeps only $(1 - 0.1293)^4 = 0.575$ of the s light, so only the p light grows. The beam that leaves through the mirror is linearly polarized, with its field in the plane of the tilt.

::: figure fig:frs-laser-window {fig=e3-06-laser-window width=1}
A gas laser with Brewster windows, seen from the side and not to scale. (a) The tube between two mirrors. Each window is tilted so that the beam meets it at Brewster's angle. (b) One window. The p light, with its field in the plane of the page, passes both surfaces without loss. The s light, with its field across the page, loses about 13 percent at each surface.
:::

## A pile of plates

Before polarizer sheets existed, a pile of thin glass plates at Brewster's angle made polarized light, since the p light crosses every surface in full. Each surface reflects a fraction $R_\mathrm{s}$ of the s light, and the bounces between the surfaces send part of it forward again. @exr:frs-plates gave the sum for $N$ plates, so the s light that passes is
$$ T_{\mathrm{s},N} = \frac{1 - R_\mathrm{s}}{1 + (2N - 1)R_\mathrm{s}} . $$ {#eq:frs-pile}
The light that passes has the degree of polarization $P = (1 - T_{\mathrm{s},N})/(1 + T_{\mathrm{s},N})$, from @eq:pol-degree.

For glass at its Brewster's angle, $R_\mathrm{s} = 0.1553$. How well does a pile of such plates work? One plate passes $T_{\mathrm{s},1} = 0.731$ of the s light and gives $P = 0.155$. Four plates give $T_{\mathrm{s},4} = 0.405$ and $P = 0.42$. Ten plates give $T_{\mathrm{s},10} = 0.214$ and $P = 0.65$ (@fig:frs-pile). Without the bounces, ten plates would pass $(1 - 0.1553)^{20} = 0.034$ of the s light. The bounces send much of the s light forward again, and the pile polarizes slowly.

::: figure fig:frs-pile {fig=e3-06-pile width=1}
A pile of plates at Brewster's angle for glass, $n = 1.5168$. (a) Unpolarized light meets four plates at $56.6^\circ$. The p light passes every surface. Part of the s light reflects at each surface, so the reflected light is wholly s light. (b) The degree of polarization of the light that passes against the number of plates $N$, with the bounces from @eq:frs-pile and without them. Ten plates give $P = 0.65$.
:::

The reflected light of the pile is wholly s light at every $N$. A glass surface at $56.6^\circ$ is thus a perfect polarizer by reflection, but a weak one: it reflects only 7.8 percent of unpolarized light. A polarizer sheet of @sec:pol-polarizers does far better in a thin layer.

::: check chk:frs-brewster
1. Find Brewster's angle for light from water, $n = 1.333$, into glass, $n = 1.517$.
2. Find Brewster's angle for light in glass, $n = 1.5168$, that meets the surface to air. Compare it with the critical angle.
3. A window reflects sunlight at $56^\circ$ from its normal. In which direction is the field of the reflected light?
4. Why does a helium-neon laser with Brewster windows give polarized light, even though its gas does not prefer a polarization?
:::
