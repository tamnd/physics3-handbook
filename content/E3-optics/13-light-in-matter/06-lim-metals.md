---
title: Metals and plasmas
---

A metal shines. A polished plate of silver or aluminium reflects most of the visible light that falls on it, and even a film a few tens of nanometres thick is a good mirror. Why do metals reflect so well, and is there light that goes through a metal?

## Free electrons

In a metal some electrons are not bound to any atom. E1 treated them as a gas of free charges, the model of Drude (@der:cur-drude). For light this means that the spring of @mod:lim-lorentz is gone, so $\omega_0 = 0$. The damping rate is $\gamma = 1/\tau$, where $\tau$ is the mean time between collisions. For copper $\tau = \qty{2.5e-14}{s}$ (@est:cur-drude-time), so $\gamma = \qty{4e13}{s^{-1}}$. Visible light has $\omega \approx \qty{3.4e15}{rad/s}$, almost a hundred times larger. So in the visible the damping hardly matters, and @eq:lim-chi with $\omega_0 = 0$ and $\gamma = 0$ gives
$$ n^2 = 1 - \frac{\omega_\mathrm{p}^2}{\omega^2} , \qquad \omega_\mathrm{p}^2 = \frac{N_\mathrm{e}e^2}{\varepsilon_0m_\mathrm{e}} , $$ {#eq:lim-free}
where $N_\mathrm{e}$ is now the number of free electrons per unit volume.

Below $\omega_\mathrm{p}$ the square $n^2$ is negative, and $n$ is purely imaginary. This is the band of reflection of @sec:lim-dense, now running from $\omega_0 = 0$ up to $\omega_\mathrm{p}$. The wave cannot run into the metal. Its field dies within a short depth, and all the light is reflected. Above $\omega_\mathrm{p}$, $n$ is real and less than 1, and the metal becomes clear.

## The plasma frequency

Why does $\omega_\mathrm{p}$ carry the name **plasma frequency**? It is the frequency at which the free electrons swing by themselves.

::: derivation der:lim-plasma (The swing of the free electrons)
Take a slab of metal, and move all its free electrons by a small distance $x$ along the normal, with the ions held still. A layer of electrons of thickness $x$ now sticks out of one face. It carries the charge $-N_\mathrm{e}ex$ per unit area. At the other face a layer of the same thickness has lost its electrons, and the ions there carry $+N_\mathrm{e}ex$ per unit area. Two sheets of opposite charge with the density $\sigma_\mathrm{q} = N_\mathrm{e}ex$ give the field $E = \sigma_\mathrm{q}/\varepsilon_0$ between them, as in a capacitor. So each electron feels the force
$$ m_\mathrm{e}\ddot{x} = -eE = -\frac{N_\mathrm{e}e^2}{\varepsilon_0}\,x . $$
This is the equation of a harmonic oscillator, with $\omega^2 = N_\mathrm{e}e^2/(\varepsilon_0m_\mathrm{e}) = \omega_\mathrm{p}^2$.
:::

The electrons swing about the ions at $\omega_\mathrm{p}$, with no spring but their own charge. Tonks and Langmuir found such swings of the electrons in the glowing gas of a discharge tube, which Langmuir called a plasma [@tonks1929]. A metal is a plasma of electrons too, held together by the ions. Light below $\omega_\mathrm{p}$ is slow enough for the electrons to follow and screen it out. Light above $\omega_\mathrm{p}$ is too fast for them.

::: example ex:lim-copper-plasma (The plasma frequency of copper)
Copper has one free electron per atom, $N_\mathrm{e} = \qty{8.47e28}{m^{-3}}$ [@ashcroft1976]. Find $\omega_\mathrm{p}$, the photon energy $\hbar\omega_\mathrm{p}$ and the wavelength $\lambda_\mathrm{p} = 2\pi c/\omega_\mathrm{p}$. In the free model, how deep does green light of \qty{550}{nm} get into copper?

*Estimate.* Glass had $\omega_\mathrm{p} \approx \qty{2e16}{rad/s}$ with about $1.5 \times 10^{29}$ electrons per cubic metre (@sec:lim-resonance-glass). Copper has a little more than half as many. The frequency goes as the square root of the number, so $\omega_\mathrm{p}$ is about three quarters as large.

*Solution.* By @eq:lim-free,
$$ \omega_\mathrm{p} = \sqrt{\frac{N_\mathrm{e}e^2}{\varepsilon_0m_\mathrm{e}}} = \qty{1.64e16}{rad/s} , $$
so $\hbar\omega_\mathrm{p} = \qty{10.8}{eV}$ and $\lambda_\mathrm{p} = \qty{115}{nm}$, in the far ultraviolet. At \qty{550}{nm}, $\omega_\mathrm{p}/\omega = 550/114.7 = 4.80$. So $n^2 = 1 - 4.80^2 = -22.0$, and $n = -\mathrm{i}\kappa$ with $\kappa = 4.69$. By @eq:lim-alpha the irradiance falls to $1/\mathrm{e}$ in the depth $\lambda/(4\pi\kappa) = \qty{9.3}{nm}$.

*Check.* Far below $\omega_\mathrm{p}$ the depth of the amplitude tends to $c/\omega_\mathrm{p} = \qty{18.3}{nm}$, close to the \qty{18.7}{nm} found here, twice the depth of the irradiance. A film of copper \qty{50}{nm} thick lets through only $\mathrm{e}^{-50/9.3}$, about half a per cent, of the irradiance just inside its face.
:::

So the free model says that every metal reflects all visible light, with $R = 1$ (@fig:lim-metal). Real metals come close. With the damping put back, a little light is absorbed in the thin layer where it enters. The model has nothing to say about colour, though. Copper and gold are coloured because their bound electrons also absorb, in the blue and the green. The free model leaves out the bound electrons, as one resonance left out the infrared term of glass.

::: figure fig:lim-metal {fig=e3-13-metal width=1}
A metal as a gas of free electrons, from @eq:lim-free with a small damping, $\gamma = 0.01\,\omega_\mathrm{p}$. (a) The index $n$ (solid) and the extinction index $\kappa$ (dashed) against $\omega/\omega_\mathrm{p}$. Below $\omega_\mathrm{p}$ the index is almost zero and $\kappa$ is large; above it $\kappa$ is almost zero and $n$ climbs towards 1. (b) The reflectance at normal incidence. It is close to 1 up to $\omega_\mathrm{p}$, falls to 0.17 at $1.1\,\omega_\mathrm{p}$ and to 0.005 at $2\,\omega_\mathrm{p}$. The marks give $\omega$ for visible light in sodium, whose $\lambda_\mathrm{p}$ is \qty{205}{nm}.
:::

## Sodium in the ultraviolet

A metal with fewer free electrons has a lower plasma frequency. In 1933 Wood shone ultraviolet light on thin films of the alkali metals and found that they suddenly became clear below a certain wavelength [@wood1933].

| Metal | $N_\mathrm{e}$ ($10^{28}\ \mathrm{m^{-3}}$) | $\lambda_\mathrm{p}$ from @eq:lim-free | edge seen by Wood |
| --- | --- | --- | --- |
| sodium | 2.65 | \qty{205}{nm} | \qty{210}{nm} |
| potassium | 1.40 | \qty{282}{nm} | \qty{315}{nm} |

: The edge where an alkali metal becomes clear. The numbers of free electrons, one per atom, are from Ashcroft and Mermin [@ashcroft1976], and the edges from Wood [@wood1933]. {#tbl:lim-alkali}

For sodium the model is within \qty{3}{\%}. For potassium it is \qty{10}{\%} short, because the bound electrons of the ions add to the susceptibility and lower the edge in frequency. Sodium is a mirror for visible light and a window for ultraviolet light of \qty{200}{nm}, which glass stops.

## The ionosphere

High above the ground the ultraviolet light of the Sun tears electrons from the molecules of the air. The layer of free electrons, the ionosphere, is a thin plasma. Put the numbers into @eq:lim-free, with $f_\mathrm{p} = \omega_\mathrm{p}/(2\pi)$:
$$ f_\mathrm{p} = \frac{1}{2\pi}\sqrt{\frac{N_\mathrm{e}e^2}{\varepsilon_0m_\mathrm{e}}} = \qty{8.98}{Hz} \times \sqrt{N_\mathrm{e}/\mathrm{m^{-3}}} . $$ {#eq:lim-fp}
If the densest layer holds $10^{12}$ electrons per cubic metre, $f_\mathrm{p} = \qty{9.0}{MHz}$. For $10^{11}$ it is \qty{2.8}{MHz}.

A radio wave sent straight up with a frequency below the largest $f_\mathrm{p}$ of the layer is reflected back to the ground. The ITU calls this largest value the penetration frequency [@itu2019p531]. Short waves sent at a slant can return far away, and so radio of a few megahertz reaches round the Earth by hops. Waves of much higher frequency go through. The satellites of navigation send at \qty{1575.42}{MHz} and \qty{1227.60}{MHz}, far above any $f_\mathrm{p}$ of the ionosphere.

These waves still feel the plasma. For $f \gg f_\mathrm{p}$, @eq:lim-free gives $n \approx 1 - f_\mathrm{p}^2/(2f^2)$, a phase index below 1. The group index follows from @eq:lim-group-index. For free electrons $n_\mathrm{g} = 1/n$, so $n_\mathrm{g} \approx 1 + f_\mathrm{p}^2/(2f^2)$, above 1 by the same amount.

::: derivation der:lim-tec (The delay of the ionosphere)
A signal goes up through the ionosphere along the height $z$. Its group delay, in metres of path, is $\int (n_\mathrm{g} - 1)\,\mathrm{d}z = \int f_\mathrm{p}^2\,\mathrm{d}z/(2f^2)$. By @eq:lim-fp, $f_\mathrm{p}^2 = N_\mathrm{e}e^2/(4\pi^2\varepsilon_0m_\mathrm{e})$. So the extra path is
$$ \Delta L = \frac{e^2}{8\pi^2\varepsilon_0m_\mathrm{e}}\,\frac{\mathrm{TEC}}{f^2} = \qty{40.3}{m^3/s^2} \times \frac{\mathrm{TEC}}{f^2} , $$ {#eq:lim-tec}
where $\mathrm{TEC} = \int N_\mathrm{e}\,\mathrm{d}z$ is the total electron content, the number of electrons in a column of $\qty{1}{m^2}$. The phase index gives the same amount with the other sign, so the phase is advanced as much as the group is delayed.
:::

The ITU gives the same law, with the delay $1.345 \times 10^{-7}\,\mathrm{TEC}/f^2$ in seconds [@itu2019p531]. Times $c$, that is $40.3\,\mathrm{TEC}/f^2$ in metres. It also gives the size of TEC: from $10^{16}$ to $10^{18}$ electrons per square metre, largest by day. For $\mathrm{TEC} = 10^{17}\ \mathrm{m^{-2}}$ the signal at \qty{1575.42}{MHz} comes \qty{1.62}{m} late, and the one at \qty{1227.60}{MHz} \qty{2.67}{m} late (@fig:lim-ionosphere). A receiver that hears both frequencies can solve for TEC and remove the error. A receiver with one frequency must use a model of the ionosphere.

::: figure fig:lim-ionosphere {fig=e3-13-ionosphere width=1}
Radio and the ionosphere. (a) A model layer of free electrons, with at most $10^{12}$ per cubic metre at a height of \qty{300}{km}, and the plasma frequency at each height on the upper axis. A wave of \qty{5}{MHz} sent straight up turns back where $f_\mathrm{p} = \qty{5}{MHz}$; a wave above \qty{9.0}{MHz} goes through. (b) The extra path of a signal from @eq:lim-tec against its frequency, for TEC from $10^{16}$ to $10^{18}\ \mathrm{m^{-2}}$. The two frequencies of navigation satellites are marked.
:::

::: check chk:lim-metals
1. Aluminium has three free electrons per atom, $N_\mathrm{e} = \qty{1.81e29}{m^{-3}}$. Find $\lambda_\mathrm{p}$.
2. Why does the free model give $R = 1$ below $\omega_\mathrm{p}$?
3. A layer of the ionosphere reflects waves sent straight up up to \qty{6.0}{MHz}. How many free electrons per cubic metre does it hold at its densest?
4. By how much does the extra path of @eq:lim-tec change when the frequency is doubled?
:::
