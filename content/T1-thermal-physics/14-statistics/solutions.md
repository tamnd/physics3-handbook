---
title: Solutions
---

## Check yourself

::: answer chk:stt-ready
1. $\ln(ab) = \ln a + \ln b$ and $\ln(a^N) = N\ln a$.
2. The mean kinetic energy of their flight, $\tfrac32k_\mathrm{B}T$ for each molecule.
3. By $R\ln 2 = \qty{5.76}{J/K}$.
4. Its entropy grew when it spread out. On the way back the entropy of an isolated system would have to fall, and the second law forbids that.
5. The slope is $2x(1 - x^2)e^{-x^2}$, so the peak is at $x = 1$.
:::

::: answer chk:stt-microstates
1. The head can be on the first, on the second or on the third coin. That makes three.
2. $10!/(3!\,7!) = 120$, and the chance is $120/1024 = 0.117$.
3. Here $s = 10$, so the factor is $e^{-2 \times 100/100} = e^{-2} = 0.135$. It is about seven times rarer.
4. It becomes ten times smaller, since $\sqrt{100} = 10$.
5. No. Each ticket is a single microstate, and all have the same chance. We only have a name for this one.
:::

::: answer chk:stt-boltzmann-entropy
1. $5 \times 8 = 40$, and $k_\mathrm{B}\ln 40 = k_\mathrm{B}\ln 5 + k_\mathrm{B}\ln 8$.
2. $\Omega = 5!/(4!\,1!) = 5$. The first oscillator holds 0, 1, 2, 3 or 4 quanta, and the second holds the rest.
3. By $3^N$, with $N$ the number of its molecules.
4. The slope $1/T$ is larger for A, so A is colder, and heat flows from B to A. In numbers, $1/T = k_\mathrm{B} \times \qty{5e20}{J^{-1}}$ gives \qty{145}{K} for A, and B has \qty{362}{K}.
5. At $q_\mathrm{A} = 120$. Each oscillator then has two quanta on average, in both solids.
:::

::: answer chk:stt-maxwell-boltzmann
1. $v_\mathrm{p} = \sqrt{2 \times 8.314 \times 300/0.03200} = \qty{395}{m/s}$ and $\bar{v} = 1.128 \times 395 = \qty{446}{m/s}$.
2. There is almost no room for slow velocities. The shell of radius $v$ has the volume $4\pi v^2\,\mathrm{d}v$, and it shrinks to nothing at $v = 0$.
3. The peak moves to twice the speed and gets half as high. The area stays 1.
4. \qty{844}{m/s} is $2v_\mathrm{p}$, so 4.6 % are faster. \qty{211}{m/s} is $0.5v_\mathrm{p}$, and $1 - 0.919 = 0.081$, or 8.1 %, are slower.
5. Nitrogen. Its molecules are heavier and slower, so their speeds share a smaller range. The area is the same, and the curve must be higher.
:::

## Exercises

::: answer exr:stt-six-coins
(a) 64. (b) 20 and 0.31. (c) 0.11.
:::

::: solution exr:stt-six-coins
(a) $2^6 = 64$.

(b) $\Omega = 6!/(3!\,3!) = 720/36 = 20$, and $P = 20/64 = 0.31$.

(c) Five heads can come in 6 ways and six heads in 1 way. The chance is $7/64 = 0.11$.
:::

::: answer exr:stt-dice
(a) 36. (b) 1, 6 and 4. The most likely sum is 7. (c) 25 microstates for 9, and 27 for 10.
:::

::: hint exr:stt-dice
For (c), give the three dice three colours. In how many ways can the numbers 1, 2, 6 lie on them? In how many ways can 3, 3, 3?
:::

::: solution exr:stt-dice
(a) $6 \times 6 = 36$.

(b) The sum 2 needs two ones, so $\Omega = 1$. The sum 7 can be 1 + 6, 2 + 5, 3 + 4 and the same three the other way round, so $\Omega = 6$. The sum 9 can be 3 + 6, 4 + 5, 5 + 4 and 6 + 3, so $\Omega = 4$. The sum 7 has the most ways, and its chance is $6/36$, one throw in six.

(c) Three different numbers can lie on the three dice in 6 ways. If two of them are equal there are 3 ways, and if all are equal there is 1.

The sum 9 is made of 126, 135 and 234 with 6 ways each, of 144 and 225 with 3 ways each, and of 333 with 1 way. That is $18 + 6 + 1 = 25$. The sum 10 is made of 136, 145 and 235 with 6 ways each, and of 226, 244 and 334 with 3 ways each. That is $18 + 9 = 27$. The gamblers counted sets of numbers, but it is the microstates that are equally likely. The set 333 made the difference.
:::

