---
title: "Lab: the delay of a signal in a cable"
---

Light in empty space moves at $c$. A signal in a cable moves slower, because the cable is filled with plastic. How much slower, and can a board that costs a few dollars tell? In this lab a Raspberry Pi Pico sends one edge into two cables at once, a short one and a long one. It counts the time between the two arrivals, and from it you find the speed of the signal (@fig:gal-lab-setup).

::: figure fig:gal-lab-setup {fig=r1-01-lab-setup width=1}
The set-up. Pin GP21 of a Raspberry Pi Pico gives out the edges of its ring oscillator, which runs free of the crystal. Each edge goes through a resistor of \qty{50}{\ohm} into a coaxial cable. The short cable, \qty{1}{m} long, ends at pin GP16 and the long one, \qty{50}{m} long, at pin GP17. The shields go to ground. The board counts in steps of \qty{8}{ns} from the arrival at GP16 to the arrival at GP17.
:::

## What the cable should do

A coaxial cable is a centre wire inside a tube of braid, with plastic between them. The edge travels as an electromagnetic wave in the plastic. In E1, Chapter 13, a wave slows to half its speed in a material with $4\varepsilon_0$ in place of $\varepsilon_0$ (@fig:emw-fdtd). A material of dielectric constant $\kappa$ (E1, Chapter 5) puts $\kappa\varepsilon_0$ in place of $\varepsilon_0$. The wave then moves at

