---
title: "Lab: a rolling race"
---

@sec:moi-rolling put the four bodies of the opening in order by $I/(m r^2)$, and gave the time of each body on a board. This lab tests both: it races the bodies down a board two at a time, and films each race with a phone. Tracker then times each body, as in S14 (@sec:vel-tracker-lab). The ring of the race is a roll of tape.

## The roll of tape and the cans

A roll of tape is not a thin ring. Its mass lies between an inner radius of about \qty{38}{mm} and an outer radius of about \qty{50}{mm}. For such a thick ring, $I$ is half the mass times the sum of the squares of the two radii [@ling2016, Figure 10.20]. The roll touches the board with its outer edge, so $r$ is the outer radius. Then
$$ \frac{I}{m r^2} = \frac{1}{2}\left(1 + \frac{(\qty{38}{mm})^2}{(\qty{50}{mm})^2}\right) = \frac{1}{2}\,(1 + 0.58) = 0.79 . $$
This value lies between the 0.5 of a solid disc and the 1 of a thin ring. The cardboard core at the inner radius changes it a little. It is a little less than the 0.9 of the empty can, so the tape should beat the empty can by a small margin. A can of drink touches the board with its wall, because its two ends are a little narrower than the wall. So its $r$ is the radius of the wall, as in @sec:moi-rolling.

## Times from a video

The two bodies of a race start together when the ruler lifts. So the order needs no clock: the body that crosses the finish first has the smaller $I/(m r^2)$. At 30 frames per second, one frame lasts \qty{0.033}{s}. The start and the finish can each be off by one frame, so a time can be off by up to \qty{0.07}{s}. Most gaps between the four bodies are 0.2 to \qty{0.3}{s}, well above this. The roll of tape and the empty can differ by only about \qty{0.07}{s}, so the race between these two settles their order.

