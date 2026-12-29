---
title: "Lab: the magnet and the coil"
---

Chapter 2 began with Einstein's magnet and coil (@sec:pst-postulates), and @sec:emr-transform found the rule that joins the two stories. In this lab you make both cases on a table. A small magnet on the end of a stick passes through a coil. In one kind of run you push the magnet through the coil; in the other you slide the coil over the magnet. The board of E1 records the voltage of the coil every millisecond. If only the relative motion counts, the two kinds of run give the same pulse at the same speed.

::: figure fig:emr-lab-setup {fig=r1-11-lab-setup width=1}
The set-up, not to scale. (a) A coil of 300 turns sits halfway along a plastic tube, whose front end is marked with tape. A cylinder magnet is glued to the end of a wooden dowel, with its north pole N at the tip. In run A the tube is taped to the table and you push the dowel. In run B the far end of the dowel is taped to the table and you push the tube along it. In both runs the magnet enters the coil from the front, north pole first. (b) The circuit. Two resistors of \qty{10}{k\ohm} hold the end E of the coil at half the supply, about \qty{2.5}{V}, with a capacitor of \qty{100}{nF} to ground. The end S goes to the input A0 through a resistor of \qty{1}{k\ohm}.
:::

::: lab lab:emr-coil (The magnet and the coil) {kind=home kit=maker}
*Kit.* The board of the maker kit (an Arduino Uno or a compatible board) with its USB cable and a computer. A cylinder magnet of neodymium, grade N42, \qty{10}{mm} across and \qty{10}{mm} long: the magnet of E1, Chapter 10, with the moment \qty{0.80}{A m^2}. A wooden dowel \qty{10}{mm} across and \qty{30}{cm} long, and glue. A plastic tube \qty{20}{cm} long, about \qty{13}{mm} across inside and \qty{16}{mm} outside, in which the dowel slides freely. About \qty{20}{m} of enamelled copper wire \qty{0.15}{mm} thick. Two resistors of \qty{10}{k\ohm}, one of \qty{1}{k\ohm}, a capacitor of \qty{100}{nF}, a breadboard, jumper wires, sticky tape, fine sandpaper and a compass.

*Steps.*

1. Find the north pole of the magnet: it pushes away the end of the compass needle that points north. Glue the magnet to one end of the dowel with its north pole outward, and let the glue set.
2. Mark one end of the tube as the front with a strip of tape. Put two rings of tape round the middle of the tube, \qty{5}{mm} apart. Between them wind 300 turns, about ten layers, always anticlockwise as seen from the front end. Call the end where you start S, and the other end E. Leave \qty{50}{cm} free at each end, twist the two free ends together, and sand the enamel off their last centimetre.
3. Build the circuit of @fig:emr-lab-setup(b). Join the two resistors of \qty{10}{k\ohm} in series from the pin 5V to GND, and the capacitor from their middle to GND. Join E to that middle point, and S to A0 through the resistor of \qty{1}{k\ohm}.
4. Program the board. Each time a character comes from the serial monitor, it reads A0 every millisecond for \qty{3}{s}, and sends each reading as one line at 115200 baud. A reading is a whole number from 0 to 1023, and one step is $\qty{5.00}{V}/1023 = \qty{4.9}{mV}$. With no magnet near, the readings sit near 512, some steps off if the two resistors are not equal. The analysis finds this rest level for each run, so the offset does no harm.
5. Run A. The coil is about \qty{3}{mm} thicker than the tube, so put a strip of card about \qty{2}{mm} thick under each end of the tube, so that the tube does not rock on the coil. Tape the tube flat on the cards. Put the magnet end of the dowel \qty{3}{cm} into the front end of the tube. Send a character. Within a second push the dowel about \qty{14}{cm} in one steady stroke, so that the magnet passes through the coil and stops about \qty{7}{cm} beyond it. Save the 3000 lines in a file.
6. Plot this first run from its file, with a spreadsheet or a short program. The serial plotter shows only some tens of readings at a time, so a run of \qty{3}{s} goes past too fast to see. The readings first dip below the rest level and then rise above it. The paragraph after the lab explains the sign. If the first lobe rises, the coil is wound the other way: swap S and E, and make the first run again.
7. Make ten runs, with strokes from about \qty{0.8}{s} down to about \qty{0.3}{s}. A stroke by hand is fastest near its middle, where the coil sits, so the magnet passes the coil faster than the mean speed of the stroke. That does no harm, since $V_\mathrm{p}$ and $\Delta t_\mathrm{pp}$ both come from the pass through the coil.
8. Run B. Free the tube, and tape the last \qty{5}{cm} of the plain end of the dowel to the table. Slide the front end of the tube \qty{3}{cm} over the magnet. Hold the tube at its rear end with the coil clear of the table, or lay a smooth sheet under it, so that the coil does not rub. Send a character, and push the tube about \qty{14}{cm} toward the tape in one steady stroke. Keep the leads slack, so that they do not pull on the board. Plot the first run of this kind too: it also dips first. Make ten runs with the same range of strokes.

