---
title: Joule's experiment
---

The warming that Joule measured in 1849 was about a third of a kelvin. His thermometers were glass tubes of mercury, read by eye. Yet his result came within \qty{0.7}{\%} of the modern value, as @sec:hwk-first-law reported. How did he reach such accuracy? This section follows one series of his experiments, the 40 trials with water, in his own numbers [@joule1850]. We look at the apparatus, the losses that he corrected and the spread of the trials.

## The paddle wheel

At the heart of the apparatus is the paddle wheel of @fig:hwk-paddle, drawn after Joule's plate. It was made of brass and turned on an upright axle inside a copper can. Eight sets of arms turned with the axle, and between them stood four sets of fixed vanes. The vanes kept the water from being carried round with the arms. So each turn churned the water hard, and the work went into eddies that soon died away as internal energy.

::: figure fig:hwk-paddle {fig=t1-03-paddle width=1}
Joule's paddle wheel, after Figs. 1 and 2 of his paper of 1850, simplified [@joule1850]. (a) A section through the copper can. The arms on the axle turn between the fixed vanes that reach in from the wall. (b) The plan from above, with eight arms that turn and four fixed vanes at the wall.
:::

Two lead weights of about \qty{13.2}{kg} each hung from cords. Each cord ran over a wooden pulley \qty{0.30}{m} across, and wound round a roller on the axle above the can. The weights fell about \qty{1.60}{m} to the floor and turned the wheel as they went. Joule then freed the roller from the axle, wound the weights up again and fixed it once more. Twenty falls made one trial, which took 35 minutes, and he read a thermometer in the can before and after it. With practice he could read a change of about 1/200 of a degree Fahrenheit, or \qty{0.003}{K}.

## The losses that Joule corrected

The aim was plain: divide the work of the falling weights by the warming of the water. But any energy that went astray would bias the answer. Joule tracked down each such loss and measured its size.

- *Heat from the room.* The can was not perfectly insulated. If the room was warmer than the water, the water gained heat from it as well as work from the wheel. So after each trial Joule left the can for another 35 minutes with the wheel at rest. The change in this *radiation trial* showed how much the room gave, and he took it off the warming.
- *The friction of the pulleys.* Part of the work of the weights went into the axles of the pulleys, not into the water. Joule measured this friction in a separate test. It matched a weight of \qty{184}{g}, so he counted the weights as that much lighter.
- *The speed at the floor.* The weights reached the floor at \qty{6.1}{cm/s}, and their kinetic energy was lost there. That energy equals the work of a fall of \qty{0.19}{mm}, so he took that off the height of each fall.
- *The spring of the cords.* The cords stretched under the weights. When a weight came to rest on the floor, its cord sprang back and turned the wheel a little further. Joule added this work, \qty{1.15}{J} for each fall.
- *The can and the wheel.* They warmed with the water, so they took part of the energy too. From their masses and the heat that copper and brass need to warm, Joule found them worth \qty{0.275}{kg} of extra water.

Joule also added 0.0009 of a degree Fahrenheit to each warming. Most of it was because the room, compared with the can, had been a little warmer during the radiation trials.

