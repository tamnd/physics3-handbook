---
title: Ferromagnetism
---

Stroke a steel needle a few times with a magnet, always in the same direction. Now the needle picks up a pin, and it still does so after you put the magnet away. A copper needle does not. Iron, nickel, cobalt and a few alloys and oxides are in a class of their own. A field of a thousandth of a tesla, from a small coil, gives them a magnetization close to that of all their atoms lined up, and some of them keep it when the coil is switched off. This response is **ferromagnetism**. This section explains where it comes from, why it depends on what was done to the material before, and how engineers use it.

## Neighbours that line up

In a ferromagnet, the moments of neighbouring atoms line up with each other even with no field. Is it the magnetic field of one atom that turns its neighbour? An estimate says no.

::: estimate est:mmt-neighbour (The magnetic energy of two neighbouring iron atoms)
Two iron atoms in the metal are $r = \qty{0.248}{nm}$ apart, and each has the moment $m = 2.2\,\mu_\mathrm{B}$ (@est:mmt-iron-atom). On the axis of one, @eq:mmt-dipole-axis gives the field $\mu_0 m/(2\pi r^3)$, and the energy of the other moment along it is
$$ U = \frac{\mu_0 m^2}{2\pi r^3} = \qty{5.5e-24}{J} . $$
Divided by $k_\mathrm{B}$, this is $\qty{0.4}{K}$. The thermal motion at any temperature above a fraction of a kelvin would turn the moments at random.
:::

But the moments of iron stay in line at temperatures up to $\qty{1043}{K}$. So the force that lines them up is not magnetic. It is a quantum effect, the exchange interaction. It comes from the electric repulsion between electrons and from the rule that two electrons cannot be in the same state. Its energy is thousands of times larger than the magnetic energy of the estimate. Q1 Modern Physics treats it. Here we take it as given: below a temperature that depends on the material, the moments of a ferromagnet line up by themselves.

::: definition def:mmt-curie-temperature (The Curie temperature)
The **Curie temperature** $T_\mathrm{C}$ of a ferromagnet is the temperature above which its moments no longer line up by themselves. Above $T_\mathrm{C}$ the material is paramagnetic.
:::

The table gives measured values [@kittel2005]. [Gadolinium]{.idx key="gadolinium"} has its Curie temperature near room temperature: on a cold day it is a ferromagnet, and on a warm day it is not. Curie found that iron loses its strong magnetism above a definite temperature (@xp:mmt-curie); for iron it is 770 °C, where the metal glows. @fig:mmt-curie-temp shows how the magnetization at saturation falls to zero at $T_\mathrm{C}$.

| Material | $T_\mathrm{C}$ (K) |
| --- | --- |
| cobalt | 1388 |
| iron | 1043 |
| nickel | 627 |
| gadolinium | 292 |

::: figure fig:mmt-curie-temp {fig=e1-09-curie-temp width=1 interactive=curie-temp}
(a) The magnetization at saturation, as a fraction of its value at zero temperature, against $T/T_\mathrm{C}$, in the simplest model of a ferromagnet, the mean-field model. It falls slowly at first, then steeply, and is zero at $T_\mathrm{C}$ and above. (b) The four materials of the table on one temperature axis, with room temperature marked. The curve is a model, not a measurement.
:::

## Domains

If all the moments of a piece of iron lined up, every piece of iron would be a strong magnet. But a nail from a box does not pick up other nails. A body magnetized in one direction has a large field outside it, and this field holds energy. A body has less energy if it splits into **magnetic domains**: regions, each magnetized to saturation, but in different directions, so that their outside fields nearly cancel (@fig:mmt-domains). Between two domains there is a thin wall, some tens of nanometres thick in iron, in which the moments turn from one direction to the other. A domain is typically a few micrometres to a millimetre across, so it holds billions of atoms.

