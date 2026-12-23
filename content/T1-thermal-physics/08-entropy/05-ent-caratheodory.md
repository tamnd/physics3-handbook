---
title: "Carathéodory's form"
---

Fill a good vacuum flask with cool water, close it and shake it hard for ten minutes. The water gets a little warmer, by a few tenths of a kelvin. Now try to make it colder by shaking. You may shake gently, fast, or upside down, and it will not work. With the heat shut off there are states that you can reach from where you are, and there are states that you cannot. The second law can be told as a story about these two kinds of states, without a single engine in it.

## What a closed flask can reach

A gas in a cylinder with insulation all round has two handles. You can move the piston, and you can stir. Take the \qty{0.10}{mol} of air of @fig:ent-two-paths in state A, at \qty{300}{K} in \qty{2.5}{L}, and see how far these handles take us (@fig:ent-reach).

- Pull the piston out slowly. The gas moves down along the adiabat, to \qty{227}{K} at \qty{5.0}{L}. Push it back, and it returns to A.
- Stir at a fixed volume. The gas gets warmer.
- Let it rush into a larger space. Its volume grows and its temperature stays.

::: figure fig:ent-reach {fig=t1-08-reach width=0.85}
The states that air can reach from A when no heat goes through the walls. The thick curve is the adiabat through A. On the shaded side the entropy is larger than at A, and every such state can be reached. The three states marked by open circles belong to @ex:ent-reach.
:::

Any mix of the three leads to the adiabat or to the shaded side of @fig:ent-reach. On the other side @eq:ent-ideal-gas gives less entropy than at A. No way leads there, because a process with no heat cannot lower the entropy.

::: example ex:ent-reach (Which states can the gas reach?)
The air starts in state A, and no heat goes through the walls. Can it reach (a) \qty{250}{K} in \qty{5.0}{L}, (b) \qty{220}{K} in \qty{5.0}{L}, (c) \qty{290}{K} in \qty{2.5}{L}?

*Solve.* Use @eq:ent-ideal-gas with $C_V = \qty{2.0785}{J/K}$ and $nR = \qty{0.8314}{J/K}$. The volume adds $0.8314\ln 2 = \qty{0.576}{J/K}$ in (a) and (b), and nothing in (c).

- (a) $\Delta S = 2.0785\ln(250/300) + 0.576 = \qty{+0.197}{J/K}$. It can. Pull the piston slowly to \qty{5.0}{L}, where the gas is at \qty{227.4}{K}. Then stir until it is at \qty{250}{K}, which takes $2.0785 \times 22.6 = \qty{47}{J}$ of work.
- (b) $\Delta S = 2.0785\ln(220/300) + 0.576 = \qty{-0.068}{J/K}$. It cannot.
- (c) $\Delta S = 2.0785\ln(290/300) = \qty{-0.070}{J/K}$. It cannot.

*Check.* The coldest that the gas can be at \qty{5.0}{L} is \qty{227.4}{K}, on the adiabat. State (a) lies above this and state (b) below.
:::

State (c) is a hint of something general. It lies only \qty{10}{K} below A. A state \qty{1}{K} below cannot be reached either, nor can one a thousandth of a kelvin below. The states that are closed to us are not somewhere far off. They begin right beside us.

::: law law:ent-caratheodory (Carathéodory's principle)
As close as you like to any state of equilibrium of a system, there are states that the system cannot reach from it by any process without heat.
:::

Constantin Carathéodory, a mathematician born in Berlin to a Greek family, published this form in 1909 [@caratheodory1909]. It is called **Carathéodory's principle**. It speaks of no cycle, no engine and no reservoir. It asks only what a system can do behind walls that let no heat through.

## Why heat has a hidden function

How can such a modest sentence lead to entropy? The road goes through a question of calculus. The small heat on a reversible path of an ideal gas is
$$ \delta Q_\mathrm{rev} = C_V\,\mathrm{d}T + \frac{nRT}{V}\,\mathrm{d}V . $$ {#eq:ent-heat-form}
Is it the small change of some function of $T$ and $V$? If it were, the two coefficients would pass a test. The slope of the first along $V$ would equal the slope of the second along $T$, since the order of two partial derivatives does not matter. The first slope is zero, and the second is $nR/V$. The test fails, and this is once more the fact that a gas has no definite amount of heat in it.

Now divide the whole line by $T$:
$$ \frac{\delta Q_\mathrm{rev}}{T} = \frac{C_V}{T}\,\mathrm{d}T + \frac{nR}{V}\,\mathrm{d}V . $$
The slope of $C_V/T$ along $V$ is zero, and the slope of $nR/V$ along $T$ is zero. The test is passed, and the function is the entropy of @eq:ent-ideal-gas. A factor that turns such an expression into the change of a function is called an **integrating factor** (math3:N2). For heat it is $1/T$.

With two variables this is no surprise, because an integrating factor always exists there. The surprise begins with three. Think of a car beside a gap in a row of parked cars. Its place needs three numbers: two for where it stands and one for the way it points. The wheels forbid it to slide sideways. And yet you can bring it into the gap (@fig:ent-parking). Pull straight forward, beside the car in front. Then roll back in a slight S, with the wheel turned first one way and then the other. The forbidden direction does not close off a single place. For a rule like that of the wheels no integrating factor exists.

::: figure fig:ent-parking {fig=t1-08-parking width=1}
Two rules that forbid a direction. (a) A car cannot slide sideways. One move straight forward (1 to 2) and one move back in an S (2 to 3) still bring it to the place beside the first. Every place nearby can be reached. (b) A system without heat, on a reversible path, stays on the surface through its state on which $S$ is fixed. The places next to the surface, such as the open point, cannot be reached.
:::

Heat is not like the wheels of the car. If it were, small reversible steps without heat would lead from any state to every state near it, and Carathéodory's principle says that they do not. What Carathéodory added is a theorem that runs the other way. If near every state there are some that cannot be reached, then $\delta Q_\mathrm{rev}$ has an integrating factor around each state, however many variables the system has. So the states are arranged in layers, one on top of the other. A reversible change without heat stays in its layer, and the entropy is the number that tells the layers apart. By placing two systems in contact he showed further that one factor serves for all bodies, and that it depends only on the temperature. It is one over the thermodynamic temperature.

## Two roads to one law

Kelvin and Clausius begin with machines, and the entropy comes at the end of a long argument. Carathéodory begins with states and with a theorem of geometry. His road shows which part of the second law is mathematics and which part is experience. The experience is small: near every state there is one that cannot be reached.

One thing his principle leaves open. It says that some states are closed, but it does not say on which side they lie. That entropy grows and does not fall takes one more look at nature. A single stirred cup is enough, for stirring warms water and never cools it.

::: check chk:ent-caratheodory
1. Air at \qty{300}{K} in \qty{2.5}{L} sits behind walls that let no heat through. Can it reach \qty{300}{K} in \qty{2.0}{L}? Use the entropy.
2. Name two different ways from state A of @fig:ent-reach to \qty{300}{K} in \qty{5.0}{L} with no heat.
3. Is $y\,\mathrm{d}x - x\,\mathrm{d}y$ the change of a function of $x$ and $y$? What happens if you divide it by $y^2$?
4. The walls are not insulated any more, and heat may pass. Which states can the gas then reach?
:::
