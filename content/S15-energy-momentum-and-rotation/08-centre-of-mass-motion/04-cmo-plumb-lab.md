---
title: "Lab: the centre of mass of a card"
---

In this lab you find the centre of mass of a card L with a plumb line, and you compare it with the computed point. The card is the L of @ex:cmo-l-shape, with arms \qty{20}{cm} long and \qty{4}{cm} wide. Its centre of mass is at (6.4, 6.4) cm from the outer corner, in the gap between the arms. Take the card as the system: hung from a pin, it rests with its centre of gravity straight under the pin (@sec:cmo-balance). Near the ground the field of gravity is uniform, so that point is also the centre of mass.

## The lab

::: lab lab:cmo-plumb (The centre of mass of a card) {kind=home kit=kitchen}
*Goal.* Find the centre of mass of a card L with three plumb lines, and compare it with the computed point.

*Kit.* Thin card of about \qty{250}{g/m^2}, such as A4 craft card or the side of a large cereal box. Scissors, a ruler with millimetres, a sharp pencil, a coloured pencil and a sewing pin. A cork, sticky tape and a sheet of printer paper. A thread about \qty{50}{cm} long, with a small steel nut tied to its end.

*Set-up.* Set up the lab as in @fig:cmo-plumb-setup. Draw the L on the card, with arms \qty{20}{cm} long and \qty{4}{cm} wide, and cut it out. If the card is curled, press it flat under books first. Mark the outer corner as the origin, with x along the foot and y up the upright. Cut a square of paper \qty{7}{cm} on a side. Tape it on the back of the card across the gap, from (3, 3) to (10, 10) cm. Tape the cork to the table top, with one end about \qty{3}{cm} past the edge. Push the pin level into that end.

::: figure fig:cmo-plumb-setup {fig=s15-08-plumb-setup width=0.9}
The set-up of the lab (not to scale). (a) The card seen from the front, hanging from the pin through hole 2. The thread and its nut hang from the same pin, and the line from hole 1 is already drawn. (b) The set-up seen from the side. Look at the card and the thread: they hang free of the table and of each other.
:::

*Steps.*

1. Write down your prediction. Where do you expect the lines to cross?
2. Make three holes with the pin, at (2, 19), (19, 2) and (1, 1) cm. Call them holes 1, 2 and 3.
3. Widen each hole with the pencil tip to about \qty{2}{mm}. The card must turn freely on the pin, with no rubbing.
4. Hang the card on the pin by hole 1, about \qty{5}{mm} out from the cork.
5. Loop the thread over the pin in front of the card. Let the nut hang below the card.
6. Wait until the card and the nut are still. Tap the table gently, and wait again.
7. Look straight at the thread. Make a small dot under it near the pin, and another near the far edge.
8. Take the card down, and join the two dots with the ruler and a thin pencil line.
9. Do steps 4 to 8 for hole 2 and for hole 3.
10. Read each crossing point to \qty{1}{mm}. Measure x from the outer edge of the upright, and y from the outer edge of the foot.
11. Cut a square \qty{4}{cm} on a side off the end of the foot. Predict the new centre of mass.
12. Make hole 4 at (15, 2) cm. Draw the lines from holes 1 and 4 with the coloured pencil.

::: safety
Use the scissors and the pin on a table, and point them away from you. Keep the pin and the blades away from your face and eyes. Put the pin back in the cork when you take the card down.
:::
:::

The paper square carries the lines across the gap, as the strip of paper in @sec:cmo-finding does. Its mass is \qty{0.39}{g}, about a ninth of the \qty{3.6}{g} of the card. But its centre, at (6.5, 6.5) cm, lies only \qty{0.8}{mm} from the centre of the card. So the square and its tape move the centre of mass by less than \qty{0.1}{mm}. A pencil line is 0.5 to \qty{1}{mm} wide, so the shift is far too small to see.

The three holes lie far apart, so the lines cross at clear angles. The lines from holes 1 and 2 meet at \qty{51}{°}, and the line from hole 3 meets each of them at \qty{64}{°}. Two holes only \qty{2}{cm} apart at the top of the upright would give lines at \qty{8}{°}. A line drawn \qty{0.5}{mm} off then moves the crossing by \qty{3.5}{mm}, against \qty{0.6}{mm} at \qty{51}{°}.

The card swings about once a second, and the air slowly stops it. Friction at the pin could hold it up to about \qty{0.1}{mm} off the true line, and the tap frees it. Close windows and turn off fans, because a draught pushes the card. The thread hangs about \qty{2}{mm} in front of the card. Seen \qty{10}{°} from straight on, it seems to move by \qty{0.35}{mm}, so look straight at it.

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It moved each line sideways from the true centre of mass by a random amount, with a spread of about \qty{0.4}{mm}. Then it read the crossing points to \qty{1}{mm}, as step 10 asks. Your own readings will differ.

