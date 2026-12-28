---
title: Muons in a ring
---

The muons of Frisch and Smith gave a factor of $8.8 \pm 0.8$, a test to about 10 percent. Their muons also moved in nearly straight lines. A sharper test, and a test with a clock that turns, came from a ring of magnets at CERN.

## The ring at CERN

In the 1970s a team at CERN built a storage ring for muons, \qty{14}{m} across [@bailey1977]. Its aim was the magnetic moment of the muon, but the ring also timed the muons' decay. A field of \qty{1.47}{T} kept muons with an energy near \qty{3.1}{GeV} on a circle (@fig:tdl-ring). They went round at $\gamma = 29.33$, and many of them stayed in the ring for hundreds of microseconds.

::: figure fig:tdl-ring {fig=r1-03-ring width=1}
The muon storage ring of CERN [@bailey1977]. Muons of $\gamma = 29.33$ circle in a ring \qty{14}{m} across, held by a magnetic field of \qty{1.47}{T}. When a muon decays, its electron curls inward and hits one of the counters round the inner edge of the ring. Each count marks one decay, with its time.
:::

When a muon decays, the electron that it makes has less momentum, so the field bends it more sharply. It curls inward and hits one of the counters on the inner side of the ring. Each count is a decay, and its time is known. The number of counts each microsecond falls off as the stored muons die, by @eq:tdl-decay-moving. A fit of the exponential to the counts gives the mean life of the muons in the frame of the ring (@fig:tdl-ring-decay).

The team found

$$
\tau^{+} = \qty{64.419}{\micro s} \pm \qty{0.058}{\micro s}, \qquad \tau^{-} = \qty{64.368}{\micro s} \pm \qty{0.029}{\micro s}
$$

for the positive and the negative muons. The positive muon at rest has $\tau_\mu = \qty{2.197}{\micro s}$, measured with muons stopped in matter. So time dilation predicts $29.33 \times 2.197 = \qty{64.44}{\micro s}$ in the ring.

::: figure fig:tdl-ring-decay {fig=r1-03-ring-decay width=1}
The number of muons left in the ring against time, on a log scale, computed from the decay law. Solid line: the mean life $\gamma\tau_\mu = \qty{64.4}{\micro s}$, as measured [@bailey1977]. Dashed line: the mean life \qty{2.2}{\micro s} at rest. On the dashed line the muons would be gone after a few turns, long before \qty{100}{\micro s}.
:::

::: example ex:tdl-ring (The life of a muon in the ring)
*Problem.* Muons of $\gamma = 29.33$ circle in the ring. Find their mean life in the frame of the ring, and compare with the measured \qty{64.419}{\micro s}, which has an error of \qty{0.058}{\micro s}. How far does a muon go in one mean life, and how many turns of the ring of circumference \qty{44}{m} is that?

*Solution.* By the definition of @def:tdl-mean-life the mean life is

$$
\gamma\tau_\mu = 29.33 \times \qty{2.197}{\micro s} = \qty{64.44}{\micro s} .
$$

The measured life is less by \qty{0.018}{\micro s}, or $0.3$ parts in a thousand. The error of the measurement is $0.058/64.44 = 0.9$ parts in a thousand, so the two agree. The speed is $\beta = \sqrt{1 - 1/29.33^2} = 0.99942$. In one mean life the muon covers $0.99942 \times 2.998 \times 10^8 \times 64.44 \times 10^{-6} = \qty{19.3}{km}$. That is $19\,300/44 = 440$ turns.

*Check.* At rest the muon lives \qty{2.2}{\micro s}. Even at the speed of light it would cover only \qty{660}{m}, 15 turns. The muons of the ring went round for hundreds of turns.
:::

The team put the result this way: time dilation holds to within 2 parts in a thousand, at 95 percent confidence. That is fifty times sharper than the test on Mount Washington.

## A clock that turns

A muon in the ring does not move in a straight line. Its velocity turns all the time, so it has an acceleration toward the centre of size $v^2/r$. With $v = 0.99942c$ and $r = \qty{7.0}{m}$,

$$
a = \frac{v^2}{r} = \frac{(0.99942 \times 2.998 \times 10^8)^2}{7.0} = \qty{1.3e16}{m/s^2} ,
$$

about $10^{15}$ times the acceleration of free fall. In the frame of the muon the acceleration is larger still, by the factor $\gamma^2$, about $10^{18}\,g$. Chapter 12 shows where the factor comes from.

Yet the measured life matches $\gamma\tau_\mu$, the life that the speed by itself predicts, to a part in a thousand. An acceleration of $10^{18}\,g$ does not change the rate of the muon's clock. The rate depends on the speed of the clock, and not on its acceleration. This is called the clock hypothesis. It is a fact of experiment, not a consequence of the two postulates, and the ring tests it.

The hypothesis lets a clock on any path be timed by adding up short pieces. Over each short piece the clock moves at nearly one speed, and it runs slow by the $\gamma$ of that speed. Chapter 6 uses this to find the time on the clock of a twin who travels and comes back. Accelerations do change real clocks if they are large enough to break them. A pendulum clock stops in free fall, and a wristwatch breaks under a blow. The muon, with no parts to break, keeps time at $10^{18}\,g$.

::: check chk:tdl-ring
1. The ring stored muons of $\gamma = 29.33$. What mean life would it measure if moving muons lived as long as muons at rest?
2. Pions at rest have a mean life of \qty{26.0}{ns}. A beam of pions has $\gamma = 20$. What is their mean life in the laboratory?
3. Why did the team say that their result tests the clock hypothesis?
:::
