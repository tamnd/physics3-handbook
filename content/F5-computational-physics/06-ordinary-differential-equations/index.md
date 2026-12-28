---
title: Ordinary differential equations
---

::: figure fig:ode-opening {fig=f5-06-opening width=1}
Comet 2P/Encke from 2017 to 2027, from the positions of JPL Horizons in the data set horizons-encke. (a) The orbits of the comet and of the planets out to Jupiter, seen from the north of the ecliptic. The Sun is at the centre. The dots mark the comet every 30 days of its last orbit. (b) The distance between the computed position of the comet and the position from Horizons, against time, on a logarithmic scale. The three models are the Sun by itself, the Sun with Jupiter and Saturn, and the full model. The full model adds all eight planets, the jets of the comet and a term from relativity. Errors below 1 km are left out. The band marks the uncertainty of the position from Horizons, 100 to 500 km.
:::

In 1705 Edmond Halley published the orbits of 24 comets, worked out from old sightings [@halley1705]. Three of them, seen in 1531, 1607 and 1682, had nearly the same orbit. Halley concluded that they were one comet, which came back every 75 or 76 years. He expected it again in 1758. The intervals between its returns differed by about a year, and Halley put that down to the pull of Jupiter.

In 1757 Alexis Clairaut set out to compute that pull. With Joseph Lalande and Nicole-Reine Lepaute, he followed the comet and the two largest planets, Jupiter and Saturn, over 150 years [@grier2005]. The three worked by hand for months. In November 1758 Clairaut announced that the comet would pass closest to the Sun in the middle of April 1759, give or take a month. It passed on 13 March 1759, inside his month. Jupiter and Saturn had held it back by about 618 days.

The months of hand work of three people are now a loop of a few lines. This chapter writes that loop. Newton's laws give the acceleration of every body from the positions of all of them. A computer steps the positions and velocities forward in time, a short step at a time.

The comet of the chapter is 2P/Encke, the comet of Chapter 3. It goes round the Sun every 3.30 years, so ten years cover three orbits. Chapter 3 placed it on a fixed ellipse by Kepler's equation (@sec:rts-newton). That ellipse leaves out the planets. It also leaves out a push that Johann Encke found in 1819. The comet came back a few hours earlier at each return than gravity allowed. In 1950 Fred Whipple explained the gain by jets of gas from an icy nucleus [@whipple1950].

So the chapter asks: can a few lines of code follow a comet for ten years? The test is the ephemeris of JPL Horizons, the positions that NASA uses to point its telescopes and its spacecraft [@horizons2026]. The data set `horizons-encke` holds the positions of the comet, the Sun and the planets every 10 days from 2017 to 2027.

@fig:ode-opening (b) shows the answer. With the Sun by itself, the computed comet is 42 million km off after ten years. That is more than a quarter of the distance from the Earth to the Sun. Jupiter and Saturn bring the error down to 1.4 million km. With all eight planets, the jets and a small term from relativity, the code stays within 114 km of Horizons. The position of the comet is itself uncertain by 100 to 500 km.

The chapter builds the code in order. @sec:ode-first-order writes any equation of motion as a system of first order, and recalls Euler's method. @sec:ode-runge-kutta builds the midpoint method and the Runge-Kutta method of order 4, known as RK4. @sec:ode-adaptive lets the step shrink near the Sun and grow far from it. @sec:ode-stiff treats stiff equations, where stability and not accuracy limits the step, and takes the implicit Euler step for them. @sec:ode-comet adds the planets, the jets and relativity to the force on the comet, one at a time. In the lab of @sec:ode-encke-lab you run the code against the data, and weigh the error of the steps against the error of the model. @sec:ode-misconceptions closes with four wrong ideas.

## Goals

After this chapter you can:

- write an equation of motion of any order as a system of first order, and say when its solution exists and is unique;
- integrate a system by Euler's method, the midpoint method and RK4, and give the order and the cost of each;
- measure the order of a method from its errors with several steps;
- estimate the error of a step by step doubling, and let the step adapt to a tolerance;
- tell the error of one step from the error at the end of a run;
- recognise a stiff equation, and take an implicit step for it;
- follow comet 2P/Encke for ten years and compare it with the ephemeris of JPL.

## Are you ready?

This chapter uses Euler's method from Chapter 1 (@sec:gop-types-functions) and from Volume F3 (@sec:fod-euler). It also uses Newton's law of gravitation, Kepler's laws and the Taylor series of a function of two variables. Try the questions.

::: check chk:ode-ready
1. Write $y'' = -y$ as two equations with first derivatives only.
2. Take one Euler step of $y' = -2y$ from $y(0) = 1$ with $h = 0.1$. Compare with the exact $y(0.1)$.
3. Expand $f(t + h, y + k)$ to the first order in $h$ and $k$.
4. An ellipse about the Sun has the semi-major axis $a = 2.2$ au and the eccentricity $e = 0.85$. How far from the Sun is its perihelion?
:::

## Predict

Before you read on, write down your answers. (1) Euler's method follows Encke round one orbit from perihelion, with steps of one day. Where does the computed comet end: near perihelion again, a few tenths of an au away, or more than 10 au from the Sun? (2) The step of RK4 is halved. By what factor does its error at the end fall: 2, 4 or 16? (3) A step that keeps the error of each step at a fixed size follows Encke round its orbit. How much longer is its longest step than its shortest: about 2 times, 10 times or 80 times? (4) Bismuth-214 decays with a half-life of 20 minutes into polonium-214, whose half-life is 163 microseconds. How many steps does Euler's method need to follow the pair for one hour: about 100, 10,000 or millions? @sec:ode-first-order, @sec:ode-runge-kutta, @sec:ode-adaptive and @sec:ode-stiff give the answers, and @exr:ode-predict-check asks you to check yours.
