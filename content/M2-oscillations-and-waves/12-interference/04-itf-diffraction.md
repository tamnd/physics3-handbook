---
title: Diffraction
---

You hear a person who talks in the next room through an open door, but you do not see the person. Waves of the sea enter a [harbour]{.idx} through its mouth and then reach the quays behind the [breakwater]{.idx}. Light from a window makes a patch with sharp edges on the floor. All three are waves that pass a gap. They behave differently because their wavelengths compared with the gap are different. This section treats a gap as a line of many sources, and uses the result of @sec:itf-many-sum to find how much a wave spreads behind it.

## Huygens' principle {#sec:itf-huygens}

In 1690 [Christiaan Huygens]{.idx key="Huygens, Christiaan"} gave a rule that builds each new wavefront from the one before it [@huygens1690]. **Huygens' principle** says: each point of a wavefront acts as a small source. It sends a small spherical wave forward, a [wavelet]{.idx key="Huygens' principle!wavelet"}, with the frequency and the phase of the wave at that point (@sec:wsp-spherical-waves). After a time $t$, each wavelet has the radius $vt$. The new wavefront is the surface that touches all the wavelets, their envelope.

@fig:itf-huygens-gap shows the rule for a plane wavefront in open space. The wavelets of all the points have the same radius, so their envelope is a plane, a distance $vt$ farther on. The wave goes straight on, and it does not spread sideways. A wavelet by itself spreads to all sides. To the side, each wavelet is cancelled by the wavelets of its neighbours, which arrive with all phases.

Now put a wall with a gap in the path of the plane wave. The wall stops the part of the wavefront that hits it. Only the points in the gap send wavelets forward. In the middle of the gap the envelope is still flat. At each edge, the wavelet of the last point has no neighbour on the wall side to cancel it. So the envelope curves round the edge into the space behind the wall.

::: figure fig:itf-huygens-gap {fig=m2-12-huygens-gap width=1}
Huygens' construction. Look at the envelope of the wavelets: in open space it is a plane, and behind a gap it curves round the edges of the gap.
:::

Huygens' rule, as stated, has one fault. A wavelet spreads backward as well as forward, but no wave runs back from a wavefront in open space. We use only the forward half of each wavelet. The full theory of [Fresnel]{.idx key="Fresnel, Augustin-Jean"} and [Kirchhoff]{.idx key="Kirchhoff, Gustav"}, in Volume E3 (Optics), removes the backward wave and gives the strength of each wavelet in each direction. Here we treat each wavelet as equally strong in all forward directions. The full theory changes this strength slowly with the angle, and it does not move the zeros found below.

## A gap as many sources {#sec:itf-gap}

Huygens' principle makes a gap into a line of sources. Take a gap of width $a$ in a thin wall. Here $a$ is the width of the gap; in Chapter 5 the same letter was the spacing of a chain. A plane wave arrives head on, so all points of the gap are on one wavefront and in phase. The gap is much longer than wide, a slit, and we look at the plane across it. We look far behind the gap.

Each point of the gap is a source, and the sources are packed without spaces. So we take $N$ sources at the spacing $d = a/N$ and let $N$ grow without limit. The phase step of @eq:itf-many-step then gets smaller, and the sum of the steps across the gap stays fixed:

