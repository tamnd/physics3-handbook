---
title: "Lab: a crash for an egg"
---

A raw egg is a fair model of a head. Its shell breaks under a force of a few tens of newtons, and it gives no warning. In this lab you drop an egg in a bag onto four landings. They are a hard floor, a pad of folded card, a pad of drinking straws and a cushion. You film each landing in slow motion and read how far the landing was crushed. From the height and the crush you find the mean force by @eq:saf-landing. The straws turn out to behave as the foam of a helmet liner.

::: lab lab:saf-egg-drop (A crash for an egg) {kind=home kit=kitchen}
*Goal.* Find the largest height from which an egg survives each landing. Measure the crush distance of each landing from a slow-motion video, and find the mean force on the egg. Test whether the force of the straw pad stays the same at every height, as the force of crushing foam does.

*Kit.* About twelve raw eggs and as many small plastic bags that seal. A kitchen scale. A floor tile or a wooden chopping board. Thin card from a cereal box, about twenty drinking straws, scissors and tape. A cushion of foam, about $\qty{10}{cm}$ thick. A tape measure and a ruler. A phone that films in slow motion, at 240 frames per second if it can, on a stand or a pile of books.

::: safety
Drop the eggs while you stand on the floor or on a stable chair or step, held steady by a second person. Never lean out of a window or over a balcony, and never use a ladder. Seal each egg in its own bag, since raw egg can carry salmonella. Wipe up a broken egg at once, since it makes the floor slippery, and wash your hands after the lab. Keep the phone to the side of the landing, well away from the falling egg.
:::

@fig:saf-lab-egg shows the set-up and the landings.

::: figure fig:saf-lab-egg {fig=b1-12-lab-egg width=0.9}
The egg drop. (a)~An egg in a sealed bag is let go from the height $h$ above a landing on the floor. A ruler stands upright behind the landing, and a phone level with it films the impact in slow motion. (b)~The three soft landings to scale. A pad of card is folded into a zigzag $\qty{12}{mm}$ high. Straws $\qty{50}{mm}$ long stand between two squares of card. The cushion is $\qty{100}{mm}$ thick.
:::

*Method.*

1. Weigh an egg in its bag. Seal each egg in its own bag.
2. Make the card pad. Fold a strip of card into a zigzag $\qty{12}{mm}$ high and tape it onto a square of card about $\qty{8}{cm}$ on a side.
3. Make the straw pad. Cut twenty straws to $\qty{50}{mm}$, stand them upright side by side between two squares of card, and tape them into a bundle.
4. Put the first landing on the floor, with the ruler upright behind it. Set the phone level with the top of the landing, about a metre away, and start the slow-motion video.
5. Hold the bag by its top, with the egg lying on its side at the height $h$ above the landing, and let go. Start at $h = \qty{0.25}{m}$.
6. Open the bag and look at the shell. If the egg is whole, raise the height by $\qty{0.25}{m}$ and drop it again, up to $\qty{2.0}{m}$. If it cracked, note the height, and go on to the next landing with a new egg.
7. In the video, step frame by frame to the lowest point of the egg. The crush distance $s$ is how far the top of the landing went down, read on the ruler to the nearest millimetre.
8. Make a new card pad and a new straw pad for each drop, since a crushed pad does not spring back.
9. Drop one egg onto the tile from $\qty{0.25}{m}$ as a control.

*Analysis.* For each drop the egg survived, find the mean force on the egg over the crush,
$$ \bar F = mg\left(1 + \frac{h}{s}\right) , $$
by @eq:saf-landing. Plot $s$ and $\bar F$ against $h$ for each landing. If a landing pushes with a constant force, as crushing foam does, then $s$ grows in proportion to $h$ and $\bar F$ stays the same. The egg then survives until the pad is crushed fully, at the height
$$ h_\mathrm{max} = L\left(\frac{\bar F}{mg} - 1\right) , $$
where $L$ is the distance the pad can crush. This is @eq:saf-landing with $s = L$, the same reasoning as the thickness of a liner in @sec:saf-helmets.

