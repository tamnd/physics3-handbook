---
title: What physics knew in 1900
---

By 1900 a physicist could compute where an unseen planet is, how fast a molecule of air moves, and how fast light travels. Three large theories made this possible, and each of them had passed hard tests. @fig:cri-timeline puts their main steps on a time line. Together they are **classical physics**: Newton's mechanics, Maxwell's electromagnetism, and thermodynamics with the kinetic theory of gases, as they stood in 1900. The word "classical" came later, when quantum physics needed a name for what came before it.

::: figure fig:cri-timeline {fig=q1-01-timeline width=1 alt="A time line from 1840 to 1905 with three rows. The row for mechanics has the discovery of Neptune in 1846. The row for electromagnetism has Weber and Kohlrausch measuring the ratio of the units in 1856, Maxwell's equations in 1865 and Hertz's radio waves in 1888. The row for heat has Maxwell's distribution of speeds in 1860, Boltzmann's work in 1877, and Kelvin's lecture on the two clouds in 1900."}
Some steps of classical physics. Each row is one of the three theories. By 1900 each theory had made predictions that experiments then confirmed.
:::

## Mechanics

Newton's laws and his law of gravitation predict the motion of the planets. By the 1840s the planet Uranus had drifted from its computed path by about two minutes of arc [@grosser1962]. That is a small angle, but it was larger than the errors of the measurements. Urbain Le Verrier and John Couch Adams assumed that an unknown planet beyond Uranus pulled it, and they computed where that planet had to be. On 23 September 1846 Johann Galle pointed his telescope to the place that Le Verrier gave. He found Neptune there, less than one degree from the predicted position [@grosser1962]. @fig:cri-neptune shows the idea.

::: figure fig:cri-neptune {fig=q1-01-neptune width=0.8 alt="The Sun at the centre with two circular orbits, not to scale. Uranus is on the inner orbit and Neptune on the outer orbit. An arrow from Uranus towards Neptune marks the pull of Neptune. A dashed arc beside the orbit of Uranus marks the path computed without Neptune, and the solid orbit is the observed one."}
The discovery of Neptune, not to scale. The pull of an unseen planet moved Uranus off the path computed from the known planets. From the size and the direction of the drift, Le Verrier computed where the new planet was.
:::

A theory that finds a planet from the errors of another planet is a strong theory. Mechanics assumes that a body has at each time a definite position and a definite velocity, and that these change smoothly. It also assumes that the energy of a body can take any value: a pendulum can swing with any amplitude, so with any energy. These two assumptions look too obvious to state. This volume shows that both fail for electrons in atoms.

## Electromagnetism

In 1865 James Clerk Maxwell wrote the laws of electricity and magnetism as one set of equations [@maxwell1865]. The equations have waves as solutions, and the speed of the waves is $1/\sqrt{\mu_0\varepsilon_0}$. This number comes from measurements with charges and currents, not with light. Weber and Kohlrausch had measured it in 1856, and E1 gets $\qty{3.108(44)e8}{m/s}$ from their data (@sec:mxw-weber-kohlrausch). The speed of light measured by Fizeau in 1849 and by Foucault in 1862 was near the same value. So Maxwell concluded that light is an electromagnetic wave. In 1888 Heinrich Hertz made such waves with a spark and an antenna. He measured their wavelength and showed that they reflect, refract and polarize like light [@hertz1888].

Electromagnetism assumes that the fields are continuous and that the energy of a wave is spread over the whole wave. It also assumes that this energy can take any value: a wave can be as weak as you like. And it predicts that every accelerated charge sends out waves (@sec:emw-spectrum). For the electron in an atom, this prediction gives a result that is far from the truth (@sec:cri-atoms).

## Heat and the kinetic theory

Thermodynamics states two laws: energy is conserved, and the entropy of an isolated system does not decrease. The laws hold for steam engines, chemical reactions and refrigerators, and they make no assumption about what matter is made of.

The kinetic theory goes further. It assumes that a gas is a large number of molecules that move fast and collide. Then it uses mechanics and statistics to get the properties of the gas. It derives the ideal gas law $pV = N k_\mathrm{B} T$, where $N$ is the number of molecules and $k_\mathrm{B} = \const[full]{k_B}$ is the Boltzmann constant. It shows that the mean kinetic energy of the motion of a molecule from place to place is

