---
title: Muons from the sky
---

A rule about clocks needs a test with a fast clock, and no laboratory clock moves near the speed of light. Nature supplies one. Every muon carries a clock of its own, because it decays at a fixed rate. This section reads that clock in the muons that rain down through the air.

## The muon as a clock

A single muon does not decay at a set age. It has the same chance to decay in each microsecond, whatever its age, like a radioactive nucleus. Start with $N_0$ muons at rest. After a time $t$ the number left is

$$
N = N_0\, e^{-t/\tau} ,
$$ {#eq:tdl-decay}

the law of decay of E1 and math3:N1. The constant $\tau$ is the mean life, the average time that a muon lives. For the muon it is $\tau_\mu = \qty{2.197}{\micro s}$ [@navas2024]. After one mean life a fraction $1/e = 0.37$ is left, and after five, less than 1 percent.

Now let the muons fly at the speed $v$. In the time $t$ of the ground, each muon's own clock advances only $t/\gamma$, by @eq:tdl-dilation. Its chance to decay depends on its own age, so the decay law holds with $t/\gamma$ in place of $t$:

$$
N = N_0\, e^{-t/(\gamma\tau)} .
$$ {#eq:tdl-decay-moving}

::: definition def:tdl-mean-life (Mean life of a moving particle)
Let a particle have the mean life $\tau$ at rest. In a frame in which it moves at the speed $v$, its mean life is $\gamma\tau$. This is the **mean life of a moving particle**. A beam of such particles decays by @eq:tdl-decay-moving.
:::

At $0.995c$, $\gamma = 10.0$, and a muon lives \qty{22}{\micro s} on average for the ground. In that time it covers \qty{6.6}{km}, ten times the \qty{660}{m} of @fig:tdl-opening. A fall of \qty{15}{km} at $0.995c$ takes \qty{50.3}{\micro s}. Without dilation a fraction $e^{-50.3/2.197} = 1.1 \times 10^{-10}$ would survive it. With dilation the fraction is $e^{-50.3/22.0} = 0.10$.

## Rossi and Hall, 1941

The first test came before the muon had its name. In 1941 Bruno Rossi and David Hall counted the "mesotrons" of cosmic rays at two stations in Colorado [@rossi1941]. One was at Denver, \qty{1616}{m} above sea level, and one at Echo Lake, \qty{3240}{m} up. Between the two stations the muons pass a layer of air. The air stops some of them by collisions, and decay removes others on the way.

To separate the two losses, Rossi and Hall put a slab of iron over the counters at Echo Lake. The iron slowed the muons by collisions as much as the air between the stations did. Yet a muon crosses the iron in about a nanosecond, too short a time to decay. If muons did not decay, Denver would count as many as Echo Lake under the iron. Denver counted fewer, and the missing muons had decayed in flight.

They sorted the muons by their range in lead, which measures their momentum. The slower muons decayed in flight about three times as fast as the faster ones. That is what time dilation predicts, since a slower muon has a smaller $\gamma$. From the momentum they found the mean life at rest, \qty{2.4}{\micro s} with an error of \qty{0.3}{\micro s}. Muons stopped in a block of matter later gave a life of about \qty{2.2}{\micro s}, measured directly on a clock at rest.

## Frisch and Smith on Mount Washington

In 1963 David Frisch and James Smith of MIT made the test so plain that they filmed it for students [@frisch1963]. They carried one detector (@fig:tdl-fs-setup) to the summit of Mount Washington in New Hampshire, then to the coast at Cambridge, Massachusetts. The vertical path between the two places was \qty{1907}{m}.

::: figure fig:tdl-fs-setup {fig=r1-03-fs-setup width=1}
The detector of Frisch and Smith [@frisch1963]. (a) A block of plastic scintillator lies under a layer of iron. A muon that passes the iron with little energy left stops in the plastic and makes a flash. When it decays, the electron makes a second flash. (b) The time between the two flashes, on an oscilloscope. Only events with both flashes, a few microseconds apart, count as muons. On the summit the iron was \qty{2.5}{ft} thick, and at sea level \qty{1.5}{ft}.
:::

The detector counted only muons that stopped inside a block of plastic (@fig:tdl-fs-setup). Iron above the block slowed the muons down. A muon that stopped in the plastic must have had a narrow band of speeds as it reached the iron. On the summit that band was $0.9950c$ to $0.9954c$. At sea level the iron was thinner, by the amount of matter in the \qty{1907}{m} of air. A muon of the same band on the summit had lost enough energy in the air to stop in the plastic at sea level. So the same muons were counted at both places.

Each stopped muon made a flash in the plastic, and its decay made a second flash some microseconds later. The time between the two flashes showed the decay curve of muons at rest, with the mean life of \qty{2.2}{\micro s}. The curve showed that the counts were muons and not other particles.

The counts came in runs of one hour. @fig:tdl-fs-counts shows them. On the summit six runs gave 568, 554, 582, 527, 588 and 559 counts, an average of $563 \pm 10$ an hour. At Cambridge five runs gave 412, 403, 436, 395 and 393, an average of $408 \pm 9$. Each error is the scatter that comes from counting: $\sqrt{N}$ for $N$ counts in all, divided by the number of runs.

::: figure fig:tdl-fs-counts {fig=r1-03-fs-counts width=1}
The counts of Frisch and Smith, in runs of one hour [@frisch1963]. Dots: the runs on Mount Washington (left) and at Cambridge (right), with $\sqrt{N}$ error bars. Lines: the average at each place. The dashed line near the bottom is the count expected at sea level if moving muons lived \qty{2.2}{\micro s}, about 30 an hour.
:::

::: example ex:tdl-fs (Muons of $\gamma = 9$ over \qty{1907}{m})
*Problem.* Muons of $\gamma = 9$ fall \qty{1907}{m} from the summit to sea level. On the summit 563 arrive each hour. How many reach sea level, with and without time dilation? Take $\tau_\mu = \qty{2.197}{\micro s}$.

*Solution.* From $\gamma = 9$, $\beta = \sqrt{1 - 1/81} = 0.99381$. The fall takes, for the ground,

$$
t = \frac{1907}{0.99381 \times 2.998 \times 10^8} = \qty{6.40}{\micro s} .
$$

Without dilation the survival is $e^{-6.40/2.197} = 0.054$, and $563 \times 0.054 = 31$ muons reach sea level each hour. With dilation each muon's clock advances only $6.40/9 = \qty{0.711}{\micro s}$. The survival is $e^{-0.711/2.197} = 0.723$, and 407 muons arrive.

*Check.* Frisch and Smith counted $408 \pm 9$ an hour at sea level. The count without dilation is off by a factor of 13.
:::

The plain comparison already settles the question. Without dilation about 30 muons an hour would reach the coast, and the detector counted about 408. Frisch and Smith then worked out the factor $\gamma$ from their data. Some counts on each run came from other particles, about 13 an hour on the summit and 11 at sea level. Without these, the fraction of muons that survived the fall was

$$
\frac{408 - 11}{563 - 13} = \frac{397}{550} = 0.722 \pm 0.021 .
$$

With the mean life of \qty{2.211}{\micro s} known in 1963, $e^{-1907/(\gamma \beta c \tau)} = 0.722$ gives $\gamma = 8.8 \pm 0.8$. The band of speeds gives $\gamma = 10$ at the summit. Yet each muon loses energy on the way down, and its $\gamma$ falls to about 7 by sea level. Frisch and Smith averaged over the path and predicted $8.4 \pm 2$. The measured clocks ran slow by the predicted factor, within the errors. @fig:tdl-survival follows the two predictions down the whole mountain.

::: figure fig:tdl-survival {fig=r1-03-survival width=1 interactive=tdl-muon-fall}
The fraction of muons left after a fall from \qty{1907}{m}, against the height above sea level, for $\gamma = 9$. The solid curve uses the mean life $\gamma\tau_\mu$ of @eq:tdl-decay-moving, and the dashed curve the life $\tau_\mu$ at rest. At sea level the first leaves 72 percent, and the second 5 percent. The dot is the measured fraction of Frisch and Smith.
:::

## A spread of energies

Frisch and Smith chose one narrow band of speeds with the iron and the plastic. Real muons arrive with a wide spread of energies, from below \qty{1}{GeV} to far above \qty{100}{GeV}. A detector without the iron counts them all. The slow ones decay soon, and the fast ones survive a fall of many kilometres. So a simple counter on a mountain and one at its foot differ by far less than a factor of 13. They also differ because the air stops the slowest muons. To predict their ratio, add up @eq:tdl-decay-moving over the spectrum of energies, with the loss of energy in the air. The lab of this chapter does that, with a detector on the roof of a tall building and on open ground at its foot (@sec:tdl-muon-lab).

::: check chk:tdl-muons
1. What fraction of muons at rest is left after \qty{4.4}{\micro s}?
2. Muons fly at $\gamma = 5$. What is their mean life for the ground, and how far do they go in it on average?
3. Why did Frisch and Smith put thinner iron over the detector at sea level?
4. In @ex:tdl-fs, what count at sea level would a mean life of \qty{1.1}{\micro s} at rest give, with dilation?
:::
