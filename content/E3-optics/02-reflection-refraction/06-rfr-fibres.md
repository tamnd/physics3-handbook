---
title: Optical fibres
---

Most of the data of the internet crosses the oceans as pulses of light in threads of glass thinner than a hair. Each thread is an **optical fibre**, the jet of @sec:rfr-tir made of glass and protected so that the light stays in it over many kilometres. This section finds which rays a fibre keeps, how much it smears a pulse, and how far the light goes before the glass absorbs it.

## The core and the cladding

A bare rod of glass keeps its light only while its surface is clean. A drop of water or a scratch lets the light out, as at the end of @sec:rfr-tir. So a fibre has two layers of glass (@fig:rfr-fibre). The light travels in the core, of index $n_1$. Round the core lies the cladding, of a slightly lower index $n_2$. The light is reflected at the boundary between the two glasses, inside the fibre, where no dirt can reach. For example, a fibre may have a core \qty{50}{\micro m} across in a cladding \qty{125}{\micro m} across, with $n_1 = 1.480$ and $n_2 = 1.460$. A coat of plastic round the cladding protects the glass.

The two indices differ by little, so the critical angle at the boundary is large: $\sin\theta_\mathrm{c} = 1.460/1.480 = 0.9865$, and $\theta_\mathrm{c} = 80.6^\circ$. Only the rays that run within $90^\circ - 80.6^\circ = 9.4^\circ$ of the axis meet the boundary beyond the critical angle. The steeper rays leave the core and are lost in the cladding and the coat.

::: figure fig:rfr-fibre {fig=e3-02-fibre width=1 interactive=rfr-fibre}
A step-index fibre, with the core of index $n_1$ and the cladding of index $n_2 < n_1$, cut along its axis. A ray that enters the end within the acceptance angle $\theta_\mathrm{a}$ meets the boundary beyond the critical angle and stays in the core. A steeper ray (dashed) is partly reflected at each meeting and loses its light into the cladding. The angles in the core are drawn larger than they are. In the moving figure, tilt the ray at the end and watch it leave the core beyond $\theta_\mathrm{a}$.
:::

## The acceptance angle

