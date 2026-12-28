---
title: "Lab: a ruler ladder"
---

Can you test @eq:trq-ladder without a real ladder? A ruler that leans on a heavy box is a small ladder. It slips on a table as a ladder slips on a floor. You find $\mu_s$ from the place where it slips. Then you tape coins low or high on it, and do it again.

## The ruler with coins

The foot of the ruler stands at the distance $d$ from the box, and its top touches the box at the height $h$, @fig:trq-lab-forces. Here $\theta$ is the angle of the ruler to the table, so $\tan\theta = h/d$. The forces are those of @sec:trq-ladder. Coins move the centre of gravity to the fraction $f$ of the length from the foot, and $f = 1/2$ for a bare ruler.

About the foot, as in @der:trq-ladder, the weight has the lever arm $f d$, and the push of the box has the lever arm $h$. So $F_W h = F_g f d$, while $F_N = F_g$ and $F_{f,s} = F_W$. The ruler slips when $F_{f,s}$ reaches $\mu_s F_N$, so at the slip
$$ \mu_s = \frac{f d}{h} . $$ {#eq:trq-ruler}
With $f = 1/2$, this is @eq:trq-ladder at its limit. Coins high raise $f$, and the ruler slips at a steeper angle, but $\mu_s$ must stay the same.

::: figure fig:trq-lab-forces {fig=s15-09-lab-forces width=0.6}
The ruler with coins near its top, as it starts to slip, with its four forces and the axis at the foot. Look at the lever arms: $f d$ for the weight and $h$ for the push of the box.
:::

Measure $h$ and $d$, not the angle. Read to \qty{1}{mm}, they give $\mu_s$ to about 0.003, while a protractor read to \qty{1}{°} gives only 0.014.

## The lab

::: lab lab:trq-ladder (A ruler ladder) {kind=home kit=kitchen}
*Goal.* Find $\mu_s$ between a ruler and a table from the place where the ruler slips, with coins in three places.

*Kit.* A ruler of \qty{30}{cm}, two equal coins and a round pencil. A box taller than the ruler and full of books, or a wall. A plastic file pocket, a tape measure, sticky tape, and a clean, dry table.

*Set-up.* Set up the lab as in @fig:trq-lab-setup. Tape the file pocket flat on the face of the box. Tape the tape measure flat on the table, square to the box, with its zero at the face.

::: figure fig:trq-lab-setup {fig=s15-09-lab-setup width=0.9}
The set-up of the lab (not to scale). (a) The side view: the ruler leans on the plastic sheet, with its foot on the tape measure. (b) The view from above. Look at the edge of the ruler: it lies along the tape, square to the box.
:::

*Steps.*

1. Write down your prediction. Do coins near the top make the ruler slip at a steeper angle or a shallower one?
2. Balance the ruler across the pencil (@sec:cmo-balance). Measure the balance point $x_b$ from the end of the ruler, not from the 0 of its scale. Then $f = x_b/L$, with $L$ the full length.
3. Stand the foot on the tape, with the edge of the ruler along it. Lean the top on the plastic at about \qty{70}{°}, and let go gently.
4. Lift the ruler, set its foot \qty{2}{mm} further out, lean it again, and wait \qty{5}{s}. Never push the foot along the table, because your hand then slides it.
5. Do step 4 until the foot slides out and the ruler falls. If the ruler twists off the tape, set it again.
6. Read $d$ and $h$ to \qty{1}{mm} at the last place where the ruler stood. Check that $h^2 + d^2$ is close to $L^2$.
7. Do steps 3 to 6 five times. Start each run about \qty{1}{cm} before the last slip.
8. Tape the two coins, stacked, flat on the upper face of the ruler, centred \qty{4.0}{cm} from the foot end. Do steps 2 to 7.
9. Move the coins to \qty{27.0}{cm} from the foot end, and do steps 2 to 7.
10. Find $\mu_s = f d/h$ for each run, and the mean and half the range of each set (@sec:msr-how-sure).
11. Take off the file pocket, and do one set with the bare ruler on the bare box.

::: safety
The ladder of this lab is a ruler against a box. Nobody climbs a real ladder for the lab, not even to test the 75 degree rule of @sec:trq-ladder. A ladder that slips hurts its climber.
:::
:::

Use a box taller than the ruler, since a push from its top edge is not level. The ruler pushes on the box with at most about \qty{0.12}{N}. A box of books holds this easily, but an empty box may slide. Static friction grows with the time of rest [@persson2000], so wait the same \qty{5}{s} each time, and never tap the table.

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It used a ruler of \qty{31.0}{cm} and \qty{20}{g}, two coins of \qty{5}{g}, and $\mu_s = 0.40$ with a spread of 0.015 from run to run. Your own readings will differ.

| Run | $d$ (cm) | $h$ (cm) | $\mu_s = d/(2h)$ |
| --- | --- | --- | --- |
| 1 | 19.4 | 24.2 | 0.401 |
| 2 | 19.0 | 24.5 | 0.388 |
| 3 | 19.4 | 24.2 | 0.401 |
| 4 | 19.0 | 24.5 | 0.388 |
| 5 | 18.4 | 25.0 | 0.368 |

: The simulated readings for the bare ruler, with $f = 0.500$, at the last place where it stood. {#tbl:trq-lab-plain}

The mean of the five values is 0.389, and half their range is $(0.401 - 0.368)/2 = 0.017$. So the bare ruler gives $\mu_s = 0.39 \pm 0.02$ (@sec:msr-how-sure).

| Set | $f$ | $\mu_s$ of the five runs | Mean | Result | Slip angle |
| --- | --- | --- | --- | --- | --- |
| No coins | 0.500 | 0.401, 0.388, 0.401, 0.388, 0.368 | 0.389 | 0.39 ± 0.02 | \qty{52}{°} |
| Coins low | 0.377 | 0.400, 0.409, 0.400, 0.402, 0.359 | 0.394 | 0.39 ± 0.03 | \qty{44}{°} |
| Coins high | 0.623 | 0.382, 0.399, 0.387, 0.378, 0.415 | 0.392 | 0.39 ± 0.02 | \qty{58}{°} |

: The simulated results of the three sets. The slip angle comes from $\tan\theta = f/\mu_s$, with the mean. {#tbl:trq-lab-sets}

::: figure fig:trq-lab-plot {fig=s15-09-lab-plot width=0.9}
The simulated values of $\mu_s$, five runs in each set, with the result of each set and its uncertainty. The dashed line is the 0.40 that the computer used. Look at the three results: they agree, though the slip angles differ.
:::

## What the lab shows

All three sets give 0.39 within their uncertainties, while the slip angle moves by \qty{14}{°}, @fig:trq-lab-plot. So $\mu_s$ belongs to the ruler and the table, and the slip angle depends on where the weight acts, as for the climber of @ex:trq-ladder-climber. The results lie a little low, since each reading is the last place that held. The true slip lies up to \qty{2}{mm} further out, up to about 0.007 in $\mu_s$, and about half of that on average.

The bare box of step 11 adds friction at the top, which helps to hold the ruler up. So the computed $\mu_s$ comes out too large. With a box friction of 0.20, the model gives 0.43 for the bare ruler, 0.46 for coins low and 0.42 for coins high. Coins low show it most. The ruler then stands at its shallowest, where the friction at the top has its longest lever arm.

The plastic is not perfectly smooth either. With a friction of 0.10 at the top, the model gives 0.42 for the bare ruler, 0.43 for coins low and 0.41 for coins high. You would hardly see this within the uncertainties.

::: check chk:trq-ladder-lab
1. A bare ruler slips with its foot \qty{18.0}{cm} from the box and its top \qty{25.0}{cm} up. Find $\mu_s$.
2. Why do you lift the ruler and set it down further out, and not push its foot along the table?
3. With coins high, $f = 0.62$, on a table with $\mu_s = 0.40$. At what angle to the table does the ruler slip?
4. A friend leaves out the file pocket. The face of the box is then rough. Are the values of $\mu_s$ too large or too small? Which set shows it most?
5. Five runs give 0.41, 0.37, 0.43, 0.40 and 0.39. Write $\mu_s$ with its uncertainty.
:::
