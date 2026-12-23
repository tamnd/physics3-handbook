---
title: Clocks in rocks and bones
---

A bone from a cave, a flow of lava and a meteorite each hold a few radioactive nuclei and the daughters they have made. Each of them started a clock when it formed, and the decay law of @sec:dcy-decay-law reads it. This **radiometric dating** needs a known half-life, the amount of parent left, and a way to know the amount at the start. The three clocks of this section differ in the third. The section ends with the units for the harm that decays do, and with the doses of daily life.

## Carbon-14

Cosmic rays make neutrons high in the air, and a neutron that hits nitrogen-14 turns it into carbon-14 and a proton. Today this makes about 1.64 atoms of carbon-14 per square centimetre of the Earth each second [@kovaltsov2012], or 6 kg a year in all. The new carbon-14 burns to carbon dioxide and mixes through the air, the oceans and every living thing, @fig:dcy-c14-cycle. Production and decay balance, as in the secular equilibrium of @sec:dcy-chains. Living carbon then has a fixed activity, $A_0 = \qty{0.226}{Bq}$ per gram of carbon [@mook1999].

::: figure fig:dcy-c14-cycle {fig=q1-07-c14-cycle width=0.9 alt="A sketch of the carbon-14 cycle as six boxes joined by arrows. At the top, a box labelled upper air holds the reaction n plus nitrogen-14 gives carbon-14 plus p, with the words cosmic rays above it. An arrow labelled burns leads down to a box labelled carbon dioxide in the air. A double arrow labelled mixing joins it to a box labelled oceans on the right. An arrow labelled photosynthesis leads down from the air to a box labelled plants, an arrow labelled eating leads to a box labelled animals and people, and an arrow labelled death leads to a box at the lower right labelled remains. Under it a note reads no new carbon-14, A falls, half-life 5700 yr."}
The cycle of carbon-14, a sketch. Cosmic rays make it in the upper air, and living things take it in while they live. After death no new carbon-14 comes in, and the activity of the remains falls with the half-life of 5700 years.
:::

When a plant or an animal dies, it takes in no more carbon, and its carbon-14 decays with the half-life of $\qty{5700}{yr}$ [@kondev2021]. The decay law $A = A_0 e^{-\lambda t}$ then gives the time since death:

