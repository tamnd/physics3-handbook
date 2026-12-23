---
title: Jumping
---

A person is about a thousand times longer than a flea. Does the person jump a thousand times higher? In 1680 Borelli argued that animals of different size jump to about the same height, a rule now called Borelli's law [@bobbert2013]. This section finds the rule from the square-cube law, and then finds where it fails.

## The height does not depend on the size

In a jump from rest, the leg muscles do work on the body while the feet push on the ground. When the feet leave the ground, the body moves upwards at the speed $v$. With no air, it then rises to the height
$$ h = \frac{v^{2}}{2g} . $$ {#eq:scl-jump-height}
How large is $v$? Suppose that the jumping muscles are a part $\phi$ of the body mass $M$. Each kilogram of muscle does the work $w$ in one push. The work of the jump, $w\phi M$, becomes the energy $Mgh$ at the top. So
$$ h = \frac{w\phi}{g} . $$ {#eq:scl-jump}
The mass has gone. Hill gave this argument in 1950 [@hill1950]. It needs four conditions: one shape, muscle of one kind that does the same work for each kilogram, no air drag, and the same $g$. Then all animals jump to the same height, with the same take-off speed $v = \sqrt{2gh}$.

::: example ex:scl-jump-muscle (The height from the muscles)
Take $w = \qty{50}{J/kg}$ for the work of one push of a muscle, and $\phi = 0.10$ for the part of the mass in the jumping muscles. These are rough values. Find the height of the jump and the take-off speed.

*Height.* By @eq:scl-jump, $h = 50 \times 0.10/9.80665 = \qty{0.51}{m}$.

*Speed.* $v = \sqrt{2 \times 9.80665 \times 0.51} = \qty{3.2}{m/s}$.

*Meaning.* The answer does not depend on the size. With these values, a flea and a person both jump about half a metre.
:::

## The flea, the locust and the person

Do real animals agree? Bennet-Clark filmed a locust that left the ground at 3.2 m/s [@bennetclark1975], so with no air it would rise 0.52 m. A good standing jump of a person raises the centre of mass by about 0.50 m, from a take-off speed of 3.1 m/s. A rabbit flea leaves the ground at about 1 m/s and rises 35 mm [@bennetclark1967]. @fig:scl-jump shows the three. The masses of the locust and the person differ by a factor of more than $10^{4}$, but they rise to nearly the same height. The flea rises less than a tenth as high.

::: figure fig:scl-jump {fig=f1-07-jump width=1}
The height of the jump of a flea, a locust and a person, on one linear scale. The bar of the flea is the height that it reaches. The bars of the locust and the person are the heights with no air, from their take-off speeds.
:::

## Where the rule fails

Why does the flea fall short? It breaks two of the conditions.

*Air drag.* The drag on a body grows as its area, $L^{2}$, but the weight grows as $L^{3}$. So at one speed the drag over the weight grows as $1/L$. A small body loses more of its speed to the air, and so more of its height.

*The time of the push.* The legs push over a length $\ell$ proportional to $L$. At a mean speed of $v/2$, the push lasts
$$ t_\text{push} = \frac{2\ell}{v} \propto L , $$ {#eq:scl-push}
for the same $v$. A person who pushes over 0.40 m at 3.1 m/s needs 0.26 s. A flea that pushes over 0.40 mm at 1 m/s needs only 0.8 ms. Bennet-Clark and Lucey found a push over 0.37 to 0.5 mm that lasts 0.75 to 1 ms [@bennetclark1967]. No muscle can shorten that fast. So the flea first uses its muscle to load a spring, a pad of elastic protein. Then it lets the spring go, and the spring gives the work in the short time.

There is a third limit. A muscle gives less force when it shortens faster. Bobbert took a model of the muscles and bones of a person and scaled it down in one shape [@bobbert2013]. A person of 82 kg in the model jumped about 40 cm. A copy 10 times smaller, of the size of a mouse lemur, jumped about 6 cm. Yet real mouse lemurs jump about 33 cm, because their muscles and legs are not those of a small person. So the rule of the same height holds only roughly, between animals that use springs or fast muscles.

::: check chk:scl-jumping
1. On the Moon, with $g = \qty{1.62}{m/s^2}$, a person leaves the ground at 3.1 m/s. How high does the person rise?
2. Two animals have one shape. One is 5 times longer than the other. Find the ratio of the times of their pushes, at the same take-off speed.
3. Why does air drag matter more for a flea than for a person at the same speed?
:::