| Lines | $x$ (cm) | $y$ (cm) |
| --- | --- | --- |
| 1 and 2 | 6.4 | 6.5 |
| 1 and 3 | 6.4 | 6.4 |
| 2 and 3 | 6.5 | 6.5 |

: The simulated crossing points of the three pairs of lines, from the outer corner of the L. {#tbl:cmo-plumb-readings}

The three crossings lie within \qty{2}{mm} of each other, @fig:cmo-plumb-lines. Each line is 0.5 to \qty{1}{mm} wide, and each lies a little off the true line. So three lines seldom meet at one point. They form a small triangle, and in this run the computed centre of mass lies inside it.

::: figure fig:cmo-plumb-lines {fig=s15-08-plumb-lines width=1}
The card L laid flat, with the three plumb lines of the simulated readings. (a) The whole card, with the three holes and the paper square across the gap, dashed. (b) The region of the crossings, enlarged, on a millimetre grid. Look at the three crossing points: they lie close together, around the computed centre of mass.
:::

The mean of the three $x$ readings is $(6.4 + 6.4 + 6.5)/3 = \qty{6.43}{cm}$, and half their range is \qty{0.05}{cm}. The mean of the $y$ readings is $(6.5 + 6.4 + 6.5)/3 = \qty{6.47}{cm}$, and half their range is \qty{0.05}{cm} too. With the rule of S14 (@sec:msr-how-sure), the centre of mass is at $x = \qty{6.43}{cm} \pm \qty{0.05}{cm}$ and $y = \qty{6.47}{cm} \pm \qty{0.05}{cm}$. Three readings are fewer than the rule asks for, so take this uncertainty as a rough one.

## What the lab shows

The computed point, (6.44, 6.44) cm, lies inside both ranges. So the plumb lines find the centre of mass of @ex:cmo-l-shape within the width of the lines. Each line passes through the centre of gravity, because the card settles with that point under the pin (@sec:cmo-balance). Two lines fix one point in the plane, and the third line is a check. So the lab tests @eq:cmo-plane for a body that has no mass at its centre of mass. That point lies in the gap, on the paper, and not on the card.

## A cut corner

In step 11 you cut a square \qty{4}{cm} on a side off the end of the foot, which then ends at \qty{16}{cm}. Split the new card into two rectangles, as in @ex:cmo-l-shape. The upright, \qty{80}{cm^2}, has its centre at (2, 10) cm. The rest of the foot, \qty{48}{cm^2}, has its centre at (10, 2) cm. For a uniform card the mass goes with the area, so by @eq:cmo-line and @eq:cmo-plane,
$$ x_\text{cm} = \frac{80 \times \qty{2}{cm} + 48 \times \qty{10}{cm}}{128} = \qty{5.0}{cm} , \qquad y_\text{cm} = \frac{80 \times \qty{10}{cm} + 48 \times \qty{2}{cm}}{128} = \qty{7.0}{cm} . $$

You can also treat the cut square as a missing mass. The cut card and the square of \qty{16}{cm^2} at (18, 2) cm make the whole L back. In the x direction, $128 \times 5.0 + 16 \times 18 = 928$, and the whole L gives $144 \times 6.444 = 928$ too. The y direction checks in the same way, with $128 \times 7.0 + 16 \times 2 = 928$.

So the centre of mass moves \qty{1.4}{cm} toward the upright and \qty{0.6}{cm} up, about \qty{1.5}{cm} in all. It is still in the gap, on the paper square, so the same square carries the new lines. Hole 2 goes with the cut square, so step 12 uses a new hole 4 at (15, 2) cm. The lines from holes 1 and 4 meet at \qty{49}{°}, a clear angle. A simulated test of this step put their crossing at (5.0, 7.0) cm, @fig:cmo-shape. In the moving version, you can change the size of the cut square and watch the centre and the lines move.

::: figure fig:cmo-shape {fig=s15-08-shape interactive=cmo-shape width=0.6}
The card L with a square cut off the end of its foot. The cut square is dashed, and the old centre of mass is a hollow dot. Look at the two plumb lines from holes 1 and 4: they cross at the new centre of mass, in the gap.
:::

::: check chk:cmo-plumb-lab
1. Why must each hole be wider than the pin?
2. Why do two holes close together give a poor crossing point?
3. A paper square of \qty{0.39}{g} is taped with its centre \qty{5}{cm} from the centre of mass of the \qty{3.6}{g} card. About how far does the centre of mass move?
4. Three simulated crossings are at (6.6, 6.3), (6.4, 6.5) and (6.5, 6.4) cm. Write the centre of mass with its uncertainty. Does it agree with the computed point?
5. The square of \qty{4}{cm} is cut off the end of the upright instead of the foot. Where is the new centre of mass?
:::
