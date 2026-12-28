---
title: Summary
---

- A mesh of lines \qty{0.10}{mm} apart stands in red light of \qty{650}{nm}. In the focal plane of a lens of \qty{200}{mm} it gives a square grid of dots \qty{1.3}{mm} apart. A slot that passes only the middle row removes the horizontal lines from the image.
- Right behind a thin mask the field is the incoming wave times the transmission $t(x', y')$. A slit has $t = 1$ or 0, a slide has values between, and a clear sheet with bumps has $|t| = 1$ with a varying phase.
- The far field of any mask is $E = C\,T(f_x, f_y)$, where $T = \iint t\,e^{i2\pi(f_x x' + f_y y')}\,\mathrm{d}x'\,\mathrm{d}y'$ is the Fourier transform of the transmission. The irradiance is proportional to $|T|^2$.
- The variables are the spatial frequencies $f_x = \sin\theta_x/\lambda$ and $f_y = \sin\theta_y/\lambda$. On a wall at the distance $L$, $f_x = X/(\lambda L)$.
- A mask whose transmission is a cosine of period $d$ sends out three plane waves, straight ahead and at $\sin\theta = \pm\lambda/d$. Each side dot has a quarter of the irradiance of the middle one.
- The transform takes a mask apart into tilted plane waves, one for each spatial frequency. Coarse detail sends its light near the axis, and fine detail far out.
- A grating of bars, open and dark in equal widths, gives the orders 0, $\pm 1$, $\pm 3$ and so on. They have 1, 0.405 and 0.045 of the middle irradiance. A grating of 100 lines per millimetre in red light sends its first dots out at $3.73^\circ$.
- A slit of width $a$ has $T = a\sin(\pi a f_x)/(\pi a f_x)$, with its first zero at $f_x = 1/a$. A round hole of diameter $D$ gives the Airy pattern, with its first dark ring at $f_r = 1.22/D$. At the centre, $T$ is the area of the opening.
- A mask moved sideways by $x_0$ has its transform multiplied by $e^{i2\pi f_x x_0}$, so the irradiance stays the same. A mask $s$ times wider gives a pattern $s$ times narrower. A real mask gives a pattern that looks the same after a half turn.
- A thin lens multiplies the field by $t_\mathrm{L} = e^{ik\rho^2/(2f)}$. Its glass makes the path shorter at the edge by $\rho^2/(2f)$, which makes up for the longer path from the edge to the focus.
- With a mask against the lens, the focal plane holds $E = C\,e^{-ikX^2/(2f)}\,T(X/\lambda f)$. The irradiance there is the far pattern, with $f$ in place of $L$. The curved phase disappears when the mask stands in the front focal plane.
- The spatial frequency $f_x$ arrives at $X = \lambda f f_x$. Behind a lens of \qty{200}{mm}, a grating of 100 lines per millimetre puts its first dots \qty{13.0}{mm} out in red light. In green light of \qty{532}{nm} they lie \qty{10.6}{mm} out.
- The dots in the focal plane stay put when the grating moves sideways or along the axis. Each dot is one spatial frequency of the whole grating, not an image of a slit.
- A mask made of copies of one opening is the convolution of the opening with a row of spikes. By the convolution theorem its transform is the product $T_1H$.
- Two slits give $I = I_0\cos^2(\pi d f_x)[\sin(\pi a f_x)/(\pi a f_x)]^2$. The fringes lie at $f_x = m/d$ under the envelope of one slit, and an order that falls on a zero of the envelope is missing.
- $N$ slits give $|H| = |\sin(N\pi d f_x)/\sin(\pi d f_x)|$. The orders stay at $f_x = m/d$ with $N^2$ times the irradiance of one slit. Their first zeros lie $1/(Nd)$ away, and $N - 2$ weak tops lie in each gap.
- A finite beam multiplies the grating, so each dot becomes a copy of the transform of the beam. A Gaussian beam of radius $w$ gives a spot of radius $X_w = \lambda f/(\pi w)$, which is \qty{83}{\micro m} for $w = \qty{0.5}{mm}$ and $f = \qty{200}{mm}$ in red light.
- A mesh is one square hole convolved with a square grid of spikes. Its pattern is a grid of dots at $f_x = m/d$ and $f_y = n/d$, under the pattern of one hole. The middle row carries spatial frequencies along $x'$ only, so it builds an image of vertical lines.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lambda$ | the wavelength of the light | @sec:fop-transform |
| $t$ | the transmission of a mask | @sec:fop-transform |
| $x'$ | the place across a mask, to the side | @sec:fop-transform |
| $y'$ | the place across a mask, upwards | @sec:fop-transform |
| $\theta_x$ | the angle of a far point to the side | @sec:fop-transform |
| $\theta_y$ | the angle of a far point upwards | @sec:fop-transform |
| $k$ | the wavenumber, $2\pi/\lambda$ | @sec:fop-transform |
| $E$ | the field far away, or in the focal plane of a lens | @sec:fop-transform |
| $C$ | a constant factor of the far field | @sec:fop-transform |
| $f_x$ | the spatial frequency to the side, $\sin\theta_x/\lambda$ | @sec:fop-transform |
| $f_y$ | the spatial frequency upwards, $\sin\theta_y/\lambda$ | @sec:fop-transform |
| $T$ | the Fourier transform of the transmission of a mask | @sec:fop-transform |
| $L$ | the distance from the mask to a wall | @sec:fop-transform |
| $X$ | the distance from the axis to the side, on a wall or in a focal plane | @sec:fop-transform |
| $Y$ | the distance from the axis upwards, on a wall | @sec:fop-transform |
| $d$ | the period of a grating, or the distance between the centres of two slits | @sec:fop-transform |
| $\theta$ | the angle of a plane wave, or of a far point, from the axis | @sec:fop-transform |
| $a$ | the width of a slit, or the side of a square hole | @sec:fop-transform |
| $a_x$ | the width of a rectangular hole | @sec:fop-transform |
| $a_y$ | the height of a rectangular hole | @sec:fop-transform |
| $D$ | the diameter of a round hole | @sec:fop-transform |
| $f_r$ | the spatial frequency from the centre of the pattern, $\sqrt{f_x^2 + f_y^2}$ | @sec:fop-transform |
| $J_1$ | the Bessel function of order one | @sec:fop-transform |
| $x_0$ | the distance by which a mask moves sideways | @sec:fop-transform |
| $s$ | the factor by which a mask is made wider | @sec:fop-transform |
| $b$ | the half-width of a mask | @sec:fop-lens |
| $f$ | the focal length of a lens | @sec:fop-lens |
| $\rho$ | the distance from the axis of a lens | @sec:fop-lens |
| $\Delta$ | the thickness of a lens at the distance $\rho$ from its axis | @sec:fop-lens |
| $\Delta_0$ | the thickness of a lens on its axis | @sec:fop-lens |
| $n$ | the index of the glass of a lens, or the order of a dot of a mesh upwards | @sec:fop-lens |
| $R$ | the radius of a curved face of a lens | @sec:fop-lens |
| $R_1$ | the radius of the first face of a lens | @sec:fop-lens |
| $R_2$ | the radius of the second face of a lens | @sec:fop-lens |
| $\ell$ | an extra optical path | @sec:fop-lens |
| $t_\mathrm{L}$ | the transmission of a thin lens | @sec:fop-lens |
| $r$ | the distance from a point of the mask to a point of the focal plane | @sec:fop-lens |
| $t_1$ | the transmission of one opening of a mask of copies | @sec:fop-convolution |
| $h$ | a row of narrow spikes, one at the place of each copy | @sec:fop-convolution |
| $T_1$ | the transform of one opening | @sec:fop-convolution |
| $H$ | the transform of the row of spikes | @sec:fop-convolution |
| $I$ | the irradiance of the pattern | @sec:fop-convolution |
| $I_0$ | the irradiance at the centre of the pattern | @sec:fop-convolution |
| $m$ | the order of a dot or of a fringe | @sec:fop-convolution |
| $N$ | the number of slits of a grating | @sec:fop-convolution |
| $g$ | the profile of a beam across its width | @sec:fop-convolution |
| $w$ | the radius of a Gaussian beam, where its irradiance falls to $1/e^2$ | @sec:fop-convolution |
| $G$ | the transform of the profile of a Gaussian beam | @sec:fop-convolution |
| $X_w$ | the radius of the spot of a Gaussian beam in the focal plane | @sec:fop-convolution |
