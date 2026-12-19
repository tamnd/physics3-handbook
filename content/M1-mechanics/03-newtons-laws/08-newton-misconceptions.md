---
title: Misconceptions
---

Before a physics course, most students hold ideas about force that are close to the impetus theory of the Middle Ages. Written tests and interviews found the same ideas in many countries and at many ages [@halloun1985; @hestenes1992; @thornton1998]. Many students still hold them after the course, even when they can recite the three laws. Each box below states the idea, says why it is wrong, and gives a test. @fig:fci-items redraws four situations of the tests.

::: misconception mis:motion-needs-force (Motion needs a force)
*The idea.* A body moves only while a force pushes it in the direction of its motion. After a push, the body carries a "force of the push" that runs out, and then the body stops.

*The physics.* After the push, no body pushes forward. A crate that slides on a floor has three forces on it: its weight, the normal force and the friction of the floor, which points back. The net force points back, so the crate slows down, as @fig:misconception-motion-needs-force shows. With less friction it slides farther, and with no friction it would not stop, as @law:newton-first says. A force changes the velocity. It does not keep it up. Test: on an air track, a glider keeps its speed after the push, as in @fig:air-track-coast. @sec:first-law states this law.
:::

::: figure fig:misconception-motion-needs-force {fig=m1-03-misconception-motion-needs-force width=1}
(a) The wrong picture: a forward "force of the push" that the crate carries. (b) The forces on the crate after the push. Only the friction $\mathbf{F}_f$ is horizontal, and it points back, so the speed falls from 3 to 2 to \qty{1}{m/s}.
:::

::: misconception mis:constant-force-constant-speed (A constant force gives a constant speed)
*The idea.* A larger force gives a larger speed, so a constant force gives a constant speed.

*The physics.* By @eq:second-law, a constant net force gives a constant acceleration, and the speed grows at a constant rate. The idea comes from daily life, where friction and drag grow with the speed. A cyclist who pushes the pedals with the same force reaches a speed at which the drag cancels the push, and then rides at a constant speed with zero net force. The constant speed comes from the balance of two forces, not from one force, as in @fig:force-of-v. Test: in @lab:cart-second-law the bag pulls with a constant force, and the speed of the cart grows at a constant rate.
:::

::: misconception mis:truck-pushes-harder (The larger body pushes harder)
*The idea.* When a truck hits a car, the truck pushes on the car harder than the car pushes on the truck.

*The physics.* The two forces are an interaction pair. By @law:newton-third they are equal and opposite at each instant, as in @fig:fci-items (a). The effects differ because the masses differ: the same force gives the car a much larger acceleration. Chapter 5 follows the collision through time. Test: put a force sensor on each of two carts of different masses, and let them collide. The two records are mirror images. @sec:third-law states this law.
:::

::: misconception mis:pair-cancels (The forces of a pair cancel)
*The idea.* The forces of an interaction pair are equal and opposite, so they cancel, and nothing can move. A horse cannot pull a cart.

*The physics.* The two forces of a pair act on two different bodies, and forces cancel only when they act on the same body. To find the motion of the cart, add the forces on the cart only. The forward pull of the rope can be larger than the friction on the cart, and then the cart speeds up, as in @fig:horse-and-cart. Test: for each force in a free-body diagram, name the body that exerts it. Its partner acts on that body, so it is not in the diagram. @sec:free-body-diagrams shows how to keep the two bodies apart.
:::

::: misconception mis:normal-force-weight-pair (The normal force is the partner of the weight)
*The idea.* The table pushes up on the book because the book pushes down with its weight. So the normal force and the weight are an interaction pair of the third law, and they are always equal.

*The physics.* The two forces both act on the book, so they are not a pair. The partner of the weight is the pull of the book on the Earth. The partner of the normal force is the push of the book on the table. A book at rest has $F_N = mg$ because it does not accelerate, as in @fig:fci-items (b), and not because of the third law. In a lift that speeds up going up, $F_N = m(g + a)$ is larger than $mg$, as in @ex:lift-scale and @fig:fci-items (c). @sec:weight-and-normal-force gives more cases. Test: stand on a bathroom scale in a lift and read it while the lift starts and stops. @sec:third-law names the pairs, and @sec:free-body-diagrams finds $F_N$ from the second law.
:::

::: misconception mis:rest-means-no-force (A body at rest has no force on it)
*The idea.* A book on a table does not move, so no force acts on it. The table only stops it, and stopping is not a force.

*The physics.* The weight of the book acts at all times, and the table pushes up with $\mathbf{F}_N$. The net force is zero, not each force. The table is not rigid: it bends by a small amount, as a spring does, and pushes back. A heavier book bends it more. A related error is at the top of a vertical throw, where $v = 0$ for an instant: the weight still acts, and the acceleration is $g$ down, as in @fig:fci-items (d). Test: shine a laser pointer at a mirror on a table, and watch the spot on the wall move when a person leans on the table. @sec:first-law and @sec:free-body-diagrams treat bodies at rest.
:::

::: figure fig:fci-items {fig=m1-03-fci-items width=1}
Four situations from the tests of force and motion. (a) A truck and a car in a collision: the forces of the pair are equal and opposite. (b) A book at rest on a table: $\mathbf{F}_g$ and $\mathbf{F}_N$ act on the same body, so they are not a pair. (c) A person of \qty{60}{kg} in a lift that speeds up going up at \qty{2.0}{m/s^2}: $F_N = \qty{709}{N}$ is larger than $F_g = \qty{589}{N}$. (d) A ball at the top of a vertical throw: $v = 0$, and its weight is the only force.
:::
