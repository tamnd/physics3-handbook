---
title: Solutions
---

## Check yourself

::: answer chk:tel-ready
1. $4\pi \times (\qty{2.0}{m})^2 = \qty{50}{m^2}$. The area goes as $r^2$, so it grows 4 times when the radius doubles.
2. $\log_{10} 1000 = 3$, $\log_{10} 0.01 = -2$ and $\log_{10} 2 = 0.301$.
3. $\log_{10}(ab) = \log_{10} a + \log_{10} b$, $\log_{10}(a/b) = \log_{10} a - \log_{10} b$ and $\log_{10}(a^n) = n \log_{10} a$. If $\log_{10} x = 0.4$, then $x = 10^{0.4} = 2.51$.
4. $\lambda = c/\nu = \const[3]{c} / \qty{5.0e14}{Hz} = \qty{6.0e-7}{m} = \qty{600}{nm}$, orange light.
5. $I = \qty{1.0}{W} / (4\pi \times (\qty{2.0}{m})^2) = \qty{0.020}{W/m^2}$.
6. $(1.017/0.983)^2 = 1.07$, so 7 percent more.
:::

::: answer chk:tel-flux-and-luminosity
1. The flux goes as $1/r^2$, so $r = \sqrt{1361/100} \times \qty{1}{au} = \qty{3.69}{au}$.
2. $\qty{1361}{W/m^2} / (10^6)^2 = \qty{1.36e-9}{W/m^2}$.
3. Twice the distance gives a quarter of the flux: $\qty{10}{lx}$.
4. The tube is long next to the distance, so it is not a point source. Close to it, the light spreads over a cylinder of area $2\pi r \ell$ about the tube, of length $\ell$, and the flux falls as $1/r$. Far from the tube, at many times its length, the inverse square holds again.
:::

::: answer chk:tel-magnitudes
1. $10^{0.4 \times 7.5} = 10^3 = 1000$.
2. $-2.5 \log_{10} 50 = -4.25$: the brighter star has the magnitude smaller by 4.25.
3. $B - V = 6.2 - 5.0 = 1.2$, larger than that of Vega, so the star is redder.
4. The zero point is set near Vega, one of the brightest stars. A star brighter than the zero point has a negative magnitude, and the Sun and Sirius are brighter than Vega.
:::

::: answer chk:tel-light-gathering
1. $(70/7)^2 = 100$ times as much light, and by @eq:tel-gain a gain of $5 \log_{10} 10 = 5$ magnitudes.
2. Both show the same faint stars, since they have the same aperture and so collect the same light from a star. The longer one has the longer focal length, and by @eq:tel-image-scale it gives the larger image of the Moon.
3. The rule holds for a point source, whose light all falls in one small image. A nebula makes an image that grows with the focal length and the magnification. Its light spreads over that image, so the brightness per unit area depends on more than the aperture.
:::

::: answer chk:tel-resolution
1. Twice the aperture halves the diffraction limit, @eq:tel-rayleigh. Twice the wavelength doubles it.
2. The diffraction limit at $\qty{550}{nm}$ is $1.22 \times \qty{550e-9}{m}/\qty{4}{m} = \qty{1.68e-7}{rad} = \qty{0.035}{″}$. The seeing of $\qty{0.8}{″}$ is 23 times larger, so the air limits the detail.
3. The finest detail of the pair is set by the baseline, @eq:tel-interferometer, so two telescopes $\qty{100}{m}$ apart resolve like one aperture of $\qty{100}{m}$. The light they collect is only that of their own two apertures, so they show no fainter stars than the two of them together.
:::

::: answer chk:tel-across-spectrum
1. From sea level a telescope can observe the optical window, from about $\qty{300}{nm}$ to $\qty{1}{\mu m}$, and the radio window, from about $\qty{1}{cm}$ to $\qty{20}{m}$, with some narrow bands of the infrared. Gamma rays, X-rays, the ultraviolet below $\qty{300}{nm}$, most of the infrared and the longest radio waves need a telescope above the air.
2. By @eq:tel-air-column the column is in proportion to the pressure, so the fraction is $\qty{54.0}{kPa}$ over $\const{atm}$, 0.533. Almost half of the air, and most of its water vapour, lies below ALMA.
3. The telescope, its dome and the air are at about $\qty{300}{K}$, and by the law of Wien they glow most near $\qty{10}{\mu m}$. In the infrared this glow swamps the faint sources, so the telescope and its camera are cooled. Visible light is 20 times shorter in wavelength, where a body at $\qty{300}{K}$ sends out almost nothing.
:::

