---
title: The force between currents
---

Oersted showed that a current pushes on a magnet. A week after Ampère heard of it, in September 1820, he showed the Academy in Paris something new: two wires with currents push on each other, with no magnet near them [@ampere1826]. With the Biot-Savart law and the force on a current of Chapter 7 we can now compute that force. It gives the answer to the first question of @fig:bsv-predict, and it was the definition of the [ampere]{.idx key="ampere!definition of"} for 71 years.

## Two parallel wires

::: derivation der:bsv-parallel-force (The force between two parallel wires)
Two long straight wires are parallel at the distance $d$ and carry the currents $I_1$ and $I_2$. By @eq:bsv-wire, wire 1 makes at wire 2 the field
$$ B_1 = \frac{\mu_0 I_1}{2\pi d} , $$
at right angles to wire 2. A piece of wire 2 of length $L$ feels the force $\mathbf{F} = I_2 \mathbf{L} \times \mathbf{B}_1$ (Chapter 7), of size $I_2 L B_1$, because $\mathbf{L}$ and $\mathbf{B}_1$ are at right angles. So the force on each metre of wire 2 is
$$ \frac{F}{L} = \frac{\mu_0 I_1 I_2}{2\pi d} . $$ {#eq:bsv-parallel-force}
The same steps with the field of wire 2 at wire 1 give the same size, and the opposite direction, as Newton's third law asks.
:::

The direction comes from the two right-hand rules. @fig:bsv-parallel-forces (a) shows two currents out of the page. The field of the left wire points down at the right wire, and $\mathbf{L} \times \mathbf{B}$ for a current out of the page with $\mathbf{B}$ down points to the left, toward the left wire. So the wires pull on each other. With one current reversed, (b), the force reverses, and the wires push each other apart.

::: figure fig:bsv-parallel-forces {fig=e1-08-parallel-forces width=1}
Two long parallel wires seen end on, with the field lines of their sum. (a) Currents in the same direction, both out of the page: the field lines go round both wires, and the wires pull on each other. (b) Currents in opposite directions: the lines crowd between the wires, and the wires push each other apart. In each part the field $\mathbf{B}_1$ of wire 1 at wire 2 and the force $\mathbf{F}_{12}$ on wire 2 are drawn.
:::

Currents in the same direction attract, and currents in opposite directions repel. This is the reverse of the rule for charges, where like signs repel. If you predicted that the wires of @fig:bsv-predict (a) push each other apart, you used the rule for charges. A picture of the lines helps to remember the right answer. Between two currents in the same direction the fields of the wires point in opposite directions and partly cancel, so the total field is weak between the wires and strong outside them. The wires move toward the weak field. Between opposite currents the fields add, and the wires move apart, away from the strong field.

::: example ex:bsv-power-line (Wires of a power line)
Two long parallel bars in a [substation]{.idx} are \qty{0.50}{m} apart and carry \qty{500}{A} each, in opposite directions, to a load and back. Find the force on each metre of bar. In a [short circuit]{.idx sub="force in"} the current rises to \qty{20}{kA} for a fraction of a second. What is the force then?

*Solution.* By @eq:bsv-parallel-force,
$$ \frac{F}{L} = \frac{\mu_0 I_1 I_2}{2\pi d} = \frac{\const{mu_0} \times \qty{500}{A} \times \qty{500}{A}}{2\pi \times \qty{0.50}{m}} = \qty{0.10}{N/m} . $$
The currents are opposite, so the bars push each other apart. In the short circuit both currents grow by the factor 40, and the force by $40^2 = 1600$:
$$ \frac{F}{L} = 1600 \times \qty{0.10}{N/m} = \qty{160}{N/m} . $$

*Check.* $\qty{0.10}{N}$ is the weight of $\qty{10}{g}$, which a bar holds with no effort. But $\qty{160}{N}$ on each metre is the weight of a child on each metre of bar, and it comes as a sudden blow. The supports of the bars in a substation are designed for the force of the largest short circuit, which grows as the square of the current.
:::

## The ampere and the magnetic constant

@eq:bsv-parallel-force links a force, a current and a distance. From 1948 to 2019 the SI used it to define the unit of current.

::: definition def:bsv-old-ampere (The ampere, 1948 to 2019)
The ampere is the constant current which, in two straight parallel conductors of infinite length and negligible cross-section, placed \qty{1}{m} apart in vacuum, gives between them a force of $2 \times 10^{-7}$ newton on each metre of length.
:::

Put $I_1 = I_2 = \qty{1}{A}$ and $d = \qty{1}{m}$ into @eq:bsv-parallel-force: $F/L = \mu_0/(2\pi) \times 1\ \mathrm{A^2/m}$. For this to be $2 \times 10^{-7}\ \mathrm{N/m}$, $\mu_0$ must be exactly $4\pi \times 10^{-7}\ \mathrm{N/A^2}$. So in the old SI the value of $\mu_0$ was not measured. It was fixed by the definition, and the measurement went into the ampere. No laboratory can build infinite wires, so the definition was realized with coils, whose force can be computed from the Biot-Savart law.

::: experiment xp:bsv-current-balance (The current balance)
A [current balance]{.idx}, @fig:bsv-current-balance, hangs a coil from one arm of a balance, between two fixed coils on the same axis. The same current flows through all three coils, in series. The fixed coils are wound so that one pulls the hanging coil down and the other pushes it down, and a mass on the other arm balances the force. The force is $I^2$ times a factor that depends only on the shape of the coils, which the Biot-Savart law gives from their measured radii and positions. So the balance measures $I$ in amperes from a mass, a length and $\mu_0$. The best current balances of the twentieth century reached a few parts in a million [@driscoll1958]. The force between the coils agreed with the Biot-Savart computation for every shape of coil that was tried, which is a test of @eq:bsv-law for closed circuits.
:::

::: figure fig:bsv-current-balance {fig=e1-08-current-balance width=0.9}
A current balance seen from the side. A coil hangs from the arm of a balance between two fixed coils, and the same current $I$ flows through all three. The magnetic force $F \propto I^2$ on the hanging coil is balanced by the weight $mg$ of a mass on the other arm.
:::

Since 20 May 2019 the SI defines the ampere through the elementary charge: $e = \qty{1.602176634e-19}{C}$ exactly, and one ampere is the flow of $1/e$ elementary charges each second [@bipm2019]. Now $\mu_0$ is a measured number. Its best value comes from the [fine-structure constant]{.idx} $\alpha$, through $\mu_0 = 2\alpha h/(e^2 c)$, and is [@mohr2025]
$$ \frac{\mu_0}{4\pi \times 10^{-7}\ \mathrm{N/A^2}} = 1.00000000055 \pm 0.00000000015 . $$
The old value is off by about five parts in $10^{10}$, far below the uncertainty of any measurement of a magnetic field in this book. The lab of @sec:bsv-coil-lab measures $\mu_0$ with two coils and a [kitchen scale]{.idx}, to a few percent.

The constant $\varepsilon_0$ of Coulomb's law and the constant $\mu_0$ of this chapter seem to belong to two separate subjects. Their product is
$$ \frac{1}{\sqrt{\mu_0 \varepsilon_0}} = \frac{1}{\sqrt{\const{mu_0} \times \const{epsilon_0}}} = \qty{2.998e8}{m/s} , $$
the speed of light. Chapter 12 shows that this is no accident.

::: check chk:bsv-parallel-wires
1. Two parallel wires carry \qty{10}{A} each in the same direction, \qty{1.0}{cm} apart. Find the force on each metre, and say if the wires attract or repel.
2. One of the currents of question 1 is doubled. Does the force on the other wire change? On the first wire?
3. A long wire carries the current $I$ and a square loop of side $a$ lies next to it, with its near side at the distance $a$ and parallel to the wire. The loop carries the current $I$, in the same direction as the wire on its near side. Does the loop move toward the wire or away from it?
4. Is $\mu_0$ exactly $4\pi \times 10^{-7}\ \mathrm{N/A^2}$ today? Which constant of electricity has an exact value in the SI since 2019?
:::