::: safety
Neodymium magnets are strong. Two of them, or a magnet and a steel object, snap together hard: they pinch skin, and the magnets can break into sharp pieces. Keep the magnet away from pacemakers and other medical implants, from bank cards and phones, and from small children, who can swallow it. The board runs from the USB supply at \qty{5}{V}, and the coil makes less than \qty{1.5}{V}. Join nothing else to the circuit, and change the wiring only when the USB cable is out.
:::
:::

The sign follows from Lenz's law (@sec:far-lenz). As the north pole comes in at the front, the emf drives a current that would push it back, so the current would make a north pole at the front face of the coil. Seen from the front, that current goes anticlockwise, from S to E through the coil. Inside a source the current runs from the negative end to the positive end, so E is positive. The input A0 is joined to S, and it reads less than the bias. As the magnet leaves, the current reverses, and A0 reads more than the bias. Run B gives the same order, since the front of the coil again meets the north pole first.

## The analysis

For each run, take the mean $n_0$ of the first 200 readings, before the magnet comes near. Turn each reading $n$ into the voltage $V = (n - n_0) \times \qty{5.00}{V}/1023$. A run is a pulse of two lobes, a dip and a rise. Note the peak voltage $V_\mathrm{p}$, half the difference between the highest and the lowest $V$, and the time $\Delta t_\mathrm{pp}$ between them. Add up the readings of each lobe from the crossing of zero outward, and multiply by \qty{1}{ms}. Take the mean of the two areas: an error in the rest level adds to one lobe and takes the same amount from the other.

Two results come out of the runs. First, by @eq:far-pulse each lobe has the area $N\Phi_0$, where $\Phi_0$ is the flux through one turn with the magnet at the middle of the coil. The area does not depend on the speed, or on which body moves. Second, a pass at twice the speed gives a pulse twice as tall and half as long. So $V_\mathrm{p}\,\Delta t_\mathrm{pp}$ is the same for every run, and a plot of $V_\mathrm{p}$ against $1/\Delta t_\mathrm{pp}$ is a line through the origin. If only the relative motion counts, the runs of both kinds lie on one line, and their areas agree.

The size of the pulse follows from the rule of the fields.

::: example ex:emr-coil-emf (The emf of the coil from the rule of the fields)
*Problem.* The magnet of the lab, of moment $m = \qty{0.80}{A m^2}$, moves at $v = \qty{0.50}{m/s}$ along the axis of the coil, which has $N = 300$ turns of the mean radius $a = \qty{8.9}{mm}$. Treat the magnet as a point dipole and the coil as one circle. (a) The part $B_\rho$ of the field of the magnet along the radius of the coil is largest at the wire when the magnet is $a/2$ before the coil. Find it. (b) Find the electric field at the wire in the frame of the coil, and the emf. (c) Find the area of each lobe.

*Solution.* (a) Seen from the magnet, the wire is at the distance $r = \sqrt{a^2 + a^2/4} = \qty{9.95}{mm}$, at the angle $\theta$ from the axis with $\sin\theta = 2/\sqrt5$ and $\cos\theta = 1/\sqrt5$. The field of a dipole (@eq:bsv-dipole) has the parts $2\cos\theta$ along $\hat{\mathbf{r}}$ and $\sin\theta$ along $\hat{\boldsymbol{\theta}}$, in units of $\mu_0 m/(4\pi r^3)$. Along the radius of the coil, $\hat{\mathbf{r}}$ has the share $\sin\theta$ and $\hat{\boldsymbol{\theta}}$ has the share $\cos\theta$. So $B_\rho = (2\cos\theta\sin\theta + \sin\theta\cos\theta)\,\mu_0 m/(4\pi r^3) = 3\sin\theta\cos\theta\,\mu_0 m/(4\pi r^3)$. With $\sin\theta\cos\theta = 2/5$ and $\mu_0/(4\pi) = 10^{-7}$ in SI units,

$$
B_\rho = \frac{3 \times 0.40 \times 10^{-7} \times 0.80}{(9.95 \times 10^{-3})^3} = \qty{0.0974}{T} .
$$

(b) In the frame of the magnet there is no electric field. The coil moves at $-v$ along the axis relative to the magnet. By @eq:emr-transform-slow the frame of the coil has $\mathbf{E}' = (-\mathbf{v}) \times \mathbf{B}$. The part of $\mathbf{B}$ along the axis gives nothing, and the part along the radius gives a field along the wire:

