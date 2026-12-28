---
title: Line charges and cylinders
---

Many conductors are long and thin: the two wires of a cable, a wire over a metal bench, the cables of a power line over the ground. Far from their ends the field does not change along them, and the problem lives in the plane across them. In that plane a long straight line with the charge $\lambda$ per metre has the field $\lambda/(2\pi\varepsilon_0 s)$ at the distance $s$ (E1, @sec:gau-symmetry), and so the potential
$$ V = -\frac{\lambda}{2\pi\varepsilon_0}\ln\frac{s}{s_0} , $$
where $s_0$ sets the zero. The logarithm does not vanish far away, so the zero must be set somewhere near. For two lines with $+\lambda$ and $-\lambda$ the arbitrary lengths cancel, and that pair is the start of everything in this section.

## Two lines and the circles of Apollonius

Put $+\lambda$ at $x = c$ and $-\lambda$ at $x = -c$ on the $x$ axis. At a point at the distance $r_+$ from the first and $r_-$ from the second, the potential is
$$ V = \frac{\lambda}{2\pi\varepsilon_0}\ln\frac{r_-}{r_+} . $$ {#eq:bnd-line-pair}
It is zero on the plane $x = 0$, where $r_- = r_+$. An equipotential is a curve on which the ratio $k = r_-/r_+$ is fixed. A short calculation, @exr:bnd-apollonius, shows that each such curve is a circle, the circle of Apollonius of the two points. For $k > 1$ it surrounds $+\lambda$, with its centre at $x = h$ and the radius $a$, where
$$ h = c\,\frac{k^2 + 1}{k^2 - 1} , \qquad a = \frac{2ck}{k^2 - 1} , \qquad h^2 - a^2 = c^2 . $$ {#eq:bnd-apollonius}
The field lines are circles too, all through the two lines, and they cut the equipotentials at right angles (@fig:bnd-wires (a)). The line charges sit at the two points that are mirror images in every one of the circles: $c$ and $h$ obey $(h - c)(h + c) = a^2$, which is the rule $b = a^2/d$ of the sphere, read from the centre of the circle.

So any metal cylinder that fits one of the circles can replace the line charge inside it, and the field outside does not change. That gives the image of a line charge in a cylinder. A line $\lambda$ at the distance $d$ from the axis of a long conducting cylinder of radius $a$ has the image $-\lambda$ at $a^2/d$ from the axis, and the cylinder is an equipotential. Unlike the sphere, the image has the full size of the line. In two dimensions the potential of a line does not vanish far away, so a grounded cylinder has no meaning by itself, and we fix the charge of the cylinder instead. With the image only, the cylinder carries $-\lambda$. A line at the axis adds any other charge, as the second image did for the insulated sphere.

::: figure fig:bnd-wires {fig=e4-01-wires width=1}
Two long wires. (a) The equipotentials of $+\lambda$ and $-\lambda$ (dots) at $x = \pm c$, circles of Apollonius (grey), and the field lines, circles through the two dots (ink). Two of the equipotentials are filled in as wires of radius $a = 0.75\,c$ with their centres at $h = 1.25\,c$; the line charges sit inside them, off their centres. (b) The capacitance per metre of two wires of radius $a$ with the distance $D$ between their axes, against $D/2a$, from @eq:bnd-two-wires (ink) and from the thin-wire form $\pi\varepsilon_0/\ln(D/a)$ (dashed). The dot is @ex:bnd-wires.
:::

## Two wires and a wire over the ground

Two parallel wires of radius $a$, with the distance $D = 2h$ between their axes, carry $+\lambda$ and $-\lambda$. Each wire is a circle of @eq:bnd-apollonius, so the field outside is that of two lines at $x = \pm c$ with $c = \sqrt{h^2 - a^2}$. On the surface of the right wire $k = (h + c)/a$, and the logarithm of that number is $\operatorname{arccosh}(h/a)$. By @eq:bnd-line-pair the two wires differ in potential by $(\lambda/\pi\varepsilon_0)\operatorname{arccosh}(h/a)$, so the capacitance per metre is
$$ C' = \frac{\pi\varepsilon_0}{\operatorname{arccosh}(D/2a)} \approx \frac{\pi\varepsilon_0}{\ln(D/a)} \quad (D \gg a) . $$ {#eq:bnd-two-wires}
A wire of radius $a$ with its axis at the height $h$ over a grounded plane is half of this picture, since the plane $x = 0$ is the equipotential $V = 0$. It holds the same $\lambda$ at half the voltage, so
$$ C' = \frac{2\pi\varepsilon_0}{\operatorname{arccosh}(h/a)} . $$ {#eq:bnd-wire-ground}

::: example ex:bnd-wires (Two wires of a cable)
Two wires of radius $a = \qty{1.0}{mm}$ run parallel, with $D = \qty{10}{cm}$ between their axes. Find their capacitance per metre, and where the line charges of @eq:bnd-apollonius sit.

*Estimate.* A coaxial cable has about \qty{100}{pF/m}, with its conductors a few millimetres apart and a plastic between them. Wires far apart in air hold much less charge per volt, so a few picofarads per metre is the guess.

*Solution.* With $D/2a = 50$, $\operatorname{arccosh}50 = 4.605$, and
$$ C' = \frac{\pi \times \qty{8.854e-12}{F/m}}{4.605} = \qty{6.04}{pF/m} . $$
The line charges sit at $c = \sqrt{h^2 - a^2} = \sqrt{(\qty{50}{mm})^2 - (\qty{1}{mm})^2}$, which is \qty{10}{\micro m} closer to the middle than the axes.

*Check.* The thin-wire form gives $\pi\varepsilon_0/\ln 100$, the same \qty{6.04}{pF/m} to three figures, since the shift of \qty{10}{\micro m} is tiny next to the distance. A wire of the same size \qty{5}{cm} over a metal bench, @eq:bnd-wire-ground, has twice as much, \qty{12.1}{pF/m}. Chapter 7 uses $C'$ for the impedance of a line of two wires.
:::

The charge on each wire is not spread evenly. It crowds on the side that faces the other wire, because the line charge sits off the centre on that side. For thin wires far apart the crowding is small, and for wires that almost touch it is large. The same exact solution gives the force between the wires and the field at their surfaces, which decides when the air between them breaks down (@exr:bnd-twin-spark).

## The field under a power line

A line for \qty{400}{kV} carries three phases. The voltage between any two phases is \qty{400}{kV} (RMS), so each phase is $400/\sqrt{3} = \qty{231}{kV}$ from the ground, with the three phases a third of a period apart. Take a typical design: the three phases side by side, \qty{8}{m} apart, at the height $h = \qty{12}{m}$ in the middle of a span. Each phase is a bundle of four cables, which acts on the far field like one conductor of the radius $r_\mathrm{eq} = \qty{0.21}{m}$. The ground conducts well enough at \qty{50}{Hz} to be a grounded plane (@exr:bnd-ground-conductor), so each phase has its image at the depth $h$.

Start with one phase and no others. By @eq:bnd-wire-ground it holds $\lambda = 2\pi\varepsilon_0V/\operatorname{arccosh}(h/r_\mathrm{eq}) = \qty{2.71}{\micro C/m}$. At the ground the fields of the line and of its image add, both vertical, and right under the line
$$ E = \frac{2\lambda}{2\pi\varepsilon_0 h} = \qty{8.1}{kV/m} . $$
With three phases, the charge of each depends on the voltages of all three, through the images. The potential of conductor $i$ is $\sum_j P_{ij}\lambda_j$, with $P_{ii} = \ln(2h/r_\mathrm{eq})/(2\pi\varepsilon_0)$ and $P_{ij} = \ln(\ell_{ij}'/\ell_{ij})/(2\pi\varepsilon_0)$, where $\ell_{ij}$ is the distance from conductor $i$ to conductor $j$ and $\ell_{ij}'$ the distance to its image. These are the coefficients of potential of the set of conductors. Solve the three equations with the voltages as complex amplitudes. The outer phases hold \qty{3.35}{\micro C/m} and the middle one \qty{3.68}{\micro C/m}, more than one phase by itself, because the other two are at the opposite sign for most of each period.

At the ground the three fields add as complex amplitudes, and the phases partly cancel. @fig:bnd-power-line plots the result. Under the middle phase the field is \qty{2.73}{kV/m}, the largest field is \qty{5.47}{kV/m} at \qty{10.2}{m} to each side, and at \qty{30}{m} it has fallen to \qty{1.18}{kV/m}. Far away the three charges and their images look like a set whose total is zero, so the field falls faster than for one phase.

::: figure fig:bnd-power-line {fig=e4-01-power-line width=1}
The RMS field at the ground across a line for \qty{400}{kV}, three phases at the height \qty{12}{m} and \qty{8}{m} apart, against the distance $x$ from the middle. Dashed: one phase at \qty{231}{kV} by itself, \qty{8.1}{kV/m} under the line. Ink: the three phases, \qty{2.73}{kV/m} in the middle and \qty{5.47}{kV/m} at $x = \pm\qty{10.2}{m}$ (dots). The thin line is the reference level of \qty{5}{kV/m} for the public at \qty{50}{Hz} [@icnirp2010]. The marks at the top show the three phases.
:::

The reference level of \qty{5}{kV/m} at \qty{50}{Hz} is a value below which the limits on the field inside the body are met with a margin [@icnirp2010]. Above it a closer study is needed, not an alarm. A person standing under the line is a grounded conductor that pulls the field lines onto the head, so the field at the top of the head is larger than the field at the ground in empty space. The current that this field drives through the body to the ground is of order ten microamperes for each kilovolt per metre, which @exr:bnd-person-under-line estimates. Lines are built higher over roads and houses for this reason, since the field at the ground falls as the line goes higher.

::: check chk:bnd-lines
1. Two wires carry $+\lambda$ and $-\lambda$. Where is the equipotential $V = 0$?
2. By what factor does the capacitance of @ex:bnd-wires change if the wires are moved to \qty{20}{cm} apart?
3. Why is the field at the ground under the middle of a line with three phases smaller than under one phase by itself?
:::