::: answer exr:stt-deck
(a) $8.1 \times 10^{67}$. (b) About $4 \times 10^{-41}$. (c) By \qty{2.2e-21}{J/K} at most. The heat gives \qty{3.3e-3}{J/K}, more than $10^{18}$ times as much.
:::

::: solution exr:stt-deck
(a) $52 \ln 52 = 205.46$ and $\tfrac12\ln(2\pi \times 52) = 2.89$, so $\ln 52! \approx 205.46 - 52 + 2.89 = 156.36$. This is $52! \approx e^{156.36} = 8.1 \times 10^{67}$.

(b) They would have made $8 \times 10^9 \times 4.4 \times 10^{17} = 3.5 \times 10^{27}$ shuffles. Even if all of them were different, that is $3.5 \times 10^{27}/(8.1 \times 10^{67}) = 4 \times 10^{-41}$ of all orders. When you shuffle well, nobody has ever held your pack before.

(c) A new pack lies in one order, and a shuffled pack in any of $52!$. So $\Delta S = k_\mathrm{B}\ln 52! = 1.381 \times 10^{-23} \times 156.4 = \qty{2.2e-21}{J/K}$. The joule brings $1/300 = \qty{3.3e-3}{J/K}$. The disorder that you see in the cards is nothing against the disorder of the atoms in the cardboard.
:::

::: answer exr:stt-fluctuation
(a) $2.5 \times 10^7$ and 0.02 %. (b) 25 and 20 %. (c) At about \qty{0.34}{µm}. (d) Black, even by day.
:::

::: hint exr:stt-fluctuation
@eq:stt-width gives the standard deviation $\tfrac12\sqrt N$. Compare it with $N/2$, the mean number in one half.
:::

::: solution exr:stt-fluctuation
(a) $N = 2.5 \times 10^{25} \times (10^{-6})^3 = 2.5 \times 10^7$. One half holds $N/2$ on average, with a standard deviation of $\tfrac12\sqrt N$. The ratio is $1/\sqrt N = 2.0 \times 10^{-4}$, or 0.02 %.

(b) $N = 2.5 \times 10^{25} \times 10^{-24} = 25$, and $1/\sqrt{25} = 0.20$, or 20 %. In a cube of this size the density of the air is never at rest.

(c) $1/\sqrt N = 10^{-3}$ needs $N = 10^6$. The volume is $10^6/(2.5 \times 10^{25}) = \qty{4e-20}{m^3}$, and the side is \qty{0.34}{µm}.

(d) Over the length of a wave of blue light, the density of the air varies by about a part in a thousand. That is enough to scatter some of the light out of its way, and it is why the sky is bright and blue. In perfectly even air the light would go straight on. You would see the Sun in a black sky.
:::

::: answer exr:stt-mixing
(a) $(2N)!/(N!)^2$. (c) \qty{5.76}{J/K}. (d) Zero.
:::

::: hint exr:stt-mixing
It is a question about coins: each place has a copper atom or a zinc atom. In (b), $\ln(2N)! \approx 2N\ln(2N) - 2N$ is good enough.
:::

::: solution exr:stt-mixing
(a) Choose the $N$ places for the copper out of $2N$. The zinc takes the others. By @eq:stt-binomial, $\Omega = (2N)!/(N!\,N!)$.

(b) With Stirling's formula, and without its last term, which is small for a large $N$,
$$ \ln\Omega \approx 2N\ln(2N) - 2N - 2(N\ln N - N) = 2N\ln(2N) - 2N\ln N = 2N\ln 2 . $$
So $S = 2Nk_\mathrm{B}\ln 2$.

(c) Now $2N = N_\mathrm{A}$, and $S = R\ln 2 = \qty{5.76}{J/K}$.

(d) If all atoms are alike, there is only one way to fill the places. $\Omega = 1$ and the entropy of mixing is zero. The air in the two rooms is of the same kind on both sides. When the door opens, molecules cross in both directions. But a swap of two equal molecules gives no new microstate, so the entropy stays as it was.
:::

::: answer exr:stt-two-small-solids
(a) The products are 5, 8, 9, 8, 5. (b) Both give 35. (c) 0.26 and 0.14. (d) No.
:::

::: solution exr:stt-two-small-solids
(a) A solid with two oscillators and $q$ quanta has $\Omega = q + 1$.

| $q_\mathrm{A}$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $\Omega_\mathrm{A}$ | 1 | 2 | 3 | 4 | 5 |
| $\Omega_\mathrm{B}$ | 5 | 4 | 3 | 2 | 1 |
| product | 5 | 8 | 9 | 8 | 5 |

(b) The sum is 35. One solid with four oscillators and four quanta has $7!/(4!\,3!) = 5040/144 = 35$.

