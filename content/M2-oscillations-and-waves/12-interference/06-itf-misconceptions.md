---
title: Misconceptions
---

Each block below states a common [wrong idea]{.idx key="misconceptions!about interference"}, says why it seems right, and gives the physics that replaces it.

::: misconception mis:itf-energy-destroyed (At a quiet spot the energy is destroyed)
*The idea.* Two waves meet at a quiet spot and cancel. The energy of the two waves at that spot is gone, so interference destroys energy.

*Why it seems right.* At the quiet spot the air does not move, and air that does not move has no energy of sound. [Headphones that cancel noise]{.idx key="noise-cancelling headphones"} also seem to remove sound.

*The physics.* Interference moves energy from one place to another, and it does not destroy it. On a loud line the intensity is $4I_1$, twice the sum of the two sources, as @sec:itf-energy shows. The mean of $4I_1\cos^2(\phi/2)$ over a full cycle of $\phi$ is $2I_1$, so over a region with many loud and quiet lines the intensities of the two sources add. @fig:itf-far-intensity shows the loud peaks that take the energy of the quiet directions. When the sources are closer than about a wavelength, the sum over all directions can differ from $2I_1$. Then each source pushes against the pressure of the other, and the power that the sources give out changes, as @exr:itf-energy-sphere shows. The energy is still conserved, because the amplifier then gives out more or less power. A headphone that cancels noise makes a quiet place only in the small space at your ear, and does not remove the sound from the room.
:::

::: misconception mis:itf-twice-loud (Two speakers always give twice the sound of one)
*The idea.* One speaker gives a certain intensity at your seat. Add a second speaker that plays the same sound, and the intensity at your seat is twice as large.

*Why it seems right.* Two lamps on a desk do give twice the light of one. For music and speech from two speakers, a second speaker does add about the same intensity again in most seats.

*The physics.* That is true only for incoherent sources, by @eq:itf-incoherent. Two speakers that play one steady tone from one amplifier are coherent, and the intensity follows @eq:itf-two-general. On a loud line it is four times that of one speaker, and on a quiet line it is near zero, as @lab:itf-two-speakers shows. Twice the intensity is the mean over many loud and quiet lines, not the value at your seat. Music has many frequencies, and each frequency has its own loud and quiet lines. In most seats some frequencies are loud and others quiet, so the total is close to twice that of one speaker. Two lamps are incoherent, so their intensities add at every point (@sec:itf-random-phases).
:::

::: misconception mis:itf-sharp-edges (Diffraction happens only at sharp edges)
*The idea.* Diffraction is the bending of a wave round a sharp edge, such as the edge of a razor blade or of a narrow slit. A smooth or round object makes no diffraction.

*Why it seems right.* The best-known pictures of diffraction come from narrow slits and sharp edges. The shadow of a coin in the light of a small lamp has an edge that looks sharp.

*The physics.* Diffraction happens whenever a wavefront has a limited width, by Huygens' principle (@sec:itf-huygens). Each point of the open part of the front is a source of wavelets. The spread of the wave depends on the width $a$ of the open part, not on the shape of its edge. The first zero is at $\sin\theta = \lambda/a$, by @eq:itf-gap-zero. So a beam with no edge at all also spreads. The sound of a speaker of finite size spreads in this way, and so does the beam of a laser. Any edge, sharp or round, gives a shadow edge about $\sqrt{\lambda L}$ wide at the distance $L$ behind it (@sec:itf-edges). For light at $\qty{2}{m}$ this width is about a millimetre, so the edge of the shadow of the coin looks sharp to the eye.
:::

::: misconception mis:itf-small-gap-blocks (A gap smaller than a wavelength stops the wave)
*The idea.* A wave needs room to pass. If a gap is narrower than one wavelength, the wave cannot fit through it and is stopped.

*Why it seems right.* A narrow gap does let less power through than a wide one. The wave that comes out behind it also spreads over all directions, so it is weak in each one.

*The physics.* A gap narrower than $\lambda$ does not stop the wave. The gap acts like a single small source: the wave behind it spreads in half circles over all directions, and @eq:itf-gap-intensity has no zero. The door of @ex:itf-door in @sec:itf-door-harbour is $\qty{0.90}{m}$ wide, and sound of $\qty{200}{Hz}$, with $\lambda = \qty{1.715}{m}$, passes it and fills the whole room behind it. That is why you hear the low notes of music through a door that is only a little open. Less power passes a narrow gap, because the gap takes in less of the incoming front. But the wave that comes through spreads into the shadow, where a wide gap would leave nearly no wave.
:::

::: misconception mis:itf-any-steady (Any two sources give a steady pattern)
*The idea.* Two sources of waves always make loud and quiet lines that stay in place. Two violins, two lamps or two phones that play a tone should all show a fixed pattern.

*Why it seems right.* The ripples of two stones in a pond and the two speakers of @sec:itf-two-sources do give a fixed pattern. The rule for the loud and quiet places uses only the path difference.

*The physics.* The rule of @eq:itf-loud-quiet holds only for sources with the same frequency and a fixed phase difference, that is for coherent sources (@sec:itf-steady). If the frequencies differ by $\qty{1}{Hz}$, the pattern moves past each point once each second, as the two violins of @ex:itf-violins show. Two phones that play one sound file can differ by about $\qty{0.1}{Hz}$ at $\qty{2}{kHz}$, because their clocks differ (@exr:itf-phone-clocks). If the phase difference jumps at random, the intensities add, and the mean pattern is flat (@fig:itf-incoherent). Two lamps are of this kind. The usual way to get a steady pattern is to split one source in two, as the lab does with one phone and two speakers on one cable.
:::