::: example ex:hwk-joule-trial (One of Joule's trials)
In trial 27 of Joule's Table I the weights fell 1263.99 inches in all, which is \qty{32.105}{m}. The water warmed by 0.569 degrees Fahrenheit, and by 0.004 degrees in the radiation trial. The weights were \qty{26.318}{kg} together, and the water \qty{6.041}{kg}. Find the work per kilogram of water per kelvin, and the size of each correction.

*Solve.* Less \qty{0.184}{kg} for the pulleys, the weights pull with the weight of \qty{26.134}{kg}. Their fall, less $20 \times \qty{0.19}{mm} = \qty{3.9}{mm}$ for the speed at the floor, is \qty{32.101}{m}. With $20 \times \qty{1.15}{J} = \qty{23}{J}$ for the cords, the work is
$$ W = \qty{26.134}{kg} \times \qty{9.81}{m/s^2} \times \qty{32.101}{m} + \qty{23}{J} = \qty{8253}{J} . $$
The warming is $0.569 - 0.004 + 0.0009 = 0.5659$ degrees Fahrenheit. A kelvin is 1.8 Fahrenheit degrees, so $\Delta T = \qty{0.3144}{K}$. With the can and the wheel, the mass is $m = \qty{6.041}{kg} + \qty{0.275}{kg} = \qty{6.316}{kg}$. So
$$ \frac{W}{m\,\Delta T} = \frac{\qty{8253}{J}}{\qty{6.316}{kg} \times \qty{0.3144}{K}} = \qty{4156}{J/(kg.K)} . $$

*Check.* Leave out each correction in turn. Without the can and the wheel, the result comes out \qty{4.5}{\%} too high. Without the radiation trial it is \qty{0.7}{\%} too low, and without the friction of the pulleys \qty{0.7}{\%} too high. The cords change it by \qty{0.3}{\%}, and the speed at the floor by \qty{0.01}{\%}. Over all 40 trials the room mattered more than here, about \qty{2.3}{\%} of the warming.
:::

## Forty trials

Why not stop at one trial? The thermometer reads to about \qty{0.003}{K}, and the warming is about \qty{0.31}{K}, so a single reading is uncertain by about \qty{1}{\%}. The room also drifted in ways that the radiation trial caught only roughly. So Joule repeated the whole procedure 40 times. @fig:hwk-trials shows the result of each trial, reduced as in @ex:hwk-joule-trial.

::: figure fig:hwk-trials {fig=t1-03-trials width=0.8}
The work per kilogram of water per kelvin from each of Joule's 40 trials with water, reduced as in @ex:hwk-joule-trial. These are real data, from his Table I [@joule1850]. The solid line is their mean, \qty{4165}{J/(kg.K)}, and the band spans one standard deviation, \qty{77}{J/(kg.K)}, on each side. The dashed line is the modern value, \qty{4186}{J/(kg.K)}.
:::

The trials scatter from \qty{4025}{J/(kg.K)} to \qty{4364}{J/(kg.K)}. Their standard deviation is \qty{77}{J/(kg.K)}, or \qty{1.8}{\%}, and 29 of the 40 lie within it. The mean of 40 trials is better than any one of them. Its uncertainty is the standard deviation divided by $\sqrt{40}$, which gives \qty{12}{J/(kg.K)}, or \qty{0.3}{\%}.

Joule worked from the totals of the table, not from each trial, and made one last small step. He had weighed the water and the lead in air, and he reduced his result to weighings in a vacuum. That lowers it by \qty{0.12}{\%}. His final value was 772.692 foot-pounds of work for each pound of water warmed by one degree Fahrenheit. In SI units that is \qty{4157}{J/(kg.K)}, \qty{0.7}{\%} below the modern value.

That gap is more than twice the uncertainty of the mean. Chance in the readings does not explain it well, so some small error that was the same in every trial probably remained. Repeating a trial shrinks the scatter, but it cannot remove an error that every trial shares.

## The mechanical equivalent of heat

In Joule's time heat had its own unit. In Britain one unit of heat warmed one pound of water by one degree Fahrenheit. In France the calorie warmed one gram of water by one degree Celsius. The ratio of work to heat was then a number that had to be measured.

::: definition def:hwk-mechanical-equivalent (Mechanical equivalent of heat)
The **mechanical equivalent of heat** is the work that gives a body the same warming as one unit of heat. The work is done with no heat crossing the boundary.
:::

In Joule's units it was 772 foot-pounds for each unit of heat. With the calorie it is \qty{4.157}{J}, against the modern \qty{4.186}{J}. @fig:hwk-history follows his values from 1843 to 1878.

::: figure fig:hwk-history {fig=t1-03-history width=0.8}
Joule's values of the mechanical equivalent of heat, in joules per kilogram of water per kelvin. In 1843 he used a coil turned between magnets and water forced through narrow tubes [@joule1843]. In 1845 he used his first paddle wheel and the cooling of air as it expands [@joule1845]. The paddle-wheel values (filled dots) follow in 1847, 1850 and 1878 [@joule1847; @joule1850; @joule1878]. The dashed line is the modern value.
:::

The early values spread widely, from \qty{4143}{J/(kg.K)} to \qty{4788}{J/(kg.K)}. As Joule improved the paddle wheel and the thermometers, they closed in. In 1878, with a new apparatus, he found 772.55 foot-pounds, within \qty{0.02}{\%} of his value of 1850. The two agree with each other far better than either agrees with the modern value. Again repeatability is not the same as accuracy.

Today heat is measured in joules, like every other energy, so no conversion is left to measure. The number that Joule found has become a property of water: the energy that warms one kilogram of it by one kelvin. Chapter 4 calls it the specific heat capacity. The calorie survives in chemistry and, as the kilocalorie, on food labels. It is now defined as \qty{4.184}{J}.

## Warm water at the foot of a fall

Joule saw the same process outside the laboratory. A river that falls over a cliff loses potential energy. At the bottom the splash and the eddies turn it into internal energy, as the paddle wheel did.

::: example ex:hwk-niagara (The water of Niagara)
In 1845 Joule wrote that the Niagara should be about one fifth of a degree Fahrenheit warmer after its fall of 160 feet [@joule1845]. Check his estimate with the modern value. The fall is \qty{48.8}{m}.

*Solve.* Each kilogram of water that falls \qty{48.8}{m} loses the potential energy
$$ gh = \qty{9.81}{m/s^2} \times \qty{48.8}{m} = \qty{479}{J/kg} . $$
At the foot of the fall this energy goes into the water, with no heat. It takes \qty{4186}{J} to warm a kilogram of water by \qty{1}{K}, so
$$ \Delta T = \frac{\qty{479}{J/kg}}{\qty{4186}{J/(kg.K)}} = \qty{0.11}{K} . $$

*Check.* One fifth of a degree Fahrenheit is $0.2/1.8 = \qty{0.11}{K}$, so Joule's estimate holds. The mass cancels, so the warming is the same for a trickle and for the whole river. A thermometer would struggle to find it, since spray, evaporation and the air change the temperature of the river by more.
:::

::: check chk:hwk-joule
1. Why did Joule fit fixed vanes inside the can, between the turning arms?
2. In a radiation trial the wheel stands still, yet the water warms a little. Where does that energy come from, and what did Joule do with the reading?
3. Two weights of \qty{13.1}{kg} each fall \qty{1.60}{m}, twenty times. Find the work that gravity does on them, with $g = \qty{9.81}{m/s^2}$.
4. That work goes into \qty{6.30}{kg} of water. With \qty{4186}{J/(kg.K)}, by how much does the water warm?
5. Joule's 40 trials have a standard deviation of \qty{1.8}{\%}. Find the uncertainty of their mean. Can chance in the readings explain a gap of \qty{0.7}{\%} from the modern value?
6. How high must a waterfall be for its water to warm by \qty{1}{K}?
:::
