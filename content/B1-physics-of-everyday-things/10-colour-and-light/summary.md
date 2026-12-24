---
title: Summary
---

*Light and colour.*

- Light is a wave, and its colour follows its wavelength. The eye sees from about $\qty{380}{nm}$ to $\qty{750}{nm}$, and $f = c/\lambda$ (@eq:col-frequency) runs from $\qty{7.9e14}{Hz}$ to $\qty{4.0e14}{Hz}$, less than one octave.
- Above the air, sunlight peaks near $\qty{451}{nm}$ and carries $\qty{1348}{W/m^2}$: 46 percent visible, 48 percent infrared and 6 percent ultraviolet. About $\qty{1000}{W/m^2}$ reaches the ground on a clear day.
- The eye has three kinds of cone, S, M and L, with peaks at $\qty{445}{nm}$, $\qty{545}{nm}$ and $\qty{570}{nm}$. Each colour we see is a set of three responses.
- Two different spectra that give the same three responses look the same. Such a pair is a metamer: a green and a red line can match a pure yellow line.

*Blue sky and red sunset.*

- A molecule of air, far smaller than a wave of light, scatters a power that grows as $1/\lambda^4$ (@eq:col-rayleigh). Air scatters blue at $\qty{450}{nm}$ 5.86 times as strongly as red at $\qty{700}{nm}$.
- The sky is sunlight scattered sideways, so it is blue. It is not violet, since the Sun sends less violet and the eye is far less sensitive to it.
- A beam that crosses the air keeps the fraction $e^{-\tau m}$ (@eq:col-extinction). The optical depth of clean air is $\tau = 0.1\,(\qty{550}{nm}/\lambda)^4$ (@eq:col-tau).
- The air mass $m$ is about $1/\cos z$ for a high Sun. On a round Earth it stays finite and reaches about 40 on the horizon (@eq:col-air-mass). There the red light gets through 1600 times better than the blue, so the setting Sun is red.
- Light scattered at $\qty{90}{°}$ from the Sun is polarised. The model gives a degree of 1, and the real sky reaches about 0.66.
- Cloud drops, about $\qty{10}{µm}$ across, scatter all colours about equally, so clouds are white or grey.

*Light bends in water.*

- Light moves more slowly in water, by the factor $n = 1.333$. At a surface it bends by the law of refraction, $n_1\sin\theta_1 = n_2\sin\theta_2$ (@eq:rfr-snell). A ray in air at $\qty{50}{°}$ goes on in water at $\qty{35.1}{°}$.
- Seen from above, water looks shallower by the factor $1/n$, three quarters. The same bending brings a hidden coin in a mug back into view.
- The index of water falls from 1.3436 at $\qty{400}{nm}$ to 1.3305 at $\qty{700}{nm}$. This dispersion makes violet bend more than red. A glass prism spreads the colours over about $\qty{1.5}{°}$.
- Light that tries to leave water at more than the critical angle, $\sin\theta_\mathrm{c} = 1/n$ (@eq:col-critical), is reflected back in full. For water $\theta_\mathrm{c} = \qty{48.6}{°}$, so a swimmer sees the whole sky in a cone of $\qty{97.2}{°}$.

## Quantities

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| frequency of light | $f$ | $c/\lambda$ | $\mathrm{Hz}$ |
| ratio of the powers scattered by a molecule | $P_\mathrm{s}(\lambda_1)/P_\mathrm{s}(\lambda_2)$ | $(\lambda_2/\lambda_1)^4$ | $1$ |
| power that crosses the air | $P$ | $P_0\,e^{-\tau m}$ | $\mathrm{W}$ |
| optical depth of clean air | $\tau$ | $0.1\,(\qty{550}{nm}/\lambda)^4$ | $1$ |
| air mass of a shell of air | $m$ | $\sqrt{(R\cos z/H)^2 + 2R/H + 1} - R\cos z/H$ | $1$ |
| degree of polarisation of light scattered once | $P$ | $\sin^2\gamma/(1 + \cos^2\gamma)$ | $1$ |
| critical angle into air | $\theta_\mathrm{c}$ | $\arcsin(1/n)$ | $^\circ$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lambda$ | the wavelength of light | @sec:col-light-and-colour |
| $f$ | the frequency of light | @sec:col-light-and-colour |
| $c$ | the speed of light in empty space | @sec:col-light-and-colour |
| $a$, $b$ | the powers of the green and the red line of a metamer | @sec:col-light-and-colour |
| $P_\mathrm{s}$ | the power scattered by a molecule | @sec:col-scattering |
| $P_0$ | the power of a beam before it crosses the air | @sec:col-scattering |
| $P$ | the power of a beam after it crosses the air, or the degree of polarisation | @sec:col-scattering |
| $\tau$ | the optical depth of the air straight up | @sec:col-scattering |
| $m$ | the air mass, the path through the air as a multiple of the path straight up | @sec:col-scattering |
| $z$ | the angle of the Sun from the point overhead | @sec:col-scattering |
| $H$ | the height of a shell of air of even density | @sec:col-scattering |
| $R$ | the radius of the Earth | @sec:col-scattering |
| $\gamma$ | the angle from the Sun | @sec:col-scattering |
| $n$ | the refractive index | @sec:col-refraction |
| $\theta_1$, $\theta_2$ | the angles of a ray from the normal on the two sides of a surface | @sec:col-refraction |
| $\theta_\mathrm{c}$ | the critical angle | @sec:col-refraction |
| $\delta_\mathrm{m}$ | the least angle by which a prism turns a ray | @sec:col-refraction |
| $A$ | the angle at the top of a prism | @sec:col-refraction |
