---
title: "Lab: Faraday's ice pail"
---

In @sec:gau-conductors Gauss's law told us that a charge well inside a closed metal pail puts the same charge on the outside of the pail, wherever it is inside. You can test this at home with an empty food tin, a plastic cup, a strip of kitchen foil and a plastic straw. @fig:gau-lab-pail (a) shows the set-up. The foil leaf on the outside of the tin is a simple electroscope: the more charge on the outside, the further the leaf stands out.

::: figure fig:gau-lab-pail {fig=e1-03-lab-pail width=1}
(a) The set-up. An open tin stands on an upside down plastic cup, which insulates it. A strip of foil hangs on the outside of the tin, from half its height. A straw, rubbed on its last \qty{4}{cm}, goes down into the tin on its axis, with its tip at the depth $d$ below the rim. (b) The prediction for a tin of radius \qty{3.7}{cm} and height \qty{11}{cm}: the charge on the outside of the tin, as a fraction of the charge of the straw, against $d$. Dashed: all the charge at the tip of the straw. Colour: the charge spread evenly over the last \qty{4}{cm} of the straw. The curves come from the charges on the tin that make it one conductor with no net charge.
:::

::: lab lab:gau-ice-pail (Faraday's ice pail in a tin) {kind=home kit=kitchen}
*Kit.* An empty food tin with the lid fully removed, about \qty{7}{cm} across and \qty{11}{cm} high. A dry plastic cup. A strip of thin kitchen foil, \qty{1}{cm} by \qty{5}{cm}, and tape. A plastic drinking straw, at least \qty{20}{cm} long, and a wool sweater or a scarf. A marker, a ruler, a paper protractor and a phone camera. For step 6 you also need a balloon, thread and a small ball of foil. Work on a dry day: humid air lets the charge leak away.

*Steps.*

1. Cover the cut rim of the tin with tape. Stand the cup upside down on a table and the tin on the cup. Touch the tin with your hand to remove any charge, then do not touch it again during a run.
2. Tape one short end of the foil strip to the outside of the tin, at half its height, so that the strip hangs down along the wall. Tape the protractor to a card behind the strip, with its centre at the top of the strip, and set the phone in front, so that the photo shows the strip and the protractor.
3. Mark the straw every centimetre from one end, with the marks 0 to 10. Rub the last \qty{4}{cm} at the marked end with the wool, ten strokes.
4. Hold the straw by its far end, vertical, on the axis of the tin. Start with the tip \qty{8}{cm} above the rim. Take a photo, then lower the straw by \qty{2}{cm} and take another. Go on until the tip is \qty{10}{cm} below the rim, near the bottom. While the tip is below the rim, read the depth $d$ from the mark at the height of the rim; while it is above the rim, measure its height with the ruler. Keep your hand at least \qty{10}{cm} above the rim.
5. With the tip at \qty{8}{cm} below the rim, move the straw to one side of the tin, then to the other side, without touching the walls. Take a photo at each place. Then pull the straw out and take a last photo.
6. Optional, Faraday's test. Rub a balloon on the wool and touch it with the foil ball, which hangs on a thread. Lower the ball into the tin until it touches the bottom, and watch the leaf. Pull the ball out, and lower it again.
7. From the photos, read the angle of the leaf from the vertical for each depth. Repeat the run two more times. Rub the straw again before each run.

::: safety
The cut rim of a tin is sharp: cover it with tape before you start, and ask an adult to remove the lid. Balloons and their pieces can choke a small child; keep them away from young children. Some people are allergic to latex; use a balloon of another material if needed. The lab uses no mains power and no battery.
:::
:::

## The analysis

Plot the angle of the leaf against $d$ for each run. The angle is not proportional to the charge on the outside of the tin, but the same charge gives the same angle. So the shape of @fig:gau-lab-pail (b) is the shape to look for. Far above the rim, the leaf already stands out a little. The straw pulls charge of the other sign to the top of the tin, and charge of its own sign goes to the far parts, where the leaf hangs. The leaf also feels the straw directly while the straw is above the tin, so there the model is only a guide. The angle grows as the tip comes near the rim and goes in. When the tip is well inside, the angle stops changing.

How far in is "well inside"? The rubbed part of the straw is \qty{4}{cm} long, so its charge sits on average \qty{2}{cm} above the tip. All of it must go well inside. The model of @fig:gau-lab-pail (b) gives 99 percent of the charge on the outside when the tip is \qty{7.0}{cm} below the rim. For a charge at the tip only, it gives 99 percent at \qty{4.5}{cm}, a little more than one radius of the tin. Below these depths, the angle must stay the same within your reading error. That is the prediction of Gauss's law: the charge on the outside does not depend on the place of the charge inside.

Step 5 tests the same prediction in another way. Moving the straw to one side changes strongly how the charge of the inner wall is spread, because that charge crowds on the near side, as in @fig:gau-cavity. It does not change the total charge of the inner wall, or the charge on the outer wall, so the leaf does not move. When you pull the straw out, the charge of the straw goes with it, and the leaf falls back.

In step 6, the leaf rises as the ball goes in, and it does not move when the ball touches the bottom. The charge $q$ of the ball and the charge $-q$ on the inner wall cancel, and the $+q$ on the outer wall stays. The ball comes out with no charge: when you lower it again, the leaf does not move. @fig:gau-pail-touch shows the charges at the three stages. This is Faraday's result of 1843 [@faraday1843].

::: figure fig:gau-pail-touch {fig=e1-03-pail-touch width=1}
Faraday's test, step 6, in a cut through the tin. (a) The charged ball is inside: the inner wall carries $-q$ and the outer wall $+q$. (b) The ball touches the bottom: $q$ and $-q$ cancel, and the outer wall keeps $+q$. (c) The ball comes out with no charge, and the tin keeps $+q$. The leaf stands at the same angle in all three.
:::

## The uncertainty

From a photo you can read the angle of the leaf to about $2°$. Near the plateau, a change of a few percent of the charge moves the leaf by less than that, so the lab cannot see the last few percent of @fig:gau-lab-pail (b). It can see the plateau. A second error is [leakage]{.idx key="leakage of charge"}: the straw loses charge into humid air during a run. Take the photo at \qty{8}{cm} below the rim again at the end of the run. If the angle has fallen, the charge has leaked, and you must do the run faster or on a drier day. The tin, the cup and your hand also matter: a hand near the rim or a damp cup changes the charge on the tin. Compare your three runs to see how large these errors are.

::: check chk:gau-ice-pail-lab
1. Why must you not touch the tin while the straw is inside it?
2. The leaf does not move when you move the straw from the axis to one side of the tin. What does this tell you about the charge on the outer wall?
3. Why does the straw have to go deeper into the tin than a small charged ball before the leaf stops moving?
:::
