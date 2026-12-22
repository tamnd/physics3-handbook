---
title: A kilogram from the Planck constant
---

From 1889 to 2019 the kilogram was the mass of one cylinder of platinum and iridium, 39 mm high and 39 mm across, kept under three glass bells in a safe at the BIPM. Every mass in the world traced back to it. About every forty years the BIPM took it out, cleaned it in a set way, and compared it on a balance with its official copies and with the copies of the member nations. The comparisons of 1946 and of 1989 to 1992 showed a slow drift. Most copies had gained mass relative to the prototype, by about 50 micrograms in a century on average, with a spread between the copies of a similar size [@davis2016]. A drift of 50 μg is 5 parts in $10^8$ of a kilogram. Nobody could say whether the copies had gained mass or the prototype had lost it, because the prototype was the kilogram by definition: its mass was exactly 1 kg, whatever happened to its metal (@fig:msr-kilogram-drift).

::: figure fig:msr-kilogram-drift {fig=f2-01-kilogram-drift width=0.9}
A sketch, not data: the mass of a group of copies of the kilogram minus the mass of the prototype, at the comparisons of 1889, 1946 and 1991, with a spread between the copies. The differences grow to about 50 μg in a century. The sketch follows the summary of @davis2016; it does not plot the measured values of single copies.
:::

The cure was to define the kilogram by a constant, as the second and the metre already were, and the constant chosen was the Planck constant $h$ (@sec:msr-si). The definition by itself weighs nothing. Two kinds of machine turn it into a mass that a balance can compare with a steel weight: the Kibble balance and the silicon sphere.

## The Kibble balance

A Kibble balance compares a mechanical power with an electrical power [@robinson2016]. It works in two modes with one coil of wire in one magnetic field (@fig:msr-kibble).

In the weighing mode, a mass $m$ sits on a pan hung from the coil. A current $I$ in the coil, in the field of a magnet, gives an upward force $BLI$, where $B$ is the field and $L$ the length of the wire. The current is set so that the force balances the weight: $mg = BLI$. The product $BL$ is hard to measure to better than a part in $10^4$, because the field is not the same everywhere along the wire.

In the moving mode, the mass is off, and a motor moves the coil up through the same field at a steady speed $v$. The moving wire has a voltage $U = BLv$ induced across its ends, by the same factor $BL$.

