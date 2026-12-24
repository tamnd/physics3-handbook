---
title: Notes
---

## History

::: note {for=history}
**Newton and the prism.** In 1666 Isaac Newton let a thin beam of sunlight through a hole in a shutter and onto a glass prism. On the far wall the round spot became a long band of colours, red at one end and violet at the other [@newton1704]. He then passed one colour of the band through a second prism. It bent again but stayed one colour. So the prism did not make the colours: it sorted colours that were in the white light already, as @sec:col-refraction describes.

**Young and three kinds of sensor.** In 1802 Thomas Young argued that the retina cannot hold a separate sensor for every colour. He proposed only three kinds, each tuned to one main colour, and every colour we see would be a mix of their three signals [@young1802]. The three cones of @sec:col-light-and-colour were measured more than 150 years later. Their curves in @fig:col-cones are those of the CIE of 2006 [@cie2006].

**Rayleigh and the blue sky.** In 1871 John William Strutt, later Lord Rayleigh, worked out how a particle much smaller than the wavelength scatters light [@rayleigh1871]. The scattered power came out as one over the fourth power of the wavelength, and the light scattered at a right angle came out polarised. He first thought of fine dust in the air. Later work showed that the molecules of the air themselves do the scattering, as in @sec:col-scattering.

**The drop of Theodoric and Descartes.** Alexander of Aphrodisias noticed the dark sky between the two bows around the year 200. Around 1304 Theodoric of Freiberg followed light through a round flask of water [@boyer1959]. He saw that each drop sends back one colour by refraction, reflection and refraction again. In 1637 René Descartes worked out the paths of many rays through a drop by hand. He found that they bunch near $\qty{42}{°}$, as @fig:col-deviation shows, and near $\qty{51}{°}$ for the second bow. Newton later added the colours, from the index of each.

**Young and the extra bands.** The faint bands inside a bright bow puzzled Descartes and Newton. In 1803 Thomas Young explained them as two rays that leave a drop in the same direction and add or cancel. It was one of his proofs that light is a wave [@nussenzveig1977].
:::

## Sources and further reading

- **A first text.** Chapter 25 of OpenStax College Physics treats the law of refraction and total internal reflection. It also treats the dispersion of white light by prisms and rainbows [@urone2022]. Its Chapter 26 treats the eye and colour vision. Both are free.
- **Optics.** Hecht's *Optics* is the standard first course on the subject [@hecht2017]. It treats scattering, dispersion and polarisation with more mathematics than this chapter.
- **The colour of sunlight.** The data set `solar-g173` holds the standard spectra of sunlight above the air and at the ground [@astm2003]. Plot the two and look for the gaps cut by oxygen and water vapour.
- **The cones.** The CIE gives the cone curves of @fig:col-cones as a free table [@cie2006]. The data set `cone-fundamentals` is that table, and you can test your own metamers with it.
- **The air.** Bodhaine and his co-workers give the optical depth of clean air at each wavelength [@bodhaine1999]. Kasten and Young give the air mass of a real atmosphere at each height of the Sun [@kasten1989].
- **The index of water.** Daimon and Masumura measured the refractive index of water from the ultraviolet to the infrared [@daimon2007]. The database refractiveindex.info collects such data for water, glass and many other materials [@polyanskiy2024].
- **The rainbow.** Boyer tells the history of the rainbow, from the myths to the wave theory [@boyer1959]. Nussenzveig explains in a short article why rays are not enough near the edges of the bow [@nussenzveig1977].
- **The chart of colours.** Stockman and Rider give the cone curves as formulas [@stockman2023]. They also give the matrix that turns them into the chart of @fig:col-gamut. Their paper is free to read.

## Model limits