::: figure fig:mmt-domains {fig=e1-09-domains width=1 interactive=domains}
A crystal of iron in a field $\mathbf{H}$ that grows from left to right. (a) No field: four domains magnetized round a closed path, and almost no field outside. (b) A weak field to the right: the walls move: the domain along the field grows, and the domain against it shrinks. (c) A strong field: one domain fills the crystal, and its magnetization turns along the field. The magnetization of the crystal, the sum over its domains, grows from (a) to (c).
:::

In a field, the domains along the field grow and the others shrink: their walls move. In a weak field, the walls move back when the field is removed. In a stronger field, a wall jumps past defects in the crystal and stays there. Then the iron keeps some magnetization when the field is removed, as the needle does. In the strongest fields, the magnetization of the last domains turns along the field, and the iron is saturated.

## Hysteresis

A sample of iron in a coil, with $H$ set by the current (@ex:mmt-iron-rod), shows the results of the motion of the [domain walls]{.idx key="domain wall"}. @fig:mmt-hysteresis is the plot of $B$ in the iron against $H$.

Start with iron that is not magnetized, at the origin. As $H$ grows, $B$ grows, first slowly, then steeply, then slowly again as the iron saturates. This is the [first magnetization curve]{.idx}. Now make $H$ smaller. $B$ does not go back along the same curve: at $H = 0$ the iron keeps the field $B_\mathrm{r}$. To make $B$ zero, $H$ must be reversed to $-H_\mathrm{c}$. Go on to the negative saturation and back, and $B$ goes round a closed loop. The state of the iron depends on what was done to it before, not only on the present $H$. This is **hysteresis**.

::: definition def:mmt-remanence (Remanence and coercivity)
On the loop of $B$ against $H$, the **remanence** $B_\mathrm{r}$ is the value of $B$ at $H = 0$ after saturation. The **coercivity** $H_\mathrm{c}$ is the size of the reverse $H$ that brings $B$ to zero.
:::

::: figure fig:mmt-hysteresis {fig=e1-09-hysteresis width=1}
The hysteresis loop of $B$ against $H$ for a model of a soft iron. The first magnetization curve (dashed) starts at the origin. The loop crosses the $B$ axis at $\pm B_\mathrm{r}$, the remanence, and the $H$ axis at $\pm H_\mathrm{c}$, the coercivity. The arrows show the sense in which the loop is traced. The loop is a model, drawn to show its parts, not a measurement.
:::

@fig:mmt-loop-domains follows the domains round the falling half of the loop. At saturation (1) one domain fills the crystal. At $H = 0$ (2) domains in other directions come back, but the walls are stuck on defects, so the domains along the old field are still the largest: this is the remanence. At $-H_\mathrm{c}$ (3) the reverse field has pushed the walls far enough that the domains cancel and $B$ is zero. At the negative saturation (4) one domain points the other way. On the rising half of the loop the same happens with all the arrows reversed.

::: figure fig:mmt-loop-domains {fig=e1-09-loop-domains width=1}
The domains at four points on the falling half of the hysteresis loop. (1) Positive saturation: one domain along the field. (2) The remanence, at $H = 0$: the domain along the old field is still the largest. (3) The coercive field $-H_\mathrm{c}$: the domains cancel and $B = 0$. (4) Negative saturation: one domain against the old field. The sketches show the idea, they are not a simulation of the walls.
:::


So $\mu_r = B/(\mu_0 H)$ is not a constant for iron. Along the first curve it starts at a few hundred, rises to a few thousand where the curve is steep, and falls toward 1 at saturation. The value $\mu_r = 1000$ of @ex:mmt-iron-rod is a typical value on the steep part.

