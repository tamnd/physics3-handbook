---
title: Limiting cases, symmetry and sign
---

A formula holds for all values of its inputs, and some values give an answer that you know without the formula. An angle of zero, a mass of zero, two equal masses, a distance that goes to infinity: at such a value the formula must give the known answer. A **limiting-case check** puts these values into the formula and compares. It finds errors that the unit check cannot find, such as a wrong function or a wrong sign. It needs no data, and it takes a minute.

## The range of a projectile

A ball leaves level ground at the speed $v$ and the angle $\theta$ above the level, with no drag. It lands at the distance
$$ R = \frac{v^{2}\sin 2\theta}{g} . $$ {#eq:san-range}
Test it by its units and its limits.

::: example ex:san-range-checks (The range checked at 0, 45 and 90 degrees)
Check @eq:san-range by its unit, at $\theta = 0$, at $\theta = 90°$ and at $g \to 0$. Then find $R$ for $v = \qty{20}{m/s}$ at 45°.

*Unit.* $v^{2}/g$ has the unit $(\mathrm{m/s})^{2}/(\mathrm{m/s^{2}}) = \mathrm{m}$, and $\sin 2\theta$ is a pure number. The range is a length.

*At $\theta = 0$.* The ball leaves along the ground and lands at once. $\sin 0 = 0$, so $R = 0$.

*At $\theta = 90°$.* The ball goes straight up and falls back to where it started. $\sin 180° = 0$, so $R = 0$.

*At $g \to 0$.* With no gravity the ball never comes down, and $R$ grows without limit.

*At 45°.* $\sin 90° = 1$, the largest value of the sine, so $R = (\qty{20}{m/s})^{2}/\qty{9.8}{m/s^2} = \qty{40.8}{m}$, the longest range at this speed.
:::

The formula has a symmetry too. The angles $\theta$ and $90° - \theta$ give the same range, since $\sin(180° - 2\theta) = \sin 2\theta$. A ball thrown at 30° lands where a ball thrown at 60° lands, the first low and fast, the second high and slow.

Now take the formula of the student in the prediction at the start of the chapter, $R = v^{2}\sin\theta/g$. Its unit is right. At $\theta = 0$ it gives zero. At $\theta = 90°$ it gives $v^{2}/g$, the largest range of all, for a ball that goes straight up. The formula fails this check, and the check takes no algebra. @fig:san-range draws the two formulas and a third, $R = v^{2}\sin\theta\cos\theta/g$. The third passes all the checks above and is still wrong: it is half of @eq:san-range at each angle. A limit, like a unit, cannot see a factor that is the same at all angles. A check that a formula passes makes it more likely to be right. It does not prove it.

::: figure fig:san-range {fig=f1-12-range width=0.8 interactive=san-limit-check}
The range of a projectile on level ground, in units of $v^{2}/g$, against the angle of launch. The curve in the accent colour is @eq:san-range, and its two dots at 30° and 60° are at the same height, as the symmetry about 45° asks. The dashed curve, $\sin\theta$, is not zero at 90°, so it fails a limit. The dotted curve, $\sin\theta\cos\theta$, passes the limits at 0° and 90° and the symmetry about 45°, and is still too small by a factor of 2.
:::

## Two masses on a pulley

An Atwood machine hangs two masses $m_1$ and $m_2$ on a light string over a light pulley that turns without friction. With $m_1 > m_2$, $m_1$ falls and $m_2$ rises with the acceleration
$$ a = \frac{m_1 - m_2}{m_1 + m_2}\, g , $$ {#eq:san-atwood-a}
and the tension in the string is
$$ T = \frac{2 m_1 m_2}{m_1 + m_2}\, g . $$ {#eq:san-atwood-t}

::: example ex:san-atwood-checks (The Atwood machine checked at its limits)
Check @eq:san-atwood-a and @eq:san-atwood-t at $m_1 = m_2$, at $m_2 \to 0$ and when the two masses change places.

*Equal masses.* The machine balances and nothing moves. $a = 0$, and $T = 2m^{2}g/(2m) = mg$, the weight of each mass, as for a mass that hangs at rest.

*$m_2 \to 0$.* The string pulls on nothing, and $m_1$ falls freely. $a \to g$, and $T \to 0$.

*The masses change places.* The motion runs the other way, so $a$ must change sign, and the string does not care which mass is which, so $T$ must stay the same. @eq:san-atwood-a changes sign when $m_1$ and $m_2$ change places, and @eq:san-atwood-t does not.

*Result.* Both formulas pass all three checks.
:::

@fig:san-atwood shows the machine at three ratios of the masses and the acceleration against the ratio. A student who writes $T = m_1 m_2 g/(m_1 + m_2)$ gets $T = mg/2$ for equal masses. A string that holds a mass at rest with half its weight is wrong, so the formula is wrong. The symmetry gave a check as well: a formula for $T$ that changed when the masses changed places would be wrong before any number went into it.

::: figure fig:san-atwood {fig=f1-12-atwood width=1}
Left: an Atwood machine with $m_2/m_1 = 0$, 1 and 3. Right: the acceleration of $m_1$ downward, in units of $g$, against $m_2/m_1$, from @eq:san-atwood-a. The two dots are the limits of @ex:san-atwood-checks: free fall at $m_2 = 0$ and rest at $m_2 = m_1$. For large $m_2$ the acceleration tends to $-g$, and $m_1$ rises.
:::

## More limits, and the sign

A lens of focal length $f$ makes an image at the distance $d_\mathrm{i}$ of an object at the distance $d_\mathrm{o}$, with $1/d_\mathrm{o} + 1/d_\mathrm{i} = 1/f$. As $d_\mathrm{o} \to \infty$, the light from the object arrives parallel, and the image must sit at the focus. The formula gives $1/d_\mathrm{i} = 1/f$, so $d_\mathrm{i} = f$. An object at the focus gives $1/d_\mathrm{i} = 0$, and the image goes to infinity, as the light leaves the lens parallel.

The sign of a result gives another quick check. The work of friction on a sliding block is negative, since the block loses energy. A ball that falls through the height $h$ from the speed $u$ must gain speed, so $v^{2} = u^{2} + 2gh$, and a formula with $u^{2} - 2gh$ for a fall is wrong at once. A temperature in kelvin, a mass and a time of flight are never negative. If a result has the wrong sign, a step has the wrong sign.

The checks of this section form a short list.

- Put in a value of an input at which you know the answer: zero, a large value, or two equal values.
- Check that the result does not change, or changes sign, when the inputs that should be alike change places.
- Check that the sign of the result is the sign that the physics asks for.

::: check chk:san-limits
1. A student finds the period of a pendulum with a large swing as $T = 2\pi\sqrt{L/g}\,(1 - \theta_0^{2}/16)$, where $\theta_0$ is the amplitude. Check it at $\theta_0 \to 0$. A pendulum takes longer for a larger swing. Does the formula pass this check?
2. The speed of a block that slides from rest down a slope of height $h$ and angle $\theta$, without friction, is $v = \sqrt{2gh}\sin\theta$ by one student. Test the formula at $\theta = 90°$ and at $\theta \to 0$.
3. Why can a limit not find the missing 2 in $R = v^{2}\sin\theta\cos\theta/g$?
:::
