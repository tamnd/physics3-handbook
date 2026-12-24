---
title: Kelvin and Clausius
---

The sea holds an enormous store of internal energy. A ship could take heat from the sea around it, turn it into work on its propeller and leave a trail of slightly colder water. The first law allows such a ship, since no energy is made from nothing, so why has nobody built one? A machine of this kind is called a *perpetual motion machine of the second kind*. The first kind makes energy from nothing and breaks the first law, while the second kind breaks a law of its own.

## Two statements

Kelvin and Clausius found that law in the years around 1850, each from a different side. Kelvin looked at engines, and Clausius at the flow of heat. Their statements share two words that matter: *only result*.

::: law law:sdl-second-law (The second law of thermodynamics) {evidence=lab:sdl-peltier}
The **second law of thermodynamics** limits the processes that the first law allows. It has two classic forms.

The **Kelvin statement**: no process is possible whose only result is that heat is taken from a reservoir and turned entirely into work.

The **Clausius statement**: no process is possible whose only result is that heat passes from a colder body to a hotter one.
:::

The ship breaks the Kelvin statement: it takes heat from one reservoir, the sea, and turns all of it into work. @fig:sdl-violators a draws such a machine. The Kelvin statement is the form that Chapter 6 used. An engine that works in a cycle must give some of its heat to a colder body, so its efficiency is less than 1.

The words *only result* do a great deal of work. An ideal gas that expands at a fixed temperature takes in heat and turns all of it into work, as in @ex:sdl-undo run backward. But the gas ends with a larger volume, a second result, and to use it again you must squeeze it back with work. A fridge does move heat from its cold inside to the warmer kitchen, but it needs electrical energy, and that too is a second result. Neither breaks the law.

::: figure fig:sdl-violators {fig=t1-07-violators width=1}
Two machines that the second law forbids, drawn as energy diagrams. (a) A machine against Kelvin takes the heat $Q$ from a single reservoir and gives it all out as the work $W_\mathrm{out} = Q$. (b) A machine against Clausius takes the heat $Q$ from a cold reservoir and gives it to a hot one, with no work.
:::

## The two say the same thing

At first sight the two statements are about different things, since Kelvin speaks of work and Clausius speaks only of heat. How can each follow from the other? The proof is by contradiction. A machine against one statement, joined to an ordinary machine, makes a machine against the other.

::: derivation der:sdl-equivalence (Kelvin and Clausius are equivalent)
*If Clausius fails, Kelvin fails.* Suppose a machine C moves the heat $Q$ from a cold reservoir to a hot one, with nothing else changed. Run an ordinary engine E between the same two reservoirs. In each cycle it takes $Q_\mathrm{h}$ from the hot reservoir, gives out the work $W_\mathrm{out}$ and gives $Q_\mathrm{c}$ to the cold reservoir. Make C move exactly $Q = Q_\mathrm{c}$ back up. The cold reservoir then ends as it began. The hot reservoir has lost $Q_\mathrm{h} - Q_\mathrm{c}$, and the pair has given out the work $W_\mathrm{out} = Q_\mathrm{h} - Q_\mathrm{c}$. The pair takes heat from a single reservoir and turns it all into work, against Kelvin.

*If Kelvin fails, Clausius fails.* Suppose a machine K takes the heat $Q$ from a hot reservoir and gives out the work $W = Q$, with nothing else changed. Use the work to drive a fridge F between the hot reservoir and a cold one. It takes $Q_\mathrm{c}$ from the cold reservoir and gives $Q_\mathrm{c} + W$ to the hot one. Together, the hot reservoir gains $Q_\mathrm{c} + W - Q = Q_\mathrm{c}$, and the cold one loses $Q_\mathrm{c}$, with no work left over. The pair moves heat from cold to hot and does nothing else, against Clausius.

So a machine against either statement gives a machine against the other. If one statement is true, the other is true as well.
:::

::: lean der:sdl-equivalence
Lean checks the logic of this derivation. A cycle is written as three numbers: the heat from the hot reservoir, the heat from the cold one, and the work. Lean assumes that cycles can be added and scaled, and that one ordinary engine and one ordinary fridge exist. Then each of the two forms follows from the other.
:::

@fig:sdl-joined draws the two joined machines, and its moving figure lets you change the work that the fridge needs, from none at all upward. As long as the fridge needs less work than the engine gives, the pair breaks the Kelvin statement.

::: figure fig:sdl-joined {fig=t1-07-joined width=1 interactive=sdl-joined}
The two halves of the proof, with the energies of each cycle in joules. (a) An engine E takes \qty{100}{J} and gives out \qty{25}{J} of work. It is joined to a machine C against Clausius, which moves its \qty{75}{J} back up. The pair turns \qty{25}{J} from the hot reservoir into work. (b) A machine K against Kelvin turns \qty{25}{J} into work and drives a fridge F that moves \qty{75}{J} up. The pair moves \qty{75}{J} from cold to hot with no work.
:::

::: example ex:sdl-equivalence (The proof with numbers)
An engine E works between two reservoirs. In each cycle it takes \qty{100}{J} from the hot one, gives out \qty{25}{J} of work and gives \qty{75}{J} to the cold one. (a) A machine C against Clausius moves \qty{75}{J} from the cold reservoir to the hot one in each cycle. Find the net effect of E and C together. (b) A machine K against Kelvin turns \qty{25}{J} of heat from the hot reservoir into work. Its work drives E backward as a fridge. Find the net effect.

*Solve.* (a) The cold reservoir gets \qty{75}{J} from E and loses \qty{75}{J} to C, so it does not change. The hot reservoir loses \qty{100}{J} to E and gets \qty{75}{J} from C, a loss of \qty{25}{J}. The pair gives out \qty{25}{J} of work. Heat from one reservoir has become work and nothing else: Kelvin fails.

(b) Run backward, E takes in \qty{25}{J} of work and \qty{75}{J} from the cold reservoir, and gives \qty{100}{J} to the hot one. K takes \qty{25}{J} from the hot reservoir. So the hot reservoir gains $100 - 25 = \qty{75}{J}$, the cold one loses \qty{75}{J}, and no work is left. Heat has gone from cold to hot and nothing else: Clausius fails.

*Check.* In both parts the energy adds up, as the first law demands. Only the second law is broken.
:::

From now on we speak of *the* second law, in whichever form suits the problem. Kelvin's form suits engines, and Clausius's form suits fridges and the flow of heat. Thermodynamics offers no proof of either, since both rest on experience: nobody has ever built the ship of the opening, though many have tried.

::: check chk:sdl-statements
1. An inventor claims an engine that takes \qty{1000}{J} of heat from the air of a room in each cycle and gives out \qty{1000}{J} of work. Which law does it break, and which does it obey?
2. A gas in a cylinder takes in \qty{200}{J} of heat at a fixed temperature and does \qty{200}{J} of work on a piston. Why does this not break the Kelvin statement?
3. A fridge moves heat from its cold inside to the warmer kitchen. Why does it not break the Clausius statement?
4. In @ex:sdl-equivalence a, suppose C needs \qty{10}{J} of work in each cycle. Find the net effect of the pair.
:::
