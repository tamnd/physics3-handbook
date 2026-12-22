---
title: Lenz's law
---

Hang a light ring of aluminium on a thread and push a strong magnet toward it. The ring swings away, although a magnet does not stick to aluminium. Pull the magnet back, and the ring follows it. Both times a current is induced in the ring, and its direction decides between a push and a pull. The sign rule of @sec:far-induction always gives this direction, but it asks for a normal, a right hand and some care. In 1834 [Emil Lenz]{.idx key="Lenz, Emil"}, in Saint Petersburg, gave a rule that finds the direction at once [@lenz1834]. This section states the rule, uses it, and shows why it must be true.

## The direction of the induced current

Look again at @fig:far-sign-rule(b). The field through the loop grows, and the induced current makes its own field, which points against the growth. This is the general rule:

> The induced current flows in the direction in which its own magnetic field opposes the change of the flux that makes it.

This is **Lenz's law**, also called Lenz's rule. It is the minus sign of @eq:far-faraday in words. Note what the induced field opposes: the change of the flux, not the flux. When the flux through a loop grows, the induced field points against the field of the magnet. When the flux falls, the induced field points along the field of the magnet, and keeps some of the flux that is lost.

@fig:far-lenz-grid shows the four cases of a magnet that moves along the axis of a ring. Use the rule in four steps:

::: figure fig:far-lenz-grid {fig=e1-10-lenz-grid width=1}
Lenz's rule in four cases. A magnet moves along the axis of a ring of wire. (a) The north pole comes near: the flux down through the ring grows, and the induced current makes a field up. (b) The north pole goes away: the induced field points down, to keep the flux. (c) The south pole comes near: the flux up grows, and the induced field points down. (d) The south pole goes away: the induced field points up. In each case the ring pushes on the magnet against its motion.
:::

1. Find the direction of the field of the magnet through the ring. The field lines leave the north pole and enter the south pole.
2. Decide whether the flux through the ring grows or falls.
3. The induced field inside the ring points against the field of the magnet if the flux grows, and along it if the flux falls.
4. Find the current that makes this field by the right-hand rule of Chapter 8: with the thumb along the induced field, the fingers curl in the direction of the current.

In @fig:far-lenz-grid(a) the north pole comes down toward the ring. Below a north pole the field points down, away from the pole, and it grows as the pole comes near. So the induced field points up, and seen from above the current flows against the turn of a clock. A loop of current is a small magnet with its north pole on the side to which its field points (Chapter 8). The ring is then a magnet with its north pole up, facing the north pole of the falling magnet, and the two repel. The ring pushes the magnet back. In @fig:far-lenz-grid(b) the north pole goes away. The flux down falls, the induced field points down, and the ring is a magnet with its south pole up. It pulls on the north pole of the magnet, again against its motion. The cases (c) and (d) are the same with the field turned round.

In each of the four cases the ring pushes against the motion of the magnet. This is no accident: it is the content of the law. Lenz stated his rule in this form: the induced current flows in the direction in which its force on the moving magnet or wire would make it move the other way [@lenz1834].

::: example ex:far-loop-current (The current in a loop when the field falls)
A circular loop of copper wire of radius $r = \qty{5.0}{cm}$ has the resistance $R = \qty{0.020}{\ohm}$. A uniform field of $B_0 = \qty{0.40}{T}$ crosses it at a right angle, pointing away from you. An electromagnet makes the field. The current in the electromagnet is switched off, and the field falls to zero at a steady rate in $\Delta t = \qty{0.20}{s}$. Find the induced current, its direction and the heat in the loop.

At first the flux through the loop is
$$ \Phi_B = \pi r^2 B_0 = \pi \times (\qty{0.050}{m})^2 \times \qty{0.40}{T} = \qty{3.14e-3}{Wb} . $$
It falls to zero at a steady rate, so the emf has the steady size
$$ \frac{\Phi_B}{\Delta t} = \frac{\qty{3.14e-3}{Wb}}{\qty{0.20}{s}} = \qty{0.0157}{V} , $$
and the current is
$$ I = \frac{\Phi_B}{R\,\Delta t} = \frac{\qty{0.0157}{V}}{\qty{0.020}{\ohm}} = \qty{0.79}{A} . $$
The flux away from you falls, so the induced field points away from you, to keep it. By the right-hand rule the current flows with the turn of a clock as you look at the loop. The power in the loop is $P = I^2R = \qty{12}{mW}$, and in $\qty{0.20}{s}$ the loop takes the heat $P\Delta t = \qty{2.5}{mJ}$. This energy comes from the energy of the field of the electromagnet, which falls to zero.
:::

## Lenz's law and energy