- **The fourth power.** @eq:col-rayleigh holds for scatterers much smaller than the wavelength. Haze, smoke and fine dust have grains near the wavelength in size, and they scatter all colours more evenly. That is why a hazy sky is pale and whitish.
- **Clean, dry air.** The optical depth of 0.1 at $\qty{550}{nm}$ counts only the molecules. Real air adds haze, and near the horizon it can double or triple the loss.
- **The shell of air.** @eq:col-air-mass treats the air as a shell of one density, $\qty{8}{km}$ thick. Real air thins gradually with height and bends the light from a low Sun. So the air mass on the horizon is about 38, not 39.9.
- **One scattering.** The chapter counts light scattered once. On the way to the eye, some light is scattered twice or more. That adds a little white to the blue of the sky, most near the horizon.
- **Ozone.** At sunset the light crosses a long path through the ozone high up, which takes out some orange and yellow. It helps keep the sky overhead blue after sunset, which scattering by itself does not explain in full.
- **Three numbers.** The metamer of @fig:col-metamer matches the three cones of an average eye. About one man in twelve has cones that differ, and for him the two lights may not match.
- **A smooth surface.** @eq:rfr-snell and @eq:col-critical hold for a flat, smooth surface. Ripples on a pool break the image into moving pieces.
- **One temperature.** The index of water falls a little as the water warms, by about 0.0001 for each $\qty{1}{°C}$ near room temperature. The chapter takes water at $\qty{20}{°C}$.
- **Round drops.** The theory of @sec:col-rainbow takes each drop as a sphere. Drops larger than about $\qty{2}{mm}$ flatten as they fall, and their bows are weaker at the top. The tiny drops of fog spread each colour so widely that the bow turns almost white.
- **Rays, not waves.** Rays explain the angle and the order of the colours. They predict a sharp edge, which waves blur, and they miss the extra bands inside the bow.
- **The chart of colours.** The chart of @fig:col-gamut uses the cones of an average eye with a field of $\qty{2}{°}$. A real screen is measured and set up with the same average eye.

## Uses today

- **Screens and cameras.** A phone screen makes every colour from three kinds of light, red, green and blue. It works because the eye has only three kinds of cone, as metamers show.
- **Matching paint.** A shop that mixes paint measures the spectrum of a sample and finds a mix that gives the same three cone responses. Two such paints can still look different under another lamp, because their spectra differ.
- **Sunglasses.** Polarising sunglasses block light that swings sideways. They darken the glare from water and roads, and the blue sky $\qty{90}{°}$ from the Sun.
- **Optical fibres.** A glass fibre carries light for many kilometres by total internal reflection. Most of the data of the internet travel this way.
- **Solar power.** Engineers rate solar panels with the standard spectrum at the ground, the global curve of `solar-g173`. Its total is close to $\qty{1000}{W/m^2}$.
- **Printing.** An office printer makes its colours from cyan, magenta and yellow ink, with black added for dark tones. Each ink takes away part of the light reflected by the paper.
- **Plants from space.** Satellites compare the dark red and the bright near infrared that leaves the ground. Where the infrared is much brighter, plants grow.
- **Measuring the index.** A refractometer measures the critical angle at a thin layer of liquid. From it, the tool finds the sugar in fruit juice or the salt in sea water.

## Talk about it

- A friend says the sky is blue because it reflects the sea. What would you ask to test the idea?
- Why is the sky on the Moon black even at noon?
- Why does smoke from a cigarette look blue against a dark wall, while the smoke that a person breathes out looks white?
- A swimmer under water looks up and sees the whole sky in a round window. What can the swimmer see outside the window?
- Two shirts look the same colour in the shop and different in daylight. How can that happen?
- Why does a diamond sparkle more than a piece of glass of the same shape?
- Your friend stands next to you and points at the same rainbow. Do you see the light of the same drops?
- A photo of a rainbow on a screen shows no pure spectral colours at all. Why does it still look like a rainbow?

## Where it goes

Sunlight holds all the wavelengths of the visible band, and the eye sorts them with only three kinds of cone. Small molecules scatter short waves most, so the sky is blue and the low Sun is red. At the surface of water light bends, each colour a little differently. A round drop turns the light it reflects once by at least $\qty{137.9}{°}$, and the rays bunch near that least turning. That gives the bow at $\qty{42}{°}$ from the antisolar point, with the second bow and the dark band beyond it. Screens add three lights, paints take light away, and both work because the eye counts only three numbers. Volume E3 treats the optics of lenses and the eye, and Volume F10 the waves that blur the edge of the bow. Chapter 11 turns to the air itself and the weather.
