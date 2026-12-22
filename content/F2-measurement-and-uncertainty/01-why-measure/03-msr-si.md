---
title: The SI and its seven constants
---

A measurement compares a quantity with a unit, so a unit must be the same for everyone who uses it. For two centuries the units were things. In 1799 the French Republic put a platinum bar and a platinum cylinder in the National Archives in Paris: the metre was the length of the bar, the kilogram the mass of the cylinder. In 1875 seventeen nations signed the Metre Convention and set up the International Bureau of Weights and Measures (BIPM) near Paris. In 1889 the BIPM made a new metre bar and a new kilogram of platinum and iridium, the international prototype of the kilogram, and sent close copies to the member nations. A unit kept as an object has two faults. It is in one place, so every other measurement in the world must trace back to a visit to that place. And it can change: a bar can bend, a cylinder can gain dirt or lose metal, and nothing can show the change, because the object defines the unit.

One by one the units moved from objects to nature. In 1960 the metre became a fixed count of wavelengths of an orange line of krypton-86. In 1967 the second became a fixed count of periods of the radiation of the caesium-133 atom, and a clock in any laboratory could realize it. In 1983 the speed of light got the exact value $c = \const{c}$, and the metre became the distance that light travels in a fixed fraction of a second [@cgpm1983]. The kilogram stayed an object until 2019.

## The SI of 2019

Since 20 May 2019 the International System of Units, the SI, is defined by fixing the numerical values of seven constants [@bipm2019]. A **defining constant** of the SI is a constant of nature, or a constant of a convention, whose value in SI units is fixed exactly by definition. The seven are these:

| Constant | Symbol | Exact value | Fixes the unit |
| --- | --- | --- | --- |
| the hyperfine transition frequency of caesium-133 | $\Delta\nu_\mathrm{Cs}$ | \const{Delta_nu_Cs} | the second |
| the speed of light in vacuum | $c$ | \const{c} | the metre, with the second |
| the Planck constant | $h$ | \const{h} | the kilogram, with the metre and the second |
| the elementary charge | $e$ | \const{e} | the ampere |
| the Boltzmann constant | $k_\mathrm{B}$ | \const{k_B} | the kelvin |
| the Avogadro constant | $N_\mathrm{A}$ | \const{N_A} | the mole |
| the luminous efficacy of light of 540 THz | $K_\mathrm{cd}$ | \const{K_cd} | the candela |

<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
Each value has no uncertainty at all. It is not measured; it is chosen, and the units are whatever they must be for the value to hold. The SI no longer says "the second is this" and "the kilogram is that". It says that the units are such that the caesium frequency is 9 192 631 770 per second and light travels 299 792 458 metres per second. The Planck constant is then $6.626\,070\,15 \times 10^{-34}$ kilogram square metres per second. @fig:msr-si-constants shows which constants each unit needs.

::: figure fig:msr-si-constants {fig=f2-01-si-constants width=1}
The seven defining constants of the SI (top row) and the seven base units (bottom row). An arrow from a constant to a unit means that the definition of the unit uses the constant. The second uses only $\Delta\nu_\mathrm{Cs}$; the metre uses $c$ and $\Delta\nu_\mathrm{Cs}$; the kilogram uses $h$, $c$ and $\Delta\nu_\mathrm{Cs}$.
:::

## The second, the metre and the kilogram

<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
The caesium-133 atom has two levels in its ground state, a small step apart in energy. Radiation of the frequency $\Delta\nu_\mathrm{Cs}$, in the microwave band, makes the atom jump between them. A caesium clock sends atoms through a cavity filled with microwaves, counts how many atoms jumped, and tunes the frequency of the microwaves to get the most jumps (@fig:msr-caesium-clock). A quartz oscillator steered by this signal then ticks at a rate fixed by the atom. The second is the time of 9 192 631 770 periods of that radiation. The best caesium fountain clocks realize it with a relative standard uncertainty of a few parts in $10^{16}$.

