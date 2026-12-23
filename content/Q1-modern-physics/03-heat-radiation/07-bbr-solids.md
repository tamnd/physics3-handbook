---
title: "Quanta in solids: Einstein's heat capacity"
---

Chapter 1 left a second problem open. The law of Dulong and Petit holds for heavy metals at room temperature. But it fails for light, hard solids, and for graphite it is wrong by a factor of three (@sec:cri-equipartition). In 1907 Albert Einstein applied Planck's oscillator with steps to the vibrations of the atoms in a crystal [@einstein1907]. This section derives his heat capacity and fits it to the measurements of diamond that he used. Then it compares diamond with copper and lead and shows where the model fails.

## Weber's diamond

From 1872 to 1875 Heinrich Friedrich Weber measured the specific heats of diamond, graphite, boron and silicon from about $\qty{220}{K}$ to near $\qty{1260}{K}$ [@weber1875]. For all four, the specific heat grew strongly with the temperature. The heat capacity of one mole of diamond, $\qty{12}{g}$, grew by a factor of 7.2 from $\qty{222.4}{K}$ to $\qty{1258}{K}$. Only at the highest temperatures did it come near $3R$. Einstein took twelve of Weber's values for diamond from the tables of Landolt and Börnstein and printed them in his paper, in calories. The data set `weber1875-diamond` gives his table, with the heat capacity changed to joules with $1$ cal $= \qty{4.184}{J}$.

## A solid of oscillators

