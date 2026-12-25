---
title: "Lab: two clocks set by a cable"
---

Einstein's rule of @sec:pst-synchronising can be tried on a table. Two small boards each count the ticks of their own crystal, and nothing tells them when the other one started. In this lab board A sets board B by a signal there and back along a cable (@fig:pst-lab-setup). Then a press of a button, seen by both boards at once, tests whether the rule found the right offset.

::: figure fig:pst-lab-setup {fig=r1-02-lab-setup width=1}
The set-up. Two Raspberry Pi Pico boards, A and B, are joined by a coaxial cable \qty{50}{m} long. Its centre wire goes to pin GP15 of each board through a resistor of \qty{50}{\ohm}, and its shield goes to the ground of each board. A push button joins pin GP14 of both boards to ground, by two leads of \qty{0.5}{m}. Both boards are powered and read by one computer over USB. Each board counts in steps of \qty{8}{ns}.
:::

::: lab lab:pst-sync (Two clocks set by a cable) {kind=home kit=maker}
*Kit.* Two Raspberry Pi Pico boards and two USB cables. A roll of coaxial cable RG-58, \qty{50}{m} long, with BNC plugs, and a short cable of \qty{1}{m}. Two BNC sockets, two resistors of \qty{50}{\ohm}, a breadboard and jumper wires. A push button with two leads of \qty{0.5}{m} each. A computer.

*Steps.*

1. Lay the long cable flat on the floor along a wall. Fit a BNC socket at each end. Join the shield to a ground pin of the nearby board. Join the centre wire through a \qty{50}{\ohm} resistor to pin GP15. The resistor at the sending end absorbs the echo, so that each edge arrives only once.
2. Join one side of the button to ground. Join its other side to pin GP14 of A and to pin GP14 of B, by two leads of equal length. Both boards turn on the internal pull-up of GP14.
3. Program each board so that its programmable I/O counts the cycles of its system clock, 125 million each second. A state machine takes two cycles for each step of its loop, one to count and one to test the pin. So one machine sees steps of \qty{16}{ns}. Run the same loop on two state machines, started one cycle apart. Between them they test the pin on every cycle, and each count is \qty{8}{ns}. The counter of each board starts when that board is switched on, so the two counters disagree by an unknown amount.
4. Program the exchange. Board A notes its count $t_1$ and raises GP15. Board B notes its count $t_2$ when the edge arrives. Then it waits exactly 1000 counts, notes $t_3$ and raises its own GP15. Board A notes $t_4$ when that edge comes back. Both boards send their counts to the computer. Each input pin passes through a synchroniser of two cycles before the program sees it. That adds two counts to each trip, equal both ways, so the offset does not change. The delay you find comes out about \qty{16}{ns} above the time in the cable. Subtract the delay of the short-cable run of step 7 to remove this part; that also takes away the \qty{5}{ns} of the short cable.
5. Repeat the exchange 500 times in one second, at random moments. For each one, find the offset $\delta$ and the delay $t_\mathrm{d}$ of one way from @eq:pst-ntp.
6. Press the button a few times during the run. Each board notes its count at the first edge of each press.
7. Replace the long cable with the short one and repeat. Then try a lopsided link. A still sends over the long cable, but B answers over the short one, which joins pin GP16 of B to pin GP16 of A. Change the programs so that B answers on GP16 and A listens there.

::: safety
The boards work at \qty{3.3}{V} from USB, and the lab uses no other supply. Do not join the cable to mains equipment or to an aerial. The long cable lies flat along a wall, and is coiled up after the lab, since a loop of cable across a room trips people.
:::
:::

## The analysis

Each exchange gives one offset by @eq:pst-ntp. Here is one of them.

::: example ex:pst-lab-offset (The offset of board B from one exchange)
*Problem.* In one exchange board A reads $t_1 = 2\,000\,000$ and $t_4 = 2\,001\,063$ counts. Board B reads $t_2 = 7\,351\,290$ and $t_3 = 7\,352\,290$ counts. Each count is \qty{8}{ns}. The two counts that the synchronisers add to each trip (step 4 of the lab) are already taken away. Find the delay of one way along the cable and the offset of B.

*Solution.* The signal was away from A for $t_4 - t_1 = 1063$ counts, and B held it for $t_3 - t_2 = 1000$ counts. The two trips took 63 counts together. By @eq:pst-ntp each took 31.5 counts, so

$$
t_\mathrm{d} = 31.5 \times \qty{8}{ns} = \qty{252}{ns} .
$$

In counts, the offset is

$$
\delta = \frac{(7\,351\,290 - 2\,000\,000) - (2\,001\,063 - 7\,352\,290)}{2} = 5\,351\,258.5 .
$$

That is \qty{42.81}{ms}: board B was switched on \qty{42.81}{ms} before board A.

*Check.* The delay gives the speed in the cable, $\qty{50}{m}/\qty{252}{ns} = \qty{1.98e8}{m/s}$. That is $0.66c$, the speed that a cable with a polyethylene dielectric should give. The same offset follows from $t_2 - t_1 - t_\mathrm{d} = 5\,351\,290 - 31.5$.
:::

A single exchange has an error of about one count, since each reading is a whole number of counts. The two crystals are not locked together, so the true moments fall at random places inside the counts. The mean of many exchanges then goes below one count.

The offset also drifts. Two crystals of the same kind differ in rate by some parts in a million. A difference of 10 parts in a million changes the offset by \qty{10}{\micro s} each second, more than a thousand counts. So fit a line to the offsets against the time of A. The intercept is the offset at the start, and the slope is the difference of the two rates. @fig:pst-lab-offsets shows such a fit on simulated readings.

::: figure fig:pst-lab-offsets {fig=r1-02-lab-offsets width=1}
Simulated readings, not a measurement. (a) The offset of board B in 500 exchanges over one second, after the first value is taken away. One exchange in 25 is drawn, 20 dots in all. The line fits a drift of \qty{12.4}{\micro s} each second, so the crystal of B runs fast by 12.4 parts in a million. (b) The test with the button. For each press, the difference of the two counts at the press minus the offset of the line at that moment. With the long cable both ways the differences lie within one count of zero. With the lopsided link they sit near \qty{-124}{ns}.
:::

## The test with the button

The button reaches both boards along leads of the same length. So its edge arrives at both at the same moment, to well below a count. At each press, the difference of the two counts is the true offset of B at that moment. Compare it with the offset that the fitted line gives for the same moment. If Einstein's rule found the offset, the two agree within about a count.

The lopsided link fails the test. Its edge goes out over \qty{50}{m}, in \qty{252}{ns}, and comes back over \qty{1}{m}, in about \qty{5}{ns}. The rule takes the two trips as equal, about \qty{128}{ns} each. So it underestimates the trip out by about \qty{124}{ns}, and the offset of B that it finds is too large by as much. Your own numbers depend on the cable and the wiring. Panel (b) of @fig:pst-lab-offsets shows a simulated run with this link.

The button found the error because it gives a second, independent link with equal delays. It also assumes something: that its two leads have the same delay. They are short and equal, so this is safe here. For light in empty space no such outside check is possible, as @sec:pst-synchronising found. The equal delays there are the definition of the time of the frame.

::: check chk:pst-sync-lab
1. Why does board B wait a fixed 1000 counts before it answers, and why does the wait not change the offset?
2. A single exchange gives the offset to about one count. How can 500 exchanges give it to a fraction of a count?
3. The crystals of A and B differ by 20 parts in a million. By how many counts does the offset change in one second?
:::
