---
title: Notes
---

## History

Surveyors found distances with triangles long before astronomers did. They measure a baseline and the angles to a far point from its two ends, and the farther the point, the longer the baseline they need [@fraknoi2022, Section 19.2]. The lab does the same with a camera, and reads the angle from pixels.

## Uses today

Two cameras a known baseline apart find depth the same way. The shift of a point between the two images gives its distance, as the baseline times the focal length in pixels over the shift [@szeliski2022]. The calibration of a camera today follows Zhang: photos of a flat pattern of known size from a few directions give the focal length in pixels and the distortion of the lens [@zhang2000]. The known object of the lab is the simplest case of it.

## Other books

- The free OpenStax text treats triangulation and the parallax of the stars together, at the level of this chapter [@fraknoi2022, Section 19.2].
- Taylor shows how two quantities with a common error combine, with the covariance that the scale of the lab brings in [@taylor1997, Chapter 9].
- The GUM gives the rule for input quantities that are correlated, as the scale and the baseline of one phone are for all its pairs [@jcgm2008gum, Section 5.2].

## Talk about it

- The scale of the phone enters every reading, so a wrong scale makes every distance wrong by the same factor. Which questions can you still answer with a phone that you never calibrated?
- Your result and the map differ by 5 percent, more than both uncertainties. Which one do you trust, and how would you find out?
- A longer baseline gives a larger shift. What stops you from taking a baseline of $\qty{100}{m}$ for a tower $\qty{500}{m}$ away?
- A surveyor, an astronomer and a car with two cameras all measure distance with triangles. What sets the longest baseline for each?

## Where it goes

With the orbit of the Earth as the baseline, the same triangle gives the parallaxes of the stars, @sec:dst-parallax, and the catalogue of Gaia, @sec:dst-gaia. Chapter 8 works with the data of Gaia and cuts on the error of the parallax. Chapter 11 starts the ladder of distances from parallaxes, which fix the zero point of the Cepheids.
