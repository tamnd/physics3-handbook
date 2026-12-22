---
title: Transformers
---

Your phone charges at \qty{5}{V}, but the socket in the wall gives \qty{230}{V} (\qty{220}{V} in Vietnam and some other countries; \qty{120}{V} in North America). The long power lines carry \qty{400}{kV} or more, and the generator in the power station gives an emf of some \qty{20}{kV}. Between one voltage and the next there is a transformer, and it works by Faraday's law.

## Two coils on one core

A transformer is two coils wound on one closed core of iron, @fig:far-transformer. The primary coil, with $N_\text{p}$ turns, is joined to an AC supply. The secondary coil, with $N_\text{s}$ turns, is joined to the load. The iron guides almost all the magnetic flux round the core (Chapter 9), so the same flux $\Phi_B$ goes through every turn of both coils. When the flux changes, each turn of either coil gets the same emf, $-\mathrm{d}\Phi_B/\mathrm{d}t$.

::: figure fig:far-transformer {fig=e1-10-transformer width=0.8}
A transformer. A primary coil of $N_\text{p}$ turns and a secondary coil of $N_\text{s}$ turns are wound on one closed core of iron, made of thin insulated sheets. The changing current in the primary makes a changing flux $\Phi_B$, which goes round the core and through every turn of both coils.
:::

