---
title: The quickest path
---

The law of reflection and Snell's law look like two separate rules. Is there one idea behind both? There is: light goes from one point to another along the path that takes the least time. Both laws follow from it. The same idea also tells how light moves where the index changes slowly from place to place, as in the hot air over a road.

## Reflection and the shortest path

The idea began with mirrors. In the first century, Hero of Alexandria looked at a ray from a point $P$ to a point $Q$ by way of a mirror. It takes the shortest such path. To see why, draw the image $P'$ of $P$ behind the mirror. Take any path from $P$ to the mirror and on to $Q$. It is as long as the path from $P'$ to the same point of the mirror and on to $Q$. The shortest path from $P'$ to $Q$ is the straight line, and it meets the mirror where the angles of incidence and reflection are equal. In air the speed is the same everywhere, so the shortest path is also the quickest. With two materials, that is no longer true.

## The lifeguard

A lifeguard on a beach sees a swimmer in trouble, out in the sea and farther along the shore. Should she run straight at the swimmer? The straight line is the shortest path, but she runs faster than she swims. So she saves time if she runs farther along the sand and swims less. But if she runs too far, the extra running costs more than the swim saves. Somewhere between lies the best point.

::: example ex:rfr-lifeguard (The lifeguard)
The lifeguard is \qty{20}{m} from the waterline. The swimmer is \qty{10}{m} out from the waterline and \qty{30}{m} farther along the shore. She runs at \qty{6.0}{m/s} and swims at \qty{1.5}{m/s}. Where should she enter the water, and how much time does she save compared with the straight line?

*Estimate.* She swims four times slower than she runs. So she should cover most of the distance along the beach on the sand and swim nearly straight out. She enters the water a few metres before the point opposite the swimmer.

