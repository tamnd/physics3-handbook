---
title: Microstates and macrostates
---

Shake four coins in a cup and tip them out on the table. Do it a few dozen times, and count the heads each time. Two heads will turn up about six times as often as four. Yet no coin knows what the others do, and each one lands as it likes. Where does the difference come from? It comes out as soon as you write down every result.

## Four coins

Each coin can land in two ways, so four coins can land in $2 \times 2 \times 2 \times 2 = 16$ ways. @fig:stt-four-coins shows them all, sorted by the number of heads. One of them has four heads. Six of them have two. Nothing prefers two heads. There are more ways to get there, and that is all.

::: figure fig:stt-four-coins {fig=t1-14-four-coins width=0.85}
The 16 ways in which four coins can land, one row of four circles for each way. A filled circle is a head. The columns are sorted by the number of heads $n$, and the number below each column counts its rows.
:::

Two words keep the two ways of looking apart.

::: definition def:stt-microstate (Microstate, macrostate, multiplicity)
A **microstate** of a system says everything about each of its parts. A **macrostate** says only what can be seen without looking at the parts one by one. Many microstates can belong to one macrostate, and their number is the **multiplicity** $\Omega$ of the macrostate.
:::

For coins, the microstate says which coins show heads, and the macrostate says how many do. For a gas, the microstate gives the place and the velocity of every molecule. The macrostate gives the pressure, the volume and the temperature. Nearly everything in this volume so far was about macrostates.

