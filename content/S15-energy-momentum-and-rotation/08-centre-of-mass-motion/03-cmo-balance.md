---
title: Balance and the high jump
---

Stand with your heels and your back against a wall, and try to pick up a coin from the floor in front of your toes. You tip forward, or you give up. Away from the wall the same move is easy. The difference lies in one point of your body and the patch of floor under your feet.

## The centre of gravity

Every part of a body has a weight, and together the weights add up to the weight $M g$ of the whole body. They act like one force at one point, the **centre of gravity**: the point where the weight acts. In a uniform field, with the same $g$ at every part, the weight of each part is its mass times that $g$. A weighted mean with the weights $m_1 g$, $m_2 g$, and so on is then the weighted mean with the masses, @eq:cmo-line. So in a uniform field the centre of gravity is the same point as the centre of mass. On Earth, $g$ hardly changes across a person or a house, so for such bodies the two points agree.

A plumb line, a small weight on a string, shows the vertical line through a point. Hang a body from a pin and let it settle. Its centre of gravity comes to rest straight below the pin. A hammer balances on a finger in the same way, with its centre of gravity straight above the finger.

## Balance over the base

The base of support of a body is the patch of floor inside the outline of the parts that touch the floor. For a person it is the two feet and the floor between them. A body at rest on its base stays up when the vertical line through its centre of gravity passes through the base [@urone2022, Section 9.3]. Then the weight and the push of the floor turn the body back if it tips a little. When the line passes outside the base, the same two forces turn it further, and it falls, @fig:cmo-lean. Chapter 9 of this volume measures this turning effect, the torque; here the rule of the vertical line is enough.

::: figure fig:cmo-lean {fig=s15-08-lean width=1}
A person who leans forward as one stiff body, drawn to one scale, with the weight at the centre of gravity. Look at where the dashed line from the centre of gravity meets the floor: (a) and (b) inside the base, (c) in front of the toes.
:::

Back to the wall. When you bend forward, your hips move back, and your centre of gravity stays above your feet. The wall stops the hips, so the line moves in front of your toes, and you tip. A wide base and a low centre of gravity make a body hard to tip. The line must then travel further before it leaves the base.

::: example ex:cmo-box (A cabinet that tips)
A uniform cabinet is \qty{0.40}{m} wide and \qty{1.20}{m} tall. You tilt it about one bottom edge and let go, @fig:cmo-box. Find the angle of tilt beyond which it tips over instead of falling back.

Inputs: $w = \qty{0.40}{m}$; $h = \qty{1.20}{m}$.

Estimate: the cabinet is three times as tall as it is wide, so it tips at a small angle, well under \qty{45}{°}.

*The centre of gravity.* The cabinet is uniform, so its centre of gravity is at its middle, by symmetry, @sec:cmo-finding. It lies $w/2$ in from the side and $h/2$ up.

*The tipping point.* The vertical line through the centre passes through the edge when the line from the edge to the centre is vertical. That line makes the angle $\theta$ with the side of the cabinet, so the cabinet must tilt by this angle:
$$ \tan\theta = \frac{w/2}{h/2} = \frac{w}{h} = 0.333 , $$
and the button $\tan^{-1}$ gives $\theta = \qty{18.43}{°}$, about \qty{18}{°}. Below this tilt the cabinet falls back; beyond it, it tips over.

Units: $\mathrm{m} \div \mathrm{m}$ has no unit, as a tangent must.

Check: a cube, with $w = h$, gives $\tan\theta = 1$ and \qty{45}{°}. A flat slab, with $h$ much smaller than $w$, needs a tilt near \qty{90}{°}. Heavy things in the bottom drawer lower the centre of gravity and raise $\theta$.
:::

::: figure fig:cmo-box {fig=s15-08-box width=0.9}
The cabinet of @ex:cmo-box at three tilts about its bottom right edge, drawn to one scale. Look at the dashed line from the centre: (a) it meets the floor inside the edge, (b) it passes through the edge at the angle $\theta$, (c) it meets the floor beyond the edge.
:::

## The Fosbury flop

Once a high jumper leaves the ground, the parabola of her centre of mass is fixed, as in @sec:cmo-motion. So the jump has two tasks [@dapena2002]. The takeoff must drive the centre of mass as high as possible. Then the body must move in the air so that it clears a bar set as close as possible to the peak of that parabola. For a given peak height, lowering some parts of the body lets other parts go higher. Each new technique since the late 18th century used this idea a little better.

How can a body clear a bar that its centre of mass does not reach? In the Fosbury flop the jumper crosses the bar on her back, with the body level and at right angles to the bar. Dick Fosbury won the 1968 Olympic Games in Mexico City this way. The back arches over the bar. The hips pass above it, while the head, the arms and the legs hang below its level on both sides. The centre of mass then lies below the hips and close to the bar. In the model of @fig:cmo-flop it passes a little below the bar. Dapena finds the bar clearance of the flop about \qty{5}{cm} to \qty{7}{cm} better than that of the older dive straddle. In return, the flop loses about as much in the height of the takeoff. Even so, by 2002 all high jumpers used it. It is much easier to learn [@dapena2002].

::: figure fig:cmo-flop {fig=s15-08-flop width=0.6}
A model of the Fosbury flop, seen along the bar, with round shares of the mass for the parts of the body. It is a model, not a measured jump. Look at the centre of mass, below the dashed line at the height of the bar, while the arched body passes over the bar.
:::

::: check chk:cmo-balance
1. Is the centre of gravity of a person on Earth the same point as her centre of mass? Explain.
2. A uniform box is \qty{0.50}{m} wide and \qty{1.00}{m} tall. Find the tilt about one bottom edge at which it starts to tip over.
3. Why is a person who stands with the feet apart harder to push over sideways than one with the feet together?
4. A cabinet holds heavy books. Does it tip over more easily with the books in the top drawer or in the bottom drawer? Explain.
5. In two jumps the centre of mass of a high jumper reaches the same peak height. Explain how she can clear a higher bar in one of them.
:::
