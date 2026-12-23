---
title: "Lab: the centre of mass of a shape"
---

Hang a piece of card from a pin near its edge. It swings a few times and comes to rest, always in the same position, with its centre of mass straight below the pin. So a plumb line from the pin passes through the centre of mass. Hang the card from three holes, draw the three lines, and they cross at the centre of mass. No integral was needed. In this lab the card has a round notch. You find its centre of mass by hanging, by counting squares as in @sec:mul-double, and with the exact result of @ex:mul-half-disc (@fig:mul-lab-setup).

::: figure fig:mul-lab-setup {fig=f3-04-lab-setup width=1}
(a) The card and a plumb line hang from one pin through the hole C. (b) The card on squared paper, with the notch of radius \qty{8.0}{cm} centred at $x = \qty{10.0}{cm}$ on the bottom edge; the squares of \qty{1}{cm} whose centres lie inside the notch are grey. The lines from the holes A, B and C cross near the centre of mass (accent).
:::

::: lab lab:mul-cardboard (Where does a card balance?) {kind=home kit=kitchen}
*Goal.* Find the centre of mass of a cardboard shape by counting squares and by hanging it from three holes, and compare both with the exact value.

*Kit.* A flat piece of stiff card, as from the back of a writing pad, at least \qty{25}{cm} by \qty{20}{cm}. A ruler, a pair of compasses and a sharp pencil. Squared paper, or a grid of \qty{1}{cm} drawn on the card. Scissors or a craft knife and a cutting board. A pin pushed into a cork board or the edge of a wooden shelf. A thin thread about \qty{40}{cm} long with a small nut tied to its end, as a plumb line.

*Steps.*

1. Draw a rectangle of \qty{24.0}{cm} by \qty{18.0}{cm} on the card. Put the origin at its bottom left corner, with $x$ along the bottom edge and $y$ up the left edge.
2. Draw a half circle of radius \qty{8.0}{cm} with its centre on the bottom edge at $x = \qty{10.0}{cm}$. Cut out the rectangle, then cut the half disc out of it, so that the card has a round notch from $x = \qty{2.0}{cm}$ to $x = \qty{18.0}{cm}$.
3. Push the pin through the card at three points and widen each hole to about \qty{3}{mm} with the pencil point. Put hole A at $(1.0, 5.0)$, hole B at $(23.0, 5.0)$ and hole C at $(12.0, 17.0)$, in centimetres. Turn the pin in each hole so that the card swings freely.
4. Hang the card from the pin through hole A, and the plumb line from the same pin, in front of the card. Wait until both are still, tap the card gently and let it settle again, to free it from the friction at the pin.
5. Mark where the thread crosses the far edge of the card with a fine dot. Take the card down and draw the line from the hole to the dot.
6. Repeat steps 4 and 5 with the holes B and C, and read the three points where the lines cross in pairs, to \qty{0.5}{mm}.
7. Draw a grid of \qty{1}{cm} on the card, or lay it on squared paper. Count the squares whose centres lie inside the notch, row by row, and note the $x$ and $y$ of the centre of each.

The holes are near the edge and far apart, so that the lines cross at large angles. Where two lines cross at a small angle, a small turn of one moves the crossing a long way.

::: safety
A craft knife slips on card. Cut on a cutting board, keep the hand that holds the card away from the path of the blade, and cut in several light strokes. Push the pin in with a thimble or a coin, not a bare thumb.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed for the exact centre of mass. Each hanging line was turned by a random angle of about $0.5^\circ$ and moved sideways by about \qty{0.5}{mm}, and every reading was rounded to \qty{0.5}{mm}. Make your own runs and use your own numbers.

*The exact value.* The card is a rectangle with a half disc taken away. So its moment, area times centre, is the moment of the rectangle minus the moment of the half disc. The missing piece counts as a body of negative mass. The rectangle has the area \qty{432}{cm^2} and its centre at $(12.00, 9.00)$ cm. The half disc has the area $\pi R^2/2 = \qty{100.53}{cm^2}$, and by @ex:mul-half-disc its centre is at $x = \qty{10.00}{cm}$ and at the height $4R/(3\pi) = \qty{3.395}{cm}$. The card has the area \qty{331.47}{cm^2}, the difference, and
$$ x_\mathrm{cm} = \frac{432 \times 12.00 - 100.53 \times 10.00}{331.47}\ \mathrm{cm} = \qty{12.607}{cm} , \qquad y_\mathrm{cm} = \frac{432 \times 9.00 - 100.53 \times 3.395}{331.47}\ \mathrm{cm} = \qty{10.700}{cm} . $$
Cutting the notch moves the centre of mass up and to the right of the middle of the rectangle, away from the missing mass.

