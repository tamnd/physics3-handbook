---
title: Solutions
---

## Check yourself

::: answer chk:mxr-ready
1. Along $x$ at a fixed $y$ the slope is $2xy^3$. Along $y$ at a fixed $x$ it is $3x^2y^2$.
2. $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$, by @eq:ent-fundamental.
3. $\Delta S = nR\ln 2 = 8.314 \times 0.693 = \qty{5.76}{J/K}$.
4. $C_p - C_V = 2R = \qty{16.6}{J/K}$.
5. $\mathrm{d}F = -S\,\mathrm{d}T - p\,\mathrm{d}V$, with $T$ and $V$. $\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p$, with $T$ and $p$.
:::

::: answer chk:mxr-derivatives
1. The energy of an ideal gas depends on $T$ only, so $(\partial U/\partial V)_T = 0$. Along an adiabat $\mathrm{d}U = -p\,\mathrm{d}V$, so $(\partial U/\partial V)_S = -p = -8.314 \times 400/0.020 = \qty{-1.66e5}{Pa}$, or \qty{-166}{J} for each litre.
2. $(\partial V/\partial p)_T = -nRT/p^2 = -V/p$, and $(\partial p/\partial V)_T = -nRT/V^2 = -p/V$. Each is the inverse of the other.
3. $\alpha_V = 1/T = \qty{2.86e-3}{K^{-1}}$ and $\kappa_T = 1/p = \qty{5.0e-6}{Pa^{-1}}$.
4. The pressure falls, since $(\partial p/\partial T)_V = \alpha_V/\kappa_T$ is negative. The water would shrink if it could, so the walls push on it less.
:::

::: answer chk:mxr-relations
1. $\partial z/\partial x = \sin y$, whose slope along $y$ is $\cos y$. $\partial z/\partial y = x\cos y$, whose slope along $x$ is $\cos y$. The two agree.
2. From $\mathrm{d}H = T\,\mathrm{d}S + V\,\mathrm{d}p$, $T = (\partial H/\partial S)_p$ and $V = (\partial H/\partial p)_S$. The mixed second derivatives of $H$ are equal, so $(\partial T/\partial p)_S = (\partial V/\partial S)_p$.
3. The corners $V$, $T$, $p$ lie in a row, and the fourth corner is $S$. The partner is $(\partial S/\partial p)_T$. $V$ and $S$ share a side, so the sign is minus: $(\partial V/\partial T)_p = -(\partial S/\partial p)_T$.
4. $(\partial V/\partial T)_p = nR/p = 2 \times 8.314/(1.0 \times 10^5) = \qty{1.66e-4}{m^3/K}$. From the entropy of an ideal gas, $(\partial S/\partial p)_T = -nR/p = \qty{-1.66e-4}{J/(K.Pa)}$. The two agree with the minus sign.
:::

::: answer chk:mxr-uses
1. $(\partial S/\partial p)_T = -V\alpha_V = -1.0 \times 10^{-4} \times 3.6 \times 10^{-5} = \qty{-3.6e-9}{J/(K.Pa)}$.
2. Its $\alpha_V$ is negative, so by @eq:mxr-ds-dp its entropy rises when it is squeezed. To keep its temperature, it takes the heat $T\,\mathrm{d}S$ from the bath.
3. With $\alpha_V = 1/T$ and $\kappa_T = 1/p$, $TV\alpha_V^2/\kappa_T = TVp/T^2 = pV/T = nR$.
4. $(\partial p/\partial T)_V = g(V)$, so $T(\partial p/\partial T)_V - p = Tg - Tg = 0$.
:::

::: answer chk:mxr-rubber
1. $2.00 \times 320/290 = \qty{2.21}{N}$.
2. By @eq:mxr-band-maxwell, $(\partial S/\partial L)_T = -(\partial f/\partial T)_L = -f/T = -2.00/290 = \qty{-6.90e-3}{J/(K.m)}$.
3. $1.5^2/2 + 1/1.5 - 1.5 = 0.292$, so $W/V_0 = 0.40 \times 10^6 \times 0.292 = \qty{1.17e5}{J/m^3}$.
4. Its entropy falls as it stretches, since $(\partial S/\partial L)_T < 0$. At a fixed temperature it can lose that entropy only as heat. Its energy does not change, so the heat equals the work of the hand.
:::