$$
E' = vB_\rho = 0.50 \times 0.0974 = \qty{0.0487}{V/m} .
$$

The field points along the wire at every point of each turn. The wire has the length $2\pi aN = \qty{16.8}{m}$, so the emf is

$$
\mathcal{E} = 2\pi aN\,vB_\rho = 16.8 \times 0.0487 = \qty{0.82}{V} .
$$

(c) In the plane of the coil the field of the dipole points against $\mathbf{m}$, with the size $\mu_0 m/(4\pi\rho^3)$ at the distance $\rho$ (@eq:mmt-dipole-field). The lines of $\mathbf{B}$ close, so the whole plane has no net flux. The flux inside the circle of radius $a$ equals the flux outside it with the other sign:

$$
\Phi_0 = \int_a^\infty \frac{\mu_0 m}{4\pi\rho^3}\,2\pi\rho\,\mathrm{d}\rho = \frac{\mu_0 m}{2a} = \frac{4\pi \times 10^{-7} \times 0.80}{2 \times 8.9 \times 10^{-3}} = \qty{5.65e-5}{Wb} .
$$

By @eq:far-pulse each lobe has the area $N\Phi_0 = 300 \times \qty{5.65e-5}{Wb} = \qty{16.9}{mV s}$.

*Check.* In the frame of the magnet, case B, there is no electric field. The charges of the wire move at $-v$ through $B_\rho$, and the magnetic force on each, $q(-\mathbf{v}) \times \mathbf{B}$, gives the same \qty{0.0487}{V/m} along the wire. This is @eq:far-motional with $\ell = 2\pi aN$. Both frames give \qty{0.82}{V}.
:::

The point dipole and the single circle are rough here. The magnet is as long as the radius of the coil, and the band of the coil is \qty{5}{mm} wide. So most of the moment and most of the turns are farther apart than the model puts them. A model that spreads the magnet over its length and the turns over the band gives \qty{0.70}{V} at \qty{0.50}{m/s}, and \qty{15.5}{mV s} for each lobe. @fig:emr-lab-runs shows simulated readings from that model.

::: figure fig:emr-lab-runs {fig=r1-11-lab-runs width=1}
Simulated readings, not a measurement. The model spreads the magnet over its length and the 300 turns over ten layers in a band of \qty{5}{mm}. Each reading has a random error of 0.7 step of the input. (a) One run of each kind at \qty{0.51}{m/s}, against the time from the crossing of zero. Both dip to about \qty{-0.7}{V} and rise to about \qty{0.7}{V}, with the peaks \qty{11}{ms} to \qty{12}{ms} before and after the crossing. (b) The peak voltage $V_\mathrm{p}$ against $1/\Delta t_\mathrm{pp}$ for ten runs of each kind, filled when the magnet moves and open when the coil moves. The line through the origin has the slope \qty{16.2}{mV s}. The mean area of a lobe is \qty{15.44}{mV s} with the magnet moving and \qty{15.45}{mV s} with the coil moving.
:::

## What the lab tests

In the simulated readings the areas of the two kinds of run differ by less than one part in a thousand. Your runs will scatter more: the rest level drifts, and the magnet does not pass at the same place across the tube each time. In both kinds of run the dowel lies on the bottom of the tube, so the offset from the axis is about the same. The two mean areas should agree within their uncertainties, $s/\sqrt{10}$ for ten runs with the standard deviation $s$. The scale $\qty{5.00}{V}/1023$ is not exact, since the input compares the voltage with the supply of the board. That error changes both kinds of run by the same factor, so it does not change their ratio.

The speeds of the lab are about $10^{-9}c$, and $\gamma - 1$ is about $10^{-18}$. The lab does not see the factor $\gamma$. It tests the first-order rule $\mathbf{E}' = \mathbf{E} + \mathbf{v} \times \mathbf{B}$, and the fact behind Einstein's start: the coil records only the motion of the magnet relative to it. The factors $\gamma$ of the rule show only at high speed, as in the field of the proton of the LHC in @sec:emr-moving-charge.

::: check chk:emr-coil-lab
1. Why is the area of a lobe the same for a slow pass and a fast one?
2. At \qty{1}{m/s} the pulse has $V_\mathrm{p} \approx \qty{1.4}{V}$ and $\Delta t_\mathrm{pp} \approx \qty{12}{ms}$. The input reads from \qty{0}{V} to \qty{5}{V}, with the rest level at \qty{2.5}{V}, every millisecond. What goes wrong at \qty{2}{m/s}?
3. In run B the magnet is at rest. Which force drives the charges round the coil in its frame, and which field does it in the frame of the coil?
:::
