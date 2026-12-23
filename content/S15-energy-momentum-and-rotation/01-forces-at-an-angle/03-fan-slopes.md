---
title: Slopes
---

A ski map gives the steepness of a run as an angle, and so does the plan of a wheelchair ramp. In @sec:frc-slope-parts you split the weight on a slope with the ratios $h/L$ and $d/L$. These ratios now have names, so the angle of the slope is enough to split the weight. This section does that, and then finds the normal force, the angle at which a body slips, and the acceleration on a smooth slope.

## The weight along and across a slope

Take a body on a flat slope that rises at the angle $\theta$ above the level floor. Its weight $F_g$ points straight down. Split it into the part $F_\parallel$ down the slope and the part $F_\perp$ into the slope, @fig:fan-slope-weight. By @eq:frc-parts these parts are $F_g h/L$ and $F_g d/L$, and @eq:fan-slope-ratios turns $h/L$ into $\sin\theta$ and $d/L$ into $\cos\theta$:

$$ F_\parallel = F_g \sin\theta , \qquad F_\perp = F_g \cos\theta . $$ {#eq:fan-slope-parts}

Here $\theta$ is the angle of the slope above the level, and $F_\perp$ points into the slope. The same angle also sits between the weight and the line across the slope. Turn the floor and a line straight up from it through $\theta$. The floor becomes the slope, and the upright line becomes the line across the slope. The weight is upright, so it meets the line across the slope at $\theta$. In the triangle of the weight, $F_\perp$ is next to $\theta$ and gets the cosine.

::: figure fig:fan-slope-weight {fig=s15-01-slope-weight width=0.9 interactive=fan-slope}
(a) A block on a slope, with its weight. (b) The weight on a dot, to a larger scale, with its part down the slope and its part into the slope dashed. Look at the angle between the weight and the part into the slope: it is the angle of the slope.
:::

In the moving version of @fig:fan-slope-weight, one slider tilts the board and another sets $\mu_s$. The parts of the weight, the normal force and the static friction change with them, and the block slips once $\tan\theta > \mu_s$.

Many learners give the part along the slope the cosine, because the slope looks like the long side next to the angle. A level floor shows the mistake. At $\theta = \qty{0}{°}$ nothing pulls a body along the floor, so $F_\parallel$ must be zero, and only $\sin\qty{0}{°} = 0$ gives this. On a wall, at $\qty{90}{°}$, the whole weight acts along the wall, and $\sin\qty{90}{°} = 1$. The two parts also rebuild the weight, as in @der:fan-components, because $\sin^2\theta + \cos^2\theta = 1$.

The book of @ex:frc-book-parts lay on a board \qty{1.0}{m} long with its top \qty{0.60}{m} high. So $\sin\theta = 0.60$, and the button $\sin^{-1}$ turns this into \qty{36.87}{°}. With $F_g = \qty{19.62}{N}$, @eq:fan-slope-parts gives $F_\parallel = \qty{11.8}{N}$ and $F_\perp = \qty{15.7}{N}$, the same parts as in S14.

## The normal force on a slope

A body at rest on a slope does not move into the slope or away from it. So across the slope the forces balance, as in @eq:fan-balance. The board pushes out with the normal force, and the weight pushes in with $F_\perp$. If no other force acts across the slope, the two are equal:

$$ F_N = F_g \cos\theta . $$ {#eq:fan-normal}

The normal force on a slope is therefore less than the weight $m g$, and it shrinks as the slope gets steeper. The same holds for a body that slides along the slope, since it does not move across it either. A push or a pull at an angle to the slope changes the normal force; @sec:fan-pulling-at-an-angle shows how.

## The angle at which a body slips

Lift the top of a board slowly, with a book at rest on it. The static friction holds the book, so it equals $F_g\sin\theta$ up the slope. Its limit is $\mu_s F_N = \mu_s F_g\cos\theta$ by @eq:frc-static. As $\theta$ grows, the friction needed grows and its limit shrinks. The book slips when the two are equal, $F_g\sin\theta = \mu_s F_g\cos\theta$. Divide both sides by $F_g\cos\theta$, and use $\tan\theta = \sin\theta/\cos\theta$:

$$ \tan\theta = \mu_s . $$ {#eq:fan-slip}

This holds when the body rests on the slope, nothing pushes it, and the slope tilts slowly. The body must also slide, not tip over. Since $\tan\theta = h/d$, this is the rule $\mu_s = h/d$ of @eq:frc-slip. Why does a heavy book slip at the same angle as a light one? Its weight cancels out of @eq:fan-slip, so only the two surfaces set the angle.

::: example ex:fan-slip (The angle at which a book slips)
A book lies on a board \qty{1.0}{m} long, and $\mu_s = 0.35$ between them, @fig:fan-book-slip. You lift the top of the board slowly. At what angle does the book slip, and how high is the top of the board then?

Inputs: $\mu_s = 0.35$; $L = \qty{1.0}{m}$.

Estimate: $\tan\qty{30}{°} = 0.577$, and for small angles the tangent grows almost in step with the angle. So the angle is about $0.35/0.577$ of \qty{30}{°}, near \qty{18}{°}.

By @eq:fan-slip, $\tan\theta = 0.35$. In degree mode, the button $\tan^{-1}$ turns 0.35 into \qty{19.29}{°}, so the book slips at about \qty{19.3}{°}. The height of the top is
$$ h = L \sin\theta = \qty{0.330}{m} . $$

Units: $\mu_s$ and the tangent have no unit, and $h$ is in metres, like $L$.

Check: $d = L\cos\theta = \qty{0.944}{m}$, and $h/d = 0.350$, which is $\mu_s$, as @eq:frc-slip requires. With $\mu_s = 0$ the book would slip at \qty{0}{°}, and a larger $\mu_s$ gives a steeper angle. The angle is close to the estimate.
:::

::: figure fig:fan-book-slip {fig=s15-01-book-slip width=0.6}
The book of @ex:fan-slip on a board at the angle where it starts to slip. Look at the stack of books under the board: it sets the height $h$ of the top end, and so the angle $\theta$.
:::

## Sliding with no friction

How fast does a body speed up when no friction holds it back? On a smooth slope, such as wet ice, the only force along the slope is $F_g\sin\theta$. Newton's second law (@sec:snd-law) along the slope gives $m a = m g\sin\theta$, and the mass cancels:

$$ a = g\sin\theta . $$ {#eq:fan-smooth}

This holds with no friction, and $a$ points down the slope. Since $\sin\theta = h/L$, it is the $g h/L$ of @sec:frc-on-a-slope.

::: example ex:fan-smooth (A block on a smooth slope)
A block of \qty{2.0}{kg} slides down a smooth slope at \qty{30}{°}, with no friction, @fig:fan-smooth. Find its acceleration and the normal force on it.

Inputs: $m = \qty{2.0}{kg}$; $\theta = \qty{30}{°}$; $g = \const{g}$.

Estimate: $\sin\qty{30}{°} = 0.5$, so the acceleration is half of $g$, about \qty{5}{m/s^2}. The weight is about \qty{20}{N}, and the normal force is a little less.

Take the $x$ axis down the slope and the $y$ axis out of it. The weight is $F_g = m g = \qty{19.62}{N}$. Along the slope, @eq:fan-smooth gives
$$ a = g\sin\theta = \qty{4.905}{m/s^2} \approx \qty{4.9}{m/s^2} . $$
Across the slope, the block does not move, so @eq:fan-normal gives
$$ F_N = F_g\cos\theta = \qty{16.99}{N} \approx \qty{17.0}{N} . $$

Units: $g$ is in metres per second squared, and the sine has no unit, so $a$ is in metres per second squared. $F_N$ is in newtons, like $F_g$.

Check: at \qty{90}{°} the formula gives $a = g$, a free fall, and at \qty{0}{°} it gives $a = 0$. The normal force is less than the weight, \qty{19.62}{N}, as it must be on a slope.
:::

::: figure fig:fan-smooth {fig=s15-01-smooth width=1}
The block of @ex:fan-smooth. (a) The block on a smooth slope, with its acceleration down the slope. (b) The free-body diagram, with axes along the slope and across it. Look at the normal force: it is as long as the part of the weight into the slope. Only the part down the slope is left.
:::

The next section returns to the sledge of the chapter opening, where the rope also pulls at an angle.

::: check chk:fan-slopes
1. A box of weight \qty{50}{N} rests on a slope at \qty{30}{°}. Find the part of its weight along the slope and the part across it.
2. A student writes $F_\parallel = F_g\cos\theta$. Use a level floor to show that this is wrong.
3. A shoe on a ramp has $\mu_s = 0.80$. At what angle of the ramp does the shoe start to slip?
4. A sledge slides down a smooth icy slope at \qty{10}{°}. Find its acceleration.
5. On a slope at what angle is the normal force on a body half of its weight?
:::
