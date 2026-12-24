---
title: How far from ideal
---

A hydrogen car carries its fuel in a tank of \qty{125}{L} at \qty{700}{bar}. The ideal-gas law says that such a tank holds \qty{7.4}{kg} at \qty{15}{°C}. The pump fills in \qty{5.0}{kg}, and then the tank is full. A third of the range of the car is missing, and the only thief is the gas law. So we need a number that says how far a gas is from ideal, and a way to compute it.

## One number for the deviation

Everything in this chapter concerns one mole, so we use the *molar volume* $V_\mathrm{m} = V/n$. For an ideal gas $pV_\mathrm{m} = RT$. For a real gas we measure the ratio of the two sides.

::: definition def:rgs-compressibility (Compressibility factor)
The **compressibility factor** of a gas is
$$ Z = \frac{pV_\mathrm{m}}{RT} . $$ {#eq:rgs-z}
It has no unit, and it is 1 for an ideal gas. At a given pressure and temperature, the gas takes up $Z$ times the volume of an ideal gas.
:::

The name is an old one and a little unlucky. $Z$ does not say how easily a gas is compressed, as the isothermal compressibility of Chapter 11 does. It only compares the gas with an ideal one. For the hydrogen in the tank $Z = 1.47$. It needs 1.47 times the room that the simple law gives it, so the tank holds less. @fig:rgs-z compares five gases at one temperature.

::: figure fig:rgs-z {fig=t1-13-z width=1}
The compressibility factor of five gases at \qty{300}{K} against the pressure [@lemmon2026]. (a) Up to \qty{600}{bar}. The line of carbon dioxide falls straight down at \qty{67}{bar}, where the gas turns to liquid. (b) The first \qty{50}{bar}, on a finer scale. All lines start at 1.
:::

There are two kinds of behaviour. The lines of helium and hydrogen rise from the start. Those of nitrogen, methane and carbon dioxide first fall, and at high pressure they rise too. Two causes are at work, and they pull in opposite directions.

- *Attraction.* Two molecules that pass each other at a short distance pull on one another. The molecules hold together a little, so they press less on the walls. This makes $Z$ smaller.
- *Size.* A molecule takes up room, and no other molecule can be there. The room that is left is less than the volume of the bottle, so the molecules hit the walls more often. This makes $Z$ larger.

At a low density both effects are small, and at the start of each line the stronger one wins. At a high density the molecules are packed closely, and the size always wins.

## The virial expansion

How should $Z$ depend on the density? An effect that needs two molecules close together grows with the number of pairs that meet. For each molecule, the chance that another one is near is proportional to the density $1/V_\mathrm{m}$. Three molecules close together are rarer, and that chance goes with $1/V_\mathrm{m}^2$. So we write $Z$ as a series in the density.

::: definition def:rgs-virial (Virial expansion)
The **virial expansion** of a gas is the series
$$ \frac{pV_\mathrm{m}}{RT} = 1 + \frac{B}{V_\mathrm{m}} + \frac{C}{V_\mathrm{m}^2} + \cdots $$ {#eq:rgs-virial}
The coefficients $B$, $C$ and so on depend on the gas and on the temperature, but not on the density. $B$ is the *second virial coefficient*. It is a volume for each mole.
:::

You have met $B$ in Chapter 2, where the law read $Z = 1 + Bp/(RT)$. That is the first step of the same series, since at low density $1/V_\mathrm{m}$ is nearly $p/(RT)$. It gives $B$ a plain meaning. Multiply by $RT/p$ and the first step becomes
$$ V_\mathrm{m} \approx \frac{RT}{p} + B . $$ {#eq:rgs-shift}
A mole of a thin gas takes up the ideal volume plus $B$. The shift does not depend on the pressure.

::: example ex:rgs-mole-co2 (A mole of carbon dioxide)
At \qty{300}{K} carbon dioxide has $B = \qty{-121}{cm^3/mol}$. Find the volume of one mole at \qty{1.00}{bar} and at \qty{20.0}{bar}, and the compressibility factor.

*Solve.* At \qty{1.00}{bar} the ideal volume is $RT/p = 8.314 \times 300/10^5 = \qty{24.94}{L}$. With $B$ it is $24.94 - 0.12 = \qty{24.82}{L}$, and $Z = 24.82/24.94 = 0.995$. At \qty{20.0}{bar} the ideal volume is \qty{1.247}{L}, and the shift is still \qty{-0.121}{L}. So the mole takes up \qty{1.126}{L}, and $Z = 0.903$.

*Check.* The measured value at \qty{20.0}{bar} is $Z = 0.893$. The first step by itself is off by 0.01. At \qty{50}{bar} it would give 0.76 instead of the measured 0.69, and there the terms with $C$ and more are needed.
:::

## What $B$ says about the molecules

@fig:rgs-virial shows the second virial coefficient of the five gases. All five lines have the same shape. In the cold $B$ is large and negative. As the gas gets warmer, $B$ rises, passes through zero, and then stays near a small positive value.

::: figure fig:rgs-virial {fig=t1-13-virial width=0.9}
The second virial coefficient of five gases against the temperature, worked out from measured densities [@lemmon2026]. The dots mark the Boyle temperatures, where $B = 0$. The one of carbon dioxide lies outside the graph, above \qty{700}{K}.
:::

Slow molecules stay near one another for longer, and the attraction has time to act. That is the cold side of the graph. Fast molecules hardly notice the attraction, but they cannot run through each other. That is the warm side. In between lies a temperature at which the two effects cancel.

::: definition def:rgs-boyle (Boyle temperature)
The *Boyle temperature* $T_\mathrm{B}$ of a gas is the temperature at which its second virial coefficient is zero.
:::

At its Boyle temperature a gas follows the ideal law up to fairly high pressures. For nitrogen $T_\mathrm{B} = \qty{326}{K}$, not far from the temperature of your room, and that is a piece of luck for all who weigh and measure air. For helium it is \qty{24}{K}, and for methane \qty{509}{K}.

The warm end of the graph measures the size of a molecule. The next step shows how.

::: derivation der:rgs-pair (The room that two balls take from each other)
Think of the molecules as hard balls of radius $r$ and volume $v_0 = \tfrac43\pi r^3$, with no attraction (@fig:rgs-pair). The centres of two balls can never be closer than $2r$. So each ball keeps the centre of the other one out of a sphere of radius $2r$. This sphere has the volume
$$ \tfrac43\pi(2r)^3 = 8v_0 . $$
It belongs to the two balls of the pair together. Shared out, each molecule closes off $4v_0$ to the others. For one mole this is the volume
$$ b = 4N_\mathrm{A}v_0 . $$ {#eq:rgs-b}
The centres can move only in $V_\mathrm{m} - b$, so the pressure is $p = RT/(V_\mathrm{m} - b)$, as long as the gas is thin. Then $V_\mathrm{m} = RT/p + b$. Compare with @eq:rgs-shift: for hard balls $B = b$.
:::

::: lean der:rgs-pair
Lean checks the algebra of this derivation. The closed ball of the pair has the volume $8v_0$. The share of a mole of molecules is $b = 4N_\mathrm{A}v_0$, and $p = RT/(V_\mathrm{m} - b)$ gives $V_\mathrm{m} = RT/p + b$. That the closed volumes of the pairs add up is an assumption of the model.
:::

::: figure fig:rgs-pair {fig=t1-13-pair width=0.8}
Two hard balls of radius $r$ that touch. The centre of the second ball cannot enter the dashed sphere of radius $2r$, which has eight times the volume of a ball.
:::

So a bottle feels too small by four times the volume of the molecules themselves. For helium the warm end of @fig:rgs-virial lies near \qty{12}{cm^3/mol}. Put this into @eq:rgs-b, and a helium atom has a radius of \qty{0.11}{nm}. You have measured an atom with a bottle and a pressure gauge.

The virial expansion is exact as long as it converges, and tables of $B$ are how engineers and chemists correct their gases. It has one weakness for our question. It starts from the thin gas and works its way up, so it can never tell what happens when the gas becomes a liquid.

::: check chk:rgs-virial
1. A gas has $Z = 0.80$ in a bottle. Does the bottle hold more or less of it than the ideal-gas law says?
2. Why does $Z$ of every gas go above 1 at a high enough pressure?
3. Methane has $B = \qty{-42}{cm^3/mol}$ at \qty{300}{K}. Find $Z$ at \qty{10}{bar}.
4. A gas is at its Boyle temperature. Do its molecules attract each other?
5. In @fig:rgs-predict, which of the three gases have a positive $B$ at \qty{300}{K}?
:::