::: answer chk:mxr-rubber-lab
1. The probe needs about \qty{8}{s} to follow the band, and in that time the band has started to lose its warmth to the air. The probe and the rings also take a little of the heat.
2. $\lambda = 17.3/9.0 = 1.922$, so $\lambda - \lambda^{-2} = 1.652$ and $\mu = 4.90/(7.0 \times 10^{-6} \times 1.652) = \qty{0.424}{MPa}$.
3. The natural length grows as the rubber warms. With the cold length the stretch comes out too large at the warm readings, so $\mu$ comes out too small there. The line is then less steep and meets zero below \qty{0}{K}.
4. Friction makes heat whichever way the band moves. It would have warmed the band on the release too.
:::

## Exercises

::: answer exr:mxr-cyclic-gas
(a) $nR/(V - nb)$, $-nRT/(V - nb)^2$ and $(V - nb)/T$. (b) The product is $-1$. (c) $\alpha_V = (V - nb)/(VT)$ and $\kappa_T = (V - nb)/(pV)$.
:::

::: solution exr:mxr-cyclic-gas
(a) At a fixed $V$, $p$ is proportional to $T$, so $(\partial p/\partial T)_V = nR/(V - nb)$. At a fixed $T$, $(\partial p/\partial V)_T = -nRT/(V - nb)^2$. At a fixed $p$, $V = nb + nRT/p$, so $(\partial V/\partial T)_p = nR/p = (V - nb)/T$.

(b) With $x = p$, $y = V$ and $z = T$, @eq:mxr-cyclic needs $(\partial p/\partial V)_T(\partial V/\partial T)_p(\partial T/\partial p)_V$. The last factor is $(V - nb)/(nR)$ by @eq:mxr-reciprocal. The product is
$$ -\frac{nRT}{(V - nb)^2} \cdot \frac{V - nb}{T} \cdot \frac{V - nb}{nR} = -1 . $$

(c) $\alpha_V = (V - nb)/(VT)$. With $(\partial V/\partial p)_T = -(V - nb)^2/(nRT) = -(V - nb)/p$, $\kappa_T = (V - nb)/(pV)$. As $b$ tends to zero, $(V - nb)/V$ tends to 1, and they tend to $1/T$ and $1/p$.
:::

::: answer exr:mxr-gas-water
(a) $\alpha_V = \qty{3.35e-3}{K^{-1}}$, $\kappa_T = \qty{1.0e-5}{Pa^{-1}}$. (b) About 13 times and 22000 times. (c) The ratio of the compressibilities.
:::

::: solution exr:mxr-gas-water
(a) For an ideal gas $\alpha_V = 1/T = 1/298.15 = \qty{3.35e-3}{K^{-1}}$ and $\kappa_T = 1/p = \qty{1.0e-5}{Pa^{-1}}$.

(b) Against water, $3.35 \times 10^{-3}/(2.57 \times 10^{-4}) = 13.0$ and $1.0 \times 10^{-5}/(4.52 \times 10^{-10}) = 22000$.

(c) The rise of the pressure in a sealed bottle is $\alpha_V/\kappa_T$, as in @ex:mxr-vessel. Air expands 13 times more, but it is 22000 times easier to squeeze. So its pressure rises by 335 pascals for each kelvin, and that of water by \qty{5.69e5}{Pa}.
:::

::: answer exr:mxr-mercury
(a) \qty{4.5e6}{Pa/K}, about \qty{45}{bar/K}. (b) \qty{3.9e6}{Pa/K}. (c) About \qty{390}{bar}.
:::

::: solution exr:mxr-mercury
(a) As in @ex:mxr-vessel, $(\partial p/\partial T)_V = \alpha_V/\kappa_T = 1.81 \times 10^{-4}/(4.0 \times 10^{-11}) = \qty{4.5e6}{Pa/K}$.

