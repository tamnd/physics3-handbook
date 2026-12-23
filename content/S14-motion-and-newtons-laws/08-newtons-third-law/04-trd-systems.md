---
title: Choosing the system
---

Where a push comes from can matter as much as how large it is. Stand in a cart on wheels and push hard on its front wall: the cart does not roll away. Now step out, stand on the floor and push the cart with the same force: it rolls away. The push of your hands is the same in both cases. What has changed is where the push comes from: from inside the cart, or from outside it.

## System and surroundings

So far we have chosen one body and drawn the forces on it. We can also choose a group of bodies and treat the group as one. The body or the bodies that we choose to study are the **system**, and everything else is its surroundings. In a drawing, a dashed line around the system marks its boundary, as in @fig:trd-internal.

Each force on a part of the system is of one of two kinds.

- An **internal force** is a force of one part of the system on another part of the same system.
- An **external force** is a force of a body in the surroundings on a part of the system. The weight of each part is external, because the Earth is outside the system.

::: figure fig:trd-internal {fig=s14-08-internal width=1}
One push, two systems (H for the hands, W for the wall, C for the cart). (a) The system is the girl and the cart. The push of her hands on the wall, $\mathbf{F}_\text{HW}$, and the push of the wall on her hands, $\mathbf{F}_\text{WH}$, are both inside the boundary. So they are internal. (b) The system is the cart. The girl stands outside it, so the push of her hands on the cart, $\mathbf{F}_\text{HC}$, is external, and the cart speeds up.
:::

Internal forces come in pairs: by the third law, each internal force has a partner of the same size and the opposite direction. The partner acts on another part of the same system, so it is internal too. So the internal forces of a system add to zero, and only the external forces are left in the sum.

In @fig:trd-internal (a), the hands of the girl push the wall forward, and the wall pushes her hands back. Her feet push the floor of the cart back, and the floor of the cart pushes her feet forward. Both pairs are internal to the system of the girl and the cart. No external force pushes this system along the floor, so the system as a whole does not speed up. In (b) the push of her hands is an external force on the cart. Leave out the friction of the wheels: the push is then the only force on the cart along the floor, so the cart speeds up.

In @sec:trd-third-law the two forces of a pair did not cancel, because they act on different bodies. Here they cancel, because both bodies are in one system, and both ideas are true: what cancels depends on the system you choose.

## The second law for a system

Why treat a group as one body? Because its internal forces drop out of the sum, so you need not know them. The second law holds for a system as for one body, if all its parts move together with the same acceleration $a$. Along an axis, the net force is now the sum of the external forces only, and the mass is the total mass of the system:

