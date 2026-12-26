---
title: The heat capacity of solids
---

Per kilogram, aluminium takes seven times the heat of lead, yet per mole the two take nearly the same (@sec:cal-heat-capacity). Is that a coincidence, or a rule for all solids? Petit and Dulong asked this in 1819, with the specific heats of thirteen elements. This section reads their table, tests their law and shows where it fails.

## The table of 1819

Petit and Dulong measured the specific heats of solid elements near room temperature by a method of cooling. They gave each one relative to water, so their unit is the specific heat of water. Next to it they put the relative weight of the atom, with the oxygen atom as one. Then they multiplied the two.

::: experiment xp:cal-petit-dulong (The specific heats of thirteen elements)
Petit and Dulong measured the specific heats of thirteen solid elements, from bismuth to sulfur. They multiplied each by the relative weight of the atom of the element. The thirteen products all lie within \qty{2.1}{\%} of their mean, with a spread of \qty{1.3}{\%} [@petit1819, p. 403].
:::

The table below copies their numbers, with a last column added. To turn a product into today's units, multiply by 16, the molar mass of oxygen in \unit{g/mol}. Then multiply by \qty{4.186}{J/(g.K)}, the specific heat of water. The result is the heat capacity of one mole of their atoms, in \unit{J/(mol.K)}.

| Element | $c$ (water = 1) | weight (O = 1) | product | $C_\mathrm{m}$ (J/(mol K)) |
| --- | --- | --- | --- | --- |
| bismuth | 0.0288 | 13.30 | 0.3830 | 25.65 |
| lead | 0.0293 | 12.95 | 0.3794 | 25.41 |
| gold | 0.0298 | 12.43 | 0.3704 | 24.81 |
| platinum | 0.0314 | 11.16 | 0.3740 | 25.05 |
| tin | 0.0514 | 7.35 | 0.3779 | 25.31 |
| silver | 0.0557 | 6.75 | 0.3759 | 25.18 |
| zinc | 0.0927 | 4.03 | 0.3736 | 25.02 |
| tellurium | 0.0912 | 4.03 | 0.3675 | 24.61 |
| copper | 0.0949 | 3.957 | 0.3755 | 25.15 |
| nickel | 0.1035 | 3.69 | 0.3819 | 25.58 |
| iron | 0.1100 | 3.392 | 0.3731 | 24.99 |
| cobalt | 0.1498 | 2.46 | 0.3685 | 24.68 |
| sulfur | 0.1880 | 2.011 | 0.3780 | 25.32 |

The specific heats run from 0.0288 to 0.188, a factor of 6.5. The products stay between 0.3675 and 0.3830. Their mean is 0.3753, which is
$$ 0.3753 \times 16 \times \qty{4.186}{J/(g.K)} = \qty{25.1}{J/(mol.K)} = 1.008 \times 3R . $$
@fig:cal-dulong-petit shows each product in units of $3R = \qty{24.94}{J/(mol.K)}$. They drew a bold conclusion: « Les atomes de tous les corps simples ont exactement la même capacité pour la chaleur » [@petit1819, p. 405]. The atoms of all elements have exactly the same capacity for heat.

::: figure fig:cal-dulong-petit {fig=t1-04-dulong-petit width=0.9}
The table of Petit and Dulong [@petit1819, p. 403], as the heat capacity of a mole of atoms in units of $3R$. The elements are in the order of the table. The bars are \qty{1}{\%}, a little less than the spread. The hollow dot for platinum is the product of the two printed columns, which differs from the printed product.
:::

One row does not multiply out. For platinum, $0.0314 \times 11.16 = 0.3504$, and not the printed 0.3740. One of the three numbers must be a misprint, but the page does not say which. The data set of this book flags the row and keeps the printed values.

## Weights chosen to fit

In 1819 nobody could count the atoms in a compound. Chemists knew that \qty{8}{g} of oxygen joins \qty{1}{g} of hydrogen in water. Whether water holds one or two hydrogen atoms for each oxygen, they had to guess. So an atomic weight was known only up to a simple factor, such as 2 or $\tfrac12$. Petit and Dulong say so on the page of their table.

Where a weight was in doubt, they took the one that fitted their law. Today we can check their choices against the IUPAC weights [@prohaska2022]. Most of them pass. Two do not. Their tellurium weighs $4.03 \times 16 = 64.5$, and today's weighs 127.6, twice as much. Their cobalt weighs $2.46 \times 16 = 39.4$, and today's weighs 58.9, one and a half times as much.

