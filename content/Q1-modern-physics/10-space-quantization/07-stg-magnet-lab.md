---
title: "Lab: a magnet in a field gradient"
---

Gerlach and Stern needed a field gradient of a thousand tesla per metre to push an atom sideways by a fifth of a millimetre. A magnet you can hold has a moment more than $10^{22}$ times larger. A weak gradient pushes it with a force you can weigh. In this lab a kitchen scale weighs the force of @eq:stg-force-z on a small magnet. The magnetometer of your phone measures the gradient. The slope of the force against the gradient gives the moment of the magnet, and from it the moment of one of its atoms.

## The field of a small magnet

Far from a magnet, its field is the field of a dipole with the moment $\mu$. On the axis of the dipole, at the distance $z$ from its centre, the field points along the axis and has the strength
$$
B = \frac{\mu_0 \mu}{2\pi z^3}.
$$ {#eq:stg-axis-field}
The field falls off as the cube of the distance, so its gradient along the axis has the size
$$
G = \left|\frac{\mathrm{d}B}{\mathrm{d}z}\right| = \frac{3B}{z}.
$$ {#eq:stg-axis-gradient}
Both formulas need $z$ to be large compared with the size of the magnet. Put a second magnet with the moment $\mu'$ on the same axis, along the field or against it. By @eq:stg-force-z it feels a force of the size $F = \mu'G$. When like poles face each other, the second moment points against the field, and the force pushes the magnets apart. Turn the second magnet over and its moment points along the field. Then the force pulls the magnets together with the same strength. Here the magnet differs from a silver atom. A magnet tilted by the angle $\theta$ feels $\mu'G\cos\theta$, any value between the two. An atom gives only the two values.

## The lab

::: lab lab:stg-magnet-gradient (The force on a magnet in a field gradient) {kind=home kit=extras}
*Goal.* From 25 to $\qty{60}{mm}$, measure the field of a disc magnet with the phone and the force on a second magnet with a scale. Find the moment from the slope of the force against the gradient, and the moment of one atom of the magnet.

*Kit.* Two neodymium disc magnets, $\qty{10}{mm}$ across and $\qty{3}{mm}$ thick. A kitchen scale that reads $\qty{0.01}{g}$. A ruler, adhesive tape, a wooden clothes peg and a pile of books. A heavy drinking glass of 100 to $\qty{200}{g}$, below the largest load of the scale. A phone with phyphox, whose magnetometer gives the three components of the field in microtesla [@staacks2018].

*Set-up.* The magnetometer sits at one point inside the phone. Find it first: move one magnet about $\qty{5}{cm}$ above the phone, flat face down, and mark where the reading is largest. For the field, lay the phone flat and hold one magnet above the mark in the clothes peg, with its flat face down, @fig:stg-magnet-setup (a). Grip the magnet at the tips of the jaws, so that the steel spring of the peg stays at least $\qty{3}{cm}$ away. For the force, turn the glass upside down on the scale and tape the second magnet to its flat bottom, @fig:stg-magnet-setup (b). The glass keeps the magnet $\qty{8}{cm}$ from the steel inside the scale. Turned over, the second magnet feels an upward pull of up to the weight of $\qty{9}{g}$, five times its own weight. So tape it down, on a holder far heavier than that pull. The tape also stops the push of like poles from sliding a loose magnet aside or flipping it. Hold the first magnet above it in the peg, clamped under the books, with like poles facing.

::: figure fig:stg-magnet-setup {fig=q1-10-magnet-setup width=1 alt="Two panels, side views. Panel a: a phone lying flat on a table, with a small cross inside it marking the sensor. Above the cross a disc magnet is held at the tip of a clothes peg fixed to a pile of books. A vertical ruler stands beside the phone, and a dimension line marks the distance d from the back of the phone to the centre of the magnet. Panel b: a kitchen scale with an upturned drinking glass on it and a disc magnet taped to the flat bottom of the glass. Above it a second disc magnet is held at the tip of a clothes peg fixed to a pile of books, with a dimension line z between the centres of the magnets. The faces of each magnet are labelled N and S, and in panel b the two N faces point at each other."}
The two set-ups of the lab. (a) The phone measures the field $B$ of one magnet, held at the distance $d$ above the back of the phone. The sensor lies a few millimetres deeper. (b) The scale measures the force on the second magnet at the distance $z$ between the centres. The magnet is taped to an upturned glass, which keeps it away from the steel of the scale.
:::

*Steps.*

1. Put the glass upside down on the scale and set the scale to zero. Lay one magnet on the glass and write down its mass.
2. Start the magnetometer of phyphox with no magnet near the phone. Write down the component perpendicular to the screen, the background from the Earth and the room.
3. Hold the magnet at $d = 25, 30, 35, 40, 45, 50$ and $\qty{60}{mm}$ above the back of the phone, measured to the centre of the magnet. At each distance read the same component and subtract the background.
4. Tape the second magnet to the middle of the glass, and set the scale to zero again.
5. Hold the first magnet at the same seven distances above the second, measured centre to centre. Read the scale at each distance.
6. Untape the second magnet, turn it over, tape it down again and set the scale to zero. Read the scale again at each distance. The reading now falls below zero.

*Analysis.* The sensor lies a few millimetres below the back of the phone, where you cannot see it. A slip of $\qty{2}{mm}$ at $\qty{25}{mm}$ changes $B$ by about 25 percent, so find the depth first. By @eq:stg-axis-field, $B = k/z^3$ with a constant $k$, so $B^{-1/3} = z/k^{1/3}$ grows in step with $z$. Plot $B^{-1/3}$ against $d$: the points lie on a straight line, which cuts the $d$ axis at minus the depth of the sensor. Add the depth to each $d$ to get $z$. Then plot $\ln B$ against $\ln z$. By @eq:stg-axis-field the points should lie on a straight line with the slope $-3$. If they do, find $k = Bz^3$ for each distance and take the mean. Then $\mu = 2\pi k/\mu_0$, and $G = 3k/z^4$ at each distance, by @eq:stg-axis-gradient. A change $\Delta M$ of the scale reading means the force $F = \Delta M \times \qty{9.81}{m/s^2}$. Plot $F$ against $G$ and fit a straight line through zero (math3:P2, Chapter 10). Its slope is $\mu'$, the moment of the second magnet.

*A sample record.* The readings in @tbl:stg-magnet-record are simulated, not measured. The model treats both magnets as point dipoles with $\mu = \qty{0.24}{A.m^2}$. It adds a random error of $\qty{0.3}{mm}$ to each distance, of 1 percent and $\qty{3}{\micro T}$ to each field, and of $\qty{0.02}{g}$ to each scale reading. The simulated magnet weighs $\qty{1.77}{g}$. The model knows the true distance from the sensor, so the table gives $z$ directly. Take your own readings and use your own numbers.

| $z$ (mm) | $B$ ($\mu$T) | reading, like poles facing (g) | reading, second magnet turned over (g) |
| --- | --- | --- | --- |
| 25 | 3077 | 8.83 | −9.01 |
| 30 | 1821 | 4.48 | −3.95 |
| 35 | 1080 | 2.39 | −2.40 |
| 40 | 751 | 1.40 | −1.34 |
| 45 | 519 | 0.88 | −0.89 |
| 50 | 384 | 0.56 | −0.55 |
| 60 | 224 | 0.27 | −0.32 |

: A simulated record: the field of one magnet, with the background subtracted, and the change of the scale reading under the second magnet. The readings come from a model, not from a real kit. {#tbl:stg-magnet-record}

*Results.* The fit of $\ln B$ against $\ln z$ has the slope $-3.00 \pm 0.03$, so the field falls off as $1/z^3$, @fig:stg-magnet-record (a). The mean of $Bz^3$ is $k = \qty{4.79e-8}{T.m^3}$ with a standard error of 0.7 percent. That gives $\mu = 2\pi k/\mu_0 = \qty{0.239}{A.m^2}$ for the first magnet. The gradient runs from $\qty{0.368}{T/m}$ at $\qty{25}{mm}$ to $\qty{0.011}{T/m}$ at $\qty{60}{mm}$. The force against the gradient lies on a line through zero, @fig:stg-magnet-record (b), with the slope $\mu' = \qty{0.238}{A.m^2}$. Its error has two parts: $\qty{0.0020}{A.m^2}$ from the scatter of the points, and 0.7 percent, or $\qty{0.0017}{A.m^2}$, from $k$. The second part enters every $G$ in the same way, so it does not average out. Together they give $\mu' = (0.238 \pm 0.003)\ \mathrm{A\,m^2}$. With the magnet turned over the slope is $\qty{-0.237}{A.m^2}$, the same size with the other sign. The two magnets have the same moment within the errors, as two magnets from one batch should.

::: figure fig:stg-magnet-record {fig=q1-10-magnet-record width=1 alt="Two panels. Panel a: the field B in microtesla against the distance z in mm, both on logarithmic axes, z from 20 to 70 and B from 100 to 5000. Seven dots fall on a straight line labelled B proportional to z to the minus 3. Panel b: the force F in millinewtons against the gradient G in tesla per metre from 0 to 0.4. Seven filled dots rise along a straight line through zero to 87 mN at 0.37 T per m, labelled like poles. Seven open circles fall along a second line through zero to minus 88 mN, labelled turned over."}
A simulated record of the lab, from a model of two point dipoles with random errors, not from a real kit. (a) The field on the axis of one magnet falls off as $1/z^3$, @eq:stg-axis-field. (b) The force on the second magnet against the gradient $G = 3k/z^4$. The lines through zero have the slopes $\qty{0.238}{A.m^2}$ and $\qty{-0.237}{A.m^2}$.
:::

*The moment of an atom.* The magnet is $\mathrm{Nd_2Fe_{14}B}$, with the molar mass $\qty{1081}{g/mol}$. The simulated $\qty{1.77}{g}$ hold $9.86 \times 10^{20}$ formula units, with 14 iron atoms in each. The moment is $\mu'/\mu_\mathrm{B} = 2.57 \times 10^{22}$ Bohr magnetons, or 26 for each formula unit. Shared among the iron atoms, that is $1.86\,\mu_\mathrm{B}$ for each, close to the $2.2\,\mu_\mathrm{B}$ of an atom in pure iron [@coey2010]. Each iron atom holds about two unpaired electron spins, and in the magnet they all point one way.

*Doubts.* A disc $\qty{10}{mm}$ across is not a point. For this shape the true field on the axis lies 5 percent below @eq:stg-axis-field at $\qty{25}{mm}$ and 1 percent below at $\qty{60}{mm}$. Real readings would show $Bz^3$ rising slowly with $z$, so drop the nearest points if they fall below the line. Distances are hard to read to better than half a millimetre. Since $F$ goes as $z^{-4}$, a slip of $\qty{0.5}{mm}$ at $\qty{25}{mm}$ changes $F$ by 8 percent. Some phone sensors stop at about $\qty{4900}{\micro T}$; if yours does, start further away. The count of moments per atom ignores the neodymium atoms, which carry moments of their own. It also ignores that the grains of a real magnet are not all lined up.

*Your record.* Make the same table and the same two plots with your own readings. Then hold the upper magnet at $\qty{30}{mm}$. Tape the second magnet to a wedge of card on the glass, tilted by $45^\circ$ and then by $90^\circ$. Does the force fall as $\cos\theta$, and what would a silver atom do instead?

::: safety
Neodymium magnets pinch skin, and they break when they snap together. Slide them apart, do not pull. Keep them away from pacemakers, bank cards and small children, who can swallow them. Keep the magnets at least $\qty{2}{cm}$ from the phone. Tape the lower magnet down before you bring the other one near, and keep $\qty{25}{mm}$ as the smallest distance.
:::
:::

::: check chk:stg-magnet-lab
1. By what factor does the force on the second magnet fall when the distance doubles?
2. Why does the scale reading fall below zero when the second magnet is turned over?
3. A student puts the second magnet straight on the steel plate of the scale. Why does the record go wrong?
:::
