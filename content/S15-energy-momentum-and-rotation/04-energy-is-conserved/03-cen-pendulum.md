---
title: The pendulum
---

Hang a heavy bob on a string from a firm support, pull it aside and let go. It swings down, speeds up, and rises on the other side almost to the height where it started. Then it swings back. A pendulum is the simplest place to watch kinetic and potential energy change places, again and again.

## Energy in a swing

Take the system to be the bob and the Earth, with the string fixed to a support that does not move. Two forces act on the bob: its weight and the tension of the string. The tension pulls along the string, toward the point of support. The bob moves on a circle about that point, so its motion is always perpendicular to the string. So the tension does no work, as the normal force of a smooth track does no work. When drag is small, only gravity does work, and the mechanical energy stays the same.

::: figure fig:cen-pendulum {fig=s15-04-pendulum width=1 interactive=cen-pendulum}
A pendulum let go from rest at A. It passes B, its lowest point, and rises to C on the other side, with no drag. The dashed line joins A and C at the height of release, above the level of zero at B. The bars show the energies at A, B and C. Compare the bars at A with the bars at C.
:::

Put the level of zero at the lowest point B, @fig:cen-pendulum. At A, the bob is at rest at its highest point, so all of its energy is $U_g$. At B, the bob has no potential energy and moves fastest. At C, it has risen back to the height of A, and it stops for an instant before it swings back. With no drag, the bob would swing between A and C for ever.

In the moving version of @fig:cen-pendulum, a slider adds friction, the swings die away, and the bar of $E_\text{th}$ grows, as @sec:cen-friction explains.

## The height from the angle

A pendulum is often let go at an angle $\theta$ from the vertical, not at a measured height. Let the string have the length $L$. When the string makes the angle $\theta$, the bob is a vertical distance $L\cos\theta$ below the point of support, by the cosine of @eq:fan-ratios. At the lowest point, that distance is $L$. So the height of release above the lowest point is
$$ h = L - L\cos\theta = L(1 - \cos\theta) . $$ {#eq:cen-pendulum-height}

::: example ex:cen-pendulum (The speed of a bob at the bottom)
A bob of \qty{0.20}{kg} hangs on a string \qty{1.00}{m} long. You pull it aside until the string makes \qty{30}{°} with the vertical, and let go from rest, @fig:cen-ex-pendulum. Drag is too small to count. Find the speed of the bob at its lowest point.

Inputs: $m = \qty{0.20}{kg}$; $L = \qty{1.00}{m}$; $\theta = \qty{30}{°}$; $v_1 = 0$; $g = \const{g}$.

Estimate: $\cos\qty{30}{°} \approx 0.87$, so $h \approx \qty{0.13}{m}$. With $g \approx \qty{10}{m/s^2}$, $v^2 \approx 2 \times 10 \times 0.13 = 2.6$ in SI units, so $v \approx \qty{1.6}{m/s}$.

*The height.* By @eq:cen-pendulum-height,
$$ h = L(1 - \cos\theta) = \qty{1.00}{m} \times (1 - \cos\qty{30}{°}) = \qty{0.13397}{m} . $$

*The energies.* The system is the bob and the Earth, with the level of zero at the lowest point. Moment 1 is the release, and moment 2 is at the lowest point. At the release, $K_1 = 0$ and $U_1 = m g h = \qty{0.20}{kg} \times \const{g} \times \qty{0.13397}{m} = \qty{0.263}{J}$. At the lowest point, $U_2 = 0$, so $K_2 = U_1$.

*The speed.* From $\frac{1}{2} m v_2^2 = m g h$,
$$ v_2 = \sqrt{2 g h} = \sqrt{2 \times \const{g} \times \qty{0.13397}{m}} = \qty{1.6213}{m/s} \approx \qty{1.62}{m/s} . $$

Units: the square root of $\mathrm{m/s^2}$ times $\mathrm{m}$ is $\mathrm{m/s}$.

Check: at $\theta = 0$ the bob hangs at rest, $h = 0$ and $v_2 = 0$. At $\theta = \qty{90}{°}$ the string starts level, $h = L$, and $v_2 = \sqrt{2 g L} = \qty{4.43}{m/s}$, the speed after a fall of \qty{1.00}{m}. The mass of the bob cancels.
:::

::: figure fig:cen-ex-pendulum {fig=s15-04-ex-pendulum width=0.6}
The pendulum of @ex:cen-pendulum at the release, at the angle $\theta$ from the vertical, and at its lowest point, drawn dashed. The bob at the release is $L\cos\theta$ below the support, so it is $h$ above the lowest point.
:::

## Galileo's pendulum with a nail

Galileo tested this rise with a nail in a wall, @fig:cen-galileo [@galileo1638, Third Day, pp. 169 to 172]. He hung a lead ball of one or two ounces on a fine thread, four to six feet long, from a nail A. He drew a level line CD on the wall. Let go from C, the ball swung through B, its lowest point, and rose almost to D. He put the small shortfall down to the air and the string.

What happens if a nail catches the thread on the way up? Galileo drove a second nail at E, on the line AB. As the ball passed B, the thread caught on E, and the ball swung on a shorter arc, BG. It still rose to the line CD. With the nail lower, at F, the ball swung on the arc BI and again stopped on CD. If the nail was so low that the rest of the thread could not reach CD, the thread wound itself round the nail.

::: figure fig:cen-galileo {fig=s15-04-galileo width=0.6}
Galileo's pendulum with a nail, redrawn from his figure. The ball, let go from C, swings through B. A nail at E or at F catches the thread, and the ball rises on a shorter arc. Each arc ends on the level line CD.
:::

Galileo used the experiment to support his rule that a body gains the same speed in falling through the same height, whatever its path. In the language of energy, the ball reaches B with the speed of a drop from the line CD. After B it rises until all of its kinetic energy is potential energy again, at the same height. The shape of the arc does not change that height. In the same way, the shape of a slide does not change the speed at the bottom.

::: check chk:cen-pendulum
1. Why does the tension of the string do no work on a swinging bob?
2. A bob is let go from rest \qty{0.20}{m} above its lowest point. Find its speed at the lowest point, with no drag.
3. A pendulum \qty{2.0}{m} long is let go at \qty{60}{°} from the vertical. Find the height of release above the lowest point.
4. In Galileo's experiment, a nail catches the thread below the point of support. How high does the ball rise on the other side?
5. The swings of a real pendulum get smaller. Where does its mechanical energy go?
:::
