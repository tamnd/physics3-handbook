---
title: The Biot-Savart law
---

Turn a compass needle a little to one side and let it go. It swings back and forth before it comes to rest, and it swings faster where the field is stronger. So you can measure a magnetic field with a needle and a clock. In April 1820 [Hans Christian Oersted]{.idx key="Oersted, Hans Christian"} had seen a current turn a [compass]{.idx sub="turned by a current"}. In October [Jean-Baptiste Biot]{.idx key="Biot, Jean-Baptiste"} and [Félix Savart]{.idx key="Savart, Félix"} hung a small magnet near a long vertical wire and timed its swings at several distances. They found that the field of a long wire falls as $1/r$, where $r$ is the distance from the wire [@biot1820]. [Laplace]{.idx key="Laplace, Pierre-Simon"} then asked which law for a small piece of wire gives this $1/r$ when you add the pieces. This section states that law, the **Biot-Savart law**, and adds the pieces for a straight wire and for a loop.

## The law

To add up the field of a wire you need the field of a small piece of it. A current $I$ in a thin wire flows along the wire. Cut the wire into short pieces. A piece of length $\mathrm{d}\ell$ has the vector $\mathrm{d}\boldsymbol{\ell}$, which points along the wire in the direction of the current. The product $I\,\mathrm{d}\boldsymbol{\ell}$ is the **current element**. It plays the part that a small charge $\mathrm{d}q$ plays in Coulomb's law.

