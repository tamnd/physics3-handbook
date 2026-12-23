---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter.

## Alpha, beta and gamma

::: exercise exr:dcy-equations (Four decays) {level=1 kind=computation}
Write each decay as an equation with $Z$ and $A$, and name the nucleus that it gives. (a) Uranium-238 decays by alpha decay. (b) Thorium-234 decays by beta decay. (c) Sodium-22 sends out a positron. (d) Potassium-40 decays by beta decay with an electron. The charge numbers are U 92, Th 90, Pa 91, Na 11, Ne 10, K 19, Ar 18 and Ca 20.
:::

::: exercise exr:dcy-lead-brick (A lead brick) {level=1 kind=computation}
A lead brick $\qty{5.0}{cm}$ thick stands in a narrow beam of the gamma rays of cobalt-60, with $\mu = \qty{0.6669}{cm^{-1}}$. (a) What share of the rays passes the brick? (b) How thick must the lead be to cut the rays by a factor of 1000?
:::

::: exercise exr:dcy-royds-helium (Enough helium to see?) {level=3 kind=estimation}
Estimate the volume of helium, at $\qty{0}{°C}$ and one atmosphere, that collected in the tube T of @xp:dcy-royds in six days. The emanation of $\qty{140}{mg}$ of radium had the same activity as the radium, $\qty{3.658e10}{Bq}$ per gram. Each decay of radon is soon followed by two more alpha decays of its products. Assume that every alpha particle ends in T, and use $2.687 \times 10^{19}$ atoms per $\mathrm{cm^3}$ of gas. Is it plausible that a discharge tube shows the lines of so little gas?
:::

## The decay law

::: exercise exr:dcy-c14-times (The times of carbon-14) {level=1 kind=computation}
Carbon-14 has the half-life $\qty{5700}{yr}$ [@kondev2021]. Find its decay constant per year and per second, its mean life, and the share of it that is left after $\qty{1000}{yr}$.
:::

::: exercise exr:dcy-co60-source (An old cobalt source) {level=1 kind=computation}
A source of cobalt-60 had the activity $\qty{3.7e10}{Bq}$ when it was made. Cobalt-60 has the half-life $\qty{5.2714}{yr}$ [@kondev2021]. (a) Find its activity ten years later. (b) How many nuclei of cobalt-60 did it hold when it was made, and what was their mass? Take the molar mass $\qty{59.934}{g/mol}$ and $\qty{1}{yr} = \qty{3.1557e7}{s}$.
:::

::: exercise exr:dcy-dice-lambda (Dice and the decay constant) {level=2 kind=derivation}
Each die of a game is taken away with the probability $p$ at each throw. (a) Show that the expected number left after $n$ throws is $N_0(1 - p)^n = N_0e^{-\lambda n}$ with $\lambda = -\ln(1 - p)$. (b) Show that $\lambda \approx p$ when $p$ is small. (c) Find the half-life in throws for $p = 1/6$ and $p = 1/20$, and compare each with $\ln 2/p$.
:::

::: exercise exr:dcy-memory (No memory) {level=2 kind=derivation}
(a) A nucleus has survived to the time $t$. Use @eq:dcy-decay-law to show that the probability that it survives a further time $s$ does not depend on $t$. (b) Show that half of all nuclei live less than $t_{1/2}$, so the half-life is the median life. (c) Why is the mean life longer than the median life?
:::

::: exercise exr:dcy-two-point (A half-life from two readings) {level=1 kind=data}
Use the table of @xp:dcy-thoron. (a) Find $\lambda$ and $t_{1/2}$ from only the readings at $t = 0$ and $t = \qty{155}{s}$. (b) Do the same with the readings at 28 s and 360 s. (c) Why does a fit to all eight points give a better value than either pair?
:::

::: exercise exr:dcy-thoron-offset (A steady current under the decay) {level=3 kind=data}
Suppose that the current of @xp:dcy-thoron is $I = I_0e^{-\lambda t} + C$, where $C$ is a steady current from the active deposit on the walls. (a) For a fixed $\lambda$ the model is linear in $I_0$ and $C$. Fit them by least squares with the weights $1/I^2$, which give each reading the same relative uncertainty. Then repeat over a range of $\lambda$ and keep the best. (b) Compare the half-life with $\qty{60.6}{s}$ and with $\qty{55.6}{s}$. (c) With eight readings of two figures, can the data decide whether $C$ is there?
:::

