---
title: Summary
---

- Thomson's atom. In the Thomson model the positive charge fills a sphere the size of the atom, and the electrons sit inside it. For gold, $n = \qty{5.907e28}{m^{-3}}$ (@eq:rth-number-density) gives the radius $R = \qty{0.1593}{nm}$ (@eq:rth-atom-radius). Inside a uniform ball the field grows as $r$, and outside it falls as $1/r^2$ (@eq:rth-ball-field). An alpha particle with the impact parameter $b$ feels a constant force across its line. It turns by $\theta(b)$ of @eq:rth-thomson-deflection, at most $\theta_\mathrm{max} = Ze^2/(4\pi\varepsilon_0KR)$ (@eq:rth-thomson-max). For gold and $\qty{5.0}{MeV}$ this is $0.0082°$, about the largest turn by one electron (@ex:rth-thomson-largest). A foil of $\qty{0.4}{\micro m}$ is $N = 3t/(4R) = 1883$ atoms thick (@eq:rth-atoms-crossed). The small turns add as a random walk, $\theta_0^2 = \frac{2}{3}N\theta_\mathrm{max}^2$ (@eq:rth-thomson-width), and the share beyond $\theta$ is $\exp(-\theta^2/\theta_0^2)$ (@eq:rth-rayleigh). Even with the cone that Geiger measured, a most likely angle of $0.87°$, the share beyond $90°$ is $10^{-2324}$ (@eq:rth-thomson-90). Many small pushes cannot turn an alpha particle back (@sec:rth-thomson-atom).
- Geiger and Marsden's large angles. An observer at a microscope counted the flashes that alpha particles make on zinc sulphide; a count $N$ is uncertain by about $\sqrt{N}$. In 1909 plates of eight metals sent alpha particles back to the side of the source, gold 20 times as many as aluminium (@xp:rth-gm1909). About one particle in 8000 came back from platinum. Rutherford explained this in 1911 with one large push from a small, heavy, positive nucleus at the centre of the atom: the Rutherford model. An alpha particle of $\qty{7.7}{MeV}$ comes within $\qty{29.5}{fm}$ of a gold nucleus, where the force is 29 million times the largest force in Thomson's atom. The counts of the plates divided by $A^{3/2}$ are 244 on average, with the standard deviation 22 in units of $10^{-4}$ counts per minute (@fig:rth-gm1909-counts). Rutherford found a nuclear charge of about half the atomic weight in units of $e$ (@sec:rth-large-angles).
- Hyperbolic orbits. A charge $ze$ with the kinetic energy $K$ is pushed away by a fixed charge $Ze$ with the force of @eq:rth-coulomb. A head-on particle stops at the distance of closest approach $d = zZe^2/(4\pi\varepsilon_0K)$ (@eq:rth-closest): $\qty{29.55}{fm}$ for gold and $\qty{4.86}{fm}$ for aluminium at $\qty{7.7}{MeV}$ (@ex:rth-closest). The Binet equation with a negative constant (@eq:rth-binet) gives a hyperbola with the eccentricity $e^2 = 1 + (2b/d)^2$ (@der:rth-orbit, @eq:rth-eccentricity). The angle of turn is $\theta = \pi - 2\varphi_\infty$ (@eq:rth-angle-asymptote), and $b = (d/2)\cot(\theta/2)$ (@thm:rth-impact). The nearest distance is $r_\mathrm{min} = (d/2)(1 + 1/\sin(\theta/2))$ (@eq:rth-rmin), never less than $d$, so a particle that comes back does not hit the nucleus. For $90°$ in gold, $b = \qty{14.77}{fm}$ and $r_\mathrm{min} = \qty{35.67}{fm}$ (@ex:rth-b90). The recoil of the nucleus replaces $d$ by $d(1 + m/M)$ (@eq:rth-recoil-d). Then $\theta$ is an angle in the centre-of-mass frame; for gold the change is about 2 percent (@sec:rth-orbits).
- The cross section. A beam of $N_\mathrm{in}$ particles on a foil with $nt$ nuclei per unit area gives $N(>\theta)/N_\mathrm{in} = nt\,\sigma(>\theta)$ when $nt\sigma \ll 1$ (@eq:rth-count). The cross section $\sigma$ is the area that one target offers to the beam, often in barns, $\qty{1e-28}{m^2}$. For a turn beyond $\theta$, $\sigma = \pi(d/2)^2\cot^2(\theta/2)$ (@eq:rth-sigma-beyond). A gold foil of $\qty{0.4}{\micro m}$ turns one alpha particle of $\qty{7.7}{MeV}$ in 61 700 beyond $90°$ (@ex:rth-fraction-90). The ring between $b$ and $b + \mathrm{d}b$ feeds the solid angle $\mathrm{d}\Omega = 2\pi\sin\theta\,\mathrm{d}\theta$ (@eq:rth-solid-angle). Their ratio is the differential cross section of @eq:rth-dsdo-general, which gives the count of a small detector (@eq:rth-detector). For the Coulomb force it is the Rutherford formula $\mathrm{d}\sigma/\mathrm{d}\Omega = (d/4)^2/\sin^4(\theta/2)$ (@thm:rth-rutherford), $\qty{0.5457}{b}$ times $1/\sin^4(\theta/2)$ for gold at $\qty{7.7}{MeV}$. The counts at $30°$ and $120°$ are in the ratio 125.4, whatever the energy and the foil (@ex:rth-ratio). The total cross section of a point charge is infinite. Screening by the electrons stops the formula below $0.0106°$, and many turns blur it below about $0.5°$ (@sec:rth-cross-section).
- The 1913 data. Geiger and Marsden tested each factor of @eq:rth-rutherford with thin foils and a screen that turned around the foil (@xp:rth-gm1913). For gold the counts fall by a factor of 3988 from $15°$ to $150°$. The fit of $\ln N$ against $\ln(1/\sin(\theta/2))$ gives the power $p = 4.163 \pm 0.027$ for all eleven angles. From $45°$ it gives $4.039 \pm 0.053$ (@lab:rth-gm1913-angle). The count grows in proportion to the thickness of the foil, with the slope 158.3 counts per minute per centimetre of air. For foils of the same air equivalent it grows as $A^{1.386}$, against the predicted $A^{3/2}$. It grows as $(1/v^4)^{1.062}$, against the predicted power 1. One count with the number of particles in the beam gives $Z = 97.7$ for gold, or 85 with today's energy of $\qty{7.69}{MeV}$ (@ex:rth-gm-charge). In 1920 Chadwick found that the charge of the nucleus is the atomic number, to about 1 percent (@sec:rth-data).
- The size of the nucleus. The formula holds at $150°$ for gold at $\qty{7.7}{MeV}$, where $r_\mathrm{min} = \qty{30.07}{fm}$, so this distance is only an upper limit of the size. On lead at $60°$, alpha particles depart from the formula above $E_0 = \qty{27.5}{MeV}$, where $r_\mathrm{min} = \qty{12.88}{fm}$ (@fig:rth-departure). This distance holds both radii and the reach of the nuclear force. Electrons feel only the charge, and they give the root mean square radius $r_\mathrm{rms}$ of the charge. The uniform ball with the same $r_\mathrm{rms}$ has the nuclear radius $R = \sqrt{5/3}\,r_\mathrm{rms}$ (@eq:rth-equivalent-radius). The radii of 908 nuclei follow $R = r_0A^{1/3}$ (@eq:rth-radius-law), with $r_0 = \qty{1.2248}{fm}$ for the 834 nuclei with $A \ge 40$. For uranium 238 the law gives $R = \qty{7.59}{fm}$ (@ex:rth-uranium). Each nucleon takes the same volume in every nucleus (@sec:rth-size).
- Protons, neutrons and binding. In 1919 Aston found that the masses of atoms are close to whole numbers. Atoms with the same $Z$ and different masses are isotopes. The mass number $A$ is the whole number nearest to the mass of the atom in units of $m_\mathrm{u}$. In 1932 Chadwick found the neutron, a neutral particle of $\qty{1.008665}{u}$ (@eq:rth-chadwick). A nucleus holds $Z$ protons and $N$ neutrons, and $A = Z + N$ (@fig:rth-nuclide-chart). The mass defect $\Delta m$ of @eq:rth-mass-defect gives the binding energy $B = \Delta m\,c^2$. Helium 4 has $B = \qty{28.296}{MeV}$, or $\qty{7.074}{MeV}$ per nucleon (@ex:rth-helium-binding). $B/A$ is highest, $\qty{8.7946}{MeV}$, for nickel 62. It lies between 7.4 and $\qty{8.8}{MeV}$ for the nuclei found in nature above carbon 12 (@fig:rth-binding), so the force between nucleons has a short reach. Nuclear matter has the density $\qty{2.16e17}{kg/m^3}$ (@ex:rth-density). The nucleus holds 99.98 percent of the mass of the atom in $10^{-13}$ of its volume (@sec:rth-protons-neutrons).
- Lab: a hidden target. Marbles of radius $r$ that roll evenly across a board of width $W$ hit a hidden disc of radius $R$ with the share $f = 2(R + r)/W$ (@eq:rth-marble-hits). The hit share gives the width of the target, not its form. For a hard disc, $b = a\cos(\theta/2)$ with $a = R + r$ (@eq:rth-marble-disc), so half of the hits turn by more than $120°$. The edges by which the hits leave tell a disc from a square (@tbl:rth-marble-shares). The simulated sample record of 200 rolls gives $R = (4.95 \pm 0.74)\ \mathrm{cm}$ (@sec:rth-marble-lab).
- Misconceptions. The alpha particles that came back never touched the nucleus. An atom that is almost empty of mass still slows charged particles. A cross section is not the area of the nucleus. Rutherford's formula holds only under its six conditions. The nucleus holds no electrons. A nucleus weighs less than its parts (@sec:rth-misconceptions).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Z$ | charge number of the nucleus, or of Thomson's sphere | @sec:rth-thomson-atom |
| $n$ | number of atoms per unit volume | @sec:rth-thomson-atom |
| $\rho$ | density | @sec:rth-thomson-atom |
| $M$ | molar mass | @sec:rth-thomson-atom |
| $R$ | radius of Thomson's sphere, the radius of the atom | @sec:rth-thomson-atom |
| $E(r)$ | field of a uniform ball of charge at the distance $r$ | @sec:rth-thomson-atom |
| $Q$ | charge of a uniform ball | @sec:rth-thomson-atom |
| $m$ | mass of the alpha particle | @sec:rth-thomson-atom |
| $v$ | speed of the alpha particle | @sec:rth-thomson-atom |
| $K$ | kinetic energy of the alpha particle | @sec:rth-thomson-atom |
| $b$ | impact parameter | @sec:rth-thomson-atom |
| $F_\perp$ | force across the line of the particle | @sec:rth-thomson-atom |
| $\theta$ | angle through which the particle is turned | @sec:rth-thomson-atom |
| $\theta_\mathrm{max}$ | largest angle of turn by one Thomson atom | @sec:rth-thomson-atom |
| $t$ | thickness of the foil | @sec:rth-thomson-atom |
| $N$ | number of atoms crossed | @sec:rth-thomson-atom |
| $u$ | $b^2/R^2$, a share of the disc of the atom | @sec:rth-thomson-atom |
| $\theta_0$ | root mean square angle after many atoms | @sec:rth-thomson-atom |
| $P(>\theta)$ | share of particles turned through more than $\theta$ | @sec:rth-thomson-atom |
| $A$ | atomic weight | @sec:rth-large-angles |
| $z$ | charge number of the particle, 2 for an alpha particle | @sec:rth-orbits |
| $v_0$ | speed of the particle far from the nucleus | @sec:rth-orbits |
| $F$ | Coulomb force | @sec:rth-orbits |
| $L$ | angular momentum about the nucleus | @sec:rth-orbits |
| $d$ | distance of closest approach | @sec:rth-orbits |
| $\varphi$ | polar angle around the nucleus | @sec:rth-orbits |
| $u$ | $1/r$, the inverse distance | @sec:rth-orbits |
| $p$ | parameter of the hyperbola, $2b^2/d$ | @sec:rth-orbits |
| $e$ | eccentricity of the hyperbola | @sec:rth-orbits |
| $\varphi_\infty$ | polar angle of an asymptote | @sec:rth-orbits |
| $r_\mathrm{min}$ | nearest distance of the particle to the nucleus | @sec:rth-orbits |
| $M$ | mass of the nucleus | @sec:rth-orbits |
| $\mu$ | reduced mass | @sec:rth-orbits |
| $d_\mathrm{cm}$ | distance of closest approach in the centre-of-mass frame | @sec:rth-orbits |
| $\theta_\mathrm{lab}$ | angle of turn in the lab | @sec:rth-orbits |
| $N_\mathrm{in}$ | number of particles in the beam | @sec:rth-cross-section |
| $N(>\theta)$ | number of particles turned through more than $\theta$ | @sec:rth-cross-section |
| $\sigma$ | cross section | @sec:rth-cross-section |
| $\sigma(>\theta)$ | cross section for a turn through more than $\theta$ | @sec:rth-cross-section |
| $\mathrm{d}\Omega$ | element of solid angle | @sec:rth-cross-section |
| $\mathrm{d}\sigma/\mathrm{d}\Omega$ | differential cross section | @sec:rth-cross-section |
| $A$ | area of a counter | @sec:rth-cross-section |
| $r$ | distance of a counter from the foil | @sec:rth-cross-section |
| $\Delta\Omega$ | solid angle of a counter | @sec:rth-cross-section |
| $\Delta N$ | number of particles counted | @sec:rth-cross-section |
| $p$ | power in the angle law $N \propto 1/\sin^p(\theta/2)$ | @sec:rth-data |
| $s$ | scatter of points about a fitted line | @sec:rth-data |
| $E_0$ | energy above which the counts depart from the formula | @sec:rth-size |
| $r_\mathrm{rms}$ | root mean square radius of the charge of a nucleus | @sec:rth-size |
| $R$ | nuclear radius, the radius of the uniform ball with the same $r_\mathrm{rms}$ | @sec:rth-size |
| $r_0$ | constant of the law of the radius | @sec:rth-size |
| $A$ | mass number, the number of nucleons | @sec:rth-protons-neutrons |
| $N$ | neutron number | @sec:rth-protons-neutrons |
| $m_\mathrm{u}$ | atomic mass unit | @sec:rth-protons-neutrons |
| $m_\mathrm{n}$ | mass of the neutron | @sec:rth-protons-neutrons |
| $m(A, Z)$ | mass of the neutral atom with $Z$ protons and $A - Z$ neutrons | @sec:rth-protons-neutrons |
| $\Delta m$ | mass defect | @sec:rth-protons-neutrons |
| $B$ | binding energy of a nucleus | @sec:rth-protons-neutrons |
| $\rho$ | density of nuclear matter | @sec:rth-protons-neutrons |
| $r$ | radius of a marble | @sec:rth-marble-lab |
| $R$ | radius of the hidden disc | @sec:rth-marble-lab |
| $W$ | width of the board | @sec:rth-marble-lab |
| $f$ | share of the rolls that hit | @sec:rth-marble-lab |
| $a$ | $R + r$, the largest impact parameter that hits | @sec:rth-marble-lab |
| $\alpha$ | angle between the normal at the point of hit and the line of the marble | @sec:rth-marble-lab |
| $N_\mathrm{h}$ | number of hits | @sec:rth-marble-lab |
| $u_N$ | standard uncertainty of the number of hits | @sec:rth-marble-lab |
| $u_R$ | standard uncertainty of the radius of the disc | @sec:rth-marble-lab |
