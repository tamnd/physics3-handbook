---
title: Circulation
---

The line integral round a closed loop is zero for a field with a potential. For a flow of water or for a magnetic field it is often not zero, and its value tells you how the field turns round the loop. Here we give this integral its name and compute it for three fields.

## The integral round a loop

Let $C$ be a closed loop, run once round in a chosen sense, and let $\mathbf{v}$ be a field. The line integral
$$ \Gamma = \oint_C \mathbf{v} \cdot \mathrm{d}\boldsymbol{\ell} $$ {#eq:lsi-circulation}
is the **circulation of a field** round the loop. For a flow of water, $\mathbf{v} \cdot \mathrm{d}\boldsymbol{\ell}$ is the speed of the flow along the loop times the length of the step, so $\Gamma$ is the mean speed along the loop times its length. Its unit for a flow is $\mathrm{m^2/s}$. A flow that goes round the loop gives a large circulation. A flow that goes across the loop, in on one side and out on the other, gives little or none. The sense matters: run the loop the other way and $\Gamma$ changes its sign. In a plane, take the loop anticlockwise unless we say otherwise.

Now the answer to the Predict of @fig:lsi-predict. Round the unit circle, the swirl $-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$ points along the circle at each point, with the length 1, so $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = \mathrm{d}\ell$ and the circulation is the length of the circle, $2\pi$. Clockwise it is $-2\pi$. The source $x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$ is at a right angle to the circle at each point, so its circulation is 0. The student is wrong: the work round a closed loop is zero only for a field with a potential. The source is the gradient of $\tfrac12(x^2 + y^2)$, and the swirl is not a gradient.

## A vortex and a source

Water in a bucket that turns as a solid body with the angular velocity $\omega$ has the velocity $\mathbf{v} = \omega(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$. On a circle of radius $R$ round the centre, the velocity points along the circle with the speed $\omega R$, and
$$ \Gamma = \omega R \times 2\pi R = 2\pi\omega R^2 . $$ {#eq:lsi-vortex}
The circulation is $2\omega$ times the area of the disc inside the circle. Water that flows out from a source at the centre, $\mathbf{v} = k(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, gives zero round each circle. @fig:lsi-vortex-source shows the two flows.

::: figure fig:lsi-vortex-source {fig=f3-07-vortex-source width=1}
Circulation round a circle of radius $R$. (a) Water that turns as a solid body: the velocity points along the circle at each point, with the speed $\omega R$, and the circulation is $2\pi\omega R^2$. (b) Water that flows out from a source: the velocity is at a right angle to the circle, and the circulation is 0.
:::

::: example ex:lsi-vortex (Stirred tea)
Tea in a cup of radius \qty{4.0}{cm} turns as a solid body with $\omega = \qty{3.0}{rad/s}$ after you stir it. Find the speed at the wall of the cup and the circulation round the wall.

*Estimate.* The tea makes about half a turn each second, so the wall, about \qty{0.25}{m} round, moves at about \qty{0.1}{m/s}. The circulation is near $\qty{0.1}{m/s} \times \qty{0.25}{m} = \qty{0.03}{m^2/s}$.

*Speed.* At the wall, $v = \omega R = (\qty{3.0}{rad/s})(\qty{0.040}{m}) = \qty{0.12}{m/s}$.

*Circulation.* By @eq:lsi-vortex,
$$ \Gamma = 2\pi\omega R^2 = 2\pi\,(\qty{3.0}{rad/s})(\qty{0.040}{m})^2 = \qty{0.0302}{m^2/s} . $$

*Check.* The speed times the length of the wall is $(\qty{0.12}{m/s})(2\pi \times \qty{0.040}{m}) = \qty{0.0302}{m^2/s}$, the same value.
:::

Divide the circulation of the solid turn by the area $\pi R^2$ inside the loop, and you get $2\omega$, the same for each circle. For a small loop this ratio measures how fast the flow turns at a point. A small paddle wheel put in the flow turns with the angular velocity $\omega$, half the ratio. Chapter 6 builds the curl of a field on this ratio.

## The field round a wire

A long straight wire with the current $I$ makes a magnetic field that goes round the wire in circles. At the distance $s$ from the wire its size is
$$ B = \frac{\mu_0 I}{2\pi s} , $$ {#eq:lsi-wire-b}
with $\mu_0 = \const{mu_0}$. The field is $\mu_0 I/(2\pi)$ times the field of @eq:lsi-wire-field. Round a circle of radius $s$, $\mathbf{B}$ points along the circle at each point, and the circulation is $B \times 2\pi s = \mu_0 I$. The radius drops out: the field falls as $1/s$, and the length of the circle grows as $s$. By @ex:lsi-wire-test the same holds for every loop that goes once round the wire, whatever its shape, and a loop that does not go round the wire gives zero:
$$ \oint_C \mathbf{B} \cdot \mathrm{d}\boldsymbol{\ell} = \mu_0 I . $$ {#eq:lsi-ampere}
This is the law of Ampère for a straight wire, and @fig:lsi-wire-circulation shows it. E1 shows that it holds for any steady current, with $I$ the current through the loop.

::: figure fig:lsi-wire-circulation {fig=f3-07-wire-circulation width=1}
The magnetic field round a long straight wire with the current \qty{10}{A}, out of the page. (a) The field on circles of radius 2, 4 and \qty{6}{cm}, with arrows of a length that grows with $B$, and a loop of another shape round the wire (dashed). (b) $B$ against the distance $s$, falling as $1/s$, and the circulation $2\pi s B$ round a circle, which is the same at each $s$: $\mu_0 I = \qty{1.257e-5}{T m}$.
:::

::: example ex:lsi-wire-field (A wire and a compass)
A long wire carries \qty{10}{A}. Find the field \qty{5.0}{cm} from the wire, the circulation round a circle of that radius, and compare the field with the field of the Earth, about \qty{5e-5}{T}.

*Estimate.* $\mu_0 I$ is about $\qty{1.3e-5}{T m}$, and the circle is about \qty{0.3}{m} long, so $B$ is about $\qty{4e-5}{T}$.

*Field.* By @eq:lsi-wire-b,
$$ B = \frac{\mu_0 I}{2\pi s} = \frac{\mu_0\,(\qty{10}{A})}{2\pi\,(\qty{0.050}{m})} = \qty{4.00e-5}{T} . $$

*Circulation.* $\Gamma = B \times 2\pi s = (\qty{4.00e-5}{T})(2\pi)(\qty{0.050}{m}) = \qty{1.257e-5}{T m}$, which is $\mu_0 I$, as @eq:lsi-ampere says.

*Check.* The field is close to the field of the Earth, so a compass \qty{5}{cm} from the wire turns by a large angle when the current flows. Ørsted saw this in 1820.
:::

::: check chk:lsi-circulation
1. Water turns as a solid body with $\omega = \qty{0.50}{rad/s}$. Find the circulation round a circle of radius \qty{2.0}{m} about the centre.
2. A long wire carries \qty{4.0}{A}. Find $\oint \mathbf{B} \cdot \mathrm{d}\boldsymbol{\ell}$ round a square of side \qty{10}{cm} with the wire through its centre, and round a square beside the wire.
3. A flow is uniform, $\mathbf{v} = v_0\,\hat{\mathbf{x}}$. Find its circulation round any loop.
:::
