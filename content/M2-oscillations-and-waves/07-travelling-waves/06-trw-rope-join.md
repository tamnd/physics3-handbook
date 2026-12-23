---
title: "Lab: a pulse at a join"
---

Two ropes, a bag of water and a phone are enough to test @eq:trw-coefficients at home. You tie a light rope to a heavy rope, pull both with one tension, and send a pulse along one of them. A phone films the pulse at the join in [slow motion]{.idx key="slow-motion video"}. From the video you read the heights of the incident, the reflected and the transmitted pulses, and from them $\mathcal{R}$ and $\mathcal{T}$. A [kitchen scale]{.idx} gives the mass per length of each rope, and so the prediction. @fig:trw-lab-setup shows the set-up. The tables and the graphs of this section show simulated readings, not a measurement.

::: figure fig:trw-lab-setup {fig=m2-07-lab-setup width=1}
(a) The set-up, to scale except for the phone and the broom handle. A light rope runs from a door handle to a join with a heavy rope, which goes over a broom handle on two chair backs to a bag of water. Two strips of tape on the floor mark $M_1$ and $M_2$, and a metre stick stands behind the join. (b) The ropes near the join in three frames of the video of a pulse from the light rope.
:::

## Three tests

At one tension, $Z = \sqrt{F_\mathrm{T}\mu}$ gives $Z_2/Z_1 = \sqrt{\mu_2/\mu_1}$. The tension cancels, so you do not have to measure it. The kitchen scale and @eq:trw-coefficients then predict $\mathcal{R}$ and $\mathcal{T}$ for each join, and the lab compares the video with them in three ways.

The first test is the sign and the size of each coefficient. A pulse from the light rope comes back upside down, and a pulse from the heavy rope comes back upright. The transmitted pulse is always upright, and it is higher than the incident pulse when it goes into the light rope.

The second test uses the first condition at the join, $1 + \mathcal{R} = \mathcal{T}$, so $\mathcal{T} - \mathcal{R} = 1$ for every join. A real rope loses a little energy to [friction inside it]{.idx key="rope!losses in"} and to the air, so a pulse gets lower as it moves. The camera does not read the pulses at the join, but at two marks on the floor, $M_1$ and $M_2$, each \qty{0.80}{m} from the join. The reflected and the transmitted pulse have each moved \qty{1.60}{m} more than the incident pulse when you read them. If the rope makes each height smaller by the same factor over this path, then the measured $\mathcal{T} - \mathcal{R}$ is that factor.