(c) The even split has $9/35 = 0.26$, and nothing in A has $5/35 = 0.14$.

(d) No. A will have some energy most of the time, but once in seven looks it has none again. With so few quanta there is no direction. The second law needs many parts.
:::

::: answer exr:stt-solid-heat
(b) 15.8 and \qty{22.2}{J/(mol.K)}. (c) 0.82 and $3.4 \times 10^{-4}$. (d) Larger, so its heat capacity is small.
:::

::: hint exr:stt-solid-heat
For (a), one mole has $U = 3N_\mathrm{A}\varepsilon/(e^x - 1)$. Take the slope of this with respect to $T$, where $\mathrm{d}x/\mathrm{d}T = -x/T$.
:::

::: solution exr:stt-solid-heat
(a) The energy is $U = 3N_\mathrm{A}\varepsilon/(e^x - 1)$. With $\mathrm{d}x/\mathrm{d}T = -x/T$,
$$ C = \frac{\mathrm{d}U}{\mathrm{d}T} = 3N_\mathrm{A}\varepsilon\,\frac{e^x}{(e^x - 1)^2}\,\frac{x}{T} . $$
Now $\varepsilon/T = k_\mathrm{B}x$ and $N_\mathrm{A}k_\mathrm{B} = R$, and this gives the formula.

(b) At \qty{100}{K}, $x = 2.4$ and $e^x = 11.02$. So $C = 24.94 \times 5.76 \times 11.02/10.02^2 = \qty{15.8}{J/(mol.K)}$. At \qty{200}{K}, $x = 1.2$ and $C = \qty{22.2}{J/(mol.K)}$. Both are within 2 % of the tables. One number, 240, was enough for the whole fall.

(c) At \qty{300}{K}, $q/N = 1/(e^{0.8} - 1) = 0.82$. At \qty{30}{K} it is $1/(e^8 - 1) = 3.4 \times 10^{-4}$. In the cold only one oscillator in 3000 holds a quantum.

(d) A stiff bond and a light atom make a fast oscillator, and its quantum is large. For diamond $x$ is still well above 1 at \qty{300}{K}, so most of its oscillators are empty. This is why Weber found only a quarter of $3R$.
:::

::: answer exr:stt-magnets
(a) $\Omega = N!/(n!\,(N - n)!)$ and $U = n\varepsilon$. (c) $n/N = 1/(e^{\varepsilon/(k_\mathrm{B}T)} + 1)$, which goes from 0 to one half. (d) $T$ is negative, and heat flows out of the crystal.
:::

::: hint exr:stt-magnets
Divide $\Omega$ for $n + 1$ by $\Omega$ for $n$, as in @der:stt-solid. For (d), think of the slope of $S$ against $U$. What does the crystal gain or lose when it gives energy away?
:::

::: solution exr:stt-magnets
(a) Choose the $n$ magnets that point against the field: $\Omega = N!/(n!\,(N - n)!)$. Each of them has the energy $\varepsilon$, so $U = n\varepsilon$.

(b) One more turned magnet changes the multiplicity by the factor
$$ \frac{\Omega(N, n + 1)}{\Omega(N, n)} = \frac{N - n}{n + 1} \approx \frac{N - n}{n} . $$
The entropy grows by $k_\mathrm{B}\ln((N - n)/n)$ while the energy grows by $\varepsilon$. By @eq:stt-temperature their ratio is $1/T$.

(c) $(N - n)/n = e^{\varepsilon/(k_\mathrm{B}T)}$ gives $n/N = 1/(e^{\varepsilon/(k_\mathrm{B}T)} + 1)$. Near absolute zero it is 0, and all the magnets follow the field. When $k_\mathrm{B}T$ is far above $\varepsilon$ the exponent goes to 0, and the share goes to one half. Heat can never turn more than half of them.

(d) For $n > N/2$ the logarithm is negative, and so is $T$. More energy now means fewer ways. If the crystal gives energy to a normal body, its own entropy grows, and that of the body grows too. So heat flows out of the crystal into any body with a positive temperature. A negative temperature is not colder than absolute zero. It is hotter than any positive one.
:::

::: answer exr:stt-helium
(a) \qty{1116}{m/s}, \qty{1260}{m/s} and \qty{1367}{m/s}. (b) \qty{43}{K}. (c) 4.6 %.
:::

::: solution exr:stt-helium
(a) $v_\mathrm{p} = \sqrt{2 \times 8.314 \times 300/0.004003} = \qty{1116}{m/s}$. The others are $1.128$ and $1.225$ times as large, \qty{1260}{m/s} and \qty{1367}{m/s}.