Yet both products fit the law. So their specific heats for these two must be too high, by about the same factors. For cobalt the JANAF tables give $C_\mathrm{m} = \qty{24.80}{J/(mol.K)}$ [@chase1998]. Divided by \qty{58.93}{g/mol}, that is \qty{0.421}{J/(g.K)}, or 0.101 of water. Their 0.1498 is 1.49 times too high. Why it was so high, the table cannot tell.

So two wrong numbers cancel in two rows of the table. The law did not fail there, but these rows give it less support than they seem to. The other eleven rows do not have this problem.

## The law

Later measurements confirmed the law for most solid elements near room temperature. For decades chemists then used it as Petit and Dulong did, to choose between possible atomic weights.

::: law law:cal-dulong-petit (The law of Dulong and Petit) {evidence=xp:cal-petit-dulong}
The law of Dulong and Petit: near room temperature the molar heat capacity of most solid elements is close to
$$ C_\mathrm{m} \approx 3R = \qty{24.9}{J/(mol.K)} . $$ {#eq:cal-dulong-petit}
:::

Modern tables agree. At \qty{298}{K} the JANAF tables give $0.98 \times 3R$ for copper, $0.97 \times 3R$ for aluminium, $1.01 \times 3R$ for iron and $1.08 \times 3R$ for lead [@chase1998]. Each atom of a solid vibrates about its place, in three directions. Classical physics gives each atom the energy $3k_\mathrm{B}T$ on average, and so each mole $3RT$. Q1 explains this, and T2 derives it from the sharing of energy among the motions of the atoms.

::: example ex:cal-copper (Copper and the law)
Copper has $c = \qty{385}{J/(kg.K)}$ and $M = \qty{63.546}{g/mol}$ [@chase1998]. Find its molar heat capacity and compare it with $3R$.

*Solve.* By @eq:cal-molar,
$$ C_\mathrm{m} = Mc = \qty{0.063546}{kg/mol} \times \qty{385}{J/(kg.K)} = \qty{24.5}{J/(mol.K)} . $$
In units of $R$ this is $24.5/8.314 = 2.94$, so $C_\mathrm{m} = 0.98 \times 3R$.

*Check.* Petit and Dulong found 0.3755 for copper, which gives $0.3755 \times 16 \times 4.186 = \qty{25.1}{J/(mol.K)}$. The two values differ by \qty{3}{\%}, about twice the spread of their table.
:::

## Where the law fails

Cool a solid well below room temperature, and its heat capacity falls. @fig:cal-cold-solids shows copper and lead from \qty{100}{K} to \qty{600}{K}. Lead keeps close to $3R$ down to \qty{100}{K}, where it has $0.98 \times 3R$. Copper falls much further. At \qty{200}{K} it has \qty{22.6}{J/(mol.K)}, and at \qty{100}{K} only \qty{16.0}{J/(mol.K)}, $0.64 \times 3R$ [@chase1998].

::: figure fig:cal-cold-solids {fig=t1-04-cold-solids width=0.9}
The molar heat capacity at a fixed pressure of solid copper and solid lead, from the JANAF tables [@chase1998]. The dashed line is $3R$. The error bars of \qty{1}{\%} hide under the dots. Lead stays near $3R$ down to \qty{100}{K}, while copper falls well below it.
:::

Diamond fails even at room temperature. Weber measured it in 1875 and found about \qty{6}{J/(mol.K)} near \qty{300}{K}, a quarter of $3R$ [@weber1875]. Heated to \qty{1258}{K}, his diamond reached \qty{23.0}{J/(mol.K)}, close to $3R$ at last. Boron and silicon also fall short in the same way.

Light atoms held by stiff bonds fail first. Heavy atoms held by soft bonds, as in lead, keep the law to low temperatures. Classical physics cannot explain this. It gives each vibration the same share of energy at any temperature, and so $3R$ always. The answer needs quantum physics, which Einstein first applied to solids in 1907 [@einstein1907]. T2 and Q1 take up the story.

::: check chk:cal-dulong-petit
1. Find the molar heat capacity of aluminium from $c = \qty{897}{J/(kg.K)}$ and $M = \qty{26.98}{g/mol}$, in units of $3R$.
2. Use the law to predict the specific heat capacity of gold, with $M = \qty{196.97}{g/mol}$.
3. Petit and Dulong gave tellurium the specific heat 0.0912. With today's weight of \qty{127.6}{g/mol}, what value does the law predict, in their unit?
4. For platinum, what weight would make the printed specific heat 0.0314 give the printed product 0.3740?
5. At \qty{100}{K}, how much heat warms \qty{1}{mol} of copper by \qty{1}{K}? How much warms \qty{1}{mol} of lead?
:::
