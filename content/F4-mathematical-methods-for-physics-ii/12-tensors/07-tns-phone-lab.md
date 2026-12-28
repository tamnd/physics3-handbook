---
title: "Lab: the inertia of a phone"
---

The phone of the opening can be hung from a shelf in ten minutes. Its own gyroscope times the twists, so the lab needs only thread, tape, a ruler and a drinking straw. It tests the claim of @sec:tns-inertia: from the periods about the long and the short edge, and the angle of the diagonal, the rule $I_{\hat{n}} = n_iI_{ij}n_j$ predicts the period about the diagonal, with no other number.

## Why two threads give the moment

Hang a body of mass $m$ on two upright threads of length $\ell$, a distance $d$ apart, with its centre of mass midway between them. Each thread holds up half the weight. Twist the body by a small angle $\phi$ about the upright line through its centre (@fig:tns-bifilar). The lower end of each thread, a distance $d/2$ from the line, moves sideways by $(d/2)\phi$, and the thread tilts by the angle $(d/2)\phi/\ell$. Its tension, $mg/2$, now has a sideways part $(mg/2)(d/2)\phi/\ell$, at right angles to the radius and against the twist. The two threads give the torque
$$ \tau = -2\times\frac{mg}{2}\,\frac{d\phi}{2\ell}\,\frac{d}{2} = -\frac{mgd^2}{4\ell}\,\phi . $$
With $I\ddot{\phi} = \tau$, this is the equation of a spring, with the angular frequency $\sqrt{mgd^2/(4I\ell)}$ and the period
$$ T = \frac{4\pi}{d}\sqrt{\frac{I\ell}{mg}} , \qquad I = \frac{mgd^2}{16\pi^2\ell}\,T^2 . $$ {#eq:tns-bifilar}
This is the formula of the opening. The moment about the upright line goes as the square of the period.

::: figure fig:tns-bifilar {fig=f4-12-bifilar width=1}
Why the body on two threads twists back. (a) From above: the body twisted by $\phi$ about the upright line through its centre. The lower end of each thread, $d/2$ from the line, has moved by $(d/2)\phi$. (b) From the side, one thread of length $\ell$, tilted by $(d/2)\phi/\ell$. Its tension $mg/2$ has a sideways part $(mg/2)(d/2)\phi/\ell$ (accent), which pulls the body back.
:::

The lab rests on one more step. Keep the same threads, the same spacing and the same phone. Then $m$, $g$, $d$ and $\ell$ are the same for every way of hanging, and $I$ goes as $T^2$ with the same factor. The rule for the diagonal, $I_{\hat{n}} = I_1\cos^2\theta + I_2\sin^2\theta$, becomes a rule for the periods:
$$ T_{\hat{n}}^2 = T_1^2\cos^2\theta + T_2^2\sin^2\theta . $$ {#eq:tns-lab-periods}
The test needs no scale and no tape measure, only three periods and the angle $\theta$ between the diagonal and the long edge. A thin plate has $I_3 = I_1 + I_2$ as well, so a second test is $T_3^2 = T_1^2 + T_2^2$.

## Hanging the phone

The threads must hang the phone so that the line about which it twists is the line you want. The phone settles with its centre of mass under the midpoint of the two points where the threads hold it, so those points must sit at equal distances, \qty{3.0}{cm}, on either side of the line. Each way of hanging has its own trap (@fig:tns-lab-setup).

With the long edge upright, tape the threads to the top end of the phone, \qty{3.0}{cm} each side of its middle. The phone is \qty{71.6}{mm} wide, so each tape sits \qty{5.8}{mm} from a side, on the curve of the corner. Tape the threads to the end itself, halfway through the thickness, and not to the back. On the back they would hold the phone \qty{3.9}{mm} behind its middle plane, and it would hang tilted by $3.0^\circ$. That tilt brings in a little of $I_3$ and raises the moment by \qty{1.2}{\%}. With the short edge upright, tape the threads to the long top edge in the same way. Lying flat, tape them to the back, \qty{3.0}{cm} each side of the centre along the long edge.

For the diagonal the threads cannot hold the phone directly. Points on the two edges near the corner that are \qty{6.0}{cm} apart at the same height are \qty{1.1}{cm} and \qty{4.9}{cm} from the upright line, not \qty{3.0}{cm} each. So tape a piece of drinking straw \qty{7}{cm} long across the corner by its middle, at right angles to the diagonal of the face and halfway through the thickness, and tie the threads to it \qty{3.0}{cm} each side of the corner. The phone then hangs from its corner with the line from the corner through its centre of mass upright. For a uniform box that line is the diagonal, $25.9^\circ$ from the long edge. A real phone has its battery, its camera and its frame placed unevenly, so its centre of mass sits a few millimetres from the middle, and the line is a little off the diagonal. The lab measures the angle instead of trusting the box.

The angle matters more here than anywhere else. Near a principal axis a small tilt changes the moment only as the square of the tilt: a phone hanging with its long edge $1.5^\circ$ off the upright has its moment raised by only \qty{0.2}{\%}. Near the diagonal the moment changes in proportion to the tilt, by $(I_2 - I_1)\sin 2\theta$ for each radian, which is \qty{2.7}{\%} of the moment for each degree. The phone itself gives the angle. The upright line of the twist has the components $\cos\theta$ along the long edge and $\sin\theta$ along the short edge, and so has the spin. The gyroscope reads the spin about the long edge as its $y$ axis and about the short edge as its $x$ axis [@phyphox-sensors], so the ratio of the two swings it records is $\tan\theta$, which is $0.485$ for the box.

The straw and the tape add almost nothing. A straw of about half a gram for \qty{21}{cm} gives a piece of about \qty{0.17}{g}, with the moment \qty{6.9e-8}{kg m^2} about its middle, \qty{0.06}{\%} of the moment about the diagonal. Two pieces of tape of about \qty{0.1}{g}, \qty{3.0}{cm} from the line, add \qty{1.8e-7}{kg m^2}, \qty{0.24}{\%} of the smallest moment.

::: figure fig:tns-lab-setup {fig=f4-12-lab-setup width=1}
The set-up of the lab. (a) A ruler held flat on a shelf under books, with two threads tied \qty{6.0}{cm} apart and hanging \qty{50}{cm} (drawn shorter). The phone hangs with its long edge upright, the threads taped to its top end \qty{3.0}{cm} each side of the middle. (b) Seen from the side: the threads taped halfway through the thickness, so the phone hangs straight. (c) For the diagonal, a piece of straw \qty{7}{cm} long taped across the corner at right angles to the diagonal, with the threads tied \qty{3.0}{cm} each side. The angle $\theta$ between the long edge and the threads is about $26^\circ$. The axes $x$ and $y$ of the gyroscope lie along the short and the long edge.
:::

## The lab

::: lab lab:tns-phone-inertia (The inertia of a phone) {kind=home kit=phone}
*Goal.* Measure the periods of a phone twisting on two threads about its long edge, its short edge, the normal of its face and the diagonal of its face. Test $T_3^2 = T_1^2 + T_2^2$, and test the rule for the moment about the diagonal, @eq:tns-lab-periods.

*Kit.* A phone with the free app phyphox [@staacks2018], and its case taken off. Strong thread, such as button thread, about \qty{1.5}{m}. Clear tape. A wooden ruler, two heavy books and a shelf or a table edge. A plastic drinking straw. A tape measure, and a cushion or a bed to put under the phone.

*Set-up.* Tie the two threads to the ruler \qty{6.0}{cm} apart, measured to the millimetre, and lay the ruler on the shelf so that the threads hang clear of its edge. Hold the ruler down with the books. Put the cushion on the floor under the threads. In phyphox open the gyroscope (rotation rate), which shows the spin about the axes $x$, $y$ and $z$ of the phone against time.

*Steps.*

1. Before you start, write down your prediction for the period about the diagonal, from $T_1 = \qty{0.98}{s}$ and $T_2 = \qty{2.02}{s}$ of the opening, or from your own guess.
2. Tape the threads to the top end of the phone, as in @fig:tns-lab-setup, so that each hangs \qty{50}{cm} from the ruler to the tape. The two lengths should agree to a few millimetres. Check from the front and the side that the long edge hangs upright.
3. Start the recording. Hold the bottom of the phone between two fingers, turn it by about $10^\circ$, so that a corner moves by about \qty{6}{mm}, and let go without a push to the side. If the phone also swings like a pendulum, which takes \qty{1.4}{s} to \qty{1.5}{s}, stop it and start again.
4. Record for about \qty{20}{s}. On the graph of the spin about $y$, read the times of the first and the eleventh peak, and divide the difference by 10. This is $T_1$. Check it with a stopwatch over 10 swings.
5. Hang the phone by its long top edge, and read $T_2$ from the spin about $x$. Hang it flat, back up, and read $T_3$ from the spin about $z$.
6. Tape the straw across a corner and tie the threads to it. Record as before. Read $T_{\hat{n}}$ from the spin about $y$, and read the heights of a few peaks of the spin about $x$ and about $y$. Their ratio is $\tan\theta$.
7. Find $\theta$, and predict $T_{\hat{n}}$ from your $T_1$, $T_2$ and @eq:tns-lab-periods. Compare it with the measured $T_{\hat{n}}$, and with the mean $(T_1 + T_2)/2$.
8. Compare $T_3^2$ with $T_1^2 + T_2^2$. If you have a kitchen scale, weigh the phone and find $I_1$, $I_2$ and $I_3$ from @eq:tns-bifilar.

::: safety
Tape each thread with two crossed pieces, and keep the cushion under the phone at every step. Do not hang a phone that is charging, and keep the threads away from small children.
:::
:::

## What to expect

This page has no measured data set. For the uniform box of the opening the periods are \qty{0.983}{s}, \qty{2.017}{s}, \qty{2.239}{s} and, about the diagonal, \qty{1.248}{s}, and the gyroscope shows the spin about $x$ at $0.485$ times the spin about $y$ (@fig:tns-lab-expect). @eq:tns-lab-periods gives $\sqrt{0.8095\times 0.983^2 + 0.1905\times 2.017^2} = \qty{1.248}{s}$, while the mean of $T_1$ and $T_2$ is \qty{1.500}{s}, \qty{20}{\%} longer. The thin-plate test gives $T_1^2 + T_2^2 = \qty{5.04}{s^2}$ against $T_3^2 = \qty{5.01}{s^2}$. They differ by \qty{0.45}{\%}, because a box \qty{7.8}{mm} thick has $I_1 + I_2 = I_3 + mc^2/6$.

Your phone will give other periods, a few per cent from these, because its mass is not spread evenly. What should agree is your measured $T_{\hat{n}}$ and the prediction from your own $T_1$, $T_2$ and $\theta$. Read from the peaks of a gyroscope record, each period is good to about \qty{0.3}{\%}. A ratio of the swings read to \qty{2}{\%} gives $\theta$ to $0.45^\circ$, and the predicted $T_{\hat{n}}$ to about \qty{0.6}{\%}. A stopwatch over 10 swings is good to about \qty{0.2}{s}, \qty{1.6}{\%} of $T_{\hat{n}}$, still far less than the \qty{20}{\%} between the rule and the mean.

::: figure fig:tns-lab-expect {fig=f4-12-lab-expect width=1}
What the lab should give for a uniform box like the phone of the opening. (a) The gyroscope record when the phone hangs by a corner: the spin about $y$ and, $0.485$ times as large, the spin about $x$, both with the period \qty{1.248}{s}. (b) The period against the angle $\theta$ between the upright line and the long edge, from @eq:tns-lab-periods (accent), with the long edge, the diagonal and the short edge (dots). The mean of the two edges, \qty{1.500}{s}, is marked at the diagonal (open circle).
:::

## What the lab shows

Steps 4 and 5 give three periods, and step 8 turns them into moments, so far only measurements. Step 7 is the test. The period about the diagonal is not between the two others in proportion to the angle, but much nearer the short one, because the weights in @eq:tns-moment-axis are the squares of the cosines. A miss of more than about \qty{1}{\%} after the angle has been measured suggests that the principal axes of your phone are turned a little from its edges, so that $I_{12}$ is not zero in the axes of the edges. Hang the phone from the other top corner: the angle changes sign, and the difference of the two periods measures $I_{12}$ (@exr:tns-other-corner). The test of step 8 checks that the phone is a thin plate, and it passes whatever the spread of the mass, since $I_3 = I_1 + I_2$ holds for any thin flat body.

::: check chk:tns-phone-lab
1. With the threads \qty{12.0}{cm} apart instead of \qty{6.0}{cm}, what would the period about the long edge be?
2. Why does the lab not need the mass of the phone to test the rule for the diagonal?
3. The phone hangs from a corner, and the gyroscope shows the spin about $x$ at $0.50$ times the spin about $y$. What is $\theta$?
:::
