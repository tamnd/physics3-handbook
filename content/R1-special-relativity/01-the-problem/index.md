---
title: The problem
---

::: figure fig:gal-opening {fig=r1-01-opening width=1}
Two facts that Newton's mechanics cannot explain, drawn not to scale. Left: a cosmic ray hits the air about \qty{15}{km} up and makes a shower of particles. Among them are muons, which live \qty{2.197}{µs} on average when they are at rest [@navas2024]. In that time even light covers only \qty{659}{m}, the short bar, yet about one muon crosses each square centimetre of the ground every minute. Right: a navigation satellite whose clock, if nobody corrected it, would gain about \qty{38}{µs} a day on the clocks of the ground [@ashby2003].
:::

High in the air, about \qty{15}{km} up, cosmic rays from space hit the nuclei of the air and make showers of particles. Among them are muons, heavy cousins of the electron. A muon at rest lives \qty{2.197}{µs} on average and then decays [@navas2024]. Nothing moves faster than light, and light covers \qty{659}{m} in that time. So a muon made \qty{15}{km} up should decay long before it reaches the ground. Yet a detector on a table counts about one muon on each square centimetre every minute [@navas2024] (@fig:gal-opening).

The clocks of the navigation satellites tell the same story in another way. A receiver finds its place from the times that signals take to arrive from several satellites. The clocks on board are among the best that people make, and they are built to tick at the rate of the clocks on the ground. In orbit they gain about \qty{38}{µs} a day, as M1, Chapter 12, told (@sec:satellites). Without a correction the position of a phone would drift by more than \qty{11}{km} a day [@ashby2003]. How can a well-made clock run fast just because it is up there and moving?

Both puzzles have one answer, and this volume finds it. Time is not the same for everyone: a moving clock runs slow, and the rate of a clock depends on where it is. That sounds like a claim from a story, not from physics. Physicists did not accept it lightly. They came to it because light did not fit the mechanics of Newton. So this chapter asks a plain question first: why did light not fit?

The chapter starts with what Newton's mechanics gets right. No experiment inside a smoothly moving cabin can tell its speed: that is the principle of relativity of Galileo and Newton. The rule that relates the measurements of two such cabins is the Galilean transformation of M1, and Newton's laws keep their form under it. Then light enters. The equations of Maxwell in E1 give one speed for light, and they do not say relative to what. If light is a wave in a medium, the ether, then the Earth moves through that medium, and light on the Earth should be a little faster one way than the other. The chapter computes how much, and finds why the test is so hard.

The chapter uses the frames of reference and the Galilean transformation of M1, Chapter 2, the laws of motion and the conservation of momentum, and the electromagnetic waves of E1, Chapter 13.

## Goals

After this chapter you can:

- state the principle of relativity of mechanics, and say why no experiment in mechanics inside a smoothly moving cabin can find its speed;
- use the Galilean transformation, and show that Newton's second law and the conservation of momentum hold in every inertial frame;
- say why Maxwell's equations give one speed for light, and why the Galilean transformation does not keep that speed;
- compute the times of a round trip of light along and across an ether wind, and the size of the effect for the speed of the Earth;
- say what the experiment of Michelson and Morley expected and what it found, and judge the ways out that physicists proposed;
- measure the speed of a signal in a cable with a microcontroller, and compare it with the speed that the insulation of the cable predicts.

## Are you ready?

This chapter uses the addition of velocities, the speed of an electromagnetic wave and the first terms of a binomial series. Try the questions. If an answer is wrong, read M1, Chapter 2 (@sec:velocities-add) or E1, Chapter 13 (@eq:emw-c) again, or the part of math3:N1 on series.

::: check chk:gal-ready
1. A boat moves at \qty{4.0}{m/s} relative to the water of a river, straight downstream. The water moves at \qty{1.5}{m/s} relative to the bank. Find the speed of the boat relative to the bank, and then its speed when it turns and goes upstream.
2. From $c = 1/\sqrt{\mu_0\varepsilon_0}$, with $\mu_0 = \const{mu_0}$ and $\varepsilon_0 = \const{epsilon_0}$, find the speed of light to four digits.
3. How long does light take to cross a room \qty{6.0}{m} wide and come back? Give the answer in nanoseconds.
4. For a small $x$, $1/(1 - x) \approx 1 + x$ and $1/\sqrt{1 - x} \approx 1 + x/2$. Check both for $x = 0.01$ with a calculator, and give the error of each.
5. A ball is dropped in a train that moves at a constant velocity. Where does it land, relative to the point under the hand?
:::

## Predict

::: figure fig:gal-predict {fig=r1-01-predict width=0.85}
A car drives along a straight road at \qty{30}{m/s}. A passenger throws a ball forward at \qty{20}{m/s} relative to the car, and at the same moment the driver switches on the headlamps.
:::

Before you read on, look at @fig:gal-predict. A car moves at \qty{30}{m/s} along a road. A passenger throws a ball forward out of the window at \qty{20}{m/s} relative to the car, and the driver switches on the lamps. How fast does the ball move relative to the road? How fast does the light of the lamps move relative to the road, and relative to the car? Write down your answers, with a reason for each. @sec:gal-transformation answers for the ball, and @sec:gal-light-speed asks the question for the light.
