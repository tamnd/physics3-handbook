---
title: "Lab: two coupled pendulums"
---

The bottles of the opening are the cheapest coupled oscillators that you can build. In this lab you hang two bottles of water from a slack cord between two chairs, film them with a phone, and measure the beat period for five couplings. You change the coupling by moving the two threads along the cord. You also start each normal mode by itself and time it, and compare the beat period with $2\pi/(\omega_2 - \omega_1)$ from @eq:cpl-beat-period. A short model of the cord predicts both mode frequencies from a tape measure. The tables and the graphs of this lab show simulated readings, not a measurement. @fig:cpl-lab-setup shows the set-up.

::: figure fig:cpl-lab-setup {fig=m2-04-lab-setup width=1}
The set-up, to scale, for the run with $d = \qty{0.50}{m}$. (a) From the front. The cord is tied to the two chairs at points $D = \qty{1.20}{m}$ apart, the knots of the threads are $d$ apart, and each knot hangs $h$ below the line between the ties. Each bottle hangs $L$ below its knot and swings toward you and away from you. (b) From above. The phone films both swings from one side, at about $45^\circ$ to the cord.
:::

## A model of the cord

@sec:cpl-equations said that the slack string acts as a coupling spring. This section finds the strength of the coupling for a cord. When a bottle swings, it pulls its knot to the side, and the cord pulls the knot back. The knot has almost no mass, so the forces on it add to zero at each instant.

::: derivation der:cpl-lab-cord (The modes of two bottles on a cord)
Let $x_1$ and $x_2$ be the sideways displacements of the bottles, each of mass $m$, and $u_1$ and $u_2$ those of the knots, across the plane of the cord. The thread of bottle 1 has the length $L$ and the tension $mg$. So it pulls its knot sideways with the force $mg(x_1 - u_1)/L$, and the bottle back with the same force. The outer part of the cord carries the weight $mg$ at the knot and drops by $h$ along its length. It pulls the knot back with the force $mg\,u_1/h$, as a pendulum of length $h$ would. The middle part of the cord is horizontal, with the tension $H = mg(D - d)/(2h)$, and it pulls the knot with the force $H(u_1 - u_2)/d$.

