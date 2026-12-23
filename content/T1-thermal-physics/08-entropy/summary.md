---
title: Summary
---

- Take a system round any cycle, count the heat that it takes in as positive, and divide each heat by the temperature of the body that gives it. The sum is never positive: $\oint \delta Q/T \le 0$. This is Clausius's inequality, and it follows from the second law in the form of Kelvin. The equals sign holds for a reversible cycle. The inequality tests a machine with any number of sources of heat, such as a fridge that runs on a flame.
- On every reversible path between two states, the sum of $\delta Q/T$ is the same. So there is a function of state, the entropy $S$, with $\mathrm{d}S = \delta Q_\mathrm{rev}/T$. A tenth of a mole of air that goes from A to B by two paths takes in \qty{485}{J} on one and \qty{571}{J} on the other, and gains \qty{1.419}{J/K} on both.
- To find the change of the entropy in a real process, choose any reversible path between the same two states. The heat of the real process does not give it: water that is stirred takes in no heat and still gains entropy.
- The first law then reads $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$. All the letters in it belong to the state, so it holds for reversible and for real changes.
- A body of fixed heat capacity that warms gains $C\ln(T_2/T_1)$. A body that melts or boils gains $mL/T$: \qty{1.22}{kJ/K} for a kilogram of ice, and \qty{6.05}{kJ/K} for a kilogram of water that boils away. An ideal gas gains $C_V\ln(T_2/T_1) + nR\ln(V_2/V_1)$, one term for the temperature and one for the room.
- On a $T$-$S$ diagram the area under a reversible path is the heat. The Carnot cycle is a rectangle there, and its efficiency can be read off by eye.
- When heat flows from a hot body to a cold one, the cold one gains more entropy than the hot one loses. Mixing \qty{1.0}{kg} of water at \qty{80}{°C} with \qty{1.0}{kg} at \qty{20}{°C} makes \qty{36.2}{J/K}. A slow, reversible change makes none.
- The entropy of a system that trades no heat with its surroundings never falls. Count every body that takes part, and the sum of the changes is the entropy made, $S_\mathrm{made} \ge 0$. It is zero only for a reversible process. A single body may well lose entropy, as water does when it freezes.
- Entropy made is work lost. In surroundings at $T_0$ the loss is $T_0\,S_\mathrm{made}$: \qty{1729}{J} for a mole of gas that doubles its volume through a valve at \qty{300}{K}.
- The law gives time a direction, but only together with a start of low entropy. Living things keep the law. They live in the stream from the hot Sun to cold space, which carries away over twenty times the entropy that it brings.
- Carathéodory's form needs no engine. Near every state there are states that cannot be reached without heat. From this it follows that $\delta Q_\mathrm{rev}$ has an integrating factor, $1/T$, and that the states lie in layers of fixed entropy.
- In the lab, ice in warm water gives the latent heat of fusion from the slope of a line. The simulated readings give \qty{327(6)}{kJ/kg}, and so \qty{1.20(2)}{kJ/(kg.K)} for the entropy of fusion. The reference value is \qty{1.221}{kJ/(kg.K)}.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S$ | the entropy of a system | @sec:ent-state-function |
| $\delta Q_\mathrm{rev}$ | a small heat on a reversible path | @sec:ent-state-function |
| $Q_i$ | the heat that a system takes from the body number $i$ | @sec:ent-clausius |
| $T_i$ | the temperature of the body number $i$ | @sec:ent-clausius |
| $T_0$ | the temperature of the surroundings, or of one large reservoir | @sec:ent-clausius |
| $T_\mathrm{f}$ | the final temperature of a mixture | @sec:ent-changes |
| $S_\mathrm{made}$ | the entropy made, the sum over all bodies that take part | @sec:ent-increase |
| $W_\mathrm{out}$ | the work that a system gives out | @sec:ent-increase |
| $W_\mathrm{lost}$ | the work lost, $T_0\,S_\mathrm{made}$ | @sec:ent-increase |
| $C_\mathrm{fl}$ | the heat capacity of the flask | @sec:ent-ice-lab |
| $Q_\mathrm{melt}$ | the heat that melted the ice | @sec:ent-ice-lab |
