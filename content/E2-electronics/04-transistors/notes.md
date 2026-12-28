---
title: Notes
---

## History

::: note {for=history}
In December 1947 John Bardeen and Walter Brattain at Bell Labs pressed two gold contacts onto a crystal of germanium. The contacts were a fraction of a millimetre apart. The current of one contact controlled the current of the other, with a gain in power. They reported the point-contact transistor in 1948 [@bardeen1948]. It worked, but nobody could explain it well, and no two were alike. Their group leader, William Shockley, worked out a better design within weeks: a sandwich of three layers, the junction transistor. His theory of 1949 gave its exponential law [@shockley1949], and the first junction transistors were grown in 1951. The three shared the Nobel Prize in 1956. In 1952 James Early explained why the collector current grows with the voltage of the collector [@early1952]. The idea of a field-effect transistor is older still: Julius Lilienfeld patented one in the 1920s, but no one could make a clean enough surface. In 1959 Mohamed Atalla and Dawon Kahng, also at Bell Labs, grew a layer of oxide on silicon and made the first MOSFET. A phone today holds billions of them.
:::

## Where it goes

The stage of this chapter has a gain that depends on its current, bends large signals and loses its high frequencies to the Miller effect. Chapter 5 hides a few dozen transistors inside an operational amplifier and uses it as one part, with its gain set by two resistors. Chapter 6 shows how feedback trades gain for linearity and stability, the trade that degeneration made here on a small scale. It also finds why an amplifier with feedback may oscillate. Chapter 8 builds logic gates from pairs of MOSFETs, the switches of this chapter, and finds the energy that each switching costs. The physics of the junction and of the channel, with the energy bands of silicon, is in C5.

## Other books

Horowitz and Hill [@horowitz2015, Chapter 2] treat the bipolar transistor as a working part, with switches, followers and the rules of thumb of designers. They give the MOSFET a chapter of its own [@horowitz2015, Chapter 3]. Sedra and Smith [@sedra2015, Chapters 5 and 6] derive the curves of the MOSFET and of the bipolar transistor from the physics of the device, with many worked problems.
