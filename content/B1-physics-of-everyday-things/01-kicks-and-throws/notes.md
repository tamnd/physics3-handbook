---
title: Notes
---

## History

::: note {for=history}
**A drag that grows as the square of the speed.** Newton was probably the first to write the drag on a fast body as a coefficient times $\rho v^2$ times the area of the body. The coefficient came from experiments [@dupeux2010]. More than two centuries later Gustave Eiffel, the engineer of the tower, gave a value near 0.4 for the coefficient of a sphere from his tests in the air. Later tests confirmed this value for Reynolds numbers from $10^3$ to $\qty{2e5}{}$ [@dupeux2010]. Above about $\qty{2e5}{}$ the boundary layer turns turbulent and the drag falls: the drag crisis of @sec:kck-drag.
:::

::: note {for=history}
**Spinning balls and guns.** The study of the force on a spinning sphere goes back to Benjamin Robins, an English engineer of guns. Then came Gustav Magnus, who got the credit for the force [@dupeux2010]. Magnus wanted to know why a shell from a gun does not fly straight, and he measured the sideways force on a spinning cylinder in a stream of air [@magnus1853]. The same force bends a free kick, slices a golf ball and makes a ping-pong ball with topspin dip.
:::

## Uses today

- **New footballs.** Makers of balls and laboratories of sport put new footballs in wind tunnels and measure the drag and the side force at different speeds and spins, as Asai and his group did [@asai2007]. The shape, the number of panels and the seams move the drag crisis, and so change how a ball flies at the speed of a long pass or a free kick.
- **Golf balls.** The dimples of a golf ball trip the boundary layer into turbulence, so the ball flies above its drag crisis for most of a drive. The backspin of a drive gives a Magnus force upward that keeps the ball in the air for longer.
- **Ships.** Ships with tall spinning cylinders, called rotor sails, use the Magnus force of the wind to push the ship forward and save fuel.
- **Ball tracking.** Broadcasters of football and tennis track the ball with several cameras and compute its speed, its spin and its curve with models like the one in this chapter.

## Talk about it

1. A goalkeeper says that a new football "moves in the air" more than the old one. Which numbers in this chapter would you measure to test this claim?
2. A ball kicked with no spin can still move sideways a little, and the motion is hard to predict. What in the flow round the ball could change from one kick to the next?
3. Would a free kick curve more or less at a stadium high in the mountains? Which part of @eq:kck-curve-radius changes?

Show a friend: throw a light plastic ball with a strong spin about a vertical axis, and let your friend predict the side to which it curves before the throw. Use the rule of @fig:kck-spin-directions to check the answer.

## Where it goes

The drag, the spin and the steps of RK4 come back later in the volume. Chapter 3 follows a ball when it lands. The spin that bent its path in the air sets how it bounces, and a solid ball that slides along the ground with no spin starts to roll at 5/7 of its speed. Chapter 5 uses the quadratic drag of @sec:kck-drag on a cyclist, to find the power that a ride at a given speed needs. Chapter 11 reads the pressure, the temperature and the humidity of the air, which set its density and so the drag length and the radius of the curve of @eq:kck-curve-radius. The method of @sec:kck-spinning-paths, small steps with a check by halving the step, serves for every equation of motion in the volume that has no formula for its solution.
