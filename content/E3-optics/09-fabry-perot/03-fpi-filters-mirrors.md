---
title: Filters and mirrors
---

An etalon needs mirrors that reflect well and absorb little. A silver mirror absorbs a few percent at each bounce, and aluminium reflects only about 92 percent of visible light. @sec:fpi-many-beams showed that this loss sets a limit on the peak. Glass and titanium dioxide absorb almost nothing, but a bare face of either reflects only a few percent. How can a pile of clear layers reflect more than any metal? The answer is the many beams again, this time all in step.

## The quarter-wave stack

Lay thin films one on another, with a high index $n_\mathrm{H}$ and a low index $n_\mathrm{L}$ in turn. Make each film a quarter of a wavelength thick in its own material, as in @eq:ifr-quarter-wave,
$$ d_\mathrm{H} = \frac{\lambda_0}{4n_\mathrm{H}} , \qquad d_\mathrm{L} = \frac{\lambda_0}{4n_\mathrm{L}} , $$ {#eq:fpi-layers}
where $\lambda_0$ is the wavelength in vacuum for which the stack is made. Such a pile is a quarter-wave stack (@fig:fpi-stack (a)).

Follow the light reflected at each boundary, at the wavelength $\lambda_0$. At the front face the light goes from air into the high index, so its reflection turns over, a half turn of phase. At the next face it goes from high to low, and the reflection does not turn over. But this light has crossed the first film twice, a path of half a wave, which is also a half turn. So the second reflection leaves in step with the first.

The third face goes from low to high, so its reflection turns over. Its light has crossed two films twice, a whole wave, and a whole turn changes nothing. So it too leaves with a half turn, in step with the others. Every boundary works in the same way. All the reflected beams add, and a stack with enough layers reflects nearly all the light.

::: figure fig:fpi-stack {fig=e3-09-stack width=1}
A quarter-wave stack of titanium dioxide, $n_\mathrm{H} = 2.35$, and silica, $n_\mathrm{L} = 1.46$, on glass with $n_\mathrm{s} = 1.52$, made for $\lambda_0 = \qty{550}{nm}$. (a) The layers, \qty{58.5}{nm} and \qty{94.2}{nm} thick. The beams reflected at all the boundaries leave in step. (b) The reflectance at \qty{550}{nm} against the number of pairs $N$. Bare glass reflects 0.043, and 1, 2, 5 and 10 pairs reflect 0.354, 0.675, 0.978 and 0.9998.
:::

A sum of many beams needs care, since each beam also bounces back and forth inside the stack. A neat way to keep track of all the bounces follows.

::: derivation der:fpi-quarter (The reflectance of a quarter-wave stack)
Take the light along the normal. At any plane in the stack, the total field is $E$ and the magnetic field is $B$, both along the plane. Write their ratio as $y = cB/E$.

A wave that moves forward in a material of index $n$ has $cB = nE$, as in @sec:frs-boundary. A wave that moves backward has $cB = -nE$, since its magnetic field points the other way. So in glass with only a transmitted wave, $y = n_\mathrm{s}$.

Now take the front face, with air in front of it. There the incident field $E_\mathrm{i}$ and the reflected field $E_\mathrm{r}$ add, so $E = E_\mathrm{i} + E_\mathrm{r}$ and $cB = E_\mathrm{i} - E_\mathrm{r}$. Both $E$ and $B$ along the face are the same on its two sides (@eq:frs-boundary). So their ratio $y$ right behind the face also holds right in front of it. Then $y = (E_\mathrm{i} - E_\mathrm{r})/(E_\mathrm{i} + E_\mathrm{r})$, which solves to
$$ r = \frac{E_\mathrm{r}}{E_\mathrm{i}} = \frac{1 - y}{1 + y} . $$
This is the reflection of a bare face of index $y$. So whatever lies behind the face, it reflects like one surface of index $y$.

Next take one film of index $n$ and thickness $\lambda_0/(4n)$. Inside it a forward wave $a$ and a backward wave $b$ run. Measure the phase from the front of the film. At the front, $E = a + b$ and $cB = n(a - b)$. Across the film each wave gains a quarter turn, the factor $e^{i\pi/2} = i$ forward and $-i$ backward. So at the back, $E = i(a - b)$ and $cB = in(a + b)$.

Compare the two faces. The field $E$ at the back is $i/n$ times $cB$ at the front. The field $cB$ at the back is $in$ times $E$ at the front. So the ratios obey
$$ y_\text{front} = \frac{n^2}{y_\text{back}} . $$ {#eq:fpi-quarter-rule}
A quarter-wave film turns the value $y$ behind it into $n^2/y$.

Build the stack from the glass outward. The glass gives $y = n_\mathrm{s}$. A film L turns it into $n_\mathrm{L}^2/n_\mathrm{s}$, and a film H on top turns this into $n_\mathrm{H}^2 n_\mathrm{s}/n_\mathrm{L}^2$. So each pair, with H on the outside, multiplies $y$ by $(n_\mathrm{H}/n_\mathrm{L})^2$. After $N$ pairs,
$$ Y_N = n_\mathrm{s}\left(\frac{n_\mathrm{H}}{n_\mathrm{L}}\right)^{2N} , \qquad R = \left(\frac{Y_N - 1}{Y_N + 1}\right)^2 . $$ {#eq:fpi-stack}
:::

One film of index $n_\mathrm{c}$ on glass gives $Y = n_\mathrm{c}^2/n_\mathrm{s}$. @eq:fpi-stack then gives back the reflectance of a coating, @eq:ifr-coating-r. A film of low index makes $Y$ close to 1, and the face reflects less. Films of high index outside make $Y$ large, and the face reflects more. Each pair raises $Y$ by the same factor, so $1 - R$, close to $4/Y_N$, falls by this factor with every pair.

::: example ex:fpi-ten-pairs (A mirror of ten pairs)
A stack of ten pairs of titanium dioxide, $n_\mathrm{H} = 2.35$, and silica, $n_\mathrm{L} = 1.46$, lies on glass with $n_\mathrm{s} = 1.52$. It is made for $\lambda_0 = \qty{550}{nm}$. Find the thickness of each film, the whole thickness of the stack, and the reflectance at \qty{550}{nm}.

*Estimate.* The ratio $n_\mathrm{H}/n_\mathrm{L}$ is about 1.6, and its square about 2.6. Twenty such factors give about $10^4$, so $1 - R$ is a few parts in $10^4$.

*Solution.* @eq:fpi-layers gives $d_\mathrm{H} = \qty{550}{nm}/(4 \times 2.35) = \qty{58.5}{nm}$ and $d_\mathrm{L} = \qty{550}{nm}/(4 \times 1.46) = \qty{94.2}{nm}$. The ten pairs are $10 \times \qty{152.7}{nm} = \qty{1.53}{\micro m}$ thick. The ratio is $2.35/1.46 = 1.6096$, and $1.6096^{20} = 13\,624$. So @eq:fpi-stack gives
$$ Y_{10} = 1.52 \times 13\,624 = 20\,708 , \qquad R = \left(\frac{20\,707}{20\,709}\right)^2 = 0.99981 . $$

*Check.* With $1 - R \approx 4/Y_{10} = 1.9 \times 10^{-4}$ the same value comes out. The mirror loses about two parts in ten thousand, forty times less than aluminium.
:::

@fig:fpi-stack (b) shows how fast the reflectance grows with the number of pairs. Two pairs already reflect two thirds of the light, and five pairs 97.8 percent. Such a stack is a **dielectric mirror**. The laser mirrors of a lab, and the mirrors of LIGO, are stacks of this kind.

## The stop band

The films are a quarter wave thick only at $\lambda_0$. At other wavelengths the reflected beams drift out of step, and the stack reflects less. A longer calculation, with the method of @der:fpi-quarter for films of any thickness, gives the width of the band of high reflectance. In frequency, its full width is
$$ \frac{\Delta\nu}{\nu_0} = \frac{4}{\pi}\arcsin\frac{n_\mathrm{H} - n_\mathrm{L}}{n_\mathrm{H} + n_\mathrm{L}} , $$ {#eq:fpi-stop-band}
where $\nu_0 = c/\lambda_0$. This band is the stop band (@fig:fpi-mirror).

For titanium dioxide and silica, the fraction under the arcsine is $0.89/3.81 = 0.234$. The arcsine is 0.236, so $\Delta\nu/\nu_0 = 0.300$. The band reaches from $0.85\,\nu_0$ to $1.15\,\nu_0$, which is from about 478 to \qty{647}{nm} for $\lambda_0 = \qty{550}{nm}$. More pairs make the edges of the band steeper, but they do not make it wider. Only a larger contrast of index does that.

::: figure fig:fpi-mirror {fig=e3-09-mirror width=1 interactive=fpi-stack}
The reflectance of quarter-wave stacks of titanium dioxide and silica on glass, made for \qty{550}{nm}, against the wavelength. The curves are computed for 2, 5 and 10 pairs. The shaded band is the stop band of @eq:fpi-stop-band, from 478 to \qty{647}{nm}. The dashed line is aluminium, near 0.92. In the moving figure the reader sets the number of pairs and the two indices.
:::

@fig:fpi-mirror shows the stop band. Over most of it, ten pairs reflect more than 99 percent. Outside it, the reflectance falls and swings up and down in side lobes. A green mirror of this kind lets red and blue light through. So a stack can split white light by colour, and it does so in many projectors and cameras.

## The interference filter

Put two dielectric mirrors face to face, with a clear spacer between them. This is an etalon built of films, with a gap only a wavelength or so thick. Such a stack is an **interference filter**. It passes a narrow band around one wavelength and reflects the rest.

@fig:fpi-filter (a) shows one design for \qty{532}{nm}, the green of many laser pointers. Each mirror has five pairs and one more film of high index, eleven films in all. Between them lies a spacer of silica half a wave thick. The whole filter has 23 films and is about \qty{1.8}{\micro m} thick.

The spacer has $2n_\mathrm{L}d = \lambda_0$, so the filter has a peak of order $m = 1$ at $\lambda_0$ (@eq:fpi-peaks). The two mirrors reflect about 99 percent, by @eq:fpi-stack. @eq:fpi-finesse then gives a finesse near 300. With @eq:fpi-resolving, the width of the peak is about $\lambda_0/(m\mathcal{F}) \approx \qty{1.7}{nm}$.

The full calculation in @fig:fpi-filter (b) gives a peak of 0.96 and a width of only \qty{0.74}{nm}. Why is it narrower than the estimate? The phase of the light reflected by a stack changes with the wavelength. This adds to the change of phase in the spacer, as a longer gap would. Our estimate treated the mirrors as thin, so it gives the right size but not the exact width.

::: figure fig:fpi-filter {fig=e3-09-filter width=1}
An interference filter for \qty{532}{nm}, computed for 23 films of titanium dioxide and silica on glass. (a) The design: two mirrors of eleven films each, and between them a spacer of silica half a wave thick. (b) The transmission from 420 to \qty{680}{nm}: one narrow peak in the stop band, and side lobes outside it. (c) The peak drawn wider: it passes 96 percent and is \qty{0.74}{nm} wide. The dashed peak is the same filter tilted by $10^\circ$, which moves it to \qty{529.1}{nm}.
:::

Outside the stop band the mirrors stop working, and the filter passes much light, as @fig:fpi-filter (b) shows. A real filter therefore has a second part that blocks these side bands. This is often a coloured glass, or a stack with a wide stop band.

The peak also moves with the angle. @eq:fpi-delta has the factor $\cos\theta$, so a slanted ray meets each film with a shorter phase. The peak moves to a shorter wavelength. A tilt of $10^\circ$ moves it by \qty{2.9}{nm}, four times its width. So a filter must face the beam squarely, and a small tilt can tune it.

## The colours of a beetle

Many beetles shine green or gold, and their colour changes as one turns them. Their shells contain no green pigment. Under an electron microscope the outer layer of the shell shows many thin layers, with slightly different indices in turn. Jewel beetles are a well studied case [@seago2009]. The colour comes from the reflections of a quarter-wave stack.

Take a simple model of ten pairs of layers, with the indices 1.7 and 1.5, made for \qty{530}{nm}. @eq:fpi-stack gives a reflectance of 0.81 at this wavelength. The contrast of index is small, so @eq:fpi-stop-band gives a narrow stop band, eight percent of the frequency. The computed peak in @fig:fpi-beetle (b) is \qty{70}{nm} wide, a pure green.

::: figure fig:fpi-beetle {fig=e3-09-beetle width=1}
The colour of a beetle as a quarter-wave stack. (a) A cut through the outer shell: thin layers of two indices in turn, on the darker body below. (b) The reflectance of a model of ten pairs with the indices 1.7 and 1.5 on 1.56, made for \qty{530}{nm}. Along the normal the peak is 0.81 at \qty{530}{nm} and \qty{70}{nm} wide. At $45^\circ$, for unpolarized light, the peak moves to \qty{475}{nm} and falls to 0.76.
:::

Seen at a slant, the layers act as the tilted filter does. At $45^\circ$ the model reflects most at \qty{475}{nm}, so the green turns blue. This change of colour with angle is called iridescence. It tells a stack from a pigment, whose colour stays the same at every angle. A pigment absorbs the colours it does not send back, while the stack passes them into the dark body beneath.

::: check chk:fpi-filters-mirrors
1. Find the thickness of a quarter-wave film of silica, $n = 1.46$, for the infrared light of \qty{1064}{nm}.
2. Find $Y_3$ and the reflectance of three pairs of titanium dioxide and silica on glass, with the indices of @ex:fpi-ten-pairs.
3. A dielectric mirror for \qty{550}{nm} reflects 99.98 percent of green light. Explain why it reflects much less of the light at \qty{750}{nm}.
4. An interference filter is tilted away from the beam. Does its peak move to a longer or a shorter wavelength?
5. Explain how one can tell the colour of a beetle shell from the colour of a green paint by turning both.
:::
