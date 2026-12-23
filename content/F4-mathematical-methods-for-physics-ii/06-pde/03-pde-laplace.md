---
title: Steady states and potentials
---

What is left of heat flow and waves once nothing changes any more? A wall between a warm room and a cold street stops changing after a day of steady weather. A drumhead stretched on a bent rim stops ringing and settles into a still shape. Both end states obey one equation, and the electric potential of empty space obeys it too.

## When nothing changes

What is left of the equation once the profile stops changing? In space the diffusion equation reads $\partial u/\partial t = D\,\nabla^2 u$, as in @sec:pde-diffusion. In a steady state $\partial u/\partial t = 0$, and $D$ is not zero, so
$$ \nabla^2 u = \frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} + \frac{\partial^2 u}{\partial z^2} = 0 , $$ {#eq:pde-laplace}
Laplace's equation. The wave equation $\partial^2 u/\partial t^2 = c^2\,\nabla^2 u$ of @sec:pde-wave gives the same equation for a membrane at rest. E1, Chapter 4 met it for the electric potential in a region with no charge. A function that obeys it is harmonic, as in Chapter 1.

What does @eq:pde-laplace say? The rate of change of $u$ follows the sum of the three curvatures, so in a steady state they cancel. Where the profile bends down along $x$, it bends up along $y$ or $z$. In one dimension only one curvature is left, so $\mathrm{d}^2 u/\mathrm{d}x^2 = 0$ and the profile is a straight line. The heat flux $q = -k\,\mathrm{d}T/\mathrm{d}x$ is then the same at every depth, and the heat that enters one face leaves by the other.

::: example ex:pde-wall (Heat through a brick wall)
A brick wall is \qty{0.20}{m} thick, with $k = \qty{0.72}{W/(m.K)}$. After a day of steady weather its inner face is at \qty{20}{°C} and its outer face at \qty{5}{°C}. Find the temperature in the middle of the wall, and the heat lost through \qty{10}{m^2} of it.

*Estimate.* The drop is \qty{15}{K} over \qty{0.2}{m}, near \qty{100}{K/m}. With $k$ near \qty{1}{W/(m.K)}, the flux is near \qty{100}{W/m^2}, so \qty{10}{m^2} loses several hundred watts.

*Solution.* With no source, @eq:pde-laplace in one dimension makes $T$ a straight line between the faces:
$$ T(x) = \qty{20}{°C} - \qty{75}{K/m}\,x , \qquad 0 \le x \le \qty{0.20}{m} . $$
At $x = \qty{0.10}{m}$ it gives \qty{12.5}{°C}. The flux is $q = -k\,\mathrm{d}T/\mathrm{d}x = \qty{0.72}{W/(m.K)} \times \qty{75}{K/m} = \qty{54}{W/m^2}$ at every depth, and \qty{10}{m^2} loses \qty{540}{W}.

*Check.* The unit of $\unit{W/(m.K)} \times \unit{K/m}$ is \unit{W/m^2}. The middle value is the mean of the two faces, as a straight line requires. Brick has $\rho = \qty{1920}{kg/m^3}$ and $c_p = \qty{835}{J/(kg.K)}$, so $D = \qty{4.49e-7}{m^2/s}$. The settling time $L^2/D = (\qty{0.20}{m})^2/\qty{4.49e-7}{m^2/s} = \qty{8.9e4}{s}$ is about a day, which is why the problem asks for a day of steady weather.
:::

@fig:pde-wall draws the line and the flux. A thicker wall or a lower $k$ makes the line less steep and the loss smaller.

::: figure fig:pde-wall {fig=f4-06-wall width=0.8}
The steady temperature in the brick wall of @ex:pde-wall (accent), from \qty{20}{°C} at the inner face to \qty{5}{°C} at the outer face. It is a straight line, at \qty{12.5}{°C} in the middle (dot). The flux $q = \qty{54}{W/m^2}$ (arrow) is the same at every depth.
:::

## Sources: Poisson's equation

What changes when heat is made inside the body? A wire that carries a current, setting concrete and rock with radioactive atoms all release heat. Let $p$ be the heat released in each cubic metre in each second, in \unit{W/m^3}. The energy count of @sec:pde-diffusion gains $p$ on its right side, $\rho c_p\,\partial T/\partial t = k\,\nabla^2 T + p$. In a steady state $k\,\nabla^2 T = -p$. The electric potential of E1, Chapter 4 obeys $\nabla^2 V = -\rho/\varepsilon_0$ in a region with the charge density $\rho$. Both have the form
$$ \nabla^2 u = -f , $$ {#eq:pde-poisson}
Poisson's equation, with the source $f = p/k$ or $f = \rho/\varepsilon_0$. Where $f = 0$ it is Laplace's equation again.

A source bends the profile. In one dimension $u'' = -f$, so a positive source makes $u'' < 0$ everywhere, the shape of a hilltop. A slab that makes heat at a constant rate, with both faces held cold, has a parabola for its profile. Its peak sits in the middle, and @exr:pde-heated-slab finds how high it is.

## Heat in a plate

Can a steady state in two dimensions be found without the methods of later chapters? Most cannot, but one can be written down at once. A large thin plate fills the half plane $y \ge 0$, and its faces are insulated, so heat flows only in the plane. Its edge $y = 0$ is held at \qty{20}{°C}, except a heater strip $|x| < a$ at \qty{60}{°C}, with $a = \qty{1}{cm}$. Seen from a point $(x, y)$ of the plate, the heater fills the angle $\varphi$ between the lines to its two ends. The steady temperature is
$$ T = \qty{20}{°C} + \qty{40}{K}\,\frac{\varphi}{\pi} . $$ {#eq:pde-plate}

Test the edge first. A point on the heater sees its two ends in opposite directions, so $\varphi = \pi$ and $T = \qty{60}{°C}$. A point on the edge outside the heater sees both ends in the same direction, so $\varphi = 0$ and $T = \qty{20}{°C}$. Now test the equation. With $z = x + iy$, the angle is $\varphi = \arg(z - a) - \arg(z + a)$, the imaginary part of $\ln\bigl((z - a)/(z + a)\bigr)$. That function is analytic in the plate, and Chapter 1 showed that its imaginary part is harmonic. So @eq:pde-plate obeys @eq:pde-laplace and meets the edge, and @sec:pde-conditions shows that no other temperature does.

The isotherms are the curves of constant $\varphi$. The points that see a segment under a fixed angle lie on an arc of a circle through its ends. So every isotherm is an arc through $x = \pm a$ (@fig:pde-plate). The \qty{40}{°C} isotherm has $\varphi = \pi/2$, and by the theorem of Thales it is the semicircle of radius $a$. On the centre line $\varphi = 2\arctan(a/y)$, so $T$ is \qty{40}{°C} at $y = a$ and \qty{31.8}{°C} at $y = 2a$. Far away $\varphi$ falls as $2ay/r^2$, and the plate cools to \qty{20}{°C}. Heat flows along the curves that cross the isotherms at right angles, out of the heater and back into the cold edge.

::: figure fig:pde-plate {fig=f4-06-plate width=1}
The steady temperature of a plate with a heater strip of half-width $a = \qty{1}{cm}$ at \qty{60}{°C} in an edge at \qty{20}{°C} (@eq:pde-plate). (a) Grey bands, darker where hotter, between the isotherms 25, 30, 40 and \qty{50}{°C}. Every isotherm is an arc through the ends of the heater, and the \qty{40}{°C} one is the semicircle of radius $a$. The heat flows along the accent curves, which cross the isotherms at right angles. (b) The temperature on the centre line against the height, \qty{40}{°C} at $y = a$ (dot), falling towards \qty{20}{°C} (dashed).
:::

## The mean-value rule

What does a harmonic function do on average? Pick a point of the plate and draw a circle of radius $r$ round it. If $u$ is harmonic on the whole disc, its mean on the circle equals its value at the centre:
$$ u(x_0, y_0) = \frac{1}{2\pi}\int_0^{2\pi} u(x_0 + r\cos\theta,\ y_0 + r\sin\theta)\,\mathrm{d}\theta . $$ {#eq:pde-mean-value}
In @fig:pde-mean-value the centre is at $(\qty{1.5}{cm}, \qty{1.5}{cm})$, where $T = \qty{29.02}{°C}$. On the circle of radius \qty{1}{cm} round it, $T$ runs from \qty{24.31}{°C} to \qty{38.00}{°C}, and its mean is \qty{29.02}{°C}.

::: figure fig:pde-mean-value {fig=f4-06-mean-value width=1}
The mean-value rule in the plate of @fig:pde-plate. (a) A circle of radius $r = \qty{1}{cm}$ (accent) round the point $(\qty{1.5}{cm}, \qty{1.5}{cm})$, where $T = \qty{29.02}{°C}$. (b) The temperature on the circle against the angle $\theta$ from the $x$ direction (accent). It peaks at \qty{38.00}{°C} on the side towards the heater and falls to \qty{24.31}{°C}, and its mean (dashed) is \qty{29.02}{°C}, the value at the centre.
:::

Why does the rule hold? Let $M(r)$ be the mean on the circle of radius $r$. Differentiate under the integral:
$$ M'(r) = \frac{1}{2\pi}\int_0^{2\pi} \frac{\partial u}{\partial r}\,\mathrm{d}\theta = \frac{1}{2\pi r}\oint \nabla u \cdot \mathbf{n}\,\mathrm{d}s = \frac{1}{2\pi r}\iint \nabla^2 u\,\mathrm{d}A = 0 . $$
The middle step writes $\mathrm{d}s = r\,\mathrm{d}\theta$, and the next one is the divergence theorem of F3, Chapter 8. So $M$ does not depend on $r$. As $r \to 0$ the circle shrinks onto its centre, and $M$ tends to $u(x_0, y_0)$. In space the same steps give the mean over a sphere.

The rule has a strong consequence. A harmonic $u$ has no maximum or minimum inside its region, unless it is constant. If a point inside were the hottest, every small circle round it would have a mean below its value. So the hottest and the coldest points of a steady plate lie on its edge. E1, Chapter 4 drew the same conclusion for the potential. It led to Earnshaw's theorem: no charge rests in a stable balance where there is no other charge. A source breaks the rule, as @exr:pde-hot-spot shows.

::: check chk:pde-laplace
1. A rod with no source has its ends held at \qty{30}{°C} at $x = 0$ and \qty{70}{°C} at $x = \qty{0.40}{m}$. What is the steady temperature at $x = \qty{0.10}{m}$?
2. Which of $x^2 - y^2$, $x^2 + y^2$ and $xy$ obey Laplace's equation?
3. The edge of a steady plate stays between \qty{10}{°C} and \qty{40}{°C}. Can a point inside be at \qty{45}{°C}?
4. In the plate of @eq:pde-plate, what is the temperature at the point $(a, a)$, above the right end of the heater?
:::
