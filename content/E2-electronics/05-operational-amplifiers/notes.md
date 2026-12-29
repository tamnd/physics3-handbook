---
title: Notes
---

## History

::: note {for=history}
In August 1927 Harold Black, an engineer at Bell Labs, was riding the ferry to work across the Hudson. The amplifiers of long telephone lines were his problem: their tubes drifted, and each distorted the calls a little more. On a page of the New York Times he sketched the cure. Build an amplifier with far more gain than needed, and feed part of its output back to its input, upside down. The gain then depends on the feedback network only. The patent office doubted it for years, and his paper came out in 1934 [@black1934]. During the Second World War, amplifiers of tubes with feedback worked out the aim of guns against aircraft. In 1947 John Ragazzini and his colleagues at Columbia named such an amplifier the operational amplifier [@ragazzini1947]. It carried out the operations of an analog computer: adding, integrating and differentiating. George Philbrick sold the first one as a part in 1952, two tubes on an octal plug. In 1964 the process engineer Dave Talbert and the designer Bob Widlar, at Fairchild, made the µA702, an op-amp on one chip of silicon. Their successor of 1965, the µA709, made a mass market for analog chips. Dave Fullagar's µA741 of 1968 added a capacitor inside that made it steady even as a follower, and it is still made. In 1955 R. P. Sallen and E. L. Key worked at the Lincoln Laboratory of MIT. They showed how resistors, capacitors and an amplifier of low gain make sharp filters at low frequencies with no coils [@sallen1955]. The MCP6002 of this chapter, a pair of op-amps in eight pins, costs well under a euro.
:::

## Where it goes

The gain-bandwidth product and the slew rate of this chapter are the first signs that the loop has limits. Chapter 6 takes the loop apart. It shows why a loop can ring or oscillate, as the transimpedance amplifier without its capacitor does, and uses positive feedback for oscillators and comparators. Chapter 7 builds an amplifier of gain 1000 from two op-amps, to hear the noise of a resistor and measure the Boltzmann constant. Chapter 9 puts a filter before a converter. Chapter 11 builds a lock-in amplifier around a transimpedance amplifier and a photodiode, to pull a light signal out of noise.

## Other books

Horowitz and Hill [@horowitz2015, Chapter 4] build op-amp circuits from the golden rules, as this chapter does. They add a long list of practical cases and the traps of real parts. Sedra and Smith [@sedra2015, Chapter 2] derive each configuration with a finite open-loop gain and treat the difference amplifier and the instrumentation amplifier in full. For active filters of higher order, and for the offset and drift of real parts, Horowitz and Hill give whole chapters [@horowitz2015, Chapters 5 and 6].