The third test is free of the loss. Divide $\mathcal{R}$ by $\mathcal{T}$:
$$ \frac{\mathcal{R}}{\mathcal{T}} = \frac{Z_1 - Z_2}{2Z_1} , \qquad\text{so}\qquad \frac{Z_2}{Z_1} = 1 - 2\,\frac{\mathcal{R}}{\mathcal{T}} . $$ {#eq:trw-lab-ratio}
A loss that makes both pulses smaller by the same factor does not change the ratio. So the video by itself gives $Z_2/Z_1$, which you can compare with the kitchen scale.

Two parts of the set-up need care. The first is the join. A heavy knot is a small mass on the string, and a mass reflects a short pulse even between two equal ropes (@exr:trw-bead). Join the ends of the ropes with a short loop of strong thread, not with a knot of the ropes. A loop of thread adds about \qty{0.1}{g}. The second is the length of the pulse. At the mark $M_1$ the incident pulse must pass before the reflected pulse comes back, so the pulse must be shorter than \qty{1.60}{m}. A sharp blow with the side of the hand gives a pulse that lasts about \qty{20}{ms}. On the fastest rope of the run below, at \qty{44.7}{m/s}, it is about \qty{0.9}{m} long.

At 240 frames per second the pulse on the fastest rope moves \qty{0.19}{m} from one frame to the next. Its crest is seldom exactly above a mark. Read the height of the crest in the frame in which the crest is nearest to the mark. The program [Tracker]{.idx} sets the scale from the metre stick and gives the height of a point that you click, to about \qty{1}{mm}.

::: lab lab:trw-rope-join (A pulse at a join of two ropes) {kind=home kit=phone}
*Goal.* Measure the reflection and the transmission coefficients at the join of two ropes, from each side. Compare them with @eq:trw-coefficients and the masses per length from a kitchen scale, and find the loss of the rope between the two marks.

*Kit.* Three ropes, each \qty{3}{m} long: a light cord of about \qty{20}{g/m}, a thicker clothesline of about \qty{80}{g/m}, and a thin cord of about \qty{10}{g/m}. Strong thin thread. A strong bag that holds \qty{2}{L} of water. A broom, two chairs and a door with a handle. A kitchen scale, a tape measure and a metre stick. A phone that films slow-motion video at 240 frames per second, a stack of books, and the free program Tracker on a computer.

*Steps.*

1. Weigh each rope on the kitchen scale and measure its length. Its mass divided by its length is $\mu$.
2. Join the end of the light cord to the end of the clothesline with a short loop of thread. Tie the free end of the light cord to the door handle. Lay the broom handle across the backs of two chairs, about \qty{5.5}{m} from the door, at the height of the handle. Lay the clothesline over it and tie the bag to its end.
3. Fill the bag with \qty{2}{L} of water. The tension is then about \qty{20}{N}, but you do not need its value.
4. Put two strips of tape on the floor under the ropes, $M_1$ and $M_2$, each \qty{0.80}{m} from the join. Tape the metre stick upright to a chair close behind the join.
5. Set the phone on the books, about \qty{2.5}{m} to the side of the ropes, so that $M_1$, $M_2$ and the metre stick are in the picture. Start a slow-motion video.
6. Strike the light cord sharply with the side of your hand, about \qty{1}{m} from the door. Send five pulses, a few seconds apart.
7. Strike the clothesline in the same way, about \qty{1}{m} from the broom handle, and send five more pulses.
8. Replace the light cord with the thin cord, and repeat steps 5 to 7.
9. Last, join two equal pieces of one rope and send a few pulses. The join should reflect a pulse of less than \qty{1}{mm}.
10. Open the video in Tracker. Set the scale with the metre stick. For each pulse, find the frame in which the crest of each pulse is nearest to its mark, and read its height above or below the rope at rest. The incident and the reflected pulse are read at the mark on the side of the blow, and the transmitted pulse at the other mark.

::: safety
Tie the rope to the door handle well, and check that the broom handle holds the bag before you let go. Keep your feet out from under the bag, and keep your face out of the line of the ropes.
:::
:::

## The analysis

*Simulated readings.* The readings in the table of this section are simulated readings, not a measurement. They were computed from @eq:trw-coefficients, with a loss of 4 percent of the height over \qty{1.60}{m} of rope and a random error of about \qty{0.4}{mm} in each mean height. Make your own runs and use your own numbers.

In the simulated run the kitchen scale gives \qty{0.0200}{kg/m} for the light cord, \qty{0.0800}{kg/m} for the clothesline and \qty{0.0100}{kg/m} for the thin cord. For each join and each side, the table gives the ratio $Z_2/Z_1 = \sqrt{\mu_2/\mu_1}$ from the scale. It also gives the mean heights of five pulses: $h_\mathrm{i}$ for the incident pulse, $h_\mathrm{r}$ for the reflected pulse and $h_\mathrm{t}$ for the transmitted pulse. A height below the rope at rest is negative. The measured coefficients are $\mathcal{R} = h_\mathrm{r}/h_\mathrm{i}$ and $\mathcal{T} = h_\mathrm{t}/h_\mathrm{i}$. The last two columns give the prediction of @eq:trw-coefficients.

| pulse from, into | $Z_2/Z_1$ | $h_\mathrm{i}$ (mm) | $h_\mathrm{r}$ (mm) | $h_\mathrm{t}$ (mm) | $\mathcal{R}$ | $\mathcal{T}$ | predicted $\mathcal{R}$ | predicted $\mathcal{T}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| light cord, clothesline | 2.00 | 42.4 | -13.2 | 27.3 | -0.31 | 0.64 | -0.33 | 0.67 |
| clothesline, light cord | 0.50 | 37.6 | 12.0 | 48.2 | 0.32 | 1.28 | 0.33 | 1.33 |
| thin cord, clothesline | 2.83 | 45.2 | -20.9 | 22.9 | -0.46 | 0.51 | -0.48 | 0.52 |
| clothesline, thin cord | 0.35 | 36.3 | 16.6 | 51.3 | 0.46 | 1.41 | 0.48 | 1.48 |

In the first row, $Z_2/Z_1 = \sqrt{0.0800/0.0200} = 2.00$, so $\mathcal{R} = (1 - 2)/(1 + 2) = -0.33$ and $\mathcal{T} = 2/3 = 0.67$. The video gives $\mathcal{R} = -13.2/42.4 = -0.31$ and $\mathcal{T} = 27.3/42.4 = 0.64$. A random error of \qty{0.4}{mm} in each height gives an error of about 0.01 in each coefficient. @fig:trw-lab-fit (a) shows the four pairs against the curves of @eq:trw-coefficients.

::: figure fig:trw-lab-fit {fig=m2-07-lab-fit width=1}
Simulated readings of the lab, not a measurement. (a) The measured reflection and transmission coefficients of the four runs, against the ratio of the impedances from the kitchen scale, with the curves of @eq:trw-coefficients. (b) The difference $\mathcal{T} - \mathcal{R}$ of each run. At the join it is 1, and the dashed line is the mean of the four runs.
:::

The first test passes. Each sign agrees with the prediction, and each transmitted pulse into a lighter rope is higher than the incident pulse. But each measured value is 2 to 5 percent smaller in size than the prediction, and this is more than the random error. The second test shows why. $\mathcal{T} - \mathcal{R}$ is $0.64 + 0.31 = 0.95$ in the first row, and 0.96, 0.97 and 0.95 in the others (@fig:trw-lab-fit (b)). The mean is 0.96, not 1: over \qty{1.60}{m} the ropes make the height of a pulse about 4 percent smaller. Divide each measured coefficient by 0.96. The first row gives $-0.31/0.96 = -0.32$, and the four values of $\mathcal{R}$ become $-0.32$, $0.33$, $-0.48$ and $0.48$. Each is within 0.01 of the prediction.

The third test needs no correction. By @eq:trw-lab-ratio the first row gives $Z_2/Z_1 = 1 - 2 \times (-0.31)/0.64 = 1.97$, and the other rows give 0.50, 2.80 and 0.35. The kitchen scale gives 2.00, 0.50, 2.83 and 0.35. The square of the first value, 3.88, is the ratio of the masses per length that the video gives, against 4.00 from the scale.

The energy shows the loss too. With the measured coefficients, $\mathcal{R}^2 + (Z_2/Z_1)\,\mathcal{T}^2$ is $0.31^2 + 2.00 \times 0.64^2 = 0.92$ for the first row, and 0.92, 0.95 and 0.91 for the others, not 1 as in @eq:trw-energy. The energy of a pulse goes as the square of its height, and $0.96^2 = 0.92$. So the join keeps the energy, and the missing energy went into the ropes between the marks.

## The uncertainty

The random error of each coefficient is about 0.01, and the mean loss factor 0.96 has a random error of about 0.005. Two [systematic errors]{.idx key="systematic error"} can move the results. The loss need not be the same on the two ropes. A thin cord rubs against the air more for its mass than a clothesline, so a pulse on it can lose more. To test this, read the height of one pulse at two points on one rope, \qty{1.6}{m} apart, before it reaches the join. The second error is the mass of the join. By @exr:trw-bead, a mass $m$ at the join reflects a fraction of about $m/(2Z\tau)$ of a pulse that rises in the time $\tau$. A pulse of \qty{20}{ms} rises in about \qty{10}{ms}. For a loop of \qty{0.1}{g} on the light cord the fraction is less than one percent. A knot of the ropes themselves can have a mass of a few grams, and it reflects 20 percent or more. Step 9 tests the join.

::: check chk:trw-rope-join
1. In which runs is the reflected pulse upside down, and why?
2. Why does the ratio $\mathcal{R}/\mathcal{T}$ not depend on the loss of the rope between the marks?
3. In the second row, find the fraction of the energy that the transmitted pulse carries, with the predicted and with the measured $\mathcal{T}$. Why do the two values differ?
:::
