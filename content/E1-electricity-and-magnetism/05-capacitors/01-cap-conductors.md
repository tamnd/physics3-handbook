---
title: Conductors in equilibrium
---

Touch a charged metal ball with a finger, and the whole ball loses its charge. A charged plastic ball loses it only at the place that you touch, because in a conductor some charges are free to move (Chapter 1). Put charge on a metal body, or bring a charge near it, and the free electrons move. They stop again in much less than a microsecond, and then nothing moves.

::: definition def:cap-equilibrium (Electrostatic equilibrium)
A conductor is in **electrostatic equilibrium** when no charge in it moves.
:::

## Four facts about a conductor in equilibrium

1. The field inside the material of the conductor is zero. A field there would push the free charges, and they would move. The charges move until their own field cancels the outside field at each point inside (@eq:gau-conductor-zero).
2. Any net charge sits on the surface. The field is zero on each closed surface inside the material, so by Gauss's law the charge inside each such surface is zero (@der:gau-conductor-charge).
3. The whole conductor has one potential. Between two points of it, the potential difference is the integral of the field along a path inside, and the field there is zero (Chapter 4).
4. Immediately outside the surface, the field is at right angles to the surface. A part of the field along the surface would move the surface charges. Gauss's law with a small box through the surface gives the size of the field (@der:gau-conductor-surface):
$$ \mathbf{E} = \frac{\sigma}{\varepsilon_0}\,\hat{\mathbf{n}} , $$ {#eq:cap-surface-field}
where $\sigma$ is the charge on each unit of area of the surface and $\hat{\mathbf{n}}$ points out of the conductor. @fig:cap-boundary shows the field at the surface.

::: figure fig:cap-boundary {fig=e1-05-boundary width=0.8}
A small part of the surface of a charged conductor. Inside the metal the field is zero. Immediately outside, the field points straight out of the surface, with the size $\sigma/\varepsilon_0$. A field along the surface, crossed out, cannot exist in equilibrium, because it would move the surface charges.
:::

These are the [boundary conditions]{.idx key="boundary conditions!of a conductor"} of a conductor. Note the reason for fact 1. It is not that no charges are there: the free charges of the metal are there, and their field cancels the field of the outside charges.

## Charge collects at sharp points

The charge on a conductor does not spread evenly over its surface. A model with two spheres shows where it goes.

::: derivation der:cap-two-spheres (Two spheres joined by a wire)
Two metal spheres of radii $R_1$ and $R_2$ are far apart, and a long thin wire joins them. The wire makes them one conductor, so they have the same potential $V$. Far apart, each sphere has the potential of a lone sphere, $kQ/R$ (Chapter 4). So $kQ_1/R_1 = kQ_2/R_2$, and the charges are in proportion to the radii. The charge on each unit of area is $\sigma_i = Q_i/(4\pi R_i^2)$, so
$$ \frac{\sigma_1}{\sigma_2} = \frac{R_2}{R_1} , \qquad E_i = \frac{\sigma_i}{\varepsilon_0} = \frac{V}{R_i} . $$ {#eq:cap-two-spheres}
:::

::: lean der:cap-two-spheres
Lean checks this derivation for $\varepsilon_0 \ne 0$, $R_1 \ne 0$, $R_2 \ne 0$ and $V \ne 0$. From $V = kQ_1/R_1 = kQ_2/R_2$ with $k = 1/(4\pi\varepsilon_0)$, it shows that the charges per area $\sigma_i = Q_i/(4\pi R_i^2)$ have the ratio $R_2/R_1$, and that $\sigma_i/\varepsilon_0 = V/R_i$. This is @eq:cap-two-spheres.
:::

The small sphere carries less charge, but its charge is denser, and the field at its surface is stronger (@fig:cap-two-spheres). A sharp point on a conductor acts like a small sphere. @fig:cap-sharp-point shows a computed example: the field lines leave the surface at right angles, and they crowd together at the narrow end. @sec:pot-laplace computes such a point and finds the field at its tip 3.6 times the field at its round back (@fig:pot-sharp-point).

::: figure fig:cap-two-spheres {fig=e1-05-two-spheres width=0.8}
Two spheres of radii $R_1 = R$ and $R_2 = 3R$, far apart and joined by a thin wire. They have the same potential. The large sphere has three times the charge, but the small sphere has three times the surface density and three times the field at its surface, as the arrows show.
:::

::: figure fig:cap-sharp-point {fig=e1-05-sharp-point width=0.8}
The field outside a long charged conductor with a round end and a narrow end, computed from the condition that the whole surface has one potential. The field lines, in ink, leave at right angles to the surface, and each line carries the same part of the charge. So the lines start closer together where the surface density is larger: they crowd at the narrow end, where the field is strongest. The dashed grey curves are equipotentials.
:::

::: example ex:cap-sphere-max (The largest potential of a sphere in air)
Air breaks down when the field reaches about \qty{3e6}{V/m} (Chapter 2). What is the largest potential of a metal sphere in air, for a radius of \qty{10}{cm} and of \qty{1}{mm}?

By @eq:cap-two-spheres the field at the surface is $E = V/R$. The air breaks down when $E$ reaches \qty{3e6}{V/m}, so the largest potential is $V = ER$. For $R = \qty{0.10}{m}$, $V = \qty{3e5}{V}$. For $R = \qty{1e-3}{m}$, $V = \qty{3e3}{V}$. For so small a radius the real onset field is about two and a half times higher (@sec:pot-laplace). So the point sends charge into the air at some kilovolts, while the large sphere holds hundreds of kilovolts. This is why the terminal of a high-voltage machine is a large, smooth sphere.
:::

## The lightning rod

Under a thundercloud, the base of the cloud is usually negative, and the ground below becomes positive by induction. A [metal rod on a roof]{.idx key="lightning rod"}, joined to the ground by a thick wire, is part of the ground conductor. Its tip is a sharp point, so the field near the tip is many times the field over flat ground (@fig:cap-lightning-rod). The air at the tip breaks down first, and a discharge that rises from the tip often meets the stroke that comes down from the cloud. The rod does not stop the lightning. It gives the current a path to the ground through the wire, outside the walls of the building.

::: figure fig:cap-lightning-rod {fig=e1-05-lightning-rod width=0.8}
The computed field near a grounded rod under a negative cloud, in a plane through the rod. Far from the rod the field is uniform and points up, from the positive ground to the cloud. The field lines, in ink, bend toward the rod and crowd at its tip. The dashed grey equipotentials are close together above the tip, where the field is strongest.
:::

## One answer only

Suppose that you know all the charges outside the conductors, and the potential or the charge of each conductor. Then only one field satisfies the conditions of this section. In words: if two fields satisfied them, their difference would be the field of conductors that each have zero potential or zero net charge, with no other charges anywhere, and that field is zero. Chapter 4 states this for the equation of the potential, and math3:N9 gives a proof. This helps in practice: if you can guess a field that satisfies all the conditions, then it is the answer. We use this idea in the next section.

::: check chk:cap-conductors
1. A metal sphere of radius \qty{5.0}{cm} carries \qty{10}{nC}. Find the surface density $\sigma$ and the field immediately outside.
2. Why must the field immediately outside a conductor in equilibrium be at right angles to the surface?
3. Two spheres of radii \qty{2.0}{cm} and \qty{6.0}{cm}, far apart, are joined by a wire. Find the ratio of the fields at their surfaces.
4. A metal cube carries a charge. Is the surface density largest at the middle of a face, on an edge or at a corner?
:::