$$
t = \frac{t_{1/2}}{\ln 2}\,\ln\frac{A_0}{A}.
$$ {#eq:dcy-age}

The start of this clock is known because every living thing has the same activity per gram of carbon. Willard Libby built the method around 1950 and measured the first ages on wood from Egyptian tombs of known age. The method works only if $A_0$ has stayed the same for all of that time, and the next subsection shows that it has not.

::: example ex:dcy-bone-age (A bone with a quarter of its carbon-14)
The carbon of a bone has 25 percent of the activity of living carbon. How old is the bone?

By @eq:dcy-age with $A_0/A = 4$, $t = (\qty{5700}{yr}/0.693147) \times 1.386294 = \qty{11400}{yr}$. That is two half-lives, as it must be for a quarter. The next subsection shows why a laboratory would report a different number.
:::

## The calibration curve

Libby used the half-life of $\qty{5568}{yr}$, the best value of his day. Laboratories keep it by convention, and they report a *conventional radiocarbon age* in years before 1950, written BP [@stuiver1977]. The convention keeps all the old ages comparable. The real calendar age differs from it for two reasons. The half-life of 5568 years is 2 percent too short. And the production of carbon-14 has changed with the magnetic field of the Earth and the activity of the Sun.

The calibration curve IntCal20 converts one age into the other [@reimer2020]. Tree rings can be counted year by year, and their carbon gives the radiocarbon age of each year back to about 14 000 years ago. Lake sediments, cave deposits and corals carry the curve back to 55 000 years. @fig:dcy-intcal shows it.

::: figure fig:dcy-intcal {fig=q1-07-intcal width=1 alt="Two panels. Panel (a): radiocarbon age in thousands of years, 0 to 50, on the vertical axis, against calendar age in thousands of years before 1950, 0 to 55, on the horizontal axis. A thin dashed line marks equal ages. The IntCal20 curve runs a little above the dashed line up to about 2.5 thousand years and below it beyond, by up to about 5.3 thousand years near 39 thousand. Panel (b): a close view from 12.5 to 13.5 thousand calendar years and 10.4 to 11.7 thousand radiocarbon years. The curve with its shaded band rises from left to right with wiggles. A horizontal line at 11 136 meets it once, at 13.09 thousand calendar years, and a vertical line drops from there to the axis."}
The radiocarbon calibration curve IntCal20 [@reimer2020], data set `intcal20`. (a) Radiocarbon age against calendar age, both before 1950; the dashed line marks equal ages. (b) A close view with the band of one standard deviation, and the bone of @ex:dcy-bone-calibrated.
:::

::: example ex:dcy-bone-calibrated (The calendar age of the bone)
Find the conventional radiocarbon age of the bone of @ex:dcy-bone-age, and its calendar age from IntCal20.

With the Libby half-life the mean life is $5568/0.693147 = \qty{8033}{yr}$, and the conventional age is $8033 \times \ln 4 = \qty{11136}{yr}$ BP. IntCal20 gives this radiocarbon age at $\qty{13091}{yr}$ before 1950, @fig:dcy-intcal (b). The bone is about 1700 years older than the naive age of 11 400 years.
:::

After 50 000 years only $2^{-50000/5700} = 0.23$ percent of the carbon-14 is left. A gram of such carbon gives one decay in half an hour, and the background of the counter hides it. That is the reason why the method stops near 50 000 years.

## Potassium-argon

Older rocks need a longer clock. Potassium-40 has the half-life $\qty{1.248e9}{yr}$ [@kondev2021], and about one decay in nine is an electron capture to argon-40 (@exr:dcy-potassium-branches). Argon is a gas. When lava is molten its argon escapes, and when the lava sets the argon made after that stays trapped in the crystals. The clock starts at zero argon, and that answers the question of the starting amount.

Let $N_{\mathrm{K}}$ be the potassium-40 left and $N_{\mathrm{Ar}}$ the argon-40 made from it. The total decay constant $\lambda$ has the share $\lambda_{\mathrm{e}}$ of the capture to argon. Since the start, $N_{\mathrm{K}}(e^{\lambda t} - 1)$ nuclei have decayed, and the share $\lambda_{\mathrm{e}}/\lambda$ of them became argon. So

$$
t = \frac{1}{\lambda}\,\ln\!\left(1 + \frac{\lambda}{\lambda_{\mathrm{e}}}\,\frac{N_{\mathrm{Ar}}}{N_{\mathrm{K}}}\right).
$$ {#eq:dcy-kar-age}

Geologists agreed in 1977 to use $\lambda = \qty{5.543e-10}{yr^{-1}}$ and $\lambda_{\mathrm{e}} = \qty{0.581e-10}{yr^{-1}}$, with 0.01167 percent of potassium as potassium-40 [@steiger1977]. Newer measurements differ from them by up to 1.5 percent [@schaen2021]. The date holds only if the rock has lost no argon and gained none since it set. The laboratory also subtracts the argon of the air, which it finds from the argon-36 in the sample.

::: example ex:dcy-imnaha (A basalt of the Columbia River)
A sample of the Imnaha Basalt in Oregon holds 1.003 percent of potassium oxide by mass and $\qty{2.5298e-11}{mol/g}$ of argon-40 made by decay [@mckee1981]. How old is it?

The mass share of potassium in $\mathrm{K_2O}$ is $2 \times 39.098/94.196 = 0.8301$, so the rock holds 0.8326 percent of potassium. Per gram that is $0.008326/\qty{39.098}{g/mol} = \qty{2.1296e-4}{mol}$ of potassium, and $\qty{2.4852e-8}{mol}$ of potassium-40. The ratio is $N_{\mathrm{Ar}}/N_{\mathrm{K}} = 1.0179 \times 10^{-3}$, and with $\lambda/\lambda_{\mathrm{e}} = 9.540$ @eq:dcy-kar-age gives $t = \ln(1.009711)/\qty{5.543e-10}{yr^{-1}} = \qty{1.744e7}{yr}$. The paper gives $17.4 \pm 0.3$ million years for this sample.
:::

## The age of the Earth

The oldest clocks use uranium. Uranium-238 decays through its series of @sec:dcy-chains to lead-206, and uranium-235 decays through another to lead-207. Lead-204 is made by no decay, so it serves as a fixed scale for the other two. Take a body that formed at the time $t$ ago with some lead and some uranium. If no uranium or lead came in or went out since, then

$$
\frac{^{207}\mathrm{Pb}/{}^{204}\mathrm{Pb} - b_0}{^{206}\mathrm{Pb}/{}^{204}\mathrm{Pb} - a_0} = \frac{1}{137.8}\,\frac{e^{\lambda_{235} t} - 1}{e^{\lambda_{238} t} - 1},
$$ {#eq:dcy-isochron}

where $a_0$ and $b_0$ are the ratios at the start, and 137.8 is the ratio of uranium-238 to uranium-235 today. The right side does not depend on how much uranium the body got. Bodies with the same age and the same starting lead lie on one straight line, an *isochron*, and its slope gives the age.

In 1956 Clair Patterson measured the lead of three stony meteorites and two iron ones [@patterson1956]. The irons hold almost no uranium, so their lead is close to the lead at the start. A straight line through the five points, with equal weights, has the slope $0.603 \pm 0.009$, @fig:dcy-isochron. With Patterson's decay constants, $\lambda_{238} = \qty{1.537e-10}{yr^{-1}}$ and $\lambda_{235} = \qty{9.72e-10}{yr^{-1}}$, @eq:dcy-isochron gives $t = (4.58 \pm 0.02) \times 10^{9}$ years. Patterson gave $(4.55 \pm 0.07) \times 10^{9}$ years from his own fit.

::: figure fig:dcy-isochron {fig=q1-07-isochron width=0.8 alt="A plot of the ratio lead-207 to lead-204, from 5 to 40, against the ratio lead-206 to lead-204, from 0 to 55. Five filled dots: Canyon Diablo and Henbury close together near 9.5 and 10.4 at the lower left, Forest City and Modoc close together near 19.4 and 15.9, and Nuevo Laredo at 50.3 and 34.9 at the upper right. A straight line passes through them, labelled slope 0.603 and t = 4.58 times ten to the nine years. An open circle at 19.0 and 15.8, labelled ocean sediments, lies on the line."}
The lead isochron of meteorites, from Table 1 of @patterson1956, data set `patterson1956`. The line is the least-squares fit to the five meteorites. The open circle is the lead of ocean sediments, which stands for the lead of the Earth; it was not used in the fit.
:::

Patterson also measured the lead of ocean sediments, which mixes the lead of large parts of the crust. Its point, 19.0 and 15.8, lies on the meteorite line within 0.6 percent. So the Earth and the meteorites fit one isochron, which is what you expect if they formed together from one cloud with one lead.

## Doses

An activity in becquerels counts decays, but it does not say what they do to a body. The harm depends on the energy that the rays leave in the tissue. The **absorbed dose** $D$ is the energy absorbed per unit mass of the tissue. Its unit is the gray, $\qty{1}{Gy} = \qty{1}{J/kg}$ [@bipm2019].

An alpha particle leaves its energy in a short dense track and harms a cell more than a gamma ray with the same energy. The equivalent dose $H = w_R D$ allows for this with a weight $w_R$ for each kind of ray. The weight is 1 for gamma rays and beta particles, and 20 for alpha particles [@icrp103]. Its unit is the sievert, Sv, again a joule per kilogram. The effective dose also weighs each organ by its risk and adds them up, and the doses of daily life are given in it.

The average person on Earth gets $\qty{2.4}{mSv}$ a year from natural sources, in a range from about 1 to 13 [@unscear2008]. The radon of @sec:dcy-chains and its daughters in the lungs give $\qty{1.26}{mSv}$ of it, about half. Rocks and soil around us give $\qty{0.48}{mSv}$, cosmic rays $\qty{0.39}{mSv}$, and our food $\qty{0.29}{mSv}$. @fig:dcy-doses sets these beside some doses from medicine.

::: figure fig:dcy-doses {fig=q1-07-doses width=1 alt="A horizontal bar chart on a logarithmic axis of effective dose in millisieverts from 0.01 to 10 000. From the top: chest X-ray 0.02; flight across the Atlantic 0.045; potassium-40 in the body for a year 0.17; radon and thoron for a year 1.26; head CT 2; all natural sources for a year 2.4; chest CT 7; limit for workers for a year 20. A separate bar at the bottom, in another colour, marks about 4 Gy to the whole body, which kills half of the people without treatment."}
Doses of daily life, on a logarithmic axis. Natural sources are world averages for a year [@unscear2008], and the medical doses are typical effective doses [@mettler2008]. The flight is a measured flight from Paris to Washington [@bottollier2000], and the worker limit is a yearly average [@icrp103]. The last bar is an absorbed dose to the whole body [@icrp118].
:::

::: example ex:dcy-body-potassium (The potassium in your body)
Potassium makes up about 0.18 percent of the mass of an adult [@unscear2008], and 0.0117 percent of potassium is potassium-40 [@kondev2021]. Find the activity of the potassium-40 in a person of $\qty{70}{kg}$.

The body holds $0.0018 \times \qty{70}{kg} = \qty{126}{g}$ of potassium. With the molar mass $\qty{39.098}{g/mol}$, that is $\qty{3.222}{mol}$, or $1.940 \times 10^{24}$ atoms, and $2.270 \times 10^{20}$ of them are potassium-40. The decay constant is $\lambda = 0.693147/(\qty{1.248e9}{yr} \times \qty{3.15576e7}{s/yr}) = \qty{1.760e-17}{s^{-1}}$. The activity is $A = \lambda N = \qty{4.0e3}{Bq}$. About four thousand nuclei decay in you each second, and they give you $\qty{0.17}{mSv}$ a year [@unscear2008].
:::

The doses of @fig:dcy-doses span more than five powers of ten. A dose of a few grays at once kills, while the background of a lifetime adds up to about $\qty{0.2}{Sv}$ spread over 80 years. When a dose is spread over time, the body repairs most of the damage. Whether a small dose adds a small risk of cancer is still measured and argued, and limits are set as if it does [@icrp103].

::: check chk:dcy-dating
1. Why does the carbon-14 method need the calibration curve, and why does it stop near 50 000 years?
2. What sets the zero of the potassium-argon clock, and what would a rock that lost half of its argon show?
3. Why do the iron meteorites fix the bottom end of Patterson's isochron?
:::
