---
title: Misconceptions
---

Each block below states a common [wrong idea]{.idx key="misconceptions!about dispersion"}, says why it seems right, and gives the physics that replaces it.

::: misconception mis:dsp-energy-with-crests (The energy of a wave moves with its crests)
*The idea.* A wave carries its energy forward with its crests. If the crests of a swell move at $\qty{15.6}{m/s}$, the energy reaches the coast at $\qty{15.6}{m/s}$.

*Why it seems right.* The crests are the part of the wave that we see move. On a string without stiffness, which Chapter 7 studied, the crests and the energy do move at one speed.

*The physics.* The energy moves with the group, at the group velocity $\mathrm{d}\omega/\mathrm{d}k$ of @sec:dsp-two-waves. In a medium without dispersion the group velocity and the phase velocity are equal, so the difference does not show. On deep water the group moves at half the speed of the crests, by @eq:dsp-deep-group. A swell of period $\qty{10}{s}$ has crests at $\qty{15.6}{m/s}$, but its energy travels at $\qty{7.8}{m/s}$. Each crest is born at the back of the group, moves through it, and dies at the front, as @fig:dsp-group-xt shows. The forecast of swell in @sec:dsp-swell-sorting uses the group velocity, and with the phase velocity it would give arrival times that are half the true times.
:::

::: misconception mis:dsp-longer-faster (Longer waves are always faster)
*The idea.* Long waves on water are fast and short waves are slow. So in any medium, a longer wave moves faster.

*Why it seems right.* Swell of long period arrives first, and a [tsunami]{.idx}, the longest wave of the sea, is the fastest. In the chain of beads of Chapter 5 the short waves are also slower.

*The physics.* It depends on the dispersion relation of the medium. For gravity waves on deep water, $v_\mathrm{p} = \sqrt{g/k}$, so longer waves are faster. For ripples shorter than $\qty{1.71}{cm}$, surface tension wins, and shorter ripples are faster, as @sec:dsp-min-speed shows and the lab of @sec:dsp-ripple-lab measures. On a stiff string, too, short waves are faster than long waves, by @eq:dsp-stiff-string. On a string without stiffness, all waves have the same speed. No rule fits all media: find $\omega(k)$ and take its slope.
:::

::: misconception mis:dsp-faster-boat-narrower (A faster boat makes a narrower wake)
*The idea.* A slow boat leaves a wide V behind it, and a fast boat leaves a narrow V. So you can find the speed of a boat from the angle of its wake.

*Why it seems right.* The cone of sound behind a [supersonic plane]{.idx key="supersonic flight"} does get narrower when the plane flies faster. Photos of fast motorboats also often show a narrow V.

*The physics.* On deep water the Kelvin wake has the half-angle $19.47^\circ$ and the full angle of about $39^\circ$ at every speed, as @sec:dsp-kelvin shows with @eq:dsp-kelvin-angle. The speed $U$ cancels in the derivation, because the group velocity is half the phase velocity at every wavelength. What changes with the speed is the size of the pattern: the crests across the track are $2\pi U^2/g$ apart, so twice the speed gives four times the distance. The cone of sound is different, because sound in air has no dispersion. The photos of fast boats show a real effect: when $U$ is more than about $0.5\sqrt{gL}$, with $L$ the length of the hull, the brightest crests lie in a narrower wedge [@rabaud2013]. But the edge of the Kelvin wedge does not move.
:::

::: misconception mis:dsp-tsunami-wall (A tsunami is a tall wall of water out at sea)
*The idea.* A tsunami crosses the ocean as a huge wave, tens of metres high, and a ship far out at sea sees it come.

*Why it seems right.* Films and pictures show tsunamis as walls of water, and those are the pictures from the coast.

*The physics.* Over the open ocean a tsunami is usually less than a metre high, and its wavelength is hundreds of kilometres. In @ex:dsp-tsunami a period of 20 minutes over $\qty{4000}{m}$ of water gives $\lambda = \qty{238}{km}$, 60 times the depth. So the whole ocean is shallow for the wave, in the sense of @sec:dsp-deep-shallow, and @fig:dsp-mis-tsunami-scale draws it to scale. A ship rises by less than a metre over ten minutes, and nobody on board notices it. Near the coast the depth falls, and the wave slows from $\qty{198}{m/s}$ to $\qty{10}{m/s}$ or less. The back of the wave catches up with the front, and the height grows. The wall of water forms only there.
:::

::: figure fig:dsp-mis-tsunami-scale {fig=m2-10-mis-tsunami-scale width=1.0}
One wavelength of the tsunami of @ex:dsp-tsunami over the ocean, drawn to scale in both directions. The ocean is the thin band at the bottom. At this scale a wave 1 m high is 4000 times thinner than the band.
:::

::: misconception mis:dsp-spreading-loses-energy (A packet that spreads loses its energy)
*The idea.* A packet of waves in a medium with dispersion gets lower as it travels. So the medium takes its energy away, as friction does.

*Why it seems right.* The height of the packet does fall, and a lower wave carries less energy at each place.

*The physics.* Dispersion moves energy around but does not remove it. In @sec:dsp-packet-width the waves of a packet separate, because each wave number moves at its own group velocity. The packet gets wider as its height falls, and the square of the height times the width stays the same, so the total energy stays the same. Friction is a different effect: it damps the motion, as for the damped oscillator of @sec:dmp-equation, and turns the energy of the wave into heat. A real wave can have both effects, but a medium with dispersion and no damping keeps all its energy.
:::
