---
title: Energy in a capacitor
---

A camera flash is bright because its capacitor gives back in a millisecond the energy that it took in over some seconds. To charge a capacitor, a battery moves charge from one plate to the other, against the field between them. Its work stays in the capacitor as electric potential energy until the capacitor discharges. This section computes the energy in two ways, from the charges and from the field. Then it uses the energy to find the force between the plates.

## The energy from the charges

::: derivation der:cap-energy (The energy of a charged capacitor)
<!-- phb:allow U003 v is the voltage q/C during the charging, not a speed -->
Charge a capacitor $C$ in small steps. When it holds the charge $q$, its voltage is $v = q/C$. To move the next charge $\mathrm{d}q$ from the negative plate to the positive plate takes the work $v\,\mathrm{d}q = (q/C)\,\mathrm{d}q$. From $q = 0$ to $q = Q$ the work is
$$ U = \int_0^Q \frac{q}{C}\,\mathrm{d}q = \frac{Q^2}{2C} = \frac12 CV^2 = \frac12 QV , $$ {#eq:cap-energy}
where $V = Q/C$ is the final voltage. All three forms are equal, and each is useful: $Q^2/(2C)$ when the charge is fixed, $\tfrac12 CV^2$ when the voltage is fixed.
:::

::: lean der:cap-energy
Lean checks this derivation for $C \ne 0$. With the integral of Mathlib, it shows that the integral of $q/C$ from $0$ to $Q$ is $Q^2/(2C)$, and that with $V = Q/C$ this equals $\tfrac12 CV^2$ and $\tfrac12 QV$, as in @eq:cap-energy. Lean also checks @der:cap-coax-energy for $0 < a < b$: the integral of the energy over the thin tubes is $\lambda^2 l\ln(b/a)/(4\pi\varepsilon_0)$, and so is $Q^2/(2C)$. It checks @der:cap-force too: $U = Q^2x/(2\varepsilon_0 A)$ has the derivative $Q^2/(2\varepsilon_0 A) = \tfrac12 QE$ in $x$, which is @eq:cap-force.
:::

@fig:cap-charging shows the integral as an area. Because the voltage grows in proportion to the charge, the work is the area of a triangle, half of $QV$. The first charge crosses for no work, and only the last charge crosses the full voltage $V$.

::: figure fig:cap-charging {fig=e1-05-charging width=0.8}
The voltage $v = q/C$ of a capacitor against its charge $q$ while it charges. To move the next small charge $\mathrm{d}q$ (the narrow strip) takes the work $v\,\mathrm{d}q$, the area of the strip. The work from $0$ to $Q$ is the tinted triangle, $\tfrac12 QV$. The dashed rectangle $QV$ is the energy that the battery gives.
:::

The battery gives the whole charge $Q$ at its full voltage $V$, so it does the work $QV$. Only half of it, $\tfrac12 QV$, goes into the capacitor. The other half heats the wires and the battery while the current flows, whatever their resistance; Chapter 6 shows this with a resistor in the circuit.

::: example ex:cap-flash (The flash of a camera)
The [flash capacitor]{.idx} of @fig:cap-opening has $C = \qty{120}{µF}$ and is charged to \qty{330}{V}. Find its charge and its energy, and the mean power of the flash if the capacitor empties in \qty{1.0}{ms}.

The charge is $Q = CV = \qty{120e-6}{F} \times \qty{330}{V} = \qty{0.040}{C}$. The energy is
$$ U = \tfrac12 CV^2 = \tfrac12 \times \qty{120e-6}{F} \times (\qty{330}{V})^2 = \qty{6.5}{J} . $$
In \qty{1.0}{ms} the mean power is $\qty{6.5}{J}/\qty{1.0e-3}{s} = \qty{6.5}{kW}$. The [AA cell]{.idx} gives a power of a few watts, so it needs some seconds to fill the capacitor. The capacitor stores the energy and gives it back a thousand times faster.
:::

## The energy in the field

Where is this energy? For two plates, write @eq:cap-energy with $C = \varepsilon_0 A/d$ and $V = Ed$:
$$ U = \frac12\,\frac{\varepsilon_0 A}{d}\,(Ed)^2 = \frac{\varepsilon_0 E^2}{2}\,(Ad) . $$ {#eq:cap-energy-plates}
$Ad$ is the volume between the plates, where the field is. So the energy is the volume of the field times $u_E = \varepsilon_0E^2/2$, the energy per volume that @sec:pot-energy found for a charged shell (@eq:pot-energy-density). The capacitor gives the same $u_E$ from a different field, a uniform one between two plates.

A uniform field is a special case, so let us test $u_E$ on a field that is not uniform. In a coaxial cable the field falls as $1/r$.

::: derivation der:cap-coax-energy (The energy in the field of a coaxial cable)
Between the wire and the tube of @der:cap-coax, $E = \lambda/(2\pi\varepsilon_0 r)$. A thin tube of radius $r$, thickness $\mathrm{d}r$ and length $l$ has the volume $2\pi r l\,\mathrm{d}r$. The energy in the field is
$$ U = \int_a^b \frac{\varepsilon_0}{2}\,\frac{\lambda^2}{4\pi^2\varepsilon_0^2 r^2}\,2\pi r l\,\mathrm{d}r = \frac{\lambda^2 l}{4\pi\varepsilon_0}\ln\frac{b}{a} . $$
With $Q = \lambda l$ and $C = 2\pi\varepsilon_0 l/\ln(b/a)$ from @eq:cap-coax, $Q^2/(2C) = \lambda^2 l \ln(b/a)/(4\pi\varepsilon_0)$, the same value.
:::

@fig:cap-energy-density shows where the energy of the cable sits. Each thin tube of radius $r$ holds an energy in proportion to $\mathrm{d}r/r$. So half of the energy lies inside the radius where $\ln(r/a) = \tfrac12\ln(b/a)$, that is $r = \sqrt{ab}$.

::: figure fig:cap-energy-density {fig=e1-05-energy-density width=1}
(a) Between two plates the field is uniform, so the energy per volume $u_E$ is the same at each point between them (tint). (b) The thin coaxial cable of @ex:cap-coax, with $a = \qty{0.45}{mm}$ and $b = \qty{1.47}{mm}$. The solid curve is the energy per volume divided by its value at the wire, and the dashed curve is the part of the energy inside the radius $r$. The energy per volume falls as $1/r^2$, to 0.09 at the tube. Half of the energy is inside $r = \sqrt{ab} = \qty{0.81}{mm}$.
:::

For charges at rest, the charge picture and the field picture give the same energy, and either one serves. The field picture says where the energy is. Chapter 13 shows that only this picture works for a radio wave, which carries energy through empty space.

## The force between the plates

One plate has $+Q$ and the other $-Q$, so the plates attract each other. From the energy we find the force without a sum over the charges.

::: derivation der:cap-force (The force between the plates)
Disconnect the capacitor from the battery, so that $Q$ stays fixed, and pull one plate away by $\mathrm{d}x$. With the gap $x$, @eq:cap-energy and @eq:cap-plates give $U = Q^2 x/(2\varepsilon_0 A)$. Your pull $F$ does the work $F\,\mathrm{d}x = \mathrm{d}U$, so the plates attract with
$$ F = \frac{\mathrm{d}U}{\mathrm{d}x} = \frac{Q^2}{2\varepsilon_0 A} = \frac12 QE . $$ {#eq:cap-force}
At fixed charge $E = Q/(\varepsilon_0 A)$ does not depend on $x$, so neither does the force.
:::

Why $\tfrac12 QE$ and not $QE$? The field $E$ between the plates is the sum of the fields of the two plates, each $E/2$ (@fig:cap-force). A plate does not push on itself, so each plate feels only the field $E/2$ of the other plate. Divide @eq:cap-force by $A$: the pull on each square metre of a plate is
$$ \frac{F}{A} = \frac{\sigma^2}{2\varepsilon_0} = \frac{\varepsilon_0E^2}{2} = u_E . $$ {#eq:cap-pressure}
The same holds at the surface of each charged conductor. Inside the metal the field is zero and outside it is $\sigma/\varepsilon_0$, and the charge of the surface layer feels the mean of the two, $\sigma/(2\varepsilon_0)$. So each charged metal surface feels an outward pull of $\sigma^2/(2\varepsilon_0)$ on each square metre, whatever the sign of $\sigma$. The [soda-can meter]{.idx} of Chapter 2 uses this pull.

::: figure fig:cap-force {fig=e1-05-force width=0.8}
The force between the plates. Each plate has a field of size $E/2$ on both of its sides (thin arrows). Between the plates the two fields add to $E$; outside they cancel. The upper plate, with $+Q$, feels only the field of the lower plate, $E/2$, so it is pulled down with $\tfrac12 QE$; the lower plate is pulled up with the same force.
:::

::: example ex:cap-force (The force at fixed charge)
The plates of @ex:cap-plates (\qty{10}{cm} by \qty{10}{cm}, $C = \varepsilon_0 A/d = \qty{88.54}{pF}$ at $d = \qty{1.0}{mm}$) are charged to \qty{1.0}{kV} and disconnected. Find the force between them. Then you pull the plates apart to \qty{2.0}{mm}. Compare your work with the change of the energy.

$Q = CV = \qty{88.54}{nC}$, so
$$ F = \frac{Q^2}{2\varepsilon_0 A} = \frac{(\qty{88.54e-9}{C})^2}{2 \times \const[4]{epsilon_0} \times \qty{0.010}{m^2}} = \qty{0.0443}{N} , $$
the weight of \qty{4.5}{g}. The force does not change as the gap grows, so your work is $\qty{0.0443}{N} \times \qty{1.0e-3}{m} = \qty{44.3}{µJ}$. The energy is $\tfrac12 QV = \qty{44.3}{µJ}$ at first. At \qty{2.0}{mm} the capacitance is half, so the voltage is \qty{2.0}{kV} and the energy doubles, to \qty{88.5}{µJ}. It grew by its first value, \qty{44.3}{µJ}, the work you did.
:::

In the 1860s [William Thomson]{.idx key="Thomson, William"} used this pull to measure voltages: his [absolute electrometer]{.idx} measures the force on one plate, and $V = d\sqrt{2F/(\varepsilon_0 A)}$ follows from @eq:cap-force.

::: check chk:cap-energy
1. A capacitor of \qty{10}{µF} is charged to \qty{12}{V}. How much energy does it hold? How much energy did the battery give?
2. You double the voltage of a capacitor. By what factor does its energy grow?
3. A disconnected capacitor has its gap doubled. What happens to $Q$, $V$, $E$ and $U$?
4. Find $u_E$ between two plates \qty{1.0}{mm} apart at \qty{100}{V}.
:::