## Problems

::: answer exr:tel-mercury
(a) $\qty{1.44e4}{W/m^2}$ at perihelion and $\qty{6.24e3}{W/m^2}$ at aphelion. (b) 2.31. (c) 10.6 times.
:::

::: solution exr:tel-mercury
(a) By @eq:tel-inverse-square the flux is $F_\oplus (\qty{1}{au}/r)^2$. At perihelion $F = \qty{1361}{W/m^2} / 0.307^2 = \qty{1.44e4}{W/m^2}$, and at aphelion $F = \qty{1361}{W/m^2} / 0.467^2 = \qty{6.24e3}{W/m^2}$. (b) The ratio is $(0.467/0.307)^2 = 2.31$. The sunlight on Mercury more than doubles from aphelion to perihelion, while on the Earth it changes by 7 percent. (c) $1/0.307^2 = 10.6$.
:::

::: answer exr:tel-solar-panel
(a) $\qty{144}{W}$. (b) $\qty{3.16}{au}$. (c) $\qty{27.1}{m^2}$.
:::

::: solution exr:tel-solar-panel
(a) The power goes as $1/r^2$, so $\qty{400}{W} / 1.666^2 = \qty{144}{W}$. (b) A tenth of the power needs $\sqrt{10}$ times the distance, $\qty{3.16}{au}$. (c) At $\qty{5.203}{au}$ each square metre gives $\qty{400}{W} / 5.203^2 = \qty{14.8}{W}$, so the craft needs $5.203^2 \times \qty{1.00}{m^2} = \qty{27.1}{m^2}$.
:::

::: answer exr:tel-torch
(a) Yes, it falls as $1/r^2$. (b) $\qty{2.6}{W/m^2}$, 132 times the $\qty{0.0199}{W/m^2}$ of the lamp. (c) See the hint.
:::

::: hint exr:tel-torch
(a) Cut the cap into thin rings about the axis. The ring at the angle $\theta$ from the axis has the radius $r \sin\theta$ and the width $r\,d\theta$, so its area is $2\pi r^2 \sin\theta \, d\theta$. Integrate from 0 to $\alpha$. The same power falls on a cap whose area grows as $r^2$. (b) $1 - \cos\qty{10}{°} = 0.0152$. The ratio to the lamp is $4\pi r^2 / (2\pi r^2 (1 - \cos\alpha)) = 2/(1 - \cos\alpha)$. (c) For $\alpha = \qty{180}{°}$, $1 - \cos\alpha = 2$.
:::

::: solution exr:tel-torch
(a) The ring at the angle $\theta$ from the axis has the area $2\pi r^2 \sin\theta \, d\theta$, and
$$ \int_0^\alpha 2\pi r^2 \sin\theta \, d\theta = 2\pi r^2 (1 - \cos\alpha) . $$
The power $P$ falls evenly on this cap, so $F = P / (2\pi r^2 (1 - \cos\alpha))$. The angle is fixed, so the flux still falls as $1/r^2$; the torch only puts more of its power into each direction of its cone. (b) $F = \qty{1.0}{W} / (2\pi \times (\qty{2.0}{m})^2 \times 0.0152) = \qty{2.6}{W/m^2}$. The lamp gives $\qty{1.0}{W} / (4\pi \times (\qty{2.0}{m})^2) = \qty{0.0199}{W/m^2}$, and the ratio is $2/(1 - \cos\alpha) = 132$. (c) With $\alpha = \qty{180}{°}$ the cap is the whole sphere, of area $2\pi r^2 \times 2 = 4\pi r^2$, and the flux is @eq:tel-inverse-square with $L = P$.
:::

::: answer exr:tel-rigel-betelgeuse
(a) Rigel, 1.42 times. (b) Rigel, 8.02 times. (c) A factor of 3.0.
:::

::: solution exr:tel-rigel-betelgeuse
(a) The magnitudes differ by $0.50 - 0.12 = 0.38$, and by @eq:tel-flux-ratio Rigel gives $10^{0.4 \times 0.38} = 1.42$ times the flux of Betelgeuse in $V$. (b) In $B$ they differ by $2.35 - 0.09 = 2.26$, a factor of $10^{0.4 \times 2.26} = 8.02$. Betelgeuse is red, so it loses more against Rigel in the blue band. (c) $10^{0.4 \times 1.2} = 3.0$.
:::

