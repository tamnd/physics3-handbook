---
title: Summary
---

- In the ray model, light goes from a source in straight lines. A small source makes sharp shadows, and a wide source makes an umbra with a penumbra round it. The Sun's disc fills the angle $9.30 \times 10^{-3}$ rad, so a sunlit edge \qty{1}{m} above a floor has a penumbra about \qty{9}{mm} wide.
- A pinhole camera makes an image upside down, with $h'/h = d'/d$. Each point of the hole makes its own image, so a hole of any shape gives a round image of the Sun, $d' \times 9.30 \times 10^{-3}$ wide, when the image is much wider than the hole.
- A smaller hole makes a sharper image only down to a limit. The blur $b = a + 2.44\,\lambda d'/a$ is least for $a^* = \sqrt{2.44\,\lambda d'}$: for green light and $d' = \qty{1.0}{m}$, a hole of \qty{1.16}{mm} with a blur of \qty{2.32}{mm}. Below this size the light spreads, and the ray model fails.
- Light needs the time $d/c$ to go the distance $d$. Rømer found from the eclipses of Io in 1676 that the light time across the orbit of the Earth is about \qty{1000}{s}; the right value is \qty{998}{s}. Each eclipse of Io comes up to \qty{14}{s} later than the one before while the Earth moves away from Jupiter.
- Fizeau's toothed wheel gives the first dark at $f_1 = c/(4NL)$, \qty{12.06}{s^{-1}} for 720 teeth and \qty{8633}{m}. Foucault's turning mirror turns the returning light by $4\omega L/c$, about a milliradian for a path of \qty{20}{m}, and fits in a room.
- Since 1983, $c = 299\,792\,458$ m/s exactly, and the metre follows from it. Time-of-flight ranging finds a distance $d = c\,\Delta t/2$ from the round-trip time of a pulse: \qty{2.56}{s} to the Moon and back, and \qty{6.7}{ns} for each metre of distance in a phone sensor.
- In the wave model, light is a wave with a short wavelength. Fresnel's theory, Arago's bright spot and Foucault's slower light in water decided for the waves in the 19th century. Behind a straight edge, a quarter of the open beam reaches the edge of the geometric shadow, and bright fringes lie outside it, the first one \qty{0.98}{mm} out for \qty{650}{nm} at \qty{2.0}{m}.
- An opening of width $a$ spreads light by the angle $\lambda/a$. The rays are enough when $a^2 \gg \lambda L$: a door, a pupil and a wide slit in everyday light, but not a hair or a slit of \qty{0.05}{mm}.
- The visible band reaches from about \qty{380}{nm} to about \qty{750}{nm}, or from about \qty{790}{THz} to about \qty{400}{THz}, with $c = \lambda\nu$. Red light of \qty{650}{nm} has the frequency \qty{461}{THz} and the period \qty{2.17}{fs}.

