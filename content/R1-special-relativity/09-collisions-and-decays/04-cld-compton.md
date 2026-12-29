---
title: The Compton formula from four-momenta
---

Q1 Chapter 5 found the Compton shift from the conservation of energy and of momentum, with a triangle of momenta and a page of algebra (@der:xry-compton). Four-momenta give the same result in a few lines, and they show at once what the shift becomes at high energy and on other targets.

## The shift without the electron

A photon of energy $E$ meets an electron of mass $m$ at rest. After the collision the photon has the energy $E'$ and flies at the angle $\theta$ to its first direction, and the electron recoils. We do not want the recoil of the electron, only the energy of the photon. The trick is to put the electron after the collision by itself on one side of the conservation law and square it.

::: derivation der:cld-compton (The Compton formula from four-momenta)
Let $P$ and $P'$ be the four-momenta of the photon before and after, and $P_\mathrm{e}$ and $P'_\mathrm{e}$ those of the electron. By @der:fvc-conservation, $P + P_\mathrm{e} = P' + P'_\mathrm{e}$. Solve for the electron after the collision:

$$
P'_\mathrm{e} = P + P_\mathrm{e} - P' .
$$

Take the norm of both sides. The left side is $m^2c^2$ by @eq:fvc-p-norm. On the right, the norm of each photon is zero, the norm of $P_\mathrm{e}$ is $m^2c^2$, and three scalar products remain:

$$
m^2c^2 = m^2c^2 + 2\,P \cdot P_\mathrm{e} - 2\,P \cdot P' - 2\,P_\mathrm{e} \cdot P' .
$$

The terms $m^2c^2$ cancel. Now evaluate the scalar products in the laboratory with @eq:fvc-scalar. The electron at rest has $P_\mathrm{e} = (mc, \mathbf{0})$, so $P \cdot P_\mathrm{e} = Em$ and $P_\mathrm{e} \cdot P' = E'm$. The two photons have momenta of sizes $E/c$ and $E'/c$ at the angle $\theta$, so $P \cdot P' = EE'(1 - \cos\theta)/c^2$. Divide the equation by 2 and put these in:

$$
Em - E'm = \frac{EE'}{c^2}\,(1 - \cos\theta) .
$$

Divide by $EE'm$:

$$
\frac{1}{E'} - \frac{1}{E} = \frac{1 - \cos\theta}{mc^2} .
$$ {#eq:cld-compton}

With $E = hc/\lambda$ this is the Compton formula of Q1, $\lambda' - \lambda = (h/mc)(1 - \cos\theta)$ (@eq:xry-compton).
:::

The recoil momentum of the electron never appears. Its four-momentum entered only through its norm, which is the same before and after. Solved for $E'$, @eq:cld-compton reads

$$
E' = \frac{E}{1 + (E/mc^2)(1 - \cos\theta)} .
$$ {#eq:cld-compton-energy}

The ratio $E/mc^2$ of the energy of the photon to the rest energy of the target decides everything. For the X-rays of Compton it is about 0.03, and the photon keeps nearly all its energy. For the gamma rays of nuclei it is near 1, and the photon can lose most of it.

::: example ex:cld-compton-90 (The Compton shift at $90°$)
*Problem.* A gamma ray of caesium 137, of energy \qty{661.657}{keV}, is scattered at $90°$ by a free electron at rest. Find the energy of the scattered photon, the shift of the wavelength, and the energy and the direction of the electron.

*Solution.* The ratio is $E/mc^2 = 661.657/510.999 = 1.29483$, and $1 - \cos 90° = 1$. By @eq:cld-compton-energy, $E' = 661.657/2.29483 = \qty{288.33}{keV}$. The wavelengths are $hc/E = \qty{1.8738}{pm}$ and $hc/E' = \qty{4.3001}{pm}$, so the shift is \qty{2.4263}{pm}, the Compton wavelength $h/mc$, as at $90°$ it must be.

The electron takes the kinetic energy $661.657 - 288.33 = \qty{373.33}{keV}$. Its momentum is the difference $\mathbf{p} - \mathbf{p}'$, with the component $E/c$ along the beam and $E'/c$ across it. So $p_\mathrm{e} c = \sqrt{661.657^2 + 288.33^2} = \qty{721.75}{keV}$, at the angle $\arctan(288.33/661.657) = 23.55°$ on the far side of the beam.

*Check.* By @eq:emc-relation the electron has $E_\mathrm{e} = \sqrt{721.75^2 + 510.999^2} = \qty{884.33}{keV}$, which is its rest energy plus \qty{373.33}{keV}.
:::

## High energies and other targets

At high energy the photon that comes back keeps a fixed energy. At $\theta = 180°$, @eq:cld-compton-energy gives $E' = E/(1 + 2E/mc^2)$. When $E$ is much larger than $mc^2$, the 1 in the denominator drops out, and $E' \to mc^2/2 = \qty{255.5}{keV}$. A photon of \qty{10}{MeV} comes back with \qty{249.1}{keV}, and a photon of \qty{1}{GeV} with \qty{255.4}{keV}. @fig:cld-compton shows the share $E'/E$ against the angle for three energies.

::: figure fig:cld-compton {fig=r1-09-compton width=1 interactive=cld-compton}
The share $E'/E$ of its energy that a photon keeps after Compton scattering on a free electron at rest, against the angle $\theta$, by @eq:cld-compton-energy. The three curves are for molybdenum K-alpha X-rays of \qty{17.4}{keV}, gamma rays of caesium 137 of \qty{662}{keV} and photons of \qty{10}{MeV}, and the dotted line marks $90°$. At high energy the photon gives most of its energy to the electron at all but small angles.
:::

The same formula holds for any target at rest. The electron mass $m$ is then the mass of the target. A proton has $h/m_\mathrm{p} c = \qty{1.3214}{fm}$, 1836 times less than the electron. A gamma ray of \qty{661.657}{keV} scattered at $90°$ by a free proton loses only \qty{0.47}{keV}.

The shift has a simple meaning in the centre-of-momentum frame. There, the photon and the electron have the same masses and the same total energy before and after the collision. By @eq:cld-e1 each keeps its energy, and the collision only turns the two momenta. The photon changes its energy only in the laboratory, because the centre-of-momentum frame moves along the beam and the photon leaves it in a new direction. Chapter 10 treats this change of energy with direction as the Doppler effect.

::: check chk:cld-compton
1. Find the energy of a photon of \qty{511}{keV} after scattering at $90°$ and at $180°$ on a free electron.
2. Why does the norm of $P'_\mathrm{e}$ not depend on the angle at which the electron recoils?
3. Can a free electron at rest absorb a photon completely? Use the invariant mass of the photon and the electron.
:::
