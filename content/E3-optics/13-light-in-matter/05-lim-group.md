---
title: Group index
---

A link of glass fibre sends its data as short pulses of light. The index tells how fast the crests of a wave move, but a pulse is made of many waves. How fast does a pulse travel in glass, and how much does it spread on the way?

## The group velocity of light

M2 found that a group of waves moves at the group velocity $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k$ (@eq:dsp-group-velocity). In a material the wave number is $k = n\omega/c$, and $n$ depends on $\omega$.

::: derivation der:lim-group-index (The group index)
Differentiate $k = n(\omega)\,\omega/c$ with respect to $\omega$:
$$ \frac{\mathrm{d}k}{\mathrm{d}\omega} = \frac{1}{c}\left(n + \omega\frac{\mathrm{d}n}{\mathrm{d}\omega}\right) . $$
The group velocity is the inverse of this, $v_\mathrm{g} = c/n_\mathrm{g}$, with $n_\mathrm{g} = n + \omega\,\mathrm{d}n/\mathrm{d}\omega$. Data are given against the vacuum wavelength $\lambda = 2\pi c/\omega$. Then $\mathrm{d}\lambda/\mathrm{d}\omega = -\lambda/\omega$, so $\omega\,\mathrm{d}n/\mathrm{d}\omega = -\lambda\,\mathrm{d}n/\mathrm{d}\lambda$, and
$$ n_\mathrm{g} = n - \lambda\frac{\mathrm{d}n}{\mathrm{d}\lambda} , \qquad v_\mathrm{g} = \frac{c}{n_\mathrm{g}} . $$ {#eq:lim-group-index}
:::

The number $n_\mathrm{g}$ is the **group index**. In the window of normal dispersion the index falls as the wavelength grows, so $\mathrm{d}n/\mathrm{d}\lambda < 0$. Then $n_\mathrm{g} > n$, and a pulse moves more slowly than its crests. In N-BK7 at \qty{550}{nm}, $n = 1.51852$ but $n_\mathrm{g} = 1.54620$. In water, $n = 1.33468$ and $n_\mathrm{g} = 1.35509$. The crests run forward through the pulse, appear at its back and fade at its front, as in the groups of M2.

::: example ex:lim-silica-group (Fused silica at 1550 nm)
Long fibre links work near \qty{1550}{nm}, and their cores are almost pure fused silica. Its Sellmeier fit gives $n = 1.44402$ at \qty{1550}{nm} and $\mathrm{d}n/\mathrm{d}\lambda = -1.198 \times 10^{-5}\ \mathrm{nm^{-1}}$ [@malitson1965]. Find the group index, the group velocity and the time a pulse needs for \qty{1}{km}. How much later does it arrive than a crest would?

*Estimate.* $\lambda\,\mathrm{d}n/\mathrm{d}\lambda \approx 1550 \times 1.2 \times 10^{-5} \approx 0.019$, so $n_\mathrm{g}$ is about 1.3 % above $n$.

*Solution.* By @eq:lim-group-index,
$$ n_\mathrm{g} = 1.44402 + 1550 \times 1.198 \times 10^{-5} = 1.46259 . $$
The group velocity is $v_\mathrm{g} = c/n_\mathrm{g} = \qty{2.0497e8}{m/s}$. A pulse needs $n_\mathrm{g}L/c = \qty{4.879}{\mu s}$ for \qty{1}{km}. A crest would need $nL/c = \qty{4.817}{\mu s}$. The pulse arrives \qty{62}{ns} later on each kilometre.

*Check.* The difference $0.062/4.817 = 1.3\,\%$ is the estimate. Over a cable \qty{6000}{km} long the pulse is \qty{0.37}{ms} behind the crests. Engineers who time a link must use $n_\mathrm{g}$, not $n$.
:::

The group index of silica has a smallest value, 1.4616, near \qty{1.27}{\mu m} (@fig:lim-group). There $\mathrm{d}n_\mathrm{g}/\mathrm{d}\lambda = 0$, and all nearby colours of a pulse travel at the same speed.

::: figure fig:lim-group {fig=e3-13-group width=1}
The index $n$ (solid) and the group index $n_\mathrm{g}$ (dashed) of fused silica from \qty{0.4}{\mu m} to \qty{2}{\mu m}, from the Sellmeier fit of Malitson [@malitson1965]. The group index is larger everywhere, by 0.044 at \qty{400}{nm} and by 0.019 at \qty{1550}{nm}. It is least, 1.4616, at \qty{1.273}{\mu m} (marked), where the dispersion of the material is zero.
:::

## Pulses in fibres

A real pulse holds a band of wavelengths $\Delta\lambda$, set by the laser and by the shortness of the pulse. Each colour travels at its own group velocity. The colours start together and arrive apart.

::: derivation der:lim-fibre-spread (The spread of a pulse in a fibre)
A colour needs the time $\tau = n_\mathrm{g}L/c$ for the length $L$. Two colours $\Delta\lambda$ apart arrive apart by $\Delta\tau = (L/c)(\mathrm{d}n_\mathrm{g}/\mathrm{d}\lambda)\,\Delta\lambda$. Differentiate @eq:lim-group-index: $\mathrm{d}n_\mathrm{g}/\mathrm{d}\lambda = \mathrm{d}n/\mathrm{d}\lambda - \mathrm{d}n/\mathrm{d}\lambda - \lambda\,\mathrm{d}^2n/\mathrm{d}\lambda^2$. The first two terms cancel, so
$$ \Delta\tau = D\,L\,\Delta\lambda , \qquad D = -\frac{\lambda}{c}\,\frac{\mathrm{d}^2n}{\mathrm{d}\lambda^2} . $$ {#eq:lim-fibre-spread}
:::

The dispersion parameter $D$ is given in picoseconds per nanometre of band and per kilometre of fibre. For silica at \qty{1550}{nm} the Sellmeier fit gives $D = \qty{21.9}{ps/(nm.km)}$. A laser with a band of \qty{0.1}{nm} then spreads a pulse by \qty{219}{ps} over \qty{100}{km}. A short pulse of \qty{100}{ps} comes out about \qty{240}{ps} long (@fig:lim-pulse). A band of \qty{1}{nm} would spread it by \qty{2.2}{ns}.

This is the smaller spread that Chapter 2 left for this chapter (@sec:rfr-fibres). The step-index fibre of @ex:rfr-fibre-1km spread a pulse by \qty{67.6}{ns} in one kilometre, through its rays of different length. A fibre with one mode has no such rays. Over \qty{100}{km}, with a band of \qty{0.1}{nm}, it spreads a pulse by only about 1/300 of what that fibre does in one kilometre. What remains comes from $n(\lambda)$, so it is called the dispersion of the material.

At \qty{1.273}{\mu m}, where $n_\mathrm{g}$ is least, $D = 0$ for silica. A link near that wavelength spreads its pulses little. The guide itself adds a small dispersion of its own, which E4, Chapter 6, "Waves in media", treats. It moves the zero of a real fibre a little. Long links still work near \qty{1550}{nm}, where the best fibres lose only 0.14 dB per kilometre [@tamura2018]. They undo the spread in other ways.

::: figure fig:lim-pulse {fig=e3-13-pulse width=1}
A pulse in a fibre of fused silica at \qty{1550}{nm}. (a) The dispersion parameter $D$ of the material against the wavelength, from @eq:lim-fibre-spread and the Sellmeier fit. It crosses zero at \qty{1.273}{\mu m} and is \qty{21.9}{ps/(nm.km)} at \qty{1550}{nm}. (b) A pulse \qty{100}{ps} long from a laser with a band of \qty{0.1}{nm}, at the start and after 50 and \qty{100}{km}, with its intensity $I$ drawn relative to the peak $I_0$ at the start. Its peak falls as it spreads, since its energy stays the same; losses are left out.
:::

## Faster than light?

Near an absorption line the dispersion is anomalous, and $\mathrm{d}n/\mathrm{d}\lambda > 0$ (@sec:lim-resonance). Then @eq:lim-group-index can give $n_\mathrm{g} < 1$, or even $n_\mathrm{g} < 0$. Does a pulse then travel faster than light?

The peak of a pulse can come out sooner than it would through vacuum. But the line absorbs most of the pulse, and the material reshapes what is left. The material passes the front of the pulse better than its back, so the peak moves forward. No new peak is made that was not already in the front of the pulse. The group velocity then no longer gives the speed of the energy or of a signal.

The front of a signal always moves at $c$. Think of a wave that is switched on at one instant. Before its front arrives, no electron ahead of it has moved. The field at each point is the field of the source plus the fields of the electrons upstream, and each of these moves at $c$, as in @der:lim-sheet. So nothing reaches a point before the time that light needs through vacuum. A sudden front holds frequencies without limit, for which $n \to 1$, which tells the same story.

::: check chk:lim-group
1. A glass has $n = 1.600$ and $\mathrm{d}n/\mathrm{d}\lambda = -1.0 \times 10^{-4}\ \mathrm{nm^{-1}}$ at \qty{500}{nm}. Find $n_\mathrm{g}$ and $v_\mathrm{g}$.
2. In what region is $n_\mathrm{g}$ smaller than $n$?
3. A fibre has $D = \qty{17}{ps/(nm.km)}$. By how much does it spread a pulse with a band of \qty{0.2}{nm} over \qty{80}{km}?
4. Why does a link that works at the wavelength where $D = 0$ still spread its pulses a little?
:::
