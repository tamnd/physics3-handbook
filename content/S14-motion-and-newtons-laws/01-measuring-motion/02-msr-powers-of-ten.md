---
title: Large and small numbers
---

Motion happens on many scales of time. A fast camera shutter is open for about one thousandth of a second, 0.001 s. A day lasts 86 400 s, and a year about 31 600 000 s. Numbers with many zeros are hard to read and easy to copy wrong, so scientists write them with powers of ten.

## Scientific notation

A number in **scientific notation** is a number from 1 to 10 times a power of ten:
$$ a \times 10^{n}, \quad \text{with } 1 \le a < 10 \text{ and } n \text{ a whole number}. $$
The power $n$ tells how many places the decimal point moves. A positive $n$ moves it to the right, and a negative $n$ moves it to the left. So
$$ 86\,400 = 8.64 \times 10^{4}, \qquad 0.001 = 1 \times 10^{-3}, \qquad 0.146 = 1.46 \times 10^{-1}. $$
A negative power means one divided by the power: $10^{-3} = 1/10^{3} = 1/1000$. On a calculator, the EE or EXP button enters the power of ten: for $8.64 \times 10^{4}$, press 8.64, EE, 4.

To multiply two numbers in scientific notation, multiply the two numbers and add the powers. To divide, divide the numbers and subtract the powers. For example,
$$ (3 \times 10^{4}) \times (4 \times 10^{-2}) = 12 \times 10^{2} = 1.2 \times 10^{3}. $$
The last step puts the result back in scientific notation, with a number from 1 to 10 in front.

## Prefixes

A **prefix** in front of a unit multiplies the unit by a power of ten. A kilometre is $10^{3}$ metres, and a millisecond is $10^{-3}$ seconds. Each prefix has a symbol that goes in front of the symbol of the unit, as km and ms. The table gives the prefixes of this book; the common ones go in steps of $10^{3}$, and centi is the exception.

| Prefix | Symbol | Factor | Example |
| --- | --- | --- | --- |
| giga | G | $10^{9}$ | 1 Gs is about 32 years |
| mega | M | $10^{6}$ | 1 Mm is a little less than the straight distance from Hanoi to Ho Chi Minh City |
| kilo | k | $10^{3}$ | a 5 km run |
| centi | c | $10^{-2}$ | a 30 cm ruler |
| milli | m | $10^{-3}$ | the 1 mm marks of a ruler |
| micro | µ | $10^{-6}$ | a bacterium is about 1 µm long |
| nano | n | $10^{-9}$ | light travels about 30 cm in 1 ns |

To change a prefix, replace it by its power of ten: $\qty{250}{ms} = 250 \times 10^{-3}\ \mathrm{s} = \qty{0.250}{s}$. Never put two prefixes on one unit: the kilogram already has one, so write mg for a thousandth of a gram, not µkg.

## From a blink to a year

How can a camera shutter and a year share one axis? @fig:msr-time-ladder shows the way with some times of this volume. The shortest are a camera shutter, \qty{1}{ms}; the start reaction of Bolt in Berlin, \qty{0.146}{s}; and a blink, a few tenths of a second. Then come the 100 m of Bolt, \qty{9.58}{s}; a school lesson of 45 min; a day; and a year. Each step along the axis multiplies the time by 10, so equal steps are equal factors. An axis of this kind is a *log scale*. A thousandth of a second and a year fit on one page, although the year is about $3 \times 10^{10}$ times as long.

::: figure fig:msr-time-ladder {fig=s14-01-time-ladder width=1 interactive=msr-powers-of-ten}
Times from \qty{1}{ms} to one year on a log scale, where each step multiplies the time by 10. The marks are a camera shutter, the start reaction of Bolt, a blink, his 100 m, a school lesson, a day and a year. On the site one slider moves a mark along the axis and shows its time in scientific notation, and another slider zooms in.
:::

@fig:msr-length-ladder does the same for lengths, from a bacterium to the Earth. Mechanics as this book teaches it works on the whole of both ladders. It fails only at much smaller scales, inside the atom, and at speeds near the speed of light.

::: figure fig:msr-length-ladder {fig=s14-01-length-ladder width=1}
Lengths from \qty{1}{µm} to the diameter of the Earth on a log scale. The marks are a bacterium, the thickness of paper, a fingernail, a phone, a person, the 100 m track, a marathon and the Earth.
:::

## Order of magnitude

A rough size is often enough, and the **order of magnitude** gives it: the power of ten nearest to a quantity on a log scale. Write the number as $a \times 10^{n}$ in scientific notation. Its order of magnitude is $10^{n}$ if $a$ is less than 3.16, and $10^{n+1}$ if it is 3.16 or more. The boundary 3.16 is the square root of 10, the middle of a step of the log scale. So the 9.58 s of Bolt is of the order of $10^{1}$ s, and a day, $8.64 \times 10^{4}$ s, is of the order of $10^{5}$ s. Two quantities of the same order of magnitude differ by less than a factor of about 10.

Before a calculation, an order of magnitude often tells you all you need: which effects are large and which you can leave out. It also catches mistakes: if your answer for the time of a 100 m race is of the order of $10^{3}$ s, something went wrong.

::: example ex:msr-life (Seconds in a human life)
Find the number of seconds in a life of 80 years, and its order of magnitude. Leave out the leap days.

A year has 365 days, a day has 24 hours and an hour has 3600 s. So
$$ 80 \times 365 \times 24 \times \qty{3600}{s} = \qty{2.52e9}{s}. $$
The number in front, 2.52, is less than 3.16, so the order of magnitude is $10^{9}$ s, a billion seconds. With the leap days the result grows by less than 0.1 percent, so the order does not change.

Check by a rough count: a year is about $3 \times 10^{7}$ s, and 80 years is about $80 \times 3 \times 10^{7} = 2.4 \times 10^{9}$ s. This agrees.
:::

::: check chk:msr-powers
1. Write \qty{0.00025}{s} and \qty{42195}{m} in scientific notation.
2. Write \qty{3.5}{km} in metres and \qty{40}{ms} in seconds.
3. What is the order of magnitude of the number of days in a life of 80 years?
:::
