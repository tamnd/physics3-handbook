---
title: Scattering seen from the lab
---

Every angle and energy of this half of the chapter belongs to the relative motion, the motion of the body of reduced mass. A counter in the lab sees something else: the target starts at rest, and both bodies move after the collision. This section turns the angles and the energy of the relative motion into those of the lab, and shows why Geiger and Marsden used gold and not hydrogen.

## Two frames

A beam particle of mass $m_1$ and speed $v$ hits a target of mass $m_2$ at rest. In the lab its kinetic energy is $K = \tfrac12 m_1v^2$. The relative velocity far away is $v$ too, since the target is at rest, so the energy of the relative motion is

$$ E = \tfrac12\mu v^2 = \frac{m_2}{m_1 + m_2}\,K . $$ {#eq:orb-cm-energy}

The rest of $K$ is the kinetic energy of the centre of mass, which no force between the two can change. In the frame of the centre of mass the beam particle moves at $(m_2/M)\,v$ before and after the collision, and its direction turns by $\Theta$. The centre of mass moves at $(m_1/M)\,v$ along the beam. Adding the two velocities gives the angle $\theta_1$ of the beam particle in the lab, as M1 found (@eq:lab-scattering-angle):

$$ \tan\theta_1 = \frac{\sin\Theta}{\cos\Theta + m_1/m_2} . $$ {#eq:orb-lab-angle}

The target leaves at $\theta_2 = (180^\circ - \Theta)/2$ to the beam, on the other side. It takes away the share

$$ \frac{K_2}{K} = \frac{4m_1m_2}{(m_1 + m_2)^2}\sin^2\frac{\Theta}{2} $$ {#eq:orb-recoil}

of the energy, so the beam particle leaves with less than it came in with (@exr:orb-recoil).

::: figure fig:orb-lab-angles {fig=m3-05-lab-angles width=0.65}
The angle $\theta_1$ of the beam particle in the lab against the angle $\Theta$ of the relative motion, from @eq:orb-lab-angle. For an alpha on gold, $m_1/m_2 = 0.020$, the two differ by at most $1.2^\circ$. For equal masses $\theta_1 = \Theta/2$. For an alpha on hydrogen, $m_1/m_2 = 3.97$, $\theta_1$ never passes $14.6^\circ$.
:::

## Gold

For an alpha particle on gold, $m_1/m_2 = 4.0026/196.97 = 0.0203$. Then @eq:orb-cm-energy gives $E = 0.980\,K$, and the alpha turned through $\Theta = 150^\circ$ in the frame of the centre of mass leaves at $\theta_1 = 149.4^\circ$ in the lab. At $90^\circ$ the lab angle is $88.8^\circ$. The gold nucleus recoils with at most $4m_1m_2/M^2 = 7.8$ percent of the energy, for an alpha sent straight back. So for a heavy target the lab and the frame of the centre of mass differ by a few percent. The two-percent change of $d$ in @ex:orb-closest is of this size. Better still, the changes cancel at the first power of $m_1/m_2$. In the lab the count follows @eq:orb-rutherford at the lab angle, with the $d = k/K$ of a fixed nucleus, to 0.1 percent for gold (@exr:orb-lab-cross-section).

## Why not hydrogen

Hydrogen would seem the simplest target: one proton and one electron. For an alpha on a proton, $m_1/m_2 = 4.0026/1.0078 = 3.97$. Now the centre of mass moves faster than the alpha moves in its frame. However the alpha turns in that frame, it is carried forward. By M1 (@eq:max-scattering-angle), its lab angle never passes

$$ \sin\theta_\mathrm{max} = \frac{m_2}{m_1} = 0.252 , \qquad \theta_\mathrm{max} = 14.6^\circ . $$

An alpha cannot come back from hydrogen, whatever the force between them. A flash at $150^\circ$ from a foil of hydrogen would be impossible, so the counts of large angles say nothing about the force on hydrogen. The proton takes up to $4m_1m_2/M^2 = 64$ percent of the energy and flies off forward. Gold has the opposite virtues. Its mass keeps the lab close to the frame of the centre of mass, and its charge makes $d$, and with it the cross section, large. At the same energy the Rutherford cross section of gold is $79^2 = 6241$ times that of a fixed charge $e$.

::: check chk:orb-lab-frame
1. An alpha of \qty{7.7}{MeV} hits gold. How much of the energy is in the relative motion, and how much stays with the centre of mass?
2. Use @eq:orb-lab-angle to show that $\theta_1 = \Theta/2$ for equal masses.
3. A proton hits a deuteron at rest. What is the largest angle through which the proton can be turned in the lab? And a deuteron that hits a proton?
:::
