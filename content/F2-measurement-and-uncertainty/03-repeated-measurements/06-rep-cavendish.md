---
title: The density of the Earth
---

In 1797 and 1798 Henry Cavendish weighed the Earth. His torsion balance, a rod with a small lead ball at each end hung from a thin wire, turned by a tiny angle when two large lead balls were brought near the small ones. From the angle and the period of the swing of the rod he found the mean density of the Earth relative to water. He made 29 determinations and printed all of them [@cavendish1798]. The data set `cavendish-1798` holds them as Stigler later reprinted them [@stigler1977].

@fig:rep-cavendish plots them in the order he made them. Two things stand out before any computing. The first six values scatter more than the rest. And after the sixth, Cavendish replaced the wire with a stiffer one, so the first six were made with a different measuring system: they are not under the same repeatability conditions as the other 23.

::: figure fig:rep-cavendish {fig=f2-03-cavendish width=1}
Cavendish's 29 determinations of the mean density of the Earth relative to water, from the data set `cavendish-1798`, in the order he made them. The first six, made with the first wire, are open circles; the other 23 are filled. A solid line marks the mean of all 29, 5.448, with a band of $\pm s(q_k)$, and a narrower band of $\pm s(\bar{q})$. A dashed line marks the modern value, 5.513.
:::

## The Type A evaluation

Take all 29 values first, as one set. The mean is $\bar{q} = 5.4479$, the experimental standard deviation is $s(q_k) = 0.2209$, and the standard deviation of the mean is
$$ s(\bar{q}) = \frac{0.2209}{\sqrt{29}} = 0.0410 , $$
with $\nu = 28$. In the short form the result is $5.448(41)$. Its uncertainty is itself known to about $1/\sqrt{56} = 13$ percent (@eq:rep-rel-s).

Now take the 23 values made with the second wire. Their mean is $5.4835$, with $s = 0.1904$ and $s(\bar{q}) = 0.0397$, or $5.483(40)$ with $\nu = 22$. The first six give $5.31(12)$. The two groups differ by $0.17$, with a standard uncertainty of $\sqrt{0.0397^2 + 0.1195^2} = 0.126$, so the difference is 1.4 times its uncertainty. The data do not prove that the wire changed the result. But the conditions changed, and the honest choice is to analyse the 23 values made under one set of conditions, and to report the first six apart.

The third value has its own story. Cavendish printed it as 4.88, but in his mean of 5.48 he used 5.88 [@stigler1977]. With 5.88 the mean of all 29 is 5.482. One slip in one value of 29 moved the mean by 0.035, nearly one standard deviation of the mean. A check of the arithmetic finds the slip.

## What the Type A uncertainty leaves out

The modern value of the mean density of the Earth is 5.513, from the mass and volume of the Earth. The 23 values of the second wire give $5.483(40)$, which lies 0.030 below it, less than one standard uncertainty. His $s(\bar{q})$ describes only the errors that changed from one determination to the next: the reading of the angle, the timing of the swing, the air currents in the case. Errors that every determination shared do not appear in it. Among them are the attraction of the large balls on the rod and on the arms that held them, and the measured masses and distances. Another is the theory that turned the period into the stiffness of the wire. Cavendish corrected for several of them himself. A full uncertainty needs Type B terms for each, and Chapter 5 builds such a budget.

::: check chk:rep-cavendish
1. Find $s(\bar{q})$ for the six values of the first wire from $s = 0.2928$.
2. By how much would the mean of all 29 move if the largest value, 5.85, were left out?
:::