Why must the induced current oppose the change? Suppose that it helped the change instead. Push the north pole of a magnet a little toward a ring. If the induced current made a field down, along the field of the magnet, the ring would be a magnet with its south pole up, and it would pull the magnet in. The magnet would move faster, the flux would change faster, the current would grow, and the pull would grow. From one small push the magnet would speed up without end, and the ring would get hotter and hotter. Kinetic energy and heat would grow without any source of energy. This is impossible, so the induced current must oppose the change.

With the real sign, you must do work to push the magnet toward the ring against its push back, and to pull it away against its pull. That work becomes the heat in the ring. In @sec:far-motional we follow the energy step by step for a rod that slides on rails, and find that the work of the push equals the heat, to the last joule. The minus sign of Faraday's law is energy conservation.

Now go back to the [magnet in the copper pipe]{.idx key="magnet in a copper pipe"}, @fig:far-opening. The wall of the pipe is a stack of copper rings. Below the falling magnet the flux through each ring grows, and the induced current makes a field that pushes the magnet up. Above the magnet the flux through each ring falls, and the induced current makes a field that pulls the magnet up. Both rings of current act against the fall, @fig:far-ring-pass. The faster the magnet falls, the faster the flux changes, the larger the currents, and the larger the force. When the force equals the weight of the magnet, the magnet falls at a steady speed, its [terminal speed]{.idx sub="of a magnet in a pipe"}. All the potential energy that it loses then becomes heat in the copper. In a plastic pipe no current flows, and the magnet falls freely. In a copper pipe with a cut along its length, the currents cannot flow round the pipe, and the magnet falls almost freely. @sec:far-eddy computes the terminal speed, and in the lab of @sec:far-pipe-lab you measure it.

::: figure fig:far-ring-pass {fig=e1-10-ring-pass width=0.8}
A small magnet moves at a steady speed $v$ along the axis of a ring of radius $a$ (computed, with the self-inductance of the ring left out). The time $t$ is zero when the magnet is at the centre of the ring. The current $I$ in the ring changes direction at $t = 0$. The force $F$ on the magnet goes as $I^2$, so it points against the motion at all times, and it is zero at the centre. Both have their peaks at $vt = \pm a/2$.
:::

## The jumping ring

In 1887 [Elihu Thomson]{.idx key="Thomson, Elihu"} showed a form of Lenz's law that a whole lecture hall can see. A coil sits on a long rod of iron that sticks out above it, and an [aluminium ring]{.idx key="jumping ring"} sits loosely on the rod, @fig:far-jumping-ring. When the coil is switched on, the ring jumps up the rod, and with a strong coil it flies well clear of the top of the rod. The current in the coil grows, so the flux through the ring grows, and the induced current in the ring flows the other way round. Two parallel wires with currents in opposite directions repel (@sec:bsv-parallel-wires). So the coil pushes the ring away. A ring with a cut has the same emf, but no current can flow round it, and it does not move.

::: figure fig:far-jumping-ring {fig=e1-10-jumping-ring width=0.8}
The jumping ring (not to scale). A coil sits on a long iron core and joins an AC supply through a switch. (a) When the switch closes, an aluminium ring on the core jumps up: its induced current flows against the current in the coil, and opposite currents repel. (b) A ring with a cut carries no current round, and it stays.
:::

With an AC supply the current in the coil changes direction 100 times a second. The ring still feels a force away from the coil on average: it floats above the coil while the current flows, and it gets warm. The ring floats because of a detail of the timing. The current in the ring lags behind its emf, and this makes the push of the coil larger than the pull, on average, @fig:far-ring-force. Chapter 11 explains the lag.

::: figure fig:far-ring-force {fig=e1-10-ring-force width=1}
The force on a ring on an AC coil at \qty{50}{Hz} (computed). (a) The current $I_1$ in the coil, the emf $\mathcal{E}_2$ of the ring and the current $I_2$ in the ring, each in units of its peak. The self-inductance of the ring makes $I_2$ lag $\mathcal{E}_2$, here by $45^\circ$, or \qty{2.5}{ms}. (b) The force on the ring away from the coil, in units of a force $F_0$ that depends on the coil and the ring. With no lag, $\varphi = 0$, the push and the pull are equal, and the mean force is zero. With the lag of $45^\circ$, the coil pushes for three quarters of each period, and the mean force is $0.25F_0$, away from the coil.
:::

::: check chk:far-lenz
1. The south pole of a magnet moves away from a ring along its axis, as in @fig:far-lenz-grid(d). Seen from the magnet, does the current in the ring flow with or against the turn of a clock?
2. A loop lies flat on a table in a field that points up. The field falls. Seen from above, which way does the induced current flow?
3. A magnet is dropped through a copper ring and through a plastic ring of the same size. Which one reaches the floor first? Why?
:::
