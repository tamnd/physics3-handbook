---
title: Misconceptions
---

The experiment of Gerlach and Stern is easy to draw and easy to misread, and its makers misread it themselves in 1922. Here are six wrong ideas about the beam, the spin and the filters, each with the evidence against it.

::: misconception mis:stg-charged (The magnet pulls the atoms because they are charged)
A silver atom has 47 electrons and 47 protons, so it carries no net charge. A charge in a magnetic field feels a force at right angles to its velocity and to the field. It would bend the whole beam to one side, also in a uniform field. The silver beam is not bent in a uniform field, and in the gradient it splits up and down along the field (@sec:stg-gradient). Only a moment in a gradient does that, with the force $\mu_zG$ of @eq:stg-force-z, whose sign follows the sign of $\mu_z$.
:::

::: misconception mis:stg-uniform (A uniform field would split the beam)
In a uniform field the forces on the two poles of a small magnet are equal and opposite. The field turns the moment and makes it precess, but it does not push it (@sec:stg-atomic-magnets). The net force is the gradient of $\boldsymbol{\mu}\cdot\mathbf{B}$, which is zero where the field is the same everywhere (@eq:stg-force). That is why Gerlach and Stern shaped one pole into a knife edge, to get about $\qty{1000}{T/m}$ (@sec:stg-gradient). In the lab the force on the second magnet falls as the gradient falls, and the fit of force against gradient passes through zero (@lab:stg-magnet-gradient).
:::

::: misconception mis:stg-spinning (Spin is the electron turning on its axis)
Give the electron a size, say the classical electron radius $\qty{2.82e-15}{m}$, at which its electric energy is about $m_\mathrm{e}c^2$. Make it a solid ball of that radius with the angular momentum $\tfrac12\hbar$. Its equator would then move at $\qty{5.1e10}{m/s}$, 171 times the speed of light. A spinning ball with its charge spread like its mass would also have $g = 1$, like an orbit, not the $g = 2.002$ that the spectra demand (@sec:stg-spin). Spin is an angular momentum that the electron has as it has a charge. The word comes from the picture of 1925, but the picture fails.
:::

::: misconception mis:stg-two-kinds (The two spots show two kinds of silver atom)
If the oven held atoms of two kinds, one with its moment up and one with it down, each atom would keep its kind. A beam from the filter $+z$ would then always go up in any later magnet $z$. It does not when a magnet $x$ stands between them: half the atoms then go down (@sec:stg-filters). Silver does have two isotopes, of mass 107 and 109, in nearly equal amounts. But the moment of an atom comes from its electron, and the moments of the nuclei are thousands of times smaller than $\mu_\mathrm{B}$ (@sec:stg-spin). Each atom lands in one of two spots because a measurement of $\mu_z$ has only two answers.
:::

::: misconception mis:stg-ninety (A filter at 90° passes nothing)
Polarizers for light pass nothing when they are crossed at $90^\circ$. A Stern-Gerlach filter at $90^\circ$ to the first passes half of the atoms, as the magnet $x$ does in @fig:stg-filters (b). The fraction is $\cos^2(\theta/2)$, @eq:stg-tilted, which reaches zero only at $180^\circ$, where the second filter passes the opposite beam (@sec:stg-filters). For a spin one half, the two states that exclude each other point in opposite directions, not at right angles.
:::

::: misconception mis:stg-47-electrons (The moment of silver comes from its 47 electrons together)
Forty-six of the electrons fill closed subshells, in which the orbital moments and the spin moments cancel in pairs. The last electron is a 5s electron with $l = 0$, so it has no orbital moment. Its spin gives $\mu_z = \mp 1.00116\,\mu_\mathrm{B}$ (@sec:stg-spin), and the trace of 1922 gives about one Bohr magneton, not 47 (@ex:stg-moment-1922). A beam of hydrogen atoms, with a single electron, splits in the same two ways. One unpaired electron makes the whole magnet of the atom.
:::
