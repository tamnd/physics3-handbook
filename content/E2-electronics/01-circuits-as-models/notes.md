---
title: Notes
---

## History

::: note {for=history}
The equivalent source is older than its name. In 1853 Hermann von Helmholtz studied the currents that the electric organs of fish and the muscles of frogs drive through the body around them. He proved that any network of sources and conductors, seen from two points on its surface, acts on an outside conductor as one source with one resistance, and that the source is the voltage between the points with nothing joined [@helmholtz1853]. The paper was in German and in physiology, and engineers did not read it. In 1883 Léon Thévenin, an engineer of the French telegraphs who taught at the school of the Postes et Télégraphes, published a note of three pages in the Comptes rendus of the Academy of Sciences with the same theorem, for the networks of telegraph lines, and with Kirchhoff's rules as its proof [@thevenin1883]. His name stuck to it. The equivalent with a current source came in 1926, from Edward Norton at Bell Labs and Hans Mayer at Siemens. Don Johnson tells the story of the source with a resistor, with the old papers [@johnson2003].
:::

## Where it goes

The second part of this chapter turns the Thévenin equivalent into its twin with a current source, Norton's, and cuts networks down by moving between the two. It then looks inside the multimeter, whose input resistance and burden voltage set how far you can trust a reading, and measures the equivalent of a 9 V battery and of a closed box in a home lab. Chapter 2 keeps the node method and the equivalents, but with capacitors and inductors and signals that change in time: the conductance becomes a complex number and the matrix depends on the frequency. Chapter 3 draws load lines for diodes, and Chapter 4 for transistors, where the operating point is the first thing a designer chooses. From Chapter 5 on, every amplifier has an input resistance and an output resistance, and the output of each stage is a Thévenin source that drives the next stage as its load.

## Other books

Horowitz and Hill [@horowitz2015, Chapter 1] start in the same way, with voltage dividers, Thévenin equivalents and the input and output resistance of a stage, in the voice of people who build things. Hayes and Horowitz [@hayes2016, Chapter 1] turn the same ideas into lab exercises, with the parts to build them. Sedra and Smith [@sedra2015] give the theorems of networks, in an appendix, in the form of a course in electrical engineering, with many problems.
