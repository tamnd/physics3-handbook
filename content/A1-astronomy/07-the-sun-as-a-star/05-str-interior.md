---
title: Inside the Sun
---

No light reaches us from the centre of the Sun, yet @sec:str-fusion used a central temperature of fifteen million kelvin. That number comes from the weight of the Sun, because the gas at each depth must hold up all the gas above it. This one condition gives the pressure and the temperature of the core to within a factor of a few. Two messengers then test the result: the light, which takes a long and crooked road out, and the neutrinos, which leave at once.

## Gas that holds itself up

The Sun is not falling in on itself, and it is not blowing apart. Each part of it is at rest under the forces on it. Take a small block of gas at the radius $r$, with area $A$ and thickness $\mathrm{d}r$, @fig:str-shell. The gas below pushes it out with the force $P(r)\,A$, and the gas above pushes it in with $P(r + \mathrm{d}r)\,A$. Gravity pulls it in as well. By the shell theorem, @eq:shell-theorem, only the mass $m$ inside the radius $r$ pulls on it, as if that mass sat at the centre. The block has the mass $\rho A\,\mathrm{d}r$, and the three forces cancel when
$$ \frac{\mathrm{d}P}{\mathrm{d}r} = -\frac{G m \rho}{r^2} . $$ {#eq:str-hydrostatic}
This is hydrostatic equilibrium, the balance that holds up the air of the Earth and the water of the sea. Volume A2 builds whole stars from it. Here it says that the pressure must grow all the way down, because each layer carries the weight of every layer above.

::: figure fig:str-shell {fig=a1-07-shell width=0.6}
The forces on a small block of gas inside a star. The pressure from below pushes it out and the pressure from above pushes it in. The mass $m(r)$ inside the shaded sphere pulls it toward the centre. In equilibrium the push from below is the sum of the other two. Not to scale.
:::

## The pressure and the temperature of the core

@eq:str-hydrostatic holds at every radius, but we know only the mass and the radius of the Sun. Even so, a rough version of it gives the pressure at the centre.

::: example ex:str-central-pressure (The pressure at the centre of the Sun)
Estimate the pressure at the centre of the Sun from @eq:str-hydrostatic.

The pressure falls from $P_\mathrm{c}$ at the centre to almost zero at the surface, so on average $\mathrm{d}P/\mathrm{d}r$ is about $-P_\mathrm{c}/R_\odot$. For the rest take round values: $m \approx M_\odot$, $r \approx R_\odot$ and $\rho \approx M_\odot/R_\odot^3$. Then
$$ P_\mathrm{c} \approx \frac{G M_\odot^2}{R_\odot^4} = \frac{\const{G} \times (\qty{1.988e30}{kg})^2}{(\qty{6.957e8}{m})^4} = \qty{1.1e15}{Pa} , $$
ten billion times the pressure of the air.
:::

A careful model gives $\qty{2.31e16}{Pa}$ [@vinyoles2017], twenty times more. The estimate is low because the Sun is far denser at the centre than on average, as the next part shows. Still, it gets the scale right from three numbers.

The temperature follows from the gas law. The core is a gas of bare nuclei and free electrons, so $P = \rho\, k_\mathrm{B} T / \bar m$, where $\bar m$ is the mean mass of a particle. In the Sun's mix of hydrogen and helium, with the electrons counted, $\bar m$ is about $0.6\, m_\mathrm{u}$. Put in the estimates for $P_\mathrm{c}$ and $\rho$:
$$ T_\mathrm{c} \approx \frac{G M_\odot \bar m}{k_\mathrm{B} R_\odot} = \frac{\const{G} \times \qty{1.988e30}{kg} \times 0.6 \times \const{m_u}}{\const{k_B} \times \qty{6.957e8}{m}} = \qty{1.4e7}{K} . $$
The model gives $\qty{1.56e7}{K}$ [@vinyoles2017], which is closer than an estimate deserves. Both the pressure and the density of the estimate are about 20 times too low, so in their ratio the two errors cancel.

## A model of the Sun

A model of the Sun adds to @eq:str-hydrostatic the laws of how energy is made in the core and carried outward. A computer solves them layer by layer and steps the model from the young Sun to today. The model must end with the mass, the radius, the luminosity and the age of the real Sun. @fig:str-model shows one such model, B16-GS98 [@vinyoles2017].

::: figure fig:str-model {fig=a1-07-model width=1}
A model of the Sun, B16-GS98 [@vinyoles2017]. Each curve is shown as a fraction of its largest value: the temperature, the density, the mass inside the radius $r$ and the luminosity through the sphere of radius $r$. At the centre $T_\mathrm{c} = \qty{1.56e7}{K}$ and $\rho_\mathrm{c} = \qty{1.51e5}{kg/m^3}$. Outside $0.712\,R_\odot$ the gas is mixed by convection.
:::

At the centre the density is $\qty{1.51e5}{kg/m^3}$, thirteen times that of lead, but the gas is so hot that it stays a gas. The power is made in a small core: 99 percent of it comes from inside $0.26\,R_\odot$, which holds about half the mass. There 4.6 billion years of fusion have turned about half of the hydrogen into helium. Hydrogen makes 0.35 of the mass at the centre, against 0.74 at the surface.

Beyond $0.712\,R_\odot$ the gas boils like water in a pot. Rising and sinking gas carries the energy the last part of the way, and it keeps the outer layers mixed. The Sun rings with sound waves, which travel through its interior. Their frequencies, measured at the surface, put the base of this convection zone at $0.713\,R_\odot$, in close agreement with the model [@vinyoles2017].

## The slow walk of light

How long does the energy made in the core take to get out? It leaves as light, but not in a straight line. The gas of the interior is dense and fully ionized. A photon travels only a short way before an electron or an ion scatters or absorbs it. Each time it sets off in a random direction, and its path is a random walk, @fig:str-random-walk.

::: figure fig:str-random-walk {fig=a1-07-random-walk width=0.6 interactive=str-random-walk}
A random walk of $N = 400$ steps of one length $\ell$, each in a random direction. The path ends near the dashed circle of radius $\sqrt{N}\,\ell = 20\,\ell$, far short of the 400 steps laid end to end.
:::

After $N$ steps of length $\ell$ in random directions the walk has not gone $N\ell$ from the start. Its typical distance is only
$$ d = \sqrt{N}\,\ell , $$ {#eq:str-random-walk}
because the steps cancel each other in part. To get out from the centre the photon needs $d = R_\odot$, so $N = (R_\odot/\ell)^2$ steps. Its whole path is $N\ell = R_\odot^2/\ell$, and at the speed of light it takes $t = R_\odot^2/(\ell c)$.

The step depends on the depth, from well under a millimetre near the centre to much more near the top. With $\ell = \qty{1}{mm}$ as a trial, $t = (\qty{6.957e8}{m})^2 / (\qty{1e-3}{m} \times \const{c}) = \qty{1.6e12}{s}$, or 50 000 years. A careful sum over the layers of a model gives about 170 000 years [@mitalas1992]. The energy that leaves the surface today was made before the first farms on the Earth. Only the last part of the trip, from the surface to us, takes 8.3 minutes.

## Neutrinos from the core

Each helium nucleus made by fusion gives two neutrinos, @sec:str-fusion. A neutrino hardly interacts with matter, so it leaves the Sun about two seconds after it is made, at nearly the speed of light. These **solar neutrinos** give a picture of the core as it is now.

::: example ex:str-neutrinos (Neutrinos through a fingernail)
How many neutrinos from the Sun pass through a fingernail of $\qty{1}{cm^2}$ each second? Each helium nucleus leaves on average $\qty{26.2}{MeV} = \qty{4.20e-12}{J}$ in the Sun as heat and light, and the two neutrinos carry off the rest.

The Sun makes $\qty{3.828e26}{W} / \qty{4.20e-12}{J} = \qty{9.1e37}{s^-1}$ helium nuclei each second, and twice as many neutrinos. At $\qty{1}{au}$ they spread over a sphere, so the number through each square metre each second is
$$ \Phi = \frac{2 L_\odot}{4\pi d^2 E} = \frac{2 \times \qty{3.828e26}{W}}{4\pi \times (\qty{1.496e11}{m})^2 \times \qty{4.20e-12}{J}} = \qty{6.5e14}{m^-2 s^-1} . $$
That is $\qty{6.5e10}{cm^-2 s^-1}$, some 65 billion through a fingernail each second, day and night, and at night they come up through the Earth.
:::

The model gives the same total flux, $\qty{6.5e10}{cm^-2 s^-1}$, and also the energy of each kind of neutrino, @fig:str-nu-spectrum. Most come from the first step of the proton-proton chain and have less than $\qty{0.42}{MeV}$. The rare branch through boron-8 makes fewer than one in ten thousand, but they reach $\qty{15}{MeV}$ and are the easiest to detect.

::: figure fig:str-nu-spectrum {fig=a1-07-nu-spectrum width=1}
The predicted spectrum of the neutrinos of the Sun at the Earth, for each reaction that makes them [@bahcall1997; @winter2006; @vinyoles2017]. The lines of beryllium-7 and pep have a single energy each and are drawn as bars of their flux in $\mathrm{cm^{-2}\,s^{-1}}$. The arrows above give the energies that each kind of detector can see.
:::

## The missing neutrinos

Catching a neutrino needs a huge target. In the 1960s Raymond Davis filled a tank with about 600 tonnes of cleaning fluid, rich in chlorine. It stood 1500 metres underground, in the Homestake gold mine in South Dakota. Now and then a neutrino turns an atom of chlorine-37 into argon-37. Every two months or so Davis swept out the argon and counted its few atoms one by one. Chlorine sees only neutrinos above $\qty{0.814}{MeV}$, mostly those of boron-8 and beryllium-7. Over more than twenty years from 1970, Homestake measured a third of the predicted rate [@cleveland1998].

For thirty years this was the solar neutrino problem. Was the model of the Sun wrong, or did something happen to the neutrinos on the way? Later detectors confirmed the shortfall, @fig:str-nu-experiments. Gallium sees even the neutrinos of the first step, and it counted a little over half of the predicted rate [@altmann2005; @abdurashitov2009]. Kamiokande and Super-Kamiokande are tanks of pure water in Japan. They saw the neutrinos of boron-8 come from the direction of the Sun, and found about half or less [@fukuda1996; @hosaka2006].

::: figure fig:str-nu-experiments {fig=a1-07-nu-experiments width=1}
Measured neutrinos as a fraction of the prediction of the model B16-GS98 [@vinyoles2017], with the errors of each measurement. The grey bands show the error of the prediction. The detectors of electron neutrinos see between a third and a little over half. SNO finds the full flux with the reaction that sees all three kinds of neutrino.
:::

The answer came in 2002 from SNO, a tank of 1000 tonnes of heavy water in a mine in Canada. Neutrinos come in three kinds, and the Sun makes only electron neutrinos. One reaction of SNO sees only electron neutrinos, and it found a third of the predicted boron-8 neutrinos. Another sees all three kinds equally, and it found the full flux, 0.93 of the prediction and within its errors [@ahmad2002]. So the Sun makes as many neutrinos as the model says, and two thirds of them change kind on their way to us. A neutrino can change kind only if it has mass, so this was also a discovery about particles. Davis and Masatoshi Koshiba of Kamiokande were given half of the Nobel Prize of 2002. Takaaki Kajita of Super-Kamiokande and Arthur McDonald of SNO shared that of 2015.

::: check chk:str-interior
1. Why must the pressure in a star grow from the surface down to the centre?
2. A star has the mass of the Sun and half its radius. By what factor is the estimate of its central pressure larger?
3. If the step of a photon were half as long, how would the time to leave the Sun change?
4. Why does a detector of chlorine see no neutrinos from the first step of the proton-proton chain?
5. Which two measurements of SNO solved the solar neutrino problem, and what did each show?
:::
