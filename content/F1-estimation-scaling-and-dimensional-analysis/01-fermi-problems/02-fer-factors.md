---
title: Breaking a problem into factors
---

The second step of an estimate is the one that needs thought. A good break turns a question that you cannot answer into factors that you can. Two rules help. Each factor must be something that you have seen, used or counted, in a form that you can picture. And each factor must have a unit, so that the units of the product give the unit of the answer.

## The tree of an estimate

Draw the break as a tree. The root is the quantity that you want. Below it are the factors that give it, and below each factor are the factors that give that one, until each leaf is a number that you can guess. Write the unit on each box. A box that is a product of the boxes below it has, as its unit, the product of their units. If the units do not work out, a factor is missing or upside down.

@fig:fer-tuner-tree of @sec:fer-first-estimate is a tree of this kind. Its leaves are the size of a home, the fraction of homes with a piano, the tunings of a piano in a year and the work of a tuner. None of these is the number of tuners, and each is a thing that you know from daily life or can picture.

A leaf is good when you can bound it from your own life. "The number of pianos in Chicago" is a poor leaf: you have never seen it. "The fraction of homes with a piano" is a good leaf. Think of the homes of your friends, and count how many of them have a piano. The count is small, but it gives a bound. Mahajan calls this the rule of divide and conquer [@mahajan2010, Chapter 1]. You break a hard problem into easy ones, and you stop when each piece is easy.

## The mass of the air in a room

::: example ex:fer-air (The air in a classroom)
Estimate the mass of the air in a classroom, with the density of air $\rho = \qty{1.2}{kg/m^3}$ at room temperature.

*Break.* The mass is the volume times the density, and the volume of a room is its length times its width times its height: $m = L W H \rho$.

*Guess.* A classroom for 30 students is 7 to 10 m long, 6 to 8 m wide, and 2.7 to 3.3 m high. The geometric means of the bounds are
$$ L = \sqrt{\qty{7}{m} \times \qty{10}{m}} = \qty{8.37}{m}, \quad W = \sqrt{\qty{6}{m} \times \qty{8}{m}} = \qty{6.93}{m}, \quad H = \sqrt{\qty{2.7}{m} \times \qty{3.3}{m}} = \qty{2.98}{m} . $$
*Multiply.* The volume is $V = L W H = \qty{173}{m^3}$, and the mass is
$$ m = V \rho = \qty{208}{kg} . $$
*Check the units.* $\mathrm{m} \times \mathrm{m} \times \mathrm{m} \times \mathrm{kg/m^3} = \mathrm{kg}$. The air in the room has the mass of about three adults. Its weight is not felt, because the air presses on all sides of each body in the room.
:::

@fig:fer-air-tree shows the tree. The density of air is a fact that you can look up, so it is a leaf with no bounds. The three lengths are guesses. The room of Question 9 of @sec:f1-are-you-ready was smaller, with \qty{60}{kg} of air. The answer of a Fermi problem depends on the definition: a hall for 300 students holds ten times as much air.

::: figure fig:fer-air-tree {fig=f1-01-air-tree width=0.8}
The tree of @ex:fer-air. The root, in the accent, is the mass of the air. The volume is the product of three lengths, each with its bounds and the geometric mean; the density of air is known.
:::

## Two trees for one question

A question has more than one tree, and a second tree is the best check of the first. If two trees with different leaves give answers that agree within their uncertainty, both are likely right. If they disagree, one has a wrong leaf, or a part of the question that it did not count.

::: example ex:fer-city-water (The water of a city)
Estimate the water that a city of $P = 1.0 \times 10^{6}$ people uses in a day, by two trees (@fig:fer-water-trees).

*Tree A, by the people.* Each person uses water at home, and the city uses more for offices, shops, factories, parks and the water that leaks from the pipes. A person uses 100 to 300 litres at home in a day: a shower of 5 to 10 minutes takes 40 to 80 litres, and a toilet takes 6 to 9 litres a flush. The geometric mean is $u = \sqrt{\qty{100}{L} \times \qty{300}{L}} = \qty{173}{L}$ a day. The city as a whole uses 1.5 to 3 times what the homes use, with the geometric mean $r = \sqrt{1.5 \times 3} = 2.12$. So the city uses
$$ Q_A = P u r = \qty{3.7e8}{L} $$
in a day, which is $\qty{3.7e5}{m^3}$.

*Tree B, by the pipes.* The water comes into the city through 1 to 4 large pipes, with the geometric mean $n = 2$. Each pipe is 1 to 2 m across, with the geometric mean $d = \sqrt{\qty{1}{m} \times \qty{2}{m}} = \qty{1.41}{m}$, and the water flows at 1 to 3 m/s, with the geometric mean $v = \sqrt{\qty{1}{m/s} \times \qty{3}{m/s}} = \qty{1.73}{m/s}$. The area of a pipe is $A = \pi d^2/4 = \qty{1.57}{m^2}$, and in a day of $\Delta t = \qty{86400}{s}$ the pipes bring
$$ Q_B = n A v \Delta t = \qty{4.7e5}{m^3} . $$
*Compare.* The two trees agree within a factor of 1.3. The city uses about $\qty{4e5}{m^3}$ of water in a day, about 400 litres for each person.
:::

::: figure fig:fer-water-trees {fig=f1-01-water-trees width=1}
Two trees for the water of a city of one million people, from @ex:fer-city-water. (a) By the people: the use at home of each person, times the ratio of the use of the city to the use of the homes. (b) By the pipes: the number of large pipes, the area of each and the speed of the water. The roots, in the accent, agree within a factor of 1.3.
:::

The two trees share no leaf. Tree A knows nothing of pipes, and tree B knows nothing of showers. That is why their agreement means something. @sec:fer-checking compares both with the water of New York, and the lab of this chapter measures the first leaf of tree A in your home.

Tree B has a second lesson. The diameter $d$ enters the area as $d^2$, so a guess of $d$ that is wrong by a factor of 1.4 makes the area wrong by a factor of 2. A leaf that enters a tree twice, or with a power, carries more weight than a leaf that enters once. @sec:fer-errors-cancel puts a number on this.

## Leaves to avoid

Some breaks do not help. A tree whose leaves are as hard as the root has not moved the problem. "The number of tuners is the number of pianos divided by the pianos of one tuner" is a correct break, but it needs two numbers that you cannot guess. Go one more level down until each leaf is a thing that you know.

A leaf that hides an assumption is also a risk. "Each home has one piano" is a leaf with the value 1 and no bounds, and it is far from the truth. Write each leaf with its bounds, even when you feel sure, and you will see such leaves at once.

::: estimate est:fer-heartbeats (The heartbeats of a life)
How many times does a human heart beat in a life? A heart at rest beats 60 to 100 times a minute, with the geometric mean $R = 77.5$ beats per minute. A life lasts 70 to 85 years, with the geometric mean $T = 77.1$ years. A year has $5.26 \times 10^{5}$ minutes, so the heart beats
$$ N = R T \times 5.26 \times 10^{5} = 3.1 \times 10^{9} $$
times in a life, about three thousand million times. The units: beats per minute times years times minutes per year gives beats.
:::

::: check chk:fer-factors
1. Draw a tree for the number of words in a book of 300 pages, with the unit of each box.
2. A student breaks the mass of the air in a room as $m = L W H/\rho$. Find the mistake from the units.
3. In tree B of @ex:fer-city-water, a pipe of 1 m across and a pipe of 2 m across differ by what factor in their area?
:::
