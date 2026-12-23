---
title: When the force changes
---

In the examples of @sec:snd-method the forces stayed the same, so the acceleration stayed the same. Real pushes change. A kick grows and fades in about a hundredth of a second, and a friend who pushes you on a skateboard starts gently and lets go. The second law holds at each instant: at each time, the acceleration of a body of constant mass is $a = F_\text{net}/m$, with the net force at that time. This section reads a graph of a force that changes, and finds the motion from it.

## A force-time graph and its acceleration-time graph

A force sensor records a force many times each second. Its graph of the force against the time is a force-time graph. Divide each value of the net force by the mass, and you get the acceleration-time graph of the body. The two graphs have the same shape; only the numbers on the vertical axis change.

@fig:snd-force-graph shows a made-up push on a cart of mass $m = \qty{2.0}{kg}$ on a level floor with no friction. The push is the only force along the floor, so it is the net force. It grows steadily from 0 to \qty{4.0}{N} in the first \qty{2.0}{s}. It stays at \qty{4.0}{N} until \qty{4.0}{s}, and then it stops. Divided by \qty{2.0}{kg}, these values give an acceleration that grows from 0 to \qty{2.0}{m/s^2}, stays at \qty{2.0}{m/s^2}, and falls to 0 at \qty{4.0}{s}.

::: figure fig:snd-force-graph {fig=s14-07-force-graph width=1 interactive=snd-force-graph}
A push on a cart of \qty{2.0}{kg} on a level floor with no friction (made-up values), and the motion that it gives. Top: the force-time graph. Middle: the acceleration-time graph, the same shape divided by the mass. Bottom: the velocity-time graph. Look at the times when the force changes: the velocity graph bends up while the push grows, rises in a straight line while it is steady, and goes flat when it stops. On the site you set the largest push, the times of its rise, hold and fall, and the mass with sliders, and the two graphs below follow.
:::

## A push that grows

While the push grows, the acceleration grows. The velocity rises, and it rises faster and faster: the velocity-time graph bends up, because its slope is the acceleration (@sec:acc-velocity-graphs). While the push is steady, the acceleration is constant and the velocity graph is a straight line, as in Chapter 3.

## A push that stops

When the push stops, the net force on the cart is zero, so its acceleration is zero. The cart does not slow down: it keeps the velocity it has at that instant, as the first law says (@law:inr-first-law). Its velocity is largest when the push ends, not when the push is largest.

On a real floor, friction acts on a moving cart. In @fig:snd-push-stops a hand pushes the same cart with \qty{3.0}{N} for \qty{2.0}{s}, against a friction of \qty{1.0}{N}. While the hand pushes, $F_\text{net} = \qty{3.0}{N} - \qty{1.0}{N} = \qty{2.0}{N}$ and $a = \qty{2.0}{N} / \qty{2.0}{kg} = \qty{1.0}{m/s^2}$, so the cart reaches $\qty{1.0}{m/s^2} \times \qty{2.0}{s} = \qty{2.0}{m/s}$. When the hand lets go, only the friction is left: $F_\text{net} = \qty{-1.0}{N}$ and $a = \qty{-0.50}{m/s^2}$. The cart slows down and stops $\qty{2.0}{m/s} / \qty{0.50}{m/s^2} = \qty{4.0}{s}$ later. Once the cart is at rest, the friction is gone too, and the cart stays at rest.

::: figure fig:snd-push-stops {fig=s14-07-push-stops width=1}
A push of \qty{3.0}{N} for \qty{2.0}{s} on a cart of \qty{2.0}{kg}, against a friction of \qty{1.0}{N} (made-up values). (a) The net force against the time. (b) The acceleration, the same shape divided by the mass. (c) The velocity: it rises while the hand pushes, and falls in a straight line to zero after the hand lets go.
:::

## The velocity from the area

