---
title: "Stress, strain and Young's modulus"
---

Hang the same load on a thin steel wire and on a thick one of the same length. The thin wire stretches more, so the two wires have different spring constants, although both are steel. This section finds a number that belongs to the steel itself, whatever the size of the wire.

## Thick and thin wires

Chapter 9 gave a model of a solid: atoms held in their places by forces that act like small, stiff springs (@sec:wgt-normal, @fig:wgt-atoms). In this model a wire is a bundle of chains of atoms. The chains run along the wire side by side, and each chain is a row of springs in series. @sec:spr-two-springs showed what this means for the length: a wire twice as long stretches twice as much under the same load.

The thickness works the other way. All the chains share the load, so a wire with twice the area of cross-section has twice as many chains to carry it. Each chain carries half the load and stretches half as far, as two springs in parallel do. So the thick wire stretches half as much as the thin one, @fig:spr-thick-thin.

::: figure fig:spr-thick-thin {fig=s14-12-thick-thin width=0.9}
A model of two wires as chains of atoms joined by springs (not to scale). The two wires have the same material, length and load. (a) A thin wire. (b) A wire with twice the area of cross-section. The dashed lines mark the lower end of each wire with no load. Compare the stretches of the two wires.
:::

The extension $\Delta L$ of a wire therefore grows in proportion to the load $F$ and to the length $L$. It is inversely proportional to the area $A$ of the cross-section. A wire of twice the diameter has four times the area, so it stretches a quarter as much.

## Stress and strain

To compare wires of different sizes, divide out the size. The **stress** in a wire is the force that pulls it divided by the area of its cross-section:

