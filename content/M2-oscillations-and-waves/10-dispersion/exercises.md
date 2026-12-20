---
title: Problems
---

Take $g = \const{g}$ unless a problem says otherwise. Water at $\qty{20}{°C}$ has $\gamma_\mathrm{s} = \qty{0.0728}{N/m}$ and $\rho = \qty{998}{kg/m^3}$.

## Phase velocity, group velocity and packets

::: exercise exr:dsp-crystal-chain {level=1 kind=computation}
A simple model of a crystal is the chain of beads of @eq:dsp-chain: atoms of mass $m = \qty{4.0e-26}{kg}$, a distance $a = \qty{0.25}{nm}$ apart, joined by bonds with the spring constant $\kappa = \qty{10}{N/m}$. (a) Find the speed of long waves on the chain. These waves are sound. (b) Find the highest frequency that can travel along the chain. (c) Find the phase velocity and the group velocity of waves with the wavelength $\lambda = 4a$. (d) At what wavelength is the group velocity half the speed of long waves?
:::

::: exercise exr:dsp-power-law {level=1 kind=derivation}
Over a range of wave numbers, many media have a dispersion relation of the form $\omega = Ck^n$, with constants $C$ and $n$. (a) Show that $v_\mathrm{g} = n\,v_\mathrm{p}$. (b) @fig:dsp-exr-power-law draws four such relations through one point $(k_1, \omega_1)$. Which of them have the same phase velocity at $k_1$? Put them in order of their group velocity at $k_1$. (c) For which $n$ does a packet keep its shape? Which $n$ belongs to deep water, and which to a string?
:::

::: figure fig:dsp-exr-power-law {fig=m2-10-exr-power-law width=0.6}
The relations $\omega = \omega_1(k/k_1)^n$ of @exr:dsp-power-law for four values of $n$.
:::

::: exercise exr:dsp-pond-ripples {level=2 kind=estimation}
A stone falls into a deep pond and makes a short ring of waves, about \qty{10}{cm} long. At first the ring is about \qty{20}{cm} wide: take $w_0 = \qty{20}{cm}$ as its half-width at $1/e$. Waves \qty{10}{cm} long are gravity waves on deep water, so use $\omega^2 = gk$. Estimate the spreading time, the time in which the ring doubles its width, and how far the ring moves in that time. Is it fair to treat a short part of the ring as a straight packet?
:::

::: exercise exr:dsp-snapshots {level=2 kind=computation}
@fig:dsp-exr-snapshots shows two snapshots of a wave, taken $\qty{0.10}{s}$ apart. The wave is the sum of two harmonic waves of close wave numbers, as in @eq:dsp-two-wave-sum. A dot marks one crest, and open circles mark the nodes of the envelope. The time between the snapshots is less than half a period. (a) Read the wavelength of the carrier and the distance between two nodes, and find $\bar{k}$ and $\Delta k$. (b) Find $v_\mathrm{p}$ and $v_\mathrm{g}$ from the motion of the marks, and then $\bar{\omega}$ and $\Delta\omega$. (c) Does the graph of $\omega(k)$ bend up or down here? If $\omega = Ck^n$, as in @exr:dsp-power-law, find $n$.
:::

::: figure fig:dsp-exr-snapshots {fig=m2-10-exr-snapshots width=1}
The two snapshots of @exr:dsp-snapshots. The small ticks are \qty{1}{cm} apart.
:::

::: exercise exr:dsp-late-packet {level=3 kind=derivation}
A short packet starts at $x = 0$ at $t = 0$. Long after, it has spread into a long train of waves. (a) Write the phase of each wave in @eq:dsp-packet as $\phi(k) = kx - \omega(k)t$. At large $x$ and $t$, the waves add in step only near the wave number at which $\phi$ does not change with $k$. Show that the waves at the place $x$ at the time $t$ have the wave number $k$ for which $v_\mathrm{g}(k) = x/t$. (b) On deep water, show that the waves that reach a buoy at the distance $D$ at the time $t$ have the period $T = 4\pi D/(gt)$. (c) A buoy $\qty{3000}{km}$ from a storm records waves with a period of $\qty{20}{s}$ at $\qty{53.4}{h}$ after the storm. Find the period at $\qty{80}{h}$ and at $\qty{100}{h}$, and compare with @fig:dsp-opening (b).
:::

## The stiff string and water waves

