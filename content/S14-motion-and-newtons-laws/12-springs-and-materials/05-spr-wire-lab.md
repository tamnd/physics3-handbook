---
title: "Lab: a wire under load"
---

The table of @sec:spr-materials gives Young's modulus of nylon. In this lab you measure it yourself, with a fishing line, a high hook and a few bags of water. By @eq:spr-stretch the extension of a line grows in proportion to the load: $\Delta L = (L/EA)\,F$. A graph of the extension against the load is then a straight line through the origin, and its slope is $L/(EA)$. The slope, the length and the area of the line give $E$.

A nylon fishing line works better than a copper wire for this. Copper is about 20 times as stiff as nylon. A copper wire of the same size gives extensions too small for a ruler to read well.

## The lab

::: lab lab:spr-wire-modulus (Young's modulus of a fishing line) {kind=home kit=kitchen}
*Goal.* Measure the extension of a nylon fishing line under one to five bags of water. Test that the extension is proportional to the load, and find Young's modulus of the nylon from the slope of the graph.

*Kit.* About \qty{3}{m} of nylon fishing line, with its diameter and its strength printed on the spool. A strong hook, beam or bar at least \qty{2.7}{m} above the floor. A hook under an open stair, a beam in a high room or the top bar of a swing frame will do. A light bucket with a handle, five bags that seal, and water. A kitchen scale, a ruler, a fine marker, tape and a tape measure. Safety goggles, a cushion and, if you have one, a micrometer screw gauge.

*Set-up.* @fig:spr-lab-setup shows the set-up. Wind one end of the line three times around the hook, and tie it tight. Tie the bucket to the other end, so that it hangs about \qty{10}{cm} above a cushion on the floor. Make a small dot on the line about \qty{2}{m} below the hook, and about \qty{15}{cm} above the handle. Tape the ruler upright to a post, a wall or a stand, with its scale close beside the dot. In a lower room, use a shorter line. With \qty{1.00}{m} from the knot to the dot, every extension is half as large, and the readings are less sure.

::: figure fig:spr-lab-setup {fig=s14-12-lab-setup width=0.9}
The set-up of the lab, seen from the side (not to scale). The line hangs from a hook in a high beam, and the bucket hangs low over a cushion. Read the dot on the line against the ruler on the post beside it.
:::

*Steps.*

1. Before you start, write down your prediction. Will five bags stretch the line five times as far as one bag?
2. Measure the diameter of the line at five places with the micrometer, or read it from the spool.
3. With the empty bucket on, measure the length $L$ from the knot to the dot.
4. Fill each bag with \qty{500}{g} of water on the kitchen scale, and seal it.
5. Wait one minute, then read the dot on the ruler to the nearest millimetre. Keep your eye level with the dot.
6. Lower one bag gently into the bucket. Wait one minute and read the dot again.
7. Repeat step 6 until five bags hang in the bucket.
8. Take the bags out one at a time. Read the dot one minute after each one comes out.
9. Subtract the first reading from each reading. Take the mean of the two extensions for each load.
10. Plot the extension against the load, with error bars. Draw the best line through the origin, and the steepest and least steep lines.

::: safety
Wear safety goggles for the whole lab. The hook must hold far more than the load, so an adult checks it before you start. To fix the hook or the line, climb on a chair only while an adult holds it. A line that snaps whips back fast, so keep your face to the side of the line, never in line with it. Hang the bucket low over the cushion, and keep your feet out from under it. Never load the line past the strength printed on the spool; this lab stays below a fifth of it. Lower each bag into the bucket, never drop it.
:::
:::

Write the prediction down before the first bag goes in. In classes where students wrote a prediction before they saw the result, they learned more than in usual lectures [@sokoloff1997].

## Results

The readings in this section are simulated: a computer made them to show what the lab gives, and your own readings will differ. The computer took a nylon line with $E = \qty{4.0}{GPa}$, a scatter of \qty{0.4}{mm} in each reading of the dot, and readings rounded to the millimetre. It also let the line creep, so that the readings on the way down are \qty{0.8}{mm} larger on average.

The spool gives the diameter \qty{0.60}{mm} and a strength of \qty{15}{kg}. The micrometer reads \qty{0.60}{mm} at all five places, and it reads to \qty{0.01}{mm}. So $d = \qty{0.60}{mm} \pm \qty{0.01}{mm}$, and the area of the cross-section is $A = \pi \times (\qty{0.30e-3}{m})^2 = \qty{2.827e-7}{m^2}$. The length from the knot to the dot is $L = \qty{2.00}{m}$. The knot does not give a sharp end, so this length is sure only to \qty{0.01}{m}.

Is the line safe under the largest load? Five bags and the bucket have a mass of \qty{2.70}{kg}, less than a fifth of the \qty{15}{kg} on the spool. The largest stress is $\qty{2.70}{kg} \times \const{g} / \qty{2.827e-7}{m^2} = \qty{9.4e7}{Pa}$. The strength on the spool gives the breaking stress $\qty{15}{kg} \times \const{g} / \qty{2.827e-7}{m^2} = \qty{5.2e8}{Pa}$.

The table gives each reading as an extension from the first reading, with the empty bucket. The load counts only the weight of the water, $n \times \qty{0.500}{kg} \times \const{g}$ for $n$ bags. The bucket already hung on the line at the first reading. Its weight shifts every reading by the same amount, so it does not change the slope.

| bags in the bucket | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| load $F$ (N) | 0 | 4.905 | 9.810 | 14.715 | 19.620 | 24.525 |
| extension, bags going in (mm) | 0 | 9 | 17 | 26 | 35 | 43 |
| extension, bags coming out (mm) | 1 | 9 | 18 | 27 | 36 | 43 |
| mean extension (mm) | | 9.0 | 17.5 | 26.5 | 35.5 | 43.0 |

Each extension is the difference of two readings, and each reading is sure to about half a millimetre. So each extension is sure to about \qty{1}{mm}, and the error bars of @fig:spr-lab-fit are \qty{1}{mm} long on each side. The five points lie on a straight line through the origin, within their error bars. The best line through the origin has the slope \qty{1.781}{mm/N}. The steepest line through the origin and all the error bars has \qty{1.794}{mm/N}, and the least steep line \qty{1.758}{mm/N}.

::: figure fig:spr-lab-fit {fig=s14-12-lab-fit width=0.9}
The extension of the fishing line against the load (simulated readings), with error bars of \qty{1}{mm}. (a) The whole graph. (b) The top end of the graph, enlarged. The solid line is the best line through the origin. The dashed lines are the steepest and least steep lines through the origin and all the error bars. Check whether every error bar meets the solid line.
:::

The line behaves as a spring with the spring constant $1/\text{slope} = \qty{561}{N/m}$. Its Young's modulus follows from the slope, the length and the area. A product or a quotient of measured values is uncertain by the sum of their percentage uncertainties, at worst. A square counts twice: the area depends on $d^2$, so its percentage uncertainty is twice that of $d$.

::: example ex:spr-lab-modulus (Young's modulus of the line)
The best line in @fig:spr-lab-fit has the slope \qty{1.781}{mm/N}, the steepest line \qty{1.794}{mm/N} and the least steep line \qty{1.758}{mm/N}. The line has $L = \qty{2.00}{m} \pm \qty{0.01}{m}$ and $d = \qty{0.60}{mm} \pm \qty{0.01}{mm}$. Find $E$ with its uncertainty.

Inputs: slope \qty{1.781e-3}{m/N}, $L = \qty{2.00}{m}$, $A = \qty{2.827e-7}{m^2}$.

Estimate: the area is about \qty{3e-7}{m^2} and the slope about \qty{2e-3}{m/N}. Their product is about \qty{6e-10}{m^3/N}, and $\qty{2}{m}$ divided by it is about \qty{3e9}{Pa}, a few gigapascals.

By @eq:spr-stretch the slope is $L/(EA)$, so
$$ E = \frac{L}{A \times \text{slope}} = \frac{\qty{2.00}{m}}{\qty{2.827e-7}{m^2} \times \qty{1.781e-3}{m/N}} = \qty{3.972e9}{Pa} . $$

The steepest line gives \qty{3.943e9}{Pa}, and the least steep line \qty{4.024e9}{Pa}. Half their difference is \qty{0.040e9}{Pa}, or 1.0 percent of $E$. The length adds $\qty{0.01}{m} / \qty{2.00}{m}$, 0.5 percent. The diameter is sure to $\qty{0.01}{mm} / \qty{0.60}{mm}$, 1.7 percent, so the area adds 3.3 percent. In all, $E$ is sure to 4.8 percent, or \qty{0.19e9}{Pa}. So
$$ E = \qty{4.0}{GPa} \pm \qty{0.2}{GPa} . $$

Units: $\mathrm{m}$ divided by $\mathrm{m^2} \times \mathrm{m/N}$ is $\mathrm{N/m^2}$, the pascal.

Check: the result lies close to the estimate, and it is of the same size as the \qty{5}{GPa} of nylon in the table.
:::

## What the lab shows

Five bags stretch the line about five times as far as one bag: \qty{43.0}{mm} against \qty{9.0}{mm}. The five points lie on one straight line through the origin. So the extension of the line is proportional to the load, up to a stress of \qty{9.4e7}{Pa}. This is Hooke's law (@law:spr-hooke), and the lab is evidence for it. The result, $\qty{4.0}{GPa} \pm \qty{0.2}{GPa}$, contains the value of the simulation. The table gives \qty{5}{GPa} for a typical nylon, not for this line, so the two need not agree.

Most of the uncertainty comes from the diameter, because the area depends on its square. A micrometer that reads to \qty{0.001}{mm}, or a thicker line, would make $E$ more sure. A second set of readings would not help much, because the slope is already sure to 1 percent.

Three effects shift the readings in one direction: they are systematic errors, and more readings do not remove them.

- A knot can slip under load. The dot then jumps down, the extension comes out too large, and $E$ too small. Wind the line around the hook before the knot, and watch the knot during the lab.
- Nylon creeps: under a steady load it goes on stretching slowly. The readings with bags coming out are up to \qty{1}{mm} larger than with bags going in, and the empty bucket reads \qty{1}{mm} at the end. Read each load after the same wait, and take the mean of the two readings.
- The diameter on a spool is a nominal value, and a line may be a little thicker or thinner. The jaws of a micrometer can also squeeze the soft nylon. An area that is too small gives an $E$ that is too large.

::: check chk:spr-wire-lab
1. Why does the lab expect the graph of the extension against the load to be a straight line through the origin?
2. The bucket hangs on the line before the first reading. Why does its weight not change the slope?
3. A friend uses a line of twice the diameter, with the same length and the same nylon. How does her slope compare with yours?
4. The diameter of a line is sure to 2 percent. How sure is the area of its cross-section?
5. The readings with the bags coming out are larger than with the bags going in. What does this tell you about the line?
:::