Which rays that reach the end of the fibre stay in its core? Light enters through the flat end, from air. A ray that meets the end at the angle $\theta$ from the axis goes on in the core at the angle $\theta'$, with $\sin\theta = n_1\sin\theta'$. It then meets the boundary at $90^\circ - \theta'$ from the normal. The ray stays in the core if this angle is larger than $\theta_\mathrm{c}$, that is, if $\cos\theta' \ge n_2/n_1$. The largest $\theta$ for which this holds is the acceptance angle $\theta_\mathrm{a}$. With $\sin\theta'$ written as $\sqrt{1 - \cos^2\theta'}$,
$$ \sin\theta_\mathrm{a} = n_1\sqrt{1 - \frac{n_2^2}{n_1^2}} = \sqrt{n_1^2 - n_2^2} . $$ {#eq:rfr-na}
The sine of the acceptance angle is the **numerical aperture** of the fibre, written $\mathrm{NA}$. A fibre accepts light from a cone of half-angle $\theta_\mathrm{a}$ round its axis. A lens that brings light into it must not send rays at larger angles, because they are lost in the first centimetres.

The numerical aperture depends on the difference of the squares of the indices, not on their ratio. So it is small when the two glasses are alike. For the fibre above, $n_1^2 - n_2^2 = 0.0588$ and $\mathrm{NA} = 0.242$. Then $\theta_\mathrm{a} = 14.0^\circ$, and in the core the steepest ray runs at $9.4^\circ$ to the axis, as the critical angle gave.

## The spread of a pulse

How fast can a fibre send data? It carries the data as short pulses of light, one for each bit. Each pulse sends rays into the fibre at all angles within the acceptance cone. The ray along the axis has the shortest path. The steepest ray in the core goes the length $L/\cos\theta'$ for each length $L$ of fibre, with $\cos\theta' = n_2/n_1$. Both rays travel at the speed $c/n_1$, so the steep ray arrives later by
$$ \Delta t = \frac{n_1 L}{c}\left(\frac{n_1}{n_2} - 1\right) = \frac{L\,n_1(n_1 - n_2)}{n_2\,c} . $$ {#eq:rfr-pulse-spread}
The rays at the angles between arrive between the two. So a short pulse comes out spread over the time $\Delta t$ (@fig:rfr-pulse). Two pulses that leave closer together than $\Delta t$ run into each other at the far end, and the receiver cannot tell them apart. So @eq:rfr-pulse-spread limits the rate of the data. The limit is tighter for a longer fibre and for a larger difference of the indices.

::: figure fig:rfr-pulse {fig=e3-02-pulse width=1}
(a) Two rays of the same pulse in a step-index fibre: the ray along the axis and the steepest ray that the core keeps. The steep ray has the longer path. (b) A short pulse that enters the fibre leaves it spread over the time $\Delta t$ of @eq:rfr-pulse-spread. Two pulses closer than $\Delta t$ run together. (c) In a graded fibre the rays curve back to the axis on wave-like paths. The paths far from the axis are longer but faster, and the pulse spreads much less.
:::

::: example ex:rfr-fibre-1km (A kilometre of fibre)
A step-index fibre \qty{1.00}{km} long has $n_1 = 1.480$ and $n_2 = 1.460$. Find its numerical aperture and its acceptance angle, the time that light needs to cross it, and the spread of a short pulse. About how many pulses can it carry each second?

*Estimate.* The indices differ by 0.02, so the steep paths are longer by a little more than 1 percent. The light needs about \qty{5}{\micro s} to cross a kilometre of glass, and 1 percent of this is \qty{50}{ns}.

*Solution.* By @eq:rfr-na, $\mathrm{NA} = \sqrt{1.480^2 - 1.460^2} = \sqrt{0.0588} = 0.242$, so $\theta_\mathrm{a} = 14.0^\circ$. Along the axis the light needs $n_1 L/c = 1.480 \times 1000/(2.998 \times 10^8) = \qty{4.94}{\micro s}$. By @eq:rfr-pulse-spread,
$$ \Delta t = \frac{1000 \times 1.480 \times 0.020}{1.460 \times 2.998 \times 10^8}\ \mathrm{s} = \qty{67.6}{ns} . $$
The pulses must leave at least about \qty{67.6}{ns} apart. That gives $1/(\qty{67.6}{ns}) \approx 1.5 \times 10^7$ pulses in each second, or 15 million bits per second.

*Check.* The ratio $\Delta t$ to the time along the axis is $n_1/n_2 - 1 = 0.0137$, a little more than 1 percent, as estimated. Over \qty{10}{km} the spread is ten times larger, and the rate ten times smaller.
:::

## The graded fibre

The spread comes from the different lengths of the paths, and a graded fibre makes up for them. In it the index is highest on the axis and falls smoothly towards the cladding. By the rule of @sec:rfr-least-time, a ray bends towards the higher index. So a ray that leaves the axis curves back to it, and it follows a wave-like path along the fibre (@fig:rfr-pulse c). The ray that goes far from the axis has the longer path, but it goes through glass of lower index, where the light is faster. If the index falls with the square of the distance from the axis, the longer paths take almost the same time as the axis. With the best profile, the spread is smaller than in @eq:rfr-pulse-spread by a factor of about $8n_1/(n_1 - n_2)$ [@gloge1973]. For the indices of @ex:rfr-fibre-1km this factor is about 600.

The long links of the internet go further. Their fibres have a core only about \qty{9}{\micro m} across. In such a thin core the rays of this section are no longer a good model. The light travels in one pattern of the wave only. Then the paths of different length disappear. E4 treats the fibre as a guide for waves, and Chapter 13 finds the smaller spread that remains, because the index depends on the colour (@sec:lim-group).

## Losses

How far can the light go before it fades? The glass absorbs a little of it, and small changes of the density in the glass scatter a little out of the core. The loss is given in decibels: a power that falls from $P_\mathrm{in}$ to $P_\mathrm{out}$ has lost
$$ 10\log_{10}\frac{P_\mathrm{in}}{P_\mathrm{out}}\ \mathrm{dB} . $$ {#eq:rfr-db}
So 10 dB leaves one tenth of the power, 20 dB one hundredth and 30 dB one thousandth. The losses of the lengths of a link add in decibels, and the powers multiply.

In 1966 the glass fibres of the day lost most of their light within some metres, and no one used them for long links. Kao and Hockham argued that the loss came from impurities such as iron, not from the glass itself. Fibres of pure glass could lose less than 20 dB in each kilometre, enough for a link [@kao1966]. In 1970 a team at Corning reported a fibre of fused silica close to this target [@kapron1970]. The best fibres of today lose 0.14 dB in each kilometre at a wavelength of \qty{1560}{nm} in the infrared [@tamura2018]. Over \qty{100}{km} that is 14 dB, so 4 percent of the light arrives. Then an amplifier gives the signal its power back, and the light goes on.

::: check chk:rfr-fibres
1. Why does a fibre need a cladding, and why must the index of the cladding be lower than that of the core?
2. A fibre has $n_1 = 1.50$ and $n_2 = 1.48$. Find its numerical aperture and its acceptance angle.
3. Find the spread of a pulse in \qty{2.0}{km} of the fibre of @ex:rfr-fibre-1km.
4. A link has a loss of 25 dB. What fraction of the power arrives?
5. Why does a graded fibre spread a pulse less than a step-index fibre?
:::