::: exercise exr:dsp-guitar-string {level=1 kind=computation}
The high E string of a steel-string guitar is a plain steel wire of diameter $d = \qty{0.25}{mm}$ and length $L = \qty{0.648}{m}$, tuned to $f_1 = \qty{329.6}{Hz}$. Take $\rho = \qty{7860}{kg/m^3}$ and $Y = \qty{2.0e11}{Pa}$. (a) Find the mass per length, the wave speed and the tension. (b) Find $B$ from @eq:dsp-inharmonicity. (c) By how many cents is the 10th partial sharp of $10f_1$? Compare $B$ with the A4 string of a piano in @ex:dsp-piano-inharmonicity.
:::

::: exercise exr:dsp-partials-data {level=2 kind=data}
Fletcher, Blackham and Stratton measured the first 20 partials of the note G2 of a piano [@fletcher1962, Table III]. In hertz they are: 98, 196, 294, 392, 492, 590, 689, 788, 889, 989, 1087, 1189, 1291, 1392, 1494, 1599, 1701, 1805, 1913, 2019. (a) Show from @eq:dsp-overtone-ratio that $(f_n/(nf_1))^2$ is a straight line in $n^2$, and find its slope. (b) @fig:dsp-exr-partials plots the data in this way. Find $B$ from the slope and compare it with the value $B = 0.00015$ of the authors. (c) The frequencies are rounded to whole hertz. Why do the low partials scatter more about the line than the high partials?
:::

::: figure fig:dsp-exr-partials {fig=m2-10-exr-partials width=0.85}
The data of @exr:dsp-partials-data: $(f_n/(nf_1))^2$ against $n^2$ for the first 20 partials of G2 [@fletcher1962, Table III].
:::

::: exercise exr:dsp-finite-depth-group {level=2 kind=derivation}
Take gravity waves on water of any depth $h$, so that $\omega^2 = gk\tanh(kh)$ from @eq:dsp-water with no surface tension. (a) Show that
$$ v_\mathrm{g} = \frac{v_\mathrm{p}}{2}\left(1 + \frac{2kh}{\sinh(2kh)}\right). $$
(b) Show that this gives $v_\mathrm{g} = v_\mathrm{p}/2$ in deep water and $v_\mathrm{g} = v_\mathrm{p}$ in shallow water. (c) Find $v_\mathrm{g}/v_\mathrm{p}$ at $kh = 1$.
:::

::: exercise exr:dsp-tsunami-shelf {level=2 kind=computation}
A tsunami with a period of 20 minutes starts at the source of @fig:dsp-exr-shelf. It crosses $\qty{3000}{km}$ of ocean $\qty{4000}{m}$ deep, and then a shelf $\qty{200}{km}$ wide and $\qty{100}{m}$ deep, before it reaches the coast. Neglect the slope between them. (a) How long does the tsunami take to reach the coast? (b) Find its wavelength over the ocean and over the shelf. Is it still a wave in shallow water on the shelf? (c) The period stays the same when the wave moves onto the shelf. Explain why, and by what factor the wavelength shrinks.
:::

::: figure fig:dsp-exr-shelf {fig=m2-10-exr-shelf width=0.9}
The path of the tsunami of @exr:dsp-tsunami-shelf, not to scale.
:::

::: exercise exr:dsp-octave-stretch {level=3 kind=estimation}
A tuner starts from an exact C4 and tunes C5, C6 and C7 in turn, each by pure octaves: the fundamental of the upper note meets the second partial of the lower note. Use the rule of Young (@ex:dsp-piano-inharmonicity), $B = 3.47 \times 10^{-4}$ at C4 and twice as large every eight semitones. Estimate by how many cents C7 lies above eight times the frequency of C4.
:::

## Swell and wakes

::: exercise exr:dsp-swell-sixteen {level=1 kind=computation}
A storm makes swell of the period $\qty{16}{s}$ at $\qty{5000}{km}$ from a coast. The path is in deep water. (a) Find the phase velocity, the group velocity and the wavelength of the swell. (b) How long after the storm does the swell reach the coast? Give the answer in hours and in days.
:::

::: exercise exr:dsp-two-buoys {level=2 kind=computation}
@fig:dsp-exr-two-buoys shows the ridge frequency of the swell at two buoys, A and B, for the same storm, with the time in days from 1 March, 00:00 UTC. (a) Find the slope of each line in hertz per day, and the distance from the storm to each buoy. (b) Extend each line to $f = 0$ and find the time of the storm. What does it tell you that the two lines give the same time? (c) The swell of $\qty{20}{s}$ reached buoy A on day 3.625. Use only the distances of (a) and the time of (b) to find when it reached buoy B. Then check your answer on line B.
:::

