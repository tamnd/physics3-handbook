---
title: Notes
---

## History

The idea of a group velocity grew in the nineteenth century from the waves on water. George Stokes set the sum of two waves of close wave numbers as a problem for students at Cambridge in 1876. In his book *The Theory of Sound* of 1877, Lord Rayleigh gave the speed of the group as $\mathrm{d}\omega/\mathrm{d}k$, and Osborne Reynolds showed in the same year that the energy of deep-water waves moves at half the speed of the crests.

William Thomson, later Lord Kelvin, worked on both ends of the water relation. In 1871 he found the least speed of waves on water, about $\qty{23}{cm/s}$, and proposed the name ripples for the short waves that surface tension drives. In 1887 he explained the wake of a ship with the construction of @fig:dsp-kelvin-construction [@kelvin1887].

Piano makers knew for a long time that a thick short string sounds out of tune with itself. Robert Young measured the partials of the plain strings of six pianos in 1952 and gave the inharmonicity over the keyboard [@young1952]. Harvey Fletcher and his colleagues measured up to 49 partials of single notes in 1962 [@fletcher1962]. They also made synthetic tones, and found that the sharp partials are part of the warm sound of a real piano.

In 1963 Walter Munk and his colleagues recorded swell at San Clemente Island with a set of pressure sensors on the sea floor [@munk1963]. From the slopes of the ridges in their spectra, as in @sec:dsp-swell-buoy, they found the storms that had made the swell, some of them in the Indian Ocean. A few years later the same group followed single trains of swell from New Zealand to Alaska, across the whole Pacific.

## Uses today

- Wave forecasts for ships, ports and surfers solve the transport of wave energy over the oceans. Each band of frequency and direction moves at its own group velocity $gT/(4\pi)$ in deep water, as in @sec:dsp-swell-sorting. The buoys of the National Data Buoy Center, such as station 46086 of @sec:dsp-swell-buoy, check the forecasts every half hour [@ndbc2026].
- Tsunami warning centres use the shallow-water speed $\sqrt{gh}$ of @eq:dsp-shallow with maps of the depth of the ocean to compute when a tsunami reaches each coast. A wave from an earthquake near Chile needs about a day to cross the Pacific to Japan.
- Electronic tuners for pianos measure the partials of each string and compute its inharmonicity $B$. They then compute the stretched octaves of @sec:dsp-stretch for that piano, not for an ideal string.
- Naval architects shape the hulls of ships so that the waves of the Kelvin wake are small at the cruising speed, because the energy in the wake is energy that the engines must supply.
- Seismologists measure the speeds of the surface waves of earthquakes at many periods. The waves of long period reach deeper into the Earth, so the dispersion of the surface waves gives the speed of sound in the crust and the mantle at each depth.

## Where it goes

Chapter 11 takes waves from a line to a plane and to space, and Chapter 12 adds waves from two or more sources. Both use waves without dispersion, so that the shapes in them do not spread. Volume M5 (Fluid Mechanics) derives the dispersion relation of water waves that @sec:dsp-water states, from the flow of the water under the waves. Volume M7 (Continuum Mechanics and Elasticity) derives the bending force of @eq:dsp-bending-force for beams and plates. Volume E3 (Optics) meets dispersion as the change of the refractive index of glass with the colour of light: it makes a prism split white light, and it spreads short pulses of light in optical fibres, just as @eq:dsp-packet-width spreads a packet of swell. Volume Q1 (Modern Physics) writes a moving electron as a wave packet with the dispersion relation $\omega = \hbar k^2/(2m)$. Its peak moves at the group velocity, which is the speed of the electron, and the packet spreads as in @sec:dsp-packet-width.

## Other books

- French treats dispersion, the phase velocity and the group velocity in his chapter on progressive waves, with waves on water as the main example [@french1971waves].
- Georgi builds waves from normal modes, and his chapters on travelling waves and signals treat dispersion and wave packets. The book is free online from the author [@georgi1993].
- Fletcher and Rossing treat the stiff string with hinged and with clamped ends, and the sound of the piano [@fletcher1998].
- Lighthill derives the dispersion relation of water waves of any depth and treats ship waves, for the reader who has met the equations of fluids [@lighthill2001].

## Talk about it

1. A friend says that a signal can never travel faster than its crests. On a stiff string the group velocity is larger than the phase velocity. Who is right, and what does "the speed of a signal" mean here?
2. On deep water the crests move twice as fast as the energy. Where does a crest come from, and where does it go? Watch a group of waves from a pier or in a video, and test your answer.
3. A piano tuned to exact octaves, with every frequency ratio exactly 2, sounds worse than one with stretched octaves. Is the exact tuning "correct"? What does it mean for a tuning to be correct?
4. The buoy of @sec:dsp-swell-buoy gave the distance to a storm from five days of measurements, with no weather map. Which assumptions of the model could make the distance wrong, and how would you test each one?