Divide the two equations, and the factor $BL$ cancels:
$$ m g v = U I . $$ {#eq:msr-kibble}
The left side is a mechanical power, a weight times a speed; the right side is an electrical power. The voltage $U$ and the current $I$ are measured with two quantum effects: the Josephson effect gives voltages in units of $h/2e$, and the quantum Hall effect gives resistances in units of $h/e^2$. Their product gives the power $UI$ as $h$ times known frequencies. So $m = UI/(gv)$ is a mass measured in terms of $h$, a frequency, the local $g$ from a gravimeter, and a speed from a laser. The equation holds under two conditions: the factor $BL$ must be the same in the two modes, and the coil must move straight up, with no swing. Most of the work on a Kibble balance goes into making those two statements true to a part in $10^9$.

::: figure fig:msr-kibble {fig=f2-01-kibble width=1 interactive=kibble-balance}
The two modes of a Kibble balance, drawn as a schematic. (a) The weighing mode: a coil in the radial field $B$ of a magnet carries the current $I$, and the force $BLI$ on the coil balances the weight $mg$ of the mass on the pan. (b) The moving mode: the mass is off, the coil moves up at the speed $v$, and the voltage $U = BLv$ appears across it.
:::

::: example ex:msr-kibble-power (The power in a Kibble balance)
A Kibble balance weighs a mass of $m = \qty{1.000}{kg}$ where $g = \qty{9.801}{m/s^2}$. In the moving mode the coil moves at $v = \qty{2.0}{mm/s}$ and the voltage is $U = \qty{0.50}{V}$. Find the mechanical power, the factor $BL$ and the current in the weighing mode.

*Estimate.* $10\ \mathrm{N} \times 0.002\ \mathrm{m/s}$ is about 0.02 W, so a current of a few tens of milliamperes at half a volt.

*The power.* The mechanical power of @eq:msr-kibble is
$$ P = m g v = \qty{19.6}{mW} . $$

*The factor.* The moving mode gives $BL = U/v$, which is $\qty{0.50}{V} / \qty{2.0}{mm/s} = \qty{250}{T m}$.

*The current.* With @eq:msr-kibble,
$$ I = m g v / U = \qty{39.2}{mA} . $$

*Check.* The force on the coil, $BLI$, is $\qty{250}{T m} \times \qty{39.2}{mA} = \qty{9.80}{N}$, the weight of the mass. The units agree: a tesla metre times an ampere is a newton, and a volt times an ampere is a watt, as a newton times a metre per second is. A power of 20 mW must be measured to a part in $10^8$, which is 0.2 nW.
:::

## The silicon sphere

The second method counts atoms. A sphere of silicon, enriched to more than 99.99 percent in the isotope silicon-28, is polished round to within a few tens of nanometres (@fig:msr-silicon-sphere). Its diameter of about 93.6 mm is measured with a laser interferometer in many directions, which gives its volume. An X-ray interferometer measures the spacing of the silicon lattice, about 0.543 nm for a cubic cell of 8 atoms. The volume over the volume of one cell, times 8, gives the number of atoms in the sphere, about $2 \times 10^{25}$. The molar mass of the silicon, from a mass spectrometer, then gives the Avogadro constant $N_\mathrm{A}$. This is the X-ray crystal density method, XRCD for short. The product $N_\mathrm{A} h$ is known from atomic physics far better than either factor, to a few parts in $10^{10}$, so a value of $N_\mathrm{A}$ is also a value of $h$. Since 2019 the same sphere, run the other way, realizes the kilogram from the fixed $h$.

::: figure fig:msr-silicon-sphere {fig=f2-01-silicon-sphere width=0.9}
The X-ray crystal density method, drawn as a schematic. (a) A sphere of silicon-28 of about 93.6 mm diameter, whose diameter is measured in many directions. (b) One cubic cell of the silicon lattice, of edge about 0.543 nm, which holds 8 atoms. The number of atoms in the sphere is 8 times the volume of the sphere over the volume of one cell.
:::

## The values that fixed $h$

By July 2017 eight results for $h$ were good enough to use. Four came from Kibble balances at NIST in the United States, the NRC in Canada and the LNE in France, and four came from silicon spheres of the International Avogadro Coordination and of the NMIJ in Japan [@newell2018]. The data set `planck-2017` holds them, with the values of $N_\mathrm{A}$ turned into values of $h$ by the exact product $N_\mathrm{A} h$ of that time. @fig:msr-planck-values draws them.

::: figure fig:msr-planck-values {fig=f2-01-planck-values width=1 interactive=planck-values}
The eight measured values of the Planck constant of `planck-2017`, as the difference from the value fixed in 2019, in parts in $10^9$, each with a bar of one standard uncertainty. Filled dots: Kibble balances (NIST-15, NRC-17, NIST-17, LNE-17). Open dots: silicon spheres (IAC-11, IAC-15, IAC-17, NMIJ-17). The vertical line at zero is the fixed value.
:::

Before the vote, the Consultative Committee for Mass had set conditions in 2013. At least three independent results, from both methods, were to have a relative standard uncertainty of no more than 50 parts in $10^9$, and at least one of them no more than 20 parts in $10^9$. The results also had to agree. The data of 2017 met the first two conditions with room to spare (@ex:msr-h-values). The agreement was less good. The difference between NIST-17 and IAC-17 is four times its standard uncertainty, more than the limit of @eq:msr-compatible. The CODATA task group combined all the data in a weighted least-squares adjustment and found them less consistent than their uncertainties claimed. It multiplied the uncertainties of the eight values by 1.7 before it combined them, and gave $h = 6.626\,070\,150(69) \times 10^{-34}$ J s, a relative standard uncertainty of $1.0 \times 10^{-8}$. The value fixed in 2019 is that value with its last digit, a zero, dropped. Chapter 8 repeats the combination with only these eight values, treated as independent, and finds a factor near 1.8; the adjustment of CODATA also took in the shared errors of IAC-11 and IAC-15, which the next paragraph names. Chapter 12 asks what the spread says about systematic errors.

Two of the eight values are not independent of each other. IAC-11 and IAC-15 measured spheres cut from the same crystal, with partly the same methods, so they share errors, and the rule @eq:msr-u-difference does not hold for their difference. The other pairs come from different instruments, and the rule holds for them.

::: example ex:msr-h-values (How good were the values of h?)
Take two values of `planck-2017`: NRC-17, with $h = \qty{6.626070133e-34}{J s}$ and the standard uncertainty $\qty{6.0e-42}{J s}$, and NIST-17, with $h = \qty{6.626069934e-34}{J s}$ and the standard uncertainty $\qty{8.8e-42}{J s}$. (a) Find the relative standard uncertainty $u_\mathrm{r} = u(h)/h$ of each, and compare it with the conditions of the CCM. (b) Are the two compatible?

*Estimate.* NRC-17 has an uncertainty of 60 in the ninth and tenth digits, $6 \times 10^{-8}$ in units of $10^{-34}$ J s, against a value near 6.6 in the same units. So $u_\mathrm{r}$ is near $10^{-8}$.

*Relative uncertainties.* For NRC-17,
$$ u_\mathrm{r} = \frac{6.0 \times 10^{-42}}{6.626070133 \times 10^{-34}} = 9.1 \times 10^{-9} , $$
and for NIST-17,
$$ u_\mathrm{r} = \frac{8.8 \times 10^{-42}}{6.626069934 \times 10^{-34}} = 1.33 \times 10^{-8} . $$
Both are below 50 parts in $10^9$, and NRC-17 and NIST-17 are both below 20 parts in $10^9$. For a mass of 1 kg, the uncertainty of NRC-17 is 9.1 μg, the mass of a grain of fine sand.

*Compatibility.* The two balances are different instruments in different countries, so @eq:msr-u-difference holds. The difference of the values is
$$ 6.626070133 \times 10^{-34} - 6.626069934 \times 10^{-34} = 1.99 \times 10^{-41} , $$
in J s, and its standard uncertainty is $\sqrt{6.0^2 + 8.8^2} \times 10^{-42} = 1.07 \times 10^{-41}$, in J s. The difference is 1.87 times its standard uncertainty: compatible, though near the limit.

*Check.* The relative uncertainties agree with the column of $u_\mathrm{r}$ in the paper, $9.1 \times 10^{-9}$ and $1.3 \times 10^{-8}$. The difference of 30 parts in $10^9$ is visible in @fig:msr-planck-values as the distance between the second and the third filled dots.
:::

::: check chk:msr-kilogram
1. In a Kibble balance, why does the factor $BL$ not appear in the result for the mass? Name a condition that must hold for it to cancel.
2. A silicon sphere has 93.6 mm diameter. Find its volume, and the number of cubic cells of edge 0.543 nm that fit in it.
3. Before 2019 the mass of the prototype was exactly 1 kg. What is its standard uncertainty now, roughly, and where did that uncertainty come from?
:::