## Random decays and Poisson counts

::: exercise exr:dcy-zero-count (A quiet interval) {level=1 kind=computation}
The source of 1910 gave a mean of 3.87 counts in 7.5 s. Find the probability of no count in an interval of 15 s, and the expected number of such intervals in 1304 intervals of 15 s.
:::

::: exercise exr:dcy-poisson-mean (The sum, the mean and the variance) {level=2 kind=derivation}
Use the series $e^{\mu} = \sum_{k=0}^{\infty}\mu^k/k!$. Show that the Poisson probabilities @eq:dcy-poisson add up to 1, that their mean is $\mu$, and that their variance is $\mu$. For the variance, first find the mean of $k(k - 1)$.
:::

::: exercise exr:dcy-background (A source above the background) {level=2 kind=computation}
A counter gives 1200 counts in $\qty{10}{min}$ near a source, and 400 counts in $\qty{10}{min}$ with the source taken away. (a) Find the net count of the source in $\qty{10}{min}$ and its standard uncertainty. (b) The two counts are independent. Why do their variances add, although the counts are subtracted?
:::

::: exercise exr:dcy-count-time (How long to count?) {level=2 kind=computation}
A source gives about 5 counts per second over a background that you may neglect. (a) How long must you count to measure the rate to 1 percent? (b) The background is in fact 5 counts per second as well, measured for as long as the source. How long must each count last now for a net rate uncertain by 1 percent?
:::

## Chains and the energy of a decay

::: exercise exr:dcy-tmax (The largest amount of daughter) {level=2 kind=derivation}
Derive @eq:dcy-tmax from @eq:dcy-bateman. Then show that at $t_{\max}$ the activities of parent and daughter are equal, for any two decay constants.
:::

::: exercise exr:dcy-actinium-series (The actinium series) {level=1 kind=computation}
Uranium-235 decays through a chain to lead-207. How many alpha decays and how many beta-minus decays does the chain hold?
:::

::: exercise exr:dcy-basement (Radon in a basement) {level=1 kind=computation}
A basement of $\qty{50}{m^3}$ has a radon-222 activity of $\qty{300}{Bq/m^3}$. Find the number of radon atoms in its air and their mass. Use $t_{1/2} = \qty{3.8215}{d}$ and the molar mass $\qty{222.02}{g/mol}$.
:::

::: exercise exr:dcy-radium-alpha (The alpha particle of radium) {level=1 kind=computation}
Find the Q value of the alpha decay of radium-226 and the energy of its alpha particle. The mass excesses are $\qty{23667.6}{keV}$ for radium-226, $\qty{16372.0}{keV}$ for radon-222 and $\qty{2424.9}{keV}$ for helium-4 [@wang2021]. The atomic masses of radon-222 and helium-4 are $\qty{222.0176}{u}$ and $\qty{4.0026}{u}$.
:::

::: exercise exr:dcy-c14-q (The end point of carbon-14) {level=1 kind=computation}
The mass excesses of carbon-14 and nitrogen-14 are $\qty{3019.89}{keV}$ and $\qty{2863.42}{keV}$ [@wang2021]. Find the end point of the beta spectrum of carbon-14.
:::

::: exercise exr:dcy-potassium-branches (Two ways for potassium-40) {level=2 kind=computation}
Potassium-40 decays in two ways: by beta-minus decay to calcium-40 and by electron capture or positron emission to argon-40. The mass excesses are $\qty{-33535.5}{keV}$ for potassium-40, $\qty{-34846.4}{keV}$ for calcium-40 and $\qty{-35039.9}{keV}$ for argon-40 [@wang2021].

1. Find the Q value of each branch from the atomic masses.
2. A positron decay creates a positron and leaves the daughter atom with one electron too many. Show that it can happen only if the difference of the atomic masses exceeds $2m_ec^2 = \qty{1022.0}{keV}$. Can potassium-40 emit positrons, and with what largest kinetic energy?
:::

