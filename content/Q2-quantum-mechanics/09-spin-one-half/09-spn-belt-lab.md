---
title: "Lab: a belt that needs two turns"
---

Is there a thing at home that comes back only after two turns? There is, and you may be wearing it. In this lab you twist a belt and try to get the twist out again. The rule of the game is simple, and the result is hard to believe before you have seen it.

::: lab lab:spn-belt (One turn and two turns) {kind=home kit=kitchen}
*Goal.* Find out which twists of a belt can be undone without turning its ends.

*Kit.* A belt of leather or cloth, about a metre long, with a buckle. A heavy book, a table, a strip of coloured tape and a pen.

*Get ready.*

1. Stick the tape along the middle of one face of the belt. This is the marked face.
2. Lay the end without the buckle on the table, with the marked face up. Put the book on it. The rest of the belt sticks out over the edge of the table, towards you.
3. Hold the buckle so that the belt is straight and level, with the marked face up all along, @fig:spn-lab-steps (a). Put a small piece of tape on the upper side of the buckle, and draw an arrow on it that points to the book.

*The rule.* First you twist the belt by turning the buckle. After that the buckle may move anywhere, but it may not turn. Its arrow must always point in the direction from you to the table, and its tape must always look up.

*One turn.*

4. Turn the buckle once around the line of the belt, by $360°$. Pull the belt straight and look at it. The marked face goes out of sight once and comes back. The belt has one full twist.
5. Now keep the rule. Bring the buckle nearer to the book, so that the belt hangs slack in a loop. Lead the buckle once around the belt: under the loop to the other side, and over it back again. Pull straight and count the twists.
6. Try the other way round, over first and then under. Try twice in a row. Give yourself five minutes to get a flat belt.

*Two turns.*

7. Start again from the flat belt. Turn the buckle twice in the same sense, by $720°$. Pull straight and count: two twists.
8. Lead the buckle once around the belt as in step 5. Pull straight. If you find four twists, go back and lead it the other way round.

*More turns.*

9. Do the same after three turns and after four. For each start write down every number of twists that you can reach. Count twists in the other sense as negative.

::: figure fig:spn-lab-steps {fig=q2-09-lab-steps width=1}
The belt after two turns. (a) Flat, before the twist. (b) With two full twists. (c) Slack, with the buckle on its way around the belt. The dashed line is the whole of this way. (d) Pulled straight again. The marked face is red. The buckle has not turned between (b) and (d).
:::

::: safety
The book must lie so that it cannot fall on your feet when you pull. Do not let the buckle go while the belt is tight, because it can hit your face.
:::
:::

## What you should see

After one turn the twist does not go away. When you lead the buckle around the belt, the twist turns into a twist in the other sense. Lead it back, and the old one returns. But two twists go away completely, with one round of the buckle.

| Turns of the buckle | Twists that you can reach | Flat belt? |
| --- | --- | --- |
| 1 | 1, $-1$, 3 and so on | no |
| 2 | 2, 0, 4 and so on | yes |
| 3 | 3, 1, $-1$ and so on | no |
| 4 | 4, 2, 0 and so on | yes |

: What a belt can do when its ends do not turn. {#tbl:spn-belt}

Every round changes the number of twists by two, up or down, @fig:spn-lab-ladder. So an even number can go to zero, and an odd number cannot. Nothing else about the twist survives. A belt remembers only whether the buckle has turned an even or an odd number of times.

::: figure fig:spn-lab-ladder {fig=q2-09-lab-ladder width=0.8}
The numbers of twists that you can reach from each other. Each arrow is one round of the buckle around the belt. Zero is a flat belt.
:::

## What the belt has to do with a spin

Look along the belt from the book to the buckle. At each place the belt stands in some position in space, turned a little against the place before. So a belt is a list of turns that starts and ends in the same position. If you move the belt, you change the list a little at each place. The two ends stay as they are.

Now give the same list of turns to a spin one half, one small turn after the other. At the end the direction is back, so the state has the factor $+1$ or $-1$ (@eq:spn-full-turn). What happens to this factor when you move the belt? A small change of the list can change the end of the calculation only a little. But the factor can be only $+1$ or $-1$, and there is no way from one to the other in small steps. So it cannot change at all.

A flat belt means no turn, and its factor is $+1$. The belt with one twist has the factor $-1$. So no movement of the belt can take one into the other, and you may stop trying. This is a proof, and it uses the Pauli matrices to say something about a belt. For two twists the factor is $+1$, and nothing is in the way. That it does go away is what your hands have shown.

*What the lab does not show.* No spin was measured here. The belt shows a fact about turns in space: one full turn is something else than no turn, and two full turns are not. A spin one half is a thing that feels the difference. That nature has such things is shown by the magnet and by the neutrons, and not by a belt.

*What can go wrong.* If your two twists do not go away, the buckle has probably turned in your hand. Watch the arrow on it. If a friend looks from the side and calls "stop" when the arrow moves, it goes better.

::: check chk:spn-belt
1. You turn the buckle twice to the right and once to the left. Can the belt become flat?
2. Someone gets one twist out of a belt within a few seconds. What do you look at when they do it again?
3. Which factor does a spin one half get from five full turns around the same axis?
:::
