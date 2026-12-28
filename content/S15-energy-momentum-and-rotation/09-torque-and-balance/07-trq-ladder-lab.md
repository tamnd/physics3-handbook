---
title: "Lab: a ruler ladder"
---

Can you test @eq:trq-ladder without a real ladder? A ruler that leans on a heavy box is a small ladder. It slips on the table as a real ladder slips on a floor. In this lab you find $\mu_s$ between the ruler and the table from the place where the ruler slips. Then you tape coins low or high on the ruler and do it again. The slip angle changes, but the model says that $\mu_s$ must stay the same.

## The ruler with coins

The foot of the ruler stands on the table at the distance $d$ from the face of the box. Its top touches the box at the height $h$, @fig:trq-lab-forces. In this lab $\theta$ is the angle of the ruler to the table, so $\tan\theta = h/d$. The forces are those of @sec:trq-ladder. The table gives the normal force $F_N$ and the static friction $F_{f,s}$ at the foot, and the box gives the push $F_W$ at the top. The weight $F_g$ of the ruler and its coins acts at their centre of gravity. Let that point lie at the fraction $f$ of the length from the foot, so $f = 1/2$ for a bare ruler.

Take the torques about the foot, as in @der:trq-ladder. The weight has the lever arm $f d$, and the push of the box has the lever arm $h$, so $F_W h = F_g f d$. Force balance gives $F_N = F_g$ and $F_{f,s} = F_W$. The ruler starts to slip when $F_{f,s}$ reaches $\mu_s F_N$, so at the slip
$$ \mu_s = \frac{f d}{h} . $$ {#eq:trq-ruler}
For a bare ruler, $f = 1/2$ and $d/h = 1/\tan\theta$, and @eq:trq-ruler is @eq:trq-ladder at its limit. Coins high raise $f$, so the ruler slips at a steeper angle. Coins low lower $f$, and the ruler holds at a shallower angle. If the model is right, all three sets give the same $\mu_s$.

::: figure fig:trq-lab-forces {fig=s15-09-lab-forces width=0.6}
The ruler with coins near its top, at the moment it starts to slip, with its four forces and the axis at the foot. Look at the two lever arms about the foot: $f d$ for the weight and $h$ for the push of the box.
:::

You measure $h$ and $d$, not the angle. A protractor read to \qty{1}{°} moves $\mu_s$ by about 0.014, while $h$ and $d$ read to \qty{1}{mm} move it by about 0.003. A phone laid on the ruler would also move its centre of gravity.

## The lab

::: lab lab:trq-ladder (A ruler ladder) {kind=home kit=kitchen}
*Goal.* Find the coefficient of static friction between a ruler and a table from the place where the ruler slips, with coins in three places.

*Kit.* A wooden or plastic ruler of \qty{30}{cm}. A box taller than the ruler and full of books, or a wall. A plastic file pocket, a tape measure, two equal coins, sticky tape, a round pencil and a notebook. A clean, dry table.

*Set-up.* Set up the lab as in @fig:trq-lab-setup. Tape the file pocket flat on the face of the box, so that the top of the ruler rests on smooth plastic. Lay the tape measure flat on the table, square to the box, with its zero at the face, and tape it down.

::: figure fig:trq-lab-setup {fig=s15-09-lab-setup width=0.9}
The set-up of the lab (not to scale). (a) The side view: the ruler leans on the plastic sheet on the box, with its foot on the tape measure. (b) The view from above. Look at the ruler: its edge lies along the tape, square to the box.
:::

*Steps.*

1. Write down your prediction. Do coins near the top make the ruler slip at a steeper angle or a shallower one?
2. Balance the bare ruler across the pencil (@sec:cmo-balance). Measure the balance point $x_b$ from the end of the ruler, not from the 0 of its scale. Write $f = x_b/L$, with $L$ the full length, about \qty{31}{cm}.
3. Stand the foot on the tape, with the edge of the ruler along it. Lean the top on the plastic at about \qty{70}{°}, and let go gently.
4. Lift the ruler, and set its foot \qty{2}{mm} further out. Lean it on the box again, let go, and wait \qty{5}{s}. Never push the foot along the table, because then your hand slides it.
5. Do step 4 until the foot slides out and the ruler falls.
6. Read $d$ and $h$ at the last place where the ruler stood, each to \qty{1}{mm}. Hold the tape upright against the box to read $h$. Check that $h^2 + d^2$ is close to $L^2$.
7. Do steps 3 to 6 five times. Start each run about \qty{1}{cm} before the last slip.
8. Stack the coins, and tape them flat on the upper face of the ruler, centred \qty{4.0}{cm} from its foot end. Find the new balance point, and do steps 3 to 7.
9. Move the coins to \qty{27.0}{cm} from the foot end. Find the new balance point, and do steps 3 to 7 again.
10. For each run, work out $\mu_s = f d/h$. For each set, find the mean and half the range (@sec:msr-how-sure).
11. Take off the file pocket, and do one set with the bare ruler on the bare box.

::: safety
The ladder of this lab is a ruler against a box. Nobody climbs a real ladder for the lab, not even to test the 75 degree rule of @sec:trq-ladder. A ladder that slips hurts its climber.
:::
:::

The box must be taller than the ruler. If the ruler rests on the top edge of the box, that push is not level, and @eq:trq-ruler fails. The box must not move either. It takes a push of up to \qty{0.12}{N}, which a box of books holds with ease, but an empty box may slide. If the ruler twists or slides sideways off the tape, set it again. Static friction grows with the time of rest [@persson2000], so wait the same \qty{5}{s} at each place, and never tap the table. The coins sit about \qty{2}{mm} above the middle of the ruler, which makes $\mu_s$ too large by less than 0.01.

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It used a ruler of \qty{31.0}{cm} and \qty{20}{g}, two coins of \qty{5}{g}, and $\mu_s = 0.40$. It let $\mu_s$ vary by about 0.015 from run to run, moved the foot in steps of \qty{2}{mm}, and read $h$ and $d$ to \qty{1}{mm}. Your own readings will differ.

| Run | $d$ (cm) | $h$ (cm) | $\mu_s = d/(2h)$ |
| --- | --- | --- | --- |
| 1 | 19.4 | 24.2 | 0.401 |
| 2 | 19.0 | 24.5 | 0.388 |
| 3 | 19.4 | 24.2 | 0.401 |
| 4 | 19.0 | 24.5 | 0.388 |
| 5 | 18.4 | 25.0 | 0.368 |

: The simulated readings for the bare ruler, with $f = 0.500$, at the last place where it stood. {#tbl:trq-lab-plain}

The five values add up to 1.946, so their mean is 0.389. Half their range is $(0.401 - 0.368)/2 = 0.017$. With the rule of @sec:msr-how-sure, the bare ruler gives $\mu_s = 0.39 \pm 0.02$. The coin sets work in the same way.

| Set | $f$ | $\mu_s$ of the five runs | Mean | Result | Slip angle |
| --- | --- | --- | --- | --- | --- |
| No coins | 0.500 | 0.401, 0.388, 0.401, 0.388, 0.368 | 0.389 | 0.39 ± 0.02 | \qty{52}{°} |
| Coins low | 0.377 | 0.400, 0.409, 0.400, 0.402, 0.359 | 0.394 | 0.39 ± 0.03 | \qty{44}{°} |
| Coins high | 0.623 | 0.382, 0.399, 0.387, 0.378, 0.415 | 0.392 | 0.39 ± 0.02 | \qty{58}{°} |

: The simulated results of the three sets. The slip angle comes from $\tan\theta = f/\mu_s$, with the mean. {#tbl:trq-lab-sets}

::: figure fig:trq-lab-plot {fig=s15-09-lab-plot width=0.9}
The simulated values of $\mu_s$ for the three sets, five runs each, with the result of each set and its uncertainty. The dashed line is the 0.40 that the computer used. Look at the three results: they agree, while the slip angle runs from \qty{44}{°} to \qty{58}{°}.
:::

## What the lab shows

The three sets give the same coefficient, 0.39, within their uncertainties, @fig:trq-lab-plot. The slip angle moves by \qty{14}{°}, but $\mu_s$ belongs to the ruler and the table. So the angle at which a ladder slips depends on where its weight acts, as @eq:trq-ruler says. The coins high act like the climber near the top in @ex:trq-ladder-climber, and the ruler needs a steeper angle to stand. All three results lie a little under 0.40. Each reading is the last place that held, and the slip lies up to \qty{2}{mm} further out, so $\mu_s$ reads low by about 0.003.

The bare box of step 11 adds friction at the top, which @eq:trq-ruler leaves out. That friction helps to hold the ruler up, so the ruler holds at a shallower angle, and the computed $\mu_s$ comes out too large. With a box friction of 0.20, the model gives 0.43 for the bare ruler, 0.46 for coins low and 0.42 for coins high. Coins low show it most. The ruler then stands at its shallowest, where the friction at the top has its longest lever arm about the foot.

::: check chk:trq-ladder-lab
1. A bare ruler slips with its foot \qty{18.0}{cm} from the box and its top \qty{25.0}{cm} up. Find $\mu_s$.
2. Why do you lift the ruler and set it down further out, and not push its foot along the table?
3. With coins high, $f = 0.62$, on a table with $\mu_s = 0.40$. At what angle to the table does the ruler slip?
4. A friend leaves out the file pocket, so the face of the box is rough. Are her values of $\mu_s$ too large or too small? Which set shows it most?
5. Five runs give 0.41, 0.37, 0.43, 0.40 and 0.39. Write $\mu_s$ with its uncertainty.
:::
