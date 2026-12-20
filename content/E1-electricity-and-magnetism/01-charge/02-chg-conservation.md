---
title: Charge is conserved and comes in units
---

Rub a balloon on your hair, then bring the balloon and your hair together without touching. They attract: the hair stands up towards the balloon. So the hair is charged too, with the opposite sign. Put the balloon back on the hair and press, and the attraction mostly goes away. The two charges were equal and opposite, and together they make zero. That is what conservation of charge predicts.

## Conservation

::: law law:chg-conservation (Conservation of charge) {lean="none: an empirical law; the evidence is the experiments of this section"}
In an [isolated system]{.idx} the total electric charge, the sum of all the positive and negative charges, does not change. Charge can move from one body to another, and a positive and a negative charge can appear or disappear together, but the sum stays the same.
:::

This is **charge conservation**. It is stronger than the statement "charge is not made by rubbing". It holds in every process that physicists have observed, also in processes that make and destroy particles. @fig:chg-pair-beta shows two of them.

::: figure fig:chg-pair-beta {fig=e1-01-pair-beta width=1 alt="Two panels. In the first, a photon with no track enters from the left and, near a nucleus, turns into two curved tracks that bend in opposite directions in a magnetic field: an electron with charge minus e and a positron with charge plus e. In the second, a neutron of charge zero turns into a proton of charge plus e, an electron of charge minus e and an antineutrino of charge zero. A sum below each panel gives zero before and zero after."}
Two tests of charge conservation. (a) A gamma ray with no charge makes an electron and a positron near a nucleus. In a magnetic field their tracks bend in opposite directions, because their charges are $-e$ and $+e$. (b) A free neutron decays into a proton, an electron and an antineutrino. In both, the total charge is zero before and after.
:::

A gamma ray, a photon with no charge, can turn into an electron and a positron. The electron has charge $-e$ and the positron $+e$, so the total is zero before and after. A free neutron, with no charge, lives about a quarter of an hour on average and then decays into a proton ($+e$), an electron ($-e$) and an antineutrino (no charge). Again the sum is zero. A process that breaks charge conservation would be, for example, an electron that decays into particles with no charge. The [Borexino detector]{.idx key="Borexino"} watched the electrons in tonnes of a liquid for years and saw no such decay. If electrons decay into a neutrino and a photon, their mean life is longer than $\qty{6.6e28}{yr}$ [@agostini2015], about $5 \times 10^{18}$ times the age of the universe.

## Charge comes in units

The charge of the electron has the same size as the charge of the proton. This size is the **elementary charge** $e$. Every free particle that physicists have found has a charge of $0$, $+e$, $-e$ or a whole number of times $e$. So every charge $q$ of a body is a whole number of elementary charges:

