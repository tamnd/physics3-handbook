---
title: The element of an integral
---

Balance a baseball bat on one finger. The point of balance is nearer the thick end than the middle, because each centimetre there holds more mass than a centimetre of the handle. To find that point, or the mass of the bat, you must add up a mass that is spread along the bat with no gaps. A single point of it has no mass, so you add short pieces. A **continuous distribution** is a quantity, such as a mass or a charge, that is spread over a line, a surface or a volume. It is described by its density at each point. Along a line, the density is the mass per unit length,
$$ \lambda(x) = \frac{\mathrm{d}m}{\mathrm{d}x} , $$
in kg/m. A short piece of the rod at the position $x$, of the length $\mathrm{d}x$, has the mass
$$ \mathrm{d}m = \lambda(x)\,\mathrm{d}x . $$ {#eq:itg-mass-element}
This is the **mass element**: the mass of a piece so small that the density is the same all through it. The total mass is the sum of the elements, which @sec:itg-sums turned into an integral:
$$ M = \int \mathrm{d}m = \int_0^L \lambda(x)\,\mathrm{d}x . $$ {#eq:itg-mass}

::: figure fig:itg-rod {fig=f3-03-rod width=1}
(a) A rod of length $L$ that gets denser from left to right, and its element: a piece of length $\mathrm{d}x$ at the position $x$, of mass $\mathrm{d}m = \lambda(x)\,\mathrm{d}x$. (b) The density $\lambda(x)$ of @ex:itg-rod. The shaded area under the line is the mass $M$, and the mark on the axis is the centre of mass.
:::

## The element in words first

The hard part of an integral in physics is most often to write it down. The computation comes after. Set up every integral of this kind in five steps, in words before symbols.

1. Draw the body, and choose an axis and an origin.
2. Cut the body into pieces so small that the density is the same all through one piece. Name the position of a piece, $x$, and its size, $\mathrm{d}x$.
3. Write the quantity of one piece: its mass, its charge, its pull or its share of the total. This is the element of the integral.
4. Say where the pieces start and where they stop. These are the limits.
5. Add the pieces with an integral. Check the units and a simple case, such as a uniform density.

The element is the part that holds the physics, and @fig:itg-rod a shows it for a rod. The limits say which pieces belong to the body. A mistake in either one can give a wrong number with the right units. That is why step 5 asks for a second check, a case where you know the answer.

::: example ex:itg-rod (A rod that gets denser)
A rod of length $L = \qty{2.00}{m}$ has the density $\lambda(x) = 0.50 + 0.75x$, in kg/m with $x$ in metres from the light end. Find its mass and its centre of mass.

*Estimate.* The density grows from \qty{0.50}{kg/m} to \qty{2.00}{kg/m}, with the mean \qty{1.25}{kg/m}, so the mass is about $(\qty{1.25}{kg/m})(\qty{2.00}{m}) = \qty{2.5}{kg}$. The right half is heavier, so the centre of mass is right of the middle, beyond \qty{1.00}{m}.

*Element and limits.* The piece at $x$ of the length $\mathrm{d}x$ has the mass $\mathrm{d}m = (0.50 + 0.75x)\,\mathrm{d}x$. The pieces run from $x = 0$ to $x = L$.

*Mass.* By @eq:itg-mass and @eq:itg-ftc,
$$ M = \int_0^{2.00} (0.50 + 0.75x)\,\mathrm{d}x = \Bigl[ 0.50x + 0.375x^2 \Bigr]_0^{2.00} = 1.00 + 1.50 = \qty{2.50}{kg} . $$
*Centre of mass.* By @eq:itg-cm below, each piece counts with the weight $x\,\mathrm{d}m$:
$$ \int_0^{2.00} x(0.50 + 0.75x)\,\mathrm{d}x = \Bigl[ 0.25x^2 + 0.25x^3 \Bigr]_0^{2.00} = 1.00 + 2.00 = \qty{3.00}{kg\,m} , $$
and $x_\text{cm} = \qty{3.00}{kg\,m}/\qty{2.50}{kg} = \qty{1.20}{m}$ from the light end.

*Check.* The mass agrees with the estimate, because the density is linear and its mean is the mean of its two ends. With $0.75 \to 0$, the rod becomes uniform and the same steps give $x_\text{cm} = L/2$. The units are kg/m times m for the mass, and m times kg for the moment.
:::

## The centre of mass

For a few separate masses, the centre of mass is the mean of the positions, each one weighted by its mass: $x_\text{cm} = \sum m_i x_i / \sum m_i$. A continuous distribution replaces the sums with integrals of the element:
$$ x_\text{cm} = \frac{1}{M} \int x\,\mathrm{d}m = \frac{\int_0^L x\,\lambda(x)\,\mathrm{d}x}{\int_0^L \lambda(x)\,\mathrm{d}x} . $$ {#eq:itg-cm}
The rod of @ex:itg-rod has its centre of mass at \qty{1.20}{m}, a fifth of a metre past the middle. Hang it from a string there, and it stays level.

A body in three dimensions can often be cut into slices. A solid cone of uniform density $\rho$, of height $h$ and base radius $R$, has its apex at $x = 0$ and its axis along $x$ (@fig:itg-cone). Cut it across the axis into thin discs. The disc at $x$ has the radius $r = Rx/h$ and the thickness $\mathrm{d}x$, so its mass is
$$ \mathrm{d}m = \rho\,\pi r^2\,\mathrm{d}x = \rho\,\pi \frac{R^2}{h^2}\,x^2\,\mathrm{d}x . $$
The discs run from $x = 0$ to $x = h$. Then $M = \rho\pi (R^2/h^2)(h^3/3) = \tfrac13 \rho \pi R^2 h$, the volume of a cone times its density, and $\int x\,\mathrm{d}m = \rho\pi (R^2/h^2)(h^4/4)$. The quotient is
$$ x_\text{cm} = \frac{\rho\pi R^2 h^2/4}{\rho\pi R^2 h/3} = \frac34 h . $$ {#eq:itg-cone-cm}
Both $\int x\,\mathrm{d}m$ in $\mathrm{kg\,m}$ and $M$ in kg carry the density, which cancels, and the quotient is a length. The centre of mass is three quarters of the way from apex to base, because the wide discs near the base hold most of the mass. It does not depend on $R$: a tall thin cone and a short wide one both have it at $\tfrac34 h$. The element was a disc, not a point, and this made a body in three dimensions into an integral in one. Chapter 4 cuts bodies with less symmetry into small boxes, and the integral then has three variables.

::: figure fig:itg-cone {fig=f3-03-cone width=0.8}
A solid cone with its apex at the origin, cut into thin discs across its axis. The disc at $x$ has the radius $r = Rx/h$ and the thickness $\mathrm{d}x$. The dot marks the centre of mass, at $\tfrac34 h$ from the apex.
:::

## Charge on a line

Charge spreads over a body in the same way. A charged wire has the charge per unit length $\lambda(x)$, in C/m. The letter $\lambda$ serves for both densities, and its unit tells which one it is. The element is the charge $\mathrm{d}q = \lambda(x)\,\mathrm{d}x$ of a short piece, and the total is $Q = \int \mathrm{d}q$. With $\lambda$ in C/m and $x$ in metres, $Q$ is in coulombs. The field of the wire is a sum too: each element acts as a point charge, and @sec:itg-improper adds their fields for a long wire.

::: example ex:itg-rod-charge (A charge that thins out)
A thin plastic rod lies along the $x$ axis from $a = \qty{0.10}{m}$ to $b = \qty{0.50}{m}$. Its charge density falls as $1/x$: $\lambda(x) = \lambda_0 a/x$, with $\lambda_0 = \qty{2.0}{nC/m}$ at the near end. Find the charge on the rod.

*Estimate.* The density falls from \qty{2.0}{nC/m} at the near end to $\lambda_0 a/b = \qty{0.40}{nC/m}$ at the far end. The charge lies between $(\qty{0.40}{nC/m})(\qty{0.40}{m}) = \qty{0.16}{nC}$ and $(\qty{2.0}{nC/m})(\qty{0.40}{m}) = \qty{0.80}{nC}$.

*Element and limits.* The piece at $x$ has $\mathrm{d}q = \lambda_0 a\,\mathrm{d}x/x$, and the pieces run from $a$ to $b$.

*Integral.* The derivative of $\ln x$ is $1/x$ (Chapter 2), so
$$ Q = \lambda_0 a \int_a^b \frac{\mathrm{d}x}{x} = \lambda_0 a \Bigl[ \ln x \Bigr]_a^b = \lambda_0 a \ln\frac{b}{a} . $$ {#eq:itg-rod-charge}
With the numbers, $\lambda_0 a = \qty{0.20}{nC}$ and $\ln 5 = 1.6094$, so $Q = \qty{0.3219}{nC} = \qty{3.219e-10}{C}$.

*Check.* The charge lies between the two bounds of the estimate. The logarithm needs a number with no unit, and $b/a$ has none: the metres cancel. If the rod went on from $a$ without end, $\ln(b/a)$ would grow without limit, slowly. @sec:itg-improper asks when a total over an infinite range is finite.
:::

::: figure fig:itg-rod-charge {fig=f3-03-rod-charge width=0.8}
The charge density $\lambda(x) = \lambda_0 a/x$ of @ex:itg-rod-charge, from $a = \qty{0.10}{m}$ to $b = \qty{0.50}{m}$. The shaded area is the charge on the rod. Most of it sits on the first part of the rod.
:::

## Pieces of other shapes

The element does not have to be a short piece of a line. The pieces must only be small enough that the quantity is the same all through one piece, and they must cover the body once. A ball whose density depends on the distance $r$ from the centre cuts into thin shells. The shell between $r$ and $r + \mathrm{d}r$ has the volume $4\pi r^2\,\mathrm{d}r$ and the mass $\mathrm{d}m = 4\pi r^2 \rho(r)\,\mathrm{d}r$. A disc of radius $R$ cuts into thin rings, of area $2\pi r\,\mathrm{d}r$; @sec:itg-gaussian uses these rings. A time can be cut too: the charge that passes a point of a wire in the short time $\mathrm{d}t$ is $\mathrm{d}q = I(t)\,\mathrm{d}t$. In each case the element is a density times the size of a piece: a length, an area, a volume or a time.

A last example tells how hard it is to set a body turning. For the moment of inertia, multiply the mass of each piece by the square of its distance from the axis, and add: $I = \int r^2\,\mathrm{d}m$, in $\mathrm{kg\,m^2}$. For a uniform rod of mass $M$ and length $L$ that turns about its middle, the element is $\mathrm{d}m = (M/L)\,\mathrm{d}x$ at the distance $\lvert x \rvert$, and
$$ I = \int_{-L/2}^{L/2} x^2 \frac{M}{L}\,\mathrm{d}x = \frac{M}{L}\Bigl[ \frac{x^3}{3} \Bigr]_{-L/2}^{L/2} = \frac{1}{12} ML^2 . $$ {#eq:itg-rod-inertia}
M1 uses moments of inertia for turning bodies, and Chapter 4 finds the moments of inertia of a disc and of the Earth.

::: check chk:itg-elements
1. A uniform rod of mass $M$ and length $L$ turns about one end. Find its moment of inertia, and compare it with @eq:itg-rod-inertia.
2. A rod of length \qty{1.0}{m} has the density $\lambda = 2.0x$, in kg/m with $x$ in metres from one end. Find its mass and its centre of mass.
3. A uniform cone of height \qty{12}{cm} stands on its base. How high above the table is its centre of mass?
:::