(b) The mercury must now fill a space that grows by $\alpha_\mathrm{g}\,\mathrm{d}T$ of itself. Its own change $\alpha_V\,\mathrm{d}T - \kappa_T\,\mathrm{d}p$ must equal that, so
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{\alpha_V - \alpha_\mathrm{g}}{\kappa_T} = \frac{1.81 \times 10^{-4} - 2.6 \times 10^{-5}}{4.0 \times 10^{-11}} = \qty{3.9e6}{Pa/K} . $$

(c) After \qty{10}{K}, $3.9 \times 10^7$ pascals, or about \qty{390}{bar}. The thin glass would crack long before. The space above the mercury, empty or filled with a gas, lets the mercury rise without a large pressure.
:::

::: answer exr:mxr-enthalpy
(a) $(\partial T/\partial p)_S = (\partial V/\partial S)_p$. (b) $TV\alpha_V/C_p$. (c) \qty{8.57e-4}{K/Pa}.
:::

::: solution exr:mxr-enthalpy
(a) $\mathrm{d}H = T\,\mathrm{d}S + V\,\mathrm{d}p$ gives $T = (\partial H/\partial S)_p$ and $V = (\partial H/\partial p)_S$. The slope of $T$ along $p$ and the slope of $V$ along $S$ are the two mixed second derivatives of $H$. They are equal by @eq:mxr-mixed.

(b) At a fixed pressure, $(\partial V/\partial T)_p = V\alpha_V$ and $(\partial S/\partial T)_p = C_p/T$. Their ratio is $TV\alpha_V/C_p$, which is @eq:mxr-dt-dp.

(c) For an ideal gas $V\alpha_V = V/T$, so $(\partial T/\partial p)_S = V/C_p = RT/(pC_p) = 2T/(7p) = 2 \times 300/(7 \times 1.0 \times 10^5) = \qty{8.57e-4}{K/Pa}$. A rise of \qty{1}{kPa} at a fixed entropy warms the gas by \qty{0.86}{K}. The same follows from $T \propto p^{2/7}$ along the adiabat.
:::

::: answer exr:mxr-square-read
(a) $(\partial S/\partial V)_T = (\partial p/\partial T)_V$. (b) $(\partial S/\partial p)_T = -(\partial V/\partial T)_p$. (c) Their right sides change the temperature at a fixed volume or pressure, which a bench can measure.
:::

::: solution exr:mxr-square-read
(a) The corners $S$, $V$, $T$ lie in a row, and the fourth corner is $p$. The partner of $(\partial S/\partial V)_T$ is $(\partial p/\partial T)_V$. $S$ and $p$ share the bottom edge, so the sign is plus. The shared edge $V$ to $T$ carries $F$.

(b) The corners $S$, $p$, $T$ lie in a row, and the fourth corner is $V$. The partner of $(\partial S/\partial p)_T$ is $(\partial V/\partial T)_p$. $S$ and $V$ share a side, so the sign is minus. The shared edge $p$ to $T$ carries $G$.

(c) Both left sides are slopes of the entropy at a fixed temperature, which no meter shows. Both right sides change the temperature at a fixed volume or a fixed pressure. A thermometer, a pressure gauge and a scale for the volume measure them on a bench.
:::

::: answer exr:mxr-wrong-sign
(a) $-nR/p$. (b) $+nR/p$, the opposite sign. (c) It gives out heat.
:::

::: solution exr:mxr-wrong-sign
(a) At a fixed $T$, only $-nR\ln p$ changes, so $(\partial S/\partial p)_T = -nR/p$.

(b) From $V = nRT/p$, $(\partial V/\partial T)_p = nR/p$. This equals $-(\partial S/\partial p)_T$, as @eq:mxr-maxwell-ft says, and not $+(\partial S/\partial p)_T$.

(c) A gas squeezed at a fixed temperature gets work, and its energy does not change. So it gives out as much heat as it gets work, and its entropy falls. The slope of $S$ along $p$ must be negative, while $V$ grows with $T$.
:::

::: answer exr:mxr-cold-water
(a) $\Delta S = \qty{+0.327}{J/K}$, and it takes in \qty{90}{J}. (b) It cools by \qty{0.021}{K}. (c) Both signs are opposite to those at \qty{25}{°C}.
:::