$$ \Phi = N\phi = k a\sin\theta . $$ {#eq:itf-gap-phase}

$\Phi$ is the phase difference across the whole gap, between the waves of its two edges.

::: derivation der:itf-gap (The intensity behind a gap)
Take $N$ sources at the spacing $d = a/N$, with the phase step $\phi = kd\sin\theta = \Phi/N$. The gap passes a fixed amount of wave, so the sum of the amplitudes of the sources, $A_0 = N A_1$, stays the same as $N$ grows. By @eq:itf-many-sum, the amplitude far away is

$$ |\tilde{\psi}| = \frac{A_0}{N} \left| \frac{\sin(\Phi/2)}{\sin(\Phi/(2N))} \right| = A_0 \left| \frac{\sin(\Phi/2)}{N\sin(\Phi/(2N))} \right| . $$

As $N$ grows, the angle $\Phi/(2N)$ gets small, and $\sin(\Phi/(2N)) \approx \Phi/(2N)$. So $N\sin(\Phi/(2N)) \to \Phi/2$, and $|\tilde{\psi}| \to A_0|\sin(\Phi/2)/(\Phi/2)|$. Straight ahead, $\Phi = 0$ and the amplitude is $A_0$. Let $I_0$ be the intensity straight ahead at the same distance from the gap. The intensity is proportional to the square of the amplitude, so

$$ I = I_0 \left[ \frac{\sin(\Phi/2)}{\Phi/2} \right]^2 , \qquad \Phi = k a\sin\theta . $$ {#eq:itf-gap-intensity}
:::

The intensity is zero where $\Phi/2$ is a nonzero multiple of $\pi$, that is where $k a\sin\theta = 2\pi m$ with $m = \pm 1, \pm 2, \ldots$ The first zeros are at

$$ \sin\theta = \frac{\lambda}{a} . $$ {#eq:itf-gap-zero}

In the polygon picture, the many short arrows of the gap form a smooth arc. At the first zero the arc closes into a full circle: the waves from the two edges differ by one full wavelength.

The spread of a wave beyond the edges of a gap or an obstacle, into the region that straight rays would leave in shadow, is **diffraction**. @eq:itf-gap-zero measures it. Behind a gap several wavelengths wide, the wave forms a beam, and the beam spreads to an angle of about $\lambda/a$ on each side. Outside the central beam there are side peaks. The highest of them has $0.047$ of the intensity of the [central peak]{.idx key="diffraction!central peak"}.

A gap narrower than one wavelength behaves in another way. When $a < \lambda$, @eq:itf-gap-zero needs $\sin\theta > 1$, so there is no zero at all. The wave then spreads to every direction behind the gap. For $a = 0.5\lambda$, at $\theta = \qty{90}{°}$, $\Phi/2 = \pi/2$ and @eq:itf-gap-intensity gives $I = (2/\pi)^2 I_0 = 0.41 I_0$. A small gap does not stop a wave: it makes the gap into a new source of a wave that spreads out. @fig:itf-gap-pattern compares the three cases.

::: figure fig:itf-gap-pattern {fig=m2-12-gap-pattern width=0.9 interactive=itf-gap}
The intensity far behind a gap against the direction, for three widths of the gap. Watch the central peak get narrower as the gap gets wider, and see that the narrowest gap has no zero at all.
:::

These results hold far from the gap. Near it, the path differences from the gap do not grow in proportion to $\sin\theta$, and the pattern has another shape. The pattern of @eq:itf-gap-intensity forms at distances larger than about $a^2/\lambda$.

## Sound round a door, waves in a harbour {#sec:itf-door-harbour}

A door is a gap about $\qty{2}{m}$ high and less than $\qty{1}{m}$ wide. For a rectangular opening far away, the pattern in the horizontal plane through its middle follows @eq:itf-gap-intensity with $a$ equal to the width. The wavelengths of speech and music in air are from a few centimetres to a few metres, comparable with the door.

::: example ex:itf-door (Sound through a door)
A door $a = \qty{0.90}{m}$ wide is open in the wall of a room. Sound from the hall arrives at the door as a plane wave, head on. In the horizontal plane, find how the sound spreads in the room at $f = \qty{200}{Hz}$ and at $f = \qty{5.0}{kHz}$. Take $v = \qty{343}{m/s}$ [@cramer1993].

*Solution.* At $f = \qty{200}{Hz}$ the wavelength is $\lambda = v/f = \qty{1.715}{m}$. This is longer than the door, so @eq:itf-gap-zero would need $\sin\theta = \lambda/a = 1.715/0.90 = 1.91$. There is no zero, and the sound fills the room behind the door. At $f = \qty{5.0}{kHz}$, $\lambda = v/f = \qty{0.0686}{m}$, and

$$ \sin\theta = \frac{\lambda}{a} = \frac{\qty{0.0686}{m}}{\qty{0.90}{m}} = 0.0762, \qquad \theta = \qty{4.4}{°} . $$

The high notes go through the door as a narrow beam, $\qty{4.4}{°}$ to each side of the straight line.

*Check.* The far pattern forms beyond $a^2/\lambda$. At $\qty{200}{Hz}$ this is $(\qty{0.90}{m})^2/\qty{1.715}{m} = \qty{0.47}{m}$, inside any room. At $\qty{5.0}{kHz}$ it is $(\qty{0.90}{m})^2/\qty{0.0686}{m} = \qty{11.8}{m}$. A normal room is shorter than this, so near the door the high notes form a beam about as wide as the door, as @fig:itf-door shows. Both results neglect the walls of the room, which reflect sound and spread it further. In a real room you hear the high notes from the side too, but they are weaker there than the low notes.
:::

::: figure fig:itf-door {fig=m2-12-door width=1}
The sound in a room behind a door, computed from wavelets in the doorway, shaded by its intensity compared with the strongest intensity at the same distance from the door. Compare the two frequencies: the low tone fills the room, and the high tone stays in a strip in front of the door.
:::

The same physics acts on water waves. A harbour shelters boats behind a breakwater with a mouth. Waves that come through the mouth spread into the harbour by diffraction.

::: example ex:itf-harbour (Swell through a harbour mouth)
A swell of period $T = \qty{10}{s}$ arrives head on at a straight breakwater with a mouth $a = \qty{200}{m}$ wide. The water is $h = \qty{10}{m}$ deep everywhere. Find the wavelength and the angle of the first zeros behind the mouth.

*Solution.* The wavelength comes from the dispersion relation of water waves, @eq:dsp-water. For waves this long, the surface tension term is less than one part in $10^7$ of the gravity term, so $\omega^2 = gk\tanh(kh)$, with $\omega = 2\pi/T = \qty{0.628}{rad/s}$. This equation has no closed solution for $k$. A computer finds $k = \qty{0.0680}{rad/m}$, so $kh = 0.680$ and $\lambda = 2\pi/k = \qty{92.4}{m}$. In deep water the same period would give the wavelength $gT^2/(2\pi) = \qty{156}{m}$, so the depth matters here. By @eq:itf-gap-zero,

$$ \sin\theta = \frac{\lambda}{a} = \frac{\qty{92.4}{m}}{\qty{200}{m}} = 0.462, \qquad \theta = \qty{27.5}{°} . $$

*Check.* $\sqrt{gk\tanh(kh)} = \sqrt{\const{g} \times \qty{0.0680}{rad/m} \times \tanh(0.680)} = \qty{0.628}{rad/s}$, which is $\omega$. The far pattern forms beyond $a^2/\lambda = (\qty{200}{m})^2/\qty{92.4}{m} = \qty{433}{m}$, so the zeros at $\qty{27.5}{°}$ describe the harbour beyond about half a kilometre. Nearer the mouth, @fig:itf-harbour shows a wide beam with weaker waves at the sides. The model also needs a uniform depth and walls and shores that do not reflect. Real harbours have neither, and engineers test their designs with computer models and models in a tank.
:::

::: figure fig:itf-harbour {fig=m2-12-harbour width=1}
The waves behind a harbour mouth at one instant, computed from wavelets in the mouth. Follow the crests from the open sea through the mouth: they turn into arcs, and their shade shows where the waves are strong.
:::

## Edges and shadows {#sec:itf-edges}

Diffraction also acts at a single edge, for example the edge of a building or of a hill. By Huygens' principle, the points of the wavefront near the edge have no neighbours on one side. Their wavelets spread into the shadow. So the edge of a shadow is not sharp. Its width can be estimated. Take a point at the distance $L$ behind the edge. A point of the wavefront at the distance $s$ from the edge is farther from it by about $s^2/(2L)$ than the edge itself, for $s \ll L$. The wavelets of the points with $s$ below about $\sqrt{\lambda L}$ arrive within half a wavelength of each other, so they add without cancelling. The light and dark change over a width of about $\sqrt{\lambda L}$ at the edge of the shadow.

For sound of $\qty{1}{kHz}$, $\lambda = \qty{0.343}{m}$, at $L = \qty{10}{m}$ behind a wall, $\sqrt{\lambda L} = \qty{1.9}{m}$. The edge of the sound shadow is a wide, soft change. For red light of $\qty{633}{nm}$ at $L = \qty{2.0}{m}$ behind an edge, $\sqrt{\lambda L} = \qty{1.1}{mm}$. The edge of a shadow of light looks sharp to the eye, but it is not.

## The same pattern for light {#sec:itf-light}

Light is a wave too, with a wavelength of about $\qty{0.4}{\mu m}$ to $\qty{0.7}{\mu m}$. In 1804 Thomas Young described the bright and dark fringes in and beside the shadow of a narrow card, and he explained them by interference [@young1804]. The gaps of daily life, a window or a door, are about a million times wider than these wavelengths. So by @eq:itf-gap-zero, light passes them with a spread of the order of a millionth of a radian, and it seems to travel in straight lines. To see diffraction of light, we need a gap that is a small number of wavelengths wide.

Take a slit $a = \qty{0.10}{mm}$ wide and the red light of a [laser]{.idx}, $\lambda = \qty{633}{nm}$. The light arrives at the slit as a plane wave, head on. A screen is $L = \qty{2.0}{m}$ behind the slit, much farther than $a^2/\lambda = \qty{1.6}{cm}$. The first dark places are at

$$ \sin\theta = \frac{\lambda}{a} = \frac{\qty{633}{nm}}{\qty{0.10}{mm}} = 0.00633, \qquad \theta = \qty{0.363}{°} . $$

For this small angle $\tan\theta \approx \sin\theta$, so on the screen they are $L\tan\theta = \qty{2.0}{m} \times 0.00633 = \qty{12.7}{mm}$ from the middle. The central band is $\qty{25}{mm}$ wide, 250 times wider than the slit. @fig:itf-slit-light shows the pattern. It has the same form as the sound through the door and the swell through the harbour mouth. Only the scale is different. Volume E3 (Optics) continues from here, with slits, gratings and the sharpness of the images of lenses and eyes.

::: figure fig:itf-slit-light {fig=m2-12-slit-light width=1}
Red light through a narrow slit, on a far screen. The strip is shaded on a compressed scale so that the weak side bands show. Compare it with the graph below, which uses the true intensity.
:::

::: check chk:itf-diffraction
1. A plane wave passes a gap four wavelengths wide, head on. At what angle, far away, is the first zero?
2. Why do you hear a person round the edge of an open door, but not see the person?
3. You halve the width of a slit for light. What happens to the width of the central band on a far screen?
4. By Huygens' principle, every point of a plane wavefront sends wavelets to all sides. Why does the plane wave in open space not spread sideways?
:::
