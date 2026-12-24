---
title: The rubber band
---

Why does a stretched band warm when nothing rubs it? A band is a thermodynamic system like a gas, with a length in place of a volume. The relations of @sec:mxr-relations carry over to it, and they turn the warmth into a fact about its tension.

## The band as a system

Let a band of length $L$ pull with the tension $f$. To stretch it by $\mathrm{d}L$, the hand does the work $f\,\mathrm{d}L$ on it. A gas takes the work $-p\,\mathrm{d}V$, with a minus sign, since it pushes outwards where the band pulls inwards. Rubber keeps its volume as it stretches, so the work of the air on it is small and we leave it out. The fundamental equation @eq:ent-fundamental becomes
$$ \mathrm{d}U = T\,\mathrm{d}S + f\,\mathrm{d}L . $$ {#eq:mxr-band-du}
The Helmholtz energy $F = U - TS$ of @eq:fre-helmholtz then changes by
$$ \mathrm{d}F = -S\,\mathrm{d}T + f\,\mathrm{d}L , $$ {#eq:mxr-band-df}
which is @eq:fre-df with $f$ in place of $-p$ and $L$ in place of $V$. The mixed second derivatives of $F$ are equal, as in @der:mxr-maxwell, so
$$ \left(\frac{\partial S}{\partial L}\right)_T = -\left(\frac{\partial f}{\partial T}\right)_L . $$ {#eq:mxr-band-maxwell}
The right side is a measurement on a bench: hold the band at a fixed length, warm it and read the tension. The left side is the entropy that the band gains as it is stretched at a fixed temperature, and no meter shows it.

Divide @eq:mxr-band-du by $\mathrm{d}L$ at a fixed temperature, and replace the slope of the entropy with @eq:mxr-band-maxwell:
$$ f = \left(\frac{\partial U}{\partial L}\right)_T + T\left(\frac{\partial f}{\partial T}\right)_L . $$ {#eq:mxr-band-f}
This is the energy equation @eq:mxr-energy of the band. The tension has two parts. The first comes from the energy, as when the bonds between the atoms of a steel spring are stretched, and the second from the entropy.

## A tension that grows with the temperature

Hold a band of natural rubber at a fixed length, stretched by more than about \qty{10}{\%}, and warm it. Its tension rises in proportion to the absolute temperature, as Meyer and Ferri found in 1935 [@meyer1935; @anthony1942]. @fig:mxr-band-tension draws this law for three stretches, and each line, carried down, passes near the origin.

::: figure fig:mxr-band-tension {fig=t1-11-band-tension width=0.8}
The tension for each square metre of the unstretched cross-section against the temperature, for a band held at 1.5, 2 and 3 times its length. Model of @eq:mxr-band-law with $\mu = \qty{0.40}{MPa}$ at \qty{295}{K}. The solid lines cover the range of a room and a hair dryer, and the dashed lines carry them to \qty{0}{K}.
:::

If $f$ is proportional to $T$ at a fixed $L$, then $T(\partial f/\partial T)_L = f$. By @eq:mxr-band-f the energy part is then zero, $(\partial U/\partial L)_T = 0$. The whole pull of the band comes from its entropy, and this is called **entropic elasticity**. The Maxwell relation then gives
$$ \left(\frac{\partial S}{\partial L}\right)_T = -\frac{f}{T} < 0 . $$
Stretching the band lowers its entropy. Held at a fixed temperature, a stretched band must give its entropy to the air as heat. A steel spring works the other way: its pull comes from the energy of its bonds, which grows as they stretch.

## Why the entropy falls

Rubber is made of long chain molecules, cross-linked at a few points into a net. Each chain can bend at each of its thousands of bonds, so the heat shakes it into any of a huge number of shapes. A short distance between the two ends of a chain allows far more shapes than a long one. @fig:mxr-chain shows this for a toy chain of 20 links.

::: figure fig:mxr-chain {fig=t1-11-chain width=1 interactive=mxr-chain}
A toy chain of 20 links, each pointing to the right or the left. The links are drawn a little apart from each other so that each one shows. (a) A coiled shape with 10 links each way, so its ends meet. (b) A stretched shape with 16 links to the right. (c) The number of shapes $\Omega$ with $n$ links to the right. It falls from 184756 at $n = 10$ to 1 at $n = 20$.
:::

::: derivation der:mxr-chain (The tension of a chain)
Take a chain of $N$ links of length $b$, each pointing along $+x$ or $-x$. With $n$ links along $+x$, the ends lie apart by
$$ L = nb - (N - n)b = (2n - N)b . $$
The number of ways to choose which $n$ links point along $+x$ is
$$ \Omega(n) = \frac{N!}{n!\,(N - n)!} . $$
Let $n = N/2 + m$, so that $L = 2mb$. Going from $n - 1$ to $n$ multiplies $\Omega$ by $(N - n + 1)/n$. For $n = N/2 + j$, that factor is
$$ \frac{N/2 - j + 1}{N/2 + j} \approx 1 - \frac{2j - 1}{N/2} , $$
when $j$ is much smaller than $N$. With $\ln(1 - u) \approx -u$ for small $u$, the logarithm of the factor is $-2(2j - 1)/N$. Add the steps from $j = 1$ to $j = m$. The odd numbers $1 + 3 + \dots + (2m - 1)$ add up to $m^2$, so
$$ \ln \Omega = \ln \Omega_0 - \frac{2m^2}{N} = \ln \Omega_0 - \frac{L^2}{2Nb^2} , $$
where $\Omega_0$ is the count at $L = 0$. Chapter 14 shows that the entropy is $S = k_\mathrm{B} \ln \Omega$, where $k_\mathrm{B}$ is the Boltzmann constant, and we borrow it here:
$$ S = S_0 - \frac{k_\mathrm{B} L^2}{2Nb^2} . $$
The links turn freely, so the energy does not depend on $L$. By @eq:mxr-band-df, $f = (\partial F/\partial L)_T$, and with $F = U - TS$,
$$ f = -T\left(\frac{\partial S}{\partial L}\right)_T = \frac{k_\mathrm{B} T L}{N b^2} . $$ {#eq:mxr-chain-f}
:::

::: lean der:mxr-chain
Lean checks four steps of this derivation: the length of the chain, the factor $(N - n + 1)/n$ for one more link, the sum of the small steps, and the slope of $S(L)$. The entropy $S = k_\mathrm{B}\ln\Omega$ and the short form of the logarithm for a long chain are not proved in Lean.
:::

The chain pulls like a spring, in proportion to the stretch, but its stiffness grows with the temperature. Check the Maxwell relation @eq:mxr-band-maxwell: the slope of the entropy is $-k_\mathrm{B}L/(Nb^2)$, and $-(\partial f/\partial T)_L$ is the same. The approximation holds well even for a short chain. For $N = 20$ and $n = 15$, the exact count gives $\ln(15504/184756) = -2.48$, against $-2m^2/N = -2.50$.

A chain does not pull because its links attract. It pulls because the heat shakes it, and a shaken chain is far more likely to be found coiled than straight. A hotter chain is shaken harder, so it pulls harder. The gas of @sec:ent-changes is the same at heart. It pushes because its molecules have more room in a larger volume, and its pressure grows with $T$ at a fixed volume.

## The warming of a fast stretch

A fast stretch leaves no time for heat to flow, so the entropy of the band stays fixed. The cyclic rule @eq:mxr-cyclic, with $C_L = T(\partial S/\partial T)_L$ the heat capacity of the band at a fixed length, gives
$$ \left(\frac{\partial T}{\partial L}\right)_S = -\frac{(\partial S/\partial L)_T}{(\partial S/\partial T)_L} = \frac{T}{C_L}\left(\frac{\partial f}{\partial T}\right)_L . $$
For a band whose tension grows as $T$, this is $f/C_L$, so $C_L\,\mathrm{d}T = f\,\mathrm{d}L$. All the work of the hand warms the band: it has no other place to go, since the energy does not depend on the length.

A real band stretches far, and its tension is not proportional to $L$. A net of chains that keeps its volume gives the law
$$ f = \mu A_0 \left(\lambda - \frac{1}{\lambda^2}\right) , \qquad \lambda = \frac{L}{L_0} , $$ {#eq:mxr-band-law}
where $L_0$ and $A_0$ are the length and the cross-section of the unstretched band. The shear modulus $\mu$ grows in proportion to $T$, and the rubber of Treloar had $\mu$ near \qty{0.4}{MPa} [@treloar1944]. The work to stretch the band from $L_0$ to $\lambda L_0$ is $\int f\,\mathrm{d}L$ with $\mathrm{d}L = L_0\,\mathrm{d}\lambda$. For each unit of the volume $V_0 = A_0 L_0$, it is
$$ \frac{W}{V_0} = \mu \int_1^\lambda \left(\lambda' - \frac{1}{\lambda'^2}\right) \mathrm{d}\lambda' = \mu\left(\frac{\lambda^2}{2} + \frac{1}{\lambda} - \frac{3}{2}\right) . $$ {#eq:mxr-band-work}

::: example ex:mxr-band-twice (A band stretched to twice its length)
A band of natural rubber at \qty{295}{K} is stretched fast to twice its length. Take $\mu = \qty{0.40}{MPa}$, a density of \qty{920}{kg/m^3}, and the specific heat of \qty{1880}{J/(kg.K)} at \qty{298}{K} [@bekkedahl1935]. Find its warming, and repeat for four times its length.

*Solve.* By @eq:mxr-band-work with $\lambda = 2$,
$$ \frac{W}{V_0} = 0.40 \times 10^6 \times \left(2 + 0.5 - 1.5\right) = \qty{0.40e6}{J/m^3} . $$
Each cubic metre of rubber has the heat capacity $\rho c = 920 \times 1880 = \qty{1.73e6}{J/(m^3 K)}$. All the work warms the band, so
$$ \Delta T = \frac{0.40 \times 10^6}{1.73 \times 10^6} = \qty{0.23}{K} . $$
For $\lambda = 4$, the bracket is $8 + 0.25 - 1.5 = 6.75$, so $W/V_0 = \qty{2.70e6}{J/m^3}$ and $\Delta T = \qty{1.56}{K}$.

*Check.* The lips sense a change of about a kelvin. A band stretched to twice its length feels barely warm, and one stretched four times feels warm, which fits the opening experiment of @fig:mxr-opening.
:::

@fig:mxr-band-warming draws the warming against the stretch. It rises slowly at first and then steeply, as the square of $\lambda$. Beyond about four times its length, natural rubber starts to crystallise, and the heat that this gives off warms it still more than the model. On release the band does the reverse: its entropy is fixed, its tension does the work on the hand, and it cools by the same amount.

::: figure fig:mxr-band-warming {fig=t1-11-band-warming width=0.8 interactive=mxr-band}
The warming of a band of natural rubber stretched fast from its natural length to $\lambda$ times that length, from @eq:mxr-band-work with $\mu = \qty{0.40}{MPa}$ and $\rho c = \qty{1.73e6}{J/(m^3 K)}$. Model. The dots mark \qty{0.23}{K} at $\lambda = 2$ and \qty{1.56}{K} at $\lambda = 4$.
:::

## The band that shortens when heated

Now the answer to the Predict question: the bottle pulls with a fixed force. If the band is warmed, $\mu$ grows with $T$, so the band needs a smaller $\lambda - \lambda^{-2}$ to pull the same force. The band shortens, and the bottle rises. John Gough found this in 1805, with a strip of rubber and a weight [@gough1805]. He also felt the warmth of a fast stretch on his lips, as in the opening. Joule measured both effects with care in 1859 [@joule1859].

A wire of steel behaves the other way: held at a fixed length and warmed, it tries to expand, so its tension falls. By @eq:mxr-band-maxwell its entropy then rises as it is stretched, and a fast stretch cools it. Rubber itself does both. Stretched by less than about \qty{10}{\%}, it behaves like the wire, since its ordinary thermal expansion beats the pull of its chains [@anthony1942].

::: check chk:mxr-rubber
1. A band held at a fixed length pulls with \qty{2.00}{N} at \qty{290}{K}. Its tension is proportional to $T$. Find its tension at \qty{320}{K}.
2. For the band of question 1 at \qty{290}{K}, find $(\partial S/\partial L)_T$.
3. Use @eq:mxr-band-work to find the work per cubic metre to stretch a band to 1.5 times its length, with $\mu = \qty{0.40}{MPa}$.
4. Why must a band give heat to the air while it is stretched slowly at a fixed temperature?
:::