$$
u = \frac{1}{\sqrt{\mu_0\kappa\varepsilon_0}} = \frac{c}{\sqrt{\kappa}} .
$$ {#eq:gal-cable-speed}

The plastic of the cable RG-58 is polyethylene, with $\kappa = 2.25$. Makers give the ratio $u/c$ as the velocity factor of the cable.

::: example ex:gal-cable-delay (The delay in a long cable)
*Problem.* A cable RG-58 is \qty{50}{m} long, with a polyethylene dielectric of $\kappa = 2.25$. Find the speed of a signal in it and the time it takes to pass along the cable. How many counts of \qty{8}{ns} is that?

*Solution.* By @eq:gal-cable-speed the speed is

$$
u = \frac{c}{\sqrt{2.25}} = \frac{c}{1.5} = \qty{2.00e8}{m/s} ,
$$

a velocity factor of 0.667. The delay is

$$
t = \frac{\qty{50}{m}}{\qty{2.00e8}{m/s}} = \qty{250}{ns} ,
$$

which is 31.3 counts.

*Check.* Light in empty space crosses \qty{50}{m} in \qty{167}{ns}. The cable takes 1.5 times as long, as it should for the factor $\sqrt{2.25}$.
:::

## The measurement

::: lab lab:gal-cable (The delay of a signal in a cable) {kind=home kit=maker}
*Kit.* A Raspberry Pi Pico and a USB cable. A roll of coaxial cable RG-58, \qty{50}{m} long, with BNC plugs, and two short cables of \qty{1}{m}. Two BNC sockets, two resistors of \qty{50}{\ohm}, a breadboard and jumper wires. A computer.

*Steps.*

1. Lay the long cable flat on the floor along a wall. Measure its length with a tape, or read it from the label.
2. Set the board so that pin GP21 gives out its ring oscillator, divided down to about \qty{10}{kHz}. The ring oscillator is a loop of gates inside the chip. It does not use the crystal, so its edges fall at random moments of the counting clock.
3. Join GP21 through one \qty{50}{\ohm} resistor to the centre of the short cable, and through the other resistor to the centre of the long cable. Join the far end of the short cable to GP16 and of the long one to GP17. Join all the shields to ground. The resistor at the sending end absorbs the echo, so that each edge arrives only once.
4. Program the programmable I/O to read GP16 and GP17 together in every cycle of the system clock, 125 million times each second. One state machine does this with a single instruction that repeats, and the memory controller of the chip stores the readings in blocks of half a millisecond. After each block the program finds the edges in it. For each edge it counts the cycles from the rise of GP16 to the rise of GP17. One count is \qty{8}{ns}.
5. Record blocks until you have the counts of \num{10000} edges. Each input passes through a synchroniser of two cycles, but both arrivals pass through one, so the two delays cancel in the difference.
6. Replace the long cable with the second short cable, and record again. The two cables are now equal, and the mean count is the zero of the measurement. It holds the small differences of the pins and the leads. It may be slightly negative, when GP17 tends to rise first.

::: safety
The board works at \qty{3.3}{V} from USB, and the lab uses no other supply. Do not join the cable to mains equipment or to an aerial. The long cable lies flat along a wall, and is coiled up after the lab, since a loop of cable across a room trips people.
:::
:::

## The analysis

The board reads only whole counts. With an edge locked to the crystal, every run would give the same whole number, and the fraction would be lost. The edges of the ring oscillator fall at random places inside a count. So a delay of 30.6 counts gives 30 counts in four runs out of ten and 31 counts in six. The mean is then $30 \times 0.4 + 31 \times 0.6 = 30.6$ counts. If a share $p$ of the runs gives 31, the mean is $30 + p$. So the mean of many runs keeps the fraction (@fig:gal-lab-counts).

::: figure fig:gal-lab-counts {fig=r1-01-lab-counts width=0.85}
Simulated readings, not a measurement. The counts of \num{10000} edges from the short and the long cable, in steps of \qty{8}{ns}, after the zero of step 6 is taken away. Every run gives 30 or 31 counts. The fraction of 31 gives the mean, 30.62 counts, or \qty{245.0}{ns}. The scatter of single runs is half a count, and the mean of \num{10000} runs has an error of 0.005 count, \qty{0.04}{ns}.
:::

::: example ex:gal-lab-speed (The speed from the counts)
*Problem.* The long cable is \qty{50}{m} and the short one \qty{1}{m}. The mean difference of the counts, after the zero is taken away, is 30.62 counts of \qty{8}{ns}. Find the speed of the signal and the dielectric constant of the plastic.

*Solution.* The signal took $30.62 \times \qty{8}{ns} = \qty{245.0}{ns}$ for the extra \qty{49}{m}. The speed is

$$
u = \frac{\qty{49}{m}}{\qty{245.0}{ns}} = \qty{2.00e8}{m/s} = 0.667c .
$$

By @eq:gal-cable-speed, $\kappa = (c/u)^2 = 1.50^2 = 2.25$.

*Check.* The answer is the value of polyethylene, as @ex:gal-cable-delay assumed. A length of \qty{49}{m} known to \qty{5}{cm} limits the speed to one part in a thousand, much more than the error of the counts. In a real run the long cable also rounds the edge, and GP17 then goes high a little late. A delay of a few nanoseconds of this kind makes the speed come out about one percent too low.
:::

@fig:gal-lab-speed sets the result beside other cables. Cables with a foam of polyethylene hold more air, a lower $\kappa$ and a higher speed. In each one the signal is slower than $c$, and @eq:gal-cable-speed gives the speed from the plastic. The signal that moves at $0.667c$ is a wave in matter, and this does not break the rule that nothing outruns light in empty space. @sec:gal-misconceptions comes back to this point.

::: figure fig:gal-lab-speed {fig=r1-01-lab-speed width=0.85 interactive=gal-cable}
The velocity factor $u/c$ against the dielectric constant of the plastic. The curve is @eq:gal-cable-speed, $1/\sqrt{\kappa}$. The square is the simulated result of the lab for RG-58, 0.667 at $\kappa = 2.25$. The circles on the curve mark air, a foam of polyethylene (about 1.5) and PTFE (2.1). In the moving figure, set the length of the cable and its velocity factor, and read the delay and the counts of the board.
:::

::: check chk:gal-cable-lab
1. Why does the lab compare a long and a short cable, and not time one cable from the pin?
2. A delay of 30.25 counts. What fraction of runs give 31 counts?
3. A cable with foam has a velocity factor of 0.80. Find the delay in \qty{50}{m} of it, and its dielectric constant.
:::
