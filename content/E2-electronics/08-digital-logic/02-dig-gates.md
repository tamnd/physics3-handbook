---
title: Gates
---

The inverter of the last section turns a 1 into a 0. That is the first operation of logic, NOT. A counter needs more: it must combine signals, as in "light this LED when this input and that input are both 1". This section builds the circuits that do it, the gates, and shows that one kind of gate can make all the others.

## AND, OR and NOT

::: definition def:dig-gate (Logic gate)
A **logic gate** is a circuit whose output level is a fixed function of the levels at its inputs. It restores the levels, so that the output of one gate can drive the inputs of the next.
:::

Three gates are the words of the language. The inverter, or NOT gate, gives the opposite of its input; the opposite of $A$ is written $\overline{A}$. An AND gate gives 1 only when all its inputs are 1, written $A \cdot B$ or $AB$. An OR gate gives 1 when at least one input is 1, written $A + B$. The signs borrow from arithmetic, and in part they behave like it: $1 \cdot 1 = 1$ and $0 + 0 = 0$. But $1 + 1 = 1$ here, since "at least one" is no larger when both are 1.

A gate with $n$ inputs has $2^n$ cases. For small $n$ we can list them all.

::: definition def:dig-truth-table (Truth table)
A **truth table** lists the output of a logic circuit for every combination of its inputs. A circuit with $n$ inputs has $2^n$ rows.
:::

The table below gives the six common gates of two inputs. The NAND gate is an AND followed by a NOT, and the NOR gate an OR followed by a NOT. The exclusive OR, XOR, gives 1 when its inputs differ, written $A \oplus B$.

| $A$ | $B$ | AND $AB$ | OR $A + B$ | NAND $\overline{AB}$ | NOR $\overline{A + B}$ | XOR $A \oplus B$ |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

::: figure fig:dig-gates {fig=e2-08-gates width=1 interactive=dig-gates}
The symbols of the gates in a circuit diagram, with their inputs $A$ and $B$ on the left and the output $Y$ on the right. The NOT gate is a triangle with a small circle, the bubble, at its tip. AND has a flat back and a round front, and OR a curved back and a pointed front. A bubble on an output turns AND into NAND and OR into NOR. XOR is an OR with a second curve behind its back.
:::

@fig:dig-gates gives the symbols. A bubble anywhere on a symbol means NOT. In the moving figure you can set the inputs and see the outputs.

How many gates of two inputs could there be? Each of the four rows of the table can give 0 or 1, so there are $2^4 = 16$ functions. Six of them are named in the table. The others are trivial, such as an output that is always 1, or they are these six with an input inverted.

## Rules of the algebra

In 1854 George Boole wrote the rules of logic as an algebra of two values. In 1938 Claude Shannon showed that circuits of relays obey the same rules [@shannon1938]. Gates obey them too, so a logic function can be simplified on paper before it is built.

Most rules follow from the truth tables at a glance. For any $A$:
$$ A \cdot 0 = 0, \quad A \cdot 1 = A, \quad A + 0 = A, \quad A + 1 = 1, \quad A + A = A, \quad A \cdot \overline{A} = 0, \quad A + \overline{A} = 1 . $$
AND and OR can be taken in either order, and AND distributes over OR, $A(B + C) = AB + AC$, as in arithmetic. Two rules are new, and they are the most useful of all.