::: figure fig:msr-caesium-clock {fig=f2-01-caesium-clock width=1}
A caesium clock, drawn as a schematic. Atoms leave an oven, pass a state selector that keeps the atoms in the lower level, and cross a microwave cavity. A second selector sends the atoms that changed level to a detector. The detector signal tunes the oscillator that feeds the cavity, so that the most atoms change level; the oscillator, divided down, gives the ticks of the clock.
:::

<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
The metre follows from the second and $c$: it is the path of light in vacuum in $1/299\,792\,458$ of a second. A laboratory realizes it with a laser whose frequency is measured against a caesium clock: the wavelength is $\lambda = c/\nu$, and lengths are counted in wavelengths.

The kilogram follows from the second, the metre and $h$. The Planck constant has the unit J s, which is kg m² s⁻¹. With its value fixed, and the metre and the second already fixed, the kilogram is the mass for which $h$ comes out as $6.626\,070\,15 \times 10^{-34}$ kg m² s⁻¹. That sentence is a definition, not a method. @sec:msr-kilogram describes the two machines that turn it into a mass on a pan.

The ampere, the kelvin, the mole and the candela follow in the same way from $e$, $k_\mathrm{B}$, $N_\mathrm{A}$ and $K_\mathrm{cd}$. Chapter 12 returns to the electrical units, which depend on $h$ and $e$ together.

::: example ex:msr-caesium (The caesium second, counted)
How many periods of the caesium radiation are there in one second, and how sure is that number? Find the period and the wavelength of the radiation, with $\Delta\nu_\mathrm{Cs} = \const{Delta_nu_Cs}$ and $c = \const{c}$.

*Estimate.* About $10^{10}$ periods in a second, so a period of about $10^{-10}$ s. Light moves \qty{3e8}{m/s}, so in one period it moves about 3 cm.

<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
*The number.* There are exactly 9 192 631 770 periods in one second. No one measured this number in 2019: the second is defined by it. The number is exact, and it has no uncertainty. What has an uncertainty is a clock: how well a real clock in a real laboratory makes its seconds of exactly that many periods.

*The period.* One period lasts
$$ T = 1/\Delta\nu_\mathrm{Cs} = \qty{1.0878e-10}{s} , $$
about 109 picoseconds. It too is exact, as a ratio of exact numbers, though its decimal form does not end.

*The wavelength.* In one period, light in vacuum moves
$$ \lambda = c/\Delta\nu_\mathrm{Cs} = \qty{3.2612}{cm} . $$

<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
*Check.* The period and the wavelength agree with the estimate. The wavelength of 3.3 cm puts the radiation in the microwave band, the band of radar and of the oven in a kitchen, as a caesium clock needs. Where did the number 9 192 631 770 come from? In the 1950s the frequency of caesium was measured against the second of that time, which came from the orbit of the Earth around the Sun. The value chosen in 1967 kept the new second equal to the old one within the uncertainty of the old one.
:::

## What exact means

A defining constant has no uncertainty, but the realization of a unit does. A national laboratory that makes a kilogram from $h$ does so with an uncertainty, as @sec:msr-kilogram shows, and every mass that traces back to that laboratory inherits it (@sec:msr-traceability). Fixing $h$ also moved an uncertainty. Before 2019 the mass of the international prototype was exactly 1 kg and $h$ was measured. Since 2019 $h$ is exact and the mass of the old prototype is a measured quantity, with a relative standard uncertainty of about $1 \times 10^{-8}$ in 2019. The uncertainty did not vanish; it moved from the constant to the object.

::: check chk:msr-si
1. In the SI of 2019, which defining constants does the metre depend on? Which does the kilogram depend on?
<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
2. Why does the statement "$c = 299\,792\,458$ m/s, with a standard uncertainty of zero" not mean that the speed of light is known perfectly?
3. A laser has the frequency 473.612 THz. Find its wavelength in vacuum. Which defining constants did you use?
:::
