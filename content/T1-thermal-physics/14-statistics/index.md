---
title: A first look at statistics
---

::: figure fig:stt-opening {fig=t1-14-opening width=1}
(a) The gravestone of Ludwig Boltzmann in Vienna, in a sketch. The equation above his bust says that the entropy $S$ is a constant times the logarithm of a number $W$. (b) What such a number is. Four coins can show two heads in six ways, and all six look the same to anyone who only counts heads.
:::

In the Central Cemetery of Vienna stands a gravestone with an equation on it. Below the equation is the bust of Ludwig Boltzmann, a man with a full beard, who died in 1906. The equation is short enough to read as you walk past: $S = k \log W$ (@fig:stt-opening).

On the left stands the entropy. You know it from Chapter 8 as a sum of heats, each divided by its temperature. You have measured it with ice, a scale and a thermometer. On the right stands a letter from the German word *Wahrscheinlichkeit*, which means probability. It is a plain number, the result of counting. What is there to count in a cup of water? And how can the answer have anything to do with heat?

Boltzmann's reply was that heat hides something. When you know the pressure, the volume and the temperature of a gas, you know almost nothing about its molecules. They could be in this place or in that one, fast or slow, in more ways than anyone could write down. The entropy tells how many ways there are. In 1877 he worked this out for a gas [@boltzmann1877], at a time when many good physicists doubted that molecules exist at all.

This chapter takes the count seriously. It begins with coins, because coins can be counted by hand. Then it counts the ways to share energy in a solid, and temperature comes out of the count. The third section turns to the gas in your room and asks how many of its molecules are fast. That question has an exact answer, and in 1955 two physicists in New York checked it with a spinning drum and a beam of atoms.

The chapter uses the kinetic theory of Chapter 2 and the entropy of Chapter 8. It is a first look only, and volume T2 goes on from here.

## Goals

After this chapter you can:

- tell a microstate from a macrostate, and count the microstates of a set of coins and of a simple solid;
- say why heat flows from hot to cold and why a gas spreads out, by counting;
- find an entropy from a count with Boltzmann's formula, and a temperature from the slope of the entropy;
- find the most likely speed, the mean speed and the root-mean-square speed of the molecules of a gas;
- find the fraction of the molecules that are faster than a given speed, and use it to say which gases a planet keeps;
- say how a turning drum sorts atoms by speed, and why it does not see the curve of the gas itself;
- measure how the speeds of shaken beads spread, with a phone.

## Are you ready?

Try these questions first. If an answer is wrong, read @sec:gas-kinetic-temperature again, or @sec:ent-changes, or @sec:ent-increase.

::: check chk:stt-ready
1. Find $\ln(ab)$ and $\ln(a^N)$ in terms of $\ln a$ and $\ln b$.
2. What does a thermometer tell you about the molecules of an ideal gas?
3. One mole of an ideal gas doubles its volume at a fixed temperature. By how much does its entropy grow?
4. A gas rushes into an empty vessel and spreads out. Its energy does not change. Why does it not go back?
5. At which $x > 0$ does $x^2 e^{-x^2}$ have its peak?
:::

## Predict

Two trays hold 100 fair coins each (@fig:stt-predict). Tray (a) shows heads and tails in no order that you can see, and there happen to be 50 heads. Tray (b) shows 100 heads. You shake a third tray and look at each of its places in turn. Which is more likely: that it comes out coin for coin like tray (a), or coin for coin like tray (b)? How many times more likely? Write down your guess. @sec:stt-microstates gives the answer.

::: figure fig:stt-predict {fig=t1-14-predict width=0.85}
Two trays of 100 coins. A filled circle is a head, and an open one is a tail. (a) There are 50 heads, in no order that the eye can find. (b) All 100 coins show heads.
:::
