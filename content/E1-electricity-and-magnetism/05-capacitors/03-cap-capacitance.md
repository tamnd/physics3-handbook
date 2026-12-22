---
title: Capacitance
---

Join the two sheets of foil in @fig:cap-opening to a battery. It moves charge from one sheet to the other until their potential difference $V$ is the voltage of the battery. Two conductors like these, insulated from each other, that carry equal and opposite charges $+Q$ and $-Q$, are a **capacitor**. Double the charges, and by superposition the field doubles at each point, so $V$ doubles too. The ratio $Q/V$ depends only on the shapes, the sizes and the places of the conductors, and on the insulator between them.

::: definition def:cap-capacitance (Capacitance)
The **capacitance** of a capacitor is
$$ C = \frac{Q}{V} , $$ {#eq:cap-capacitance}
where $Q$ is the charge on the positive conductor and $V$ is the potential difference between the conductors. Its SI unit is the **farad**: \qty{1}{F} = \qty{1}{C/V}.
:::

A farad is a large capacitance. Capacitors in electronic circuits have from a few [picofarads]{.idx key="picofarad"} to some thousands of microfarads. @fig:cap-shapes shows the three shapes of this section.

::: figure fig:cap-shapes {fig=e1-05-shapes width=1}
Three capacitors with simple shapes. Left: two parallel plates of area $A$ at the distance $d$. Middle: a lone sphere of radius $R$; its partner conductor is far away. Right: a coaxial cable, a wire of radius $a$ inside a tube of radius $b$, seen end on.
:::

## Parallel plates

::: derivation der:cap-plates (The capacitance of parallel plates)
[Two plates]{.idx key="capacitor!parallel-plate"} of area $A$ are at the distance $d$, small compared with the size of the plates. The charges $\pm Q$ spread evenly over the inner faces, so $\sigma = Q/A$. Between the plates, the field is $E = \sigma/\varepsilon_0$ (Chapter 2), uniform, and the potential difference is $V = Ed = Qd/(\varepsilon_0 A)$ (Chapter 4). So
$$ C = \frac{\varepsilon_0 A}{d} . $$ {#eq:cap-plates}
:::

::: lean der:cap-plates
Lean checks the algebra of this derivation for nonzero $Q$, $A$, $d$ and $\varepsilon_0$: with $E = (Q/A)/\varepsilon_0$ and $V = Ed$, it shows that $Q/V = \varepsilon_0 A/d$, which is @eq:cap-plates. Lean also checks @der:cap-coax for $0 < a < b$. With the integral of Mathlib, the integral of $\lambda/(2\pi\varepsilon_0 r)$ from $a$ to $b$ is $(\lambda/(2\pi\varepsilon_0))\ln(b/a)$, and the capacitance per length is $2\pi\varepsilon_0/\ln(b/a)$, as in @eq:cap-coax.
:::

::: example ex:cap-plates (Two plates of 10 cm by 10 cm)
Two square plates with sides of \qty{10}{cm} are \qty{1.0}{mm} apart. Find the capacitance and the charge at \qty{10}{V}. What area would give \qty{1}{F} at the same distance?

$C = \varepsilon_0 A/d = \const[3]{epsilon_0} \times \qty{0.010}{m^2}/\qty{1.0e-3}{m} = \qty{8.9e-11}{F} = \qty{89}{pF}$. At \qty{10}{V} the charge is $Q = CV = \qty{0.89}{nC}$. For \qty{1}{F}, $A = Cd/\varepsilon_0 = \qty{1.1e8}{m^2}$, a square \qty{11}{km} on a side.
:::

So a capacitor of a microfarad needs a large area, a small gap and a good insulator between the plates. A [real capacitor]{.idx key="capacitor!rolled film"} rolls two long strips of metal foil, with strips of plastic film between them, into a small cylinder (@fig:cap-rolled).

::: figure fig:cap-rolled {fig=e1-05-rolled width=0.8}
A rolled capacitor. Two long strips of metal foil, with two strips of plastic film, are rolled into a cylinder. Each foil faces the other on both of its sides, so a strip of length $l$ and width $w$, at right angles to the page, gives about twice the capacitance of plates of area $lw$. A wire joins each foil to the circuit.
:::

## A sphere

A lone metal sphere of radius $R$ with the charge $Q$ has the potential $V = kQ/R$ (Chapter 4). Its partner is the far-away ground, at $V = 0$. So the capacitance of the sphere is
$$ C = \frac{R}{k} = 4\pi\varepsilon_0 R . $$ {#eq:cap-sphere}

::: example ex:cap-earth (The capacitance of the Earth)
Treat the [Earth]{.idx key="Earth!capacitance of"} as a lone metal sphere of radius $R_\oplus = \const{R_E_mean}$. Its capacitance is $4\pi\varepsilon_0 R_\oplus = \qty{7.1e-4}{F} = \qty{710}{µF}$. A capacitor of \qty{1000}{µF}, a cylinder about \qty{1}{cm} across, has more.
:::

## A coaxial cable

::: derivation der:cap-coax (The capacitance of a coaxial cable)
A wire of radius $a$ is on the axis of a metal tube of radius $b$. A length $l$ of the cable carries $+Q$ on the wire and $-Q$ on the tube, so $\lambda = Q/l$. Between the wire and the tube, the field is the field of a long line, $E = 2k\lambda/r = \lambda/(2\pi\varepsilon_0 r)$ (@eq:efl-line). Chapter 3 shows that the charge on the tube gives no field inside it. The potential difference is
$$ V = \int_a^b \frac{\lambda}{2\pi\varepsilon_0 r}\,\mathrm{d}r = \frac{\lambda}{2\pi\varepsilon_0}\ln\frac{b}{a} , \qquad \frac{C}{l} = \frac{Q/l}{V} = \frac{2\pi\varepsilon_0}{\ln(b/a)} . $$ {#eq:cap-coax}
:::

::: example ex:cap-coax (The capacitance of a thin coaxial cable)
A thin [coaxial cable]{.idx sub="capacitance of"} has $a = \qty{0.45}{mm}$ and $b = \qty{1.47}{mm}$. Find its capacitance per metre with air between the conductors.

$\ln(b/a) = 1.18$, so $C/l = 2\pi \times \const[3]{epsilon_0}/1.18 = \qty{47}{pF/m}$. The capacitance grows only with the logarithm of the ratio of the radii: a cable twice as thick, with the same ratio, has the same capacitance per metre. Real cables have a plastic between the conductors, which raises this value by a factor of about 2, as @sec:cap-dielectrics shows.
:::

## Edge effects

@eq:cap-plates assumes that the field is uniform between the plates and zero outside them. Near the edges of real plates the field bulges out. This edge field ends on extra charge near the edges and on the outer faces of the plates, so the real capacitance is larger than $\varepsilon_0 A/d$. @fig:cap-fringe shows a computed example.

::: figure fig:cap-fringe {fig=e1-05-capacitor-fringe}
Two thin plates of width $w = 3d$ at the distance $d$, at $+V/2$ and $-V/2$, in a grounded box of side $12d$, computed on a grid with the step $0.025d$. (a) Field lines and dashed equipotentials at $0$, $\pm V/8$, $\pm V/4$ and $\pm 3V/8$. Of the 26 field lines, 20 leave the inner face and go straight across; 6 leave the outer face and curve round the edges. (b) The charge density on the two faces of the positive plate, in units of $\varepsilon_0 V/d$. It is 1.00 at the middle of the inner face, the value for ideal plates, and 0.19 at the middle of the outer face. Both rise at the edges.
:::

In @fig:cap-fringe the outer faces carry 24 % of the charge. For these long strips the capacitance per unit length is $1.45\,\varepsilon_0 w/d$ in free space and $1.48\,\varepsilon_0 w/d$ in the box. The values of the density at the edges depend on the grid, because at a thin edge the density has no upper bound. The map shows why the capacitance grows; a plot of the ratio to @eq:cap-plates shows how much. @fig:cap-fringe-ratio gives the computed capacitance of two long strips of width $w$ at the distance $d$, divided by the value of @eq:cap-plates. The ratio is 1.17 for $w = 10d$ and 1.02 for $w = 100d$: the [edge correction]{.idx key="capacitor!edge correction of"} falls a little more slowly than $d/w$. The lab of this chapter uses plates about a hundred times wider than the gap, so the correction is a few percent there.

::: figure fig:cap-fringe-ratio {fig=e1-05-fringe-ratio width=0.8 interactive=plates-fringing}
The capacitance of two long parallel strips of width $w$ at the distance $d$, divided by $\varepsilon_0 A/d$, against $w/d$ on a log scale. The dots are computed from the condition that each strip has one potential; a grid solution of the same problem agrees with them within 0.4 %. The ratio goes to 1 as the strips grow.
:::

::: check chk:cap-capacitance
1. A capacitor holds \qty{6.0}{µC} at \qty{12}{V}. What is its capacitance?
2. Find the capacitance of two plates of area \qty{0.20}{m^2} at the distance \qty{0.50}{mm}.
3. You halve the gap of a parallel-plate capacitor and double the area of its plates. By what factor does $C$ change?
4. What radius must a lone sphere have for a capacitance of \qty{1.0}{pF}?
:::
