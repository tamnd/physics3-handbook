---
title: "Lab: two pipes that share a sound"
---

You cannot put an electron into two wells on your kitchen table. But you can put a sound into two pipes. A closed pipe has separate resonances, as a well has levels. Join two equal pipes through a small hole, and each resonance becomes a pair. The larger the hole, the wider the pair.

::: lab lab:sst-double-pipe (Two pipes and a hole) {kind=home kit=phone}
*Goal.* Measure the lowest resonance of one closed pipe. Then join two pipes through a hole and measure the pair of resonances, for three sizes of the hole. Find which of the two depends on the hole.

*Kit.* A plastic drainpipe with an outer diameter of $\qty{40}{mm}$; the inner diameter is then about $\qty{36}{mm}$. Five wide steel washers with an outer diameter of $\qty{40}{mm}$: two with a hole of $\qty{6.4}{mm}$, one with $\qty{8.4}{mm}$ and two with $\qty{10.5}{mm}$. These are sold for screws of 6, 8 and $\qty{10}{mm}$. Modelling clay, strong adhesive tape, a saw, sandpaper, a tape measure and a strip of stiff card. A wired earphone of the kind that ends in a small rubber tip. Two phones with the free app phyphox. One plays the tone through the earphone, with the "tone generator". The other measures the sound, with "audio amplitude".

The washers must be of steel. A disc of card would swing with the sound like the skin of a drum, and it would couple the pipes by itself.

*Make the pipes.*

1. An adult saws two pieces of $\qty{300}{mm}$ from the pipe. Both cuts must be square. Sand the edges until the two pieces have the same length to $\qty{1}{mm}$.
2. Take a washer with the $\qty{10.5}{mm}$ hole. Put the tip of the earphone into the hole and seal it all round with clay. Tape the washer to one end of the first pipe, with no gap.
3. Take a washer with the $\qty{6.4}{mm}$ hole for the microphone. Lay a ring of clay around its hole and press the lower edge of the second phone on it, with the microphone over the hole. No air may pass between.

*One pipe.*

4. Tape the washer with the microphone to the free end of the first pipe. Now you have one closed pipe, with a sound source at one end and an ear at the other.
5. Set the tone to $\qty{500}{Hz}$, at a low volume. Raise it in steps of $\qty{10}{Hz}$ up to $\qty{800}{Hz}$. At each step wait two seconds and write down the level in decibels.
6. Go back to the loudest place and repeat it in steps of $\qty{2}{Hz}$. Note the frequency of the peak.

*Two pipes.*

7. Take the microphone washer off and tape it to one end of the second pipe. Lay both pipes in a line on the strip of card, with the washer with the $\qty{8.4}{mm}$ hole between them, @fig:sst-lab-setup. Wrap tape around the joint.
8. Repeat steps 5 and 6. This time look for two peaks.
9. Change the washer in the middle for the one with the $\qty{6.4}{mm}$ hole, and then for the one with the $\qty{10.5}{mm}$ hole. Leave everything else as it is.
10. At the end, close the hole in the middle with clay and measure once more. The microphone should now hear almost nothing.

::: figure fig:sst-lab-setup {fig=q2-02-lab-setup width=1}
The lab from the side, cut open. The earphone sits in the washer on the left, and the microphone of the phone listens at the hole on the right. The washer in the middle has the hole that joins the two pipes.
:::

::: safety
Sawn plastic and new washers have sharp edges, so sand them. An adult does the sawing, with the pipe held in a clamp. Never put the earphone into your ear while the tone runs: a volume that is right for the pipe can be far too loud there. Keep the volume low, because a steady tone also disturbs other people and animals.
:::
:::

## What you should see

One pipe has one peak between 500 and $\qty{800}{Hz}$, near $\qty{572}{Hz}$. Half a wave of sound fits between its closed ends. The pressure is large at both ends, with opposite signs, and zero in the middle.

Two pipes have two peaks, @fig:sst-lab-peaks. One of them stays at the old place, whatever the hole. The other lies higher, and it climbs when the hole gets larger.

::: figure fig:sst-lab-peaks {fig=q2-02-lab-peaks width=1}
The level at the microphone against the frequency, simulated: one pipe, and two pipes joined through holes of 6.4, 8.4 and $\qty{10.5}{mm}$. Each curve is shifted down by $\qty{20}{dB}$ from the one above it.
:::

The two patterns of the pressure explain this (@fig:sst-lab-modes). In the first one, the pressure is the same on both sides of the washer at every moment. Nothing pushes air through the hole, so the hole might as well be closed. In the second one, the pressure is high on one side when it is low on the other. Air rushes to and fro through the hole. The air at the washer can now move, so each pipe holds a little more than half a wave. The wave is shorter, and the frequency is higher.

