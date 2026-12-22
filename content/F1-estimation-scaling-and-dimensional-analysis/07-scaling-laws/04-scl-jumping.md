---
title: Jumping
---

A flea, a locust and a person all jump. The person is about a thousand times longer than the flea. Does the person jump a thousand times higher? In 1680 Borelli argued that animals of different size jump to about the same height. The rule is now called Borelli's law [@bobbert2013]. This section finds it from the square-cube law and then finds where it fails.

## The height does not depend on the size

In a jump from rest, the muscles of the legs do work on the body while the feet push on the ground. At the moment the feet leave the ground, the body has the speed $v$ upwards. With no air, it then rises to the height
$$ h = \frac{v^{2}}{2g} . $$ {#eq:scl-jump-height}
Suppose that the jumping muscles are a part $\phi$ of the mass $M$ of the body and that each kilogram of muscle does the work $w$ in one push. The work of the jump is $w\phi M$, and it becomes the energy $Mgh$ at the top. So
$$ h = \frac{w\phi}{g} . $$ {#eq:scl-jump}
The mass has gone. Hill gave this argument in 1950 for animals of one shape and the same muscle [@hill1950]. The law needs four conditions: one shape, muscle of the same kind that does the same work for each kilogram, no air drag, and the same $g$. Then all jump to the same height, and the take-off speed $v = \sqrt{2gh}$ is the same.

::: example ex:scl-jump-muscle (The height from the muscles)
Take $w = \qty{50}{J/kg}$ for the work of one push of a muscle, and $\phi = 0.10$ for the part of the mass in the jumping muscles. These are rough values. Find the height of the jump and the take-off speed.

*Height.* By @eq:scl-jump, $h = 50 \times 0.10/9.80665 = \qty{0.51}{m}$.

*Speed.* $v = \sqrt{2 \times 9.80665 \times 0.51} = \qty{3.2}{m/s}$.

*Meaning.* The answer does not depend on the size. With these values, a flea and a person both jump about half a metre.
:::

## The flea, the locust and the person

Bennet-Clark filmed a locust that left the ground at 3.2 m/s [@bennetclark1975]. With no air, it would rise 0.52 m. A good standing jump of a person raises the centre of mass by about 0.50 m, with a take-off speed of 3.1 m/s. A rabbit flea leaves the ground at about 1 m/s and rises 35 mm [@bennetclark1967]. @fig:scl-jump shows the three. The locust and the person, with masses that differ by a factor of more than $10^{4}$, rise to nearly the same height. The flea rises less than a tenth as high.

::: figure fig:scl-jump {fig=f1-07-jump width=1}
The height of the jump of a flea, a locust and a person, on one linear scale. The bar of the flea is the height that it reaches. The bars of the locust and the person are the heights with no air, from their take-off speeds.
:::

## Where the rule fails

The flea breaks two of the conditions.

*Air drag.* The drag on a body grows as its area, $L^{2}$, and the weight as $L^{3}$. At one speed, the drag over the weight grows as $1/L$. A small body loses a larger part of its speed to the air, and so a larger part of its height.

*The time of the push.* The legs push over a length $\ell$ that is proportional to $L$. At a mean speed of $v/2$, the push lasts
$$ t_\text{push} = \frac{2\ell}{v} \propto L , $$ {#eq:scl-push}
for the same $v$. A person who pushes over 0.40 m at 3.1 m/s needs 0.26 s. A flea that pushes over 0.40 mm at 1 m/s needs 0.8 ms. Bennet-Clark and Lucey found a push over 0.37 to 0.5 mm that lasts 0.75 to 1 ms [@bennetclark1967]. No muscle can shorten that fast. So the flea first loads a spring, a pad of elastic protein, with its muscle. It then lets the spring go, and the spring gives the work in the short time.

A muscle also gives less force when it shortens faster. Bobbert used a model of the muscles and the bones of a person and scaled it down in one shape [@bobbert2013]. A person of 82 kg in the model jumped about 40 cm. A copy 10 times smaller, of the size of a mouse lemur, jumped about 6 cm. Real mouse lemurs jump about 33 cm. Their muscles and their legs are not those of a small person. The rule of the same height holds only roughly, between animals that use springs or muscles of a fast kind.

::: check chk:scl-jumping
1. On the Moon, with $g = \qty{1.62}{m/s^2}$, a person leaves the ground at 3.1 m/s. How high does the person rise?
2. Two animals have one shape. One is 5 times longer than the other. Find the ratio of the times of their pushes, at the same take-off speed.
3. Why does air drag matter more for a flea than for a person at the same speed?
:::
