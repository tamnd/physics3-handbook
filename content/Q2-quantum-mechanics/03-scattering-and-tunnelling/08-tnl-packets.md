---
title: A packet meets a barrier
---

So far a steady beam has met the barrier, with no beginning and no end. Such a wave shows no event. You cannot see something arrive, and you cannot see something leave. Now we send a single electron, as a packet that is only a few nanometres long.

## Two packets come out

@fig:tnl-packet shows the density at four times. The electron has $\qty{1.0}{eV}$ on the average, and the packet has the width $\sigma_x = \qty{1.5}{nm}$. The barrier is $\qty{2.0}{eV}$ high and $\qty{0.30}{nm}$ wide. While the packet meets the barrier, its front already comes back and overlaps the rest. That makes stripes, as in the beam of @fig:tnl-step-density. Later there are two packets that fly apart. The one behind the barrier has the area 0.17, and the one in front has 0.83.

::: figure fig:tnl-packet {fig=q2-03-packet width=1 interactive=tnl-packet}
One electron meets a barrier. The density at four times, in femtoseconds; the barrier is the grey stripe at $x = 0$. In the moving figure, run the time and change the barrier. With a negative height it is a well.
:::

Has the electron been split? No. It has a charge, and nobody has ever found a part of it. Put a detector behind the barrier and send 1000 electrons, one after the other. It clicks about 170 times, and each time it finds a whole electron. In the other 830 runs it finds nothing, and the electron is in front. The two packets are one state of one electron, and their areas are the probabilities for the two answers.

A packet is a sum of waves with different energies. Each of these waves meets the barrier as a beam does, with the $T(E)$ of @eq:tnl-barrier. Let $w(E)\,\mathrm{d}E$ be the probability that the electron has an energy in the small range $\mathrm{d}E$. Then the probability to find it behind the barrier is the mean value
$$ T = \int w(E)\,T(E)\,\mathrm{d}E . $$ {#eq:tnl-packet}
For our packet it is 0.171. The beam of one energy had 0.169. When the energies in the packet lie close together, you can use the steady result without a worry.

## The barrier as a filter

The fast waves of the packet get through more easily than the slow ones. So the packet behind the barrier is not a small copy of the first. It contains more of the fast waves, @fig:tnl-filter.

::: figure fig:tnl-filter {fig=q2-03-filter width=0.8}
The energies in a packet of $\sigma_x = \qty{1.0}{nm}$ before and behind a barrier of $\qty{2.0}{eV}$ and $\qty{1.0}{nm}$. Dashed: the incoming packet, $w(E)$. Solid: the packet behind the barrier. Both have the area 1.
:::

| Width of the packet | Barrier | $T$ | Mean energy before | Mean energy behind |
| --- | --- | --- | --- | --- |
| $\qty{1.5}{nm}$ | $\qty{0.30}{nm}$ | 0.171 | $\qty{1.004}{eV}$ | $\qty{1.028}{eV}$ |
| $\qty{1.5}{nm}$ | $\qty{0.50}{nm}$ | 0.0250 | $\qty{1.004}{eV}$ | $\qty{1.048}{eV}$ |
| $\qty{1.5}{nm}$ | $\qty{1.0}{nm}$ | $1.9 \times 10^{-4}$ | $\qty{1.004}{eV}$ | $\qty{1.100}{eV}$ |
| $\qty{1.0}{nm}$ | $\qty{1.0}{nm}$ | $2.8 \times 10^{-4}$ | $\qty{1.010}{eV}$ | $\qty{1.265}{eV}$ |

: Packets at a barrier of $\qty{2.0}{eV}$. The thicker the barrier and the shorter the packet, the stronger the filter. {#tbl:tnl-filter}

Did the barrier give energy to the electrons behind it? No. A shelf is $\qty{2}{m}$ high, and only tall people reach it. The mean height of those who reach it is larger than the mean height of all, and nobody has grown. The packet in front has lost some of its fast waves, and its mean energy is a little lower. The mean over both packets is the old one.

## How long does it take?

This is a natural question, and it has started a long debate. For a ball the question is clear. You note the time when it enters and the time when it leaves. An electron in a packet has no such moments, unless you measure. And a measurement at the front edge would change the wave that you want to follow.

You can follow the peak of the packet instead. Take a long packet of $\qty{1.0}{eV}$ and a barrier of $\qty{2.0}{eV}$. The time from the peak at the front edge to the peak at the back edge can be computed (@exr:tnl-peak-time). For a barrier of $\qty{0.30}{nm}$ it is $\qty{0.60}{fs}$. For $\qty{0.50}{nm}$ it is $\qty{0.65}{fs}$, and from $\qty{1}{nm}$ on it stays at $\qty{0.66}{fs}$, however thick the barrier is. A free electron needs $\qty{1.7}{fs}$ for $\qty{1}{nm}$. So the peak is early behind a thick barrier, and for a thick enough barrier it would even outrun light.

Does something travel faster than light here? No. The peak behind the barrier is not the peak that went in. The barrier lets through a tiny part of the packet, and this part is made from its front. The front had arrived long before. If you cut off the front of the packet, nothing appears behind the barrier before a signal at the speed of light could be there. The Schrödinger equation does not know this limit, because it leaves relativity out. The wave equations of relativity have it.

Experiments ask the question in another way. They give the particle a clock that runs only inside the barrier. In 2020 Aephraim Steinberg and his group in Toronto sent slow rubidium atoms at a wall of light, $\qty{1.3}{\micro m}$ thick [@ramos2020]. Inside the light, and only there, the spin of an atom turns. For the slowest atoms that still came through in measurable numbers, the angle corresponded to $\qty{0.61(7)}{ms}$. So a tunnelling particle does spend time in the barrier. In another experiment a strong laser field bends the potential of a hydrogen atom until its electron tunnels out [@sainadh2019]. The direction of the field turns like the hand of a clock. No delay was found, and it would be at most $\qty{1.8}{as}$. This clock asks when the electron came out, and not how long it was inside.

The two answers do not fight. They belong to two questions. In quantum mechanics "the time to tunnel" has a meaning only when you say with which clock you measure it.

::: check chk:tnl-packets
1. In @fig:tnl-packet a detector in front of the barrier catches the electron. What is the probability that a second detector, behind the barrier, clicks in the same run?
2. Use the first row of @tbl:tnl-filter. Find the mean energy of the packet that comes back.
3. A packet with $\sigma_x = \qty{100}{nm}$ meets the barrier of $\qty{0.30}{nm}$. What do you expect for $T$ and for the mean energy behind it?
:::