In @sec:acc-area the area under a velocity-time graph gave the displacement. The same idea applies to the acceleration-time graph. Over a short time $\Delta t$ the acceleration is nearly constant, so the velocity changes by $a\,\Delta t$: the area of a thin strip under the acceleration-time graph. Add the strips to get the rule. *The change of velocity between two times is the area under the acceleration-time graph between those times.* As in @sec:acc-area, an area below the time axis counts as negative.

In @fig:snd-force-graph the area under the acceleration graph from 0 to \qty{2.0}{s} is a triangle, $\frac{1}{2} \times \qty{2.0}{s} \times \qty{2.0}{m/s^2} = \qty{2.0}{m/s}$. From \qty{2.0}{s} to \qty{4.0}{s} it is a rectangle, $\qty{2.0}{s} \times \qty{2.0}{m/s^2} = \qty{4.0}{m/s}$. The cart started at rest, so it ends with $\qty{2.0}{m/s} + \qty{4.0}{m/s} = \qty{6.0}{m/s}$, the height of the flat part of the velocity graph.

::: example ex:snd-push-area (The speed after a push)
A skateboarder stands at rest on a board on level ground. The skateboarder and the board have a mass $m = \qty{50}{kg}$. A friend pushes them forward. The push grows steadily from 0 to \qty{150}{N} in \qty{0.40}{s}, stays at \qty{150}{N} for \qty{0.60}{s}, and falls steadily to 0 in \qty{0.40}{s} (made-up values). Leave out the rolling resistance; it is small. Find the speed after the push.

*One body:* the skateboarder and the board together. Along the ground, the only force is the push of the friend, so it is the net force. *An axis:* forward is positive.

The largest acceleration is $a = F_\text{net}/m = \qty{150}{N} / \qty{50}{kg} = \qty{3.0}{m/s^2}$. The acceleration-time graph has the same shape as the push: a trapezoid, @fig:snd-push-area. Its area has three parts:
$$ \frac{1}{2} \times \qty{0.40}{s} \times \qty{3.0}{m/s^2} = \qty{0.60}{m/s}, \quad \qty{0.60}{s} \times \qty{3.0}{m/s^2} = \qty{1.8}{m/s}, \quad \frac{1}{2} \times \qty{0.40}{s} \times \qty{3.0}{m/s^2} = \qty{0.60}{m/s}. $$
So $\Delta v = \qty{0.60}{m/s} + \qty{1.8}{m/s} + \qty{0.60}{m/s} = \qty{3.0}{m/s}$. The skateboarder started at rest, so the speed after the push is \qty{3.0}{m/s}.

Check: the two sloping parts together have the area of a rectangle \qty{0.40}{s} wide. So the push gives the same speed as a steady push of \qty{150}{N} for $\qty{0.60}{s} + \qty{0.40}{s} = \qty{1.00}{s}$: $\qty{3.0}{m/s^2} \times \qty{1.00}{s} = \qty{3.0}{m/s}$.
:::

::: figure fig:snd-push-area {fig=s14-07-push-area width=1}
The push of @ex:snd-push-area. (a) The force-time graph of the push, a trapezoid. (b) The acceleration-time graph, the same shape divided by the mass. Its area, in three shaded parts, is the speed that the push gives.
:::

::: check chk:snd-changing-force
1. A steady push of \qty{6.0}{N} acts for \qty{0.50}{s} on a cart of \qty{4.0}{kg} with no friction, and then stops. Sketch the force-time and the acceleration-time graphs, and find the speed that the cart gains.
2. In @fig:snd-force-graph, at which time is the push largest? At which time is the velocity largest?
3. A kick on a football of \qty{0.43}{kg} at rest lasts \qty{0.010}{s}. Its force-time graph is a triangle with a top of \qty{900}{N}. Find the speed of the ball after the kick.
4. A cart rolls on a carpet after a push. Sketch its acceleration-time graph from the moment the hand lets go until some time after the cart stops.
:::