::: derivation der:dig-de-morgan (De Morgan's laws) {lean="none: physics3-lean does not state Boolean algebra yet; it is asked for, with the truth tables of the gates and the completeness of NAND"}
For any two levels $A$ and $B$,
$$ \overline{A \cdot B} = \overline{A} + \overline{B}, \qquad \overline{A + B} = \overline{A} \cdot \overline{B} . $$ {#eq:dig-de-morgan}
Each side depends only on $A$ and $B$, so four rows check every case:

| $A$ | $B$ | $\overline{AB}$ | $\overline{A} + \overline{B}$ | $\overline{A + B}$ | $\overline{A}\,\overline{B}$ |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 | 0 |

The third and fourth columns agree in every row, and so do the fifth and sixth.
:::

The first law says that "not both" means "at least one is not". In a diagram it says that a NAND gate is an OR gate with a bubble on each input. The bubbles can slide through a gate, and they turn AND into OR on the way.

## One gate for all

A NAND gate can make each of the three basic gates (@fig:dig-nand-all). Join its two inputs, and it is an inverter: $\overline{A \cdot A} = \overline{A}$. A NAND followed by such an inverter is an AND. An inverter on each input of a NAND gives $\overline{\overline{A} \cdot \overline{B}} = A + B$ by @eq:dig-de-morgan, an OR.

::: figure fig:dig-nand-all {fig=e2-08-nand-all width=1}
The three basic gates built from NAND gates alone. (a) NOT: a NAND with its inputs joined, one gate. (b) AND: a NAND followed by a NOT, two gates. (c) OR: a NOT on each input of a NAND, three gates, since $\overline{\overline{A}\,\overline{B}} = A + B$.
:::

Any truth table can be written with NOT, AND and OR. Take each row whose output is 1, and write the AND of its inputs, each inverted where it is 0 in that row. Then join these products with OR. This is the sum of products. XOR, for instance, is 1 in the rows 01 and 10, so $A \oplus B = \overline{A}B + A\overline{B}$. Since NAND makes NOT, AND and OR, it makes any function at all. NOR can do the same.

Why does it matter which gate is universal? In CMOS the NAND is the cheap gate. Two n-channel MOSFETs in series pull its output down only when both inputs are high, and two p-channel MOSFETs in parallel pull it up when either input is low. That is four transistors. An AND gate needs two more, for the inverter after the NAND. So designers of CMOS chips build with NAND and NOR gates.

::: example ex:dig-xor-nand (XOR from NAND gates)
*Problem.* Build an XOR gate from NAND gates of two inputs, with as few gates as you can. Check it with a truth table.

*Solution.* The sum of products $\overline{A}B + A\overline{B}$, built as it stands, needs two inverters, two ANDs and an OR. A shorter route starts from $N_1 = \overline{AB}$. The rule $\overline{AB} = \overline{A} + \overline{B}$ gives $A\,N_1 = A\overline{A} + A\overline{B} = A\overline{B}$, and so $N_2 = \overline{A N_1} = \overline{A\overline{B}}$. In the same way $N_3 = \overline{B N_1} = \overline{\overline{A}B}$. A last NAND gives
$$ Y = \overline{N_2 N_3} = \overline{N_2} + \overline{N_3} = A\overline{B} + \overline{A}B = A \oplus B . $$
That is four gates, drawn in @fig:dig-xor-nand. The table checks each node:

| $A$ | $B$ | $N_1$ | $N_2$ | $N_3$ | $Y$ |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 1 | 1 | 0 |
| 0 | 1 | 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 | 1 | 0 |

*Check.* The column $Y$ is that of XOR. Three gates are not enough. Each input of the output gate must depend on both $A$ and $B$, and with one gate left the few cases that remain all fail. So the answer to the prediction of @fig:dig-predict is 4.
:::

::: figure fig:dig-xor-nand {fig=e2-08-xor-nand width=0.8}
XOR from four NAND gates. The first gate gives $N_1 = \overline{AB}$. The second takes $A$ and $N_1$ and gives $\overline{A\overline{B}}$; the third takes $B$ and $N_1$ and gives $\overline{\overline{A}B}$. The last gate joins them into $Y = A \oplus B$.
:::

A sum of products is often longer than it needs to be. Take a vote of three: the output is 1 when at least two of $A$, $B$ and $C$ are 1. The rows 011, 101, 110 and 111 give
$$ Y = \overline{A}BC + A\overline{B}C + AB\overline{C} + ABC . $$
Since $ABC + ABC = ABC$, the last product can be written three times, once beside each of the others. Then $\overline{A}BC + ABC = BC(\overline{A} + A) = BC$, and the same for the other pairs:
$$ Y = AB + BC + CA . $$
Four products of three inputs became three products of two. Three NAND gates make the products, and a NAND of three inputs joins them, since a NAND of NANDs is an OR of ANDs. How would you check this result without the algebra?

## Adding with gates

Gates can do arithmetic. Add two binary digits $A$ and $B$. The sum digit $S$ is 1 when one of them is 1, and the carry $C$ to the next column is 1 when both are. So $S = A \oplus B$ and $C = AB$. This pair of gates is a half adder (@fig:dig-adder). Two half adders and an OR gate add three digits, two inputs and a carry from the column before. A chain of such full adders adds numbers of any length.

::: figure fig:dig-adder {fig=e2-08-adder width=1}
(a) A half adder: an XOR gives the sum $S = A \oplus B$, and an AND gives the carry $C = AB$. (b) The 74HC00 seen from above, with its notch on the left: four NAND gates of two inputs in a case of 14 pins, the ground on pin 7 and the supply on pin 14 [@ti2021sn74hc00].
:::

The gates come four to a chip. The 74HC00 holds four NAND gates of two inputs (@fig:dig-adder b), with the same levels as the 74HC04 [@ti2021sn74hc00]. One chip is enough for the XOR of @ex:dig-xor-nand. Its inputs draw almost no current, so an input left open floats. Join every unused input to the supply or the ground.

::: check chk:dig-gates
1. Write the truth table of $Y = \overline{A} + B$. Which row gives 0?
2. Use @eq:dig-de-morgan to write $\overline{\overline{A} + B}$ without a bar over a sum.
3. How many NAND gates of two inputs does an OR gate of two inputs need? How many does an AND gate need?
:::