$$ \sigma = \frac{F}{A} . $$ {#eq:spr-stress}

The stress is the force on each square metre of the cross-section. Its unit is the newton per square metre, the pascal ($\qty{1}{Pa} = \qty{1}{N/m^2}$), as for the pressure of the air in @sec:wgt-lift-lab. A thin and a thick wire under the same stress carry the same force on each chain of atoms.

The **strain** of a wire is its extension divided by its length with no load:

$$ \varepsilon = \frac{\Delta L}{L} . $$ {#eq:spr-strain}

It is a length divided by a length, so it has no unit. A strain of 0.001 means that each metre of the wire stretches by a millimetre. Both definitions assume a uniform wire, with the same cross-section all along it, that the load pulls along its length. The force then spreads evenly over the cross-section, and each part of the wire stretches by the same fraction. @fig:spr-wire marks the quantities on a wire.

::: figure fig:spr-wire {fig=s14-12-wire width=0.5 interactive=spr-wire}
A wire of length $L$ and cross-section $A$ hangs from a ceiling, and a load pulls its lower end down. The dashed line marks the lower end with no load, and the extension is drawn much larger than it is. Find the force, the area, the length and the extension that the stress and the strain use.
:::

The moving version of @fig:spr-wire lets you set the length, the diameter, the material and the load, and it shows the extension.

## Young's modulus

Measure the stress and the strain of a wire under larger and larger loads. Below the limit of proportionality, the strain grows in proportion to the stress, as the extension of a spring grows with the force (@law:spr-hooke). The ratio of the stress to the strain is then a constant of the material, its **Young's modulus** $E$:

$$ E = \frac{\sigma}{\varepsilon} . $$ {#eq:spr-modulus}

The strain has no unit, so $E$ has the unit of the stress, the pascal. The ratio is constant only below the limit of proportionality, for a wire, a rod or a cable that is pulled along its length. Young's modulus depends on the material, not on the size or the shape of the piece. A thin and a thick steel wire have the same $E$.

Now put the three definitions together. The stress is $F/A$ and the strain is $\Delta L/L$, so $E = (F/A)/(\Delta L/L)$, and the extension of a wire is

$$ \Delta L = \frac{F L}{E A} , $$ {#eq:spr-stretch}

for a uniform wire below its limit of proportionality. This is the model of @fig:spr-thick-thin with a number in it: the extension grows with $F$ and $L$ and shrinks with $A$. It is also Hooke's law for a wire, $F = k\,\Delta L$, with the spring constant $k = EA/L$. A short, thick wire has a large spring constant, and a long, thin wire a small one, though both have the same $E$.

The table gives Young's modulus for six materials. One gigapascal is $\qty{1}{GPa} = \qty{1e9}{Pa}$.

| material | $E$ (GPa) |
| --- | --- |
| steel | 200 |
| copper | 110 |
| aluminium | 70 |
| bone, pulled | 16 |
| nylon | 5 |
| tendon | 1 |

The values of the metals and of bone come from [@ling2016, Section 12.3], and those of nylon and tendon from [@urone2022, Section 5.3]. Such values hold for typical samples and differ by a few percent between tables. @fig:spr-moduli draws them as bars on a log scale, as in @sec:msr-powers-of-ten, because steel is 200 times as stiff as tendon. Rubber has a much smaller modulus than all six, and it can stretch far before it stops being elastic [@ling2016, Section 12.4].

::: figure fig:spr-moduli {fig=s14-12-moduli width=0.9}
Young's modulus of the six materials of the table, as bars on a log scale, where each step multiplies the modulus by 10. Compare the metals with the materials of the body.
:::

::: example ex:spr-steel-wire (The stretch of a steel wire)
A wire of hard steel, of the kind used for guitar strings, is \qty{2.0}{m} long and \qty{0.50}{mm} across. A load pulls it with \qty{50}{N}. Find the stress, the strain and the extension of the wire, @fig:spr-wire.

Inputs: $L = \qty{2.0}{m}$, the diameter $d = \qty{0.50}{mm}$, $F = \qty{50}{N}$, and $E = \qty{200}{GPa}$ from the table.

Estimate: the radius is \qty{0.25}{mm}, so the area is about $3 \times (\qty{0.25e-3}{m})^2$, or \qty{2e-7}{m^2}. The stress is then about $\qty{50}{N} / \qty{2e-7}{m^2} = \qty{2.5e8}{Pa}$. Divided by $E$, this gives a strain near 0.001 and an extension of a few millimetres.

The area of the cross-section is
$$ A = \pi \left( \frac{d}{2} \right)^2 = \pi \times (\qty{0.25e-3}{m})^2 = \qty{1.963e-7}{m^2} . $$

By @eq:spr-stress the stress is
$$ \sigma = \frac{F}{A} = \frac{\qty{50}{N}}{\qty{1.963e-7}{m^2}} = \qty{2.546e8}{Pa} . $$

By @eq:spr-modulus the strain is
$$ \varepsilon = \frac{\sigma}{E} = \frac{\qty{2.546e8}{Pa}}{\qty{2.00e11}{Pa}} = 0.001273 . $$

By @eq:spr-strain the extension is
$$ \Delta L = \varepsilon L = 0.001273 \times \qty{2.0}{m} = \qty{2.546e-3}{m} . $$

@eq:spr-stretch gives the same result in one step. To two figures, as the inputs, $\Delta L = \qty{2.5}{mm}$.

Units: in $FL/(EA)$ the unit is $\mathrm{N\,m}$ divided by $\mathrm{Pa\,m^2}$. A pascal times a square metre is a newton, so the unit is the metre.

Check: the result lies close to the estimate. The stress is about an eighth of the breaking stress of the strongest steels, \qty{2.0e9}{Pa} [@ling2016, Section 12.4]. We take the hard steel to stay below its limit of proportionality at this stress, as @eq:spr-stretch needs. Another table gives \qty{210}{GPa} for steel [@urone2022, Section 5.3], and then the extension is \qty{2.43}{mm}.
:::

## To the break

What happens to a wire past its limit of proportionality? Pull a copper wire harder and harder until it breaks, and plot the stress against the strain. @fig:spr-copper sketches the shape of this graph. Here the stress is the force divided by the area of the wire before the pull.

At first the graph is a straight line through the origin, and its slope is Young's modulus. For most materials the straight part holds up to a strain of about 0.001 [@urone2022, Section 5.3]. Past the limit of proportionality the graph bends, as the graph of the spring did in @sec:spr-hooke. A little further lies the elastic limit, up to which the wire goes back to its length when the load comes off.

Past the elastic limit, layers of atoms in the copper slide over each other, and the wire stretches for good. Take the load off, and the graph comes down along a line parallel to the first straight part: the wire keeps a permanent strain. Pull on, and the stress grows more slowly, reaches a largest value, and the wire grows thin at one place, where it breaks. The stress at the break is the breaking stress of the material [@ling2016, Section 12.4]. A designer keeps the stress in a lift cable far below the elastic limit, so that the cable always goes back to its length.

::: figure fig:spr-copper {fig=s14-12-copper width=0.9}
The stress against the strain of a copper wire that is pulled until it breaks. The graph is sketched and not to scale: on a real graph the straight part is much steeper and shorter. The dashed line shows the wire as the load comes off past the elastic limit. Follow the graph from the straight part to the break.
:::

::: check chk:spr-materials
1. Two copper wires have the same length, and one has twice the diameter of the other. Compare their extensions under the same load.
2. A steel cable with a cross-section of \qty{1.0e-4}{m^2} holds a load of \qty{20}{kN}. Find the stress in it.
3. A wire \qty{3.0}{m} long stretches by \qty{1.5}{mm}. Find its strain.
4. Why does the graph of stress against strain belong to the material, while the graph of load against extension belongs to one wire?
5. A copper wire of the same size replaces the steel wire of @ex:spr-steel-wire. Find its extension under the same load.
:::