In mode 1, $u_1 = u_2$, and the middle part does not pull. The balance of the forces on the knot, $mg(x_1 - u_1)/L = mg\,u_1/h$, gives $u_1 = hx_1/(L + h)$. Then the force on the bottle is $-mg\,x_1/(L + h)$: the bottle swings as a pendulum of length $L + h$. In mode 2, $u_1 = -u_2$, and the middle part pulls with $2Hu_1/d$. The cord then pulls the knot back with $mg\,u_1/h + mg\,u_1(D - d)/(hd) = mg\,u_1D/(hd)$. The knot acts as a pendulum of length $hd/D$, and the bottle as one of length $L + hd/D$. So
$$ \omega_1 = \sqrt{\frac{g}{L + h}}, \qquad \omega_2 = \sqrt{\frac{g}{L + hd/D}}, \qquad \varepsilon = \frac{\omega_2^2 - \omega_1^2}{2\omega_1^2} = \frac{(D - d)\,h}{2(LD + hd)} . $$ {#eq:cpl-lab-modes}
:::

The last formula follows from $k = m\omega_1^2$ and $k + 2k_\mathrm{c} = m\omega_2^2$. The mass of the bottles drops out: a heavier bottle pulls the cord tighter by the same factor. The [sag]{.idx key="sag of a cord"} $h$ sets the coupling. A tight cord, with a small $h$, gives a weak coupling, and a cord with no sag gives none, because its knots cannot move. Moving the knots apart makes $D - d$ smaller, and on a cord of fixed length it makes $h$ smaller as well, so the coupling falls fast. The model leaves out the mass of the cord, the size of the bottles and the drag of the air. The symbols $u_1$, $u_2$, $H$, $D$, $d$, $h$ and $S$ are local to this lab.

On a cord that does not stretch, the sag follows from the lengths. Let the cord have the length $S$ between the ties. Each outer part of the cord has the length $(S - d)/2$ and spans $(D - d)/2$, so $h = \sqrt{((S - d)/2)^2 - ((D - d)/2)^2}$. For the run of @fig:cpl-lab-setup, with $L = \qty{0.50}{m}$, $D = \qty{1.20}{m}$, $S = \qty{1.22}{m}$ and $d = \qty{0.50}{m}$, this gives $h = \sqrt{0.36^2 - 0.35^2}\ \mathrm{m} = \qty{8.43}{cm}$. With $g = \qty{9.81}{m/s^2}$, @eq:cpl-lab-modes then gives $\omega_1 = \qty{4.098}{rad/s}$, $\omega_2 = \qty{4.282}{rad/s}$ and $\varepsilon = 0.046$. @eq:cpl-beat-period gives $T_\mathrm{b} = \qty{34.1}{s}$, about 23 swings.

::: lab lab:cpl-coupled-pendulums (Two coupled pendulums) {kind=home kit=phone}
*Goal.* Measure the frequencies of the two normal modes and the beat period of two bottles on a cord, for five distances $d$ between the threads. Compare the beat period with $2\pi/(\omega_2 - \omega_1)$ from the modes and with the model @eq:cpl-lab-modes.

*Kit.* Two plastic bottles of \qty{0.5}{L} with caps, filled to the top with water so that no air moves inside. A [kitchen scale]{.idx}. About \qty{1.6}{m} of braided cord for \qty{20}{kg} or more, and \qty{1.5}{m} of strong thread or fishing line. Two chairs with backs of the same height, near \qty{1}{m}, and a pile of books of at least \qty{5}{kg} for each seat. A tape measure. A ruler or a stick of about \qty{60}{cm}. A phone that films at 30 frames per second, and a stand or a pile of books for it. The free program [Tracker]{.idx} on a computer, or a video player that steps frame by frame. A bag of \qty{5}{kg}, for example of rice, to test the cord.

*Set-up.*

1. Weigh the two bottles. Add or pour out water until their masses agree within \qty{5}{g}, and close the caps tightly.
2. Put the chairs back to back, with the top bars of their backs \qty{1.20}{m} apart, and put the books on the seats. The cord pulls each chair inward with up to \qty{26}{N}, the weight of \qty{2.6}{kg}.
3. Tie the cord to the two top bars, with about \qty{2}{cm} more cord between the ties than their distance $D$. Measure $D$ between the two knots on the bars.
4. Hang the bag of \qty{5}{kg} from the middle of the cord for one minute, and check the knots and the chairs. Take the bag off.
5. Tie a thread to the neck of each bottle. Tie the other end to the cord with a [clove hitch]{.idx}, a knot that slides along the cord when you push it and holds under the weight of the bottle.
6. Make the length $L$ from the cord to the middle of each bottle \qty{0.50}{m}. The two lengths must agree within \qty{2}{mm}. A difference of \qty{1}{cm} tunes the bottles apart by 1 percent, as much as the weakest coupling, and then the energy no longer passes fully (@sec:cpl-examples).
7. Put the phone on its stand about \qty{1.5}{m} from the middle of the cord, at the height of the bottles. It must see the cord at about $45^\circ$ and both bottles side by side, as in @fig:cpl-lab-setup (b). The times need no scale, so the angle does not matter.

*Method.*

1. Slide the knots to $d = \qty{0.20}{m}$, at equal distances from the middle. Wait until the bottles hang still. Measure the height above the floor of each tie and of each knot. The sag $h$ is the difference, the mean of the two knots.
2. Mode 1. Start the video. Hold the stick across both threads, a little above the bottles, and pull both bottles \qty{5}{cm} toward you. Pull the stick quickly down and away. Film for 25 swings. If one bottle swings more and more and the other less and less, the start was not even: start again.
3. Mode 2. Pull bottle 1 toward you and push bottle 2 away from you, each by \qty{5}{cm}, one in each hand, and let both go at the same instant. Film for 25 swings, with the same test.
4. Beats. Hold bottle 2 still. Pull bottle 1 \qty{8}{cm} toward you and let it go, and then let go of bottle 2 without a push. Film until bottle 1 has come to rest three times, or two times if the beat period is longer than \qty{40}{s}.
5. Repeat steps 1 to 4 for $d = 0.35$, 0.50, 0.65 and \qty{0.80}{m}.
6. In Tracker, mark each bottle at its cap. For each pure mode, read the time $t_{20}$ of 20 full swings, from one maximum to the twentieth maximum after it. For the beats, read the times at which bottle 1 is at rest, the middles of its quiet parts.

*Analysis.*

1. Find $\omega_1 = 2\pi \cdot 20/t_{20}$ for mode 1, and $\omega_2$ in the same way for mode 2.
2. Find $T_\mathrm{b}$ from the first and the last time of rest of bottle 1, divided by the number of beat periods between them.
3. Find $2\pi/(\omega_2 - \omega_1)$, and the model values of $\omega_1$, $\omega_2$ and $T_\mathrm{b}$ from @eq:cpl-lab-modes with your $L$, $D$, $d$ and $h$.
4. Plot $T_\mathrm{b}$ against $d$ with the model, and $T_\mathrm{b}$ against $2\pi/(\omega_2 - \omega_1)$ with the line where the two are equal.

::: safety
Weigh down both chairs before you tie the cord, and test the cord with the bag before you hang the bottles. Do not stand or lean on the chairs. Check that the caps are tight, and keep the phone and the computer out of the path of the bottles and away from spilt water. A cord at the height of your waist is hard to see: keep other people and pets away during the runs, and take the cord down when you finish.
:::
:::

## The readings

*Simulated readings.* The table gives simulated readings for the five runs, not a measurement. The program of the data set `cpl-coupled-pendulums` computed them from @eq:cpl-lab-modes, with $L = \qty{0.50}{m}$, $D = \qty{1.20}{m}$, $S = \qty{1.22}{m}$, $g = \qty{9.81}{m/s^2}$ and the sag of the cord that does not stretch, with no rounding. It added a [random error]{.idx key="error!random"} of \qty{1.5}{mm} to each sag, one of \qty{0.03}{s} to each time of 20 swings, and one of \qty{0.5}{s} to each time of rest. A real run should take their place, and the doubts of the chapter ask for one. Make your own runs and use your own numbers.

| $d$ (m) | $h$ (cm) | $t_{20}$, mode 1 (s) | $t_{20}$, mode 2 (s) | times of rest of bottle 1 (s) |
| --- | --- | --- | --- | --- |
| 0.20 | 10.1 | 31.10 | 28.83 | 10.1, 30.4, 50.0, 70.5 |
| 0.35 | 9.1 | 30.89 | 29.11 | 12.4, 38.2, 63.9, 89.6 |
| 0.50 | 8.5 | 30.73 | 29.38 | 16.3, 51.3, 85.0, 119.2 |
| 0.65 | 7.7 | 30.41 | 29.44 | 24.5, 72.9, 121.1 |
| 0.80 | 6.3 | 30.11 | 29.56 | 38.5, 116.1, 194.3 |

@fig:cpl-lab-frame shows a frame of the video of the beats for $d = \qty{0.50}{m}$, and @fig:cpl-lab-traces the two tracks of that run. Bottle 1 comes to rest after 16, 51, 85 and \qty{119}{s}, and between these times it swings with an amplitude that grows and falls. Bottle 2 is at rest when bottle 1 swings most.

::: figure fig:cpl-lab-frame {fig=m2-04-lab-frame width=0.8}
A frame of the video of the beats for $d = \qty{0.50}{m}$, drawn from the simulated run, at $t = \qty{4}{s}$. The phone looks at the cord at $45^\circ$, so the two swings are seen at an angle. The dots behind each cap are its positions in the frames before, as Tracker shows them: bottle 1 swings over a wide arc, and bottle 2 over a narrow one.
:::

::: figure fig:cpl-lab-traces {fig=m2-04-lab-traces width=1}
The tracks of the beats for $d = \qty{0.50}{m}$: simulated, not a measurement. (a) Bottle 1. (b) Bottle 2. The positions are in the units of the picture, since only the times are used. The marks on the time axis are the four times of rest of bottle 1 in the table. The swings shrink a little over two minutes, because the air takes energy away.
:::

## The analysis

The analysis gives this table. The numbers in brackets are the uncertainties in the last digits. A time of 20 swings is good to \qty{0.03}{s}, one frame of the video, so each $\omega$ is good to 0.1 percent. A time of rest is good to about \qty{0.5}{s}, a third of a swing, because the amplitude of bottle 1 changes slowly near its zero. The model values carry the uncertainty of $h$, \qty{1.5}{mm}.

| $d$ (m) | $\omega_1$ (rad/s) | $\omega_2$ (rad/s) | $T_\mathrm{b}$ (s) | $2\pi/(\omega_2 - \omega_1)$ (s) | model $T_\mathrm{b}$ (s) |
| --- | --- | --- | --- | --- | --- |
| 0.20 | 4.041 | 4.359 | 20.1(2) | 19.7(3) | 19.8(2) |
| 0.35 | 4.068 | 4.317 | 25.7(2) | 25.3(6) | 25.9(4) |
| 0.50 | 4.089 | 4.277 | 34.3(2) | 33.4(10) | 33.9(5) |
| 0.65 | 4.132 | 4.268 | 48.3(4) | 46.1(20) | 47.5(8) |
| 0.80 | 4.173 | 4.251 | 77.9(4) | 80.9(61) | 78.4(16) |

The measured $\omega_1$ agrees with $\sqrt{g/(L + h)}$ within 0.2 percent in all five runs, so mode 1 is a pendulum of length $L + h$. In every run the three columns of the beat period differ by about one [combined uncertainty]{.idx key="uncertainty!combined"} or less (@fig:cpl-lab-results). The beat period grows from \qty{20}{s} to \qty{78}{s} as the knots move apart, and the coupling ratio of the model falls from 0.081 to 0.020. Every run shows the full transfer: bottle 1 comes to rest each time, even at the weakest coupling.

::: figure fig:cpl-lab-results {fig=m2-04-lab-results width=1}
The results of the simulated runs, not a measurement. (a) The beat period against the distance $d$ between the threads. The line is the model @eq:cpl-lab-modes for the cord of length $S = \qty{1.22}{m}$. (b) The beat period from the times of rest against $2\pi/(\omega_2 - \omega_1)$ from the two pure modes. The dashed line marks equal values. The error bars of (b) grow fast to the right.
:::

The two methods do not have the same precision. The pure modes give $\omega_2 - \omega_1$ as the difference of two close numbers. At $d = \qty{0.80}{m}$ the two frequencies differ by less than 2 percent, so an error of 0.1 percent in each becomes an error of 8 percent in the difference. The beats measure the difference directly, and the weaker the coupling, the longer the time to measure it. So the beat period is the better measurement of a weak coupling. This is also why a musician tunes by beats and not by comparing two pitches (@ex:cpl-guitar).

## The uncertainty

The model has three errors that the simulated readings do not show. A real bottle is not a point. Its height of about \qty{20}{cm} makes it swing as a pendulum about \qty{7}{mm} longer than $L$, so both frequencies are about 0.6 percent lower than the model. The ratio $\varepsilon$ hardly changes. A real cord stretches when you move the knots, so measure $h$ in each run and do not compute it from the length of the cord. The two threads always differ a little in length. If bottle 1 does not come fully to rest, the two bottles are tuned apart: compare $\omega_1$ for each bottle with the other one held still, and shorten the longer thread.

*Your record.* Make the two tables and the two graphs. If $T_\mathrm{b}$ from the times of rest and $2\pi/(\omega_2 - \omega_1)$ disagree by more than their uncertainties, check the starts of the pure modes. A start that is not pure shows a slow change of the amplitudes in the video, and its two times of 20 swings then mix the two frequencies.

*One phone and no computer.* Put the phone in a zipped bag and hang it in place of bottle 2. Add water to bottle 1 or pour some out, until the bottle and the bag with the phone have the same mass. Record the acceleration with [phyphox]{.idx}. The size of the swings of the phone rises and falls on the graph with the beat period, and you read the times of rest of the phone from the graph. Start the bottle, not the phone.