::: answer exr:tel-occultation
(a) 4.21 for the star covered first, and 2.05 for the other. (b) 7.33. (c) 2.4 arcseconds.
:::

::: solution exr:tel-occultation
(a) The first star gives $1 - 0.880 = 0.120$ of the total light, and the second 0.880. By @eq:tel-zero-point with the total as the reference, the first star has $m_V = 1.91 - 2.5 \log_{10} 0.120 = 4.21$, and the second $m_V = 1.91 - 2.5 \log_{10} 0.880 = 2.05$. The fainter star happens to be covered first. (b) $0.880/0.120 = 7.33$, a difference of 2.16 magnitudes. (c) In 4.4 s the edge of the Moon moves $\qty{0.549}{″} \times 4.4 = \qty{2.4}{″}$. The two stars are this far apart along the motion of the Moon; they may be farther apart across it. The magnitudes are those of Alnitak and its companion in the Bright Star Catalogue [@hoffleit1991], but the Moon never passes in front of Alnitak, and the light curve is a model.
:::

::: answer exr:tel-sun-moon
(a) $3.56 \times 10^5$ times. (b) 2070 times. (c) 597 au.
:::

::: solution exr:tel-sun-moon
(a) The magnitudes differ by $-12.86 - (-26.74) = 13.88$, a factor of $10^{0.4 \times 13.88} = 3.56 \times 10^5$. (b) $-4.57 - (-12.86) = 8.29$ magnitudes, a factor of $10^{0.4 \times 8.29} = 2070$. (c) The flux of the Sun goes as $1/r^2$, so it falls by the factor $3.56 \times 10^5$ at $\sqrt{3.56 \times 10^5} = 597$ times the distance of the Earth, $\qty{597}{au}$, far beyond Neptune.
:::

::: answer exr:tel-many-stars
(a) See the hint. (b) $10^{10}$. (c) 3.5; yes.
:::

::: hint exr:tel-many-stars
(a) The flux of the group is $N$ times the flux of one star; put this into @eq:tel-magnitude-difference. (b) The difference is 25 magnitudes, and $2.5 \log_{10} N = 25$. (c) $\log_{10} 1000 = 3$.
:::

::: solution exr:tel-many-stars
(a) The fluxes add, so the group gives $N F_{X,1}$. By @eq:tel-magnitude-difference, $m_X - m_{X,1} = -2.5 \log_{10}(N F_{X,1} / F_{X,1}) = -2.5 \log_{10} N$. (b) From magnitude 31 to 6 is 25 magnitudes, so $\log_{10} N = 10$ and $N = 10^{10}$. (c) $m_V = 11 - 2.5 \times 3 = 3.5$. The eye sees to about magnitude 6 in a dark sky, so the eye sees the cluster.
:::

::: answer exr:tel-exit-pupil
(a) $\qty{7.1}{mm}$ and $\qty{5.0}{mm}$. (b) 0.49. (c) 4.2 and 5.0 magnitudes.
:::

::: solution exr:tel-exit-pupil
(a) $d = \qty{50}{mm}/7 = \qty{7.1}{mm}$ for the 7 × 50 and $\qty{50}{mm}/10 = \qty{5.0}{mm}$ for the 10 × 50. (b) The beam of $\qty{7.1}{mm}$ is uniform, so the pupil of $\qty{5}{mm}$ takes the fraction $(5/7.14)^2 = 0.49$ of it. The rest of the light misses the eye. (c) For the 7 × 50 only the middle part of the objective, $\qty{50}{mm} \times 5/7.14 = \qty{35}{mm}$ across, sends light into the eye, so the gain is $5 \log_{10}(35/5) = 4.2$ magnitudes. For the 10 × 50 all the light enters, and the gain is $5 \log_{10}(50/5) = 5.0$ magnitudes. For this observer the 10 × 50 shows fainter stars.
:::

::: answer exr:tel-limit-dark-sky
(a) 6.41 magnitudes. (b) 11.4 in the city and 12.9 at the dark site. (c) By a factor of 2.0.
:::