::: derivation der:far-transformer (The ratio of the voltages)
Take the coils to have no resistance, and the core to lose no energy. This is the **transformer** in its [ideal form]{.idx key="transformer!ideal"}. In the primary, the voltage of the supply must then equal the emf of the coil at each instant, $V_\text{p} = N_\text{p}\,\mathrm{d}\Phi_B/\mathrm{d}t$ in size. In the secondary, the emf is $N_\text{s}\,\mathrm{d}\Phi_B/\mathrm{d}t$. So the voltages are in the ratio of the turns:
$$ \frac{V_\text{s}}{V_\text{p}} = \frac{N_\text{s}}{N_\text{p}} . $$ {#eq:far-transformer}
:::

::: lean der:far-transformer
Lean checks this derivation for $N_\text{p} \ne 0$, $N_\text{s} \ne 0$ and a rate of change $\mathrm{d}\Phi_B/\mathrm{d}t \ne 0$ of the flux. With $V_\text{p} = N_\text{p}\,\mathrm{d}\Phi_B/\mathrm{d}t$ and $V_\text{s} = N_\text{s}\,\mathrm{d}\Phi_B/\mathrm{d}t$, it shows @eq:far-transformer. For $I_\text{p} \ne 0$ and $V_\text{p}I_\text{p} = V_\text{s}I_\text{s}$, it shows $I_\text{s}/I_\text{p} = N_\text{p}/N_\text{s}$. It also shows that a constant flux gives no emf in the secondary. The two voltages of the ideal transformer are assumptions in Lean.
:::

A secondary with more turns than the primary [steps the voltage up]{.idx key="transformer!step-up"}, and one with fewer turns [steps it down]{.idx key="transformer!step-down"}. With a steady current in the primary the flux does not change, and the secondary gets no emf at all. A transformer works only with AC, or with a current that changes in some other way.

What fixes the currents? The ideal transformer loses no energy, so the power that goes in equals the power that comes out, $V_\text{p}I_\text{p} = V_\text{s}I_\text{s}$, and the currents are in the inverse ratio of the turns. Lenz's law gives the mechanism. With no load, a small primary current makes the flux that the supply voltage needs. When the secondary drives a current, the field of that current opposes the change of the flux. The flux must still give the emf that balances the supply, so the primary takes more current, until its extra field cancels the field of the secondary current. The power passes from the supply to the load through the changing field in the core, with no wire between the two coils.

::: example ex:far-transformer (A transformer from 230 V to 12 V)
The core of a small transformer has the cross-section $A = \qty{4.0}{cm^2}$, and the field in the iron may swing to a peak of $B_0 = \qty{1.2}{T}$ before the iron saturates (Chapter 9). Find the numbers of turns for $\qty{230}{V}$ to $\qty{12}{V}$ at $\qty{50}{Hz}$. The labels of AC devices give the rms values of Chapter 11, which are the peak values divided by $\sqrt2$.

The flux in the core is $B_0A\sin\omega t$, with the peak $B_0A = \qty{1.2}{T} \times \qty{4.0e-4}{m^2} = \qty{4.8e-4}{Wb}$. Each turn gets the emf $\omega B_0A\cos\omega t$, with the rms value
$$ \frac{\omega B_0A}{\sqrt2} = \frac{2\pi \times \qty{50}{Hz} \times \qty{4.8e-4}{Wb}}{\sqrt2} = \qty{0.1066}{V} $$
per turn. So the primary needs $230/0.1066 \approx 2160$ turns, and the secondary $12/0.1066 \approx 113$ turns. Fewer turns on the primary would drive the iron past its peak field. A lamp of $\qty{24}{W}$ on the secondary takes $\qty{24}{W}/\qty{12}{V} = \qty{2.0}{A}$, and the primary then takes $\qty{24}{W}/\qty{230}{V} = \qty{0.10}{A}$.
:::

A real transformer loses some energy. The changing flux makes [eddy currents]{.idx key="eddy current!in a transformer core"} in the iron, which is why the core is made of thin insulated sheets, as in @sec:far-eddy. Chapter 11 counts the losses of a real transformer and measures a transformer that you wind yourself.

## The grid

Why carry the power at \qty{400}{kV}? A line delivers the power $P = VI$, and its resistance $R$ takes the power $I^2R = P^2R/V^2$. For the same power, ten times the voltage means a tenth of the current and a hundredth of the loss, @fig:far-loss-voltage.

::: estimate est:far-grid (Power lines at two voltages)
A line of resistance $R = \qty{10}{\ohm}$, about $\qty{300}{km}$ of a thick aluminium cable, carries $P = \qty{500}{MW}$, the output of a large power station. At $V = \qty{400}{kV}$ the current is $I = P/V = \qty{1.25e3}{A}$, and the line takes
$$ I^2R = (\qty{1.25e3}{A})^2 \times \qty{10}{\ohm} = \qty{16}{MW} , $$
about three percent of the power. At $\qty{20}{kV}$, the voltage of the generator, the current would be 20 times as large and the loss 400 times as large, $\qty{6.3}{GW}$: more than the power that the line carries. The line cannot work at that voltage.
:::

::: figure fig:far-loss-voltage {fig=e1-10-loss-voltage width=0.8}
The loss in the line of @est:far-grid, with $R = \qty{10}{\ohm}$ and $P = \qty{500}{MW}$, in percent of the power, against the voltage. Both scales are logarithmic. The loss $PR/V^2$ falls by a factor of 100 for each factor of 10 in the voltage. It is 3.1 percent at \qty{400}{kV}, 41 percent at \qty{110}{kV} and 1250 percent at \qty{20}{kV}. In the shaded band the formula gives a loss larger than the power, which no line can carry. The band starts at $V = \sqrt{PR} = \qty{71}{kV}$.
:::

So the [grid]{.idx key="power grid"} steps the voltage up at the power station and down again near the users, in several steps, @fig:far-grid. In the 1880s [Thomas Edison]{.idx key="Edison, Thomas"} built power networks with direct current at about \qty{110}{V}, which had to be near their users. Networks with AC and transformers, built by [George Westinghouse]{.idx key="Westinghouse, George"} with the patents of [Nikola Tesla]{.idx key="Tesla, Nikola"} and others, could send the power far, and by the 1890s AC had won. Today the longest lines carry direct current at voltages up to about \qty{1100}{kV}, which loses less in a long cable. At each end of such a line, electronic converters change AC to DC and back, and transformers still make the high voltage.

::: figure fig:far-grid {fig=e1-10-grid width=1}
From the power station to the socket. A generator gives about \qty{20}{kV}. A transformer steps it up to \qty{400}{kV} for the long lines. Substations step it down to \qty{110}{kV} and \qty{20}{kV} for a region and a town, and a transformer in the street gives \qty{230}{V} for the houses. The current in each part is in the inverse ratio of the voltage.
:::

::: check chk:far-transformer
1. A transformer has 1000 turns on the primary and 50 on the secondary. The primary is joined to $\qty{230}{V}$ AC. Find the secondary voltage. What does it give if the primary is joined to a $\qty{12}{V}$ car battery?
2. In @ex:far-transformer, the secondary drives $\qty{5.0}{A}$. Find the primary current, for an ideal transformer.
3. In @est:far-grid the voltage is raised from $\qty{400}{kV}$ to $\qty{800}{kV}$. By what factor does the loss in the line change?
:::
