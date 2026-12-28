---
title: Summary
---

- Sources and their copies. A primary source is a document made at the time by a person who took part; a secondary source is a later account built from primary ones. The two are roles: for the work of Hipparchus, Ptolemy is a secondary source. The oldest Greek manuscripts of the Almagest are of the ninth century, about 700 years after Ptolemy, and an Arabic translation was made about 827 [@peters1915, pp. 9 and 13]. Copying changed numbers in ways that follow the script. Alpha and delta were confused in 44 longitudes and 36 latitudes. Gerard of Cremona read the Arabic sign for 60 as 300, so Vega's latitude of 62° became 302° (@ex:rdp-gerard). A critical edition compares the manuscripts, chooses a reading for each place and records the others. Cite the edition and its page, and mark your own translations.
- Reading an old table. A row of the catalogue gives a sign, degrees and minutes of ecliptic longitude, a latitude and a magnitude. The longitude is $30°(n - 1) + d + m/60$ (@eq:rdp-longitude), so Regulus at Leo 2°30′ is at $\qty{122.5}{°}$. A star catalogue holds positions for one date, its epoch. Ptolemy's is the beginning of the reign of Antoninus, and his rule moves the longitudes by one degree in a hundred years [@ptolemy1816, p. 30]. His chain from the Sun at $\qty{333.05}{°}$, through the Moon, to Regulus is redone in @ex:rdp-regulus. His rate, $2\tfrac{2}{3}°$ in 265 years or $\qty{36.2}{″}$ a year (@eq:rdp-ptolemy-rate), is 0.73 of the true mean rate of $\qty{49.85}{″}$ a year over those years. Hipparchus had written "not less than" a hundredth of a degree a year [@ptolemy1816, p. 13].
- Dating a table by its numbers. Dating by precession reads the year of a table from the shift $D = \lambda_{2000} - \lambda_\mathrm{P}$ (@eq:rdp-shift-d) and $t = 2000 - D/\bar p$ (@eq:rdp-years). Fifteen stars within $\qty{15}{°}$ of the ecliptic give $\bar D = \qty{27.075}{°}$ with a standard error of $\qty{0.046}{°}$, so the longitudes are right for AD $54 ± 3$, not for AD 137.5 (@ex:rdp-dating). The scatter of $0.179°$ is almost four times the $0.048°$ of rounding to $10'$. A common error of all the stars does not show in the scatter and does not shrink with more stars. The mean error at the epoch is $\qty{-1.164}{°}$ (@eq:rdp-mean-error). The catalogue of Hipparchus moved by $2°40'$ predicts $-1.00°$. Ptolemy's solar tables use the year of Hipparchus, $\qty{365.24667}{d}$ (@eq:rdp-year), which is $\qty{0.00436}{d}$ longer than the true year. So his Sun slips back by $\qty{15.5}{″}$ a year and is $1.10°$ behind at AD 137.5, as Laplace argued. The same slip makes his precession about $\qty{34}{″}$ a year instead of $\qty{50}{″}$ (@ex:rdp-year). On 23 February 139 his Sun was $0.72°$ behind, and refraction at sunset put his Moon $0.36°$ further west. The size of the common error no longer needs the catalogue of Hipparchus, but it cannot show who observed the stars.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lambda$ | the ecliptic longitude | @sec:rdp-old-table |
| $\beta$ | the ecliptic latitude | @sec:rdp-old-table |
| $p$ | the rate of precession in longitude; $\bar p$ its mean over a span of years | @sec:rdp-old-table |
| $t$ | a year of the common era; $t_\mathrm{e}$ the epoch of a catalogue | @sec:rdp-old-table |
| $D$ | the shift from Ptolemy's longitude to the longitude for J2000 | @sec:rdp-dating |
| $\Delta\lambda$ | the error of a longitude, the value of the catalogue minus the true value | @sec:rdp-dating |
