---
title: Notes
---

## History

::: note {for=history}
**A ball that comes back.** A superball is a small ball of hard synthetic rubber that loses little energy at a bounce. In 1969 Richard Garwin gave the model of @sec:bnc-spin-and-angle, in which the ball loses no energy and the slip of its bottom reverses at each bounce [@garwin1969]. His model explains why a superball thrown under a table comes back to the hand.

**Balls in a stack.** In 1968 Walter Mellen described superballs dropped one on top of another, held in line, as "rebound projectiles" [@mellen1968]. Three years later William Harter measured the speed gain of a light body on a superball over a range of mass ratios and compared it with a simple theory and a fuller model [@harter1971]. The toy that sells as the "Astro-Blaster" is a stack of this kind on a stick.
:::

## Sources and further reading

- **The drop tests.** The rules of each sport give the drop test of its ball: tennis [@itf2024], table tennis [@ittf2014t3], basketball [@fiba2024] and squash [@wsf2021squashball]. The tennis test of @sec:bnc-measuring-e follows the rules of 2024. The rules change from time to time, so check the current rules before you test a ball. Kagan and Atkinson give the test of a baseball, fired at a wall of ash wood, and show how $e$ falls when the ball is damp [@kagan2004].
- **Inside a bounce.** Cross measured the force of a bounce with a sensor under the ball, for balls of many kinds, and found the contact times quoted in @sec:bnc-where-energy-goes [@cross1999]. Hertz gave the law of the contact of two elastic bodies in 1882 [@hertz1882], and Johnson's book on contact mechanics works it out in full [@johnson1985].
- **The squash ball.** Lewis, Arnold and Griffiths dropped and squeezed squash balls at several temperatures and with holes drilled in them [@lewis2011]. Their paper is the source for the claim that the rubber, not the air, sets the bounce. Bekkedahl and Matheson measured the specific heat capacity of natural rubber [@bekkedahl1935].
- **Spin.** Garwin's paper on the superball is short and clear [@garwin1969]. Cross measured the friction on a ball that bounces at an angle and found that the ball grips the floor and can leave with more spin than a rolling ball [@cross2002]. A later paper treats a spinning ball that hits the floor near the normal [@cross2005]. Mathavan and his colleagues measured the friction of a snooker ball on the cloth [@mathavan2009].
- **Bats and rackets.** Cross measured the modes of a baseball bat and the zone that players feel as the sweet spot [@cross1998]. Brody showed that a tennis racket has several sweet spots, one for each definition [@brody1981]. Fletcher and Rossing give the bending modes of a free bar [@fletcher1998].
- **Stacks.** Sapia, Bonanno and Bozzo build a chain of colliding balls from two toys and measure how the energy passes along it [@sapia2023].

## Model limits

- **The drop test with no air.** @eq:e-from-heights needs no drag on the way down and on the way up. For a ping-pong ball or a basketball the drag changes $e$ by more than the width of the band of the rules; use @eq:bnc-fall-drag and @eq:bnc-rise-drag, which need a constant drag coefficient. The error rule @eq:bnc-e-heights-unc needs independent errors of the two heights.
- **The spring and the damper.** The linear model of @eq:bnc-spring-damper needs $\gamma < 2\omega_0$, and it gives a contact time and an $e$ that do not depend on the speed. Its force jumps at the touch and is negative near the end, which a real ball does not do. Use it for the order of the contact time and for the idea of the lost energy, not for the shape of the force.
- **The Hertz law.** @eq:bnc-hertz holds for two smooth elastic bodies with a contact much smaller than their size and no losses. It fits a steel ball on a block well. A hollow ball, such as a tennis ball or a squash ball, buckles at large squash, and the law fails there.
- **The rolling rule.** @eq:bnc-roll-speed needs a short contact, so that gravity gives a small impulse, a rigid round ball and a floor that does not move. The ball must roll when it leaves, which @eq:bnc-roll-condition tests. Real balls grip and bend at the contact, and the 5/7 rule is then right to some percent. The superball rule of @eq:bnc-superball is a model with no loss and full reversal of the slip; a real superball does less.
- **The centre of percussion.** @eq:bnc-percussion treats the bat as rigid and the hand as a fixed pivot. In the short contact of a hit the bat acts almost as a free body, and the hands matter little for the ball; they matter for what the player feels.
- **The stack.** @eq:bnc-stack needs the large ball to leave the floor before it meets the small ball, the same $e$ for both collisions, balls exactly in line and no air. A real stack breaks each of these conditions a little.
- **The lab.** @eq:bnc-e-first-interval needs a drop from rest with no air and a phone that hears the first impact at once. The sample record is simulated, and the values it gives are not measurements of a real ball.

## Uses today

- **Ball tests.** The bodies that run each sport test balls with drop tests and squeeze tests before a ball may be used in play. Makers of balls tune the rubber and the pressure so that a ball passes at the temperature of play.
- **Bats and rackets.** Makers of rackets and bats place mass in the frame or the barrel to move the centre of percussion and the nodes toward the region where players hit. Some rackets have dampers in the strings to take out the vibration.
- **Contact and impact.** Engineers use the spring and damper model and the Hertz law for impacts in machines and in the packing of goods. Computer simulations of many grains, such as sand or pills in a mixer, use them too.
- **Floors of sport.** Sports floors and running tracks are tested by dropping a mass and a ball on them, and the rebound tells how much energy the floor gives back.

## Talk about it

1. A friend says that a squash player who warms the ball for five minutes is only following a habit. What would you measure, with what kit, to test whether the warm-up changes the ball?
2. The table of @sec:bnc-measuring-e gives a band of $e$ for each ball. Why does each sport fix the bounce of its ball? What would happen to the game if the band were twice as wide?
3. A friend says that a ball which hits the floor with no spin must leave with no spin. Use @eq:bnc-roll-speed and @fig:bnc-three-spins to explain what the friction does.
4. In the elastic stack the top ball leaves at three times its speed of arrival. Where does the energy come from? Use the speeds of the two balls after the collision.

Show a friend: drop a ping-pong ball held on top of a basketball from the height of your waist, outdoors and away from windows. Ask your friend to guess the height first, then compare with @ex:bnc-pingpong.

## Where it goes

The bounce of a ball is a short collision, and the same ideas come back in the rest of this volume. Chapter 5 uses the friction at the contact of a wheel on the road, where the wheel rolls without slipping as the ball of @sec:bnc-spin-and-angle does at the end of its slide. Chapter 9 hears the modes of strings and pipes; the bending mode of a bat in @sec:bnc-bats-and-rackets is a mode of the same kind. Chapter 12 asks why a helmet works: it makes the contact time of a crash longer and so the peak force smaller, the idea of @eq:mean-contact-force. Hysteresis comes back in E1, as the loop of a magnet. The stack of balls has a large cousin. In a model of a supernova, the core of a star collapses and bounces, and the outer layers leave fast, like the top ball of a stack [@sapia2023].