::: solution exr:tel-limit-dark-sky
(a) Without losses @eq:tel-gain gives $5 \log_{10}(150/7) = 6.655$ magnitudes. Losing 20 percent of the light costs $2.5 \log_{10}(1/0.8) = 0.242$ magnitudes by @eq:tel-magnitude-difference, so the gain is 6.41 magnitudes. (b) $5.0 + 6.41 = 11.4$ in the city and $6.5 + 6.41 = 12.9$ at the dark site. This is a model with a fixed limit of the eye, as in @ex:tel-20cm. (c) The dark sky is worth 1.5 magnitudes, and $5 \log_{10} k = 1.5$ gives $k = 10^{0.3} = 2.0$. A telescope of $\qty{30}{cm}$ in the city shows about what one of $\qty{15}{cm}$ shows at the dark site.
:::

::: answer exr:tel-moon-sensor
(a) $\qty{103.1}{″}$ per millimetre and $\qty{0.388}{″}$ per pixel. (b) $\qty{18.09}{mm}$; it does not fit across the short side. (c) The diffraction limit, $\qty{0.692}{″}$, spans 1.8 pixels.
:::

::: solution exr:tel-moon-sensor
(a) By @eq:tel-image-scale, $\theta = s/f$, so $\qty{1}{mm}$ in the focal plane is $\qty{1}{mm}/\qty{2000}{mm} = \qty{5.0e-4}{rad} = \qty{103.1}{″}$. A pixel of $\qty{3.76e-3}{mm}$ covers $\qty{0.388}{″}$. (b) $\qty{31.1}{′} = \qty{9.047e-3}{rad}$, so the image is $\qty{2000}{mm} \times \qty{9.047e-3}{rad} = \qty{18.09}{mm}$ across. It fits along the side of $\qty{23.5}{mm}$, but not across the side of $\qty{15.6}{mm}$: the top and the bottom of the Moon are cut off. (c) By @eq:tel-rayleigh, $1.22 \times \qty{550e-9}{m}/\qty{0.2}{m} = \qty{3.36e-6}{rad} = \qty{0.692}{″}$, which is $0.692/0.388 = 1.8$ pixels. The pixels come close to the two pixels across each finest detail that a sharp record needs, and the seeing of the air is larger still.
:::

::: answer exr:tel-headlights
(a) $\qty{15}{km}$. (b) $\qty{4.8}{km}$. (c) The second one.
:::

::: solution exr:tel-headlights
(a) $\theta_\mathrm{R} = 1.22 \times \qty{550e-9}{m}/\qty{7e-3}{m} = \qty{9.59e-5}{rad}$, so the distance is $\qty{1.4}{m}/\qty{9.59e-5}{rad} = \qty{14.6}{km}$, about $\qty{15}{km}$. (b) One minute of arc is $\qty{2.909e-4}{rad}$, and $\qty{1.4}{m}/\qty{2.909e-4}{rad} = \qty{4.8}{km}$. (c) The eye does not reach the diffraction limit of a wide pupil: the lens of the eye blurs the image, and the cells of the retina are of finite size. So the lights merge into one at a few kilometres, not at fifteen.
:::

::: answer exr:tel-radio-dish
(a) About $\qty{1000}{km}$. (b) $\qty{8.8}{′}$. (c) With interferometers whose baselines are thousands of kilometres.
:::

::: solution exr:tel-radio-dish
(a) Hubble resolves $\qty{2.54e-7}{rad}$. By @eq:tel-rayleigh, $D = 1.22 \times \qty{0.21}{m}/\qty{2.54e-7}{rad} = \qty{1.0e6}{m}$, about $\qty{1000}{km}$. (b) $1.22 \times \qty{0.21}{m}/\qty{100}{m} = \qty{2.56e-3}{rad} = \qty{8.8}{′}$, more than a quarter of the diameter of the full Moon. (c) A dish of $\qty{1000}{km}$ cannot be built, but dishes $\qty{1000}{km}$ apart can be joined. By @eq:tel-interferometer their baseline sets the detail, as for the Event Horizon Telescope.
:::

::: answer exr:tel-seeing-ao
(a) $\qty{0.59}{m}$. (b) $\qty{1.03}{″}$ against $\qty{0.0126}{″}$ at $\qty{500}{nm}$, and $\qty{0.77}{″}$ against $\qty{0.055}{″}$ at $\qty{2.2}{\mu m}$. (c) 10 000 and about 290.
:::

