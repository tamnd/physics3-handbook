---
title: The metabolic rate
---

The body uses energy all the time, also when it does no work at all. The heart beats, the lungs breathe, the brain and the liver work, and each cell keeps up its chemistry. The power that the body uses is its metabolic rate, which we write $P_\mathrm{m}$. In this section we find it at rest from a measured formula, and in activities from a table of values. Then we ask how it changes from a small animal to a large one.

## The basal metabolic rate

The **basal metabolic rate** $P_\mathrm{B}$ is the metabolic rate of a person who is awake but lies at rest, in a room that is neither warm nor cold, some hours after the last meal. Under these conditions the body does no outside work, it does not digest, and it does not need to warm or cool itself. So $P_\mathrm{B}$ is the smallest steady power of the body when awake. A value measured under looser conditions, for example sitting, is called the resting metabolic rate, and it is a little larger.

The basal rate cannot be read from a scale or a ruler. It is measured from the oxygen that the body uses, as we see in @sec:bdy-heart-and-breath. To find a formula, researchers measure many people and fit the results to their mass, height, age and sex. One such formula comes from measurements of 498 healthy adults, 247 women and 251 men, of 19 to 78 years, of normal weight and obese [@mifflin1990]. In its rounded form it is
$$ \frac{P_\mathrm{B}}{\unit{kcal/d}} = 10\,\frac{m}{\unit{kg}} + 6.25\,\frac{h}{\unit{cm}} - 5\,\frac{a}{\unit{yr}} + s , $$ {#eq:bdy-mifflin}
where $m$ is the mass, $h$ the height, $a$ the age, and $s = +5$ for men and $s = -161$ for women. The formula gives $P_\mathrm{B}$ in kilocalories per day.

The formula has conditions. It is a fit to healthy adults in the range of the study; for children, for old people outside the range or for the sick it can be far off. It explains 71 percent of the spread of the measured values ($R^2 = 0.71$) [@mifflin1990]. So two people with the same mass, height, age and sex can have basal rates that differ by some percent. An older formula, of 1919, gave values that were on the mean 5 percent above those measured in the study [@mifflin1990].

::: figure fig:bdy-bmr-mass {fig=b1-04-bmr-mass width=0.85}
The basal metabolic rate by @eq:bdy-mifflin, in watts, against the body mass, for women of $\qty{1.65}{m}$ and men of $\qty{1.80}{m}$, at the ages of 20 and 60 years. The dot is the woman of @ex:bdy-bmr. The study that gave the formula measured adults of 19 to 78 years [@mifflin1990].
:::

@fig:bdy-bmr-mass shows the formula in watts. Each extra kilogram adds $\qty{10}{kcal/d}$, or $\qty{0.48}{W}$. Each ten years of age take away $\qty{50}{kcal/d}$, or $\qty{2.4}{W}$. A man has a rate higher by $\qty{166}{kcal/d}$, or $\qty{8.0}{W}$, than a woman of the same mass, height and age. The mass without the fat predicts the rate better than the whole mass [@mifflin1990], and for the same mass men have on the mean more of it. The formula does not know the share of fat.

::: example ex:bdy-bmr (The basal rate of a student)
A woman of 20 years has the mass $\qty{60}{kg}$ and the height $\qty{165}{cm}$. Find her basal metabolic rate by @eq:bdy-mifflin, in kilocalories per day and in watts. Then find it for a man with the same data.

*Estimate.* The basal rate of an adult is somewhat below the $\qty{100}{W}$ of a whole day of @sec:bdy-food-energy, because the day has activity too.

*Solution.* By @eq:bdy-mifflin,
$$ \frac{P_\mathrm{B}}{\unit{kcal/d}} = 10 \times 60 + 6.25 \times 165 - 5 \times 20 - 161 = 600 + 1031.25 - 100 - 161 = 1370 . $$
In watts,
$$ P_\mathrm{B} = \frac{1370 \times \qty{4184}{J}}{\qty{86400}{s}} = \qty{66.3}{W} . $$
For the man, $s = +5$ in place of $-161$, so $P_\mathrm{B}$ is larger by $\qty{166}{kcal/d}$: $\qty{1536}{kcal/d}$, or $\qty{74.4}{W}$.

*Check.* Divide by the mass: $\qty{66.3}{W}/\qty{60}{kg} = \qty{1.11}{W/kg}$. We shall see that this is near the power of 1 MET.
:::

## Activities and the MET

When the body moves, its metabolic rate rises. A table of the power of every activity for every person would be enormous. Instead, tables give the ratio of the power of an activity to a resting power. The **metabolic equivalent** of an activity, or its MET value $n$, is this ratio. By the definition of the 2024 Adult Compendium of Physical Activities, $1$ MET is an oxygen use of $\qty{3.5}{mL}$ per kilogram of body mass per minute, "approximately 1.0 kcal/kg/h" [@herrmann2024]. So the metabolic power of an activity of $n$ MET is
$$ P_\mathrm{m} = n \times \qty{1}{kcal/(kg h)} \times m = 1.162\,n\,m\ \unit{W/kg} . $$ {#eq:bdy-met}
The factor is $\qty{4184}{J}/\qty{3600}{s} = \qty{1.162}{W}$ for each kilogram.

The two forms of 1 MET agree. In @sec:bdy-heart-and-breath we find that each litre of oxygen gives about $\qty{20.3}{kJ}$, a value computed from the formula of Weir [@weir1949]. Then $\qty{3.5}{mL}$ for each kilogram and minute gives $\qty{0.0035}{L} \times \qty{20300}{J/L}/\qty{60}{s} = \qty{1.18}{W}$ for each kilogram, near $\qty{1.162}{W/kg}$.

@eq:bdy-met holds under conditions. The MET values are means over many adults of 19 to 59 years [@herrmann2024], so for one person the power can differ by some tens of percent. The resting power of a person is often not exactly 1 MET: the woman of @ex:bdy-bmr has $\qty{1.11}{W/kg}$ at rest, a little below $\qty{1.162}{W/kg}$. And a MET value is for a steady activity, not for the first minutes of it.

::: figure fig:bdy-met-chart {fig=b1-04-met-chart width=0.85}
The MET values of 16 activities, from the 2024 Adult Compendium of Physical Activities [@pacompendium2024]. The dashed lines at 3 and 6 MET are the limits of moderate and of vigorous activity of the Compendium [@herrmann2024].
:::

The Compendium lists 1114 activities [@herrmann2024]. @fig:bdy-met-chart shows some of them. Sleeping and sitting quietly have 1.0 MET, walking at a normal pace 3 to 5 MET, and running at $\qty{16.1}{km/h}$ 14.8 MET [@pacompendium2024]. The Compendium calls activities of 1.0 to 1.5 MET sedentary, 1.6 to 2.9 light, 3.0 to 5.9 moderate, and 6.0 or more vigorous [@herrmann2024].

::: example ex:bdy-run-met (The energy of a run)
A person of $\qty{70}{kg}$ runs for $\qty{30}{min}$. The Compendium gives 9.3 MET for a run at 6 to 6.3 miles per hour, or 9.7 to $\qty{10.1}{km/h}$, and 10.5 MET at 6.7 miles per hour, or $\qty{10.8}{km/h}$ [@pacompendium2024]. Take $n = 10$, between the two. Find the metabolic power and the food energy of the run, in kilojoules and in kilocalories.

*Estimate.* At 1 MET the person uses about $\qty{70}{kcal}$ in an hour, so 10 MET for half an hour is about $10 \times \qty{35}{kcal} = \qty{350}{kcal}$.

*Solution.* By @eq:bdy-met,
$$ P_\mathrm{m} = 1.162 \times 10 \times \qty{70}{kg}\ \unit{W/kg} = \qty{813.4}{W} . $$
In $\qty{1800}{s}$, half an hour, the body uses $E = \qty{813.4}{W} \times \qty{1800}{s} = \qty{1.464}{MJ}$, or $\qty{350}{kcal}$, since $1464/4.184 = 350$.

*Check.* The run uses the food energy of $\qty{1464}{kJ}/\qty{5.44}{kJ/g} = \qty{269}{g}$ of cooked rice. At rest, near 1 MET, the body would use a tenth of this in the same half hour.
:::

A table of MET values gives the power of an activity for a given person. It says nothing about where the power goes. In a run, a part of it moves the body along and the rest becomes heat. In @sec:bdy-efficiency we find the shares.

## Large and small animals

The basal rate of a mouse is far smaller than that of a person, and that of a whale far larger. But it does not grow in proportion to the mass. In 1932 Kleiber compared the basal rates of 13 groups of animals, from a ring dove of $\qty{0.150}{kg}$ to a steer of $\qty{679}{kg}$ [@kleiber1932]. He found that they follow
$$ P_\mathrm{B} \propto m^{3/4} $$ {#eq:bdy-kleiber}
more closely than they follow the mass or the surface area of the body. With the mean constant of his table, $P_\mathrm{B} = \qty{71.8}{kcal/d} \times (m/\unit{kg})^{3/4}$ [@kleiber1932].

The rule holds for mammals and birds at rest, over the range of the data. It is a fit with a spread. In Kleiber's table the constant varies by about 8 percent from group to group, against 24 percent for the rule $m^{2/3}$ and 80 percent for a rate in proportion to the mass [@kleiber1932]. Volume F1 returns to the scaling of animals with their size.

::: figure fig:bdy-kleiber {fig=b1-04-kleiber width=0.8}
The basal metabolic rate against the body mass on logarithmic axes. The line $m^{3/4}$ is the rule of Kleiber with the constant $\qty{71.8}{kcal/d}$ [@kleiber1932]; the shaded band is the range of masses of his data. The lines $m^{2/3}$ and $m^1$ are drawn through the same point for comparison; they are model lines. The dots are the man and the woman of his table.
:::

On logarithmic axes a power law is a straight line, and its slope is the exponent (@fig:bdy-kleiber). Over the range of Kleiber's data, a factor of 4500 in mass, the lines $m^{2/3}$ and $m^1$ move far away from $m^{3/4}$. So the data can tell the three rules apart.

For a person of $\qty{70}{kg}$ the rule gives $71.8 \times 70^{3/4} = 71.8 \times 24.20 = \qty{1738}{kcal/d}$, or $\qty{84.1}{W}$. For the same mass and $m^{3/4}$, the rate per kilogram falls as $m^{-1/4}$. A mouse of $\qty{30}{g}$ has a mass smaller than that of a person of $\qty{60}{kg}$ by a factor of 2000. So by the rule each gram of mouse uses $2000^{1/4} = 6.69$ times the power of each gram of person. So a mouse needs far more food for its size than a person.

::: check chk:bdy-metabolic-rate
1. Find the basal metabolic rate of a man of 40 years, $\qty{80}{kg}$ and $\qty{180}{cm}$ by @eq:bdy-mifflin, in kilocalories per day and in watts.
2. Brisk walking has 4.8 MET. What is the metabolic power of a person of $\qty{55}{kg}$ who walks briskly?
3. An animal has 16 times the mass of another. By @eq:bdy-kleiber, how many times larger is its basal rate?
:::