(b) The speeds depend only on $T/M$. So $T = 300 \times 4.003/28.01 = \qty{43}{K}$.

(c) $2230/1116 = 2.00$, and the table gives 0.046, or 4.6 %.
:::

::: answer exr:stt-name-the-gas
(a) About 1120, 500, 350 and \qty{195}{m/s}, which gives 4.0, 20, 41 and \qty{131}{g/mol}. (b) D is helium, C is neon, B is argon and A is xenon. (c) A, the heaviest gas.
:::

::: hint exr:stt-name-the-gas
Solve $v_\mathrm{p} = \sqrt{2RT/M}$ for $M$.
:::

::: solution exr:stt-name-the-gas
(a) $M = 2RT/v_\mathrm{p}^2$, with $2RT = \qty{4988}{J/mol}$. The peaks lie near 195, 350, 500 and \qty{1120}{m/s} for A, B, C and D. The molar masses are 0.131, 0.041, 0.020 and \qty{0.0040}{kg/mol}.

(b) A is xenon (\qty{131.3}{g/mol}), B is argon (\qty{39.9}{g/mol}), C is neon (\qty{20.2}{g/mol}) and D is helium (\qty{4.0}{g/mol}).

(c) A. At one temperature all atoms have the same mean energy, so the heavy ones are slow. Their speeds lie in a small range, and as many atoms as in the other gases must fit into it.
:::

::: answer exr:stt-tail-derive
(c) $F \approx \dfrac{2u}{\sqrt\pi}\,e^{-u^2}\left(1 + \dfrac{1}{2u^2}\right)$, which gives $5.24 \times 10^{-7}$ at $u = 4$.
:::

::: hint exr:stt-tail-derive
For (b), write $u^2e^{-u^2}$ as $u$ times $ue^{-u^2}$. The second factor is the derivative of $-\tfrac12e^{-u^2}$.
:::

::: solution exr:stt-tail-derive
(a) In terms of $v_\mathrm{p}$ the distribution is $f(v) = 4\pi\,(\pi v_\mathrm{p}^2)^{-3/2}\,v^2e^{-v^2/v_\mathrm{p}^2}$. With $v = uv_\mathrm{p}$ and $\mathrm{d}v = v_\mathrm{p}\,\mathrm{d}u$,
$$ f(v)\,\mathrm{d}v = \frac{4}{\sqrt\pi}\,u^2e^{-u^2}\,\mathrm{d}u . $$
All powers of $v_\mathrm{p}$ cancel. In these units every gas has the same curve.

(b) Call the variable of the integral $w$. By parts,
$$ \int_u^\infty w \cdot we^{-w^2}\,\mathrm{d}w = \left[-\tfrac12we^{-w^2}\right]_u^\infty + \tfrac12\int_u^\infty e^{-w^2}\,\mathrm{d}w = \tfrac12ue^{-u^2} + \tfrac{\sqrt\pi}{4}\operatorname{erfc}(u) , $$
since $\operatorname{erfc}(u) = \frac{2}{\sqrt\pi}\int_u^\infty e^{-w^2}\,\mathrm{d}w$. Times $4/\sqrt\pi$, this is @eq:stt-tail.

(c) Put in the approximation and take the common factor out:
$$ F \approx \frac{2u}{\sqrt\pi}\,e^{-u^2}\left(1 + \frac{1}{2u^2}\right) . $$
At $u = 4$ it gives $5.24 \times 10^{-7}$. The exact value is $5.23 \times 10^{-7}$.
:::

::: answer exr:stt-reaction
(a) \qty{0.56}{eV}, about 21 times $k_\mathrm{B}T$. (b) About $5 \times 10^{-10}$. (c) About five days.
:::

::: solution exr:stt-reaction
(a) The ratio of the two factors is $\exp\left[\frac{E}{k_\mathrm{B}}\left(\frac{1}{300} - \frac{1}{310}\right)\right] = 2$. So
$$ \frac{E}{k_\mathrm{B}} = \frac{\ln 2}{1/300 - 1/310} = \qty{6446}{K} . $$
That is $E = \qty{8.9e-20}{J} = \qty{0.56}{eV}$, or $6446/300 = 21$ times $k_\mathrm{B}T$.

(b) $e^{-21.5} = 5 \times 10^{-10}$. Only one hit in two billion is hard enough. But each molecule of a gas is hit billions of times in a second.

(c) From 298 to \qty{277}{K} the rate falls by the factor
$$ \exp\left[6446\left(\frac{1}{277} - \frac{1}{298}\right)\right] = e^{1.64} = 5.2 . $$
The milk keeps about five days. The germs in it are alive and more complicated than one reaction, but the estimate is close to what your fridge can do.
:::
