---
title: Atoms and light
---

A hydrogen atom in the state 2p sends out ultraviolet light and is in the ground state after one or two nanoseconds. An atom in the state 2s has the same energy, nearly, and it waits for a tenth of a second. That is nearly 100 million times as long. Why does light treat two neighbours so differently?

## How light pushes an atom

The field of a light wave is $\mathcal{E}_0\cos\omega t$ at the place of the atom. The atom is about $\qty{0.1}{nm}$ wide, and the wave is hundreds of nanometres long. So the field is the same everywhere in the atom, and only the time counts. If it points along $z$, the energy of the electron in it is $e\,\mathcal{E}_0z\cos\omega t$ (@eq:ptb-field). This is a push along a line with the strength $W = e\,\mathcal{E}_0\,z_{21}$. By @eq:tdp-strength
$$ \Omega = \frac{e\,\mathcal{E}_0\,|z_{21}|}{\hbar} , \qquad z_{21} = \langle2\rvert z\lvert1\rangle . $$ {#eq:tdp-dipole}
The atom enters with one length only, $z_{21}$. In the sum of the two states the cloud of the electron swings along $z$, and $z_{21}$ tells how far. If the cloud does not swing, light cannot take hold of it.

## Which steps are allowed?

Many of the numbers $z_{21}$ are zero, and you can see it before you calculate.

*The number $m_l$.* $z$ commutes with $\hat{L}_z$. So by @eq:ptb-symmetry it connects only states with the same $m_l$. If the field points along $x$ or $y$, or turns, $m_l$ changes by 1.

*The number $l$.* The angle in $z = r\cos\theta$ is itself a spherical harmonic with $l = 1$. If you multiply $Y_{l,m}$ with it, you get only the neighbours $l + 1$ and $l - 1$. You used this for the turning molecule in @sec:agm-molecule.

So for the electron of a hydrogen atom
$$ \Delta l = \pm1 , \qquad \Delta m_l = 0, \pm1 . $$ {#eq:tdp-rule}
This is a **selection rule**. The number $n$ may change by any amount.

::: figure fig:tdp-allowed {fig=q2-13-allowed width=1}
The levels of hydrogen up to $n = 4$, sorted by $l$. The lines are the steps that light may cause. Each one goes to a neighbour column. The state 2s has no lower level in the column beside it.
:::

::: example ex:tdp-allowed (Down from 3d)
Which steps can an atom in the state 3d make by sending out light?

*Go to a neighbour column.* 3d has $l = 2$, so the final state has $l = 1$ or $l = 3$. Below 3d there is only 2p with $l = 1$. There is no state with $l = 3$ below $n = 4$.

*So there is one way.* The atom goes to 2p, with the red line at $\qty{656}{nm}$. Then it goes from 2p to 1s, with the line at $\qty{122}{nm}$. It sends out two photons, and it cannot jump to 1s directly.
:::

The word *forbidden* means "not in this way". An atom in 2s cannot go to 1s by the push of @eq:tdp-dipole. But it can send out two photons at once, and this takes $\qty{0.12}{s}$ in the mean [@goldman1981]. In a gas a collision is faster than that.

## Up and down with the same strength

Look at @eq:tdp-rabi again. If the system starts in state 2 and not in state 1, the formula for the change is the same. So light that lifts an atom from 1 to 2 also pushes an atom from 2 to 1, *with the same probability*.

The first process is absorption, and a photon disappears. In the second one the atom gives its energy to the wave, and there is one photon more. This is **stimulated emission**. Nothing special is needed for it. The atom only has to be in the upper state.

::: figure fig:tdp-emission {fig=q2-13-emission width=1}
Light with the right frequency goes through a gas. (a) Most atoms are in the lower state. More photons are taken than given, and the light gets weaker. (b) Most atoms are in the upper state. The light gets stronger.
:::

In a normal gas nearly all atoms are in the lower state, so light gets weaker, @fig:tdp-emission. If somebody manages to put more atoms into the upper state than into the lower one, the light gets stronger. This is the heart of a laser. In Chapter 10 you saw the same thing from the other side: photons are bosons, and they like to go where others already are.

## The light that comes without a push

Now switch off the lamp. Then $\mathcal{E}_0 = 0$, the push is zero, and our equations say: an atom in 2p stays there for ever. But it does not. After $\qty{1.6}{ns}$ in the mean it has sent out a photon.

Something is missing, and you know what it is. We have treated the atom as a quantum system and the light as a given push. But light is a quantum system too. It has states of its own, with no photon, with one photon, and so on. The state "atom in 2p, no photon" is coupled to the states "atom in 1s, one photon". There are photons for each direction and each frequency, so the final states lie infinitely close. This is a case for the golden rule.

Q4 builds this theory and finds $w$ and $\varrho$. Here we borrow the result. An atom goes from the upper to the lower state at the rate
$$ A = \frac{\omega_0^3\,d^2}{3\pi\varepsilon_0\hbar c^3} , \qquad d = e\,|z_{21}| . $$ {#eq:tdp-spontaneous}
This is *spontaneous emission*. (The formula holds as it stands if only $z$ connects the two states. If $x$ and $y$ do it too, add the three squares.) The factor $\omega_0^3$ is important. A step with a small energy is slow.

::: example ex:tdp-lifetime (The lifetime of 2p)
Find the lifetime of the state 2p of hydrogen, with $m_l = 0$.

*The length.* The functions are $\psi_{1\mathrm{s}} = e^{-\rho}/\sqrt{\pi a_0^3}$ and $\psi_{2\mathrm{p}} = \rho\cos\theta\,e^{-\rho/2}/\sqrt{32\pi a_0^3}$, with $\rho = r/a_0$. The angles give $\frac{4\pi}{3}$ again, and the rest is $\int_0^\infty\rho^4e^{-3\rho/2}\,\mathrm{d}\rho = 24 \cdot (\frac23)^5$. Together this makes
$$ z_{21} = \frac{128\sqrt2}{243}\,a_0 = 0.745\,a_0 . $$

*The dipole.* $d = e \times \qty{3.94e-11}{m} = \qty{6.32e-30}{C.m}$.

*The rate.* The energy of the step is $\qty{10.2}{eV}$, so $\omega_0 = \qty{1.55e16}{s^{-1}}$. @eq:tdp-spontaneous gives $A = \qty{6.27e8}{s^{-1}}$.

*The lifetime.* 2p has no other way down. So $\tau = 1/A = \qty{1.60}{ns}$. The table of NIST has $A = \qty{6.2648e8}{s^{-1}}$ [@kramida2026].

*Compare.* In this time the light wave swings four million times. On the scale of an atom 2p lives long.
:::

::: check chk:tdp-light
1. Can light take a hydrogen atom from 1s to 3d in one step? From 1s to 4p?
2. Light goes through a gas in which exactly half of the atoms are in the upper state. Does it get weaker or stronger?
3. Two steps have the same $|z_{21}|$. One gives light of $\qty{100}{nm}$, the other of $\qty{1000}{nm}$. Compare their rates.
:::