*Sample readings.* The readings below are simulated, not measured. They come from a model. The card pad and the straw pad crush at a constant force, and the cushion pushes back as a spring. The egg breaks when a pad is crushed fully. The crush distances have a random error of about $\qty{1}{mm}$. The egg in its bag has the mass $m = \qty{0.060}{kg}$ and the weight $mg = \qty{0.588}{N}$.

| Landing | $h$ (m) | $s$, simulated (mm) | $\bar F$ (N) | Egg |
| --- | --- | --- | --- | --- |
| tile | 0.25 | | | broke |
| card | 0.25 | 9 | 16.9 | whole |
| card | 0.50 | | | broke |
| straws | 0.25 | 8 | 19.0 | whole |
| straws | 0.50 | 17 | 17.9 | whole |
| straws | 0.75 | 26 | 17.5 | whole |
| straws | 1.00 | 34 | 17.9 | whole |
| straws | 1.25 | | | broke |
| cushion | 0.25 | 35 | 4.8 | whole |
| cushion | 0.50 | 46 | 7.0 | whole |
| cushion | 0.75 | 55 | 8.6 | whole |
| cushion | 1.00 | 64 | 9.8 | whole |
| cushion | 1.25 | 72 | 10.8 | whole |
| cushion | 1.50 | 79 | 11.8 | whole |
| cushion | 1.75 | | | broke |

: Simulated readings of the egg drop. For each drop the egg survived, $s$ is the crush distance read from the video and $\bar F$ the mean force from @eq:saf-landing. {#tbl:saf-lab-egg}

@fig:saf-lab-result plots the readings. The four drops onto the straws give a mean force of $(19.0 + 17.9 + 17.5 + 17.9)/4 = \qty{18.1}{N}$, about 31 times the weight, with no trend in the height. The crush grows in proportion to the height, by about $\qty{34}{mm}$ for each metre. The cushion is different: its mean force grows from 4.8 to $\qty{11.8}{N}$ as the height rises. Of the drops the egg survived, the straws gave the largest force, yet they held the egg up to $\qty{1.00}{m}$. With $L = \qty{40}{mm}$, the part of a $\qty{50}{mm}$ straw that can buckle, the formula above gives $h_\mathrm{max} = \qty{0.040}{m} \times (18.1/0.588 - 1) = \qty{1.19}{m}$. That lies between the last height the egg survived, $\qty{1.00}{m}$, and the first that broke it, $\qty{1.25}{m}$.

::: figure fig:saf-lab-result {fig=b1-12-lab-result width=1}
Simulated readings of the egg drop, from @tbl:saf-lab-egg. (a)~The crush distance against the drop height, for the card pad (square), the straw pad (dots) and the cushion (open circles). The line is a crush in proportion to the height for a constant force of $\qty{18.1}{N}$. The dashed lines mark the crush at which each pad is crushed fully. The square is drawn a little to the left of its height, so that it does not cover a dot. (b)~The mean force on the egg against the drop height. The straws hold the force near $\qty{18}{N}$; the force of the cushion grows with the height. Each series ends at the last drop the egg survived. The readings are simulated, not measured.
:::

*Model and limits.* The simulated readings show the method and the size of its errors, not the strength of a real egg. A reading of $\qty{1}{mm}$ in a crush of $\qty{9}{mm}$ is an error of $11\,\%$, so the single drop onto card gives the force only roughly. At 240 frames per second the frames are $\qty{4.2}{ms}$ apart. The crush of the straws from $\qty{1.0}{m}$ lasts about $2s/v = 2 \times \qty{0.034}{m} / \qty{4.43}{m/s} = \qty{15}{ms}$, so the lowest point may fall between two frames. The mean force hides the peak. For the cushion, a spring, the peak is about twice the mean, so the egg held a peak of about $\qty{24}{N}$ at $\qty{1.50}{m}$. Eggs differ from each other, and an egg that lands on its end is stronger than one that lands on its side. A real lab needs several eggs at each height.

*Questions.* Explain why the force of the straw pad stays the same while the force of the cushion grows. Use the readings to design a straw pad that saves the egg from $\qty{2.0}{m}$, and say how long its straws must be.
:::
