---
title: Electrons on springs
---

Light is a field that swings back and forth some $10^{15}$ times a second. In glass it meets electrons, each bound to its atom. What does a bound electron do in such a field, and how does its motion change the wave? This section builds a model of the electron, finds the polarization of the glass, and from it the index $n(\omega)$.

## The model

An electron in an atom sits where the pull of the nucleus and the push of the other electrons balance. Move it a little, and a force pulls it back. For small moves any smooth force grows in proportion to the move, as the force of a spring does. So the bound electron behaves like a small mass on a spring.

::: model mod:lim-lorentz (Electrons on springs)
A material contains $N_\mathrm{e}$ electrons per unit volume that the light can move (@fig:lim-spring (a)). Each has the mass $m_\mathrm{e}$ and the charge $-e$. The assumptions are:

- a force $-k_\mathrm{s}x$ pulls each electron back to its place, where $x$ is its displacement and $k_\mathrm{s}$ is the constant of its spring;
- a force $-m_\mathrm{e}\gamma\dot{x}$ damps its motion, where $\gamma$ is the damping rate;
- the field that drives the electron is the field $E$ of the wave in the material, and the field of the neighbouring atoms is left out;
- the wavelength is much larger than an atom, so the field is the same across the atom;
- the nuclei are too heavy to follow the field, and the magnetic force on the slow electron is neglected.
:::

