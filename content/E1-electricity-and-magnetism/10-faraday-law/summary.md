---
title: Summary
---

- A changing magnetic flux through a circuit makes an emf in it. Faraday found this in 1831: a current flows in a coil when a current in a second coil starts or stops, or when a magnet moves near it. A steady field, however strong, makes no emf in a circuit at rest.
- The magnetic flux through a surface is $\Phi_B = \int \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A$, or $BA\cos\theta$ for a flat loop in a uniform field. Its unit is the weber, $\qty{1}{Wb} = \qty{1}{T m^2}$.
- Faraday's law: $\mathcal{E} = -\mathrm{d}\Phi_B/\mathrm{d}t$, and $-N\,\mathrm{d}\Phi_B/\mathrm{d}t$ for a coil of $N$ turns. The flux can change because the field changes, because the area changes, or because the loop turns. A volt is a weber per second.
- Lenz's law gives the direction: the induced current makes a field that opposes the change of the flux, not the flux. It is the minus sign of Faraday's law, and it follows from the conservation of energy. With the other sign, a rod on rails would speed itself up with no source of energy.
- A rod of length $\ell$ that moves at $v$ across a field $B$ has the motional emf $vB\ell$, from the force $q\mathbf{v}\times\mathbf{B}$ on its charges. The current in it feels the force $B^2\ell^2v/R$ against the motion. The work of the push becomes heat in the resistor, $Fv = \mathcal{E}^2/R$. A rod left to coast slows as $v_0e^{-t/\tau}$, with $\tau = mR/(B^2\ell^2)$.
- A coil of $N$ turns and area $A$ that turns at $\omega$ in a field $B$ is a generator: $\mathcal{E} = NBA\omega\sin\omega t$. A coil of 200 turns of $\qty{0.010}{m^2}$ in $\qty{0.10}{T}$ at $\qty{50}{Hz}$ gives a peak of $\qty{63}{V}$.
- A changing magnetic field makes an induced electric field, also in empty space: $\oint_C \mathbf{E}\cdot\mathrm{d}\boldsymbol{\ell} = -\mathrm{d}/\mathrm{d}t \int_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A$, or $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$. Its lines close on themselves, and its work round a loop is not zero, so it has no potential.
- Inside a long solenoid whose field grows, the induced field goes round the axis with the size $(r/2)\,\mathrm{d}B/\mathrm{d}t$. Outside, where there is no magnetic field, it falls as $1/r$. The betatron speeds electrons up with such a field. It works when the flux through the orbit is twice the flux of a uniform field equal to the field at the orbit.
- A changing flux in a piece of metal drives eddy currents in closed loops in the metal. By Lenz's law they oppose the motion that makes them, with a force that grows with the speed and with the conductivity. They brake trains and magnets in pipes, heat the pan on an induction hob, and waste energy in the iron of motors and transformers, which is made of thin sheets to keep them small.
- A magnet of mass $M$ and moment $\mu$ falls through a pipe of radius $a$, wall thickness $w$ and conductivity $\sigma$ at the terminal speed $v_\text{t} = (1024/45)\,Mga^4/(\sigma w\mu_0^2\mu^2)$. This is about $\qty{0.1}{m/s}$ for a small neodymium magnet in a copper pipe.
- A transformer has two coils on one iron core, which carries the same changing flux through both. The voltages are in the ratio of the turns, $V_\text{s}/V_\text{p} = N_\text{s}/N_\text{p}$, and in an ideal transformer the currents are in the inverse ratio. The grid carries power at hundreds of kilovolts, because for one power the loss in the line goes as $1/V^2$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Phi_B$ | the magnetic flux | @sec:far-induction |
| $\mathcal{E}$ | the electromotive force (emf) | @sec:far-induction |
| $N$ | the number of turns of a coil | @sec:far-induction |
| $\tau$ | a time constant | @sec:far-motional |
| $\mu$ | the magnetic moment of a magnet | @sec:far-eddy |
| $\sigma$ | the conductivity of a metal | @sec:far-eddy |
| $N_\text{p}$ | the number of turns of the primary coil of a transformer | @sec:far-transformer |
| $N_\text{s}$ | the number of turns of the secondary coil of a transformer | @sec:far-transformer |
