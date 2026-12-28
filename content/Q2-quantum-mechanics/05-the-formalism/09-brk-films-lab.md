---
title: "Lab: the third film"
---

The opening of this chapter fits on a kitchen table. You need three pieces of polarizing film and a phone. In an evening you can bring light back into a dark square, measure how much comes back, and compare it with @eq:brk-third. You also test the idea that a film is a sieve.

::: lab lab:brk-films (The light behind three films) {kind=home kit=phone}
*Goal.* Measure the light behind three films while the middle one turns. Show that it follows $\frac14\sin^2 2\theta$, and that the third film works only when it stands between the other two.

*Kit.* One sheet of linear polarizing film, about $\qty{10}{cm}$ by $\qty{15}{cm}$. Shops for school or photo supplies have it. A lamp with a steady light and no dimmer. A phone with an app that shows its light sensor in lux. A pane of glass or clear plastic from a small picture frame. Two equal piles of books. Card, tape, scissors, a protractor and a thin pen.

*Prepare the films.*

1. Take the protective foils off the sheet. Draw thin parallel arrows along its long side, all over it.
2. Cut three squares of $\qty{4}{cm}$ with their edges along the arrows. Number them 1, 2 and 3 on the side that is up, and keep this side up in the whole lab. Now all arrows have the same angle to the axis of their film. For this lab you do not have to know that angle.
3. Cut a disc of card with a diameter of $\qty{9}{cm}$ and a hole of $\qty{3}{cm}$ in the middle. Tape the second film over the hole. Draw a line on the card that carries its arrow on to the rim.
4. Lay the first film on the third one with crossed arrows, and look through them at the lamp. They must be nearly black. If not, one of them lies with the wrong side up.

*Set up.* @fig:brk-lab-setup shows it from the side.

5. Lay the phone on the table, screen up, and start the app. Move a finger over the upper edge of the phone until the reading falls. There is the sensor.
6. Lay the pane on the two piles of books, a few centimetres above the phone. Tape the third film to the pane, straight above the sensor.
7. Around the third film tape a paper ring with marks for every ten degrees. The zero is where the arrow of the *first* film will point.
8. Put the lamp about $\qty{40}{cm}$ above the pane. Its position must not change any more. Make the room dark.

::: figure fig:brk-lab-setup {fig=q2-05-lab-setup width=1}
The set-up of the lab. (a) From the side, not to scale. Only the disc with the middle film turns. (b) The disc from above. Its line shows the angle $\theta$ between the arrows of the first and the second film.
:::

*Measure.*

9. *Dark.* Lay the first film on the third one with crossed arrows, without the disc. Write down the reading. It is stray light and what leaks through the films.
10. *Bright.* Put all three films on the pane with their arrows parallel. This reading stands for 100 percent, because the losses in the plastic are in it already.
11. *Third film.* Cross the outer films again, and put the disc between them. Turn it from $0°$ to $90°$ in steps of $10°$, and add $45°$. Take each reading twice.
12. *Sieve.* Set the disc to $45°$, but lay it on top of the crossed pair. Then try it below the pair. Read the sensor both times.

::: safety
Do not look at the Sun through polarizing film. It dims the light that you see, but not all of the invisible light that burns the eye. A lamp close to plastic film can get hot, so use an LED lamp and switch it off between the runs.
:::
:::

## What you should see

At $0°$ and at $90°$ it is dark. On the way the light comes and goes once, with the maximum at $45°$, @fig:brk-lab-readings. Step 12 is the surprise for everybody who thinks of sieves. The same three films in another order leave it dark.

*Simulated readings.* The numbers in @tbl:brk-lab come from a computer model of the lab, with 2 lux of stray light and small random errors. They are not measured. Use your own readings in the same way.

| $\theta$ | Reading (lux) | Share | $\frac14\sin^2 2\theta$ |
| --- | --- | --- | --- |
| $0°$ | 3 | 0.003 | 0 |
| $10°$ | 13 | 0.034 | 0.029 |
| $20°$ | 36 | 0.104 | 0.103 |
| $30°$ | 67 | 0.199 | 0.187 |
| $40°$ | 82 | 0.245 | 0.242 |
| $45°$ | 83 | 0.248 | 0.250 |
| $50°$ | 82 | 0.245 | 0.242 |
| $60°$ | 61 | 0.181 | 0.187 |
| $70°$ | 36 | 0.104 | 0.103 |
| $80°$ | 11 | 0.028 | 0.029 |
| $90°$ | 3 | 0.003 | 0 |

: Simulated readings with the crossed pair at 2 lux and the parallel films at 328 lux. {#tbl:brk-lab}

*The analysis.* Subtract the dark reading from each number. Divide by the bright reading, from which you have subtracted it as well. For $45°$ this is $(83 - 2)/(328 - 2) = 0.248$. This share is the part of the light behind the first film that comes through both of the others.

*A straight line.* A curve that looks right can still be wrong. Plot the share against $\sin^2 2\theta$ instead. Then @eq:brk-third says: a straight line through zero with the slope $\frac14$. The best line through the simulated points has the slope 0.249.

::: figure fig:brk-lab-readings {fig=q2-05-lab-readings width=1}
The simulated readings of the lab. (a) The share against the angle of the middle film, with the curve $\frac14\sin^2 2\theta$. (b) The same points against $\sin^2 2\theta$. The line has the slope $\frac14$.
:::

*What did you test?* The lamp sends far more than $10^{15}$ photons a second. You have measured which share of a huge crowd gets through. That each photon goes through whole or not at all needs the detectors of @sec:brk-three-films. But both give the same number, and this is the reason why @eq:brk-third deserves its place among the probabilities.

*If it fails.* The crossed films are not dark: you may have circular film from a camera shop or a 3D cinema, and it works only one way round. The curve has the right form, but its maximum is not at $45°$: the zero of your scale is off by this angle. The app shows no numbers: some phones do not let an app read the sensor. Then take photos with fixed exposure and compare the brightness of the square. The light flickers from reading to reading: take another lamp.

One trap is worth a word. Do not use the screen of a phone or a laptop as the lamp without thinking about it. Its light has passed a polarizer already. Try it: hold one film in front of the screen and turn it.

::: check chk:brk-lab
1. Why does step 10 use three parallel films, and not the lamp without films?
2. Your arrows are $15°$ away from the true axes of the film. Which readings change?
3. In step 12 the disc lies at $45°$ on top of the crossed pair. Compute the share of the light behind the disc that comes through the pair.
:::