$$
q = N e, \qquad N = 0, \pm 1, \pm 2, \dots
$$ {#eq:chg-quantization}

This is **charge quantization**. Since 2019 the SI fixes the value of $e$ exactly, $e = \const[full]{e}$, and defines the coulomb from it. One coulomb is then the charge of about $6.24 \times 10^{18}$ protons.

[Quarks]{.idx key="quark"}, the parts of protons and neutrons, have charges of $\pm e/3$ and $\pm 2e/3$. But quarks are always bound in groups whose total charge is a whole multiple of $e$, and no experiment has found a free quark. For a body made of ordinary matter, @eq:chg-quantization holds.

How equal are the charges of the proton and the electron? If they differed by a small fraction, a gas of neutral atoms would carry a charge, and the gas would push itself apart. Experiments with a gas in a sound resonator find that the sum of the proton and electron charges is less than about $10^{-21} e$ [@bressi2011]. A beam of slow neutrons does not bend in a strong electric field, so the [neutron charge]{.idx key="neutron!charge of"} is also zero to about $10^{-21} e$ [@baumann1988]. Ordinary matter is neutral to that precision, and this fact explains why gravity, and not electricity, rules the motion of planets (@sec:chg-coulomb-law).

::: example ex:chg-electrons-count (The electrons on a balloon)
A balloon gets a charge $q = -\qty{100}{nC}$ from your hair. How many electrons moved?

By @eq:chg-quantization, the balloon has $N$ extra electrons with $q = -N e$:

<!-- phb:allow N001 phb cannot read the quotient of a qty value and a const value; N is a count of electrons -->
$$
N = \frac{|q|}{e} = \frac{\qty{1.00e-7}{C}}{\const[full]{e}} = 6.24 \times 10^{11}.
$$

Six hundred billion electrons is a large number, but it is a small part of the electrons of the balloon. A balloon of a few grams has about $10^{24}$ electrons, so less than one electron in $10^{12}$ moved.
:::

::: estimate est:chg-water-charge (The charge in a glass of water)
A glass holds $\qty{250}{g}$ of water. How much negative charge do its electrons carry?

A water molecule, H₂O, has $1 + 1 + 8 = 10$ electrons. The molar mass of water is $\qty{18.0}{g/mol}$, so the glass holds $250 / 18.0 = 13.9$ moles, and $\qty{13.9}{mol} \times 10 \times \const[full]{N_A} = 8.4 \times 10^{25}$ electrons. Their charge is

$$
Q = -(8.4 \times 10^{25}) \, e = -\qty{1.3e7}{C}.
$$

The protons carry the same charge with a plus sign. Ten million coulombs sit in a glass of water, and you never notice, because the two kinds cancel. @est:chg-two-glasses computes the force if they did not cancel.
:::

## Millikan's oil drops

How do we know that charge comes in units, and how big the unit is? [Robert Millikan]{.idx key="Millikan, Robert"} measured the charge of single tiny [oil drops]{.idx key="oil-drop experiment"} between 1909 and 1913 [@millikan1913]. @fig:chg-millikan-apparatus shows his set-up.

::: figure fig:chg-millikan-apparatus {fig=e1-01-millikan-apparatus width=1 interactive=millikan-drop alt="A cross-section of the Millikan apparatus. An atomizer sprays oil drops into a chamber above two horizontal brass plates, 16 mm apart. A few drops fall through a small hole in the upper plate. A lamp lights the space between the plates from the side, and a microscope looks at it from the front, with two cross-hairs about one centimetre apart. A battery of about 3400 volts connects to the plates through a switch. An X-ray tube to the side can make ions in the air between the plates."}
Millikan's apparatus, simplified from his drawing. Drops from the atomizer fall through a hole in the upper plate. The lamp makes each drop a bright point in the microscope. With the switch open the drop falls; with the plates at about $\qty{3400}{V}$ it rises. X-rays change the charge of the drop now and then. The plates are $\qty{16.00}{mm}$ apart.
:::

An atomizer sprays a fine mist of oil above two horizontal metal plates. A few drops fall through a small hole into the space between the plates, and the spray gives some of them a charge. Millikan watched one drop through a microscope and timed it with a stopwatch between two cross-hairs about $\qty{1}{cm}$ apart. With no voltage on the plates, the drop falls. With a voltage $V$ across plates at distance $d$, a drop with charge $q$ feels an electric force of size $qV/d$ (Chapters 2 and 4 show why). If the upper plate and the drop have opposite signs, this force points up, and with a large enough voltage the drop rises. Millikan made the same drop fall and rise again and again, for hours.

A tiny drop reaches a constant speed almost at once, because the drag of the air grows with speed. For a small sphere of radius $a$ in air of viscosity $\eta$, the drag at speed $v$ is $6\pi\eta a v$ ([Stokes's law]{.idx key="Stokes' law"}). @fig:chg-drop-forces shows the forces.

::: figure fig:chg-drop-forces {fig=e1-01-drop-forces width=1 alt="Two free-body diagrams of an oil drop. In the first, the drop falls at speed v1: the weight mg points down and the drag 6 pi eta a v1 points up, with equal lengths. In the second, the drop rises at speed v2: the electric force qV/d points up; the weight mg and the drag 6 pi eta a v2 both point down, and the up arrow equals the two down arrows together."}
The forces on one drop. (a) Falling with the plates off: the drag balances the weight. (b) Rising with the plates on: the electric force balances the weight and the drag, which now points down. At constant speed the net force is zero in both cases.
:::

At a constant falling speed $v_1$, the drag balances the weight $mg$ (less the small buoyancy of the air). At a constant rising speed $v_2$, the electric force balances the weight and the drag, which now points down:

<!-- phb:allow U003 d is the distance between the plates, not a differential -->
$$
mg = 6\pi\eta a v_1, \qquad \frac{qV}{d} = mg + 6\pi\eta a v_2.
$$ {#eq:chg-drop-balance}

Put the first equation into the second, and solve for $q$:

$$
q = \frac{6\pi\eta a d}{V} \, (v_1 + v_2).
$$ {#eq:chg-drop-charge}

For one drop, $\eta$, $a$, $d$ and $V$ stay the same. So the charge of the drop is proportional to $v_1 + v_2$. Both speeds come from timing the drop over one fixed distance $\ell$, as $v_1 = \ell/t_\mathrm{g}$ and $v_2 = \ell/t_\mathrm{F}$, so $q$ is proportional to $1/t_\mathrm{g} + 1/t_\mathrm{F}$. When the drop catches an ion and its charge changes, the rising time $t_\mathrm{F}$ jumps to a new value.

::: experiment xp:chg-drop46 (Drop 46)
For drop 46, Millikan timed the fall 20 times [@millikan1913, Table XI], with a mean $t_\mathrm{g} = \qty{25.909}{s}$ and a scatter of $\qty{0.07}{s}$. He timed the rise 19 times, between $\qty{10.3}{s}$ and $\qty{226.6}{s}$, because the charge changed during the run. @fig:chg-drop46 plots $1/t_\mathrm{g} + 1/t_\mathrm{F}$ for each rise. Each value is a whole number $n$ times one unit, $\qty{0.007165}{s^-1}$, with $n$ from 6 to 19. The values divided by $n$ scatter by 0.3 percent about the unit. No value falls between two steps. The drop never carries half a unit, or $6.5$ units. This is quantization, seen in the timings of one drop.
:::

::: figure fig:chg-drop46 {fig=e1-01-drop46 width=1 alt="Two plots from drop 46 of Millikan. On the left, the sum 1/tg plus 1/tF in inverse seconds is plotted against the whole number n from 5 to 20. The 19 points lie on a straight line through the origin. On the right, the same sum divided by n is plotted against n, with error bars. Fifteen of the 19 points lie within one error bar of a horizontal line at 0.00717 per second."}
One drop, nineteen charges. Drop 46 of Millikan's Table XI [@millikan1913], computed from his timings. (a) The sum $1/t_\mathrm{g} + 1/t_\mathrm{F}$ against the whole number $n$ that makes the points fall on one line through the origin. (b) The sum divided by $n$. The error bars come from the scatter of Millikan's 20 timings of the fall, $\qty{0.07}{s}$ for each timing.
:::

The unit of @xp:chg-drop46 is one elementary charge, but to get $e$ in coulombs we need the radius $a$ in @eq:chg-drop-charge. It comes from the falling speed: the drop is a sphere of oil with density $\rho$, so $mg = \tfrac{4}{3}\pi a^3 \rho g$, and the first equation of @eq:chg-drop-balance gives

<!-- phb:allow U003 a is the radius of the drop and rho the density of the oil, not an acceleration and a charge density -->
$$
a = \sqrt{\frac{9 \eta v_1}{2 \rho g}}.
$$ {#eq:chg-drop-radius}

Then $q$ in @eq:chg-drop-charge is proportional to $\eta a$, and $a$ is proportional to $\eta^{1/2}$, so $q$ is proportional to $\eta^{3/2}$. The value of $e$ depends on the [viscosity of air]{.idx key="viscosity!of air"}. Remember this for later.

## Table XX: the value of e

Stokes's law is not exact for the smallest drops. Their radius, from about half a micrometre to six micrometres, is not much larger than the distance that an air molecule moves between collisions, and at low pressure $p$ this distance grows. The drop then slips through the air a little, and the drag is smaller than $6\pi\eta a v$. Millikan used drops of many sizes and air at many pressures. For each drop he computed an apparent charge $e_1$ with Stokes's law. He found that $e_1^{2/3}$ lies on a straight line when plotted against $1/(pa)$:

<!-- phb:allow U003 e_1 is the charge from the line before the correction, b is the constant of the correction in Pa m, and p is the pressure of the air -->
$$
e_1^{2/3} = e^{2/3} \left( 1 + \frac{b}{pa} \right),
$$ {#eq:chg-millikan-line}

with a constant $b$. For a large drop, $1/(pa)$ goes to zero, Stokes's law becomes exact, and $e_1$ becomes $e$. So the line meets the vertical axis at $e^{2/3}$.

::: example ex:chg-millikan-fit (Data: $e$ from Table XX)
The file `data/E1/millikan1913/extract/table20.csv` holds Table XX as Millikan printed it. A least-squares straight line through the 58 points of @fig:chg-millikan-fit meets the axis at $e^{2/3}$. Raise the intercept to the power $3/2$ and change from Millikan's units to coulombs, and you get

$$
e = \qty{1.5943e-19}{C}
$$

with a statistical uncertainty of 0.07 percent. The scatter of the points about the line is 0.2 percent, and the residuals show no pattern, so the straight line of @eq:chg-millikan-line fits. Millikan himself published $e = \qty{1.592e-19}{C}$ with an uncertainty of 0.2 percent, which also includes his estimates of the errors of the viscosity, of the plate distance, of the voltmeter and of the cross-hairs.
:::

::: figure fig:chg-millikan-fit {fig=e1-01-millikan-fit width=1 alt="Two stacked plots. The upper plot shows e1 to the power 2/3, in units of 10 to the minus 19 coulomb to the power 2/3, against 1 over p a, from 0 to 50 per pascal metre, for 58 drops. The points lie on a rising straight line. The line, drawn back to zero, meets the axis near 1.365. The lower plot shows the residuals of the points from the line. They scatter between about minus 0.5 and plus 0.4 percent with no pattern."}
Millikan's Table XX: 58 drops over 60 days [@millikan1913], in SI units. (a) The apparent charge, as $e_1^{2/3}$, against $1/(pa)$, with the straight-line fit. The line meets $1/(pa) = 0$ at $e^{2/3}$. The error bars are the scatter of the points about the line, the same for each drop, because Millikan gave no uncertainty for single drops. (b) The residuals: the points minus the line.
:::

The SI value is $e = \const[full]{e}$. Millikan's value is 0.6 percent too low, three times his stated uncertainty. @fig:chg-millikan-hist shows where the error is not. The 58 drops scatter by 0.3 percent, so their mean has a statistical uncertainty of only 0.04 percent. An error that every drop shares does not show up in the scatter. Here it was the viscosity of air. In 1935 [Kellström]{.idx key="Kellström, G."} measured it again and found it about 0.4 percent larger than the value that Millikan used [@kellstrom1935]. Since $e$ is proportional to $\eta^{3/2}$, a value of $\eta$ larger by 0.4 percent raises $e$ by 0.6 percent, and Millikan's data then agree with the modern value. A careful experiment can be wrong in one input, and only a second, independent measurement finds it.

::: figure fig:chg-millikan-hist {fig=e1-01-millikan-hist width=1 alt="A histogram of the charge e of the 58 drops of Table XX after Millikan's correction, in units of 10 to the minus 19 coulomb, from 1.58 to 1.61. The bars form a narrow peak near 1.595. A vertical line marks the mean of the drops, and a second vertical line at 1.602 marks the exact SI value, to the right of all but five drops."}
The values of $e$ from the 58 drops of Table XX, each corrected with Millikan's $b$. The drops scatter by 0.3 percent about their mean. The SI value $e$ (the line on the right) lies 0.5 percent above the mean, outside nearly all of them: the drops share an error that their scatter does not show.
:::

::: check chk:chg-conservation
1. A neutral plastic comb is run through your hair and takes $-\qty{20}{nC}$. What is the charge of your hair, and how many electrons moved?
2. Can a body have a charge of $\qty{2.0e-19}{C}$? Explain.
3. In @eq:chg-drop-charge, the charge of one drop jumps from $10e$ to $11e$. By what factor does $v_1 + v_2$ change?
:::
