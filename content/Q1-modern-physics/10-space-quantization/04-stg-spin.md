---
title: Spin
---

An orbital moment gives $2l + 1$ beams, and $2l + 1$ is always odd. So the two beams of silver cannot come from an orbit at all. Silver has 47 electrons. Forty-six of them fill closed subshells, in which every orbital moment is paired with an opposite one, so their moments cancel. The last electron is in a 5s state, with $l = 0$. Its orbital angular momentum is zero, and so is its orbital moment. By @law:stg-space-quantization the beam of silver should not split at all. This section finds the moment that splits it.

## The spin of the electron

In 1925 George Uhlenbeck and Samuel Goudsmit, two students in Leiden, proposed that the electron turns about itself [@uhlenbeck1925; @uhlenbeck1926]. They wanted to explain the doublets of the alkali spectra and the Zeeman effect, not the experiment of Gerlach and Stern. The electron carries an angular momentum of its own, its **spin** $\mathbf{S}$, with the quantum number $s = \tfrac12$. Its size is $\sqrt{s(s+1)}\,\hbar = \sqrt{3/4}\,\hbar = 0.866\,\hbar$. Like an orbital angular momentum it is space quantized, but its component along an axis takes only the $2s + 1 = 2$ values
$$
S_z = m_s\hbar, \qquad m_s = \pm\tfrac12.
$$ {#eq:stg-sz}
The spin vector lies on one of two cones, at $54.7^\circ$ from the axis or from its opposite, @fig:stg-spin-cone. The picture of a spinning ball must not be taken literally. A ball the size of the electron would need a surface faster than light to carry this angular momentum. Spin is a property of the electron, like its charge, with no classical model.

::: figure fig:stg-spin-cone {fig=q1-10-spin-cone width=0.75 alt="A vertical axis labelled z with two horizontal dashed lines at plus and minus one half hbar. Two cones open from the origin, one up and one down, each drawn as two slanted lines and a dashed ellipse at the top or bottom. On each cone an arrow labelled S runs from the origin to the ellipse. An arc between the axis and the upper arrow is labelled 54.7 degrees. The upper ellipse is labelled m s = plus one half and the lower one m s = minus one half."}
The spin of the electron in the vector model. Its size is $\sqrt{3/4}\,\hbar$, and its component along $z$ is $+\tfrac12\hbar$ or $-\tfrac12\hbar$, @eq:stg-sz. The vector lies on one of two cones at $54.7^\circ$ from the axis.
:::

## The moment of the spin

For an orbit, a moment of one Bohr magneton goes with an angular momentum of $\hbar$. The spin has the component $\tfrac12\hbar$, so by the rule of the orbit it would carry half a Bohr magneton. To explain the spectra, Uhlenbeck and Goudsmit had to give it twice that, a whole Bohr magneton. We write the moment of an angular momentum as the orbital rule times a number, the **g-factor**. For the spin
$$
\boldsymbol{\mu}_s = -g\,\frac{e}{2m_\mathrm{e}}\,\mathbf{S}, \qquad \mu_z = -g\,m_s\,\mu_\mathrm{B}.
$$ {#eq:stg-spin-moment}
An orbit has $g = 1$, by @eq:stg-orbital-moment. The spin of the electron has $g = 2.00231930436$ [@mohr2025]. Dirac's theory of 1928 gives exactly 2, and the small excess comes from quantum electrodynamics. The two settings $m_s = \pm\tfrac12$ give
$$
\mu_z = \mp 1.00116\,\mu_\mathrm{B}.
$$
Silver has one unpaired electron with no orbital moment. So its moment is the spin moment of that electron, with two values of $\mu_z$ that differ only in sign. That explains two beams, no atom between them, and a moment of one Bohr magneton.

::: figure fig:stg-spots {fig=q1-10-spots width=1 alt="Four columns of spots on a vertical line, each with a label at the bottom. l = 0: one spot. l = 1: three equally spaced spots. l = 2: five equally spaced spots. Silver, s = one half: two spots, at the same distance from the centre as the outer spots of l = 1. Faint grey dashed horizontal lines mark the deflections of plus and minus one and two Bohr magnetons."}
The beams expected for a moment with $\mu_z = -m_l\mu_\mathrm{B}$, @eq:stg-muz-orbit, and for the spin of silver, @eq:stg-spin-moment. An orbital moment always gives an odd number of beams. The spin gives two, at $\pm 1.00\,\mu_\mathrm{B}$.
:::

## A happy coincidence

In 1922 the agreement looked complete: two beams, as Bohr had said, and a moment of one Bohr magneton. Both halves rested on a mistake that cancelled. The moment does not come from an orbit with $L = \hbar$. It comes from a spin of $\tfrac12\hbar$ with a g-factor of 2, and the factors of a half and of 2 cancel in $g\,m_s = 1.00116$ [@toennies2011]. Nobody saw this at once. In 1927 Phipps and Taylor sent a beam of hydrogen atoms in their ground state through a gradient [@phipps1927]. Hydrogen has one electron with $l = 0$, so it has no orbital moment at all. The beam still split in two, with a moment of one Bohr magneton. Only a spin could do that. Even so, a book first named the spin as the cause of the splitting of silver only in 1937 [@toennies2011].

The experiment showed more than its makers claimed. A component of an atomic moment takes discrete values, as @law:stg-space-quantization says. The electron has a magnet that belongs to it and not to its orbit. And a measurement of $\mu_z$ gives only one of two answers, never something in between, however the moments pointed in the oven. Q2 builds quantum mechanics on that last fact.

::: check chk:stg-spin
1. A beam of atoms with $l = 3$ and no spin moment passes a gradient. How many beams leave it?
2. Why does a beam of hydrogen atoms in the ground state split, though their orbital angular momentum is zero?
3. What would the trace of silver look like if the spin of the electron had $g = 1$?
:::