$$
\left\langle \tfrac{1}{2} m v^2 \right\rangle = \tfrac{3}{2} k_\mathrm{B} T,
$$ {#eq:cri-mean-ke}

where $T$ is the absolute temperature. Maxwell found in 1860 how the speeds of the molecules are spread around their mean [@maxwell1860]. @fig:cri-speeds shows his distribution for nitrogen at room temperature.

::: example ex:cri-nitrogen-speed (How fast does a molecule of air move?)
Find the root-mean-square speed of a molecule of nitrogen at $\qty{300}{K}$. The molar mass of $\mathrm{N_2}$ is $\qty{28.0134}{g/mol}$.

From @eq:cri-mean-ke, $v_\mathrm{rms} = \sqrt{\langle v^2\rangle} = \sqrt{3k_\mathrm{B}T/m}$. For one mole, $N_A m = M$ and $N_A k_\mathrm{B} = R$, so

$$
v_\mathrm{rms} = \sqrt{\frac{3RT}{M}} = \sqrt{\frac{3 \times \const{R} \times \qty{300}{K}}{\qty{0.0280134}{kg/mol}}} = \qty{517}{m/s}.
$$

That is faster than the speed of sound in air, about $\qty{347}{m/s}$ at $\qty{300}{K}$. Sound is carried by the molecules, so it cannot be faster than they move.
:::

::: figure fig:cri-speeds {fig=q1-01-speeds width=0.8 alt="A curve of the fraction of molecules per unit speed against the speed from 0 to 1500 m/s, for nitrogen at 300 K. The curve rises from zero, peaks at 422 m/s, and falls with a long tail to the right. Vertical marks show the most probable speed 422 m/s, the mean speed 476 m/s and the root-mean-square speed 517 m/s."}
Maxwell's distribution of the speeds of nitrogen molecules at $\qty{300}{K}$. Few molecules are slow and few are fast. The most probable speed, the mean speed and the root-mean-square speed differ by about 20 percent.
:::

The kinetic theory explained the gas laws, the viscosity of gases and the diffusion of one gas into another. Maxwell derived from it that the viscosity of a gas does not depend on its pressure [@maxwell1860], and experiments confirmed it. Like mechanics, the theory assumes that each molecule has a definite position and velocity, and that its energy can take any value. The next section, @sec:cri-equipartition, follows this assumption to its most general result, and to its failures.

## The two clouds

On 27 April 1900 Lord Kelvin gave a lecture at the Royal Institution in London [@kelvin1901]. Its title was "Nineteenth-century clouds over the dynamical theory of heat and light". The theory, he said, holds that heat and light are both modes of motion. But two clouds now hid its clearness. @fig:cri-clouds shows the two clouds and where they led.

The first cloud was the ether, the medium that was thought to carry light. The Earth moves through it at $\qty{30}{km/s}$ around the Sun. But the experiment of Michelson and Morley in 1887 found no effect of that motion on the speed of light. The second cloud was the theorem of equipartition of energy of Maxwell and Boltzmann, which predicted heat capacities that the measurements did not show. Kelvin hoped that both clouds would go away inside the old theory. They did not. The first cloud led to the theory of relativity in 1905. Chapter 2 uses its results for energy and momentum, and volume R1 derives them. The second cloud led to quantum physics, and it is the subject of this volume.

::: figure fig:cri-clouds {fig=q1-01-clouds width=1 alt="Three boxes in a row at the top for mechanics, electromagnetism and heat. Below them two clouds. The first cloud, the ether and the experiment of Michelson and Morley, has an arrow to a box for relativity, 1905. The second cloud, equipartition, has an arrow to a box for quantum physics, 1900 to 1927. Beside the second cloud four smaller boxes name the other failures of this chapter: heat radiation, the stability of atoms, line spectra, and light that frees electrons."}
Kelvin's two clouds of 1900 and where they led. The second cloud is larger than Kelvin saw: the same assumption, that energy can take any value, fails for heat radiation, for atoms and for light that frees electrons.
:::

::: check chk:cri-classical-physics
1. Name one assumption that mechanics, electromagnetism and the kinetic theory share.
2. By what factor does the root-mean-square speed of a gas molecule change when the absolute temperature doubles?
3. What were Kelvin's two clouds, and what did each lead to?
:::
