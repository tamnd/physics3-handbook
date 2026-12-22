---
title: Fields at edges and in gaps
---

The surface of a conductor in electrostatics is an equipotential, as the wall of a flow is a streamline. So the maps of @sec:anf-conformal also solve fields near conductors. This section finds how the field grows near an edge, the field of a charged strip, and the capacitance of a coaxial cable.

## Corners and edges

Let a conductor at the potential $0$ fill the plane outside a corner of the angle $\alpha$, so that the field is in the region $0 < \theta < \alpha$ and the two walls are $\theta = 0$ and $\theta = \alpha$. With $n = \pi/\alpha$ the map $z^n$ opens the region into a half-plane, and as in @eq:anf-corner the complex potential near the corner is
$$ \Phi(z) = -iCz^{n} , \qquad \phi = C s^{n}\sin n\theta , \qquad |\mathbf{E}| = nC s^{n - 1} , $$ {#eq:anf-wedge}
with a real constant $C$ that the charges far away fix. The potential is zero on both walls, as it must be, and the size of the field follows from @eq:anf-field. In an inside corner, $\alpha = 90^\circ$ and $n = 2$, the field falls to zero as $s$. On a flat surface, $n = 1$, it is uniform. At the outside corner of a box, $\alpha = 270^\circ$ and $n = \tfrac{2}{3}$, it grows as $s^{-1/3}$. At the edge of a thin plate the field goes all the way round, $\alpha = 360^\circ$ and $n = \tfrac{1}{2}$, and the field grows as $s^{-1/2}$, the field at an edge of @sec:anf-maps. The surface charge is $\sigma = \varepsilon_0 |\mathbf{E}|$, so the charge crowds at an edge as $s^{-1/2}$ too. The sharper the edge, the larger the field, which is why a sharp edge or a point is where a spark starts.

## A charged strip

A long thin metal strip of width $2c$ carries the charge $\lambda$ per unit length. Its cross section is the segment $[-c, c]$, the image of the circle $|z| = a$ under @eq:anf-joukowski with $c = 2a$. The field outside a charged cylinder of radius $a$ is that of a line charge, $-(\lambda/2\pi\varepsilon_0)\ln(z/a)$, and the cylinder is an equipotential. Carry it to the strip with the inverse of the Joukowski map, $(z + \sqrt{z^2 - c^2})/2$, where the root is the branch that is close to $z$ far away, with its cut on the strip. Then
$$ \Phi(z) = -\frac{\lambda}{2\pi\varepsilon_0}\ln\frac{z + \sqrt{z^2 - c^2}}{c} , \qquad |\mathbf{E}| = |\Phi'(z)| = \frac{\lambda}{2\pi\varepsilon_0\,|\sqrt{z^2 - c^2}|} . $$ {#eq:anf-strip}
Far away $\sqrt{z^2 - c^2} \approx z$, and the field is that of a line charge. Close to the edge, at $z = c + d$ with a small $d$, $|z^2 - c^2| \approx 2cd$ and the field grows as $d^{-1/2}$, as @eq:anf-wedge says for an edge. The equipotentials are the images of the circles round the cylinder, ellipses with their foci at the edges $\pm c$, and the field lines are hyperbolas with the same foci (@fig:anf-strip).

::: figure fig:anf-strip {fig=f4-01-strip width=1}
A charged strip of width $2c$, @eq:anf-strip. (a) The equipotentials (dashed) are ellipses with their foci at the edges, and the field lines (arrows) are hyperbolas with the same foci; they crowd at the edges. (b) The size of the field beyond the edge, at the distance $d$ along the line of the strip, against $d$ on logarithmic axes, for $c = \qty{1.0}{cm}$ and $\lambda = \qty{1.0}{nC/m}$: the exact field (accent), the edge law $\lambda/(2\pi\varepsilon_0\sqrt{2cd})$ (dashed), a line of slope $-\tfrac{1}{2}$, and the field $\lambda/(2\pi\varepsilon_0 (c + d))$ of a line charge at the centre (dotted). The exact field follows the edge law for $d \ll c$ and the line charge for $d \gg c$.
:::

::: example ex:anf-strip-edge (The field near the edge of a strip)
A strip of width \qty{2.0}{cm} carries $\lambda = \qty{1.0}{nC/m}$. Find the field \qty{1.0}{mm} beyond its edge, along the line of the strip, and \qty{1.0}{mm} above the middle of the strip, and compare them with the edge law and with a line charge.

*Estimate.* A line charge gives $\lambda/(2\pi\varepsilon_0 s) = \qty{17.98}{V}/s$, about \qty{1800}{V/m} at \qty{1}{cm}. Above the middle the strip is close to a line charge seen from \qty{1}{cm}, while at the edge the charge crowds, so the field there should be larger.

*Solution.* Call $K = \lambda/(2\pi\varepsilon_0) = \qty{17.975104}{V}$ and $c = \qty{0.010}{m}$. Beyond the edge, $z = c + d$ with $d = \qty{0.0010}{m}$, $z^2 - c^2 = 2cd + d^2 = \qty{2.1e-5}{m^2}$, and @eq:anf-strip gives $E = K/\sqrt{2.1 \times 10^{-5}}\,\unit{m^{-1}} = \qty{3922.49}{V/m}$. Above the middle, $z = id$, $z^2 - c^2 = -(c^2 + d^2)$, and $E = K/\sqrt{c^2 + d^2} = K/\qty{0.0100499}{m} = \qty{1788.59}{V/m}$. The edge law gives $K/\sqrt{2cd} = \qty{4019.36}{V/m}$, \qty{2.5}{\%} above the exact field, and a line charge at the centre gives $K/(c + d) = \qty{1634.10}{V/m}$ at the first point.

*Check.* At the same distance of \qty{1.0}{mm} from the metal, the field beyond the edge is 2.193 times the field above the middle, and 2.400 times what a line charge would give there. At $d = \qty{0.10}{mm}$ the exact field is \qty{12678.7}{V/m} and the edge law \qty{12710.3}{V/m}, only \qty{0.25}{\%} apart: the law of the edge holds better the closer one gets.
:::

## The coaxial cable

A coaxial cable has an inner conductor of radius $a$ and an outer one of inner radius $b$, with an insulator of relative permittivity $\varepsilon_\mathrm{r}$ between them. With the charge $\lambda$ per unit length on the inner conductor, the field between them is that of a line charge in the insulator, $\Phi = -(\lambda/2\pi\varepsilon_0\varepsilon_\mathrm{r})\ln z$. The potential difference is $V = (\lambda/2\pi\varepsilon_0\varepsilon_\mathrm{r})\ln(b/a)$, so the capacitance per unit length is
$$ C' = \frac{\lambda}{V} = \frac{2\pi\varepsilon_0\varepsilon_\mathrm{r}}{\ln(b/a)} . $$ {#eq:anf-coax}
The map $w = \ln z$ shows the same result in another way (@fig:anf-coax). It sends the ring $a < |z| < b$ onto the rectangle $\ln a < u < \ln b$, $-\pi < v \le \pi$, and the two conductors onto its two long sides: a parallel-plate capacitor with the gap $\ln(b/a)$ and the width $2\pi$, of capacitance $\varepsilon_0\varepsilon_\mathrm{r} \times 2\pi/\ln(b/a)$ per unit length. A conformal map $g$ keeps the capacitance. The potentials of the conductors do not change, the map divides the field by the stretch $|g'|$, and it multiplies each small area by $|g'|^2$, so the energy $\tfrac{1}{2}\varepsilon_0\varepsilon_\mathrm{r}|\mathbf{E}|^2$ times the area of each small piece does not change.

For a thin cable with $a = \qty{0.45}{mm}$, $b = \qty{1.47}{mm}$ and $\varepsilon_\mathrm{r} = 2.25$, $\ln(b/a) = 1.18377$ and @eq:anf-coax gives $C' = \qty{105.741}{pF/m}$. At $V = \qty{100}{V}$ each metre carries \qty{10.5741}{nC}. The field $\lambda/(2\pi\varepsilon_0\varepsilon_\mathrm{r}s) = V/(s\ln(b/a))$ is largest at the inner conductor, \qty{187.724}{kV/m}, and smallest at the outer one, \qty{57.4666}{kV/m}.

::: figure fig:anf-coax {fig=f4-01-coax width=0.8}
The coaxial cable and its image under $w = \ln z$, for $b = 3.27a$. (a) The cross section: the inner conductor of radius $a$ and the outer one of radius $b$ (shaded), with the equipotentials (dashed circles) and the field lines (rays) between them. (b) The image: the rectangle from $\ln a$ to $\ln b$ in $u$ and from $-\pi$ to $\pi$ in $v$, with the conductors as its two long sides, the equipotentials as straight lines between them and the field lines across.
:::

::: check chk:anf-edges
1. A conductor fills the region outside a corner of $180^\circ$. How does the field depend on $s$ near the corner?
2. By how much does the field at \qty{0.1}{mm} from the edge of a thin plate exceed the field at \qty{1}{mm}, by the edge law?
3. Find the capacitance per metre of a coaxial cable with $b/a = e$ and air between the conductors.
:::