::: solution exr:mxr-cold-water
(a) $V = 1/999.943 = \qty{1.0001e-3}{m^3}$, so $V\alpha_V = \qty{-3.27e-8}{m^3/K}$. By @eq:mxr-ds-dp, $\Delta S = -V\alpha_V\,\Delta p = 3.27 \times 10^{-8} \times 1.00 \times 10^7 = \qty{0.327}{J/K}$. The water takes in $275.15 \times 0.327 = \qty{90}{J}$ from the bath.

(b) By @eq:mxr-dt-dp, $\Delta T = TV\alpha_V\,\Delta p/c_p = 275.15 \times (-3.27 \times 10^{-8}) \times 10^7/4213 = \qty{-0.021}{K}$.

(c) At \qty{25}{°C} the water lost \qty{2.58}{J/K} and warmed by \qty{0.18}{K}. At \qty{2}{°C} it gains entropy and cools, since its $\alpha_V$ has the other sign. Both effects are smaller, since $|\alpha_V|$ is eight times smaller.
:::

::: answer exr:mxr-deep-squeeze
(a) About \qty{0.7}{K}. (b) To remove the warming that the squeeze of the depth causes.
:::

::: solution exr:mxr-deep-squeeze
(a) With $(\partial T/\partial p)_S = \qty{1.84e-8}{K/Pa}$ and a rise of about \qty{3.99e7}{Pa}, the warming is $1.84 \times 10^{-8} \times 3.99 \times 10^7 = \qty{0.73}{K}$. The expansivity changes with the pressure and the salt of the sea, so take it as about \qty{0.7}{K}.

(b) Water that sinks without any heat warms by the squeeze only. Two deep waters are the same water only if they reach the same temperature when brought back to the surface without heat. Oceanographers call that corrected value the potential temperature.
:::

::: answer exr:mxr-aluminium
(a) \qty{40.2}{J/(kg.K)}. (b) \qty{4.5}{\%}, more than the \qty{2.9}{\%} of copper.
:::

::: solution exr:mxr-aluminium
(a) $\alpha_V = 3\alpha_L = \qty{6.93e-5}{K^{-1}}$. By @eq:mxr-cp-cv for one kilogram,
$$ c_p - c_V = \frac{298.15 \times (6.93 \times 10^{-5})^2}{2700 \times 1.32 \times 10^{-11}} = \qty{40.2}{J/(kg.K)} . $$
(b) $40.2/897 = 0.045$, or \qty{4.5}{\%}. Aluminium expands more than copper and is easier to squeeze. Its expansivity enters squared, so the gap grows more than the share of $c_p$.
:::

::: answer exr:mxr-vdw-energy
(a) $an^2/V^2$. (b) $U = C_V T - an^2/V$ plus a constant. (c) \qty{182}{J}.
:::

::: hint exr:mxr-vdw-energy
Find $(\partial p/\partial T)_V$ first; the term with $a$ holds no $T$. For (b), write $\mathrm{d}U = C_V\,\mathrm{d}T + (\partial U/\partial V)_T\,\mathrm{d}V$ and add up each part. For (c), the change is $an^2(1/V_1 - 1/V_2)$ with the volumes in cubic metres.
:::

::: answer exr:mxr-hot-water
(a) \qty{1.39e6}{Pa/K} and \qty{4.91e8}{Pa}. (b) About 2.9 times larger. (c) \qty{324.0}{J/(kg.K)}, against \qty{323.91}{J/(kg.K)}.
:::

::: solution exr:mxr-hot-water
(a) $(\partial p/\partial T)_V = \alpha_V/\kappa_T = 6.414 \times 10^{-4}/(4.614 \times 10^{-10}) = \qty{1.39e6}{Pa/K}$. By @eq:mxr-energy, $(\partial U/\partial V)_T = 353.15 \times 1.390 \times 10^6 - 1.01 \times 10^5 = \qty{4.91e8}{Pa}$.

(b) $4.91 \times 10^8/(1.70 \times 10^8) = 2.9$. The warmer water expands more for each kelvin, while its compressibility is about the same.

