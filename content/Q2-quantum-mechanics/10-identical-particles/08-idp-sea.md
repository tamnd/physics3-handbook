---
title: A sea of electrons
---

A piece of copper is a box too. Each atom gives one electron, and these electrons run freely through the whole piece. There are $8.5 \times 10^{28}$ of them in a cubic metre, and no two may be in the same state. How high does the box fill up?

## The top level

The mean field of all the ions and all the other electrons is nearly flat inside the metal. So take a cube of the edge $L$ with nothing in it but $N$ electrons. The levels are those of @eq:agm-cube. For a large piece they lie so close together that you can count them like points in a volume.

::: derivation der:idp-sea (Filling a cube)
*The states.* Each function of the place has three whole numbers $n_1$, $n_2$, $n_3$ from 1 upwards. Its energy is $E = \varepsilon_0(n_1^2 + n_2^2 + n_3^2)$ with $\varepsilon_0 = h^2/8m_\mathrm{e}L^2$. Draw each function as a point with these three coordinates. Then there is one point for each unit of volume.

*The filled ones.* All points with an energy below $E_\mathrm{F}$ lie in a sphere of the radius $R$, with $R^2 = E_\mathrm{F}/\varepsilon_0$. Only positive numbers count, and this is one eighth of the sphere.

*The number.* Each function takes two electrons. So
$$ N = 2 \times \frac18 \times \frac{4\pi}{3}R^3 = \frac{\pi}{3}\left(\frac{E_\mathrm{F}}{\varepsilon_0}\right)^{3/2} . $$

*The energy.* Solve for $E_\mathrm{F}$ and write $n_\mathrm{e} = N/L^3$ for the number of electrons per volume.
:::

The edge of the cube drops out, and the result is
$$ E_\mathrm{F} = \frac{\hbar^2}{2m_\mathrm{e}}\left(3\pi^2n_\mathrm{e}\right)^{2/3} . $$ {#eq:idp-sea}
The top of the sea is called the Fermi energy. It does not depend on the size of the piece, only on how densely the electrons are packed. It holds for a wire and for a coin.

::: figure fig:idp-sea {fig=q2-10-sea width=1}
(a) A box of metal, filled with electrons up to the energy $E_\mathrm{F}$. Each line stands for a great many levels. (b) How the energies are shared. The shaded region contains all electrons of copper at the temperature zero. The dashed line is for $\qty{1300}{K}$, close to the point where copper melts. Only the edge gets a little softer.
:::

::: example ex:idp-copper-sea (The electrons in copper)
Copper has the density $\qty{8960}{kg/m^3}$, and one atom has the mass $\qty{1.055e-25}{kg}$. Each atom gives one electron. Find $E_\mathrm{F}$, the speed at the top, and the temperature at which a gas of ordinary particles would have energies of this size.

*How many.* $n_\mathrm{e} = 8960/(1.055 \times 10^{-25})\,\mathrm{m^{-3}} = \qty{8.49e28}{m^{-3}}$.

*The top.* $3\pi^2n_\mathrm{e} = \qty{2.51e30}{m^{-3}}$, and its power $\frac23$ is $\qty{1.85e20}{m^{-2}}$. Times $\hbar^2/2m_\mathrm{e} = \qty{6.10e-39}{J.m^2}$ this is $\qty{1.13e-18}{J} = \qty{7.0}{eV}$.

*The speed.* $v = \sqrt{2E_\mathrm{F}/m_\mathrm{e}} = \qty{1.6e6}{m/s}$, half a percent of the speed of light.

*The temperature.* $E_\mathrm{F}/k_\mathrm{B} = \qty{82000}{K}$.

*Read it.* A cold piece of copper is full of electrons that race about. They cannot slow down, because all slower states are taken. Compared with $\qty{82000}{K}$ a room is almost at the absolute zero. The heat of the room, about $\qty{0.03}{eV}$, reaches only the electrons in the uppermost thin layer. All others find no free state near them. This is why the electrons of a metal take up almost no heat, a riddle of the time around 1900.
:::

## A pressure without heat

Press the copper together. The levels go up, and all electrons go up with them. This costs energy, so the electrons press against the walls. The mean energy of an electron is $\frac35E_\mathrm{F}$, and the pressure is
$$ p = \frac25\,n_\mathrm{e}\,E_\mathrm{F} . $$ {#eq:idp-pressure}
You derive both in @exr:idp-sea-pressure. For copper $p = \qty{3.8e10}{Pa}$, nearly 400 000 times the pressure of the air. You do not notice it, because the attraction of the ions holds against it. But it is a large part of the reason why a coin does not give way when you press it.

There are places where this pressure has a harder job. When a star like the Sun has burnt its fuel, no heat holds it up any longer. It shrinks until its electrons are packed so densely that they resist. Ralph Fowler saw in 1926 that this saves the star [@fowler1926]. The result is a white dwarf, a cold sea of electrons as large as a planet.

::: figure fig:idp-dwarf {fig=q2-10-dwarf width=1}
(a) Sirius B, a white dwarf, beside the Earth, drawn to scale. The star has the mass of the Sun. (b) The radius of a white dwarf against its mass. The line follows from @eq:idp-sea with slow electrons, and the point is Sirius B as measured [@bond2017].
:::

How large is it? The energy of the electrons goes like $M^{5/3}/R^2$, and that of gravity like $-M^2/R$. As with the atom of hydrogen (@eq:hyd-size), the sum has a lowest point. In @exr:idp-dwarf you find
$$ R \propto M^{-1/3} . $$
A heavier white dwarf is *smaller*. For the companion of Sirius, with 1.02 masses of the Sun, the calculation gives $\qty{7200}{km}$. The measured radius is $\qty{5600}{km}$, a little less than that of the Earth. The difference has a reason. At such a density the fastest electrons come close to the speed of light, and then they resist less than our formula says. Above 1.4 masses of the Sun they can no longer hold the star at all, as Subrahmanyan Chandrasekhar found [@chandrasekhar1931; @chandrasekhar1935]. Volume A1 follows this story, and volume A2 tells what comes after it.

One minus sign has brought us from two electrons to the table of the elements and to the end of a star. T2 fills the sea at every temperature, and C1 brings in the ions of the metal.

::: check chk:idp-sea
1. Two pieces of copper are joined to one of double the size. What happens to $N$, to $n_\mathrm{e}$ and to $E_\mathrm{F}$?
2. Sodium metal has $\qty{2.5e28}{m^{-3}}$ free electrons. Find $E_\mathrm{F}$ from the value of copper.
3. Would a star made of cold bosons be held up in the same way?
:::
