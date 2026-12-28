---
title: Catching and hitting
---

Toss a raw egg to a friend. A friend who holds the hands stiff gets a broken egg. A friend who pulls the hands back with the egg can save it. Sport is full of moves of this kind. In this section the impulse-momentum theorem explains three of them: a catch, a landing and a hit.

## Give with the catch

When a hand catches a ball or an egg, the change of momentum is fixed. The body arrives with the momentum $m v_\text{initial}$ and ends at rest. So by @eq:imp-theorem the impulse of the hand is fixed too. The catcher can choose only the time, and through the time the force.

The hand chooses the time when it moves back with the body. Let the hand move back a distance $d$ while the body slows steadily from $v_\text{initial}$ to rest. The speed-time graph is then a triangle, and its area is the distance, $d = \tfrac12 v_\text{initial} \Delta t$ (@sec:acc-area). So the time of the stop is
$$ \Delta t = \frac{2d}{v_\text{initial}} . $$ {#eq:imp-give}
A hand that gives ten times as far makes the stop ten times as long. The impulse stays the same, so the mean force is ten times smaller.

::: example ex:imp-egg (Catching an egg)
An egg of \qty{0.060}{kg} flies level at \qty{5.0}{m/s} into a hand. Find the time of the stop and the mean force of the hand on the egg. Do this for a give of \qty{2}{cm} and for a give of \qty{20}{cm}.

Inputs: $m = \qty{0.060}{kg}$; $v_\text{initial} = \qty{5.0}{m/s}$, with the direction of the egg positive; $v_\text{final} = 0$; $d = \qty{0.02}{m}$ and \qty{0.20}{m}.

Estimate: the momentum is $0.06 \times 5 = \qty{0.3}{kg m/s}$. A stop of about \qty{0.01}{s} then needs about \qty{30}{N}.

*The change of momentum.* $\Delta p = 0 - \qty{0.060}{kg} \times \qty{5.0}{m/s} = \qty{-0.30}{kg m/s}$.

*A give of 2 cm.* By @eq:imp-give, $\Delta t = 2 \times \qty{0.02}{m} / \qty{5.0}{m/s} = \qty{0.0080}{s}$. Then $F_\text{avg} = \Delta p / \Delta t = \qty{-0.30}{kg m/s} / \qty{0.0080}{s} = \qty{-37.5}{N}$, about \qty{-38}{N}.

*A give of 20 cm.* $\Delta t = 2 \times \qty{0.20}{m} / \qty{5.0}{m/s} = \qty{0.080}{s}$, and $F_\text{avg} = \qty{-3.75}{N}$, about \qty{-3.8}{N}.

Units: a kilogram metre per second divided by a second is a kilogram metre per second squared, which is a newton.

Check: the weight of the egg is $\qty{0.060}{kg} \times \const{g} = \qty{0.589}{N}$. The stiff hand pushes with about 64 times this weight, and the soft hand with about 6 times. The minus sign shows that the hand pushes against the motion. The weight acts at right angles to the line of the egg, so it does not change the momentum along the line.
:::

::: figure fig:imp-catch {fig=s15-06-catch width=0.9 interactive=imp-catch}
A catch, with the direction of the egg positive. (a) The egg meets a cupped hand, which moves back a distance $d$ with it, to the dashed hand. The push of the hand on the egg points against the motion. (b) The speed of the egg against the time, for a give of \qty{2}{cm} and of \qty{20}{cm}. The area of each triangle is its give.
:::

In the moving version of @fig:imp-catch you set the distance $d$ that the hand moves back, and the time and the force update.

## Landing on bent knees

A jump down from a wall ends with a stop on the ground. A person of \qty{60}{kg} who drops a height $h = \qty{1.0}{m}$ reaches the ground at $v = \sqrt{2 g h} = \qty{4.43}{m/s}$ (@eq:cen-conservation). Take up as the positive direction. The momentum before the stop is then $\qty{60}{kg} \times (\qty{-4.43}{m/s}) = \qty{-266}{kg m/s}$.

The legs set the distance of the stop, @fig:imp-landing. With straight legs the body stops in about \qty{1}{cm}, and with bent knees in about \qty{0.3}{m}. These are typical values, and a real landing differs from person to person. By @eq:imp-give the stop takes \qty{4.5}{ms} with straight legs and \qty{0.135}{s} with bent knees. The mean net force is $\Delta p / \Delta t$, so it is \qty{58.9}{kN} with straight legs and \qty{1.96}{kN} with bent knees, both up.

::: figure fig:imp-landing {fig=s15-06-landing width=1}
A person lands from a jump, with up positive. (a) With straight legs, the hips stop within about \qty{1}{cm}. (b) With bent knees, the hips sink a distance $d$ of about \qty{0.3}{m} from the dashed line. The arrow at the heel is the push of the ground on the person, not to scale.
:::

The net force is not the force of the ground. The ground pushes up on the feet, and the weight of \qty{589}{N} pulls down. So the push of the ground is the net force plus the weight. It is \qty{59.4}{kN} with straight legs and \qty{2.55}{kN} with bent knees, about 100 body weights against about 4. Bent knees make the push of the ground more than 20 times smaller.

## Hitting a ball

A bat or a racket uses the same law the other way round. It must give the ball a large change of momentum, and the contact is short. The time of the contact is set mostly by how stiff the ball and the bat are, not by the swing. In a test by Rod Cross, a baseball stayed on a bat for about \qty{1.5}{ms} [@cross1998]. A tennis ball stays longer on the soft strings of a racket, about \qty{4.0}{ms} in @ex:imp-racket.

In \qty{1.5}{ms}, a bat at a typical \qty{30}{m/s} moves only \qty{4.5}{cm}. The jolt of the hit takes about \qty{1}{ms} to run along the bat to the hands [@cross1998]. So most of the contact is over before the hands feel the ball.

So why do coaches ask for a long follow-through? A player who plans to stop the bat at the ball starts to slow it before the hit. A full follow-through keeps the bat at full speed through the whole contact. It does not make the contact much longer. It makes the bat faster at the moment of the hit, so the ball gets a larger change of momentum.

::: check chk:imp-sport
1. A hand catches a ball of \qty{0.40}{kg} that moves at \qty{10}{m/s}. The hand moves back \qty{0.25}{m} as the ball slows steadily. Find the time of the stop.
2. Find the mean force of the hand on the ball of question 1, with the direction of the ball positive.
3. A goalkeeper lets the hands give with the ball. Use impulse to explain why the ball hurts less.
4. A pupil of \qty{50}{kg} lands at \qty{4.0}{m/s} and stops in \qty{0.20}{s}. Take up as positive. Find the mean net force on the pupil and the push of the ground.
5. Does a long follow-through make the contact of the bat and the ball much longer? Give your reason.
:::
