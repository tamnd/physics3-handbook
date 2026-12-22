---
title: Food energy
---

A car gets its energy from its fuel, and the body gets its energy from food. The label on a packet of food states this energy for each $\qty{100}{g}$, in two units, the kilojoule and the kilocalorie. In this section we read such a label and find where its numbers come from. Then we turn the energy of a food into the height of a climb, and the energy of a day into a mean power.

## Joules and calories

The **food energy** of a food is the energy that the body can get from it. It is less than the heat that the food gives when it burns in a flame, because a part of the food leaves the body in the faeces and the urine without being used.

The unit of energy in physics is the joule. Food tables and labels also use the kilocalorie, an old unit of heat. In this book we use the thermochemical kilocalorie,
$$ \qty{1}{kcal} = \qty{4.184}{kJ} . $$
The "Calorie" with a capital C on many labels in the United States is the same kilocalorie. So a food of $\qty{100}{kcal}$ gives $\qty{418.4}{kJ}$. When you read a food energy in kilocalories, multiply by about 4 to get kilojoules.

## The energy from the nutrients

The food energy of a food comes from four groups of nutrients: fat, carbohydrate, protein and alcohol. Fibre gives a little energy too, because bacteria in the gut break down a part of it. For each gram of a nutrient there is a mean energy, its energy factor $f_i$. If a food has the mass $m_i$ of nutrient $i$, its food energy is
$$ E = \sum_i f_i m_i , $$ {#eq:bdy-food-energy}
where the sum runs over fat, carbohydrate, protein, fibre and alcohol.

The rules for food labels in the European Union fix the factors [@eu2011]. Fat gives $\qty{37}{kJ/g}$, or $\qty{9}{kcal/g}$. Carbohydrate and protein each give $\qty{17}{kJ/g}$, or $\qty{4}{kcal/g}$. Alcohol gives $\qty{29}{kJ/g}$, or $\qty{7}{kcal/g}$, and fibre $\qty{8}{kJ/g}$, or $\qty{2}{kcal/g}$. The factors in kilojoules and in kilocalories are rounded each on its own, so they do not keep the ratio 4.184: $17/4 = 4.25$ and $37/9 = 4.11$.

The factors are mean values for each group of nutrients. A gram of the fat in butter and a gram of the fat in almonds give nearly, but not exactly, the same energy. The body does not use the protein of all foods equally well, and it does not use all the fibre. So @eq:bdy-food-energy gives the food energy to some percent, not exactly. It holds for foods of a normal diet. It needs the carbohydrate without the fibre, because the fibre has its own, smaller factor.

::: figure fig:bdy-food-label {fig=b1-04-food-label width=0.6}
A model label of a cereal bar, of the kind printed on packets in Europe. It states the energy for each $\qty{100}{g}$ in kilojoules and kilocalories, then the mass of fat, carbohydrate, fibre and protein. The values are model values for this book, not those of a real product.
:::

::: example ex:bdy-label (Check a label)
@fig:bdy-food-label shows a model label of a cereal bar. For each $\qty{100}{g}$ it states $\qty{12}{g}$ of fat, $\qty{55}{g}$ of carbohydrate, $\qty{4.0}{g}$ of fibre and $\qty{8.0}{g}$ of protein. Find the food energy from the factors, in kilojoules and in kilocalories, and compare it with the label.

*Estimate.* Fat gives about $\qty{40}{kJ/g}$ and the other nutrients about $\qty{20}{kJ/g}$. So $(12 \times 40 + 67 \times 20)\,\unit{kJ} \approx \qty{1800}{kJ}$, a little above the label, since some of the 67 grams is fibre.

*Solution.* By @eq:bdy-food-energy with the factors in kilojoules,
$$ E = (37 \times 12 + 17 \times 55 + 8 \times 4.0 + 17 \times 8.0)\,\unit{kJ} = (444 + 935 + 32 + 136)\,\unit{kJ} = \qty{1547}{kJ} . $$
With the factors in kilocalories,
$$ E = (9 \times 12 + 4 \times 55 + 2 \times 4.0 + 4 \times 8.0)\,\unit{kcal} = (108 + 220 + 8 + 32)\,\unit{kcal} = \qty{368}{kcal} . $$
Both agree with the label. The sugars and the saturates add nothing more, because they are a part of the carbohydrate and of the fat. Salt gives no energy.

*Check.* $\qty{368}{kcal}$ is $368 \times \qty{4.184}{kJ} = \qty{1540}{kJ}$, not $\qty{1547}{kJ}$. The two columns of a label need not agree to the last digit, because the factors in kilocalories are rounded: $37/4.184 = 8.84$, not 9.
:::

The tables of a food agency do not use the mean factors of the rules for labels. They use factors for each kind of food. Take a banana. The tables of the US Department of Agriculture state, for each $\qty{100}{g}$, $\qty{22.8}{g}$ of carbohydrate, of which $\qty{2.6}{g}$ is fibre, $\qty{1.09}{g}$ of protein and $\qty{0.33}{g}$ of fat [@usda2019sr]. Without the fibre, the carbohydrate is $\qty{20.2}{g}$. With the mean factors,
$$ E = 17 \times 20.2 + 17 \times 1.09 + 37 \times 0.33 + 8 \times 2.6 = \qty{394.9}{kJ} , $$
but the table states $\qty{371}{kJ}$ [@usda2019sr]. The two differ by 6 percent. This is the size of the error of the mean factors for one food.

## Food as a height

Energy and work have the same unit, so we can ask how high the energy of a food could lift you. If you climb a height $h$, gravity does the work $-mgh$ on you, by @eq:work-gravity, and your muscles must do the work $mgh$. The muscles turn only a part $\eta$ of the food energy into work; we find $\eta$ in @sec:bdy-efficiency. With $\eta E = mgh$, a food energy $E$ lifts a body of mass $m$ by
$$ h = \frac{\eta E}{m\const{g}} . $$ {#eq:bdy-climb}
This rule assumes that all of the food energy goes to the climb at the efficiency $\eta$. It leaves out the energy that the body uses at rest during the climb, and the work of the arms and the legs that does not lift the body. So it gives the largest height, not a typical one.

::: example ex:bdy-banana (How far up does a banana take you?)
A person of $\qty{60}{kg}$ eats a medium banana of $\qty{118}{g}$ and climbs the stairs of a tall building. The banana has $\qty{371}{kJ}$ for each $\qty{100}{g}$ [@usda2019sr]. Take $\eta = 0.25$, a model value that we test in @sec:bdy-efficiency. How high could the person climb on the energy of the banana? How many floors of $\qty{3}{m}$ is this?

*Estimate.* The banana has about $\qty{400}{kJ}$, and a quarter of it, $\qty{100}{kJ}$, is work. Lifting $\qty{600}{N}$ by $\qty{100}{m}$ takes $\qty{60}{kJ}$. So the height is somewhat less than $\qty{200}{m}$.

*Solution.* The banana has
$$ E = 1.18 \times \qty{371}{kJ} = \qty{437.8}{kJ} , $$
or $\qty{105}{kcal}$, since $437.8/4.184 = 105$. By @eq:bdy-climb,
$$ h = \frac{0.25 \times \qty{437.8}{kJ}}{\qty{60}{kg} \times \const{g}} = \qty{186}{m} . $$
This is $\qty{186}{m}/\qty{3}{m} = 62$ floors.

*Check.* One floor needs the work $\qty{60}{kg} \times \const{g} \times \qty{3}{m} = \qty{1766}{J}$, and the food energy $\qty{1766}{J}/0.25 = \qty{7.06}{kJ}$. This is 1.6 percent of the banana. In the Predict question, the answer is "many tens of floors".
:::

@fig:bdy-food-climb shows the same sum for six foods. The foods with much water, such as an apple or cooked rice, give some hundred metres for each $\qty{100}{g}$. Foods with much fat, such as almonds and butter, give more than a kilometre. Fat has more than twice the energy factor of carbohydrate and protein, and these foods contain little water.

::: figure fig:bdy-food-climb {fig=b1-04-food-climb width=0.85}
The food energy in $\qty{100}{g}$ of six foods, from the tables of the US Department of Agriculture [@usda2019sr]. The number at the end of each bar is the height that a person of $\qty{60}{kg}$ could climb with this energy by @eq:bdy-climb, with the model value $\eta = 0.25$.
:::

The heights are large, and so a climb uses little food. A person who climbs ten floors a day, $\qty{30}{m}$, at $\qty{60}{kg}$ and $\eta = 0.25$ uses $\qty{60}{kg} \times \const{g} \times \qty{30}{m}/0.25 = \qty{70.6}{kJ}$ of food energy. This is the energy in $\qty{70.6}{kJ}/\qty{5.44}{kJ/g} = \qty{13.0}{g}$ of cooked rice, for all ten floors.

## A day of food as a power

The energy of food over a time $t$ gives a mean power
$$ \bar P = \frac{E}{t} . $$ {#eq:bdy-mean-power}
This is @eq:power for a mean over a long time. It holds for any energy and time; it says nothing about how the power changes within the time.

The labels in the European Union use a reference intake of $\qty{8400}{kJ}$, or $\qty{2000}{kcal}$, for the energy of a day of an adult [@eu2011]. It is a reference for the label, not the need of a given person.

A day of $\qty{2000}{kcal}$ is $2000 \times \qty{4.184}{kJ} = \qty{8.368}{MJ}$. A day is $\qty{86400}{s}$, so by @eq:bdy-mean-power
$$ \bar P = \frac{\qty{8.368}{MJ}}{\qty{86400}{s}} = \qty{96.9}{W} . $$
A person who eats $\qty{2000}{kcal}$ a day and keeps the same mass makes, on the mean, about $\qty{100}{W}$, the power of an old light bulb. All of this power leaves the body in the end, nearly all of it as heat. The person in a room is a heater of $\qty{100}{W}$, which is why a full lecture hall gets warm.

The power is not the same at all times of the day. It is smallest in sleep, and it rises when the person walks, climbs or runs. @fig:bdy-day-power shows a model day. Each bar has the width of the time of an activity and the height of its power. So the area of each bar is the energy of the activity, and the sum of the areas is the energy of the day. The dashed line is the mean power by @eq:bdy-mean-power. In @sec:bdy-metabolic-rate we find the power of each activity. The model day has the mean power $\qty{108}{W}$, or $\qty{108}{W} \times \qty{86400}{s} = \qty{9.33}{MJ} = \qty{2230}{kcal}$ in the day. This is more than the reference day of the label, because the model day has an hour on a bicycle.

::: figure fig:bdy-day-power {fig=b1-04-day-power width=0.9 interactive=bdy-day-power}
The metabolic power of a model day of a person of $\qty{60}{kg}$. Each bar is as wide as the time of an activity and as high as its power, from the MET values of @sec:bdy-metabolic-rate [@pacompendium2024]. The hours are model values. The dashed line is the mean power of the day, $\qty{108}{W}$.
:::

The body does not burn its food at once. It stores the energy of a meal as sugar in the liver and the muscles and as fat, and it draws on these stores over the day. So the power of the body follows the activity, not the meals. If the food energy of many days is larger than the energy that the body uses, the rest goes to the stores, and the body gains mass. This is conservation of energy, with the body as the system.

::: check chk:bdy-food-energy
1. A yoghurt has $\qty{4.0}{g}$ of fat, $\qty{14}{g}$ of carbohydrate and $\qty{4.5}{g}$ of protein for each $\qty{100}{g}$, and no fibre. Find its food energy for each $\qty{100}{g}$ in kilojoules with the mean factors.
2. By @eq:bdy-climb, which climbs higher on the same food, a person of $\qty{50}{kg}$ or one of $\qty{80}{kg}$? By what factor?
3. A person eats $\qty{2500}{kcal}$ a day and keeps the same mass. What is the mean power of the body?
:::
