---
title: Heartbeats and lifetimes
---

A shrew eats close to its own mass in insects every day. An elephant eats grass and leaves, and it digests less than half of them. Which of the two eats more for its size? Kleiber's law answers at once, and it leads to the clocks of the body: the heart rate and the length of life.

## Power for each kilogram

Divide @eq:bio-kleiber by the mass. Each kilogram of an animal uses the power
$$ \frac{P}{m} = C m^{-1/4} . $$ {#eq:bio-per-kg}
The exponent is negative, so each kilogram of a large animal uses less power. The fit to the 422 mammals of `mammal-bmr` gives the exponent $-0.291 \pm 0.008$ (@fig:bio-per-kg). This is the exponent of the straight fit of @sec:bio-kleiber less 1, as it must be.

::: figure fig:bio-per-kg {fig=f1-08-per-kg width=0.8}
The resting power for each kilogram of the 422 mammals of `mammal-bmr`, on log axes. The line in the accent is the fit. The dashed line is Kleiber's law for each kilogram, with the shrew and the elephant of @ex:bio-shrew-elephant.
:::

::: example ex:bio-shrew-elephant (A shrew and an elephant)
Compare the power for each kilogram of a shrew of 10 g and of an elephant of 5 t, by @eq:bio-per-kg.

*The shrew.* $P/m = 3.475 \times 0.010^{-1/4} = \qty{11.0}{W/kg}$.

*The elephant.* $P/m = 3.475 \times 5000^{-1/4} = \qty{0.41}{W/kg}$.

*The ratio.* $(5000/0.010)^{1/4} = 26.6$.

*Meaning.* Each kilogram of shrew needs about 27 times the power of each kilogram of elephant. The food tells the same story. A common shrew of 5 g to 14 g eats 80 % to 90 % of its own mass each day [@mammalsociety2026]. An Asian elephant of 2.75 t to 5.4 t eats 74 kg to 150 kg, from 1.4 % to 5.5 % of its mass [@nationalzoo2026]. The two shares differ by a factor of 15 to 66. This is a rough test only. Insects give more energy for each kilogram than grass, and the elephant digests only about 44 % of its food.
:::

The same law answers the prediction at the start of the chapter. An elephant of 4 t has about 200 000 times the mass of a mouse of 20 g. It needs food for $200\,000^{3/4} \approx 9500$ times the power, so about 10 000 times the food, not 200 000 times.

## The heart rate

A small animal that burns fast must also pump its blood fast. In 1945 Samuel Brody gathered the heart rates of mammals at rest [@brody1945]. His fit is
$$ f = \qty{217}{min^{-1}} \times m^{-0.27} , $$ {#eq:bio-heart}
with $m$ in kilograms. Savage and colleagues found the exponent $-0.251$ in a larger set [@savage2004]. Both are close to $-1/4$. @fig:bio-heart plots Brody's law, from a mouse to a blue whale.

::: figure fig:bio-heart {fig=f1-08-heart width=0.8}
The resting heart rate of mammals by Brody's law, on log axes. The marks are the values of the law at the masses of four animals, not measurements.
:::

Why $-1/4$? Suppose that the heart is the same share of the mass in small and large animals. Then each beat pushes out a volume of blood that grows as $m$. But the blood must carry oxygen for a power that grows only as $m^{3/4}$. So the number of beats in each second must grow as $m^{3/4}/m = m^{-1/4}$.

## The length of life

Large animals also live longer. The data set `mammal-bmr` gives the longest recorded life of 1023 mammals. @fig:bio-lifespan plots them against the mass. The bats lie apart from the rest, because they live much longer than other mammals of their size. The whales and dolphins reach the largest masses and the longest lives, but they lie close to the line of the others.

::: figure fig:bio-lifespan {fig=f1-08-lifespan width=1}
The longest recorded life of 1023 mammals of `mammal-bmr` against the adult mass, on log axes. The hollow dots are the bats, and the crosses are the whales and dolphins. The line in the accent is the fit to the other 884 mammals. The person is marked.
:::

Without the bats and the whales, the fit gives $t_\text{life} \propto m^{0.196 \pm 0.006}$. Against this fit, the 102 bats lie on average 0.37 above the line in $\log_{10}$, so they live more than twice as long. The 37 whales and dolphins lie on average 0.02 below it, with a standard deviation of 0.14, so they sit on the line. They are left out of the fit only to compare it with the fit of De Magalhães and colleagues. Those authors left out the whales because most of their records come from animals in the wild, often found by indirect methods [@demagalhaes2007]. With the bats also left out, they found 0.193 in an earlier build of the same database. The exponent is close to $1/4$ but a little below it. The longest life is a record, not a mean. It grows with the number of animals that someone has watched, so the scatter is large.

## Heartbeats in a life

Multiply the heart rate by the length of life. If $f \propto m^{-1/4}$ and $t_\text{life} \propto m^{1/4}$, the number of heartbeats in a life,
$$ N_\mathrm{b} = f \, t_\text{life} , $$ {#eq:bio-beats}
does not depend on the mass. @fig:bio-heartbeats tests this with Brody's law for $f$ and the records of AnAge for $t_\text{life}$.

::: figure fig:bio-heartbeats {fig=f1-08-heartbeats width=0.8}
The heartbeats in the longest recorded life of 884 mammals, from Brody's law for the heart rate and the records of `mammal-bmr`, on log axes. The line in the accent is the fit, and the dashed line the median. The mouse, the person and the elephant are marked.
:::

The band is nearly flat. Its slope is $-0.074 \pm 0.006$, so an animal 1000 times heavier has about 40 % fewer beats. The median is $1.35 \times 10^{9}$ beats, and 80 % of the species lie between $0.71 \times 10^{9}$ and $2.8 \times 10^{9}$. Levine gave $7.3 \times 10^{8}$ beats for mammals, with a standard deviation of $5.6 \times 10^{8}$ [@levine1997]. Our median is larger, because a record life is longer than a typical one.

::: example ex:bio-beats (A mouse and an elephant)
AnAge gives a house mouse of 20.5 g the longest life 4.0 years, and an African elephant of 4.8 t the longest life 65 years. Find the heartbeats in each life with @eq:bio-heart.

*The mouse.* $f = 217 \times 0.0205^{-0.27} = \qty{620}{min^{-1}}$. A year has $5.26 \times 10^{5}$ minutes, so $N_\mathrm{b} = 620 \times 4.0 \times 5.26 \times 10^{5} = 1.30 \times 10^{9}$.

*The elephant.* $f = 217 \times 4800^{-0.27} = \qty{22.0}{min^{-1}}$, and $N_\mathrm{b} = 22.0 \times 65 \times 5.26 \times 10^{5} = 7.5 \times 10^{8}$.

*Meaning.* The elephant lives 16 times as long, and its heart beats 28 times more slowly. The two lives have heartbeats within a factor of 2 of each other. The number is a pattern in the data, not a fixed budget that each heart spends.
:::

The person is far off the band, with about $4.6 \times 10^{9}$ beats. A record life of 122 years and a heart near the value of the law make the human the exception. A law of averages says little about one species.

::: check chk:bio-life-times
1. A mouse has 25 g and a person 70 kg. By @eq:bio-per-kg, how many times more power does each kilogram of the mouse use?
2. A mammal of 400 kg has a resting heart rate of 40 per minute. Is this near Brody's law?
3. Why is the number of heartbeats in a life nearly the same for all mammals, in terms of two exponents?
:::
