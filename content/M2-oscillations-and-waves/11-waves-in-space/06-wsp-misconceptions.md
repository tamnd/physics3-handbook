---
title: Misconceptions
---

Each block below states a common [wrong idea]{.idx key="misconceptions!about waves in space"}, says why it seems right, and gives the physics that replaces it.

::: misconception mis:wsp-drum-harmonics (A drum has a fundamental and harmonics, as a string does)
*The idea.* Every instrument has a lowest frequency and a series of harmonics at 2, 3 and 4 times that frequency. A drum is one more instrument, so its modes follow the same pattern.

*Why it seems right.* Strings and the air in pipes, which Chapter 8 studied, do have harmonics, and most instruments that play a tune use them. A tabla and a timpani also give a clear pitch.

*The physics.* The modes of a round membrane are at the zeros of Bessel functions, by @eq:wsp-drum-frequencies, and these zeros are not whole multiples of one number. The second mode of an ideal drum head is at 1.593 times the lowest, not 2 times, as @sec:wsp-no-harmonics shows, and @fig:wsp-drum-vs-string compares the two patterns. So a plain drum has overtones, but not harmonics, and it gives no clear pitch. The tabla and the timpani have a pitch because their makers change the membrane: a loaded patch or the air of a kettle moves the modes close to whole multiples, as @sec:wsp-tabla-timpani tells.
:::

::: misconception mis:wsp-pitch-rises (The pitch of an approaching car rises as it comes nearer)
*The idea.* While a car comes toward you, its pitch goes up and up. It is highest when the car is nearest, and then it drops.

*Why it seems right.* The sound does grow while the car comes, and many people hear a growing sound as a rising sound. Cartoons and films often add a rising whine to a car that comes nearer.

*The physics.* The pitch depends on the part of the velocity along the line of sight, by @eq:wsp-doppler-angle. A car far away on a straight road comes almost straight toward you, so you hear nearly the full shift, $\qty{438}{Hz}$ for the horn of @ex:wsp-car-horn. As the car comes nearer, the line of sight turns away from the road, so the pitch falls a little, and then it falls fast during the pass. It never rises, as @fig:wsp-mis-car-level shows and @sec:wsp-passing-car explains. What rises is the loudness: by the inverse square law the intensity grows 400 times while the car comes from $\qty{200}{m}$ to $\qty{10}{m}$.
:::

::: figure fig:wsp-mis-car-level {fig=m2-11-mis-car-level width=1.0}
A car with a horn of $\qty{400}{Hz}$ comes at $\qty{30}{m/s}$ and passes $\qty{10}{m}$ from you, nearest at $t = 0$. (a) The pitch that you hear: it falls a little while the car comes and falls fast during the pass. (b) The level of the sound, in decibels below the level at the nearest point. Compare the two panels: the loudness grows by 26 dB in the last six seconds, and the pitch does not rise.
:::

::: misconception mis:wsp-shift-distance (The Doppler shift depends on the distance to the source)
*The idea.* A source that is near gives a large Doppler shift, and a source that is far away gives a small one. The [siren]{.idx} of an ambulance a kilometre away sounds almost at its own pitch.

*Why it seems right.* Near the source the shift changes fast, during the pass. Far away it seems to change less, and the sound is faint, so the shift is harder to notice.

*The physics.* The distance $D$ cancels in the derivation of @eq:wsp-doppler in @sec:wsp-both-moving. The shift depends only on the speeds along the line of sight, so a source that comes straight at $v_\mathrm{src}$ gives the same shift at $\qty{1}{km}$ as at $\qty{10}{m}$. The closest distance of a passing source sets only how long the fall of the pitch takes, as @fig:wsp-car-pass shows. The lab of @lab:wsp-doppler-swing uses this: the largest and the smallest frequency do not depend on the distance $D$ of phone B, as long as phone B is outside the circle.
:::

::: misconception mis:wsp-intensity-one-over-r (The intensity of sound falls as $1/r$)
*The idea.* Twice as far from a source, the sound is half as strong. The intensity falls as $1/r$, as the amplitude of the wave does.

*Why it seems right.* The amplitude of a spherical wave does fall as $1/r$, by @eq:wsp-spherical-wave. Near a busy road the sound also falls as $1/r$, and that is the case that many people know.

*The physics.* The intensity is the power per area, and it goes as the square of the amplitude, so it falls as $1/r^2$. The energy of a small source crosses each sphere round it, and the area of a sphere grows as $r^2$, as @sec:wsp-energy-spheres shows. Twice as far away, the intensity is four times smaller, and the level of the sound is 6 dB lower. The fall as $1/r$ is real near a long line source, such as a road with heavy traffic, where the energy spreads over cylinders. That is one of the limits of the inverse square law in @sec:wsp-inverse-square-limits.
:::

::: misconception mis:wsp-observer-source-same (A moving observer and a moving source at the same speed give the same shift)
*The idea.* Only the relative motion matters. A source that comes toward you at $\qty{30}{m/s}$ and you who move toward the source at $\qty{30}{m/s}$ must give the same shift.

*Why it seems right.* In mechanics only relative velocities matter, as Volume M1 shows. For small speeds the two shifts are almost equal, so everyday sounds do not show a difference.

*The physics.* Sound moves through air, and the air is a frame of its own, as @sec:wsp-medium-frame explains. A moving source changes the wavelength in the air, and a moving observer does not. So @eq:wsp-doppler is not symmetric. A source that comes at $v/2$ doubles the frequency, but an observer who comes at $v/2$ raises it by half, as @fig:wsp-doppler-ratio shows. At $\qty{30}{m/s}$ the horn of @ex:wsp-car-horn gives $\qty{438.3}{Hz}$ for the moving car and $\qty{435.0}{Hz}$ for the moving listener. The two shifts differ by a term of the order of $(u/v)^2$. In the lab of @lab:wsp-doppler-swing this term is only about $\qty{1}{Hz}$, as @exr:wsp-lab-one-phone shows.
:::
