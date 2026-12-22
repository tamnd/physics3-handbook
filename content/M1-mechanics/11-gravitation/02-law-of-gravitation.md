---
title: The law of gravitation
---

An apple falls because the Earth pulls it. By Newton's third law the apple then pulls the Earth with a force of the same size. It is easy to pass over this remark, but it holds half of the law of gravitation. The other half is the result of @sec:moon-test: the acceleration toward the Earth falls as $1/r^2$. We now put the two halves together, first for two bodies and then for many.

## From the acceleration to the force

Three facts fix the form of the force.

1. Near the ground all bodies fall with the same acceleration $g$ when the air does not matter. A body of mass $m$ then feels the force $mg$. So the pull of the Earth on a body is proportional to the mass of the body.
2. The Moon test shows that the acceleration toward the Earth is $C/r^2$, with a constant $C$ that is the same for every body. So the pull of the Earth on a body of mass $m$ at the distance $r$ from the centre of the Earth is $mC/r^2$, proportional to $m/r^2$.
3. By the third law, the body pulls the Earth with a force of the same size. Newton saw no reason why the Earth should play a special part. If the pull of the Earth is proportional to the mass of the body, the pull of the body must be proportional to the mass of the Earth.

So the size of the force between two bodies is proportional to the product of their masses and to the inverse square of their distance. Then Newton took the largest step. He said that this holds for every pair of bodies in the universe, not only for the Earth and the bodies near it.