From rest, @eq:acc-x gives $d = \frac{1}{2} a t^2$ for a run of length $d$ down the board. Put in $a$ from @eq:moi-slope-a, and solve for the ratio:
$$ \frac{I}{m r^2} = \frac{g\sin\theta\; t^2}{2 d} - 1 . $$ {#eq:moi-lab-ratio}
Each mean time then gives one measured value of $I/(m r^2)$.

## The lab

::: lab lab:moi-race (A rolling race) {kind=home kit=phone}
*Goal.* Race four bodies down a board, two at a time. Find their order, the time of each body, and its $I/(m r^2)$.

*Kit.* A board about \qty{1.5}{m} long, such as a shelf, and a few books. A full can of a thin drink and an empty can of the same size, both closed. A solid rubber ball and a roll of tape. A ruler, a tape measure, masking tape and a cushion. A phone that films at 30 frames per second or more, and a high stack of books or a shelf to hold it. A computer with Tracker.

*Set-up.* Lay the board on the floor, and raise its top end on books by about \qty{13}{cm}, @fig:moi-lab-setup. Mark two lanes along the board with masking tape. Hold the ruler on its edge across the board, about \qty{15}{cm} below the top end. The bodies rest against its uphill side. Stick a strip of tape across the board \qty{1.20}{m} below the ruler, as the finish line. The run $d$ goes from the front of the bodies at the ruler to this line. Put the cushion on the floor past the bottom end. Set the phone about \qty{1.5}{m} to the side, opposite the middle of the run. Raise it to look down on both lanes, so that the near body does not hide the far one. It must see the ruler and the finish line.

::: figure fig:moi-lab-setup {fig=s15-11-lab-setup width=0.9}
The set-up of the lab (not to scale). (a) The side view. The top end of the board is at the height $h$, and the bodies rest against the uphill side of a ruler. A short mark shows the finish tape, at the distance $d$ from the front of the bodies, and a cushion stops the bodies. (b) The view from above: the board of length $L$ and two cans in their lanes against the ruler. The phone stands beside the board, opposite the middle of the run. Look at the view of the phone: it takes in the ruler and the finish tape.
:::

*Steps.*

1. Write down your prediction. Put the four bodies in order, and say whether the tape beats the empty can.
2. Measure the length $L$ of the board and the height $h$ of its top end. Find $\sin\theta = h/L$.
3. Start the video. Put the full can and the empty can against the uphill side of the ruler, one in each lane.
4. Lift the ruler straight up, fast. Note which body crosses the finish tape first.
5. Race this pair three times, and swap the lanes each time. This shows a board that tilts to one side.
6. Race the ball against the roll of tape three times in the same way.
7. Race the two winners against each other, and then the two losers. Write down the order of all four.
8. Open the video in Tracker, and check that Tracker uses the true frame rate.
9. For each race, step to the first frame in which the ruler rises. Then step to the frame in which each body reaches the finish tape.
10. Find each time from the start to the finish. Then find the mean of the three times of each body.
11. Find $I/(m r^2)$ of each body from its mean time, with @eq:moi-lab-ratio.

::: safety
Keep the board low, with its bottom end on the floor. Put a cushion or a heavy book past the bottom as a stop, so that nothing rolls away. Use only closed cans. Do not open a can that has rolled, since the drink may spray out. Clear the floor after the lab, so that nobody steps on the ball.
:::
:::

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It took a board \qty{1.50}{m} long with its top end \qty{0.130}{m} high, so $\sin\theta = 0.0867$, the sine of 5.0°. The run from the ruler to the finish tape is \qty{1.20}{m}. The computer used $g = \const{g}$ and solved the motion of each body step by step. Each body has a rolling loss, a small force against the motion of 0.2 % of its weight, or 0.4 % for the rubber ball. Each body also feels the drag of the air, which grows with the square of its speed. In the order of the table, the masses were 345, 160, 80 and \qty{15}{g}, and the frontal areas 76, 33, 25 and \qty{76}{cm^2}. The drag coefficient, a number set by the shape, was 0.8 for the cans and the tape and 0.5 for the ball. The computer then added a scatter of about \qty{0.02}{s}, and rounded each time to whole frames at 30 frames per second. Your own readings will differ.

| Body | Run 1 (s) | Run 2 (s) | Run 3 (s) | Mean (s) |
| --- | --- | --- | --- | --- |
| full can | 1.77 | 1.70 | 1.77 | 1.75 |
| solid ball | 2.07 | 2.03 | 2.00 | 2.03 |
| roll of tape | 2.27 | 2.30 | 2.27 | 2.28 |
| empty can | 2.37 | 2.43 | 2.43 | 2.41 |

: The simulated times of the four bodies over the run of \qty{1.20}{m}, three runs each, with their mean. {#tbl:moi-lab-times}

In the races for the order, the full can beat the ball by about \qty{31}{cm}. The roll of tape beat the empty can by about \qty{13}{cm}. So the order is the full can, the ball, the tape and the empty can.

For the ball, $g\sin\theta = \qty{9.81}{m/s^2} \times 0.0867 = \qty{0.850}{m/s^2}$, and @eq:moi-lab-ratio gives
$$ \frac{I}{m r^2} = \frac{\qty{0.850}{m/s^2} \times (\qty{2.03}{s})^2}{2 \times \qty{1.20}{m}} - 1 = 0.46 . $$
@tbl:moi-lab-ratio gives this value for every body, next to the closed form, and @fig:moi-lab-plot draws the times.

| Body | $I/(m r^2)$, predicted | $t$, closed form (s) | $t$, mean (s) | $I/(m r^2)$, from the mean |
| --- | --- | --- | --- | --- |
| full can | 0.04 | 1.71 | 1.75 | 0.08 |
| solid ball | 0.4 | 1.99 | 2.03 | 0.46 |
| roll of tape | 0.79 | 2.25 | 2.28 | 0.84 |
| empty can | 0.9 | 2.32 | 2.41 | 1.06 |

: The mean times of @tbl:moi-lab-times against the closed form, and the value of $I/(m r^2)$ that each mean time gives by @eq:moi-lab-ratio. {#tbl:moi-lab-ratio}

::: figure fig:moi-lab-plot {fig=s15-11-lab-plot width=0.9}
The mean time of each body over the run of \qty{1.20}{m} against its predicted $I/(m r^2)$ (simulated readings), with error bars of \qty{0.03}{s}. The curve is the closed form. Look at the points: all four sit above the curve, and the empty can sits furthest above. The vertical axis starts at \qty{1.6}{s}.
:::

## What the lab shows

The order of the race is the order of $I/(m r^2)$, as @sec:moi-rolling predicted. The full can holds more than 20 times the mass of the empty can, but the ball and the roll of tape finish between them. So the way the mass is spread sets the order, not the mass.

The mean times of the full can, the ball and the tape lie 1.5 to 2.1 % above the closed form. In @eq:moi-lab-ratio the time comes in as its square, so 2 % on $t$ is about 4 % on $1 + I/(m r^2)$. As a result, these three values come out high, by 0.04 to 0.06. The empty can is 4.1 % slow, and its value of 1.06 is more than 1. No body that rolls on its outer edge can have more than a thin ring, with all its mass at the rim. So this value itself shows a systematic error.

How large is the error of the timing? A mean time that is \qty{0.03}{s} late raises the value of the ball by 0.04, and that of the empty can by 0.05. An error of \qty{1}{mm} in $h$ changes $\sin\theta$ by 0.8 %, and the value of the empty can by about 0.02. So the timing gives the main random error.

A random error, though, pushes some values up and some down, and here all four are high. So the cause is a systematic error. The board and the bodies squash a little where they touch, so every time grows a little. The air also drags on each body, and the drag grows with the square of the speed. The empty can has a mass of only \qty{15}{g}, so the slope pulls it down the board with only \qty{0.013}{N}. Near the finish, the drag on it is about \qty{0.003}{N}, a quarter of this pull. The heavier bodies hardly feel the air. Over a longer run, the drink in the full can starts to turn with the can, so the full can falls further behind.

The values still tell the bodies apart. The roll of tape beat the empty can in every run. But their values differ by 0.22 in the lab, twice the 0.11 of the prediction, because the air slows the light empty can most. At 60 or 240 frames per second, one frame is shorter, and the error of the timing shrinks in proportion.

To test that the mass does not decide, race a solid rubber ball against a steel ball of the same size. They should reach the finish almost together, as @ex:moi-two-cans predicts for two cans of soup. Rubber loses a little more in rolling than steel.

::: check chk:moi-race-lab
1. Why does the lab release two bodies together from one ruler, and not time each body on its own?
2. On a board with $\sin\theta = 0.100$, a solid cylinder rolls \qty{1.20}{m} from rest in \qty{1.95}{s}. Find $I/(m r^2)$ from this time.
3. A phone films at 30 frames per second. How long is one frame, and by how much can a time from two frames be off?
4. A roll of tape has an inner radius of \qty{38}{mm} and an outer radius of \qty{60}{mm}. Find its $I/(m r^2)$, and say whether it beats the empty can.
5. Every value of $I/(m r^2)$ from the lab came out a little above the prediction. Give one reason.
:::
