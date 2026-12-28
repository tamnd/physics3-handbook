---
title: Summary
---

- One energy, one clock. In a state with one energy the wave function is $\Psi(x,t) = \psi(x)\,e^{-iEt/\hbar}$, and $\psi$ solves the time-independent Schrödinger equation (@eq:sst-tise, @eq:sst-clock). The whole state turns like the hand of one clock, $E/h$ times a second.
- Why nothing moves. The clock drops out of the density, $|\Psi|^2 = |\psi|^2$ (@eq:sst-still). All mean values stand still too. A measurement of the energy gives $E$ each time, with no scatter (@eq:sst-sharp).
- The box. $E_n = n^2h^2/(8ma^2)$ (@eq:sst-box). For an electron in $\qty{1.0}{nm}$ this is $E_1 = \qty{0.376}{eV}$, and one turn of its clock takes $\qty{11.0}{fs}$. In natural units, one calculation serves every box (@eq:sst-units).
- Sums. Every start that fits the box is a sum of its states (@eq:sst-start). Two different states have no overlap (@eq:sst-orthonormal). So the integral of $\psi_n^*$ times the start gives the amplitude $c_n$ (@eq:sst-overlap), and the $|c_n|^2$ add up to 1 (@eq:sst-total).
- What a measurement of the energy gives. The result is always one of the $E_n$, with the probability $|c_n|^2$. The mean is $\langle E \rangle = \sum |c_n|^2E_n$ (@eq:sst-energy-mean). It does not change in time, and no single result need be equal to it.
- The box that doubles. The electron keeps its wave function, and its mean energy stays the same. In the new box half of all measurements give the old energy (@ex:sst-doubled).
- Motion is a difference of clocks. In a sum of two states the density has a third term, which goes to and fro with the period $T = h/(E_2 - E_1)$ (@eq:sst-beat, @eq:sst-period). In the box of $\qty{1.0}{nm}$ the electron swings once in $\qty{3.67}{fs}$. The frequency is that of the light in Bohr's formula. A mixture of electrons in the two states has the same energies and does not move.
- The return. After $T_\mathrm{rev} = h/E_1$ all the clocks of a box point as at the start, and the packet is back in its first shape (@eq:sst-revival, @fig:sst-revival).
- The finite well. All of it is in one number, $z_0 = (a/2\hbar)\sqrt{2mU_0}$. The states are the crossings of a circle of the radius $z_0$ with fixed branches (@eq:sst-circle, @fig:sst-circle). There are $N = 1 + \lfloor 2z_0/\pi \rfloor$ of them (@eq:sst-count). A few steps on a pocket calculator give the energies (@eq:sst-iterate).
- Outside the walls. The tail falls as $e^{-\kappa x}$. The particle is outside with the probability $(E/U_0)/(1 + \zeta)$ (@eq:sst-outside). A well in one dimension keeps one state, however shallow it is, and then $B \approx z_0^2U_0$ (@eq:sst-shallow).
- Reading a potential. Where $E > U$, the curve bends towards the axis and makes waves. Where $E < U$, it bends away and makes tails (@eq:sst-curvature). Where the ball would be slow, the waves are long and high (@eq:sst-local-wavelength, @eq:sst-slow). Only at certain energies do both tails land on the axis, and this makes the levels.
- Nodes and mirrors. The state number $n$ has $n - 1$ nodes. In a well with a mirror, the states are even and odd by turns, and the lowest is even.
- Any well on a grid. With points at the distance $h$ the equation becomes a matrix, the same as for a chain of blocks (@eq:sst-second-difference, @eq:sst-grid). Going from point to point and counting the changes of sign gives the number of levels below $E$ (@eq:sst-step). The error falls with $h^2$ (@eq:sst-grid-error). Test each result with half the step, with walls farther away, and with a second method.
- Two wells. Each level becomes a pair, an even state below an odd one. The tunnel splitting $\Delta$ falls as $e^{-\kappa b}$ with the width $b$ of the barrier (@eq:sst-splitting). For two wells of $\qty{0.5}{nm}$ and $\qty{10}{eV}$, each $\qty{0.1}{nm}$ makes it 4.7 times smaller.
- Over to the other side. A particle that starts on the left is a sum of the two states. After $t_\mathrm{over} = h/(2\Delta)$ it is on the right, and then it comes back (@eq:sst-left, @eq:sst-over). In ammonia $\Delta/h$ is $\qty{23.87}{GHz}$, and the nitrogen atom goes over in $\qty{21}{ps}$.
- Layers of a crystal. A thin layer of gallium arsenide is a well for electrons and for holes. A photon pays for the gap and for one level of each (@eq:sst-photon). The computed distances between the lines agree with the experiment to $\qty{3}{meV}$ for the layer of $\qty{14}{nm}$. The attraction between electron and hole is missing in the model.
- Two pipes. Two equal pipes joined by a hole have a pair of resonances. The even one ignores the hole, and the odd one lies higher (@eq:sst-lab-hole).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Psi(x,t)$ | wave function with its clocks | @sec:sst-one-energy |
| $\psi(x)$ | part of a stationary state that depends on the place | @sec:sst-one-energy |
| $U(x)$ | potential energy | @sec:sst-one-energy |
| $E$ | energy of a stationary state | @sec:sst-one-energy |
| $\langle E \rangle$ | mean energy | @sec:sst-one-energy |
| $\Delta E$ | standard deviation of the energy | @sec:sst-one-energy |
| $\psi_n$, $E_n$ | state number $n$ and its energy | @sec:sst-one-energy |
| $a$ | width of a box or of a well | @sec:sst-one-energy |
| $\xi$ | place in units of the width, $x/a$ | @sec:sst-one-energy |
| $\varepsilon_0$ | natural unit of energy, $\hbar^2/(2ma^2)$ | @sec:sst-one-energy |
| $c_n$ | amplitude of the state $\psi_n$ in a sum | @sec:sst-many-states |
| $T$ | period of the density of two states | @sec:sst-motion |
| $T_\mathrm{rev}$ | revival time of a box | @sec:sst-motion |
| $U_0$ | depth of a finite well | @sec:sst-finite-well |
| $k$ | wave number inside the well | @sec:sst-finite-well |
| $\kappa$ | constant of the tail outside the well | @sec:sst-finite-well |
| $z$, $\zeta$ | $ka/2$ and $\kappa a/2$ | @sec:sst-finite-well |
| $z_0$ | depth of the well as a pure number, the radius of the circle | @sec:sst-finite-well |
| $N$ | number of bound states | @sec:sst-finite-well |
| $P_\mathrm{out}$ | probability to find the particle outside the well | @sec:sst-finite-well |
| $B$ | binding energy, $U_0 - E$ | @sec:sst-finite-well |
| $\lambda(x)$ | local wavelength | @sec:sst-shape |
| $v$ | speed of a ball with the same energy | @sec:sst-shape |
| $h$ | step of a grid; elsewhere the Planck constant | @sec:sst-matrix |
| $\varepsilon$ | energy unit of a grid, $\hbar^2/(2mh^2)$ | @sec:sst-matrix |
| $\psi_j$, $U_j$ | wave function and potential energy at the point $j$ | @sec:sst-matrix |
| $\psi_\mathrm{e}$, $\psi_\mathrm{o}$ | even and odd state of a double well | @sec:sst-double-well |
| $E_\mathrm{e}$, $E_\mathrm{o}$ | their energies | @sec:sst-double-well |
| $\Delta$ | tunnel splitting, $E_\mathrm{o} - E_\mathrm{e}$ | @sec:sst-double-well |
| $b$ | width of a barrier | @sec:sst-double-well |
| $t_\mathrm{over}$ | time for the way over to the other well | @sec:sst-double-well |
| $E_\mathrm{g}$ | energy that lifts an electron out of its bond | @sec:sst-quantum-wells |
| $E_n^\mathrm{e}$, $E_n^\mathrm{h}$ | levels of the electron and of the hole in a layer | @sec:sst-quantum-wells |
