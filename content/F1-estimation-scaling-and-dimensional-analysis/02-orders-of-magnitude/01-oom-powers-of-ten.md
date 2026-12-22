---
title: Powers of ten
---

A number in [[scientific-notation]] is a coefficient between 1 and 10 times a power of ten: the radius of the Earth is $6.378 \times 10^{6}$ m, and the mass of an electron is $9.11 \times 10^{-31}$ kg. The power of ten gives the size, and the coefficient gives the digits. The notation also shows how many digits are known. $6.378 \times 10^{6}$ m claims four digits, and $6 \times 10^{6}$ m claims one.

## The order of magnitude

The **order of magnitude** of a positive quantity is the power of ten that is nearest to it on a log scale. Write the quantity as $x = a \times 10^{n}$ with $1 \le a < 10$. The order of magnitude is $10^{n}$ when $a < \sqrt{10} = 3.16$, and $10^{n+1}$ when $a \ge 3.16$. So the order of magnitude of $3 \times 10^{5}$ is $10^{5}$, and that of $4 \times 10^{5}$ is $10^{6}$.

The boundary is $\sqrt{10}$ and not 5, because $\sqrt{10}$ is the geometric mean of 1 and 10: the middle of a factor of ten on a log scale (@sec:fer-bounds). A number with $a = 4$ is a factor of 2.5 from $10^{n+1}$ and a factor of 4 from $10^{n}$, so it is nearer to $10^{n+1}$. In terms of the logarithm, the order of magnitude is $10^{k}$, where $k$ is the integer nearest to $\log_{10} x$. Some books take only the exponent $n$. That rule is easier, but it puts $9 \times 10^{5}$ with $10^{5}$, a factor of 9 away. This book uses the rule of $\sqrt{10}$.

Two quantities differ by $m$ orders of magnitude when their ratio is about $10^{m}$. The Earth is about seven orders of magnitude larger than a person, and a person is about ten orders of magnitude larger than an atom.

## Products and quotients

Powers of ten multiply by adding their exponents, and divide by subtracting them: $10^{a} \times 10^{b} = 10^{a+b}$ and $10^{a}/10^{b} = 10^{a-b}$. To multiply two numbers in scientific notation, multiply the coefficients and add the exponents. If the new coefficient is 10 or more, move one factor of ten to the power. For example,
$$ (6 \times 10^{23}) \times (5 \times 10^{-3}) = 30 \times 10^{20} = 3 \times 10^{21} . $$
A root halves the exponent: $\sqrt{10^{8}} = 10^{4}$. For an odd exponent, take out one factor of ten first, as in @sec:fer-bounds.

## The SI prefixes

A prefix in front of a unit multiplies it by a power of ten: 1 km is $10^{3}$ m, and 1 ns is $10^{-9}$ s. The SI has 24 prefixes, one for each third power of ten from $10^{-30}$ to $10^{30}$, and four more near 1 (@fig:oom-prefixes). The newest four, ronna and quetta above and ronto and quecto below, were added in 2022 [@cgpm2022]. The mass of the Earth is about 6 ronnagrams, and the mass of an electron about 1 rontogram. The prefixes of the SI are in the SI Brochure [@bipm2019].

::: figure fig:oom-prefixes {fig=f1-02-prefixes width=1}
The SI prefixes on a log axis, with the name of each and its symbol above it. (a) From $10^{-30}$ to $10^{0}$, and (b) from $10^{0}$ to $10^{30}$: the prefixes step by three powers of ten. (c) From milli to kilo, the prefixes step by one power of ten. The four prefixes at the ends were added in 2022.
:::

A prefix does not make a new quantity. A length of 3 km and a length of 3000 m are the same length, written in two ways. The prefix is a power of ten that the unit carries, and you can move it into the number at any time. In a calculation, write each quantity in the base units first, and the powers of ten take care of themselves.

::: example ex:oom-sand-atoms (The atoms in a grain of sand)
How many atoms are in a grain of sand?

*The grain.* A grain of quartz sand is about 0.5 mm across. Take it as a sphere of diameter $d = \qty{5e-4}{m}$. Its volume is
$$ V = \frac{\pi}{6} d^{3} = \qty{6.5e-11}{m^3} . $$
Quartz has the density $\rho = \qty{2.65e3}{kg/m^3}$, so the mass is $m = \rho V = \qty{1.7e-7}{kg}$.

*The atoms.* Quartz is $\mathrm{SiO_2}$, with a molar mass of 0.060 kg/mol and three atoms in each unit. The grain holds $1.7 \times 10^{-7}/0.060 = 2.9 \times 10^{-6}$ mol, so it has
$$ 3 \times 2.9 \times 10^{-6} \times 6.0 \times 10^{23} = 5 \times 10^{18} $$
atoms. *Check.* The order of magnitude is $10^{19}$, since 5 is more than 3.16. A beach of 1 km has about $10^{15}$ grains (@est:fer-sand), so one grain has more atoms than thousands of beaches have grains.
:::

::: check chk:oom-powers-of-ten
1. Find the order of magnitude of $2.9 \times 10^{4}$, of $3.3 \times 10^{4}$ and of $0.007$.
2. Write 450 nm, 13 GW and 2.5 ps in base units with powers of ten.
3. Find $(8 \times 10^{-5}) \times (5 \times 10^{9})$ and $\sqrt{9 \times 10^{-7}}$.
:::