With fair coins, each of the 16 microstates comes up equally often. So the chance of a macrostate is its share of the microstates:
$$ P = \frac{\Omega}{\Omega_\text{all}} . $$ {#eq:stt-chance}
Two heads have the chance $6/16$, and four heads have the chance $1/16$.

Is this also true for a gas? Physics takes it as an assumption: *an isolated system in equilibrium is found equally often in each microstate that is open to it*. Nobody has derived this for a real gas from the laws of motion. It is a bold guess, and it earns its place by what follows from it. The last part of this chapter puts one of its results to the test.

The two trays of @fig:stt-predict are now easy to judge. Each one is a single microstate of 100 coins, and all microstates are equally likely. So the wild pattern of tray (a) is exactly as rare as the 100 heads of tray (b). Tray (a) looks ordinary because so many others look like it. We see the macrostate, and we take it for the microstate.

## Counting without a list

For 100 coins nobody can draw the list. A formula does it.

::: derivation der:stt-binomial (The multiplicity of $n$ heads)
Take $N$ coins, and choose the $n$ that show heads. The first choice has $N$ coins to pick from, the second $N - 1$, and the last $N - n + 1$. That makes
$$ N(N - 1)\cdots(N - n + 1) = \frac{N!}{(N - n)!} $$
ways to pick them in order. But the order does not matter. The same $n$ coins can be picked in $n!$ orders, and all of them give the same microstate. So divide by $n!$:
$$ \Omega(N, n) = \frac{N!}{n!\,(N - n)!} . $$ {#eq:stt-binomial}
This is the *binomial coefficient* (math3:P1). In @der:mxr-chain it counted the shapes of a chain.
:::

::: lean der:stt-binomial
Lean checks this derivation by a count of sets. A microstate is the set of the $n$ coins that show heads. Lean shows that the number of these sets times $n!$ is $N(N - 1)\cdots(N - n + 1)$. So their number is @eq:stt-binomial, for each $n \le N$.
:::

For four coins and two heads it gives $24/(2 \times 2) = 6$, as in the figure.

::: example ex:stt-hundred (One hundred coins)
Find the chance that 100 coins show exactly 50 heads, and the chance that they show 100 heads.

*Solve.* There are $2^{100} = 1.268 \times 10^{30}$ microstates. By @eq:stt-binomial, 50 heads have
$$ \Omega(100, 50) = \frac{100!}{50!\,50!} = 1.009 \times 10^{29} , $$
so $P = 1.009 \times 10^{29}/(1.268 \times 10^{30}) = 0.0796$. About one throw in 13 has exactly 50 heads. A hundred heads are a single microstate, and $P = 1/2^{100} = 7.9 \times 10^{-31}$.

*Check.* The Universe is about $4.4 \times 10^{17}$ seconds old. Throw all the coins once in each of those seconds, and the chance to see 100 heads at least once is $3.5 \times 10^{-13}$. No law forbids it. It does not happen.
:::

## Why large numbers look certain

@fig:stt-macrostates shows the chance of each macrostate for 4, 20 and 100 coins. In each panel the axis runs from no heads to all heads. With four coins almost anything can happen. With 100 coins, 96 throws out of 100 have between 40 and 60 heads. With 1000 coins, a share outside that range turns up about twice in ten billion throws.

::: figure fig:stt-macrostates {fig=t1-14-macrostates width=1 interactive=stt-coins}
The chance of each share of heads for (a) 4, (b) 20 and (c) 100 coins. Each graph is scaled to its own highest bar. With more coins the likely shares crowd around one half.
:::

How fast does the peak get narrow? @der:mxr-chain has done the work already. Its links point right or left, as our coins show heads or tails. Write $n = N/2 + s$, so that $s$ is the surplus of heads over one half. Then for a large $N$
$$ \Omega \approx \Omega_\mathrm{max}\, e^{-2s^2/N} . $$ {#eq:stt-bell}
This is a bell curve, the *normal distribution* of statistics. Its standard deviation is
$$ \sigma = \tfrac12\sqrt{N} , \qquad \frac{\sigma}{N} = \frac{1}{2\sqrt{N}} . $$ {#eq:stt-width}
The width grows with $N$, but only as its square root. So as a share of all the coins it shrinks. For 100 coins it is 5 %, for ten thousand coins it is 0.5 %, and for a million coins 0.05 %.

A gas has far more parts than that. Take the air of one breath, about $10^{22}$ molecules. At any moment each molecule is in the left half of its container or in the right half, like a coin. The number on the left differs from one half by about five parts in $10^{12}$. No gauge can see that.

::: example ex:stt-one-percent (A surplus of one per cent)
How likely is it that the left half of a bottle with $N = 10^{22}$ molecules holds 1 % more of them than it should?

*Solve.* It should hold $N/2$, so the surplus is $s = 0.01 \times N/2 = 0.005N$. By @eq:stt-bell the chance is smaller than that of the even split by the factor
$$ e^{-2s^2/N} = e^{-5 \times 10^{-5} N} = e^{-5 \times 10^{17}} = 10^{-2.2 \times 10^{17}} . $$
*Check.* Compare it with 100 coins and the same 1 %. That is $s = 0.5$, less than one coin, and the factor is $e^{-0.005}$. A small number of molecules crowds together all the time. A large number never does. The physics of one molecule is the same in both.
:::

## The way forward

Now look again at the gas that rushed into an empty vessel in Chapter 7. At the start all its molecules are in the left half. That is a macrostate, and it has a certain number of microstates. The molecules fly about and hit each other, and so the gas wanders from one microstate to the next. It has no aim and no plan. But nearly all the microstates that it can reach have the molecules spread over both halves. So that is where you find it.

Will it ever go back? The motion of the molecules allows it. For four molecules it happens in one look out of 16, as Chapter 7 said, and for $N$ molecules in one look out of $2^N$. For a real gas the time that you would have to wait makes the age of the Universe look like nothing. The second law is a statement about large numbers. It gives a direction to things because there are so many more ways to be spread out than to be together.

::: check chk:stt-microstates
1. Three coins are thrown. List the microstates of the macrostate with one head.
2. Find the multiplicity of 3 heads among 10 coins, and its chance.
3. A throw of 100 coins gives 60 heads. By @eq:stt-bell, how much rarer is this than 50 heads?
4. By what factor does the relative width of the peak change if the number of coins grows from 100 to 10 000?
5. A lottery draws 6 numbers out of 49. Someone says that 1, 2, 3, 4, 5, 6 can never win. Is it less likely than any other ticket?
:::
