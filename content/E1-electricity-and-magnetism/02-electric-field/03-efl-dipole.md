---
title: The dipole
---

A [water molecule]{.idx} has no net charge, but its electrons sit closer to the oxygen atom than to the hydrogen atoms. One end of the molecule is negative and the other end positive. Many molecules are like this, and so is a stretched atom in a field. The simplest model of all of them is a pair of opposite charges.

::: definition def:efl-dipole (Electric dipole and dipole moment)
An **electric dipole** is a pair of charges $+q$ and $-q$ at a fixed distance $d$. Its **dipole moment** is the vector
$$ \mathbf{p} = q\,\mathbf{d} , $$ {#eq:efl-dipole-moment}
where $\mathbf{d}$ is the vector from $-q$ to $+q$. The size of $\mathbf{p}$ is $p = qd$, and its SI unit is the coulomb metre, C m.
:::

The net charge of a dipole is zero. Far away, the fields of $+q$ and $-q$ almost cancel, but not fully, because one charge is a little nearer than the other. We compute what is left, first on the axis of the dipole, then on its [bisector]{.idx key="dipole!field on the bisector"}.

## The field on the axis

Put the dipole on the $z$ axis, with $+q$ at $z = d/2$ and $-q$ at $z = -d/2$, so that $\mathbf{p}$ points along $+z$. Take a point P on the axis at $z > d/2$ (@fig:efl-dipole-geometry, a).

::: figure fig:efl-dipole-geometry {fig=e1-02-dipole-geometry width=0.8}
A dipole with $+q$ above $-q$ and $\mathbf{p}$ up. (a) At P on the axis, the field $\mathbf{E}_+$ of the nearer charge is larger than $\mathbf{E}_-$, and the sum points along $\mathbf{p}$. (b) At P on the bisector, $\mathbf{E}_+$ and $\mathbf{E}_-$ have the same size; their parts along the bisector cancel, and the sum points against $\mathbf{p}$.
:::

::: derivation der:efl-dipole-axis (The field on the axis of a dipole)
At P, the charge $+q$ is at the distance $z - d/2$, and its field points up, along $+z$. The charge $-q$ is at the distance $z + d/2$, and its field points down, toward it. By superposition (@eq:efl-superposition) the field is along the axis, with the component
$$ E_z = \frac{kq}{(z - d/2)^2} - \frac{kq}{(z + d/2)^2} . $$
Put the two fractions over one denominator. The numerator is $(z + d/2)^2 - (z - d/2)^2 = 2zd$, and the denominator is $(z - d/2)^2 (z + d/2)^2 = (z^2 - d^2/4)^2$. So
$$ E_z = \frac{2kqzd}{(z^2 - d^2/4)^2} . $$ {#eq:efl-dipole-axis-exact}
This result is exact. Far from the dipole, at $z \gg d$, the term $d^2/4$ is small beside $z^2$, and the denominator is close to $z^4$. With $p = qd$,
$$ E_z \approx \frac{2kp}{z^3} . $$ {#eq:efl-dipole-axis}
:::

::: lean der:efl-dipole-axis
Lean checks this derivation for $z \ne 0$, $z - d/2 \ne 0$ and $z + d/2 \ne 0$. It shows that the two fields give @eq:efl-dipole-axis-exact. It also shows that @eq:efl-dipole-axis-exact is $2kp/z^3$ times $(z^2/(z^2 - d^2/4))^2$, with $p = qd$, and that this factor tends to $1$ as $z$ tends to infinity. Lean also checks @der:efl-dipole-bisector for $y \ne 0$, with $r = \sqrt{y^2 + d^2/4}$. It shows the first step of @eq:efl-dipole-bisector-exact, $2(kq/r^2)((d/2)/r) = kp/r^3$. It also shows that $kp/r^3$ is $kp/y^3$ times $(y/r)^3$, and that this factor tends to $1$ as $y$ tends to infinity. The directions of the fields are assumptions in Lean.
:::

The [far field]{.idx key="dipole!far field of"} depends on $q$ and $d$ only through their product $p$. A dipole with twice the charge and half the distance has the same far field. This is why $p$, not $q$ or $d$, describes a dipole: in a molecule you cannot even say where the charges are, but you can measure $p$.

There is a second way to see the power $1/z^3$. The field of $+q$ on its own is $kq/z^2$ at the distance $z$. The dipole field is the difference between this function at two points a distance $d$ apart, $z - d/2$ and $z + d/2$. For a small $d$, a difference of a function at two close points is $d$ times its derivative:
$$ E_z \approx -d\,\frac{\mathrm{d}}{\mathrm{d}z}\left(\frac{kq}{z^2}\right) = \frac{2kqd}{z^3} . $$
Each derivative of $1/z^2$ adds one power of $1/z$. The net charge of the dipole is zero, so the $1/z^2$ term is gone, and the first term that is left is $1/z^3$.

## The field on the bisector

Now take P on the bisector, the line through the centre of the dipole at right angles to its axis, at the distance $y$ from the centre (@fig:efl-dipole-geometry, b).

::: derivation der:efl-dipole-bisector (The field on the bisector of a dipole)
Both charges are at the distance $r = \sqrt{y^2 + d^2/4}$ from P, so both fields have the size $kq/r^2$. The field of $+q$ points away from $+q$, and the field of $-q$ points toward $-q$. Their parts along the bisector are equal and opposite, and they cancel. Their parts along the axis both point down, against $\mathbf{p}$. Each of these parts is the size of the field times $(d/2)/r$, the cosine of the angle between the field and the axis. So the field has the size
$$ E = 2\,\frac{kq}{r^2}\,\frac{d/2}{r} = \frac{kqd}{r^3} = \frac{kp}{(y^2 + d^2/4)^{3/2}} , $$ {#eq:efl-dipole-bisector-exact}
and it points against $\mathbf{p}$. Far away, at $y \gg d$,
$$ \mathbf{E} \approx -\frac{k\mathbf{p}}{y^3} . $$ {#eq:efl-dipole-bisector}
:::

The far field on the bisector also falls as $1/r^3$, and at the same distance it is half as strong as on the axis. This answers the second part of the Predict question: at P in @fig:efl-predict, the field points parallel to the line from $+q$ to $-q$, toward the side of $-q$.

At any point far from the dipole, at the distance $r$ in the direction of the unit vector $\hat{\mathbf{r}}$, the field is
$$ \mathbf{E} = \frac{k}{r^3}\left[3(\mathbf{p}\cdot\hat{\mathbf{r}})\,\hat{\mathbf{r}} - \mathbf{p}\right] . $$ {#eq:efl-dipole-far}
On the axis, $\hat{\mathbf{r}}$ is along $\mathbf{p}$, and the bracket is $3\mathbf{p} - \mathbf{p} = 2\mathbf{p}$, as in @eq:efl-dipole-axis. On the bisector, $\mathbf{p}\cdot\hat{\mathbf{r}} = 0$, and the bracket is $-\mathbf{p}$, as in @eq:efl-dipole-bisector. We give @eq:efl-dipole-far here without proof. It follows from the potential of Chapter 4 with one derivative, and @exr:pot-dipole-field does this on the axis and on the bisector. @fig:efl-dipole-arrows shows its direction on a grid.

::: figure fig:efl-dipole-arrows {fig=e1-02-dipole-arrows width=0.8}
The direction of the field of a dipole with $\mathbf{p}$ up, as arrows of one length, with six field lines in grey. On the axis the field points along $\mathbf{p}$; on the bisector it points against $\mathbf{p}$.
:::

## How fast does the field fall?

@fig:efl-dipole-loglog plots the field on the axis against the distance on [log-log axes]{.idx key="log-log plot"}. A power law $E = Cz^n$ is a straight line of slope $n$ on such axes, because $\log E = \log C + n\log z$. The field of one charge has the slope $-2$. The dipole field bends onto a line of slope $-3$ when $z$ is a few times $d$.

::: figure fig:efl-dipole-loglog {fig=e1-02-dipole-loglog width=0.8 interactive=dipole-far-field}
The field on the axis of a dipole (solid curve) against $z/d$, on log-log axes, in units of $kq/d^2$. Far away it follows the far field $2kp/z^3$ (dashed, slope $-3$). The field $kq/z^2$ of one charge (grey, slope $-2$) falls more slowly.
:::

::: example ex:efl-dipole-error (How good is the far field at r = 5d?)
How large is the error of @eq:efl-dipole-axis at $z = 5d$?

Divide the exact field @eq:efl-dipole-axis-exact by the far field @eq:efl-dipole-axis:
$$ \frac{E_\text{exact}}{E_\text{far}} = \frac{z^4}{(z^2 - d^2/4)^2} = \left(1 - \frac{d^2}{4z^2}\right)^{-2} . $$
<!-- phb:allow U003 d is the distance between the charges, not a differential, and x is a small pure number -->
At $z = 5d$, $d^2/(4z^2) = 1/100$, and the ratio is $0.99^{-2} = 1.020$. The far field is 2.0 % too small. On the bisector the ratio is $(1 + d^2/4y^2)^{-3/2} = 1.01^{-3/2} = 0.985$ at $y = 5d$, so there the far field is 1.5 % too large. For small $x$, $(1 - x)^{-2} \approx 1 + 2x$: the error falls as $d^2/z^2$, by a factor of 4 each time the distance doubles (@fig:efl-dipole-error). The program `sims/E1/fieldlines` computes the same ratios from the exact fields: 1.0203 on the axis and 0.9852 on the bisector.
:::

::: figure fig:efl-dipole-error {fig=e1-02-dipole-error width=0.8}
The exact field of a dipole divided by the far field, on the axis and on the bisector, against the distance in units of $d$. At $r = 5d$ the ratios are 1.020 and 0.985.
:::

## Molecules as dipoles

In a water molecule the oxygen atom pulls the shared electrons toward itself. The oxygen end carries a small negative charge, marked $\delta^-$, and the hydrogen ends small positive charges $\delta^+$ (@fig:efl-water). The dipole moment of water, measured from the shift of the lines of its spectrum in an applied field, is $p = 1.855$ [debye]{.idx} [@clough1973]. One debye is $\qty{3.336e-30}{C m}$, so $p = \qty{6.19e-30}{C m}$. The moment points from the oxygen toward the middle of the two hydrogen atoms. If the molecule were the charges $+e$ and $-e$, they would be only $p/e = \qty{0.039}{nm}$ apart, less than half of the length of the O-H bond. The charges of a real molecule are spread out, and the model of two point charges gives only the far field.

::: figure fig:efl-water {fig=e1-02-water width=0.8}
The water molecule to scale: O-H bonds of 95.8 pm at an angle of $104.5^\circ$ [@hoy1979]. The oxygen end is negative and the hydrogen ends positive. The dipole moment $\mathbf{p}$ points from the oxygen toward the middle of the hydrogen atoms.
:::

::: example ex:efl-water-field (The field of a water molecule)
Find the field of a water molecule \qty{1.0}{nm} away along its axis, and compare it with the field of one electron charge at the same distance.

The distance is about 25 times $p/e$, so the far field @eq:efl-dipole-axis applies:
$$ E = \frac{2kp}{z^3} = \frac{2 \times 8.99 \times 10^9 \times 6.19 \times 10^{-30}}{(1.0 \times 10^{-9})^3}\ \mathrm{N/C} = \qty{1.1e8}{N/C} . $$
<!-- phb:allow N001 k is the Coulomb constant of the chapter, 8.99e9 N m^2/C^2, e is the elementary charge, and z = 1.0 nm is in the same sentence -->
One electron charge at \qty{1.0}{nm} gives $ke/z^2 = \qty{1.4e9}{N/C}$, thirteen times more. The neutral molecule still makes a strong field nearby: it is more than thirty times the field at which air breaks down. This field binds water molecules to each other and to ions, and it is one reason why salt dissolves in water.
:::

::: check chk:efl-dipole
1. Two charges of $\pm \qty{2.0}{nC}$ are \qty{3.0}{mm} apart. What is their dipole moment?
2. At \qty{10}{cm} from this dipole, on its axis, what is the field? And on the bisector?
3. You move from $r$ to $3r$ along the axis of a dipole, far from it. By what factor does the field fall?
4. A dipole lies along the $x$ axis with $\mathbf{p}$ along $+x$. Which way does its field point at a point far away on the $y$ axis?
:::
