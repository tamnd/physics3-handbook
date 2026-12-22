---
title: Turning and leaning
---

A car turns on a flat road without leaning, because its four wheels stand on a wide base. A bicycle has no base to the side, so it must lean into every turn. How far must it lean, and how far can it? We find the lean from the speed and the radius, and then the limit that friction puts on it. Last comes the first move of a rider who wants to turn, which answers the second question of the Predict box.

## The forces in a steady turn

A rider takes a turn to the left at a constant speed $v$, with the bicycle at a fixed lean $\phi$. @fig:bik-turn-fbd shows the bicycle and the rider from behind. Three forces act on them. The weight $m\const{g}$ acts at the centre of mass. The ground pushes at the contacts, with a vertical part $F_\mathrm{N}$ and a part $F_\mathrm{f}$ along the ground. The part along the ground is static friction, because the tyres do not slide. We add the forces on the two wheels together and draw them at one point of the contact line.

::: figure fig:bik-turn-fbd {fig=b1-05-turn-fbd width=0.6}
The free-body diagram of a bicycle and its rider in a steady turn to the left, seen from behind. The centre of the turn is to the left. The weight $m\const{g}$ acts at the centre of mass, at the distance $h$ from the contact line. The ground pushes up with $F_\mathrm{N}$ and toward the centre with the friction $F_\mathrm{f}$. Their sum, the dashed arrow, points along the bicycle to the centre of mass.
:::

::: derivation der:bik-lean (The lean in a steady turn)
Take a steady turn on flat ground. The speed $v$ and the lean $\phi$ are constant, and the centre of mass moves on a horizontal circle of radius $R$. The bicycle and the rider are one rigid body. The tyres are thin, so each contact lies in the plane of its wheel.

The centre of mass does not rise or fall, so the vertical forces cancel: $F_\mathrm{N} = m\const{g}$. Along the radius, the net force is the centripetal force (@eq:centripetal-force): $F_\mathrm{f} = mv^2/R$.

