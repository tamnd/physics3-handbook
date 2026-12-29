---
title: Notes
---

## History

::: note {for=history}
Hero of Alexandria knew that a ray reflected by a flat mirror takes the shortest path between its two points. Descartes printed the law of the sines for refraction in 1637, but his argument needed light to go faster in water than in air. Fermat did not believe it. In 1662 he took light to be slower in the denser medium, asked for the path of least time, and found the same law of the sines [@fermat1891]. The followers of Descartes objected that light cannot know in advance which path is quickest. The question of the speeds was settled only in 1850, when Foucault, and apart from him Fizeau, measured light in water and found it slower, as Fermat had said.
:::

::: note {for=history}
Huygens found the tautochrone first. In 1659 he showed that a body sliding on an upside-down cycloid reaches the bottom in the same time from every start. He also showed that a thread unwrapping from two cheeks shaped as cycloids makes a bob swing on a cycloid of the same size. He built clocks on the idea and published the whole account in 1673 [@huygens1986]. At sea the clocks did not keep time well enough, since the friction of the cheeks and the rolling of the ship mattered more than the shape of the swing. The mathematics outlived the clocks: out of the cheeks grew his theory of evolutes, the curves from which a thread unwraps.
:::

::: note {for=history}
Johann Bernoulli printed his challenge in June 1696 [@bernoulli1696] and gave the mathematicians until the end of the year, later extended to Easter. Answers came from his brother Jacob, from Leibniz, L'Hôpital and Tschirnhaus, and from Newton, whose answer was printed in London without his name. Bernoulli is said to have known the author "as the lion by its claw". Johann's own answer split the fall into thin layers and let the bead bend from layer to layer like light, by the rule of the refraction of light [@bernoulli1697]. Jacob's answer was slower and more general, and it was the start of the method of this chapter.
:::

::: note {for=history}
Euler turned the many problems of the Bernoullis into one method in his book of 1744 [@euler1744]. He changed the curve at one ordinate at a time and found the equation that every best curve obeys. In 1755 Lagrange, then nineteen and in Turin, wrote to Euler with a better way: change the whole curve at once and integrate by parts, as @sec:var-euler-lagrange does. He printed it in 1762 [@lagrange1762]. Euler took up Lagrange's method at once, dropped his own, and gave the subject its name, the calculus of variations.
:::

::: note {for=history}
Legendre asked in 1786 how to tell a minimum from a maximum, and found the condition on $\partial^2F/\partial y'^2$ that carries his name [@legendre1788]. He thought it was enough. Jacobi showed in 1837 that it is not: a long path can fail even when Legendre's condition holds everywhere, as the great circle the long way round does. The full test came from Weierstrass in Berlin in the 1870s, who also put the whole subject on careful ground.
:::

::: note {for=history}
Galileo thought that a hanging chain is nearly a parabola [@galileo1638]. Joachim Jungius showed by measurement that it is not, in a work printed in 1669, after his death. In 1690 Jacob Bernoulli asked for its true shape. Leibniz, Huygens and Johann Bernoulli answered in the next year, all three with the catenary. The isoperimetric problem is far older: the legend of Dido, who was given as much land as an oxhide could enclose and cut it into a thin strip, tells it. The proof that the circle is best had to wait for the nineteenth century.
:::

::: note {for=history}
William Rowan Hamilton, in Dublin, first worked on systems of rays. From 1827 he showed that one function of the two ends of a ray, the time of the light between them, holds the whole of geometrical optics. In 1834 he carried the same method over to bodies that attract one another [@hamilton1834]. A year later his second essay gave the principle of @sec:var-action, that the motion makes the integral of $T - V$ stationary. The likeness of light and mechanics in @sec:var-action is his.
:::

## Where it goes

The same method finds the path of light through water and air in @sec:var-fermat, and the motion of a pendulum from its action in @sec:var-action. M3 builds the whole of mechanics on a stationary action. On a curved surface the shortest paths are geodesics, the great circles of a globe; in general relativity a falling body follows a geodesic of space and time. With two independent variables, a functional of a surface gives soap films that span any frame, the minimal surfaces of @exr:var-soap-film. The trial family of @sec:var-functionals is the start of a numerical method: put a few unknown numbers into a family of paths and make the functional stationary in them. Engineers solve the equations of elastic bodies and of fields this way with millions of unknowns. The steering of a rocket to an orbit with the least fuel is a problem of the same kind, with a constraint at every instant. In quantum mechanics every path contributes, and the stationary one counts most.

## Data

The value $g = \qty{9.81}{m/s^2}$ holds within about \qty{0.3}{\%} anywhere on the Earth. A solid ball that rolls without slipping has $\tfrac75$ of the sliding kinetic energy at each speed, so all its times are longer by $\sqrt{7/5} = 1.18$. A hollow ball, or a ball on two rails, is slower still. The drink can is a usual can of \qty{330}{ml}, \qty{6.6}{cm} across. Soapy water has a surface tension of about \qty{0.025}{N/m} to \qty{0.03}{N/m}, against \qty{0.072}{N/m} for clean water at room temperature. A power line with a span of \qty{200}{m} and a sag of \qty{4.0}{m} is a common size; real lines sag more on hot days, when the wire is longer. Balls timed on tracks of several shapes, built with care, follow the computed order of times [@deshmukh2017]. The cycloid comes first.

For visible light, dry air at \qty{0}{°C} and \qty{101.3}{kPa} has $n - 1 = 2.93\times 10^{-4}$, and $n - 1$ goes as the density; water has $n = 1.333$. Over a road in full sun the air touching the asphalt can be \qty{20}{°C} warmer than the air at head height. Foam insulation for pipes of \qty{22}{mm} is sold in lengths of \qty{1}{m} to \qty{2}{m}, with a slit along its length. Glass marbles of \qty{16}{mm} weigh about \qty{5.4}{g}. Sound crosses the \qty{80}{cm} of a track in about \qty{2.3}{ms}, small against the scatter of a hand-started race.

## Other books

Boas [@boas2006, Chapter 9] gives the Euler-Lagrange equation, the first integrals, the brachistochrone, the catenary and the multipliers in a short chapter with many problems. Riley, Hobson and Bence [@riley2006, Chapter 22] add the method of trial functions and the eigenvalue problems of Sturm and Liouville. Arfken, Weber and Harris [@arfken2013, Chapter 22] treat several dependent and independent variables. Stone and Goldbart [@stone2009, Chapter 1] start their book with the calculus of variations and take it further, to the second variation and to the role of the boundary terms. Gelfand and Fomin [@gelfand1963] is the classic short course, from the first variation to Jacobi's condition. math3:N17 gives the proofs.
