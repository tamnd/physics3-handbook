---
title: The Hall effect
---

Open a compass app and turn your phone: the arrow keeps pointing north, but there is no needle in the phone. In many phones the sensor is a thin strip with a current, and it uses the force of @sec:mag-force-on-wire. This force acts on the moving charges inside the strip. They cannot leave it, but they can move a little toward one side. The small shift makes a voltage across the strip, the [Hall voltage]{.idx}. It tells the strength of the field. It also tells the sign of the charges that carry the current and how many there are in each cubic metre.

## The Hall voltage

Take a flat strip of width $w$ and thickness $h$, with a current $I$ along its length, in a field $\mathbf{B}$ at a right angle to the strip, along its thickness (@fig:mag-hall). Suppose first that the carriers are positive, with the charge $q$. They drift along the current with the drift speed $v_\mathrm{d}$, and the force $q\mathbf{v}_\mathrm{d}\times\mathbf{B}$ pushes them toward one edge. Charge builds up on that edge, and the opposite edge is left with the opposite charge. The two edges make an electric field $\mathbf{E}_\mathrm{H}$ across the strip, and its force on the carriers is opposite to the magnetic force. In a short time the two forces balance, and the carriers then drift straight along the strip again. This sideways push on the carriers, and the voltage $V_\mathrm{H}$ that it makes across the strip, is the **Hall effect**. @fig:mag-hall-strip shows the strip in space: $\mathbf{B}$ is along the thickness $h$, and $V_\mathrm{H}$ is across the width $w$.

::: figure fig:mag-hall {fig=e1-07-hall width=0.95 interactive=hall-effect}
A strip with the current $I$ toward the right in a field $\mathbf{B}$ out of the page. (a) Positive carriers drift to the right. The magnetic force pushes them toward the lower edge, which becomes positive, and the upper edge becomes negative. (b) Negative carriers drift to the left for the same current. The force on them also points toward the lower edge, which now becomes negative. The sign of the Hall voltage between the edges is opposite in the two cases.
:::

::: figure fig:mag-hall-strip {fig=e1-07-hall-strip width=0.7}
The strip of @fig:mag-hall in space, for positive carriers. The current $I$ flows along the length, and the field $\mathbf{B}$ goes through the strip along its thickness $h$. The front face becomes positive and the back face negative, so the Hall field $\mathbf{E}_\mathrm{H}$ points across the width $w$, from the front face to the back face. A voltmeter between the middles of the two faces reads $V_\mathrm{H}$. The thickness is drawn larger than to scale: in @ex:mag-hall-copper the width is 100 times the thickness.
:::