::: law law:bsv-biot-savart (The Biot-Savart law) {evidence=xp:bsv-oscillations lean="none: an empirical law; the evidence is the field of wires and coils, measured since 1820"}
A current element $I\,\mathrm{d}\boldsymbol{\ell}$ at the point $\mathbf{r}'$ makes at the point $\mathbf{r}$ the magnetic field
$$ \mathrm{d}\mathbf{B} = \frac{\mu_0}{4\pi}\,\frac{I\,\mathrm{d}\boldsymbol{\ell} \times \hat{\mathbf{r}}}{r^2} , $$ {#eq:bsv-element}
where $r$ is the distance from the element to the point and $\hat{\mathbf{r}}$ is the unit vector from the element toward the point. The field of a whole circuit is the sum of the fields of its elements:
$$ \mathbf{B} = \frac{\mu_0}{4\pi}\oint \frac{I\,\mathrm{d}\boldsymbol{\ell} \times \hat{\mathbf{r}}}{r^2} . $$ {#eq:bsv-law}
The constant $\mu_0$ is the **magnetic constant**, $\mu_0 = \const{mu_0}$ [@mohr2025].
:::

::: figure fig:bsv-element {fig=e1-08-element width=0.9 interactive=biotsavart}
(a) A current element $I\,\mathrm{d}\boldsymbol{\ell}$ on a wire, the vector $\mathbf{r}$ from the element to the point P, and the field $\mathrm{d}\mathbf{B}$ at P. The field is at right angles to both $\mathrm{d}\boldsymbol{\ell}$ and $\mathbf{r}$, here into the page. (b) The size of $\mathrm{d}B$ at the distance $r$, against the angle $\theta$ between $\mathrm{d}\boldsymbol{\ell}$ and $\mathbf{r}$. It is largest at right angles to the wire and zero along it. On the site you move a point and see the fields of the elements of a wire add up.
:::

@fig:bsv-element shows the geometry. Compare the law with the field of a small charge, $\mathrm{d}\mathbf{E} = k\,\mathrm{d}q\,\hat{\mathbf{r}}/r^2$. Both fall as $1/r^2$, and both add by superposition. But there are three differences.

- The source is a vector, $I\,\mathrm{d}\boldsymbol{\ell}$, and not a number. The field depends on the direction of the element.
- The field $\mathrm{d}\mathbf{B}$ is at right angles to the element and to $\hat{\mathbf{r}}$, by the cross product. It does not point toward the element or away from it. It goes round the element.
- Its size, $\mathrm{d}B = (\mu_0/4\pi)\,I\,\mathrm{d}\ell\,\sin\theta/r^2$, is zero on the line of the element and largest at right angles to it.

A current element cannot exist by itself. Charge that flows into a short piece of wire must flow out again, or charge collects at its ends. So the law is tested only through its sum over closed circuits, @eq:bsv-law. Many element laws give the same sum. The Biot-Savart form is the simplest one, and it is the one that agrees with Ampère's law of @sec:bsv-ampere.

The value of $\mu_0$ is close to $4\pi \times 10^{-7}\ \mathrm{N/A^2}$, and before 2019 it was exactly that number, by the definition of the ampere. @sec:bsv-parallel-wires tells the story. In a computation you can use
$$ \frac{\mu_0}{4\pi} = \qty{1.0e-7}{N/A^2} , $$
which is right to one part in $10^9$. The unit $\mathrm{N/A^2}$ is the same as $\mathrm{T\,m/A}$, because the tesla is $\mathrm{N/(A\,m)}$ (Chapter 7).

## A straight wire

::: derivation der:bsv-finite-wire (The field of a straight piece of wire)
A straight wire lies on the $y$ axis from $y = y_1$ to $y = y_2$, with the current $I$ along $+y$. Find the field at the point P at the distance $x$ from the wire, at the foot $y = 0$, as in @fig:bsv-finite-wire. An element at $y$ has $\mathrm{d}\boldsymbol{\ell} = \mathrm{d}y\,\hat{\mathbf{y}}$, and its distance to P is $r = \sqrt{x^2 + y^2}$. The sine of the angle between $\mathrm{d}\boldsymbol{\ell}$ and $\mathbf{r}$ is $x/r$. Every element gives a field in the same direction, at right angles to the plane of the wire and P, so the sizes add:
$$ B = \frac{\mu_0 I}{4\pi}\int_{y_1}^{y_2} \frac{x\,\mathrm{d}y}{(x^2 + y^2)^{3/2}} . $$
Put $y = x\tan\beta$, so $\mathrm{d}y = x\,\mathrm{d}\beta/\cos^2\beta$ and $x^2 + y^2 = x^2/\cos^2\beta$. The integrand becomes $\cos\beta\,\mathrm{d}\beta/x$, and
$$ B = \frac{\mu_0 I}{4\pi x}\left(\sin\beta_2 - \sin\beta_1\right) , $$ {#eq:bsv-finite-wire}
where $\beta_1$ and $\beta_2$ are the angles under which P sees the two ends, measured from the perpendicular to the wire, with $\sin\beta = y/\sqrt{x^2 + y^2}$.
:::

::: figure fig:bsv-finite-wire {fig=e1-08-finite-wire width=0.9}
A straight wire from $y_1$ to $y_2$ and a point P at the distance $x$. The angles $\beta_1$ and $\beta_2$ are measured from the perpendicular PO. An element $\mathrm{d}y$ at the angle $\beta$ is at the distance $r = x/\cos\beta$. Here $\beta_1$ is negative, because the lower end is below O.
:::

For a long wire, $\beta_1 \to -90^\circ$ and $\beta_2 \to +90^\circ$, so the bracket in @eq:bsv-finite-wire tends to 2. This gives the field of a [long straight wire]{.idx key="straight wire!field of a long"}.

::: derivation der:bsv-long-wire (The field of a long straight wire)
At the distance $r$ from a long straight wire with the current $I$,
$$ B = \frac{\mu_0 I}{2\pi r} . $$ {#eq:bsv-wire}
The field lines are circles round the wire, in planes at right angles to it. Their direction follows the [right-hand rule]{.idx sub="for a current"}: point the thumb of the right hand along the current, and the fingers curl in the direction of $\mathbf{B}$.
:::

::: experiment xp:bsv-oscillations (The swings of a magnet near a wire)
Biot and Savart hung a short magnetized needle on a thread, so that it could turn in a horizontal plane, near a long vertical wire. A magnet that is turned a little from the direction of the field swings back and forth, and the square of its rate of swings is proportional to the field at its place. They counted the swings in a fixed time with no current, which gave the field of the Earth only, and then with the current at several distances from the wire. They took away the part of the Earth, and found that the square of the rate fell as $1/r$ [@biot1820]. Later Biot bent the wire into a V and found how the field depends on the angle of the wire. Laplace showed that both results follow from one law for an element, @eq:bsv-element.
:::

This is the $1/r$ that Biot and Savart measured. @fig:bsv-wire-circles shows the circles and the rule. The field of a long line of charge also falls as $1/r$ (Chapter 3), for the same reason: the elements of a long line add up to $1/r$ when each one gives $1/r^2$. But the electric field points away from the line, and the magnetic field goes round it.

::: figure fig:bsv-wire-circles {fig=e1-08-wire-circles width=1}
(a) A long wire with the current $I$ out of the page. The field lines are circles. Their spacing grows with $r$, so that the field falls as $1/r$: the circles are drawn at radii in the ratio of equal steps of $\ln r$, with arrows of length $\propto B$. (b) The right-hand rule: the thumb along $I$, the fingers along $\mathbf{B}$.
:::

A real wire is not infinite. @fig:bsv-wire-loglog shows the field at the middle of a wire of length $L$, from @eq:bsv-finite-wire with $\sin\beta_2 = -\sin\beta_1 = (L/2)/\sqrt{r^2 + L^2/4}$. Near the wire, at $r \ll L$, the wire looks infinite and $B \propto 1/r$. Far from it, at $r \gg L$, the wire looks like one element of length $L$, and $B \approx \mu_0 I L/(4\pi r^2)$. Between the two the slope on the log-log plot changes from $-1$ to $-2$. For a rule: the field of a wire of length $L$ is within about 10 percent of @eq:bsv-wire out to $r = L/4$.

::: figure fig:bsv-wire-loglog {fig=e1-08-wire-loglog width=0.9}
The field at the middle of a straight wire of length $L$, in units of $\mu_0 I/(2\pi L)$, against $r/L$ on log-log axes. The thin lines are the long-wire field $\mu_0 I/(2\pi r)$, slope $-1$, and the field of one element, $\mu_0 I L/(4\pi r^2)$, slope $-2$. The curve leaves the first line at about $r = L/4$.
:::

::: example ex:bsv-wire-compass (A wire over a compass)
A long straight wire runs north to south, \qty{5.0}{cm} above a compass, and carries \qty{10}{A} toward the north. The horizontal part of the field of the Earth is \qty{20}{\mu T} toward the north, as in central Europe. Which way does the needle point?

*Estimate.* $\mu_0/(2\pi)$ is $2 \times 10^{-7}$ in SI units. With $I/r = 200$, the wire field is about $4 \times 10^{-5}\ \mathrm{T}$, twice the field of the Earth, so the needle turns by more than $45^\circ$.

*Solution.* Below the wire, the field of the wire is horizontal and at right angles to the wire, so it points east or west. Point the right thumb north along the current. Under the wire the fingers point west. The size is
$$ B_w = \frac{\mu_0 I}{2\pi r} = \frac{\const{mu_0} \times \qty{10}{A}}{2\pi \times \qty{0.050}{m}} = \qty{4.0e-5}{T} . $$
The needle points along the total horizontal field, $\qty{20}{\mu T}$ north plus $\qty{40}{\mu T}$ west. Its angle from north toward the west is
$$ \theta = \arctan\frac{40}{20} = 63^\circ . $$

*Check.* The direction agrees with what Oersted saw: the needle turns to stand across the wire. With the current reversed it turns $63^\circ$ to the east. @fig:bsv-wire-compass shows the vectors.
:::

::: figure fig:bsv-wire-compass {fig=e1-08-wire-compass width=0.9}
(a) The wire over the compass, seen from the side. (b) Seen from above: the field of the Earth $\mathbf{B}_E$ points north, the field of the wire $\mathbf{B}_w$ points west, and the needle lies along their sum, $63^\circ$ west of north.
:::

## A circular loop on its axis

::: derivation der:bsv-loop-axis (The field on the axis of a circular loop)
A loop of radius $R$ lies in the $xy$ plane with its centre at the origin, and carries the current $I$ counterclockwise as seen from $+z$. Find the field at the point P on the $z$ axis. Every element of the loop is at the same distance $r = \sqrt{R^2 + z^2}$ from P, and every element is at right angles to its vector $\mathbf{r}$, so each one gives
$$ \mathrm{d}B = \frac{\mu_0}{4\pi}\,\frac{I\,\mathrm{d}\ell}{R^2 + z^2} . $$
The field $\mathrm{d}\mathbf{B}$ is at right angles to $\mathbf{r}$ in the plane of $\mathbf{r}$ and the axis, as @fig:bsv-loop-axis shows. Its part across the axis is cancelled by the element on the other side of the loop. Its part along the axis is $\mathrm{d}B\,\sin\alpha$, where $\sin\alpha = R/\sqrt{R^2 + z^2}$, and these parts all point along $+z$. The sum over the loop gives $\oint \mathrm{d}\ell = 2\pi R$:
$$ B_z = \frac{\mu_0 I}{4\pi}\,\frac{2\pi R}{R^2 + z^2}\,\frac{R}{\sqrt{R^2 + z^2}} = \frac{\mu_0 I R^2}{2\left(R^2 + z^2\right)^{3/2}} . $$ {#eq:bsv-loop-axis}
:::

::: figure fig:bsv-loop-axis {fig=e1-08-loop-axis width=1}
A loop of radius $R$ seen from the side, and a point P on its axis. The elements at the top and at the bottom of the loop give the fields $\mathrm{d}\mathbf{B}_1$ and $\mathrm{d}\mathbf{B}_2$, each at right angles to its own $\mathbf{r}$. Their parts across the axis cancel, and their parts along the axis add. The angle $\alpha$ is between $\mathbf{r}$ and the axis.
:::

At the centre, $z = 0$, the loop gives its largest field,
$$ B_0 = \frac{\mu_0 I}{2R} . $$ {#eq:bsv-loop-centre}
A coil of $N$ turns wound close together gives $N$ times the field of one turn. The direction follows a second right-hand rule: curl the fingers along the current, and the thumb points along $\mathbf{B}$ at the centre.

::: example ex:bsv-loop-centre (The centre of a loop)
A loop of radius \qty{10}{cm} carries \qty{1.0}{A}. Find the field at its centre. How large is the current for the field of the Earth, about \qty{50}{\mu T}?

*Solution.* By @eq:bsv-loop-centre,
$$ B_0 = \frac{\mu_0 I}{2R} = \frac{\const{mu_0} \times \qty{1.0}{A}}{2 \times \qty{0.10}{m}} = \qty{6.3e-6}{T} . $$
That is $\qty{6.3}{\mu T}$, about one eighth of the field of the Earth. The field is proportional to the current, so a field of $\qty{50}{\mu T}$ needs about $\qty{8}{A}$ in one turn, or $\qty{0.08}{A}$ in a coil of 100 turns.

*Check.* A loop of radius $R$ gives at its centre $\pi$ times the field of a long wire at the distance $R$, $\mu_0 I/(2\pi R)$. All the elements of the loop are at the distance $R$ from the centre and at right angles to it, while most of a long wire is far away.
:::

@fig:bsv-loop-axis-plot shows @eq:bsv-loop-axis along the axis. The field falls to half its centre value at $z = 0.77R$, and to $0.35$ of it at $z = R$.

::: example ex:bsv-coil-axis (A coil of 100 turns)
A flat coil of 100 turns has the radius \qty{10}{cm} and carries \qty{1.0}{A}. Find the field at its centre, and on its axis at \qty{10}{cm} from the centre.

*Solution.* The centre field is 100 times the field of @ex:bsv-loop-centre: $B_0 = N\mu_0 I/(2R) = \qty{628}{\mu T}$. At $z = R$, @eq:bsv-loop-axis gives
$$ B = B_0\,\frac{R^3}{\left(R^2 + R^2\right)^{3/2}} = \frac{B_0}{2^{3/2}} = 0.354\,B_0 = \qty{222}{\mu T} . $$

*Check.* At $z = R$ each element is $\sqrt{2}$ times farther away than from the centre, which divides its field by 2, and only the part $\sin 45^\circ = 1/\sqrt{2}$ of it lies along the axis. The two factors give $1/2^{3/2}$.
:::

::: figure fig:bsv-loop-axis-plot {fig=e1-08-loop-axis-plot width=0.9}
The field on the axis of a loop, @eq:bsv-loop-axis, in units of its centre value $B_0 = \mu_0 I/(2R)$, against $z/R$. The dots are a sum over 48 straight pieces of the loop, made with @eq:bsv-finite-wire. The thin line is the far field $B_0 R^3/|z|^3$ of @eq:bsv-dipole-axis, which is within 10 percent of the exact curve beyond $|z| = 4R$.
:::

## The far field of a loop

Far from the loop, at $|z| \gg R$, the $R^2$ in the bracket of @eq:bsv-loop-axis is small beside $z^2$, and
$$ B_z \approx \frac{\mu_0 I R^2}{2|z|^3} = \frac{\mu_0}{4\pi}\,\frac{2m}{|z|^3} , $$ {#eq:bsv-dipole-axis}
with $m = I\pi R^2$, the current times the area of the loop. Chapter 7 calls $\mathbf{m} = I A\,\hat{\mathbf{n}}$ the magnetic moment of the loop. Compare the field of an electric dipole on its axis, $E_z \approx 2kp/z^3$ (Chapter 2): the same form, with $\mu_0/4\pi$ in place of $k$ and $m$ in place of $p$. The match holds off the axis too. A sum with @eq:bsv-law over the loop, at a point far away at the angle $\theta$ from the axis, gives
$$ \mathbf{B} = \frac{\mu_0}{4\pi}\,\frac{m}{r^3}\left(2\cos\theta\,\hat{\mathbf{r}} + \sin\theta\,\hat{\boldsymbol{\theta}}\right) , $$ {#eq:bsv-dipole}
the field of a [dipole]{.idx key="magnetic dipole!field of"}. A small loop of current is a magnetic dipole, and far away only its moment counts, not its shape: a square loop with the same $I A$ has the same far field. @fig:bsv-loop-dipole compares the lines near the loop with the lines of a dipole.

::: figure fig:bsv-loop-dipole {fig=e1-08-loop-dipole width=1}
(a) The field lines of a circular loop, cut through its axis, computed from the Biot-Savart law. Near the wire they are almost circles round it. (b) The lines of a point magnetic dipole with the same moment, @eq:bsv-dipole. Beyond about $2R$ the two pictures are hard to tell apart. Inside the loop the lines of (a) close through the loop, while the lines of (b) meet at the point.
:::

There is one place where the electric and the magnetic dipole differ. Between the charges of an electric dipole the field points from $+q$ to $-q$, against $\mathbf{p}$. Inside a [current loop]{.idx sub="field inside"} the field points along $\mathbf{m}$. The lines of $\mathbf{B}$ go through the loop and close outside. @sec:bsv-differential shows that this is the general rule: the lines of $\mathbf{B}$ never end.

::: check chk:bsv-biot-savart
1. A current element points along $+x$. In which direction is its field at a point on the $+y$ axis? On the $+x$ axis?
2. How far from a long wire with \qty{1.0}{A} is the field \qty{1.0}{\mu T}?
3. A loop of radius $R$ and a long wire at the distance $R$ carry the same current. Which gives the stronger field at the centre of the loop, and by what factor?
4. You double the radius of a loop and keep the current. By what factor does the field change at the centre? Far away on the axis?
:::
