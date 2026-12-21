---
title: Notes
---

## History

::: note {for=history}
Maps with lines of equal depth came first. Sailors and engineers drew lines of equal depth on charts of rivers and seas in the 1700s, and lines of equal height on land maps came into use in the 1800s. In 1817 Alexander von Humboldt drew the first map of isotherms, lines of equal mean temperature across the northern half of the world [@humboldt1817]. Isobars followed on the weather maps of the middle of the century. Joseph Fourier wrote the law of heat conduction, $\mathbf{q} = -\lambda \nabla T$ in our notation, in his book on the theory of heat of 1822 [@fourier1822], and used it to find the temperature inside solid bodies. The symbol $\nabla$ came from William Rowan Hamilton in the 1840s, as part of his work on quaternions. James Clerk Maxwell gave the operator a place in physics, and Josiah Willard Gibbs and Oliver Heaviside cut the quaternions down to the vector analysis that we use, in the 1880s. Crowe tells the story of this change [@crowe1967]. The name nabla, from a harp of the same shape, came from a friend of Maxwell.
:::

## Where it goes

Chapter 6 takes the derivatives of a vector field in place of a scalar field. The divergence measures how much a field spreads out of a point, and the curl how much it turns about it. Chapter 7 sums a force along a path, and shows that the work of a force from a potential is the drop of $U$ between the ends, the same for every path. It also gives a test for a field that is a gradient. Chapter 8 links these integrals to the derivatives of this chapter and of Chapter 6. Chapter 9 writes the gradient in polar, cylindrical and spherical coordinates, where @eq:grd-gradient changes its form. Outside this volume, E1 builds the electric field as minus the gradient of the potential, with the equipotentials as the level surfaces. A course in fluids starts from the push $-\nabla p$, and a course in thermal physics solves the equation of heat that @eq:grd-fourier begins.

## Gradients of a field that changes in time

In this chapter each field holds still. A field that changes in time, as the temperature of the air on a sunny morning, has a reading along a path that changes for two reasons. The probe moves through the field, and the field changes at each point. The rate of the reading is then
$$ \frac{\mathrm{d}f}{\mathrm{d}t} = \frac{\partial f}{\partial t} + \mathbf{v} \cdot \nabla f , $$
the sum of the change at a fixed point and the change of @eq:grd-rate-path. A thermometer on a balloon that drifts with the wind uses this sum. If the air carries its temperature with it, and nothing heats or cools it, the reading on the balloon does not change, and the change at a fixed point is $-\mathbf{v} \cdot \nabla T$. Warm air that blows in raises the temperature at a weather station, with no heater at all. Weather services forecast with this rule, and a course in fluids builds on it.

## Other books

Boas [@boas2006, Chapter 4 and Chapter 6] treats partial derivatives, the chain rule, the gradient and the directional derivative, with many problems. Riley, Hobson and Bence [@riley2006, Chapter 5 and Chapter 10] go further, with the same tools in more variables and in curved coordinates. Schey [@schey2005] builds the gradient, the divergence and the curl from the electric field, in a short book with a light touch. Feynman, Leighton and Sands [@feynman1963, Volume II, Chapters 2 and 3] give the gradient and the flow of heat in a few pages, with a physicist's eye. The mission that measured the heights of @sec:grd-maps is described by Farr and colleagues [@farr2007].
