---
title: Alpha decay
---

Now we can go back to the thorium in the drawer. Its half-life is 14 billion years, and that of polonium 212 is $\qty{0.3}{\micro s}$. One integral explains both.

## A well with a hill around it

An alpha particle inside a nucleus is held by the strong force between the nucleons. This force ends a little outside the edge of the nucleus. Farther out only the electric force is left, and it pushes the alpha particle away, because both charges are positive. So the potential energy is a deep well with a hill around it, @fig:tnl-alpha-hill.

::: figure fig:tnl-alpha-hill {fig=q2-03-alpha-hill width=1 interactive=tnl-alpha}
The potential energy of an alpha particle in polonium 212 (a) and in thorium 232 (b), on the same scales. The dashed line is the energy $Q$ that the decay sets free. The grey part of the hill lies above it. The well is far deeper than the drawing shows. In the moving figure, choose one of the 82 nuclei and compare the two half-lives.
:::

Let $Z_\mathrm{d}$ be the charge number of the nucleus that stays behind. The alpha particle has the charge $2e$. Outside, at the distance $r$ of the two centres,
$$ U(r) = \frac{2Z_\mathrm{d}e^2}{4\pi\varepsilon_0 r} , \qquad \frac{e^2}{4\pi\varepsilon_0} = \qty{1.440}{MeV.fm} . $$ {#eq:tnl-coulomb-hill}

The hill begins at the edge $r_1 \approx \qty{9}{fm}$. There it is about $\qty{28}{MeV}$ high for both nuclei. The energy that a decay sets free is $Q$ (@sec:dcy-energy): $\qty{4.08}{MeV}$ for thorium and $\qty{8.95}{MeV}$ for polonium 212. Far away it is the kinetic energy of the two parts together. A ball in the well would need three to seven times as much to get over the top.

The second turning point is where $U = Q$:
$$ r_2 = \frac{2Z_\mathrm{d}e^2}{4\pi\varepsilon_0 Q} . $$ {#eq:tnl-outer}
This gives $\qty{26}{fm}$ for polonium 212 and $\qty{62}{fm}$ for thorium. So the thorium hill is higher above the energy, and it is three times as wide.

Two points need a word before we compute. The alpha particle can leave in all directions, and not only along a line. But if it has no angular momentum, the function $r\psi(r)$ obeys the same equation as a wave on a line. Chapter 8 shows this. Also, the nucleus recoils a little. The reduced mass $\mu = m_\alpha m_\mathrm{d}/(m_\alpha + m_\mathrm{d})$ takes care of it, as in M1 for two bodies.

## The area under the hill

::: derivation der:tnl-gamow (The integral of the Coulomb hill)
With $Q$ for the energy and $U = Qr_2/r$, @eq:tnl-gamow becomes
$$ G = \frac{2\sqrt{2\mu Q}}{\hbar}\int_{r_1}^{r_2}\sqrt{\frac{r_2}{r} - 1}\;\mathrm{d}r . $$
Put $r = r_2\cos^2\beta$. The root turns into $\tan\beta$, and $\mathrm{d}r = -2r_2\cos\beta\sin\beta\,\mathrm{d}\beta$. At $r_2$ the angle is 0. At $r_1$ it has the value $\beta_1$ with $\cos\beta_1 = \sqrt{r_1/r_2}$. So the integral is
$$ 2r_2\int_0^{\beta_1}\sin^2\beta\,\mathrm{d}\beta = r_2(\beta_1 - \sin\beta_1\cos\beta_1) . $$
:::

The exponent of the nuclear hill is
$$ G = \frac{2r_2\sqrt{2\mu Q}}{\hbar}\,(\beta_1 - \sin\beta_1\cos\beta_1) , \qquad \cos\beta_1 = \sqrt{\frac{r_1}{r_2}} . $$ {#eq:tnl-gamow-hill}

::: definition def:tnl-gamow-factor (Gamow factor)
The **Gamow factor** is $e^{-G}$ with the exponent of @eq:tnl-gamow-hill. It is the probability that a charged particle gets through the electric hill of a nucleus in one attempt.
:::

For a nucleus much smaller than $r_2$ the formula gets simple. The angle $\beta_1$ is then close to $\pi/2 - \sqrt{r_1/r_2}$, and the product $\sin\beta_1\cos\beta_1$ is close to $\sqrt{r_1/r_2}$. With the numbers for an alpha particle put in,
$$ G \approx 3.93\,\frac{Z_\mathrm{d}}{\sqrt{Q}} - 2.94\,\sqrt{Z_\mathrm{d}\,r_1} , $$ {#eq:tnl-gamow-short}
where $Q$ is counted in MeV and $r_1$ in fm. For the nuclei of @tbl:tnl-alpha the result is too small by 2 to 5. That is much for the half-life, so we compute with @eq:tnl-gamow-hill. But the short formula shows what matters. The second term is nearly the same for all heavy nuclei. The first one contains $1/\sqrt Q$. It is the rule of Geiger and Nuttall from @fig:dcy-geiger-nuttall.

## How often does it knock?

The Gamow factor belongs to one attempt. We need the number of attempts each second. Think of the alpha particle as running to and fro inside the nucleus with the speed $v$ that belongs to $Q$. The way across and back to the same wall is $2r_1$ in this simple picture. Then it knocks $v/(2r_1)$ times a second. Each time it gets out with the probability $e^{-G}$. The decay rate is the product, and the half-life is $\ln 2$ divided by the rate (@sec:dcy-decay-law):
$$ t_{1/2} = \ln 2\;\frac{2r_1}{v}\;e^{G} , \qquad v = \sqrt{\frac{2Q}{\mu}} . $$ {#eq:tnl-alpha-life}

::: example ex:tnl-thorium (The thorium in the drawer)
For thorium 232 take $Q = \qty{4.082}{MeV}$, $Z_\mathrm{d} = 88$ and $r_1 = \qty{8.92}{fm}$. How often does an alpha particle knock, and how long is the half-life?

The reduced mass is $\mu c^2 = \qty{3663}{MeV}$. So $v/c = \sqrt{2 \times 4.082/3663} = 0.0472$, and $v = \qty{1.42e7}{m/s}$. The particle knocks $v/(2r_1) = 7.9 \times 10^{20}$ times a second.

The outer turning point is $r_2 = 2 \times 88 \times 1.440/4.082 = \qty{62.1}{fm}$. Then $\cos\beta_1 = \sqrt{8.92/62.1} = 0.379$, $\beta_1 = 1.1821$ and $\sin\beta_1\cos\beta_1 = 0.3507$. With $\hbar c = \qty{197.3}{MeV.fm}$,
$$ \frac{2r_2\sqrt{2\mu c^2Q}}{\hbar c} = \frac{2 \times 62.09 \times 172.9}{197.3} = 108.82 , \qquad G = 108.82 \times 0.8314 \approx 90.5 . $$
One attempt succeeds with the probability $e^{-90.5} = 5 \times 10^{-40}$. The half-life is $0.693 \times 1.26 \times 10^{-21} \times e^{90.5}$ seconds, which is about $\qty{1.7e18}{s}$ or 55 billion years. The measured value is 14 billion years.
:::

The result is four times too long. Is that good or bad? The factor $e^{G}$ is $2 \times 10^{39}$. An error of 1.4 in $G$, out of 90, explains the whole difference. @tbl:tnl-alpha shows five nuclei.

| Nucleus | $Q$ in MeV | $r_2$ in fm | $G$ | $t_{1/2}$, computed | $t_{1/2}$, measured |
| --- | --- | --- | --- | --- | --- |
| thorium 232 | 4.08 | 62.1 | 90.5 | $\qty{1.7e18}{s}$ | $\qty{4.4e17}{s}$ |
| uranium 238 | 4.27 | 60.7 | 89.3 | $\qty{5.2e17}{s}$ | $\qty{1.4e17}{s}$ |
| radium 226 | 4.87 | 50.8 | 74.2 | $\qty{1.3e11}{s}$ | $\qty{5.0e10}{s}$ |
| polonium 210 | 5.41 | 43.7 | 62.7 | $\qty{1.3e6}{s}$ | $\qty{1.2e7}{s}$ |
| polonium 212 | 8.95 | 26.4 | 33.6 | $\qty{2.3e-7}{s}$ | $\qty{2.9e-7}{s}$ |

: Five nuclei. The measured values are from NUBASE2020 [@kondev2021], and $Q$ is from the masses of AME2020 [@wang2021]. {#tbl:tnl-alpha}

Here is the answer to the question of this chapter. Between polonium 212 and thorium the energy falls by a factor of 2.2. The exponent grows from 33.6 to 90.5. The difference of 57 stands in an exponential function, and $e^{57}$ is about $10^{25}$.

## One number for 81 nuclei

The masses give $Q$, and the charge number is known. Only the edge $r_1$ is open. We take $r_1 = r_0A_\mathrm{d}^{1/3}$, because the volume of a nucleus grows with its number of nucleons $A_\mathrm{d}$ (@sec:rth-size). The constant $r_0$ must be the same for all nuclei. We choose it so that the model is right on the average, and get $r_0 = \qty{1.46}{fm}$. @fig:tnl-alpha-fit shows the result.

::: figure fig:tnl-alpha-fit {fig=q2-03-alpha-fit width=1}
The half-lives of the 82 nuclei of @fig:tnl-opening. (a) The measured values against $Z_\mathrm{d}/\sqrt Q$, with $Q$ in MeV. The dots lie closer to one line than in the first figure. (b) The computed values against the measured ones. On the line both are equal. The two marked dots are polonium 210 (Po) and hassium 264 (Hs).
:::

The half-lives span 25 powers of ten. The model with one fitted number misses them by a factor of 2.2 in the typical case. The largest miss of the 81 nuclei in the fit is a factor of 10, for polonium 210.

The 82nd nucleus lies far off the line. For hassium 264 the table has a half-life of $\qty{0.7}{s}$, which makes $\qty{1.0}{s}$ when only alpha decay counts. The model gives $\qty{0.2}{ms}$. No other nucleus misses by more than a factor of 10, and this one misses by 4000. The group that saw the first atom of it decay, in 1986, found a half-life of $\qty{76}{\micro s}$ [@thoennessen2013]. So the entry in the table is probably a slip, with seconds in place of milliseconds. We left this nucleus out of the fit. When you leave out a point, always say so, and say why.

## What the model does not know

- *An alpha particle is not always there.* Two protons and two neutrons must first come together inside the nucleus. So the true number of attempts is smaller than $v/(2r_1)$. The fitted $r_0$ hides this. It is larger than the $\qty{1.2}{fm}$ of the nuclear radius in Q1, also because the alpha particle has a size of its own.
- *Shells.* Polonium 210 has 126 neutrons, which is a closed shell of the nucleus, as in a noble gas. Its nucleons are bound more tightly, and an alpha particle forms less often. This nucleus lives ten times longer than the model says.
- *Odd numbers.* All our nuclei have even numbers of protons and of neutrons. For uranium 235, with an odd neutron, the model gives 11 million years. The measured value is 704 million years. The odd nucleon must find a new place in the nucleus that stays behind, and this makes the decay rarer.

A nucleus has no clock inside. The chance to decay in the next second is the same today as four billion years ago, because each attempt starts afresh. This is the decay law of Q1, and here you see its reason.

The hill works in both directions. In the Sun two protons must tunnel through their hill to meet (@sec:str-fusion). You compute this in @exr:tnl-sun.

::: check chk:tnl-alpha
1. The energy $Q$ of thorium 232 is raised by 1 %. Use the first term of @eq:tnl-gamow-short. By which factor does the half-life fall?
2. The Earth is 4.5 billion years old. How many times has the alpha particle in a thorium nucleus knocked since then?
3. Would the thorium in the drawer decay more slowly if you put it into a freezer? Give a reason.
:::
