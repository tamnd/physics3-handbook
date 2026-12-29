---
title: "Lab: two pendulums on one string"
---

In the lab of M2 two bottles hung from one cord, and you took care that they were equal. Now you spoil this on purpose. You make one pendulum longer, step by step, and see how much of the swing still goes over. The curve that you find is the Rabi formula, and some nuts and a string are all it needs.

::: lab lab:tdp-pendulums (A share that depends on the detuning) {kind=home kit=kitchen}
*Goal.* Measure which share of the energy goes from one pendulum to the other, against the difference of their lengths. Compare with @eq:tdp-exchange.

*Kit.* Six equal metal nuts, as large as you can find. $\qty{1}{m}$ of soft string and $\qty{2}{m}$ of sewing thread. Two chairs with backs of the same height, and heavy books. A ruler, a pen, and the clock of a phone.

*Get ready.*

1. Put the chairs back to back, $\qty{60}{cm}$ apart, with books on the seats. Tie the string to one chair. Wind the other end around the back of the second chair, so that you can let some string out.
2. Tie three nuts together for each pendulum. Hang both from the string with thread, $\qty{20}{cm}$ apart and equally far from the middle, @fig:tdp-lab-setup.
3. Make each thread $\qty{50.0}{cm}$ long, from the string to the middle of the nuts. The two lengths must agree to $\qty{1}{mm}$.
4. Mark thread 2 with the pen at $\qty{1}{cm}$, $\qty{2}{cm}$ and so on up to $\qty{5}{cm}$ beyond this length. Later you will tie the nuts at these marks. Use a bow, which opens easily.
5. Let out string until the two threads hang from points that lie $\qty{4}{cm}$ below the line between the chairs. Then fix the string.
6. Lay the ruler on a pile of books, close under the nuts. It must point across the string, in the direction of the swing.

*The time of the exchange.*

7. Hold pendulum 2 still. Pull pendulum 1 to the side by $\qty{5}{cm}$, across the string. Let both go, and start the clock.
8. Stop the clock when pendulum 1 rests for the first time. Do this three times and take the mean. This is $t_0$, and $\Omega = \pi/t_0$.

*The share.*

9. Make thread 2 longer by $\qty{1}{cm}$. Start as in step 7.
10. Watch pendulum 2. When its swing is largest, read its amplitude $A_2$. At the same moment pendulum 1 has its smallest swing. In a second run read this one, $A_1$. Note the time of the largest swing too.
11. Calculate the share $S = A_2^2/(A_1^2 + A_2^2)$.
12. Repeat steps 9 to 11 for 2, 3, 4 and $\qty{5}{cm}$.

::: figure fig:tdp-lab-setup {fig=q2-13-pendulums width=0.9}
The set-up, seen from the front. Both pendulums swing towards you and away from you. The string sags by $\qty{4}{cm}$, and pendulum 2 has a longer thread.
:::

::: safety
Put the books on the chairs before you tie the string. Keep your eyes away from the swinging nuts, and take the string down when you are done, so that nobody runs into it.
:::
:::

## What the formula says

The two pendulums are the two states. The share of the energy is the probability, and the string is the coupling. The detuning is the difference of the two angular frequencies.

A pendulum with the angular frequency $\omega$ acts like one of the length $\ell = g/\omega^2$. For our set-up ten swings take $\qty{14.55}{s}$. This gives $\omega = \qty{4.32}{rad/s}$ and $\ell = \qty{52.6}{cm}$, a little more than the thread, because the string gives way. If the thread gets longer by $\Delta L$, the detuning is
$$ \delta = \sqrt{\frac{g}{\ell}} - \sqrt{\frac{g}{\ell + \Delta L}} . $$ {#eq:tdp-lab}
One centimetre makes $\qty{0.040}{rad/s}$. That is one part in a hundred.

*Why the share is safe.* The air takes energy from both pendulums. But you read both amplitudes at the same moment, so the loss drops out of $S$.

## What you should see

@eq:cpl-lab-modes of M2 gives the coupling. With a span of $\qty{60}{cm}$, a distance of $\qty{20}{cm}$ and a sag of $\qty{4}{cm}$ the first rest comes after $t_0 = \qty{28.7}{s}$. So $\Omega = \qty{0.109}{rad/s}$. The rest of @tbl:tdp-lab follows from this one number. These values are calculated, not measured.

| $\Delta L$ (cm) | $\delta$ (rad/s) | Share by the formula | Time to the largest swing (s) |
| --- | --- | --- | --- |
| 0 | 0 | 1.00 | 28.7 |
| 1 | 0.040 | 0.88 | 27 |
| 2 | 0.080 | 0.65 | 23 |
| 3 | 0.118 | 0.46 | 20 |
| 4 | 0.155 | 0.33 | 17 |
| 5 | 0.192 | 0.24 | 14 |

: What the Rabi formula promises for the lab. {#tbl:tdp-lab}

::: figure fig:tdp-lab-traces {fig=q2-13-lab-traces width=1}
The swings of the two pendulums, calculated without air. (a) Equal lengths. Pendulum 1 comes to rest, and everything goes over. (b) Pendulum 2 is $\qty{3}{cm}$ longer. Less goes over, and it comes back sooner.
:::

*The share falls.* One centimetre does little. With three centimetres less than half goes over. The scale is set by the coupling: at $\delta = \Omega$ the share is one half.

*The time falls too.* A larger detuning makes the exchange smaller *and* faster, @fig:tdp-lab-traces. Many people expect it to be slower.

*Waiting does not help.* After the largest swing of pendulum 2 the energy goes back. Pendulum 1 never comes to rest.

::: figure fig:tdp-lab-share {fig=q2-13-lab-share width=1}
The share of the energy that goes over, against the extra length of thread 2. Line: @eq:tdp-exchange with $\Omega = \qty{0.109}{rad/s}$. Points: a full calculation with the two modes of the string.
:::

*How good is the formula?* A full calculation gives shares that are up to 0.03 lower, @fig:tdp-lab-share. The longer thread also makes the coupling a little weaker, and the formula does not know this. Your readings will scatter by more. An error of $\qty{2}{mm}$ in each amplitude changes a share near one half by about 0.05.

*What can go wrong.* If pendulum 1 does not come to rest with equal threads, then the threads are not equal. Shorten the longer one by a millimetre or two. If the swing turns into an ellipse, you have not pulled exactly across the string.

*What the lab does not show.* The pendulums are not quantum objects. You see the share at each moment, and looking changes nothing. An atom is different. If you look, you find *all* of the energy in state 1 or all of it in state 2. The formula gives the probabilities. The equation is the same, and its meaning is different.

::: check chk:tdp-lab
1. You let out more string, so that the sag gets larger. How do $t_0$ and the share for $\Delta L = \qty{3}{cm}$ change?
2. A friend makes thread 2 shorter by $\qty{2}{cm}$, not longer. What does the friend see?
3. In the lab nothing pushes with a rhythm. Which section of the chapter does it belong to, and why does it give the Rabi formula all the same?
:::