::: solution exr:tel-seeing-ao
(a) $r_0 = \qty{0.10}{m} \times (2.2/0.5)^{6/5} = \qty{0.10}{m} \times 5.92 = \qty{0.59}{m}$. (b) At $\qty{500}{nm}$, $\lambda/r_0 = \qty{5.0e-6}{rad} = \qty{1.03}{″}$, and the diffraction limit is $1.22 \times \qty{500e-9}{m}/\qty{10}{m} = \qty{0.0126}{″}$, 82 times smaller. At $\qty{2.2}{\mu m}$, $\lambda/r_0 = \qty{3.72e-6}{rad} = \qty{0.77}{″}$, and the diffraction limit is $\qty{0.055}{″}$, 14 times smaller. (c) $(D/r_0)^2 = (10/0.10)^2 = 10\,000$ patches at $\qty{500}{nm}$ and $(10/0.592)^2 \approx 290$ at $\qty{2.2}{\mu m}$. In the infrared the mirror needs 35 times fewer actuators, and the gap between the seeing and the diffraction limit is smaller, so a partial correction gains more. The patches also change more slowly, since they are larger.
:::

::: answer exr:tel-airy-grid
(a) 317 points. (c) With the step $D/20$, the first zero is at $u = 1.197$ and the first ring has 0.023 of the peak at $u = 1.63$. With $D/40$, 1.213 and 0.019. Finer grids approach 1.220 and 0.0175. (d) The square of 21 by 21 points gives its first zero at $u = 0.952$.
:::

::: hint exr:tel-airy-grid
In the direction chosen only the coordinate $y$ of each point matters, and the sum is real by symmetry: $\sum \cos(2\pi y u/D)$. For the zero, step $u$ by 0.001 near 1.2 and look for the smallest value. A grid of step $D/20$ has 21 points across the square, and each point stands for a cell of width $D/20$. So the square acts as one of width $21D/20$, and its first zero is at $u = 20/21$. The disk has the same edge effect.
:::

::: answer exr:tel-balloon
(a) $\qty{29.3}{kg/m^2}$. (b) 0.355 at $\qty{30}{keV}$ and 0.637 at $\qty{100}{keV}$. (c) 0.126. (d) $10^{-159}$, none.
:::

::: solution exr:tel-balloon
(a) By @eq:tel-air-column, $\Sigma = p/g = \qty{287}{Pa}/\const{g} = \qty{29.3}{kg/m^2}$, 0.28 percent of the column at sea level. (b) At $\qty{30}{keV}$, $\kappa = \qty{0.03538}{m^2/kg}$ and $\kappa\Sigma = 1.035$, so by @eq:tel-attenuation the fraction left is $e^{-1.035} = 0.355$. At $\qty{100}{keV}$, $\kappa\Sigma = 0.01541 \times 29.27 = 0.451$ and $e^{-0.451} = 0.637$. (c) The column on the slant path is twice as large, so the fraction is $e^{-2.071} = 0.355^2 = 0.126$. A source low in the sky loses most of its photons even at the balloon. (d) At sea level $\Sigma = \qty{10329}{kg/m^2}$, $\kappa\Sigma = 365.4$, and $e^{-365.4} = 10^{-158.7}$. Not one photon arrives.
:::

::: answer exr:tel-which-band
(a) $\qty{5.87e-6}{eV}$, from the ground. (b) $\qty{10.20}{eV}$, from space. (c) $\qty{1.46e-3}{eV}$, from a high dry site such as that of ALMA, or from space. (d) $\lambda = \qty{0.194}{nm}$, from space.
:::

::: solution exr:tel-which-band
The product $hc$ is $\qty{1239.8}{eV}$ times $\qty{1}{nm}$. (a) $E = \qty{1239.8}{eV} \times \qty{1e-9}{m}/\qty{0.21106}{m} = \qty{5.87e-6}{eV}$. The wavelength lies in the radio window, and dishes on the ground such as FAST observe it. (b) $E = \qty{1239.8}{eV}/121.567 = \qty{10.20}{eV}$. Ozone, oxygen and nitrogen stop all light below $\qty{300}{nm}$, so the line needs a telescope in space such as Hubble, which reaches down to $\qty{115}{nm}$. (c) $E = \qty{1239.8}{eV}/850000 = \qty{1.46e-3}{eV}$. The wavelength lies in the partly clear window of the millimetre waves, where water vapour absorbs much of the light. ALMA observes it from $\qty{5000}{m}$ in a dry desert, and Herschel observed it from space. (d) $\lambda = \qty{1.2398}{nm} \times (\qty{1}{keV}/\qty{6.4}{keV}) = \qty{0.194}{nm}$. By @fig:tel-xray-depth half of these photons are gone between $\qty{68}{km}$ and $\qty{74}{km}$, far above any balloon. The line needs a telescope in space such as Chandra.
:::

