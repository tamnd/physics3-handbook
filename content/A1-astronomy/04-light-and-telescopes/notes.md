---
title: Notes
---

## History

The six classes of brightness come from the star catalogue in Books 7 and 8 of the *Almagest* of Ptolemy, about 150 CE. Toomer has translated it with notes [@ptolemy1998]. Whether Ptolemy took his magnitudes from the lost catalogue of Hipparchus, or judged the stars himself, is still argued.

Norman Pogson fixed the modern ratio in 1856, in a short paper on the magnitudes of minor planets [@pogson1856]. He chose 2.512 for one magnitude, so that five magnitudes make 100, and the scale of @eq:tel-magnitude-difference has kept his ratio ever since. Bessell gave the standard curves of the bands $U$, $B$, $V$, $R$ and $I$ in 1990 [@bessell1990].

The telescope came from the Netherlands around 1608, and within two years Galileo had turned one to the sky [@fraknoi2022, Section 6.1]. Newton built the first working reflector in 1668. The largest refractor in use, at Yerkes Observatory, has a lens of $\qty{1}{m}$ [@fraknoi2022, Section 6.1], so every larger telescope is a reflector.

The eye was the only detector until photography, and it is better than it looks. In 1942 Hecht, Shlaer and Pirenne tested the eye with dim flashes. A flash is seen when only 5 to 14 quanta of light are absorbed in the retina [@hecht1942]. The CCD records most of the photons that reach it, and it adds them up for hours. Together with the larger mirrors, this is why the faintest galaxies are found on long exposures.

Airy found the pattern of a round opening in 1835 [@airy1835]. In 1879 Rayleigh turned it into a rule for the resolving power of telescopes and spectroscopes [@rayleigh1879]. Babcock proposed adaptive optics in 1953 [@babcock1953]. Fried gave the size $r_0$ that measures the seeing in 1966 [@fried1966].

For most of its history astronomy worked inside the optical window. The other bands opened when aircraft, balloons, rockets and satellites could carry telescopes above most of the air. Hubble was launched in April 1990, Chandra in July 1999 and Fermi in 2008 [@fraknoi2022, Section 6.5]. Between the ground and space, SOFIA carried an infrared telescope in an aircraft above most of the water vapour [@fraknoi2022, Section 6.5]. The attenuation coefficients of @fig:tel-xray-depth come from the tables of NIST [@hubbell2004].

## Uses today

The flux of the Sun at 1 au is measured above the air by radiometers on satellites. The TIM radiometer on SORCE gave $\qty{1360.8}{W/m^2}$ at the solar minimum of 2008, lower than the older value of $\qty{1365.4}{W/m^2}$ [@kopp2011]. The IAU fixed the nominal luminosity of the Sun of @sec:tel-flux-and-luminosity in 2015 [@prsa2016].

The Gaia spacecraft measured the band $G$ of @fig:tel-passbands, and the bands $G_\mathrm{BP}$ and $G_\mathrm{RP}$, for more than a billion stars [@riello2021]. The SVO Filter Profile Service keeps the curves and the zero points of thousands of filters in one place [@svo2026]. The longest exposures of the JWST reach galaxies near magnitude 31 on the AB scale [@robertson2024]. The ELT of the opening is built to collect tens of millions of times as much light as the eye [@eso2026m1].

The largest mirrors today are made of segments: 36 at Keck [@fraknoi2022, Section 6.2], 18 on JWST [@stsci2026jwst] and 798 on the ELT [@eso2026]. Adaptive optics now runs on the large telescopes of the ground. At Keck it corrects the light up to 1000 times a second, with a laser guide star where no bright star is near [@keck2026]. The ELT has its deformable mirror built into the telescope [@eso2026].

In 2019 the Event Horizon Telescope, a radio interferometer as wide as the Earth, showed the ring around the black hole of M87 [@eht2019]. Many objects are studied in several bands at once, because each band shows a different part of them. The hot gas between the galaxies of a cluster shines in X-rays, and the stars shine in visible light. The cold dust shines in the infrared, and the gas of hydrogen in radio waves. The law of @eq:tel-attenuation also sets how thick a wall must be around an X-ray machine in a hospital.

Globe at Night collects the reports of people who match the sky to a star chart. Kyba and his colleagues found that the reports follow the brightness of the sky from artificial light, though one report scatters by 1.2 magnitudes [@kyba2013]. Their later study of 51351 reports from 2011 to 2022 found that people see fewer stars each year. It is as if the sky brightened by 7 to 10 percent a year [@kyba2023]. The reports of each year are free under CC BY 4.0 [@globeatnight2025].

Schlyter collects the units of light, from the lux of a phone to the magnitude of a star. His page also gives the table of the light of the dusk that the lab uses [@schlyter2023]. The paper on phyphox describes how the app reads the sensors of a phone [@staacks2018].

## Other books

- The free OpenStax text explains the spectrum, the flux, the luminosity and the magnitudes with many examples. Its appendices list the brightest stars [@fraknoi2022, Chapter 5 and Section 17.1].
- Chapter 6 of the same text treats the telescopes and the detectors of each band. It runs from the windows of the air to the observatories in space, at the level of this chapter [@fraknoi2022, Chapter 6].
- Carroll and Ostlie derive the magnitudes, the flux and the colour indices at the level of a second course. They also treat the filters and the zero points [@carroll2007, Chapter 3].
- Green wrote his correction for the air for observers of comets, who compare a comet with stars at other altitudes. He gives the parts of $k$ and the airmass [@green1992].

## Talk about it

- The magnitude scale runs backwards and uses a factor of 2.512. If you could start again, would you keep it? What would you lose by giving all brightness in watts per square metre?
- A phone reads lux, not watts per square metre. When is a ratio of two readings in lux a ratio of fluxes, and when is it not?
- The Sun is about 58 magnitudes brighter than the faintest JWST galaxies. Name other quantities in physics that span such a range. How are they shown?
- Two stars of the same magnitude in $V$ can differ by a magnitude in $B$. What does this say about the word "brightness"?
- Binoculars are sold by their magnification and their aperture, as 10 × 50. Which of the two numbers matters more for faint stars, and which for the Moon?
- A phone camera has an aperture of a few millimetres, smaller than the pupil, yet it can record stars that the eye cannot see. How?
- Should the next large telescope go to space, above the seeing, or stay on the ground with adaptive optics and a larger mirror? What does each choice give up?
- The Event Horizon Telescope resolves 21 microarcseconds. Could it see a person on the Moon? What would limit it?
- Radio telescopes need quiet bands, free of the signals of phones and satellites. Who should decide how the radio spectrum is shared?
- A town near you puts new white lamps along its roads. How would you find out with the count of the lab whether the sky got brighter? How many nights would you need, if one count scatters by half a magnitude?

## Where it goes

The flux and the luminosity of this chapter come back in Chapter 6. There the distance turns an apparent magnitude into an absolute one. They come back again in Chapter 7, which explains the luminosity of the Sun. The colour index of @sec:tel-magnitudes becomes the temperature axis of the Hertzsprung-Russell diagram in Chapter 8.

Chapter 5 reads the lines in the spectra of stars and gas, such as the lines of hydrogen in @exr:tel-which-band. Chapter 9 names the X-ray binaries among the evidence for black holes. Chapter 10 maps the Milky Way with the 21 cm line of hydrogen, and looks through its dust in the infrared.
