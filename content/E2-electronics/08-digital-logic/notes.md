---
title: Notes
---

## History

::: note {for=history}
In 1854 George Boole wrote the rules of reasoning as an algebra of symbols that take two values. For eighty years it stayed a branch of logic. Then Claude Shannon, a student at the Massachusetts Institute of Technology, saw that the switching circuits of telephone exchanges obey it [@shannon1938]. Contacts in series act as AND, and contacts in parallel as OR. A circuit could now be written as an expression, simplified on paper, and built with fewer relays. The gates of this chapter inherit that method.
:::

::: note {for=history}
The chips of this chapter are old. The data sheets of the 74HC04, the 74HC00 and the 74HC74 were first issued in December 1982 [@ti2021sn74hc04; @ti2021sn74hc00; @ti2021sn74hc74]. The family kept the numbers and the pins of an older family of bipolar logic, so that a designer could swap the new chips in. Its CMOS gates took almost no current at rest, and that is why the family is still made.
:::

## Where it goes

The second half of this chapter turns to time: the delay of a gate, the set-up and hold times of a flip-flop, and a ring of inverters that measures the delay. Chapter 9 joins the digital world to the analog one, with converters whose outputs are binary numbers. Chapter 10 puts a whole computer on one chip, a microcontroller, whose counters and timers are the counters of this chapter.

## Other books

Horowitz and Hill treat digital logic in a long chapter, with families, gates, flip-flops, counters and the faults of real circuits [@horowitz2015, Chapter 10]. The lab course of Hayes and Horowitz builds the same circuits on the bench, from gates to counters [@hayes2016].
