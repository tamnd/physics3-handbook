---
title: Inside a phone charger
---

The rectifier of the last section needs a transformer that steps the mains down at $\qty{50}{Hz}$, and that transformer is the heaviest part of the supply. A phone charger of $\qty{10}{W}$ weighs a few tens of grams and fits in a hand. It answers the question of the chapter, and it does so with the same diodes and capacitors, in a different order. This section follows the power through it, from the plug to the cable, and finds why it can be so small. It also finds why you should never open one.

## The path of the power

::: figure fig:dio-charger {fig=e2-03-charger width=1}
The stages of a phone charger, from left to right, with a sketch of the voltage after each. The mains, $\qty{230}{V}$ rms. A bridge rectifier and a bulk capacitor: about $\qty{300}{V}$ DC with a ripple at $\qty{100}{Hz}$. A transistor switch that chops this voltage at about $\qty{100}{kHz}$ across the primary of a small transformer. A fast diode and a capacitor on the secondary: $\qty{5.0}{V}$ DC for the cable. A feedback path from the output back to the switch crosses the gap of insulation, drawn dashed, as light.
:::

A charger is a **switching power supply**: it chops a DC voltage fast and smooths it again. It has four stages (@fig:dio-charger). First, a bridge rectifier works straight on the mains, with no transformer before it. It charges a **bulk capacitor** to the peak of the mains, $\sqrt{2} \times \qty{230}{V} = \qty{325}{V}$. This capacitor is small for its job, often $\qty{10}{\mu F}$. A charger of $\qty{10}{W}$ that loses 15 percent of its input draws about $\qty{12}{W}$, and at about $\qty{300}{V}$ that is $\qty{40}{mA}$. By @eq:dio-ripple the ripple is then
$$ \Delta V = \frac{\qty{0.040}{A}}{\qty{100}{Hz} \times \qty{10e-6}{F}} = \qty{40}{V} , $$
so the bulk capacitor swings between about $\qty{325}{V}$ and $\qty{285}{V}$. A ripple of $\qty{40}{V}$ would ruin a supply on its own. Here it does not matter, because the stages after it correct for it.

Second, a transistor switch joins the high voltage across the primary of a transformer and lets go again, about a hundred thousand times a second. Chapter 4 shows how a transistor works as a switch. For now it is a switch that a small voltage opens and closes. The primary thus gets a voltage that changes fast, and a transformer needs exactly that. Third, the secondary of the transformer gives a voltage of a few volts, again in pulses. A fast diode rectifies it, and a capacitor smooths it to the $\qty{5.0}{V}$ of the cable. At $\qty{100}{kHz}$ the peaks come every $\qty{10}{\mu s}$, a thousand times more often than at $\qty{100}{Hz}$. So by @eq:dio-ripple a capacitor a thousand times smaller gives the same ripple.

Fourth, the charger must hold the output at $\qty{5.0}{V}$ while the mains, the bulk capacitor and the load all change. A small circuit on the output compares it with a reference and sends the difference back to the switch. The switch then stays closed longer in each cycle when the output is low, and shorter when it is high. This is feedback, and Chapter 6 treats it in full. The signal must cross from the output side to the mains side without a wire, because the output side must have no wire joined to the mains. It crosses as light. An **optocoupler** holds a light-emitting diode and a detector of light in one sealed package, a few millimetres apart in clear insulation. The second half of the chapter treats both.

A charger that follows the USB Power Delivery rules can give $\qty{5}{V}$, $\qty{9}{V}$, $\qty{15}{V}$ or $\qty{20}{V}$. The phone asks for one over the cable, and the charger changes the reference of its feedback. The stages stay the same.

## Why it is small

The transformer is the reason. Take the transformer of E1, @ex:far-transformer. It steps $\qty{230}{V}$ down at $\qty{50}{Hz}$ with 2160 turns on a core of $\qty{4.0}{cm^2}$. The voltage that each turn gets is $\omega B_0 A/\sqrt2$, in proportion to the frequency $f$, the peak field $B_0$ and the area $A$ of the core. To stand a given voltage, the number of turns times the area must therefore grow as $1/(fB_0)$.