The lean does not change, so the torques about the centre of mass cancel (@eq:sum-torques-zero). The contact is at the distance $h$ from the centre of mass, along the bicycle. The vertical force $F_\mathrm{N}$ has the lever arm $h\sin\phi$, and it turns the bicycle up. The horizontal force $F_\mathrm{f}$ has the lever arm $h\cos\phi$, and it turns the bicycle over. So $F_\mathrm{N}h\sin\phi = F_\mathrm{f}h\cos\phi$, and
$$ \tan\phi = \frac{F_\mathrm{f}}{F_\mathrm{N}} = \frac{v^2}{\const{g}R} . $$ {#eq:bik-lean}
:::

What does @eq:bik-lean tell us? The mass and the height of the centre of mass cancel. So a heavy rider and a light one, on a tall bicycle or a low one, lean by the same angle in the same turn. The equation has the form of the banked curve of M1, @eq:banked-curve, and for the same reason. On a banked road with no friction, the force of the road is perpendicular to the road. Here the force of the ground points along the bicycle, to the centre of mass. In both cases the force passes through the centre of mass, so it has no torque about it.

The result holds for a steady turn on flat ground with thin tyres, and each of these conditions matters. We also left out the small torques from the spin of the wheels, which change direction in a turn. The radius $R$ is that of the path of the centre of mass. The contacts move on a circle larger by $h\sin\phi$, which is small when $R$ is much larger than $h$. Which lean is $\phi$? It is the lean of the line from the contact line to the centre of mass of the bicycle and the rider together. It is not the lean of the frame. So a rider who leans the body farther into the turn can keep the bicycle more upright. A problem at the end of the chapter finds by how much. A wide tyre in a lean touches the ground to the inner side of the wheel's plane. Then the wheel must lean a little more than $\phi$.

::: example ex:bik-lean-20 (The lean at 20 km/h)
A rider takes a turn of radius $R = \qty{10}{m}$ at $\qty{20}{km/h}$ on a flat road. Find the lean angle.

*Estimate.* $v$ is a little more than $\qty{5}{m/s}$, so $v^2 \approx \qty{30}{m^2/s^2}$, and $\const{g}R \approx \qty{100}{m^2/s^2}$. The tangent is about 0.3, an angle of about $17°$.

*Solution.* $v = \qty{20}{km/h} = \qty{5.5556}{m/s}$, so $v^2 = \qty{30.86}{m^2/s^2}$. By @eq:bik-lean,
$$ \tan\phi = \frac{\qty{30.86}{m^2/s^2}}{\const{g} \times \qty{10}{m}} = 0.315 , $$
and $\phi = 17.5°$.

*Check.* The tangent has no unit, as it must. At twice the speed, $\tan\phi$ is four times larger, 1.26, and $\phi = 51.6°$: the lean grows fast with the speed. @fig:bik-lean-speed shows the lean against the speed for three radii.
:::

::: figure fig:bik-lean-speed {fig=b1-05-lean-speed width=0.8 interactive=bik-lean}
The lean angle in a steady turn against the speed, from @eq:bik-lean, for turns of radius $\qty{5}{m}$, $\qty{10}{m}$ and $\qty{20}{m}$. The dashed line marks the largest lean on a dry road with $\mu_s = 0.8$, a model value. In the moving figure you set the speed and the radius, and the lean and the forces change.
:::

## Friction and the largest lean

Why can a rider not take a bend at any speed? Because the friction that holds the turn has a limit. Static friction can be at most $\mu_sF_\mathrm{N}$ (@eq:static-friction), where $\mu_s$ is the coefficient of static friction between the tyres and the road. With $F_\mathrm{f} = F_\mathrm{N}\tan\phi$, the turn holds only while
$$ \tan\phi \le \mu_s . $$ {#eq:bik-lean-limit}
At a lean larger than $\arctan\mu_s$ the tyres slide out and the bicycle falls. For a speed $v$, @eq:bik-lean then gives the smallest radius of a turn,
$$ R_\mathrm{min} = \frac{v^2}{\mu_s\const{g}} . $$ {#eq:bik-min-radius}
This is the flat curve of M1, @eq:flat-curve-vmax, solved for the radius. It holds under the conditions of @eq:bik-lean, if the coefficient is the same at both wheels. Braking or pedalling hard in a turn uses a part of the friction along the road, so less is left for the turn.

::: example ex:bik-min-radius (The tightest turn at 20 km/h)
A rider at $\qty{20}{km/h}$ meets a sharp bend on a dry road. Take $\mu_s = 0.8$, a model value for a tyre on dry asphalt. Find the smallest radius of the turn and the lean in it. What changes on a wet road with half the coefficient?

*Estimate.* $v^2 \approx 30$ and $\mu_s\const{g} \approx 8$ in SI units, so $R_\mathrm{min}$ is about $\qty{4}{m}$.

*Solution.* By @eq:bik-min-radius,
$$ R_\mathrm{min} = \frac{\qty{30.86}{m^2/s^2}}{0.8 \times \const{g}} = \qty{3.93}{m} , $$
and by @eq:bik-lean-limit the lean is $\arctan 0.8 = 38.7°$. With $\mu_s = 0.4$ the radius doubles to $\qty{7.86}{m}$, and the largest lean falls to $\arctan 0.4 = 21.8°$.

*Check.* This turn has a smaller radius than the turn of $\qty{10}{m}$ of @ex:bik-lean-20, and it needs a larger lean, as it must. On a real bicycle a pedal at the bottom of its turn, or the frame, may touch the road before the tyres slide. Then the geometry of the bicycle, not friction, sets the largest lean.
:::

## Countersteering

A bicycle must lean into a turn before it can turn. So a rider on a straight road who wants to go to the left must first make the bicycle lean to the left. How? @sec:bik-balance-by-steering gives the answer: the contacts must move to the right, out from under the centre of mass. So the rider first steers to the right. The bicycle starts a small turn to the right, the contacts run to the right, and the bicycle starts to lean to the left. Then the rider steers to the left, into the turn, and holds the lean that @eq:bik-lean asks for (@fig:bik-countersteer). To turn left, you first steer right. This first steer away from the turn is **countersteering**, and it answers the second Predict question: to the right.

::: figure fig:bik-countersteer {fig=b1-05-countersteer width=1 interactive=bik-countersteer}
A turn to the left with countersteering, computed from the model of @eq:bik-steer-lean at $\qty{20}{km/h}$, in four frames. Top: the bicycle seen from above. The dashed line is the first direction of travel, and the steer angles are drawn three times larger than in the model. Bottom: the bicycle seen from behind. (a) Upright, going straight. (b) After $\qty{0.1}{s}$: the rider steers to the right, the contacts run to the right, and the bicycle starts to lean to the left. (c) After $\qty{0.6}{s}$: the rider steers to the left, and the lean grows. (d) After $\qty{2.5}{s}$: nearly the steady turn to the left, with the lean of @eq:bik-lean. In the moving figure you turn the handlebars, and the path and the lean follow.
:::

Most riders countersteer without knowing it [@fajans2000]. You can feel it at a brisk speed on an empty road with no traffic. Take your left hand off the handlebars and push the right end of the bar forward with the open palm of the right hand. The open hand can only turn the bar to the left, yet the bicycle goes to the right [@fajans2000]. Countersteering also explains why it is hard to ride along a high kerb. To move away from the edge, you must first steer toward it [@fajans2000].

How large is the first move? @eq:bik-steer-lean tells us. A rider at $\qty{20}{km/h}$, $v^2 = \qty{30.86}{m^2/s^2}$, steers to the right by $2° = \qty{0.0349}{rad}$. At the start the bicycle is upright, so the term $\const{g}\phi$ is zero, and
$$ \ddot\phi = \frac{v^2\delta}{hw} = \frac{\qty{30.86}{m^2/s^2} \times 0.0349}{\qty{1.1}{m} \times \qty{1.0}{m}} = \qty{0.979}{rad/s^2} $$
toward the left, with the model values $h = \qty{1.1}{m}$ and $w = \qty{1.0}{m}$. After $\qty{0.20}{s}$ the lean is about $\tfrac12 \times \qty{0.979}{rad/s^2} \times (\qty{0.20}{s})^2 = \qty{0.020}{rad}$, a little more than $1°$. Then gravity makes the lean grow, as in @sec:bik-balance-by-steering, and the rider steers into the turn. For the turn of @ex:bik-lean-20 the steady steer is $\delta = w/R = \qty{1.0}{m}/\qty{10}{m} = \qty{0.10}{rad}$, or $5.7°$, by @eq:bik-turn-radius. A short steer of $2°$ the wrong way starts a turn that needs $5.7°$ the right way.

A rider can also start the lean with the body. Riding with no hands, you move the hips and the shoulders, and the bicycle leans and then turns [@fajans2000]. Either way, the lean comes first and the turn follows.

::: check chk:bik-turning
1. Find the lean angle of a rider at $\qty{36}{km/h}$ on a turn of radius $\qty{40}{m}$.
2. A rider doubles the speed in the same turn. By what factor must the friction force grow? Can the rider always do this?
3. A rider wants to turn to the right. Describe the first move of the handlebars, and say what it does to the lean.
:::