$$ F_\text{net} = (m_1 + m_2 + \dots)\,a. $$ {#eq:trd-system}

The free-body diagram of the system shows the system as one dot, or one small box, with its external forces only. In this chapter, the parts of each system move together.

The choice of the system is up to you. A good choice holds the bodies whose motion you know, and it leaves inside the forces that you do not need. To find a force between two bodies, move the boundary between them. The force then becomes external to one of the two systems, and the second law gives it.

## Two blocks pushed together

::: example ex:trd-blocks (Two blocks pushed together)
Two blocks stand side by side on a smooth floor. Block A, of mass $m_\text{A} = \qty{2.0}{kg}$, is on the left, and block B, of mass $m_\text{B} = \qty{3.0}{kg}$, is on its right. A hand pushes A to the right with \qty{10}{N}. Leave out friction and the air. Find the acceleration of the blocks and the push of A on B.

*The system of A and B*, @fig:trd-two-blocks (a). The boundary goes around both blocks. Along the floor, the only external force is the push of the hand, \qty{10}{N} to the right. The push of A on B and the push of B on A are internal, so they cancel. Up and down, the weights and the pushes of the floor balance. Take the axis along the floor, positive to the right. The blocks move together, so by @eq:trd-system
$$ a = \frac{F_\text{net}}{m_\text{A} + m_\text{B}} = \frac{\qty{10}{N}}{\qty{2.0}{kg} + \qty{3.0}{kg}} = \qty{2.0}{m/s^2}. $$

*The system of B* (b). Now the boundary goes around B only. The push of A on B crosses the boundary, so it is external, and it is the only force on B along the floor. By the second law, $F_\text{AB} = m_\text{B}\, a = \qty{3.0}{kg} \times \qty{2.0}{m/s^2} = \qty{6.0}{N}$, to the right.

Check with the system of A (c). Its forces along the floor are the push of the hand, \qty{10}{N} to the right, and the push of B on A. By the third law, the push of B on A is \qty{6.0}{N} to the left. The net force on A is $\qty{10}{N} - \qty{6.0}{N} = \qty{4.0}{N}$, and $m_\text{A}\, a = \qty{2.0}{kg} \times \qty{2.0}{m/s^2} = \qty{4.0}{N}$. The two agree.
:::

::: figure fig:trd-two-blocks {fig=s14-08-two-blocks width=1 interactive=trd-systems}
The blocks of @ex:trd-blocks with three choices of the system. Left: the dashed boundary. Right: the forces along the floor on the system, to one scale. (a) Both blocks: the push between them is internal and is not drawn. (b) Block B: the push of A is external. (c) Block A: the push of B is external. The two arrows with one stroke are an interaction pair.
:::

The push between the blocks, \qty{6.0}{N}, is less than the push of the hand. The hand speeds up both blocks, but the push of A speeds up only B. Now push B to the left with the same \qty{10}{N}, from the other side. The acceleration has the same size, but the push between the blocks is $m_\text{A}\, a = \qty{4.0}{N}$, because now it speeds up only A.

## A car that tows a trailer

::: example ex:trd-trailer (A car that tows a trailer)
A car of mass \qty{1200}{kg} tows a trailer of mass \qty{400}{kg} along a level road. The road pushes the driving wheels of the car forward with \qty{2200}{N}. This is a friction force (Chapter 10), the same kind of push as the push of the ground on the foot of a walker (@sec:trd-walking). The drag of the air and the rolling resistance together are \qty{400}{N} on the car and \qty{200}{N} on the trailer (made-up values). Take the tow bar as part of the car. Find the acceleration and the pull of the bar on the trailer.

*The system of the car and the trailer*, @fig:trd-car-trailer (b). The pull of the bar on the trailer and the pull of the trailer on the car are internal. Along the road, the external forces are the push of the road and the two resistances, and up and down the forces balance. With the axis forward,
$$ F_\text{net} = \qty{2200}{N} - \qty{400}{N} - \qty{200}{N} = \qty{1600}{N}, \qquad a = \frac{\qty{1600}{N}}{\qty{1200}{kg} + \qty{400}{kg}} = \qty{1.00}{m/s^2}. $$

*The system of the trailer* (c). Its forces along the road are the pull of the bar, forward, and the resistance of \qty{200}{N}, backward. By the second law, the pull of the bar minus \qty{200}{N} is $\qty{400}{kg} \times \qty{1.00}{m/s^2} = \qty{400}{N}$. So the bar pulls the trailer forward with \qty{600}{N}.

Check with the system of the car (d): by the third law, the trailer pulls the car back with \qty{600}{N}. The net force on the car is $\qty{2200}{N} - \qty{400}{N} - \qty{600}{N} = \qty{1200}{N}$, and $\qty{1200}{kg} \times \qty{1.00}{m/s^2} = \qty{1200}{N}$. The two agree.
:::

::: figure fig:trd-car-trailer {fig=s14-08-car-trailer width=1}
The car and the trailer of @ex:trd-trailer. (a) The car tows the trailer on a tow bar, and both speed up forward. (b) to (d) The forces along the road on three systems, to one scale. The forces up and down balance and are not drawn. The two arrows with one stroke are an interaction pair. They are the pull of the bar on the trailer and the pull of the trailer on the car.
:::

The road pushes the whole train, so its push is the largest force. The bar pulls only the trailer, so its pull is much smaller. Chapter 13 solves more problems of bodies that move together, with ropes and pulleys.

::: check chk:trd-systems
1. What is an internal force? What is an external force? Why do the internal forces of a system add to zero?
2. A girl stands in a cart and pushes its front wall with \qty{50}{N}. Leave out the friction of the wheels. Is the push of her hands internal or external for the system of the girl and the cart? What is the net external force along the floor on this system?
3. Two carts of \qty{1.0}{kg} and \qty{4.0}{kg} stand side by side on a smooth track. A hand pushes the \qty{1.0}{kg} cart toward the other one with \qty{15}{N}. Find the acceleration and the push of one cart on the other.
4. A train engine pulls two equal wagons along a level track and speeds up. Leave out friction and the air. Which coupling pulls harder: the one between the engine and the first wagon, or the one between the two wagons? Explain with a choice of system.
5. Can you lift yourself off the ground by pulling up on your own hair? Explain with the system of your body.
:::