*Solution.* Let $x$ be the distance along the shore from the point opposite the lifeguard to the point where she enters the water. Her time is
$$ T(x) = \frac{\sqrt{a^2 + x^2}}{v_1} + \frac{\sqrt{b^2 + (D - x)^2}}{v_2} , $$ {#eq:rfr-lifeguard}
with $a = \qty{20}{m}$, $b = \qty{10}{m}$, $D = \qty{30}{m}$, $v_1 = \qty{6.0}{m/s}$ and $v_2 = \qty{1.5}{m/s}$. The straight line meets the waterline at $x = 30 \times 20/30 = \qty{20}{m}$, and there $T = 28.28/6.0 + 14.14/1.5 = \qty{14.14}{s}$. The least time is at $x = \qty{27.9}{m}$ (@fig:rfr-time-curve), with $T = \qty{12.53}{s}$. She saves \qty{1.6}{s}, about 11 percent. Running to the point opposite the swimmer and swimming straight out takes \qty{12.68}{s}, a little more than the least time.

*Check.* At the best point her paths make these angles with the normal to the waterline: $54.4^\circ$ on the sand and $11.7^\circ$ in the water. Their sines are $0.813$ and $0.203$, with the ratio $4.0$, the ratio of her two speeds.
:::

::: figure fig:rfr-lifeguard {fig=e3-02-lifeguard width=0.7}
The lifeguard $L$ and the swimmer $S$. The straight line (dashed) is the shortest path. The quickest path (solid) runs farther along the sand, where she is fast, and enters the water at $x = \qty{27.9}{m}$. Its angles from the normal to the waterline are $\theta_1 = 54.4^\circ$ and $\theta_2 = 11.7^\circ$.
:::

The best point obeys a rule that we can read from the curve. The time curve in @fig:rfr-time-curve is flat at its lowest point, so a small change of $x$ there hardly changes the time. So we set the derivative of @eq:rfr-lifeguard to zero:
$$ \frac{\mathrm{d}T}{\mathrm{d}x} = \frac{x}{v_1\sqrt{a^2 + x^2}} - \frac{D - x}{v_2\sqrt{b^2 + (D - x)^2}} = \frac{\sin\theta_1}{v_1} - \frac{\sin\theta_2}{v_2} = 0 . $$ {#eq:rfr-stationary}
This is @eq:rfr-huygens, the condition that Huygens found from the wavefronts, and with $v = c/n$ it is Snell's law. So a ray that obeys Snell's law takes the quickest path. The lifeguard who saves the most time obeys Snell's law too, with $1/v$ in place of the index.

::: figure fig:rfr-time-curve {fig=e3-02-time-curve width=0.75 interactive=rfr-least-time}
The time $T$ of the lifeguard against the point $x$ where she enters the water, @eq:rfr-lifeguard. The straight line enters at $x = \qty{20}{m}$ and takes \qty{14.14}{s}. The least time, \qty{12.53}{s}, is at $x = \qty{27.9}{m}$, where the curve is flat. In the moving figure, move the point where she enters the water. The time is least where Snell's law holds.
:::

## The principle of least time

Fermat stated the idea for light in 1662. To use it, we need the time along any path. In a material of index $n$ the speed is $c/n$, so the time is the optical path of Chapter 1 divided by $c$ (@eq:lit-optical-path):
$$ T = \frac{1}{c}\int n\,\mathrm{d}s = \frac{L_\mathrm{opt}}{c} . $$ {#eq:rfr-time-path}

::: definition def:rfr-least-time (Principle of least time)
The **principle of least time**: light goes from one point to another along a path whose time is stationary among the paths near it. Since the time is $L_\mathrm{opt}/c$, the optical path $L_\mathrm{opt}$ is stationary too. A small change of the path changes the time by an amount of the second order in the change.
:::

The principle says "stationary" and not "least" for a reason. In most cases the stationary time is the least time, as for the lifeguard. But for some paths by way of a curved mirror it is the greatest time. Either way, the principle gives both laws of this chapter. With one speed it gives the law of reflection, and with two speeds it gives Snell's law.

But how can light know which path is quickest? It does not need to know, because the waves try every path. Light from $P$ goes to $Q$ along all paths, and each path brings a wave with the phase $2\pi L_\mathrm{opt}/\lambda$. Near the stationary path the phases of neighbouring paths are almost equal, and their waves add. Far from it the phases change fast from path to path, and the waves cancel. Feynman builds optics from this picture [@feynman1963]. A ray is the narrow set of paths whose waves add. This is also why the ray model fails for openings near the wavelength (@sec:lit-rays).

## Mirages and the graded index

So far the index changed only at sharp boundaries. What happens when it changes smoothly with the height, as in air over a hot road? Then the ray bends smoothly. To see how, divide the air into thin flat layers. At each boundary $n\sin\theta$ stays the same, so along the whole ray
$$ n(y)\cos\alpha = n_0\cos\alpha_0 , $$ {#eq:rfr-graded}
where $\alpha = 90^\circ - \theta$ is the angle of the ray above or below the horizontal. The index and the angle at the start of the ray are $n_0$ and $\alpha_0$. Where $n$ falls, $\cos\alpha$ grows and the ray turns towards the horizontal. So a ray always bends towards the side of higher index.

Air is such a graded material. Its index minus one is proportional to its density, so at a fixed pressure $n - 1$ falls as the temperature rises. Over a road in the sun the air near the asphalt is hot, and $n$ is smallest at the road. A ray from the sky that goes down at a small angle bends up before it reaches the road. Then it comes up to the eye (@fig:rfr-mirage). The eye sees the sky below the horizon, on the road, and the brain reads it as water. This is an inferior mirage: the image lies below the object.

::: figure fig:rfr-mirage {fig=e3-02-mirage width=1}
A mirage over a hot road. The air is hottest at the road, so its index is smallest there. A ray from the sky that goes down at a small angle bends up and reaches the eye from below the horizon. The eye sees the sky on the road, as if it were reflected by water. The angles are drawn about 50 times larger than they are.
:::

::: example ex:rfr-mirage (How far away is the mirage?)
On a sunny day the road is at \qty{50}{°C} and the air at the height of the eye, \qty{1.5}{m}, is at \qty{20}{°C}. At \qty{20}{°C} and normal pressure the index of air is $1 + 2.73 \times 10^{-4}$. Find the largest angle below the horizontal at which the eye can see the mirage, and the distance at which the mirage begins.

*Estimate.* The index differs by some parts in $10^5$, so the angle is the square root of a few parts in $10^5$, a few milliradians. At the height of \qty{1.5}{m} that gives some hundreds of metres.

*Solution.* $n - 1$ is proportional to the density, which is proportional to $1/T$ at a fixed pressure. At the road,
$$ n_\mathrm{road} - 1 = 2.73 \times 10^{-4} \times \frac{293}{323} = 2.48 \times 10^{-4} , $$
so the index at the eye is larger by $\Delta n = 2.5 \times 10^{-5}$. A ray that leaves the eye downward at the angle $\alpha$ grazes the road where its angle is zero. By @eq:rfr-graded, $n_\mathrm{eye}\cos\alpha = n_\mathrm{road}$. For small angles $\cos\alpha \approx 1 - \alpha^2/2$, so
$$ \alpha = \sqrt{\frac{2\Delta n}{n}} = \sqrt{5.1 \times 10^{-5}} = \qty{7.1e-3}{rad} = 0.41^\circ . $$
Rays that leave the eye at less than this angle turn back up before they reach the road. Along them the eye sees the sky. A line at $0.41^\circ$ below the horizontal from a height of \qty{1.5}{m} meets the road at $1.5/0.0071 = \qty{210}{m}$. The mirage begins about \qty{200}{m} ahead.

*Check.* The angle is less than half a degree. That is why the mirage lies on a thin band at the horizon, and the road nearby looks dry. The real air is hottest only in the lowest few centimetres. So the ray bends mostly near the road, and the distance is only an estimate.
:::

The same rule can also trap light. A graded-index fibre has the highest index of its glass on the axis. A ray that leaves the axis bends back towards it, and the ray follows a wave-like path along the fibre. @sec:rfr-fibres uses this.

::: check chk:rfr-least-time
1. A ray goes from $P$ to a mirror and on to $Q$. Why is the path with equal angles the shortest one?
2. In the lifeguard problem, the lifeguard runs and swims at the same speed. Where does she enter the water?
3. A ray goes through \qty{2.0}{cm} of glass with $n = 1.50$ and \qty{3.0}{cm} of water with $n = 1.333$. Find its optical path and the time.
4. Over a cold sea the air is colder near the water. Which way does a ray that goes almost horizontally bend?
5. Why does the principle say "stationary" and not "least"?
:::