::: derivation der:mag-hall-voltage (The Hall voltage)
In the steady state the electric and magnetic forces on a carrier cancel, $qE_\mathrm{H} = qv_\mathrm{d}B$, so $E_\mathrm{H} = v_\mathrm{d}B$. The voltage across the width is $V_\mathrm{H} = E_\mathrm{H}w = v_\mathrm{d}Bw$. Chapter 6 relates the drift speed to the current: with $n$ carriers per unit volume, $I = nqv_\mathrm{d}A$, where $A = wh$ is the area of the cross-section. So $v_\mathrm{d} = I/(nqwh)$, and
$$ V_\mathrm{H} = \frac{IB}{nqh} . $$ {#eq:mag-hall-voltage}
:::

Three things follow from @eq:mag-hall-voltage.

- *The sign of the carriers.* For the same current, positive carriers drift with the current and negative carriers against it, but the magnetic force pushes both toward the same edge (@fig:mag-hall). So the sign of the Hall voltage is the sign of $q$. A voltmeter across the strip tells which sign the charges that carry the current have, which no measurement of the current itself can tell.
- *The number of carriers.* With $I$, $B$ and $h$ known, the measured $V_\mathrm{H}$ gives $nq$, and with $q = \pm e$ it gives $n$.
- *A thin strip with few carriers gives a large voltage.* $V_\mathrm{H}$ grows as $1/(nh)$. A metal has about one free electron for each atom, so its Hall voltage is small. A [semiconductor]{.idx sub="Hall voltage in"} has millions of times fewer carriers, so its Hall voltage is large. For the same current, field and thickness, the difference is a factor of about ten million (@fig:mag-hall-carriers).

::: example ex:mag-hall-copper (The Hall voltage of a copper strip)
A [copper]{.idx sub="Hall voltage in"} strip is $\qty{1.0}{cm}$ wide and $\qty{0.10}{mm}$ thick and carries $\qty{10}{A}$ in a field of $\qty{1.0}{T}$ at a right angle to it. Copper has $n = \qty{8.5e28}{m^-3}$ free electrons per cubic metre, one for each atom. Find the drift speed and the Hall voltage.

The drift speed is
$$ v_\mathrm{d} = \frac{I}{newh} = \frac{\qty{10}{A}}{\qty{8.5e28}{m^-3} \times \const[4]{e} \times \qty{1.0e-2}{m} \times \qty{1.0e-4}{m}} = \qty{7.3e-4}{m/s} , $$
less than a millimetre each second. By @eq:mag-hall-voltage,
$$ V_\mathrm{H} = \frac{IB}{neh} = \frac{\qty{10}{A} \times \qty{1.0}{T}}{\qty{8.5e28}{m^-3} \times \const[4]{e} \times \qty{1.0e-4}{m}} = \qty{7.3e-6}{V} , $$
about $\qty{7}{\mu V}$. This is small but easy to measure with a good voltmeter. Its sign shows that the carriers in copper are negative, as for electrons.
:::

## What the measurements show

[Edwin Hall]{.idx key="Hall, Edwin H."} found the effect in 1879, in a thin leaf of gold on a glass plate [@hall1879]. This was 18 years before Thomson found the electron, and the sign of the carriers in a metal was not known. For copper, silver, gold and the alkali metals, the measured Hall voltage has the sign of negative carriers, and @eq:mag-hall-voltage with $q = -e$ gives a number $n$ of the size of one electron for each atom. For some metals, such as aluminium and beryllium, the Hall voltage has the sign of positive carriers [@ashcroft1976]. @fig:mag-hall-carriers shows the measured values for six metals. The simple model of free charges cannot explain this. The theory of electrons in a crystal (volume C1) explains it: in some metals the current behaves as if it were carried by positive "holes", places where an electron is missing.

::: figure fig:mag-hall-carriers {fig=e1-07-hall-carriers width=0.95}
(a) Six metals in strong fields [@ashcroft1976]. Each bar is $(nq)_\mathrm{Hall}$, the value of $nq$ that the measured Hall voltage gives, divided by $-e\,n_\mathrm{val}$, where $n_\mathrm{val}$ is the number of valence electrons per cubic metre. The model of free electrons gives 1, and lithium and sodium are near it. For beryllium, magnesium, indium and aluminium the bar is negative: the Hall voltage has the sign of positive carriers. (b) The Hall voltage $V_\mathrm{H} = IB/(neh)$ against $n$, for $I = \qty{1.0}{mA}$, $B = \qty{0.10}{T}$ and $h = \qty{10}{\mu m}$, as in @ex:mag-hall-sensor. The sensor gives $\qty{6.2}{mV}$, and a copper layer of the same size gives $\qty{0.73}{nV}$.
:::

In semiconductors, the Hall effect is the standard way to measure the carriers. Silicon with a small amount of phosphorus has negative carriers ([n-type]{.idx key="semiconductor!n-type"}), and silicon with a small amount of boron has positive carriers ([p-type]{.idx key="semiconductor!p-type"}). The Hall voltage shows which, and how many.

## The Hall sensor

Turn @eq:mag-hall-voltage around. With a fixed current through a strip whose $n$ and $h$ are known, the Hall voltage is proportional to $B$:
$$ B = \frac{nqh}{I}\,V_\mathrm{H} . $$
A **Hall sensor** is a small chip of a semiconductor that does this, with an amplifier on the same chip. It measures one component of $\mathbf{B}$, the component at a right angle to its strip. Three of them at right angles measure the vector $\mathbf{B}$. Many phones carry such a three-axis sensor to find the north for their maps. Other phones use sensors whose resistance changes in a field. The lab of this chapter uses the sensor of a phone to measure the field of the Earth.

::: example ex:mag-hall-sensor (A semiconductor sensor)
A Hall sensor has $n = \qty{1.0e22}{m^-3}$ carriers per cubic metre in a layer $\qty{10}{\mu m}$ thick, with a current of $\qty{1.0}{mA}$. Find the Hall voltage in the field $\qty{50}{\mu T}$ of the Earth and in a field of $\qty{0.10}{T}$ near a magnet.

By @eq:mag-hall-voltage with $q = e$, in the field of the Earth,
$$ V_\mathrm{H} = \frac{\qty{1.0e-3}{A} \times \qty{50e-6}{T}}{\qty{1.0e22}{m^-3} \times \const[4]{e} \times \qty{10e-6}{m}} = \qty{3.1e-6}{V} , $$
and in $\qty{0.10}{T}$ the voltage is 2000 times larger, $\qty{6.2}{mV}$. The amplifier on the chip makes these voltages large enough to read.
:::

::: check chk:mag-hall
1. In @fig:mag-hall, the field is reversed and the current stays the same. What happens to the Hall voltage?
2. A strip of a new material gives a Hall voltage with the sign of positive carriers. What does this tell you about the carriers?
3. Why does a Hall sensor use a thin layer of a semiconductor, and not a thick piece of copper?
:::