Going round the loop costs energy. With the law of induction of Chapter 10, one finds that the coil does the work $H\,\mathrm{d}B$ on each unit of volume of the core when $B$ changes by $\mathrm{d}B$. Round a full loop the sum is
$$ \frac{W}{V} = \oint H\,\mathrm{d}B , $$ {#eq:mmt-loop-loss}
the area of the loop. This energy turns into [heat]{.idx key="hysteresis!energy loss"} in the core, once each cycle.

::: estimate est:mmt-transformer-loss (The loss in the core of a transformer)
A [transformer core]{.idx key="transformer!core"} of [electrical steel]{.idx} goes round its loop 50 times per second, to $B = \pm\qty{1.5}{T}$. Take a loop about as wide as $2H_\mathrm{c}$, with $H_\mathrm{c} = \qty{50}{A/m}$. Its area is about $2H_\mathrm{c} \times 2B = \qty{300}{J/m^3}$. At 50 cycles per second, a core of volume $\qty{1e-3}{m^3}$, about $\qty{8}{kg}$, then loses about
$$ P = \qty{50}{Hz} \times \qty{300}{J/m^3} \times \qty{1e-3}{m^3} = \qty{15}{W} . $$
:::

That is why the steel of transformer cores is made to have a narrow loop. The estimate is an upper bound for a loop of that width, because a real loop is not a rectangle.

## Soft and hard magnetic materials

The width of the loop sorts the ferromagnets into two kinds (@fig:mmt-soft-hard). A soft material has a narrow loop, with a coercivity below about $\qty{100}{A/m}$: a small current turns its magnetization round, and it loses little energy per cycle. Soft iron and electrical steel are used for the cores of transformers, motors and electromagnets. A hard material has a wide loop, with a coercivity of $\qty{1e5}{A/m}$ or more: it keeps its magnetization against a large reverse field. [Hard materials]{.idx key="magnetic material!hard"} make [permanent magnets]{.idx key="permanent magnet"}. In the best of them, NdFeB, the coercivity is about $\qty{1e6}{A/m}$ [@coey2010].

::: figure fig:mmt-soft-hard {fig=e1-09-soft-hard width=1}
Model loops of a soft and a hard material, drawn with $\mu_0 M$ against $H$ on the same axes. (a) The soft loop is so narrow that it looks like one curve at this scale; its coercivity is ten thousand times smaller than that of the hard loop. (b) The same soft loop, with the $H$ axis stretched a thousand times. The loops are models, not measurements.
:::

## Permanent magnets

A permanent magnet works on the part of its loop between $H = 0$ and $H = -H_\mathrm{c}$. @fig:mmt-bhm shows why: inside a magnet with no free current, $\mathbf{H}$ points against $\mathbf{M}$. The shorter the magnet along its magnetization, the larger this reverse $H$. A short disc of a [soft material]{.idx key="magnetic material!soft"} would lose its magnetization to its own reverse field at once. A hard material keeps it.

::: example ex:mmt-reverse-field (The reverse field in a disc magnet)
The NdFeB disc of @ex:mmt-ndfeb has $M = \qty{1.02e6}{A/m}$. Its thickness $h$ is half its diameter, so its reverse field is larger than in the magnet of @fig:mmt-bhm. Find $H$ at its centre, and compare it with the coercivity.

*Solution.* The bound current is that of a short solenoid of radius $a = d/2$ and length $h$, with the current per length $M$. At the centre of such a solenoid (@sec:bsv-biot-savart), $B = \mu_0 M\,(h/2)/\sqrt{(h/2)^2 + a^2} = 0.447\,\mu_0 M$. Then @eq:mmt-h-field gives
$$ H = \frac{B}{\mu_0} - M = -0.553\,M = \qty{-5.6e5}{A/m} . $$
The coercivity of NdFeB is about $\qty{1e6}{A/m}$, about twice as large, so the magnet keeps its magnetization. A disc of soft iron, with $H_\mathrm{c}$ near $\qty{100}{A/m}$, could not.
:::

The useful field that a magnet gives outside it, for its volume, is largest at one point of this part of the loop, where the product $BH$ is largest. This maximum $(BH)_\mathrm{max}$ is the [figure of merit]{.idx sub="of a magnet material"} of a magnet material. For NdFeB it is up to about $\qty{4e5}{J/m^3}$, hundreds of times that of the steel magnets of 1900 [@coey2010].

## The magnetic circuit

An electromagnet, a transformer and the head of a tape recorder all guide the field round a closed path of iron, often with a short gap of air. This is a [magnetic circuit]{.idx}.

::: derivation der:mmt-circuit (The field in a ring with a gap)
An iron ring of mean length $\ell$ and relative permeability $\mu_r$ has a thin gap of width $g$ and a coil of $N$ turns with the current $I$ (@fig:mmt-circuit). The lines of $\mathbf{B}$ have no ends (@eq:bsv-gauss-b), and the iron guides them round the ring, so the same $B$ crosses each cross-section of the ring and the gap, as long as the gap is thin compared with the width of the ring. In the iron $H_\mathrm{iron} = B/(\mu_0\mu_r)$; in the gap $H_\mathrm{gap} = B/\mu_0$. Ampère's law for $\mathbf{H}$, @eq:mmt-ampere-h, round the ring gives
$$ H_\mathrm{iron}\,\ell + H_\mathrm{gap}\,g = NI , $$
so
$$ B = \frac{\mu_0 N I}{\ell/\mu_r + g} . $$ {#eq:mmt-circuit}
:::

::: figure fig:mmt-circuit {fig=e1-09-circuit width=1}
(a) An iron ring with a coil of $N$ turns and a thin gap of width $g$. The dashed line of mean length $\ell$ runs round the ring and across the gap. (b) The field $B$ in the gap against $g$, from @eq:mmt-circuit, for the ring of @ex:mmt-gap. A gap of $\qty{0.15}{mm}$, the length $\ell/\mu_r$, halves the field.
:::

::: example ex:mmt-gap (An electromagnet with a gap)
The ring has $\ell = \qty{0.30}{m}$ and $\mu_r = 2000$, and a coil of $N = 400$ turns with $I = \qty{0.50}{A}$. Find $B$ with no gap and with a gap of $g = \qty{2.0}{mm}$.

*Estimate.* With no gap, the iron multiplies the field $\mu_0 N I/\ell$, about $\qty{8e-4}{T}$, by 2000, to about $\qty{1.7}{T}$. A gap of $\qty{2}{mm}$ is as hard to cross as $2000 \times \qty{2}{mm} = \qty{4}{m}$ of iron, much longer than the ring.

*Solution.* $NI = \qty{200}{A}$ and $\ell/\mu_r = \qty{1.5e-4}{m}$. With no gap, @eq:mmt-circuit gives
$$ B = \frac{\mu_0 N I \mu_r}{\ell} = \qty{1.68}{T} . $$
With the gap, the denominator is $\qty{1.5e-4}{m} + \qty{2.0e-3}{m} = \qty{2.15e-3}{m}$, and
$$ B = \frac{\mu_0 N I}{\ell/\mu_r + g} = \qty{0.117}{T} . $$

*Check.* With the gap, $H_\mathrm{gap}\,g = Bg/\mu_0 = \qty{186}{A}$, 93 % of $NI$. Almost all of the current is spent on the gap. With no gap, $\qty{1.68}{T}$ is close to the saturation of iron, $\qty{2.15}{T}$, so in a real ring $\mu_r$ would be smaller there and so would $B$.
:::

The gap decides the field. This is why the gap of an electromagnet is kept as short as the job allows, and why a transformer core has no gap at all.

::: check chk:mmt-ferro
1. Above what temperature is nickel paramagnetic?
2. A ring of iron was saturated, and then the current in its coil was switched off. Is $B$ in the iron zero? If not, how do you make it zero?
3. An iron ring has $\ell/\mu_r = \qty{0.10}{mm}$. Which gap halves the field that the ring has with no gap?
4. Why is a permanent magnet made of a hard material, and not of a soft one?
:::
