---
title: Weight
---

Hold a stone in your open hand, and you feel it press down on your palm. Open your hand, and the stone falls and speeds up. Both times the Earth pulls the stone down. How large is this pull, and how does it depend on the stone? This section answers with free fall and the second law.

## The pull of the Earth

The pull of the Earth on a body is its **weight**. It is a force with the symbol $F_g$, in newtons, and it points down, toward the centre of the Earth.

Drop the stone, and nothing else pushes or pulls it: without air, the weight is the only force, so it is the net force. Chapter 4 showed that every body in free fall has the same acceleration, $g$, down (@sec:ffa-g). The second law, @eq:snd-second-law, then gives the size of the weight:
$$ F_g = m g . $$ {#eq:wgt-weight}
A body with twice the mass has twice the weight. This is why all bodies fall with the same acceleration: twice the pull acts on twice the inertia.

The weight does not depend on the motion of the body. The Earth pulls the stone with the same force when it falls, when it rests on your hand, and when you throw it up, @fig:wgt-fall-rest. On your hand the stone is at rest, so the net force on it is zero (@law:inr-first-law). Your hand must push up on it with a force equal to its weight, and this push is what you feel on your palm.

::: figure fig:wgt-fall-rest {fig=s14-09-fall-rest width=0.9}
One stone, twice. (a) It falls without air: the weight is the only force on it, and its acceleration is $g$, down. (b) It rests on a hand: the weight is the same, and the push of the hand balances it. Look at the length of the weight in the two panels.
:::

## The gravitational field strength

The value of $g$ also has a second meaning, which you get by dividing @eq:wgt-weight by the mass: $g = F_g / m$. So $g$ is the weight of each kilogram of the body, and near the surface of the Earth each kilogram weighs \qty{9.81}{N}. A body of \qty{2}{kg} weighs \qty{19.6}{N}, and a body of \qty{3}{kg} weighs \qty{29.4}{N}, @fig:wgt-field. The weight for each kilogram is the **gravitational field strength**.

As a field strength, $g$ has the unit N/kg, and as an acceleration, it has the unit m/s². The two units are the same, because $\mathrm{1\,N = 1\,kg\,m/s^2}$, so $\mathrm{1\,N/kg = 1\,m/s^2}$. Use N/kg when you think of the pull on each kilogram, and m/s² when you think of a fall.

::: figure fig:wgt-field {fig=s14-09-field width=1}
(a) Small bodies at four places on the Earth (not to scale), each with its weight pointing toward the centre of the Earth. (b) Three bodies of \qty{1}{kg}, \qty{2}{kg} and \qty{3}{kg} near the ground. Look at the weight of each kilogram: it is the same for all three.
:::

The pull of the Earth acts across empty space, at any distance, but it gets weaker far from the Earth. At the height of the International Space Station it is still almost nine tenths of its value on the ground, and @sec:wgt-lifts uses this value.

## Weight on the Moon and on Mars

The Moon and the planets pull too, and each has its own gravitational field strength at its surface. On the Moon it is \qty{1.62}{N/kg} [@williams2024], and on Mars it is \qty{3.7}{N/kg} [@williams2026]. A body has the same mass everywhere, but a different weight.

::: example ex:wgt-student (A student on the Earth, the Moon and Mars)
A student has a mass of \qty{50}{kg}. Find her weight on the Earth and on the Moon, and compare them.

Inputs: $m = \qty{50}{kg}$; on the Earth $g = \const{g}$; on the Moon $g_\mathrm{M} = \qty{1.62}{m/s^2}$.

Estimate: on the Earth about $\qty{50}{kg} \times \qty{10}{N/kg} = \qty{500}{N}$, and on the Moon about one sixth of this, between \qty{80}{N} and \qty{90}{N}.

On the Earth, by @eq:wgt-weight:
$$ F_g = m g = \qty{490.5}{N} , $$
about \qty{491}{N}. On the Moon:
$$ F_{g,\mathrm{M}} = m g_\mathrm{M} = \qty{81.0}{N} . $$

The ratio is $81.0 / 490.5 = 0.165$, about one sixth. On Mars she weighs $\qty{50}{kg} \times \qty{3.7}{N/kg} = \qty{185}{N}$, @fig:wgt-weight-bars, while her mass is \qty{50}{kg} in all three places.

Units: $\mathrm{kg \times m/s^2 = N}$, the unit of a force.

Check: both results lie close to the estimates.
:::

::: figure fig:wgt-weight-bars {fig=s14-09-weight-bars width=0.9}
The weight of one student of \qty{50}{kg} on the Earth, on Mars and on the Moon, from @ex:wgt-student. Her mass is the same in all three places. Look at how the weight follows the field strength.
:::

On the Moon this student could lift a friend of her own mass as easily as a baby of about \qty{8}{kg} on the Earth. But a push to start her friend moving sideways would feel the same as on the Earth. The weight has changed, and the mass has not (@mis:snd-mass-weight).

## The value of g over the Earth

Chapter 4 said that $g$ is \qty{9.780}{m/s^2} at the equator and \qty{9.832}{m/s^2} at the poles (@sec:ffa-g). Why does it change? There are two reasons.

- The Earth spins. At the equator the ground carries you round a circle once a day, at about \qty{465}{m/s}. A body that moves on a circle needs a net force toward the centre of the circle. Part of the pull of the Earth goes into this, so less is left to press you on the ground. At the poles you only turn on the spot. The spin explains about \qty{0.034}{m/s^2} of the difference.
- The Earth is not a perfect ball, since the spin has made it flatter at the poles. A pole is about \qty{21}{km} closer to the centre than the equator, and the pull is a little stronger there.

Scientists who measure the Earth describe its shape and its pull with a smooth model, the World Geodetic System 1984 (WGS 84). It is the model behind GPS, and its formula gives $g$ on the surface of the model at each latitude [@nima2000]. This formula includes both reasons, and @fig:wgt-g-latitude shows its values. Circular motion is a topic of M1 Mechanics, Chapter 2.

::: figure fig:wgt-g-latitude {fig=s14-09-g-latitude width=1}
The acceleration of free fall at sea level against the latitude, from the WGS 84 model of the Earth. The dots mark four places that the text names. Look at how slowly $g$ changes near the equator and near the pole.
:::

The model leaves out the height of a place and the rocks under it. Each metre of height lowers $g$ by about \qty{3e-6}{m/s^2}, and heavy or light rocks in the ground change it by about \qty{0.001}{m/s^2} in most places. So the values of the model are good to about three decimals.

::: example ex:wgt-hanoi-pole (From Hanoi to the North Pole)
The student of @ex:wgt-student travels from Hanoi to the North Pole. How much does her weight change? WGS 84 gives $g$ at sea level in Hanoi, at latitude 21.03° N, and at the North Pole.

Inputs: $m = \qty{50}{kg}$; $g_\mathrm{H} = \qty{9.7870}{m/s^2}$ in Hanoi; $g_\mathrm{P} = \qty{9.8322}{m/s^2}$ at the pole.

Estimate: $g$ grows by about \qty{0.05}{m/s^2}, so the weight grows by about $\qty{50}{kg} \times \qty{0.05}{m/s^2} = \qty{2.5}{N}$.

In Hanoi her weight is
$$ F_{g,\mathrm{H}} = m g_\mathrm{H} = \qty{489.35}{N} . $$
At the pole it is
$$ F_{g,\mathrm{P}} = m g_\mathrm{P} = \qty{491.61}{N} . $$
The difference is $\qty{491.61}{N} - \qty{489.35}{N} = \qty{2.26}{N}$, or 0.46 percent of her weight in Hanoi.

Units: $\mathrm{kg \times m/s^2 = N}$.

Check: \qty{2.26}{N} is close to the estimate, and it is about the weight of a cup of water, \qty{0.23}{kg}. A spring scale that shows kilograms would show about \qty{0.2}{kg} more at the pole, although her mass has not changed (@sec:wgt-scales).
:::

In Ho Chi Minh City, at latitude 10.82° N, WGS 84 gives \qty{9.7821}{m/s^2}, a little less than in Hanoi. For most problems in this book these changes do not matter, and $g = \const{g}$.

::: check chk:wgt-weight
1. What is the weight of a body? Give its symbol and its unit.
2. A bag has a mass of \qty{4.0}{kg}. Find its weight on the Earth.
3. A dog weighs \qty{147}{N} on the Earth. Find its mass.
4. An astronaut has a mass of \qty{80}{kg}. Find her weight on the Moon. Does her mass change on the Moon?
5. Give two reasons why $g$ is larger at the poles than at the equator.
:::