(c) $c_p - c_V = 353.15 \times (6.414 \times 10^{-4})^2/(971.79 \times 4.614 \times 10^{-10}) = \qty{324.0}{J/(kg.K)}$. The WebBook gives $4196.75 - 3872.84 = \qty{323.91}{J/(kg.K)}$, within \qty{0.04}{\%}. At \qty{80}{°C} the gap is \qty{8}{\%} of $c_p$, against \qty{1}{\%} at \qty{25}{°C}.
:::

::: answer exr:mxr-band-heat
(a) \qty{4.90}{N}. (b) \qty{0.252}{J}. (c) \qty{0.252}{J}, and $\Delta S = \qty{-8.5e-4}{J/K}$.
:::

::: solution exr:mxr-band-heat
(a) By @eq:mxr-band-law, $f = 0.40 \times 10^6 \times 7.0 \times 10^{-6} \times (2 - 0.25) = \qty{4.90}{N}$.

(b) $V_0 = 7.0 \times 10^{-6} \times 0.090 = \qty{6.3e-7}{m^3}$. By @eq:mxr-band-work the bracket is 1.0, so $W = 0.40 \times 10^6 \times 6.3 \times 10^{-7} = \qty{0.252}{J}$.

(c) With $\Delta U = 0$, the first law gives $Q = -W$: the band gives \qty{0.252}{J} to the air. Its entropy changes by $-0.252/295 = \qty{-8.5e-4}{J/K}$.
:::

::: answer exr:mxr-steel-wire
(a) $\mathrm{d}T = -T\alpha_L\,\mathrm{d}\sigma/(\rho c)$. (b) It cools by \qty{0.20}{K}. (c) The opposite sign to rubber, and a similar size, for a stress near 300 times larger.
:::

::: hint exr:mxr-steel-wire
Use $(\partial T/\partial L)_S = (T/C_L)(\partial f/\partial T)_L$ from @sec:mxr-rubber, with $C_L = \rho c A L$. A stretch $\mathrm{d}L$ raises the stress by $\mathrm{d}\sigma = E\,\mathrm{d}L/L$. The stress of the band of @ex:mxr-band-twice is $\mu(\lambda - \lambda^{-2})$.
:::

::: answer exr:mxr-chain-four
(a) $\Omega = 1, 4, 6, 4, 1$ for $L = -4b, -2b, 0, 2b, 4b$. (b) $-0.405$ and $-1.79$. (c) The approximation gives $-0.5$.
:::

::: solution exr:mxr-chain-four
(a) With $n$ links to the right, $L = (2n - 4)b$ and $\Omega = 4!/(n!\,(4 - n)!)$. For $n = 0$ to 4 this gives 1, 4, 6, 4 and 1 shapes, 16 in all.

(b) $\Delta S/k_\mathrm{B} = \ln(4/6) = -0.405$ to $L = 2b$, and $\ln(1/6) = -1.79$ to $L = 4b$.

(c) @der:mxr-chain gives $-L^2/(2Nb^2) = -4/8 = -0.5$ for $L = 2b$. The approximation needs $m$ much smaller than $N$, and a chain of four links is too short for it.
:::

::: answer exr:mxr-lab-ratio
(a) \qty{0.435}{MPa}. (b) \qty{9.06}{cm} and \qty{0.440}{MPa}. (c) 1.088 and 1.099, against 1.102.
:::

::: solution exr:mxr-lab-ratio
(a) $\lambda = 17.0/9.0 = 1.889$, so $\lambda - \lambda^{-2} = 1.609$ and $\mu = 4.90/(7.0 \times 10^{-6} \times 1.609) = \qty{0.435}{MPa}$.

(b) The natural length is $9.0 \times (1 + 2.2 \times 10^{-4} \times 30) = \qty{9.06}{cm}$. Then $\lambda = 1.877$, $\lambda - \lambda^{-2} = 1.593$ and $\mu = \qty{0.440}{MPa}$.

(c) Against \qty{0.400}{MPa} at \qty{22}{°C}, the ratios are $0.435/0.400 = 1.088$ and $0.440/0.400 = 1.099$. The absolute temperatures give $325.15/295.15 = 1.102$. With the warm natural length the stiffness follows $T$ closely.
:::