*The count.* The notch holds 104 squares of \qty{1}{cm} whose centres are inside it: 16, 16, 16, 14, 14, 12, 10 and 6 in the rows from the bottom. That is \qty{104}{cm^2}, 3.5 percent more than the exact area of the notch. The rows are symmetric about $x = \qty{10}{cm}$, so the sum of the $x$ of their centres is $104 \times \qty{10}{cm}$. The sum of their heights is \qty{360}{cm}, row by row from $16 \times 0.5$ to $6 \times 7.5$. The card keeps $432 - 104 = 328$ squares, and the same subtraction as above gives
$$ x_\mathrm{cm} = \frac{432 \times 12 - 104 \times 10}{328}\ \mathrm{cm} = \qty{12.63}{cm} , \qquad y_\mathrm{cm} = \frac{432 \times 9 - 360}{328}\ \mathrm{cm} = \qty{10.76}{cm} . $$
This is the double integral of @eq:mul-centre-of-mass done as a sum. It is \qty{0.03}{cm} and \qty{0.06}{cm} off, because a square at the curved edge is either all in or all out. Squares of \qty{0.5}{cm} give 406 squares in the notch and the centre of mass $(12.61, 10.72)$ cm, three to four times closer.

*The plumb lines.* The tables give the holes, the marks on the far edge and the crossing points, in centimetres. The mark of line 3 is on the curved edge.

| Line | hole | mark on the edge |
| --- | --- | --- |
| 1 | A $(1.0, 5.0)$ | $(24.0, 16.60)$ |
| 2 | B $(23.0, 5.0)$ | $(0.0, 17.45)$ |
| 3 | C $(12.0, 17.0)$ | $(12.95, 7.45)$ |

| Lines | crossing point |
| --- | --- |
| 1 and 2 | $(12.40, 10.75)$ |
| 2 and 3 | $(12.65, 10.60)$ |
| 1 and 3 | $(12.60, 10.85)$ |

The three lines do not meet in one point. They form a small triangle, \qty{3}{mm} across, and its size shows how well you can hang and draw a line. The mean of the three corners is the best value, $(12.55, 10.73)$ cm. The standard deviations of the three values are \qty{0.13}{cm} in $x$ and in $y$, so the standard uncertainty of the mean is about $\qty{0.13}{cm}/\sqrt3 = \qty{0.08}{cm}$ in each coordinate. This is a rough value, because each line enters two of the three corners. The plumb lines give
$$ x_\mathrm{cm} = \qty{12.55(8)}{cm} , \qquad y_\mathrm{cm} = \qty{10.73(8)}{cm} . $$

*The comparison* is in @fig:mul-lab-results. The hanging differs from the exact value by \qty{-0.06}{cm} in $x$ and \qty{+0.03}{cm} in $y$, both within one standard uncertainty, and the count is as close. Both methods find the centre of mass to better than \qty{1}{mm} on a card of \qty{24}{cm}.

::: figure fig:mul-lab-results {fig=f3-04-lab-results width=0.85}
Simulated readings of @lab:mul-cardboard, in a square of \qty{1}{cm} round the centre of mass. The three plumb lines are solid, and their three crossing points are dots. The open circle is their mean, with the error bars of one standard uncertainty, \qty{0.08}{cm}. The cross is the count with \qty{1}{cm} squares, and the accent dot is the exact centre of mass, $(12.607, 10.700)$ cm.
:::

Three effects can move a real result by more than the scatter. First, the pin has friction, so the card stops a little before its centre of mass is straight below the pin. The tap of step 4 makes this small. Second, the thread hangs in front of the card, so look straight at the card when you mark the dot. Third, the card may not be uniform. If the mass per area grows evenly by 5 percent from the left edge to the right edge, $x_\mathrm{cm}$ moves by about \qty{1}{mm}. The hanging finds the true centre of mass in either case, but the count and the formula assume a uniform card.

*What the lab shows.* With a pencil and squared paper you can do the double integral of @eq:mul-centre-of-mass to a fraction of a millimetre. A notch comes off as a body of negative mass. The hanging needs no formula for the shape: it works for a flat card of any outline and any thickness. @exr:mul-lab-cm tests what it can see, and @exr:mul-card-pendulum swings the same card on its pin.