## Dating and doses

::: exercise exr:dcy-charcoal (Charcoal from a hearth) {level=1 kind=computation}
The charcoal of an old hearth gives $\qty{0.085}{Bq}$ per gram of carbon, and living carbon gives $\qty{0.226}{Bq}$ per gram. Find its age with the half-life of 5700 years. Then find its conventional radiocarbon age, which uses the Libby half-life of 5568 years.
:::

::: exercise exr:dcy-young-lava (A young lava) {level=1 kind=computation}
A lava holds $1.0 \times 10^{-5}$ atoms of argon-40 made by decay for each atom of potassium-40. Find its age with the decay constants of @sec:dcy-dating.
:::

::: exercise exr:dcy-kar-short (Short times on the potassium clock) {level=2 kind=derivation}
Show that @eq:dcy-kar-age becomes $t \approx N_{\mathrm{Ar}}/(\lambda_{\mathrm{e}} N_{\mathrm{K}})$ when $\lambda t \ll 1$, and explain this short form in words. How large is its error for the basalt of @ex:dcy-imnaha?
:::

::: exercise exr:dcy-patterson-slope (Patterson's own line) {level=2 kind=computation}
Patterson's own fit gave the slope 0.5927. Find the age that @eq:dcy-isochron gives for it with his decay constants. A table of trial values or a short program helps.
:::

::: exercise exr:dcy-background-energy (The energy of the background) {level=1 kind=computation}
A person of $\qty{70}{kg}$ gets $\qty{2.4}{mSv}$ in a year. Suppose that all of it came from gamma rays spread evenly through the body. How much energy does the body absorb in the year?
:::

::: exercise exr:dcy-alpha-weight (An alpha dose) {level=1 kind=computation}
The alpha particles of radon daughters leave an absorbed dose of $\qty{1}{mGy}$ in the tissue of the airways. Find the equivalent dose. What absorbed dose of gamma rays gives the same equivalent dose?
:::

::: exercise exr:dcy-c14-inventory (All the carbon-14 on Earth) {level=3 kind=estimation}
Estimate the mass of all the carbon-14 on Earth from the production rate of @sec:dcy-dating.
:::

## The lab and the misconceptions

::: exercise exr:dcy-lab-time (A one percent background) {level=1 kind=computation}
The background of the lab gives $\qty{0.384}{s^{-1}}$. How long must you count to know this rate to 1 percent?
:::

::: exercise exr:dcy-lab-dead-time (A dead counter) {level=2 kind=derivation}
After each counted pulse a tube is dead for the time $\tau_\mathrm{d}$, and pulses in that time are lost without making it longer. Show that a true rate $R$ gives the counted rate $R_\mathrm{c} = R/(1 + R\tau_\mathrm{d})$. A tube with $\tau_\mathrm{d} = \qty{0.2}{ms}$ near a strong source counts $\qty{500}{s^{-1}}$. Find the true rate.
:::

::: exercise exr:dcy-lab-lite-salt (A lite salt) {level=1 kind=computation}
A "lite salt" holds 66 percent potassium chloride by mass. Find the activity of $\qty{200}{g}$ of it. With the efficiency of the sample record, what extra rate do you expect in the same dish?
:::

::: exercise exr:dcy-lab-1910-ratio (The ratio of 1910) {level=2 kind=computation}
The row `sum` of the data set `rutherford1910-counts` gives the number of intervals with each count $k$ in 1910 (@sec:dcy-poisson). Find the mean, the variance and their ratio for the 2608 intervals, and compare the ratio with its spread $\sqrt{2/(m - 1)}$.
:::

::: exercise exr:dcy-old-radon (An old radon nucleus) {level=1 kind=computation}
The half-life of radon-222 is $\qty{3.8215}{d}$. Find the probability that a radon nucleus decays within the next day. Find it again for a nucleus that has already lived 10 days.
:::

::: exercise exr:dcy-two-grams (Radium against uranium) {level=1 kind=computation}
Find the activity of one gram of uranium-238, with the half-life $\qty{4.468e9}{yr}$ and the molar mass $\qty{238.051}{g/mol}$. How many times smaller is it than that of one gram of radium-226?
:::
