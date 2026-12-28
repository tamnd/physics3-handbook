---
title: Finding the centre of mass
---

Try to balance a hammer on one finger. Under the middle of the handle, the hammer tips toward its heavy head. It balances only when your finger sits close to the head, where most of the mass is. This section turns that idea into a number.

## Two masses on a rod

Fix two small masses on a light rod, @fig:cmo-two-masses. Light means that the mass of the rod is small next to the two masses, so we leave it out. Choose an origin O and a positive direction along the rod. Mass $m_1$ sits at position $x_1$, and mass $m_2$ at $x_2$. Weight each position by the mass that sits there: the mean position is then a weighted mean (math3:S13, Chapter 3). This mean position is the **centre of mass** [@ling2016, Section 9.6]. For any number of masses on a line,
$$ x_\text{cm} = \frac{m_1 x_1 + m_2 x_2 + \dots}{m_1 + m_2 + \dots} . $$ {#eq:cmo-line}
The sum under the line is the total mass $M$.

::: figure fig:cmo-two-masses {fig=s15-08-two-masses width=0.8 interactive=cmo-two-masses}
A mass of 1.0 kg at 0.20 m and a mass of 3.0 kg at 1.00 m on a light rod. Their centre of mass is at 0.80 m.
:::

In @fig:cmo-two-masses, $m_1 = \qty{1.0}{kg}$ sits at $x_1 = \qty{0.20}{m}$, and $m_2 = \qty{3.0}{kg}$ at $x_2 = \qty{1.00}{m}$. Then
$$ x_\text{cm} = \frac{\qty{1.0}{kg} \times \qty{0.20}{m} + \qty{3.0}{kg} \times \qty{1.00}{m}}{\qty{4.0}{kg}} = \qty{0.80}{m} . $$
The centre lies \qty{0.60}{m} from the small mass and \qty{0.20}{m} from the large mass. The distances are in the inverse ratio of the masses: three times the mass, a third of the distance. In the moving version of the figure, you can slide and change the masses and watch the centre move.

A light rod balances on a finger under its centre of mass, so the balance point is a way to find it. Chapter 9 explains why, with the turning effect of a force.

::: example ex:cmo-seesaw (A seesaw)
Children of \qty{30}{kg} and \qty{40}{kg} sit \qty{3.5}{m} apart on a light board, @fig:cmo-seesaw. Where must the pivot be, so that the seesaw balances? Put the origin at the lighter child, with the positive direction toward the heavier child.

Inputs: $m_1 = \qty{30}{kg}$ at $x_1 = 0$; $m_2 = \qty{40}{kg}$ at $x_2 = \qty{3.5}{m}$.

Estimate: the masses are nearly equal, so the point is a little past the middle, toward the heavier child.

*The balance point.* The pivot must be under the centre of mass. By @eq:cmo-line,
$$ x_\text{cm} = \frac{\qty{30}{kg} \times 0 + \qty{40}{kg} \times \qty{3.5}{m}}{\qty{70}{kg}} = \frac{\qty{140}{kg m}}{\qty{70}{kg}} = \qty{2.0}{m} . $$
The pivot is \qty{2.0}{m} from the lighter child and \qty{1.5}{m} from the heavier child.

Units: $\mathrm{kg\,m} \div \mathrm{kg} = \mathrm{m}$.

Check: $\qty{30}{kg} \times \qty{2.0}{m} = \qty{60}{kg m}$ and $\qty{40}{kg} \times \qty{1.5}{m} = \qty{60}{kg m}$, as the inverse ratio says. Equal masses would put the pivot in the middle, at \qty{1.75}{m}. A board of \qty{10}{kg} counts as its mass at its middle, and moves the pivot \qty{3}{cm} toward the middle.
:::

::: figure fig:cmo-seesaw {fig=s15-08-seesaw width=0.9}
Children of 30 kg and 40 kg on a light board, 3.5 m apart. The pivot is under their centre of mass.
:::

The rule also works for bodies that do not touch. The Earth and the Moon pull on each other, and both circle their centre of mass once a month.

::: example ex:cmo-earth-moon (The Earth and the Moon)
Find the centre of mass of the Earth and the Moon, @fig:cmo-earth-moon. Put the origin at the centre of the Earth, with the positive direction toward the Moon.

Inputs [@williams2024]: the Earth, $m_1 = \qty{5.97e24}{kg}$ at $x_1 = 0$; the Moon, $m_2 = \qty{7.35e22}{kg}$ at a mean distance $x_2 = d = \qty{3.844e8}{m}$.

Estimate: the Moon has about one eightieth of the mass of the Earth, so the centre lies about $d/80 = \qty{4.8e6}{m}$ from the Earth.

*The centre of mass.* By @eq:cmo-line,
$$ x_\text{cm} = \frac{m_2 d}{m_1 + m_2} = \frac{\qty{7.35e22}{kg} \times \qty{3.844e8}{m}}{\qty{6.04e24}{kg}} = \qty{4.675e6}{m} , $$
about \qty{4700}{km}. The radius of the Earth is \const{R_E_mean}, so the centre of mass lies inside the Earth, about \qty{1700}{km} under its surface.

Units: $\mathrm{kg} \times \mathrm{m} \div \mathrm{kg} = \mathrm{m}$.

Check: the Earth has 81 times the mass of the Moon. So the Moon is 81 times as far from the centre of mass as the centre of the Earth is. With no Moon, the centre of mass is the centre of the Earth.
:::

::: figure fig:cmo-earth-moon {fig=s15-08-earth-moon width=0.9}
The Earth and the Moon, not to scale, with the origin at the centre of the Earth. Their centre of mass lies inside the Earth.
:::

## Shapes and symmetry

A solid body holds a huge number of small pieces of mass, but symmetry often gives the answer. Take a uniform body, of the same material all through, with a centre of symmetry. Put the origin at that centre. Each piece at $x$ has a partner of the same mass at $-x$, so the top of @eq:cmo-line adds up to zero. So a uniform rod, rectangle or disc has its centre of mass at its middle.

Where is the centre of mass of a uniform ring? By symmetry, it is at the middle of the hole, where there is no mass at all [@ling2016, Section 9.6]. A bent wire hanger, a boomerang and an L shape also have their centres outside the material. The centre of mass need not lie in the body.

A flat shape has a centre of mass with two coordinates. Choose an x axis and a y axis, and use a weighted mean for each. @eq:cmo-line gives $x_\text{cm}$, and
$$ y_\text{cm} = \frac{m_1 y_1 + m_2 y_2 + \dots}{m_1 + m_2 + \dots} . $$ {#eq:cmo-plane}
Cut a shape made of rectangles into its rectangles. By symmetry, each rectangle counts as its mass at its centre.

::: example ex:cmo-l-shape (A card L)
A uniform card has the shape of an L, with arms \qty{20}{cm} long and \qty{4}{cm} wide, @fig:cmo-l-shape (a). Find its centre of mass. Put the origin at the outer corner, the x axis along the foot and the y axis up the upright.

Inputs: rectangle A is the upright, with an area of \qty{80}{cm^2} and its centre at (2, 10) cm. Rectangle B is the rest of the foot, with an area of \qty{64}{cm^2} and its centre at (12, 2) cm.

Estimate: the L is the same on both sides of the line $y = x$, so its centre lies on this line. It lies nearer A, which has more card.

*The centre of mass.* The card is uniform, so each mass is the area times one fixed factor, and the factor cancels. So the areas can stand in for the masses:
$$ x_\text{cm} = \frac{\qty{80}{cm^2} \times \qty{2}{cm} + \qty{64}{cm^2} \times \qty{12}{cm}}{\qty{144}{cm^2}} = \qty{6.44}{cm} . $$
@eq:cmo-plane with the y coordinates 10 cm and 2 cm gives the same, so the centre of mass is at (6.4, 6.4) cm. The arms are only \qty{4}{cm} wide, so this point lies outside the card.

Units: $\mathrm{cm^2} \times \mathrm{cm} \div \mathrm{cm^2} = \mathrm{cm}$.

Check: cut the L the other way. A whole foot of \qty{80}{cm^2} at (10, 2) cm and an upright of \qty{64}{cm^2} at (2, 12) cm give the same result. With no rectangle B, the centre would be the centre of A.
:::

You can test this with a card and a plumb line, a thread with a small weight. Hang the card from a pin through one corner, so that it turns freely. It comes to rest with its centre of mass straight under the pin, @fig:cmo-l-shape (b). Draw a line along the thread, then hang the card from a second corner and draw again. The centre of mass is where the two lines cross. For the L, tape a strip of paper across the gap first.

::: figure fig:cmo-l-shape {fig=s15-08-l-shape width=0.9}
(a) A card L cut into rectangles A and B, with their centres and the centre of mass of the L, outside the card. (b) The card hangs from a pin, and the plumb line passes through the centre of mass.
:::

::: check chk:cmo-finding
1. A light rod holds a ball of \qty{2.0}{kg} at $x = 0$ and a ball of \qty{0.50}{kg} at $x = \qty{1.0}{m}$. Find $x_\text{cm}$.
2. Masses of \qty{1.0}{kg} sit at (0, 0) m and at (0.40, 0) m, and a mass of \qty{2.0}{kg} sits at (0.20, 0.30) m. Find their centre of mass.
3. A friend says that the centre of mass of a body is always inside the body. Give two bodies that show that this is false.
4. The centre of mass of bodies A and B lies \qty{0.30}{m} from A and \qty{0.90}{m} from B. Which body has more mass, and how many times more?
5. A uniform metre stick of \qty{0.10}{kg} has a mass of \qty{0.20}{kg} on its \qty{1.00}{m} end. Find the centre of mass, measured from the other end.
:::