::: figure fig:sst-lab-modes {fig=q2-02-lab-modes width=1}
The pressure along the two pipes in the two resonances, at the moment of the largest pressure. (a) The even pattern: equal pressures at the washer. (b) The odd pattern: opposite pressures, and air flows through the hole.
:::

These are the even and the odd state of a double well. One thing differs. The wall of a finite well lets the wave in, so both levels move when the wells come close. The steel washer lets nothing in, and here only the odd partner moves.

## The analysis

*Simulated readings.* The numbers in @tbl:sst-lab come from a computer model of the lab, not from a measurement. The model has pipes of $\qty{300}{mm}$ with an inner diameter of $\qty{36.4}{mm}$, washers $\qty{1.5}{mm}$ thick, and air at $\qty{20}{\degreeCelsius}$. Use your own readings in the same way.

| Hole (mm) | Lower peak (Hz) | Upper peak (Hz) | Splitting (Hz) | Splitting by @eq:sst-lab-hole (Hz) |
| --- | --- | --- | --- | --- |
| one pipe | 572 | | | |
| 6.4 | 572 | 698 | 126 | 113 |
| 8.4 | 571 | 732 | 161 | 138 |
| 10.5 | 572 | 760 | 188 | 159 |

: Simulated readings of the lab, to $\qty{2}{Hz}$, and the splitting from the simple theory. {#tbl:sst-lab}

*The lower peak.* For half a wave in a length $L$ the frequency is $f = v/(2L)$. With the speed of sound $v = \qty{343}{m/s}$ and $L = \qty{0.300}{m}$ this is $\qty{572}{Hz}$. If your pipe gives another value, compute the length that belongs to it. A few millimetres are normal, because the earphone and the clay change the space at the ends.

*The upper peak.* The hole holds a small plug of air. It moves as one mass, pushed by the pressures on its two sides.

::: derivation der:sst-lab-hole (The plug of air in the hole)
Let $A$ be the area of the hole and $S$ the cross-section of the pipe. In the pipe the pressure of the odd pattern is $p_0\cos kx$, with $x$ from the far closed end. At the washer it is $p_0\cos kL$ on one side and $-p_0\cos kL$ on the other. By Newton's second law the speed $u$ of the air in the pipe obeys $\rho\,\partial u/\partial t = -\partial p/\partial x$, so at the washer
$$ \rho\,\frac{\partial u}{\partial t} = kp_0\sin kL . $$
The plug has the length $l$ and the speed $w$. It is pushed by twice the pressure: $\rho l\,\partial w/\partial t = 2p_0\cos kL$. All the air that arrives in the pipe must go through the hole, so $uS = wA$. Take the time derivative and put in both lines: $kS\sin kL = (2A/l)\cos kL$.
:::

The upper peak lies at the wave number $k$ that solves
$$ \tan kL = \frac{2A}{klS} . $$ {#eq:sst-lab-hole}
The length $l$ is more than the thickness of the washer, because some air on both sides moves with the plug. M2 found the same at the open end of a pipe (@sec:stw-end-correction). For a hole of the radius $r$ in a wide wall it adds $0.85r$ on each side. For the $\qty{6.4}{mm}$ hole, $l = 1.5 + 1.7 \times 3.2 = \qty{6.9}{mm}$.

You know how to solve such an equation. With no hole the right side is zero, and $kL = \pi$. With a hole $kL$ is a little larger. Start with $k = \pi/L$ on the right side, take the arctangent, add $\pi$, and repeat with the new $k$. After four rounds the $\qty{6.4}{mm}$ hole gives $kL = 3.76$, which is $\qty{685}{Hz}$.

*How good is it?* The theory has the right size and the right order. But its splittings are too small, by 10 percent for the small hole and 15 percent for the large one. That is more than the error of the readings, so something is left out. The value $0.85r$ holds for a hole in a wide wall. In a pipe the air around the hole has less room to take part. The plug is then shorter and lighter, by the factor $1 - 1.25\,r/R$ in the added part, where $R$ is the radius of the pipe. With this correction the theory gives 127, 160 and $\qty{187}{Hz}$.

*If it fails.* The peak of one pipe is low and wide: air leaks at a washer, so press the clay and tape again. Only one peak with two pipes: the hole is blocked with clay, or the two pipes differ in length by more than a few millimetres. The microphone hears the tone at every frequency: it comes through the air of the room, so turn the volume down and put a cushion between the earphone and the phone.

::: check chk:sst-lab
1. You close the hole with clay, and the lower peak stays where it was. What does this tell you about its pattern?
2. What do you expect for a hole as wide as the pipe itself? Compute the two frequencies.
3. A short click goes into the left pipe, with the $\qty{6.4}{mm}$ hole. After what time is most of the sound of this pair in the right pipe?
:::
