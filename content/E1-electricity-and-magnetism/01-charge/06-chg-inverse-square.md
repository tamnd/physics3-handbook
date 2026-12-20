---
title: How well do we know the inverse square?
---

Coulomb's three trials agree with $1/r^2$ to about ten percent. Suppose the true law were $1/r^{2+\epsilon}$ with a small number $\epsilon$. How small must $\epsilon$ be? A better torsion balance helps a little, but the best tests use a different idea, a [null experiment]{.idx}, in which the answer is "nothing happens".

## The test of Cavendish

Around 1773 [Henry Cavendish]{.idx key="Cavendish, Henry"} fixed a metal sphere inside a larger hollow metal sphere made of two halves, @fig:chg-shell-test. He connected the two with a wire and charged the outer sphere. Then he removed the wire, took the two halves away, and tested the inner sphere with a [pith-ball]{.idx key="pith ball"} electroscope. It showed no charge.

::: figure fig:chg-shell-test {fig=e1-01-shell-test width=1 alt="Three panels. Panel a: a small metal sphere on an insulating support inside a larger hollow sphere made of two hemispheres; a wire connects them, and the outer sphere carries positive charge on its outer surface. Panel b: the wire is removed. Panel c: the hemispheres are opened and taken away, and an electroscope touched to the inner sphere shows no charge."}
The null test of Cavendish. (a) Connect the inner sphere to the outer sphere and charge the outer one. (b) Remove the connection. (c) Open the outer sphere: the inner sphere has no charge. With an inverse square law it must have none. With $1/r^{2+\epsilon}$ it would have a charge that grows with $\epsilon$.
:::

Why does this test the exponent? In Chapter 3 you show that with an exact inverse square law, the charges on a closed conducting shell exert no force at all on a charge inside it. The pushes of the near part of the shell and of the far part cancel exactly. Seen from inside, the patch that a thin cone cuts from the far side has an area that grows as $r^2$, and its force falls as $1/r^2$. With any other exponent they do not cancel. Then the charge on the outer sphere would push or pull charge along the wire onto the inner sphere, and the inner sphere would keep some charge when the wire is cut. Cavendish saw none, and from the sensitivity of his electroscope he concluded that $|\epsilon| < 1/50$ [@cavendish1879].

Cavendish never published this work. James Clerk Maxwell found it in his papers a century later, published it in 1879, and repeated the test with better instruments: he found $|\epsilon| < 1/21600$ [@cavendish1879].

## Better and better

Later experimenters replaced the pith ball by sensitive amplifiers and the steady charge by an alternating voltage, so that a tiny effect repeats many times a second. [Plimpton]{.idx key="Plimpton, S. J."} and [Lawton]{.idx key="Lawton, W. E."} found $|\epsilon| < 2 \times 10^{-9}$ in 1936 [@plimpton1936]. Bartlett, Goldhagen and Phillips used five nested spheres and found $|\epsilon| < 1.3 \times 10^{-13}$ [@bartlett1970]. In 1971 [Williams]{.idx key="Williams, E. R."}, [Faller]{.idx key="Faller, J. E."} and [Hill]{.idx key="Hill, H. A."} measured $\epsilon = (2.7 \pm 3.1) \times 10^{-16}$, which is zero within its uncertainty [@williams1971]. @fig:chg-exponent-bounds shows the progress.

::: figure fig:chg-exponent-bounds {fig=e1-01-exponent-bounds width=1 alt="A plot of the upper bound on the absolute value of epsilon, on a log scale from 1 down to 10 to the minus 17, against the year from 1760 to 1980. Points: Cavendish 1773 at 0.02, Maxwell 1879 at 4.6 times 10 to the minus 5, Plimpton and Lawton 1936 at 2 times 10 to the minus 9, Bartlett and others 1970 at 1.3 times 10 to the minus 13, and Williams and others 1971 at 6 times 10 to the minus 16. The bounds fall by fourteen powers of ten in two hundred years."}
The bound on $|\epsilon|$ in $1/r^{2+\epsilon}$ from null tests, against the year of the test [@tu2005]. For Williams, Faller and Hill the point is their result plus its uncertainty.
:::

So the exponent in Coulomb's law differs from 2 by less than $10^{-15}$, at the scale of a laboratory. The [inverse square law]{.idx} is among the best tested laws of physics.

::: remark rem:chg-photon-mass (Where the law could fail)
An exponent of exactly 2 is tied to a fact about light. If the photon had a small mass, the electric force would weaken faster than $1/r^2$ at large distances. So the tests of this section also set upper bounds on the [photon mass]{.idx key="photon!mass of"} [@tu2005]. At very short distances, much smaller than an atom, quantum physics changes the law, and the volumes on quantum physics and particles treat it. For all the distances of this volume, from atoms to power lines, Coulomb's law holds.
:::

::: check chk:chg-inverse-square
1. In the test of Cavendish, what result would show that the force law is not an inverse square?
2. Why is a null experiment more sensitive than a direct measurement of the force at two distances?
:::
