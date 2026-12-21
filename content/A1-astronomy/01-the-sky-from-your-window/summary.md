---
title: Summary
---

- The celestial sphere. The sky is a model sphere of huge radius centred on you, which turns once a sidereal day about the axis through the celestial poles (@sec:sky-celestial-sphere). The zenith is straight up; the meridian runs from the north point of the horizon through the zenith to the south point; the celestial equator is the great circle halfway between the poles.
- The pole and the latitude. The altitude of the celestial pole is your latitude, $h_\mathrm{pole} = \phi$ (@der:sky-pole-altitude). A star of declination $\delta$ never sets if $\delta > \qty{90}{°} - \phi$ and never rises if $\delta < \phi - \qty{90}{°}$ (@der:sky-circumpolar). In Hanoi the stars north of $\qty{68.97}{°}$ never set.
- Coordinates. The horizon frame gives the altitude $h$ and the azimuth $A$; the equator frame gives the declination $\delta$ and the right ascension $\alpha$, or the hour angle $H = \theta_\mathrm{L} - \alpha$ (@sec:sky-coordinates). One rotation by $\qty{90}{°} - \phi$ about the east axis turns one frame into the other (@der:sky-rotation): $\sin h = \sin\phi\sin\delta + \cos\phi\cos\delta\cos H$.
- The meridian and the horizon. A star with $\delta < \phi$ crosses the meridian south of the zenith, at $h = \qty{90}{°} - \phi + \delta$ (@der:sky-meridian-altitude). It rises at the hour angle $-H_0$ with $\cos H_0 = -\tan\phi\tan\delta$, and is up for $2H_0$ of the turn of the sky.
- Two days. The sidereal day, one turn relative to the stars, is $\qty{86164.09}{s}$. The solar day is $\qty{235.9}{s}$ longer, because the Earth moves along its orbit: $1/T_\mathrm{syn} = 1/T_\mathrm{sid} - 1/T_\mathrm{yr}$ (@der:sky-two-days). The local sidereal time is the right ascension on the meridian, $\theta_\mathrm{L} = \theta_\mathrm{G} + \Lambda$.
- The equation of time. The real Sun runs up to 14.2 min behind and 16.4 min ahead of the mean Sun, because the orbit is an ellipse and the axis is tilted (@sec:sky-time).
- The Sun through the year. The Sun moves east along the ecliptic, tilted by $\varepsilon = \qty{23.44}{°}$ to the celestial equator. Its declination is $\sin\delta_\odot = \sin\varepsilon\sin\lambda_\odot$ (@der:sky-sun-declination): zero at the equinoxes and $\pm\varepsilon$ at the solstices.
- The seasons. The tilt changes the height of the noon Sun and the length of the day. In Hanoi, at the same distance from the Sun, the noon Sun gives 1.40 times as much power per square metre in June as in December, and the whole day 1.7 times. The distance to the Sun changes the sunlight by only 7 percent, and it is least in the northern winter (@sec:sky-sun-year).
- The precession. The axis of the Earth turns on a cone of half angle $\varepsilon$ once in about 25 800 years, at $\qty{50.288}{″}$ a year, because the Sun and the Moon pull on its equatorial bulge (@sec:sky-moving-axis). The pole was near Thuban about 2800 BCE, comes nearest to Polaris about 2100 and will be near Vega about 14 000. A catalogue gives its coordinates for an epoch, as J2000.
- The lab. The altitude of Polaris, less $p\cos H$ with $p = \qty{0.62}{°}$ in 2027, and less the refraction, is your latitude (@lab:sky-pole-latitude). In the south the long bar of Crux points to the pole.
- Misconceptions. The seasons do not come from the distance. Polaris is not bright. The noon Sun is overhead only in the tropics. The stars lie at widely different distances. A day is not one turn of the Earth. The pole star changes (@sec:sky-misconceptions).

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| altitude of the pole | $h_\mathrm{pole}$ | $\phi$ | $\mathrm{°}$ |
| hour angle | $H$ | $\theta_\mathrm{L} - \alpha$ | $\mathrm{h}$ or $\mathrm{°}$ |
| altitude | $h$ | $\sin h = \sin\phi\sin\delta + \cos\phi\cos\delta\cos H$ | $\mathrm{°}$ |
| altitude on the meridian, $\delta < \phi$ | $h$ | $\qty{90}{°} - \phi + \delta$ | $\mathrm{°}$ |
| hour angle of rising | $H_0$ | $\cos H_0 = -\tan\phi\tan\delta$ | $\mathrm{°}$ |
| sidereal day | $T_\mathrm{sid}$ | $T_\mathrm{syn}T_\mathrm{yr}/(T_\mathrm{yr} + T_\mathrm{syn})$ | $\mathrm{s}$ |
| local sidereal time | $\theta_\mathrm{L}$ | $\theta_\mathrm{G} + \Lambda$ | $\mathrm{h}$ |
| declination of the Sun | $\delta_\odot$ | $\sin\delta_\odot = \sin\varepsilon\sin\lambda_\odot$ | $\mathrm{°}$ |
| period of the precession | $T$ | $\qty{1296000}{″}/(\qty{50.288}{″/yr})$ | $\mathrm{yr}$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $h_\mathrm{pole}$ | the altitude of the celestial pole | @sec:sky-celestial-sphere |
| $h$ | the altitude of a point on the sky | @sec:sky-coordinates |
| $H$ | the hour angle | @sec:sky-coordinates |
| $H_0$ | the hour angle of rising and setting | @sec:sky-coordinates |
| $T_\mathrm{sid}$ | the length of the sidereal day | @sec:sky-time |
| $\theta_\mathrm{L}$ | the local sidereal time | @sec:sky-time |
| $\delta_\odot$ | the declination of the Sun | @sec:sky-sun-year |