This is the **Lorentz oscillator model**, named after H. A. Lorentz, who built the optics of matter on it [@lorentz1909]. Without the field the electron would swing at the natural angular frequency
$$ \omega_0 = \sqrt{\frac{k_\mathrm{s}}{m_\mathrm{e}}} . $$ {#eq:lim-omega0}
The damping takes energy out of the swing. In a real atom the swinging electron radiates, and in a dense material it also hands its energy to the vibrations of the atoms.

::: figure fig:lim-spring {fig=e3-13-spring width=1}
(a) The Lorentz model. An electron of charge $-e$ is held near its place by a spring of constant $k_\mathrm{s}$, and the field $E$ of the light pushes it along $x$. The nucleus stays still. (b) Thomson's atom: a uniform sphere of positive charge $+e$ and radius $a$ with an electron at its centre. Displaced by $x$, the electron feels only the charge inside the dashed sphere of radius $x$, and that charge pulls it back.
:::

Let the light have the field $E = E_0\cos\omega t$ along $x$ at the electron. The field pushes on the electron with the force $-eE$. Newton's second law gives
$$ m_\mathrm{e}\ddot{x} = -k_\mathrm{s}x - m_\mathrm{e}\gamma\dot{x} - eE_0\cos\omega t . $$
Divide by $m_\mathrm{e}$ and use @eq:lim-omega0:
$$ \ddot{x} + \gamma\dot{x} + \omega_0^2x = -\frac{e}{m_\mathrm{e}}E_0\cos\omega t . $$ {#eq:lim-motion}
This is the driven oscillator of M2 (@eq:rsn-standard), with the force amplitude $F_0 = -eE_0$.

## The steady swing

After a few damping times the start is forgotten, and the electron swings at the frequency of the light. M2 found this steady swing with complex numbers (@sec:rsn-driven). Write the field as the real part of $\tilde{E}\,\mathrm{e}^{\mathrm{i}\omega t}$, and the displacement as the real part of $\tilde{x}\,\mathrm{e}^{\mathrm{i}\omega t}$. The complex amplitudes $\tilde{E}$ and $\tilde{x}$ carry the size and the phase of each swing.

::: derivation der:lim-steady (The steady swing of a bound electron)
Each time derivative of $\tilde{x}\,\mathrm{e}^{\mathrm{i}\omega t}$ multiplies it by $\mathrm{i}\omega$. So $\dot{x}$ becomes $\mathrm{i}\omega\tilde{x}\,\mathrm{e}^{\mathrm{i}\omega t}$, and $\ddot{x}$ becomes $-\omega^2\tilde{x}\,\mathrm{e}^{\mathrm{i}\omega t}$. Put these into @eq:lim-motion, with $\tilde{E}\,\mathrm{e}^{\mathrm{i}\omega t}$ on the right:
$$ \left(\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega\right)\tilde{x}\,\mathrm{e}^{\mathrm{i}\omega t} = -\frac{e}{m_\mathrm{e}}\tilde{E}\,\mathrm{e}^{\mathrm{i}\omega t} . $$
The factor $\mathrm{e}^{\mathrm{i}\omega t}$ is never zero, so it cancels. Divide by the bracket:
$$ \tilde{x} = -\frac{e}{m_\mathrm{e}}\,\frac{\tilde{E}}{\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega} . $$ {#eq:lim-steady}
:::

This is @eq:rsn-complex-amplitude with $F_0 = -e\tilde{E}$. @fig:lim-response draws its size and its phase. Three ranges of frequency matter.

Far below the resonance, $\omega \ll \omega_0$, the bracket is close to $\omega_0^2$. Then $\tilde{x} \approx -e\tilde{E}/k_\mathrm{s}$, the stretch of a spring under a steady force. The electron follows the field at once, and moves the way the force pushes it.

Near the resonance, $\omega \approx \omega_0$, the bracket shrinks to $\mathrm{i}\gamma\omega$. The swing is large, and it lags the force by a quarter period. M2 showed that the oscillator then takes the most power from the driver (@sec:rsn-power).

Far above the resonance, $\omega \gg \omega_0$, the bracket is close to $-\omega^2$. Then $\tilde{x} \approx e\tilde{E}/(m_\mathrm{e}\omega^2)$. The spring no longer matters, and the electron moves as a free charge would. It lags the force by half a period, so it moves against the push.

::: figure fig:lim-response {fig=e3-13-response width=1}
The steady swing of @eq:lim-steady for $\gamma = 0.1\,\omega_0$. (a) The amplitude in units of the static stretch $eE_0/k_\mathrm{s}$. (b) The lag of the motion behind the force $-eE$. The band marks visible light from \qty{700}{nm} to \qty{400}{nm} for a resonance at \qty{97.5}{nm}, as found for the glass N-BK7 in @ex:lim-bk7-resonance. There the swing is only 2 to 6 percent larger than the static stretch, and it keeps step with the force.
:::

## How stiff is the spring?

What is $\omega_0$ for an electron in an atom? J. J. Thomson pictured the atom as a sphere of positive charge with the electrons inside it [@thomson1904]. His atom is wrong, but it gives the size of the spring.

::: estimate est:lim-spring (The spring of Thomson's atom)
Take one electron inside a uniform sphere of charge $+e$ and radius $a$ (@fig:lim-spring (b)). Move the electron a distance $x < a$ from the centre. By Gauss's law only the charge inside the radius $x$ acts on it, and that charge is $e\,x^3/a^3$. The field at the electron is that of a point charge $ex^3/a^3$ at the distance $x$, which is $ex/(4\pi\varepsilon_0a^3)$. The force on the electron is $-e$ times this field, so it is proportional to $x$, with the spring constant
$$ k_\mathrm{s} = \frac{e^2}{4\pi\varepsilon_0a^3} . $$ {#eq:lim-thomson-spring}
For an atom of radius $a = \qty{1e-10}{m}$ this gives $k_\mathrm{s} = e^2/(4\pi\varepsilon_0a^3) = \qty{230}{N/m}$. The natural frequency is $\omega_0 = \sqrt{k_\mathrm{s}/m_\mathrm{e}} = \qty{1.6e16}{rad/s}$. Its wavelength is $\lambda_0 = 2\pi c/\omega_0 = \qty{120}{nm}$, in the ultraviolet.
:::

So the springs of electrons in atoms ring in the ultraviolet, at several times the frequencies of visible light. The resonance lies above all visible frequencies, and that is why glass is clear. Visible light drives the electrons below their resonance, where they follow the field.

## From the swing to the index

Each displaced electron and its nucleus form a dipole. The nucleus stays at its place, and the electron of charge $-e$ is moved by $x$, so the dipole moment is $-ex$. With $N_\mathrm{e}$ such electrons per unit volume, the polarization, the dipole moment per unit volume, is
$$ \tilde{P} = -N_\mathrm{e}e\tilde{x} = \frac{N_\mathrm{e}e^2}{m_\mathrm{e}}\,\frac{\tilde{E}}{\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega} . $$
E1 wrote the polarization of a dielectric as $P = \varepsilon_0\chi E$ (@eq:cap-chi). Compare the two, and the susceptibility of the electrons is
$$ \chi(\omega) = \frac{\omega_\mathrm{p}^2}{\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega} , \qquad \omega_\mathrm{p}^2 = \frac{N_\mathrm{e}e^2}{\varepsilon_0m_\mathrm{e}} . $$ {#eq:lim-chi}
The constant $\omega_\mathrm{p}$ has the unit of an angular frequency, as you can check from the units of $N_\mathrm{e}$, $e$, $\varepsilon_0$ and $m_\mathrm{e}$. It grows with the number of electrons, and it sets how strongly the material answers the field. The section on metals, @sec:lim-metals, gives it its name, the plasma frequency.

The susceptibility is now a function of the frequency, and in general a complex number. Its phase tells how far the polarization lags the field. @sec:lim-resonance follows the complex case near the resonance. Here take frequencies well away from it, where $\gamma\omega$ is small next to $|\omega_0^2 - \omega^2|$. Then $\chi$ is real.

Chapter 1 found that $n = \sqrt{\kappa}$, where $\kappa = 1 + \chi$ is the dielectric constant (@eq:lit-maxwell-index). This chapter writes $1 + \chi$ in full, because the next section needs the letter $\kappa$ for another quantity. The index of the electrons on springs is then given by
$$ n^2 = 1 + \frac{\omega_\mathrm{p}^2}{\omega_0^2 - \omega^2} . $$ {#eq:lim-index}
This answers the question of Chapter 1. The index depends on the frequency, because the swing of the electrons does.

::: derivation der:lim-index-grows (Below the resonance the index grows with the frequency)
Take $0 \le \omega < \omega_0$. The denominator $\omega_0^2 - \omega^2$ is positive, so the fraction in @eq:lim-index is positive. Hence $n^2 > 1$, and $n > 1$. Differentiate @eq:lim-index with respect to $\omega$:
$$ \frac{\mathrm{d}(n^2)}{\mathrm{d}\omega} = \frac{2\omega\,\omega_\mathrm{p}^2}{\left(\omega_0^2 - \omega^2\right)^2} . $$
For $\omega > 0$ the right side is positive. So $n^2$, and with it $n$, grows with $\omega$ all the way up to the resonance.
:::

Blue light has a higher frequency than red light. So below the resonance the index is larger for blue, and a prism bends blue light more. This is the order of the colours in @fig:lim-opening (a). The growth is faster close to the resonance, because the denominator of the derivative goes to zero there. That is why the curve of @fig:lim-opening (b) rises faster towards the ultraviolet.

@fig:lim-n-squared draws @eq:lim-index over a wide range of frequency. It has three parts. Below $\omega_0$ the index is above 1 and grows. Between $\omega_0$ and $\sqrt{\omega_0^2 + \omega_\mathrm{p}^2}$ the value of $n^2$ is negative. No real index exists there, and no wave can travel into the material. The light is reflected, as @sec:lim-resonance shows. Above $\sqrt{\omega_0^2 + \omega_\mathrm{p}^2}$ the index is real again, but less than 1. This is the case of X-rays in glass. There the phase of the wave moves faster than $c$. No signal does, as the later section on the group index shows.

::: figure fig:lim-n-squared {fig=e3-13-n-squared width=1}
The square of the index from @eq:lim-index, with no damping and with $\omega_\mathrm{p} = \omega_0$. Below $\omega_0$, $n^2 > 1$ and it rises towards the resonance. From $\omega_0$ to $\sqrt{2}\,\omega_0$, $n^2 < 0$: no wave travels into the material, and the light is reflected (grey band). Above $\sqrt{2}\,\omega_0$, $0 < n^2 < 1$, so $n < 1$. At high frequency $n^2$ goes to 1, and the material is like vacuum.
:::

## Why the wave is slower

An index above 1 means that the wave is slower in glass. But between the atoms there is only vacuum, and every field travels at $c$. How can the wave be slower? Feynman answers with the field of a thin sheet of material [@feynman1963, Chapters 30 and 31].

::: derivation der:lim-sheet (The delay of a thin sheet)
A wave $\tilde{E}_0\,\mathrm{e}^{\mathrm{i}\omega(t - z/c)}$ falls on a thin sheet of a dilute material, of thickness $\Delta z$, at $z = 0$ (@fig:lim-sheet (a)). In a dilute material the field at the electrons is close to the field of the wave, so $\tilde{P} = \varepsilon_0\chi\tilde{E}_0$. The moving charges carry the current density $\mathrm{d}P/\mathrm{d}t$. The sheet carries the current $K$ per unit width, with
$$ \tilde{K} = \Delta z\,\mathrm{i}\omega\tilde{P} = \mathrm{i}\omega\varepsilon_0\chi\Delta z\,\tilde{E}_0 . $$
By Ampère's law, the magnetic field jumps by $\mu_0K$ across a sheet of current, so each side carries a wave with $B = \mu_0K/2$. In a plane wave $E = cB$, so each wave has $E = \mu_0cK/2 = K/(2\varepsilon_0c)$. Both waves carry energy away from the sheet, and so their field points against the current. The sheet adds to the wave beyond it the field
$$ \tilde{E}_\mathrm{s} = -\frac{\tilde{K}}{2\varepsilon_0c} = -\mathrm{i}\,\frac{\omega\chi\Delta z}{2c}\,\tilde{E}_0 . $$
The total field beyond the sheet is
$$ \tilde{E}_0 + \tilde{E}_\mathrm{s} = \tilde{E}_0\left(1 - \mathrm{i}\,\frac{\omega\chi\Delta z}{2c}\right) \approx \tilde{E}_0\,\mathrm{e}^{-\mathrm{i}\omega\chi\Delta z/(2c)} , $$
since $\mathrm{e}^{-\mathrm{i}u} \approx 1 - \mathrm{i}u$ for small $u$. A factor $\mathrm{e}^{-\mathrm{i}\omega\tau}$ delays a wave $\mathrm{e}^{\mathrm{i}\omega t}$ by the time $\tau$. So the sheet delays the wave by $\tau = \chi\Delta z/(2c)$. A layer of index $n$ and thickness $\Delta z$ delays the wave by $(n - 1)\Delta z/c$, compared with vacuum. The two delays agree when
$$ n - 1 = \frac{\chi}{2} . $$ {#eq:lim-dilute-index}
:::

For small $\chi$, @eq:lim-index gives $n = \sqrt{1 + \chi} \approx 1 + \chi/2$, the same result. The sheet explains it. Every field in the sheet moves at $c$. The wave from the sheet lags the wave that drives it by a quarter period, and the sum of the two has a phase a little behind that of the driving wave (@fig:lim-sheet (b)). A thick piece of glass is many sheets, each adding a little delay to the wave that reaches it. The wave is slower because its phase is the sum of the old wave and the new ones.

::: figure fig:lim-sheet {fig=e3-13-sheet width=1}
Why a sheet delays light. (a) A wave falls on a thin sheet of material. Its field shakes the electrons, and the moving charges send waves both ways, drawn thin. (b) The phasors close behind the sheet. The incoming field $\tilde{E}_0$ is drawn along the real axis. The field of the sheet $\tilde{E}_\mathrm{s}$ lags it by a quarter turn, and is drawn at ten times its length. Their sum lags $\tilde{E}_0$ by the small angle $\omega\chi\Delta z/(2c)$.
:::

Above the resonance the electrons move against the push, and $\chi$ is negative. Then the wave of the sheet leads, and the sum is ahead of the driving wave. So $n < 1$ above the resonance, as in @fig:lim-n-squared.

## One resonance for a glass {#sec:lim-resonance-glass}

Spectra of glass are given against the wavelength. Write $\omega = 2\pi c/\lambda$ and $\omega_0 = 2\pi c/\lambda_0$, where $\lambda$ and $\lambda_0$ are wavelengths in vacuum. Divide the top and the bottom of the fraction in @eq:lim-index by $\omega_0^2$. Since $\omega/\omega_0 = \lambda_0/\lambda$,
$$ n^2 - 1 = \frac{B}{1 - \lambda_0^2/\lambda^2} = \frac{B\lambda^2}{\lambda^2 - \lambda_0^2} , \qquad B = \frac{\omega_\mathrm{p}^2}{\omega_0^2} . $$ {#eq:lim-one-term}
The number $B$ is the strength of the resonance. Turn @eq:lim-one-term upside down:
$$ \frac{1}{n^2 - 1} = \frac{1}{B} - \frac{\lambda_0^2}{B}\,\frac{1}{\lambda^2} . $$ {#eq:lim-straight}
Plot $1/(n^2 - 1)$ against $1/\lambda^2$, and the model gives a straight line. The line meets the axis at $1/B$, and its slope is $-\lambda_0^2/B$. Two measured indices fix the line, and so $B$ and $\lambda_0$.

::: example ex:lim-bk7-resonance (The resonance of N-BK7)
SCHOTT gives the indices of the crown glass N-BK7 at two lines of hydrogen [@schott2014nbk7]: $n_\mathrm{F} = 1.52238$ at $\lambda_\mathrm{F} = \qty{486.13}{nm}$, and $n_\mathrm{C} = 1.51432$ at $\lambda_\mathrm{C} = \qty{656.27}{nm}$. Find $B$ and $\lambda_0$, and predict $n_\mathrm{d}$ at \qty{587.56}{nm}.

*Estimate.* The index is about 1.5 near \qty{600}{nm}, so $n^2 - 1 \approx 1.3$, and $B$ is a little less than 1.3.

*Solution.* Work in micrometres. For the F line, $y_\mathrm{F} = 1/(n_\mathrm{F}^2 - 1) = 0.758932$ and $1/\lambda_\mathrm{F}^2 = 4.23146$. For the C line, $y_\mathrm{C} = 1/(n_\mathrm{C}^2 - 1) = 0.773296$ and $1/\lambda_\mathrm{C}^2 = 2.32184$. The slope of the line is
$$ s = \frac{0.758932 - 0.773296}{4.23146 - 2.32184}\ \mu\mathrm{m}^2 = -0.0075219\ \mu\mathrm{m}^2 . $$
The line meets the axis at $1/B = 0.773296 + 0.0075219 \times 2.32184 = 0.790761$, so $B = 1.26460$. The slope is $-\lambda_0^2/B$, so $\lambda_0^2 = 0.0075219 \times 1.26460\ \mu\mathrm{m}^2 = 0.0095122\ \mu\mathrm{m}^2$, and $\lambda_0 = \qty{97.5}{nm}$.

At $\lambda = 0.58756\ \mu\mathrm{m}$, $\lambda^2 = 0.345227\ \mu\mathrm{m}^2$, and @eq:lim-one-term gives
$$ n_\mathrm{d}^2 = 1 + \frac{1.26460 \times 0.345227}{0.345227 - 0.009512} = 2.30043 , $$
so $n_\mathrm{d} = 1.51672$.

*Check.* SCHOTT gives $n_\mathrm{d} = 1.51680$. The model misses by $8 \times 10^{-5}$, the change of the index over about \qty{2}{nm} of wavelength. SCHOTT gives the wavelengths in air. With the wavelengths in vacuum, $\lambda_0$ changes by less than \qty{0.04}{nm}.
:::

The resonance of N-BK7 lies at $\omega_0 = 2\pi c/\lambda_0 = \qty{1.93e16}{rad/s}$, a photon energy $\hbar\omega_0$ of \qty{12.7}{eV}. The strength gives $\omega_\mathrm{p} = \sqrt{B}\,\omega_0 = \qty{2.17e16}{rad/s}$. From @eq:lim-chi, $N_\mathrm{e} = \varepsilon_0m_\mathrm{e}\omega_\mathrm{p}^2/e^2 = \qty{1.48e29}{m^{-3}}$.

Is that a sensible number of electrons? Treat N-BK7 as silica, $\mathrm{SiO_2}$, of density \qty{2510}{kg/m^3}. A cubic metre then holds $2.52 \times 10^{28}$ units of $\mathrm{SiO_2}$. Each unit has 16 outer electrons, 4 from silicon and 6 from each oxygen, so there are $4.0 \times 10^{29}$ per cubic metre. The model needs 0.37 of them. The order of magnitude is right, which is a good sign for so plain a model.

## How good is one resonance?

Over the visible range the line of @eq:lim-straight fits N-BK7 well. Between \qty{400}{nm} and \qty{700}{nm} it misses the SCHOTT values by less than $4 \times 10^{-4}$ (@fig:lim-one-term). In the infrared it fails. At \qty{1550}{nm}, the wavelength of fibre links, it gives 1.50653, while the measured index is 1.50065. The miss of 0.006 is about three quarters of the whole spread from blue to red, $n_\mathrm{F} - n_\mathrm{C} = 0.0081$.

::: figure fig:lim-one-term {fig=e3-13-one-term width=1}
One resonance against the glass N-BK7. (a) $1/(n^2 - 1)$ against $1/\lambda^2$, from the SCHOTT formula for \qty{0.3}{\mu m} to \qty{2.5}{\mu m}. The straight line of @eq:lim-straight goes through the F and C lines. At small $1/\lambda^2$, in the infrared, the measured curve rises above the line. (b) The index of the one-resonance model, $n_\mathrm{one}$, minus the SCHOTT index $n$. It stays within $\pm 4 \times 10^{-4}$ in the visible band, and grows to $0.006$ at \qty{1550}{nm}.
:::

The model fails for four reasons, and most of them point to physics beyond this chapter.

- A glass has several resonances. SCHOTT fits N-BK7 with three: two in the ultraviolet, near \qty{77}{nm} and \qty{141}{nm}, and one in the infrared near \qty{10}{\mu m} [@schott2014nbk7]. The infrared one comes from the vibrations of the atoms themselves. They are heavy, so they swing slowly. Below its frequency this resonance pulls the index up, and above it, in the near infrared, it pulls the index down. The one-term model has no such term, so it is too high at \qty{1550}{nm}.
- One resonance stands for many. The ultraviolet absorption of glass is a broad band, made of many transitions. The fitted $\lambda_0$ is a kind of average over them.
- The field at an atom is not the field of the wave. In a dense material the dipoles of the neighbours add a field of their own. This local field changes the relation between $N_\mathrm{e}$ and $n$, and E4, Chapter 3, "Fields in matter", derives it.
- Electrons in atoms obey quantum mechanics. An atom absorbs at the frequencies of the jumps between its levels, and quantum theory gives each jump a weight. These weights explain why the fit needs only 0.37 of the outer electrons. The model still gives the right form of $n(\omega)$, for a reason that the volumes on quantum physics give.

So the model is a good guide, and a poor table of numbers. @sec:lim-dispersion fits the formula of Sellmeier, a sum of such terms, to measured indices.

::: example ex:lim-sunlight (How far sunlight moves an electron)
Sunlight with the irradiance $I = \qty{1000}{W/m^2}$ falls on N-BK7. Take the whole irradiance at one frequency of yellow light, $\omega = \qty{3.20e15}{rad/s}$. Find the field amplitude and the swing of an electron for the resonance $\omega_0 = \qty{1.93e16}{rad/s}$ of @ex:lim-bk7-resonance.

*Solution.* @eq:lit-irradiance gives the field amplitude of a wave in vacuum,
$$ E_0 = \sqrt{\frac{2I}{c\varepsilon_0}} = \qty{868}{V/m} . $$
Far from the resonance the damping does not matter, and @eq:lim-steady gives
$$ x_0 = \frac{eE_0}{m_\mathrm{e}\left(\omega_0^2 - \omega^2\right)} = \qty{4.2e-19}{m} . $$

*Check.* The atom is about $10^{-10}$ m across, so the electron moves less than $10^{-8}$ of its size. Over such a small move any smooth force obeys Hooke's law, and the model is linear. Only the field of a strong pulsed laser can push the electrons so far that the spring stops being linear.
:::

::: check chk:lim-lorentz
1. A material has one resonance, at \qty{100}{nm}. Is its index at \qty{500}{nm} larger or smaller than 1? Is it larger at \qty{400}{nm} or at \qty{600}{nm}?
2. A gas is compressed to twice its density at a fixed temperature. By what factor does $n - 1$ change?
3. Light of a frequency far above all resonances falls on glass. Does an electron move with the push of the field, or against it? Is $n$ above or below 1?
4. Use the values of @ex:lim-bk7-resonance to find the index of N-BK7 at \qty{1550}{nm} from @eq:lim-one-term.
:::
