---
title: Misconceptions
---

Five wrong ideas about conductors and capacitors are common. For each one, first ask yourself what is wrong with it, and then read the evidence.

::: misconception mis:cap-stores-charge (A capacitor stores charge)
A charged capacitor has $+Q$ on one plate and $-Q$ on the other, so its net charge is zero, the same as before it was charged. The battery only moved charge from one plate to the other. @fig:cap-mis-net-zero shows this with signs: the battery moves three electrons from the top plate to the bottom plate, and the net charge stays zero. What the capacitor stores is energy, $Q^2/(2C)$ (@eq:cap-energy), and the energy is in the field between the plates (@sec:cap-energy). "The charge of a capacitor" is a short name for $Q$, the charge on one plate.
:::

::: figure fig:cap-mis-net-zero {fig=e1-05-net-zero width=1}
Charging does not change the net charge of a capacitor. Each plate is neutral metal: a row of plus signs (the nuclei) and a row of minus signs (the electrons). (a) With the switch open, each plate has six of each, and the net charge is zero. (b) With the switch closed, the battery has moved three electrons from the top plate round the circuit to the bottom plate. The top plate has $+Q$ and the bottom plate $-Q$, so the net charge is still zero. What is new is the field $\mathbf{E}$ between the plates, which holds the energy. The numbers of signs are for the drawing only.
:::

::: misconception mis:cap-dielectric-conducts (The dielectric lets a little charge through)
The charges of a dielectric stay in their molecules: they shift or turn, but no charge crosses from one face to the other (@sec:cap-dielectrics). The bound charge on the faces of a slab is the end of a chain of small dipoles, not charge that came from the plates. The current that a real capacitor [leaks]{.idx key="capacitor!leakage of"} is a flaw of its insulator, and a good film lets a charged capacitor keep its charge for hours.
:::

::: misconception mis:cap-no-charges-inside (The field in a metal is zero because no charges are there)
A metal is full of charges: each atom has its nucleus and its electrons, and some electrons are free to move. The field inside is zero because the free electrons moved until the field of all the charges of the metal cancels the outside field at each point (@sec:cap-conductors). Put a metal in a field, and its free charges move for a short time and then stop. That they stop is the sign that the field inside is zero.
:::

::: misconception mis:cap-larger-voltage (A larger capacitor can take a larger voltage)
Its capacitance says how much charge a capacitor takes for each volt, not how many volts it can take. How many it can take depends on the field at which its insulator breaks down and on the thickness of the insulator (@sec:cap-dielectrics). A thinner film gives a larger capacitance and a lower rating. In a shop, a capacitor of \qty{1000}{µF} rated \qty{16}{V} sits next to one of \qty{1}{µF} rated \qty{50}{V}.
:::

::: misconception mis:cap-series-add (Capacitors in series add, like resistors in series)
In series, capacitors that start uncharged carry the same charge, and their voltages add. So it is the reciprocals that add: $1/C_\text{eq} = 1/C_1 + 1/C_2$ (@eq:cap-series in @sec:cap-combinations), and the result is smaller than the smallest capacitor. Two capacitors in series act like one capacitor with a larger gap (@fig:cap-mis-gap-area). In parallel they act like one capacitor with a larger area, and their capacitances add. The rules for resistors (Chapter 6) are the other way round.
:::

::: figure fig:cap-mis-gap-area {fig=e1-05-gap-area width=1}
Two equal capacitors, each with the plate area $A$, the gap $d$ and $C = \varepsilon_0 A/d$, seen from the side. (a) In series, the two middle plates and the wire between them carry $-Q$ and $+Q$, so the field is the same in the two gaps and the voltages add, as across one gap $2d$. The pair acts like one capacitor with the gap $2d$, and $C_\text{eq} = C/2$. (b) In parallel, the two capacitors have the same voltage and their charges add, as on one plate of area $2A$. The pair acts like one capacitor with the area $2A$, and $C_\text{eq} = 2C$.
:::
