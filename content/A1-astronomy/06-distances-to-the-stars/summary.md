---
title: Summary
---

- Parallax. Seen from the two ends of a baseline $b$, a near object changes its direction by its parallax, $b/d$ in radians for a small angle (@eq:dst-small-angle). The parallax $\varpi$ of a star is the angle that $b = \qty{1}{au}$ covers, seen from the star. Then $\tan\varpi = b/d$ (@eq:dst-tan), and $d = \qty{1}{au}/\varpi$ (@eq:dst-au).
- A year on the sky. Over a year a near star moves on an ellipse whose long axis is $2\varpi$ and whose axes have the ratio $\sin\beta$, for the ecliptic latitude $\beta$ (@fig:dst-parallax-ellipse).
- The long search. Ptolemy measured the places of stars to about $\qty{1}{°}$ and Tycho to $\qty{1}{′}$, far too coarse for a parallax below $\qty{1}{″}$. Bradley found the aberration of light instead, $\kappa = v/c = \qty{20.49}{″}$, the same for every star (@eq:dst-aberration). Bessel gave $\varpi = \qty{0.3136}{″}$ for 61 Cygni in 1838; Gaia DR3 gives $\qty{0.286}{″}$ (@fig:dst-bessel).
- The parsec. A star at one parsec has the parallax $\qty{1}{″}$, and $\qty{1}{pc} = 648000/\pi$ au $= \qty{206264.8}{au}$ exactly (@eq:dst-parsec). With $d$ in parsecs and $\varpi$ in arcseconds, $d = 1/\varpi$ (@eq:dst-parallax). One parsec is $\qty{3.0857e16}{m}$, or 3.2616 light-years.
- The neighbourhood. Proxima Centauri has $\varpi = 768.07$ mas, so it is $\qty{1.3020}{pc}$ or 4.247 light-years away (@ex:dst-proxima). Within 10 pc lie 540 known objects in 339 systems, and the stars there are about 2 pc apart (@fig:dst-census).
- Gaia. Gaia DR3 gives the parallaxes of 1.47 billion sources, with the uncertainty $\sigma_\varpi$ near 0.02 mas from $G = 9$ to 14 (@fig:dst-gaia-precision). The quasars show a zero point $Z$ of about $-17$ µas. For a small relative error the distance has the relative error of the parallax. For a larger one $1/\varpi$ is too large on average, by the factor $1 + f^2$ for the relative error $f$ (@fig:dst-inverse-bias).
- The Hyades. The mean parallax of 514 members in Gaia DR3 is $21.210 \pm 0.108$ mas, so the cluster is $\qty{47.15}{pc} \pm \qty{0.24}{pc}$ away. Its stars spread in depth by $\qty{5.4}{pc}$ on each side (@lab:dst-hyades).
- Stars move. A star crosses the sky by its proper motion $\mu$ each year, and its tangential velocity is $v_\mathrm{t} = 4.74\,\mu d$, in km/s for $\mu$ in arcseconds per year and $d$ in parsecs (@eq:dst-tangential). With the radial velocity $v_\mathrm{r}$ from the Doppler shift, the space velocity is $v = \sqrt{v_\mathrm{r}^2 + v_\mathrm{t}^2}$ (@eq:dst-space-velocity). Barnard's star has $\mu = \qty{10.39}{″}$ a year and $v = \qty{142.6}{km/s}$.
- Moving together. The proper motions of the Hyades point to a convergent point $\qty{30.5}{°}$ from the cluster, which gives its speed, $\qty{45.7}{km/s}$. The Sun moves at $\qty{18.0}{km/s}$ relative to the local standard of rest (@sec:dst-motions).
- Absolute magnitude. The absolute magnitude $M_X$ is the apparent magnitude $m_X$ that a star would have at $\qty{10}{pc}$. With no dust on the way, the distance modulus is $m_X - M_X = 5 \log_{10}(d/\qty{10}{pc})$ (@eq:dst-distance-modulus), and $M_X = m_X + 5 + 5 \log_{10}\varpi$ for $\varpi$ in arcseconds. Sirius A has $M_V = 1.43 \pm 0.01$ and the Sun $M_{V,\odot} = 4.81$.
- Luminosity. In one band, $L_X/L_{X,\odot} = 10^{-0.4(M_X - M_{X,\odot})}$ (@eq:dst-absolute-luminosity). Procyon A sends out 7.4 times as much light in $V$ as the Sun (@ex:dst-procyon). Most stars near the Sun are faint M dwarfs, and most of the brightest stars of the sky are rare giants far away (@fig:dst-absolute-apparent).
- The lab. A phone at the two ends of a baseline $b$ sees a tower shift by $\Delta n$ pixels against a far hill, so $d_0 = b/(\theta_\mathrm{px}\,\Delta n)$ (@eq:dst-lab-pixels). A known object gives the scale $\theta_\mathrm{px}$ (@eq:dst-lab-scale), and the hill adds $1/d_\mathrm{H}$ to $1/d_0$ (@eq:dst-lab-hill). The simulated record gives $\qty{356}{m} \pm \qty{8}{m}$, against $\qty{352}{m}$ on the map. The errors of the scale and the baseline enter every pair, so they count once (@lab:dst-phone-parallax).
- Misconceptions. The stars do not sit on one dome. A light-year is a distance, not a time. No eye can see the parallax of a star. A larger error of a parallax does not mean a farther star. The brightest stars are not the nearest, and the stars of a constellation are not close together in space (@sec:dst-misconceptions).

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| distance from a parallax in radians | $d$ | $\qty{1}{au}/\varpi$ | $\mathrm{m}$ |
| constant of aberration | $\kappa$ | $v/c$ | $\mathrm{rad}$ |
| distance from a parallax in arcseconds | $d$ | $1/\varpi$ | $\mathrm{pc}$ |
| tangential velocity | $v_\mathrm{t}$ | $4.74\,\mu d$ | $\mathrm{km/s}$ |
| space velocity | $v$ | $\sqrt{v_\mathrm{r}^2 + v_\mathrm{t}^2}$ | $\mathrm{km/s}$ |
| distance modulus | $m_X - M_X$ | $5 \log_{10}(d/\qty{10}{pc})$ | 1 |
| absolute magnitude from the parallax | $M_X$ | $m_X + 5 + 5 \log_{10}\varpi$ | 1 |
| luminosity in a band against the Sun | $L_X/L_{X,\odot}$ | $10^{-0.4(M_X - M_{X,\odot})}$ | 1 |
| distance of a tower from its shift | $d_0$ | $b/(\theta_\mathrm{px}\,\Delta n)$ | $\mathrm{m}$ |
| angular scale of a camera | $\theta_\mathrm{px}$ | $\ell/(d_\mathrm{c}\,n_\mathrm{c})$ | $\mathrm{rad}$ |
| distance with the hill | $d$ | $1/(1/d_0 + 1/d_\mathrm{H})$ | $\mathrm{m}$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $b$ | the baseline of a parallax: 1 au for a star, or the distance between the eyes | @sec:dst-parallax |
| $d$ | the distance to a star, from the Sun; in an example, the distance to a thumb | @sec:dst-parallax |
| $\varpi$ | the parallax of a star | @sec:dst-parallax |
| $\beta$ | the ecliptic latitude of a star | @sec:dst-parallax |
| $\kappa$ | the constant of aberration, v over c | @sec:dst-parallax |
| $G$ | the magnitude in the band $G$ of Gaia | @sec:dst-gaia |
| $\sigma_\varpi$ | the uncertainty of a parallax | @sec:dst-gaia |
| $Z$ | the zero point of a parallax of Gaia | @sec:dst-gaia |
| $f$ | the relative error of a parallax | @sec:dst-gaia |
| $s$ | the standard deviation of a set of parallaxes | @sec:dst-gaia |
| $\mu$ | the proper motion of a star | @sec:dst-motions |
| $v_\mathrm{t}$ | the tangential velocity of a star, across the line of sight | @sec:dst-motions |
| $v_\mathrm{r}$ | the radial velocity of a star, along the line of sight | @sec:dst-motions |
| $v$ | the space velocity of a star relative to the Sun | @sec:dst-motions |
| $\theta$ | the angle between the velocity of a star and the line of sight | @sec:dst-motions |
| $M_X$ | the absolute magnitude in the band $X$ | @sec:dst-luminosity |
| $M_{X,\odot}$ | the absolute magnitude of the Sun in the band $X$ | @sec:dst-luminosity |
| $M_{V,\odot}$ | the absolute magnitude of the Sun in the band $V$ | @sec:dst-luminosity |
| $L_X$ | the luminosity in the band $X$ | @sec:dst-luminosity |
| $L_{X,\odot}$ | the luminosity of the Sun in the band $X$ | @sec:dst-luminosity |
| $\Delta n$ | the shift in pixels of a near object against a far one between two photos | @sec:dst-parallax-lab |
| $\theta_\mathrm{px}$ | the angular scale of a camera, the angle of one pixel near the middle of a photo | @sec:dst-parallax-lab |
| $\ell$ | the length of an object of known size, for the scale of a camera | @sec:dst-parallax-lab |
| $d_\mathrm{c}$ | the distance of an object of known size, for the scale of a camera | @sec:dst-parallax-lab |
| $n_\mathrm{c}$ | the pixels that an object of known size spans in a photo | @sec:dst-parallax-lab |
| $d_0$ | the distance of a tower from its shift against a hill, without the correction for the hill | @sec:dst-parallax-lab |
| $d_\mathrm{H}$ | the distance of a far hill behind a tower | @sec:dst-parallax-lab |