## Lab: how dark is your sky?

::: answer exr:tel-lab-dusk
(a) About 10.2 minutes. (b) Between $\qty{6.7}{°}$ and $\qty{7.7}{°}$. (c) $\qty{2.5}{°}$ in Ho Chi Minh City and $\qty{2.4}{°}$ in Hanoi. (d) 2.4.
:::

::: solution exr:tel-lab-dusk
(a) From 453 lx to 5 lx the light falls by $\log_{10}(453/5) = 1.96$ factors of 10 in 20 minutes, so one factor of 10 takes $20/1.96 = 10.2$ minutes. The line fitted to the six readings from 3 to 500 lx gives 10.1 minutes. (b) The phone reads 1 lx at 24 minutes and 0 at 28 minutes, so it reaches its floor between them. The Sun is then between $\qty{0.83}{°} + \qty{14.7}{°} \times 24/60 = \qty{6.7}{°}$ and $\qty{0.83}{°} + \qty{14.7}{°} \times 28/60 = \qty{7.7}{°}$ below the horizon. (c) In Ho Chi Minh City $\qty{14.7}{°} \times 10.2/60 = \qty{2.5}{°}$, and in Hanoi $\qty{13.0}{°} \times 11.0/60 = \qty{2.4}{°}$. In both cities the light falls a factor of 10 for each $\qty{2.4}{°}$ to $\qty{2.5}{°}$ that the Sun goes down: the light follows the altitude of the Sun. The dusk of Ho Chi Minh City in March is faster because the Sun goes down more steeply there. (d) $\log_{10}(0.5/0.002) = \log_{10} 250 = 2.4$.
:::

::: answer exr:tel-lab-dipper
(a) $\delta$ UMi: $X = 2.55$ and 0.43 magnitude; $\eta$ UMi: $X = 1.87$ and 0.24 magnitude. (b) From 4.79 to 5.19. (c) From 4.36 to 4.95. (d) By 0.52 magnitude, a ratio of 1.6.
:::

::: solution exr:tel-lab-dipper
(a) By @eq:tel-airmass, with $\cos z = \sin\qty{23.1}{°}$ for $\delta$ UMi, $X = 1/\sin\qty{23.1}{°} = 2.549$ and the dimming is $0.28 \times 1.549 = 0.434$ magnitude. For $\eta$ UMi, $X = 1/\sin\qty{32.4}{°} = 1.866$ and the dimming is $0.28 \times 0.866 = 0.243$ magnitude. (b) The reader sees $\delta$ UMi at 4.36 through 2.55 airmasses, so at the zenith the eye reaches at least $4.36 + 0.434 = 4.79$. The reader misses $\eta$ UMi, so the limit at the zenith is brighter than $4.95 + 0.243 = 5.19$. (c) From 4.36 to 4.95, too bright by 0.43 at the lower end and by 0.24 at the upper end. (d) $X = 1/\sin\qty{20.4}{°} = 2.869$, and $0.28 \times 1.869 = 0.52$ magnitude. By @eq:tel-magnitude-difference this is a ratio of fluxes $10^{0.4 \times 0.52} = 1.6$.
:::

::: answer exr:tel-lab-count
(a) 4.5 and 6.0. (b) 4.0 times. (c) About 10.3. (d) The table stops at 6.5.
:::

::: solution exr:tel-lab-count
(a) A count of 10 is the row of 4.5, and a count of 44 the row of 6.0. (b) The difference is 1.5 magnitudes, so by @eq:tel-magnitude-difference the ratio of the fluxes is $10^{0.4 \times 1.5} = 10^{0.6} = 3.98$, about 4.0. (c) By @eq:tel-gain the binoculars gain $5\log_{10}(50/7) = 4.27$ magnitudes, so the friend reaches $6.0 + 4.27 = 10.3$. This is the model of @eq:tel-gain for a star against a dark sky; the sky of the friend and the eye set the true limit. (d) The table counts the stars of the Bright Star Catalogue, which ends near magnitude 6.5. With binoculars the friend needs a catalogue of fainter stars and a smaller field.
:::