::: figure fig:dsp-exr-two-buoys {fig=m2-10-exr-two-buoys width=0.85 alt="The frequency of the swell peak against time at two buoys, A and B, for the same storm. At buoy A the frequency climbs on a straight line from 0.040 hertz on day 3.0 to 0.080 hertz on day 5.5. At buoy B it climbs on a less steep line from 0.040 hertz on day 5.5 to 0.080 hertz on day 10.5."}
Computed ridges of the swell at two buoys for one storm, for @exr:dsp-two-buoys. The time $t$ is in days from 1 March, 00:00 UTC. The dots mark the ends of each ridge.
:::

::: exercise exr:dsp-buoy-data {level=2 kind=data}
Use the swell at buoy 46086 of @ex:dsp-swell-buoy. On the fitted line of @fig:dsp-buoy-fit the ridge frequency is $\qty{0.0521}{Hz}$ at 12:00 UTC on 27 November 2024 and $\qty{0.0656}{Hz}$ at 12:00 UTC on 29 November. (a) Find the distance $D$ to the storm from these two values. (b) Find the time of the storm. (c) Read the file `extract/spectra.csv` of the data set `data/M2/ndbc-spectra`. Find the ridge as in @sec:dsp-swell-buoy and fit it from $t = \qty{30}{h}$ to $t = \qty{108}{h}$, with $t = 0$ at 26 November 2024, 00:00 UTC. How much does $D$ change, and what does the change tell you?
:::

::: exercise exr:dsp-wake-photo {level=3 kind=context}
@fig:dsp-exr-wake-photo shows the wake of a small boat on deep water, seen from above, with a scale bar. (a) The crests across the track are $\qty{8.0}{m}$ apart. Find the speed of the boat. (b) A friend measures the full angle of the wake, $39^\circ$, and wants to find the speed of the boat from it. Explain why this cannot work in deep water. (c) The boat is $\qty{5}{m}$ long. It speeds up to $\qty{10}{m/s}$. Find the new distance between the crests across the track, and say what Rabaud and Moisy [@rabaud2013] lead you to expect for the angle of the brightest crests.
:::

::: figure fig:dsp-exr-wake-photo {fig=m2-10-exr-wake-photo width=0.85 alt="A view from above of the waves behind a boat that moves to the right on deep water. Curved crests fill a wedge behind the boat. On the track, the crests across the track are 8.0 metres apart. A scale bar shows 10 metres."}
The wake of the boat of @exr:dsp-wake-photo, seen from above (computed, not a photograph). The bar shows $\qty{10}{m}$.
:::

## The lab

::: exercise exr:dsp-tray-depth {level=1 kind=computation}
The ripple lab of @sec:dsp-ripple-lab uses water $\qty{1.5}{cm}$ deep and takes the water to be deep for the ripples. (a) Find $\tanh(kh)$ for the longest ripple of the simulated readings, $\lambda = \qty{3.09}{cm}$. (b) Find the wavelength at which $\tanh(kh) = 0.95$. (c) Find the frequency of that wave from @eq:dsp-water, with $\tanh(kh) = 0.95$. Below about which frequency must the lab use the full relation?
:::

::: exercise exr:dsp-ripple-strobe {level=2 kind=computation}
A phone films the ripples of the lab at 30 frames per second. (a) The tone is $\qty{30}{Hz}$. Explain why the ripples look still in the video. (b) The tone is $\qty{31}{Hz}$, and the ripples have $\lambda = \qty{0.84}{cm}$. How fast do the crests seem to move in the video, and in which direction? (c) Answer the same question for $\qty{29}{Hz}$, where $\lambda = \qty{0.88}{cm}$.
:::

::: exercise exr:dsp-ripple-soap {level=2 kind=data}
The fit of the simulated readings of @lab:dsp-ripples gave $\gamma_\mathrm{s} = \qty{0.0722}{N/m}$ for clean water. Then one drop of washing-up liquid goes into the dish, and the ripples at $\qty{30}{Hz}$ have $\lambda = \qty{0.66}{cm}$ in place of $\qty{0.85}{cm}$. (a) Use @eq:dsp-lab-line with $g = \const{g}$ to find the new surface tension. (b) Find the wavelength and the speed of the slowest ripples now, and compare them with the result of the lab for clean water. (c) Each wavelength has an error of 2 percent. Show that the tone of $\qty{30}{Hz}$ gives $\gamma_\mathrm{s}$ about twice as precisely as a tone of $\qty{8}{Hz}$ would.
:::