::: law law:gravitation (Newton's law of gravitation) {evidence=xp:moon-test lean="none: an empirical law; the evidence is the Moon test, the orbits of Chapter 12 and the Cavendish experiment"}
Two point masses $m_1$ and $m_2$ at the distance $r$ attract each other. Let $\hat{\mathbf{r}}$ be the unit vector from body 1 to body 2. The force of body 1 on body 2 is
$$ \mathbf{F}_\text{1 on 2} = -\frac{G m_1 m_2}{r^2}\,\hat{\mathbf{r}} , $$ {#eq:gravitation}
and the force of body 2 on body 1 is $\mathbf{F}_\text{2 on 1} = -\mathbf{F}_\text{1 on 2}$. The constant $G$ is the same for all pairs of bodies.
:::

This statement is the **law of universal gravitation**. Look at the minus sign: the force on body 2 points back toward body 1, because gravity always attracts. The two forces of @fig:force-pair-gravity are an interaction pair of the third law: equal in size, opposite in direction, on the line that joins the bodies, and on different bodies.

::: figure fig:force-pair-gravity {fig=m1-11-force-pair-gravity width=0.8}
The law of gravitation for two point masses. The unit vector $\hat{\mathbf{r}}$ points from body 1 to body 2. The force of 1 on 2 points against $\hat{\mathbf{r}}$, toward body 1, and the force of 2 on 1 is equal and opposite.
:::

The constant $G$ is the **gravitational constant**. Its value today is
$$ G = \const{G} , $$
from the CODATA adjustment of 2022 [@mohr2025]. @sec:cavendish tells how it is measured, and why it is the least well known of the fundamental constants. Check the unit: $Gm_1m_2/r^2$ has the unit $\mathrm{m^3\,kg^{-1}\,s^{-2}} \times \mathrm{kg^2}/\mathrm{m^2} = \mathrm{kg\,m/s^2}$, a newton.

As it stands, the law is for point masses. A real body has a size, and each small part of it pulls each part of the other body. @sec:shell-theorem shows that a ball whose density depends only on the distance from its centre pulls a body outside as if all its mass were at the centre. So for the Earth, the Moon and the Sun, $r$ is the distance between the centres.

::: example ex:two-balls (The pull between two small balls)
Two steel balls of $m_1 = \qty{1.00}{kg}$ and $m_2 = \qty{1.00}{kg}$ lie with their centres $r = \qty{0.100}{m}$ apart. Find the force between them, and compare it with the weight of one ball.

*Solution.* With $G = \const[3]{G}$, @eq:gravitation gives
$$ F = \frac{G m_1 m_2}{r^2} = \qty{6.67e-9}{N} . $$
The weight of one ball is about \qty{9.8}{N}, more than a thousand million times larger.

*Check.* The force is the weight of a grain of dust of about $\qty{6.8e-10}{kg}$, less than a microgram. You cannot feel it. Cavendish measured forces only about 20 times larger, with the balance of @sec:cavendish.
:::

Gravity is the weakest force that you know, and yet it rules the motion of planets and stars. There are two reasons. Every mass attracts every other mass, so the pulls of all the parts of a large body add up. And large bodies carry almost no net electric charge, so the much stronger electric forces between their parts cancel.

## Many bodies: the sum of the forces

The Moon feels the pull of the Earth and also the pull of the Sun. When several bodies pull one body, each pull follows @eq:gravitation as if the others were not there. The net force is the vector sum of the pulls. This is the [principle of superposition]{.idx}. It is a fact of the data, not of logic: the pull of the Sun on the Moon does not change when the Earth is near. @fig:superposition-three-masses shows the sum for three point masses.

::: figure fig:superposition-three-masses {fig=m1-11-superposition-three-masses width=0.85}
Three point masses $m$, $2m$ and $3m$ pull a test mass at P. Each arrow is the pull of one mass, $Gm_im_P/d_i^2$ toward it. On the right the three arrows are put tip to tail, and the net force goes from the start of the first arrow to the tip of the last.
:::

For a body of mass $m$ at the position $\mathbf{r}$ and point masses $m_i$ at the positions $\mathbf{r}_i$, the net force is
$$ \mathbf{F} = -\sum_i \frac{G m_i m\,(\mathbf{r} - \mathbf{r}_i)}{|\mathbf{r} - \mathbf{r}_i|^3} . $$ {#eq:gravitation-sum}
Each term is @eq:gravitation with $\hat{\mathbf{r}} = (\mathbf{r} - \mathbf{r}_i)/|\mathbf{r} - \mathbf{r}_i|$. For a body with a continuous mass, the sum becomes an integral over its small parts $\mathrm{d}m$. @sec:shell-theorem does that integral for a spherical shell.

## The gravitational field

Every term of @eq:gravitation-sum is proportional to the mass $m$ of the body that feels the force. So the force divided by $m$ depends only on the position of the body and on the other masses. It is a property of the place.

::: definition def:gravitational-field (Gravitational field)
The **gravitational field** at a point is the force of gravity on a small test body at that point, divided by the mass of the test body:
$$ \mathbf{g}(\mathbf{r}) = \frac{\mathbf{F}}{m} . $$ {#eq:gravitational-field}
Its unit is $\mathrm{N/kg}$, which is the same as $\mathrm{m/s^2}$.
:::

Why a small test body? A large one would move the other masses. The field of one point mass $M$ at the origin is
$$ \mathbf{g}(\mathbf{r}) = -\frac{GM}{r^2}\,\hat{\mathbf{r}} , $$ {#eq:field-point-mass}
where $\hat{\mathbf{r}}$ points from the origin to the point. The field points toward the mass and falls as $1/r^2$. @fig:field-arrows-earth shows it around the Earth. Near the ground, over a few kilometres, the field is almost the same at every point. That is the uniform field $g$ of Chapters 1 to 10.

::: figure fig:field-arrows-earth {fig=m1-11-field-arrows-earth width=0.9}
The gravitational field of the Earth. (a) At each point of a grid the arrow points to the centre of the Earth, and its length falls as $1/r^2$. (b) In a box \qty{10}{km} wide at the ground the arrows are almost parallel and of one length: the field is close to uniform. At the sides of the box they lean in by only about $0.05^\circ$.
:::

In free fall a body has the acceleration $\mathbf{g}$, whatever its mass. If the Earth is a ball, the size of the field at its surface is $GM_\oplus/R_\oplus^2$. So the measured $g$ and the radius of the Earth give the product $GM_\oplus$, after small corrections for the rotation and the shape of the Earth (@sec:g-on-the-earth). To get the mass $M_\oplus$ by itself you need $G$, and that is the experiment of Cavendish in @sec:cavendish.

The field of many masses is the sum of their fields. Near the Earth and the Moon the two fields point in opposite directions on the line between the bodies, and at one point they cancel. @fig:field-lines-two-bodies shows the field of the pair.

::: figure fig:field-lines-two-bodies {fig=m1-11-field-lines-two-bodies width=1 interactive=field-lines-two-bodies}
The field of the Earth and the Moon. (a) The direction of the field in the plane of the two bodies; the bodies are drawn larger than to scale. Most arrows point to the Earth. Near the Moon they turn toward it. (b) The part $g_x$ of the field on the line from the Earth to the Moon, in units of $\mathrm{mm/s^2}$, with $x$ in units of the distance $d$. It is zero at $x = 0.900\,d$.
:::

::: example ex:zero-field (Where the pulls of the Earth and the Moon cancel)
The mass of the Earth is 81.30 times the mass of the Moon, and the distance between their centres is $d = \qty{3.844e8}{m}$. Find the point on the line between them where the field is zero.

*Solution.* Let $x$ be the distance from the centre of the Earth, with $M$ the mass of the Earth and $m$ the mass of the Moon. The two fields have the same size when
$$ \frac{GM}{x^2} = \frac{Gm}{(d - x)^2} , \quad\text{so}\quad \frac{d - x}{x} = \sqrt{\frac{m}{M}} . $$
So
$$ x = \frac{1}{1 + 1/\sqrt{81.30}}\,d = \qty{3.46e8}{m} . $$
The point is 0.900 of the way to the Moon, $d - x = \qty{3.84e7}{m}$ from the centre of the Moon.

*Check.* The ratio of the distances $x/(d - x)$ must be $\sqrt{81.30} = 9.02$. Here it is $346/38.4 = 9.01$, the same to the precision of the rounded numbers.
:::

A spacecraft on its way to the Moon slows down until it passes this point, and then falls toward the Moon. On the far side of the point the field changes sign. The point is not a place where the spacecraft can stay: the Earth and the Moon move, and the point moves with them. Chapter 12 treats the motion in the field of two bodies.

The difference of the field across a body matters too. The Moon pulls the side of the Earth that faces it a little harder than the centre, and the centre a little harder than the far side. This difference stretches the oceans along the line to the Moon. Chapter 13 shows that it causes the [[tidal-force>|tides]].

## Gravitational and inertial mass

One letter $m$ does two different jobs in the motion of a falling body. In the law of gravitation, $m$ says how strongly the Earth pulls the body. In the second law, $\mathbf{F} = m\mathbf{a}$, $m$ says how strongly the body resists a change of its velocity. The first is the gravitational mass and the second is the inertial mass. Nothing in the logic of mechanics says that the two are equal. If they were not, the acceleration of a falling body would be $(m_\text{grav}/m_\text{inert})\,g$, and bodies of different materials would fall at different rates.

All experiments find them equal. Newton timed pendulums with bobs of nine materials: gold, silver, lead, glass, sand, salt, wood, water and wheat. He found the same period to one part in a thousand [@newton1999, Book 3, Proposition 6]. The satellite MICROSCOPE compared the fall of titanium and platinum in orbit and found no difference to a few parts in $10^{15}$ [@touboul2022]. We call this the **equality of gravitational and inertial mass**. With it, the acceleration of a body in the field $\mathbf{g}$ is $\mathbf{g}$ for every body, and $m$ drops out of the equation of motion. @fig:equivalence-teaser shows the result where no air hides it.

::: figure fig:equivalence-teaser {fig=m1-11-equivalence-teaser width=0.5}
A hammer and a feather fall together where there is no air, as on the Moon in 1971. The pictures are every \qty{0.4}{s} with the field of the Moon, \qty{1.62}{m/s^2}. At each time the two bodies are at the same height.
:::

Einstein took this equality as the start of a new theory of gravity. Chapter 13 states it as the [[equivalence-principle>]] and shows its tests.

## Newton's cannon

Newton joined the fall of an apple and the orbit of the Moon in one picture. Put a [cannon]{.idx key="Newton's cannon"} on a high mountain and fire a ball horizontally. There is no air. The ball falls toward the Earth as it moves. A faster ball lands farther away. At one speed the ground curves away under the ball as fast as the ball falls, and the ball never lands. It goes around the Earth on a circle: it is in orbit. @fig:newtons-cannon shows the paths for five speeds, computed with the law of gravitation.

::: figure fig:newtons-cannon {fig=m1-11-newtons-cannon width=0.85 interactive=newtons-cannon}
Newton's cannon on a mountain far higher than any real one, so that the paths are easy to see. The paths are for five launch speeds, in units of the speed $v_\text{c}$ of the circular orbit at the top. At $0.6\,v_\text{c}$ and $0.8\,v_\text{c}$ the ball hits the ground. At $v_\text{c}$ it goes around on a circle. At $1.1\,v_\text{c}$ the path is an ellipse. At $1.5\,v_\text{c}$ the ball escapes.
:::

For a circular orbit close above the ground, the field $g$ gives the centripetal acceleration: $v^2/R_\oplus = g$. So $v = \sqrt{gR_\oplus}$, about \qty{7.9}{km/s}, and one orbit takes $2\pi R_\oplus/v$, about 84 minutes. Of the paths of @fig:newtons-cannon that do not hit the ground, one is a circle, one is an ellipse and one is a curve that does not close. Chapter 12 derives these shapes from the law of gravitation, and @sec:gravitational-potential-energy finds the speed above which the ball does not come back.

::: check chk:law-of-gravitation
1. You double the mass of each of two bodies and also double the distance between them. How does the force between them change?
2. The Earth pulls an apple of \qty{0.10}{kg} with a force of about \qty{1.0}{N}. With what force does the apple pull the Earth? What acceleration does this force give the Earth?
3. Show that the unit $\mathrm{N/kg}$ of the gravitational field is the same as $\mathrm{m/s^2}$.
4. Is the point between the Earth and the Moon where the field is zero closer to the Earth or to the Moon? Why?
:::