::: estimate est:dio-core (The core of a transformer at 100 kHz)
The iron of E1 may swing to $B_0 = \qty{1.2}{T}$ at $\qty{50}{Hz}$. At $\qty{100}{kHz}$, iron would lose too much energy to eddy currents even in thin sheets. A charger uses a core of ferrite instead, a ceramic of iron oxides that hardly conducts. Ferrite saturates at a lower field, and at this frequency it may swing to about $B_0 = \qty{0.2}{T}$. The product $fB_0$ grows by the factor
$$ \frac{\qty{100e3}{Hz} \times \qty{0.2}{T}}{\qty{50}{Hz} \times \qty{1.2}{T}} \approx 330 . $$
For the transformer of E1 the turns times the area are $2160 \times \qty{4.0}{cm^2} \approx \qty{8600}{cm^2}$. At $\qty{100}{kHz}$ the same voltage needs only $\qty{8600}{cm^2}/330 \approx \qty{26}{cm^2}$. That is, for instance, 130 turns on a core of $\qty{0.2}{cm^2}$, a core about $\qty{16}{mm}$ across.
:::

::: figure fig:dio-core {fig=e2-03-core width=1}
Two transformer cores at the same scale. (a) The core of iron sheets of @ex:far-transformer, for $\qty{230}{V}$ at $\qty{50}{Hz}$, with a cross-section of $\qty{4.0}{cm^2}$ and 2160 turns on the primary. (b) A core of ferrite for a charger at $\qty{100}{kHz}$, with a cross-section of $\qty{0.2}{cm^2}$ and about 130 turns. Both stand the same voltage: $fB_0$ is 330 times larger in (b), so the turns times the area may be 330 times smaller.
:::

So the high frequency shrinks the transformer by a large factor, and the capacitors with it (@fig:dio-core). The price is a circuit of a few dozen parts in place of a coil of copper on iron, and each part must work at $\qty{100}{kHz}$. A good charger turns 85 to 90 percent of its input into output, more than a mains transformer and a rectifier do. With no phone joined, it takes less than a tenth of a watt.

## Fast diodes

Can the diode on the secondary be a common rectifier diode? A rectifier diode for the mains takes microseconds to stop conducting when its voltage turns round. The charge that the forward current left in the junction must first flow out. At $\qty{50}{Hz}$ a few microseconds is nothing. At $\qty{100}{kHz}$ the whole period is $\qty{10}{\mu s}$, and the diode would conduct backwards for a large part of each cycle. The data sheet of the 1N4148 gives this **reverse recovery time** as at most $\qty{4}{ns}$, which is why it is called a fast switching diode [@vishay2024diode].

A charger also counts every tenth of a volt. On a $\qty{5.0}{V}$ output at $\qty{2.0}{A}$, a diode with a drop of $\qty{0.7}{V}$ takes $\qty{1.4}{W}$, 14 percent of the output, and it would need a large piece of metal to stay cool. A **Schottky diode** uses a junction of a metal and a semiconductor in place of a pn junction. Its drop is about $\qty{0.4}{V}$ at such currents, and it stores almost no charge, so it stops conducting at once. It takes $\qty{0.4}{V} \times \qty{2.0}{A} = \qty{0.8}{W}$. Many chargers go further and put a transistor in place of the diode. A circuit closes the transistor exactly when the diode would conduct. A transistor of $\qty{10}{m\Omega}$ at $\qty{2.0}{A}$ takes only $(\qty{2.0}{A})^2 \times \qty{0.010}{\Omega} = \qty{0.04}{W}$.

## Why you never open one

The bulk capacitor sits at more than $\qty{300}{V}$ while the charger works, and it can keep much of that charge after you pull the plug. At $\qty{325}{V}$ a capacitor of $\qty{10}{\mu F}$ holds
$$ \tfrac12 CV^2 = \tfrac12 \times \qty{10e-6}{F} \times (\qty{325}{V})^2 = \qty{0.53}{J} . $$
That is enough for a painful shock and a burn, and a larger supply holds far more. The whole primary side is joined to the mains while the charger is plugged in. Only the gap of insulation in the transformer and in the optocoupler keeps the cable side safe. That gap is tested at some thousands of volts, and a charger that has been opened, dropped hard or wetted may no longer hold it. This is why the labs of this volume never use the mains, and a cheap charger with no safety marks is not worth its price.

::: check chk:dio-charger
1. A charger of $\qty{20}{W}$ draws $\qty{80}{mA}$ from a bulk capacitor of $\qty{22}{\mu F}$. Find the ripple on the capacitor.
2. In Vietnam the mains is $\qty{220}{V}$ rms. Find the peak voltage of the bulk capacitor and the energy that $\qty{10}{\mu F}$ holds at that peak.
3. Why can a transformer at $\qty{50}{Hz}$ not be made as small as one at $\qty{100}{kHz}$ just by using fewer turns?
4. A charger gives $\qty{5.0}{V}$ at $\qty{3.0}{A}$. Find the power lost in a Schottky diode with a drop of $\qty{0.45}{V}$, and in a transistor of $\qty{10}{m\Omega}$ that does the same job.
:::
