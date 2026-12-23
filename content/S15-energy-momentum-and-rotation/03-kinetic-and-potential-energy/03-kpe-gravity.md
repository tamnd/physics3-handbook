---
title: Gravitational potential energy
---

Lift a book from a table onto a high shelf, and leave it there. It sits at rest, with no kinetic energy. Yet if it slides off, gravity speeds it up, and it lands hard on the floor. The work that you did to lift it is not lost: it waits in the height of the book, ready to come back as kinetic energy. This section names that store and shows how to measure it.

## The energy of height

Lift a body of mass $m$ by a height $h$. Gravity does $W_g = -m g h$ on it on the way up (@eq:wrk-gravity). Let it fall back, and gravity does $+m g h$, which becomes kinetic energy, as for the ball of @ex:kpe-ball. The work of gravity depends only on the change of height, not on the path. So the height of a body is a store of energy. The **gravitational potential energy** of a body of mass $m$ at a height $h$ is
$$ U_g = m g h . $$ {#eq:kpe-gravity}

Here $h$ is the height of the body above a level of zero that you choose, such as the floor. The rule holds near the surface of the Earth, where $g$ stays the same. This energy comes from the pull between the body and the Earth, so it belongs to the two of them together. People often say "the potential energy of the book" for short, and this chapter does too.

When the body moves up or down, its potential energy changes by $\Delta U_g = m g\,\Delta h$, where $\Delta h$ is the change of height, final minus initial. A rise makes $\Delta h$ positive, and gravity then does negative work. So the work of gravity is the change of potential energy with its sign reversed:
$$ W_g = -\Delta U_g . $$ {#eq:kpe-work-gravity}

Gravity does positive work on a falling body, and its potential energy falls by the same amount. Lift a book at a steady speed, and your hands do $+m g h$ while gravity does $-m g h$, so the kinetic energy stays the same. The work of your hands goes into the potential energy. Count the effect of gravity once only: either as the work of gravity, or as the change of potential energy, never both. They are two ways to write the same thing.

## The level of zero

Where is the height zero? Anywhere you like, as long as you keep the same level for the whole problem. A different level changes every value of $U_g$, but it changes them all by the same amount. So the change of $U_g$, the only part that the work of gravity sees, stays the same.

::: example ex:kpe-shelf (One shelf, three levels of zero)
A book of \qty{2.0}{kg} is moved from a table top \qty{0.80}{m} above the floor to a shelf \qty{2.00}{m} above the floor, @fig:kpe-shelf. Find its potential energy on the table and on the shelf, with the level of zero at the floor, at the table top and at the shelf. Find the change each time.

Inputs: $m = \qty{2.0}{kg}$; the table top \qty{0.80}{m} and the shelf \qty{2.00}{m} above the floor; $g = \const{g}$.

Estimate: the book rises about \qty{1.2}{m}, and its weight is about \qty{20}{N}, so the change is about \qty{24}{J}.

*Zero at the floor.* On the table $h = \qty{0.80}{m}$, and @eq:kpe-gravity gives $U_g = \qty{2.0}{kg} \times \const{g} \times \qty{0.80}{m} = \qty{15.696}{J}$. On the shelf $h = \qty{2.00}{m}$, and $U_g = \qty{39.24}{J}$.

*Zero at the table top.* On the table $h = 0$, so $U_g = 0$. On the shelf $h = \qty{1.20}{m}$, so $U_g = \qty{2.0}{kg} \times \const{g} \times \qty{1.20}{m} = \qty{23.544}{J}$.

*Zero at the shelf.* On the table the book is below the level of zero: $h = -\qty{1.20}{m}$, so $U_g = -\qty{23.544}{J}$. On the shelf $U_g = 0$.

| Level of zero | $U_g$ on the table (J) | $U_g$ on the shelf (J) | $\Delta U_g$ (J) |
| --- | --- | --- | --- |
| floor | 15.696 | 39.240 | 23.544 |
| table top | 0 | 23.544 | 23.544 |
| shelf | -23.544 | 0 | 23.544 |

Units: a kilogram times $\mathrm{m/s^2}$ times a metre is a newton metre, a joule.

Check: each change equals $m g$ times the rise of \qty{1.20}{m}, \qty{23.544}{J}, or about \qty{23.5}{J}. This agrees with the estimate.
:::

::: figure fig:kpe-shelf {fig=s15-03-shelf width=1}
The book of @ex:kpe-shelf on the table, drawn dashed, and on the shelf, with three choices of the level of zero. (a) The floor. (b) The table top. (c) The shelf. The numbers are the values of $U_g$ in joules: they differ from part to part, but compare the change from the table to the shelf.
:::

A negative potential energy is no problem. It only says that the body is below the level of zero. Pick the level that makes the work easiest, often the lowest point of the motion, so that no value is negative.

## A climb

::: example ex:kpe-hiker (A hiker climbs a hill)
A hiker of \qty{60}{kg} climbs from a valley to a top \qty{300}{m} higher, @fig:kpe-hiker. Find the change of her potential energy, and the work of gravity on her.

Inputs: $m = \qty{60}{kg}$; $\Delta h = +\qty{300}{m}$; $g = \const{g}$.

Estimate: her weight is about \qty{600}{N}, so the change is about $\qty{600}{N} \times \qty{300}{m} = \qty{180}{kJ}$.

*The change.* Over \qty{300}{m}, $g$ changes too little to count. By @eq:kpe-gravity, for a change of height,
$$ \Delta U_g = m g\,\Delta h = \qty{60}{kg} \times \const{g} \times \qty{300}{m} = \qty{176.58}{kJ} \approx \qty{177}{kJ} . $$

*The work of gravity.* By @eq:kpe-work-gravity, $W_g = -\Delta U_g = -\qty{176.58}{kJ}$.

Units: a newton times a metre is a joule.

Check: the result is close to the estimate. Neither the level of zero nor the path changes it: a gentle path and a steep path to the same top give the same change.
:::

::: figure fig:kpe-hiker {fig=s15-03-hiker width=0.9}
The hiker of @ex:kpe-hiker at the foot of the hill and at the top, \qty{300}{m} higher. Two paths lead up, a long gentle one and a short steep one. Only the rise counts for the change of $U_g$.
:::

Her legs do at least this much work to lift her, and her body uses more energy from food than that, since working muscles also warm the body. Chapter 4 follows that energy, and Chapter 5 asks how fast it is used.

::: check chk:kpe-gravity
1. A box of \qty{3.0}{kg} sits on a shelf \qty{1.5}{m} above the floor. Find its potential energy, with the level of zero at the floor.
2. Find the potential energy of the box of question 1 with the level of zero at the ceiling, \qty{2.5}{m} above the floor.
3. A ball of \qty{0.50}{kg} falls from \qty{2.0}{m} above the floor to the floor. Find the change of its potential energy and the work of gravity on it.
4. Two students choose different levels of zero for the same lift. Must their values of $U_g$ agree? Must their changes of $U_g$ agree?
5. A lift carries a person of \qty{70}{kg} up by \qty{12}{m}. Find the change of the potential energy of the person.
:::
