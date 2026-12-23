---
title: "Lab: a hidden target and rolling marbles"
---

Nobody saw the nucleus. Geiger and Marsden fired particles at a foil and counted where they went. From the counts Rutherford found the law of the force and a limit on the size. This lab does the same on a table, at a scale about $10^{13}$ times larger. A friend hides a flat shape under a board, and you roll marbles at it without looking. From the share of marbles that hit and the directions in which they come out, you find its size and its shape.

## Hits and angles

The first thing the rolls can tell is the size of the shape. A marble of radius $r$ rolls in a straight line and touches the hidden shape when its centre passes within $r$ of the edge. So the marble sees a shape that is larger by $r$ all round. In the same way the alpha particle in @sec:rth-size added its own radius to that of the nucleus. A disc of radius $R$ is then hit when the line of the marble passes within $a = R + r$ of the centre of the disc. If the lines are spread evenly across a board of width $W$, the share of hits is

$$
f = \frac{2(R + r)}{W}.
$$ {#eq:rth-marble-hits}

This holds when the shape lies well inside the board and each marble hits at most once. The hit share tells the width of the shape across the lines, not its form. A disc of diameter $\qty{10}{cm}$ and a square of side $\qty{10}{cm}$ that faces the marbles give the same share.

The form shows in the angles. A hard marble that hits a fixed wall leaves it as light leaves a mirror. For a disc, a marble with the impact parameter $b$ meets the edge where the normal makes the angle $\alpha$ with its line, with $b = a\sin\alpha$. It turns by $\theta = 180° - 2\alpha$, so

$$
b = a\cos\frac{\theta}{2}.
$$ {#eq:rth-marble-disc}

This is the rule of a hard sphere, drawn in a plane. Since $b$ is spread evenly from 0 to $a$, the share of hits turned by more than $\theta$ is $\cos(\theta/2)$. Half of the hits are turned by more than 120°, and only 3.4 percent by less than 30°.

A square that faces the marbles sends almost every hit straight back. A square turned by 45°, a diamond, sends almost every hit off at 90°. Only the corners, rounded by the radius of the marble, send a few hits elsewhere. To tell these shapes apart, sort each hit by the edge of the board by which it leaves (@fig:rth-marble-board). Let the shape lie in the middle of a square board. For a disc, the far edge then takes the hits turned by less than about 36°. The two sides take the turns from 36° to 131°, and the near edge the rest. These limits differ from 45° and 135°, the directions of the corners from the middle. A marble turns at the front of the disc, nearer the near edge and to one side of the middle. @tbl:rth-marble-shares gives the shares of the three shapes for a marble of radius $\qty{0.8}{cm}$.

| Hidden shape | Hit share $f$ on $W = \qty{50}{cm}$ | Far edge | Sides | Near edge |
| --- | --- | --- | --- | --- |
| Disc, $R = \qty{5}{cm}$ | 0.232 | 0.049 | 0.537 | 0.414 |
| Square, side $\qty{10}{cm}$, face on | 0.232 | 0.006 | 0.079 | 0.916 |
| Square, side $\qty{10}{cm}$, corner on | 0.315 | 0.004 | 0.949 | 0.047 |

: The share of all rolls that hit, and the shares of the hits that leave by each edge. The three hidden shapes lie in the middle of the board, and the marble has the radius $\qty{0.8}{cm}$. The marble is taken to bounce as from a mirror. {#tbl:rth-marble-shares}

::: figure fig:rth-marble-board {fig=q1-06-marble-board width=0.8 alt="A view from above of a square drawn with dashed lines and labelled board, with a double arrow W = 50 cm along its lower edge. A grey disc lies near its middle. The upper edge is labelled far edge, the left and right edges are labelled sides, and the lower edge is labelled near edge. Three marble paths start at small circles below the lower edge and go up. The first passes the disc and leaves through the upper edge. The second turns a short way from the right side of the disc and leaves through the right edge. The third turns a short way below the lowest point of the disc and goes back down through the lower edge."}
The board seen from above, to scale for a disc of radius $\qty{5}{cm}$ on a board of $\qty{50}{cm}$. The lines show the path of the centre of a marble, which turns $\qty{0.8}{cm}$ from the edge of the disc. A marble that leaves by the far edge was turned by less than about 36°. One that leaves by the near edge was turned by more than about 131°.
:::

## The lab

::: lab lab:rth-hidden-shape (The size and shape of a hidden target) {kind=home kit=kitchen}
*Goal.* Find the size and the shape of a target that you cannot see, from the marbles that hit it.

*Kit.* Ten glass marbles of the same size. A sheet of stiff card about $\qty{50}{cm}$ square, and eight books of the same thickness. Thick card, glue and scissors for the targets, tape, a ruler of $\qty{30}{cm}$ and a pencil. A helper. A flat floor or a large table with a rim of books along its edges, so that the marbles do not roll away.

*Steps.*

1. Lay five marbles in a row against the ruler and read the length of the row. Divide by ten to get the radius $r$.
2. Cut two targets from card: a disc of diameter $\qty{10}{cm}$ and a square of side $\qty{10}{cm}$. Glue each from four or more layers, so that it stands about $\qty{1.5}{cm}$ high.
3. Put a stack of two books under each corner of the sheet. Its lower face should be about $\qty{4}{cm}$ above the floor. Mark the near edge every $\qty{5}{cm}$.
4. Turn away while the helper tapes one target to the floor under the middle of the sheet. It can be the disc, the square face on, or the square corner on.
5. Roll a marble from a point on the near edge, straight towards the far edge. Roll it gently, so that it bounces once and does not jump. Note whether it hits, and if so, the edge from which it leaves. A marble that leaves the far edge off its straight line is a hit.
6. Roll 20 marbles from random points inside each $\qty{5}{cm}$ strip, 200 in all.

*Analysis.*

1. Count the hits $N_\mathrm{h}$ and find $f = N_\mathrm{h}/200$. By @eq:rth-marble-hits the width across the lines is $2a = fW$, and $R = a - r$.
2. The hits come by chance, so $N_\mathrm{h}$ varies from one set of 200 to the next by about $u_N = \sqrt{200 f(1 - f)}$. Then $u_R = u_N W/400$. Start points spread by strips make the true spread a little smaller, so this is a safe upper value.
3. Count the hits that leave by each edge. Compare these counts with the hit count times the shares of @tbl:rth-marble-shares.

*A sample record.* The readings below are simulated, not measured. They come from a model of a disc of radius $\qty{5.0}{cm}$, with its centre $\qty{2}{cm}$ to the right of the middle. Its marbles have the radius $\qty{0.8}{cm}$ and bounce as from a mirror. The 200 start points were drawn by a computer, 20 in each strip. Each hit is sorted by the edge by which its path leaves the board.

| Rolls | Hits $N_\mathrm{h}$ | Far edge | Sides | Near edge |
| --- | --- | --- | --- | --- |
| 200 | 46 | 0 | 26 | 20 |

*Results.* The hit share is $f = 46/200 = 0.230$, so $2a = \qty{11.5}{cm}$ and $R = \qty{5.75}{cm} - \qty{0.80}{cm} = \qty{4.95}{cm}$. With $u_N = 6.0$ hits, $u_R = \qty{0.74}{cm}$, and the result $R = (4.95 \pm 0.74)\ \mathrm{cm}$ agrees with the $\qty{5.0}{cm}$ of the model. For 46 hits the disc predicts 2.3, 24.7 and 19.0 for the three edges, and the record has 0, 26 and 20. The square face on predicts 42 hits through the near edge, and the square corner on 44 through the sides. The record fits only the disc (@fig:rth-marble-angles).

*Doubts.* A real marble is not a mirror. It loses part of its speed at right angles to the wall, so it leaves closer to the wall than the mirror rule says. Its spin and the friction at the wall also change the angle a little. These effects turn the hits less, and move some of them from the near edge to the sides. A marble that hits at a small angle and leaves by the far edge is easy to miss. The hits counted from the far edge are therefore the least sure. The chance spread of the hit count, not the reading of the ruler, sets the uncertainty of $R$.

*Your record.* Make the same table with your rolls for each target. Then let the helper hide one of them again, and name it from your counts before you look. If you also write down the start point of each roll, the hits show where the target lies, and their spread gives its width. Compare that width with the one from the hit share.

::: safety
Marbles on the floor make people slip. Count them back into a cup after each set and pick up every one at the end. Keep marbles away from small children, who can choke on them.
:::
:::

::: figure fig:rth-marble-angles {fig=q1-06-marble-angles width=0.8 alt="A bar chart with three groups labelled far edge, sides and near edge, and a vertical axis of counts from 0 to 50. In each group three hollow bars stand for disc, square face on and square corner on. For the far edge all three bars are below 3. For the sides they are about 25, 4 and 44. For the near edge they are about 19, 42 and 2. Black dots mark 0, 26 and 20; the last two have error bars."}
The simulated sample record, not a measurement: the 46 hits sorted by the edge they leave from (dots, with bars of $\pm\sqrt{n}$). The hollow bars are the counts that each shape predicts for 46 hits, from @tbl:rth-marble-shares. Only the disc fits the record.
:::

Rutherford's problem was harder in one way and easier in another. The target was too small to see even in principle, and nobody could aim. But the foils held many copies of one target, the gold nucleus, so the counts of many hits added up. The counts were precise enough to test a law of force, not only a shape.

::: check chk:rth-marble-lab
1. A board has $W = \qty{40}{cm}$, and 30 of 150 marbles of radius $\qty{1}{cm}$ hit a hidden disc. Find its radius.
2. Why do a disc and a square that faces the marbles give the same hit share?
3. Which edge of the board takes most of the hits of a diamond, and why?
:::