The atoms of a crystal vibrate about fixed places, so Einstein treated them as oscillators with Planck's steps. His model of a solid, the **Einstein solid**, has three conditions. Each atom vibrates about its place in the crystal, in three independent directions, as a harmonic oscillator. All the oscillators have the same frequency $\nu_\mathrm{E}$. Each oscillator has the energies $nh\nu_\mathrm{E}$ of @eq:bbr-levels, with the Boltzmann probabilities at the temperature $T$. One mole has $N_\mathrm{A}$ atoms and so $3N_\mathrm{A}$ oscillators, and @thm:bbr-mean-energy gives the mean energy of each. It is convenient to measure the step $h\nu_\mathrm{E}$ as a temperature, the Einstein temperature
$$
\Theta_\mathrm{E} = \frac{h\nu_\mathrm{E}}{k_\mathrm{B}}.
$$ {#eq:bbr-einstein-temperature}

::: derivation der:bbr-einstein (The heat capacity of Einstein's solid)
With $R = N_\mathrm{A}k_\mathrm{B}$, the energy of the vibrations of one mole is $3N_\mathrm{A}$ times @eq:bbr-mean-energy:
$$
U = \frac{3N_\mathrm{A}h\nu_\mathrm{E}}{e^{h\nu_\mathrm{E}/(k_\mathrm{B}T)} - 1} = \frac{3R\,\Theta_\mathrm{E}}{e^{\Theta_\mathrm{E}/T} - 1}.
$$
At constant volume $\nu_\mathrm{E}$ does not change, and the heat capacity is the derivative with respect to $T$. With $\mathrm{d}(e^{\Theta_\mathrm{E}/T})/\mathrm{d}T = -(\Theta_\mathrm{E}/T^2)\,e^{\Theta_\mathrm{E}/T}$,
$$
C_V = \frac{\mathrm{d}U}{\mathrm{d}T} = 3R\,\Theta_\mathrm{E}\,\frac{(\Theta_\mathrm{E}/T^2)\,e^{\Theta_\mathrm{E}/T}}{(e^{\Theta_\mathrm{E}/T} - 1)^2}.
$$
:::

With $y = \Theta_\mathrm{E}/T = h\nu_\mathrm{E}/(k_\mathrm{B}T)$, the number of @sec:bbr-planck, the result is
$$
C_V = 3R\,\frac{y^2e^{y}}{(e^{y} - 1)^2} = 3R\left(\frac{y/2}{\sinh(y/2)}\right)^2.
$$ {#eq:bbr-einstein}
The second form follows when you multiply the top and the bottom of the first by $e^{-y}$: $(e^{y} - 1)^2e^{-y} = (e^{y/2} - e^{-y/2})^2 = 4\sinh^2(y/2)$.

::: theorem thm:bbr-einstein (Einstein's heat capacity) {lean="none: a corollary of quantizedOscillator_meanEnergy, the Lean target of Q1 for the mean energy, which is not written yet"}
Let a mole of a solid be $3N_\mathrm{A}$ independent harmonic oscillators of the one frequency $\nu_\mathrm{E}$, and let the volume be constant. Each oscillator has the energies $nh\nu_\mathrm{E}$, $n = 0, 1, 2, \ldots$, with the Boltzmann probabilities at the temperature $T > 0$. Then the molar heat capacity is @eq:bbr-einstein. It is less than $3R$ at every temperature, it goes to $3R$ as $T \to \infty$, and it goes to 0 as $T \to 0$.
:::

The three claims follow from the second form. Since $\sinh u > u$ for $u > 0$, the bracket is less than 1. At high temperature $y$ is small, $\sinh(y/2) \approx (y/2)(1 + y^2/24)$, and $C_V \approx 3R(1 - y^2/12)$: equipartition comes back, and with it the law of Dulong and Petit. At $T = \Theta_\mathrm{E}$ the heat capacity is already $0.9207 \times 3R$, and it reaches $0.95 \times 3R$ at $T = 1.271\,\Theta_\mathrm{E}$. At low temperature $y$ is large, and $C_V \approx 3R\,y^2e^{-y}$ falls to zero faster than any power of $T$. At $T = \Theta_\mathrm{E}/10$ it is $100e^{-10} = 0.0045$ of $3R$. The oscillators are frozen in their lowest level, as the modes of high frequency of a cavity are (@fig:bbr-mean-energy). A stiff bond and a light atom give a high frequency, $\nu = (1/2\pi)\sqrt{k/m}$, and so a high $\Theta_\mathrm{E}$. This is why the light, hard solids of @fig:cri-solids are far below $3R$ at room temperature.

## The Einstein temperature of diamond

::: example ex:bbr-diamond-theta (The Einstein temperature of diamond from one point)
Weber's diamond has $C = \qty{7.690}{J/(mol.K)}$ at $\qty{331.3}{K}$. Find the Einstein temperature for which @eq:bbr-einstein passes through this point.

With $3R = \qty{24.943}{J/(mol.K)}$, the point has $C/3R = 7.690/24.943 = 0.3083$. The function $g(y) = y^2e^{y}/(e^{y} - 1)^2$ falls as $y$ grows, so there is one root. Two trial values bracket it: $g(3.9) = 0.3207$ and $g(4.0) = 0.3041$. A straight line between them gives $y = 3.9 + 0.1 \times (0.3207 - 0.3083)/(0.3207 - 0.3041) = 3.975$, and one step of Newton's method from there gives $y = 3.9743$ (math3:N1, Chapter 7). Then $\Theta_\mathrm{E} = 3.9743 \times \qty{331.3}{K} = \qty{1316.7}{K}$.

Einstein did the same with this point. His table gives $T/\Theta_\mathrm{E} = 0.2500$ at $\qty{331.3}{K}$, so he took $\Theta_\mathrm{E} = \qty{1325}{K}$, with $3R = 5.94$ cal per mole and kelvin. The frequency is $\nu_\mathrm{E} = k_\mathrm{B}\Theta_\mathrm{E}/h$, and its wavelength in vacuum is $c/\nu_\mathrm{E} = c_2/\Theta_\mathrm{E}$, $\qty{10.9}{\micro m}$ for $\qty{1316.7}{K}$. Einstein gave $\qty{11.0}{\micro m}$ and said that this infrared frequency of diamond was not known [@einstein1907].
:::

One point fixes $\Theta_\mathrm{E}$, but the other eleven test the model. A least-squares fit to all twelve points with equal weights gives $\Theta_\mathrm{E} = \qty{1296}{K}$, $\nu_\mathrm{E} = \qty{2.700e13}{Hz}$, and a root-mean-square residual of $\qty{0.50}{J/(mol.K)}$, @fig:bbr-einstein-solid. The curve of $\qty{1325}{K}$ is close to it everywhere. The model is good: one number describes a heat capacity that changes by a factor of 7.

::: figure fig:bbr-einstein-solid {fig=q1-03-einstein-solid width=1 interactive=einstein-solid alt="Two panels. Left: a plot of the heat capacity in J per mole per kelvin, from 0 to 25, against temperature from 0 to 1400 K. Twelve dots rise from 3.2 at 222 K to 23.0 at 1258 K. A solid curve and a dashed curve, named in a legend as Einstein temperature 1296 K and 1325 K, start near 0 at the left, rise in an S shape close to each other and to the dots, and level off toward a dotted horizontal line at 24.9, labelled 3R. Right: a plot of the residual, the dot minus the solid curve, from minus 1 to 1.5, against temperature from 0 to 1400 K, with a line at 0. The residuals fall from 0.68 at 222 K through 0 to minus 0.51 at 413 K, rise to near 0 at 520 K, and the dot at 880 K lies far above the others at 1.25."}
Weber's heat capacity of diamond, as Einstein printed it [@weber1875; @einstein1907], with @eq:bbr-einstein for the least-squares value $\Theta_\mathrm{E} = \qty{1296}{K}$ (solid) and for Einstein's value $\qty{1325}{K}$ (dashed). Right: the residuals from the solid curve. They are not random: they fall from $+0.68$ to $-0.51$ between $\qty{222.4}{K}$ and $\qty{413}{K}$ and rise again, and the point at $\qty{879.7}{K}$ is far from the others. In the moving version you set $\Theta_\mathrm{E}$ from $\qty{1000}{K}$ to $\qty{1600}{K}$ and watch the curve, the residuals and the sum of their squares.
:::

The residuals have a pattern, and a pattern tells more than their size. The fit gives a formal standard uncertainty of $\qty{15}{K}$. But that number assumes random scatter about a correct model, and the residuals show that the shape of the curve is not right in detail. The point at $\qty{879.7}{K}$ is $\qty{1.25}{J/(mol.K)}$ above the curve, while its neighbours at $\qty{520}{K}$ and $\qty{1079.7}{K}$ are within $\qty{0.4}{J/(mol.K)}$ of it. So this point is probably a poor measurement. Without it the fit gives $\Theta_\mathrm{E} = \qty{1302}{K}$. The points at the lowest temperatures are above the curve, and the lowest, at $\qty{222.4}{K}$, is 27 percent above it. There the model fails, and the next part tells why.

## Three solids on one curve

If the model holds, the heat capacity over $3R$ is one function of $T/\Theta_\mathrm{E}$ for every solid. In @fig:bbr-three-solids we test this with the JANAF values of copper and lead [@chase1998]. For each metal, the point at $\qty{100}{K}$ fixes $\Theta_\mathrm{E}$ as in @ex:bbr-diamond-theta: copper has $C_p/3R = 0.6419$ there and $\Theta_\mathrm{E} = \qty{235.7}{K}$. Lead has $0.9793$ and $\Theta_\mathrm{E} = \qty{50.2}{K}$. With its $\Theta_\mathrm{E}$, the model gives copper $\qty{22.25}{J/(mol.K)}$ at $\qty{200}{K}$, where JANAF gives $\qty{22.631}{J/(mol.K)}$.

::: figure fig:bbr-three-solids {fig=q1-03-three-solids width=1 alt="A plot of the heat capacity over 3R, from 0 to 1.2, against T over the Einstein temperature from 0.1 to 10 on a logarithmic axis. One S-shaped curve rises from near 0 at 0.15 to 0.92 at 1 and levels off at 1. Twelve dots for diamond lie near the curve from 0.17 to 0.97. Six open circles for copper lie on or a little above the curve from 0.42 to 2.5. Four squares for lead lie at 2 to 8, at 0.98, 1.04, 1.08 and 1.11, all above the curve. A legend at the lower right names diamond, copper and lead."}
The heat capacities of diamond (Weber), copper and lead (JANAF, $C_p$) over $3R$, against $T/\Theta_\mathrm{E}$, with $\Theta_\mathrm{E} = \qty{1296}{K}$, $\qty{235.7}{K}$ and $\qty{50.2}{K}$. The curve is @eq:bbr-einstein. The points of three different solids lie near one curve; above $T \approx \Theta_\mathrm{E}$ the metals rise above $3R$, which the model does not allow.
:::

The three solids follow one curve, from $T/\Theta_\mathrm{E} = 0.17$ to 2.5. This is the main success of the model: the stiffness and the mass of the atoms enter only through one temperature. Diamond is at $T/\Theta_\mathrm{E} = 0.23$ at room temperature, and the model gives $C_V = 0.25 \times 3R$ there; lead is at 6, and its heat capacity is near $3R$.

Above $T \approx \Theta_\mathrm{E}$ the metals rise above $3R$, to $1.11 \times 3R$ for lead at $\qty{400}{K}$. The model cannot do this, for two reasons. First, JANAF gives $C_p$. A solid that expands when heated has $C_p$ larger than $C_V$, by a few percent for metals near room temperature. Second, the vibrations of a soft metal at a large fraction of its melting point are not exactly harmonic. Both effects also make $\Theta_\mathrm{E}$ of lead uncertain. Near the top of the curve, a small change in $C$ gives a large change in $T/\Theta_\mathrm{E}$. A value of $C_p$ at $\qty{100}{K}$ that is 1 percent lower gives $\Theta_\mathrm{E} = \qty{61.1}{K}$ instead of $\qty{50.2}{K}$. For copper the same change gives $\qty{238.5}{K}$.

## Where the model fails

The low-temperature points of diamond are above the curve. The model falls about as $e^{-\Theta_\mathrm{E}/T}$, and measurements at lower temperatures, made after 1910, fall much more slowly, as $T^3$. The cause is the second condition of the model. The atoms of a crystal are coupled, so they move together in waves, the sound waves of the crystal. These waves have a range of frequencies from zero up to a highest value. The waves of long wavelength have low frequencies, and they stay excited when the oscillators of frequency $\nu_\mathrm{E}$ are frozen. In 1912 Peter Debye replaced Einstein's one frequency by this range, which he counted like the modes of a cavity. This gave the law $T^3$ [@debye1912]. Volume C1 Solid State Physics treats Debye's model.

The failure is in the detail, and the main result stands. The energy of the vibrations of a solid comes in steps, as the energy of Planck's oscillators does. A step that is large against $k_\mathrm{B}T$ freezes the vibration. This was the first use of quanta outside the theory of radiation. It also answers the second problem of Chapter 1: equipartition fails for the stiff motions because their steps $h\nu$ are large against $k_\mathrm{B}T$.

::: check chk:bbr-solids
1. Why does Einstein's heat capacity go to $3R$ at high temperature, whatever the value of $\Theta_\mathrm{E}$?
2. Diamond and lead are both near $3R$ in a furnace at $\qty{1500}{K}$. Which of the two is further from $3R$ at room temperature, and why?
3. The residuals of @fig:bbr-einstein-solid have a pattern. Why does this make the formal uncertainty of $\qty{15}{K}$ too small?
:::