- Light is an electromagnetic wave of the fields $\mathbf{E}$ and $\mathbf{B}$, with $B_0 = E_0/c$. Its irradiance, the mean power on each square metre, is $I = \tfrac{1}{2}c\varepsilon_0E_0^2$. Sunlight above the air, \qty{1361}{W/m^2}, has $E_0 = \qty{1.01}{kV/m}$, and a pointer of \qty{1}{mW} in a beam of \qty{1}{mm} has \qty{979}{V/m}.
- A detector of light is a square-law detector: it follows the mean of $E^2$ over many periods, so it measures the irradiance and loses the phase. The eye focuses a parallel beam to a spot of some tens of micrometres, which is why a pointer is more dangerous than its irradiance suggests.
- Light gives its energy in photons of $h\nu$, \qty{1.91}{eV} for \qty{650}{nm}. A pointer of \qty{1}{mW} sends $3.3 \times 10^{15}$ photons each second. In weak light the photons arrive one by one, and their dots build up the fringes of the wave.
- In matter light moves at $v = c/n$, with the refractive index $n$: 1.0003 for air, 1.333 for water and 1.52 for glass. The frequency stays the same at a boundary, and the wavelength falls to $\lambda/n$.
- The optical path $L_\mathrm{opt} = \sum n_i d_i$ gives the time $L_\mathrm{opt}/c$ and the number of waves $L_\mathrm{opt}/\lambda$ on a path. A fibre delays a signal by \qty{4.9}{\micro s} for each kilometre.
- For non-polar materials $n \approx \sqrt{\kappa}$. Polar liquids such as water break the rule, because their molecules follow a slow field but not the field of light.
- Photometry weights the power by $V(\lambda)$, with $K_\mathrm{cd} = \qty{683}{lm/W}$ at \qty{540}{THz}. The lumen measures the luminous flux, the lux the illuminance and the candela the luminous intensity. A watt of red light of \qty{650}{nm} gives \qty{73}{lm}, and a watt of green light of \qty{532}{nm} gives \qty{604}{lm}.
- A small source gives $E_\mathrm{v} = I_\mathrm{v}\cos\theta/r^2$. The simulated torch lab finds $I_\mathrm{v} = \qty{27.8}{cd} \pm \qty{0.4}{cd}$ and an effective source point of $\qty{8}{mm} \pm \qty{3}{mm}$ inside the torch, and a sensor that falls below the cosine law at large angles.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\alpha_\odot$ | the angle of the Sun's disc, seen from the Earth | @sec:lit-rays |
| $h$, $h'$ | the height of an object and of its image | @sec:lit-rays |
| $d$, $d'$ | the distance of the object from the hole and of the screen from the hole | @sec:lit-rays |
| $a$ | the width of a hole or a slit | @sec:lit-rays |
| $b$ | the blur of a pinhole image | @sec:lit-rays |
| $\lambda$ | the wavelength of light in vacuum | @sec:lit-rays |
| $c$ | the speed of light in vacuum | @sec:lit-speed |
| $\Delta t$ | a light time or a round-trip time | @sec:lit-speed |
| $N$ | the number of teeth of Fizeau's wheel | @sec:lit-speed |
| $f$, $f_1$ | the rate of the wheel, and its rate at the first dark | @sec:lit-speed |
| $L$ | the distance to the far mirror; the distance to a screen | @sec:lit-speed |
| $\omega$ | the angular speed of the turning mirror | @sec:lit-speed |
| $\theta$ | the angle by which the mirror turns; an angle of spread | @sec:lit-speed |
| $\nu$ | the frequency of light | @sec:lit-waves |
| $\mathbf{E}$, $\mathbf{B}$, $E_0$, $B_0$ | the fields of the wave and their amplitudes | @sec:lit-em-wave |
| $I$ | the irradiance | @sec:lit-em-wave |
| $P$, $A$ | the power of a beam and the area that it falls on | @sec:lit-em-wave |
| $h$ | the Planck constant | @sec:lit-em-wave |
| $n$ | the refractive index | @sec:lit-matter |
| $v$ | the speed of light in a material | @sec:lit-matter |
| $\lambda_n$ | the wavelength in a material | @sec:lit-matter |
| $L_\mathrm{opt}$ | the optical path length | @sec:lit-matter |
| $\kappa$ | the dielectric constant | @sec:lit-matter |
| $V(\lambda)$ | the luminous efficiency function of the eye | @sec:lit-measuring |
| $K$, $K_\mathrm{cd}$ | the luminous efficacy, and its fixed value at \qty{540}{THz} | @sec:lit-measuring |
| $\Phi_\mathrm{v}$ | the luminous flux | @sec:lit-measuring |
| $E_\mathrm{v}$ | the illuminance | @sec:lit-measuring |
| $I_\mathrm{v}$ | the luminous intensity | @sec:lit-measuring |
| $r$, $r_0$ | the distance from a lamp, and the distance of its effective source point | @sec:lit-torch-lab |
| $E_\mathrm{b}$ | the background illuminance | @sec:lit-torch-lab |
