---
title: Solutions
---

## Check yourself

::: answer chk:bik-ready
1. $a = v^2/r = (\qty{5.0}{m/s})^2/\qty{10}{m} = \qty{2.5}{m/s^2}$, toward the centre.
2. $F_\mathrm{max} = 0.80 \times \qty{785}{N} = \qty{628}{N}$.
3. $\tau = \qty{300}{N} \times \qty{0.050}{m} = \qty{15}{N m}$.
4. $\tan 20° = 0.364$, and $\arctan 0.50 = 26.6°$.
5. $\qty{20}{km/h} = \qty{20000}{m}/\qty{3600}{s} = \qty{5.56}{m/s}$.
:::

::: answer chk:bik-balance-by-steering
1. $T_\mathrm{f} = \sqrt{\qty{0.60}{m}/\const{g}} = \qty{0.247}{s}$. The child falls faster: the time constant is shorter than the $\qty{0.335}{s}$ of an adult.
2. Nothing. At $v = 0$ the steer term $v^2\delta/w$ is zero, so a turn of the handlebars gives no sideways force. The rider must move, or put a foot down.
3. The steer that holds a lean is in proportion to $1/v^2$, so twice the steer needs the speed $\qty{5.0}{m/s}/\sqrt{2} = \qty{3.54}{m/s}$.
:::

::: answer chk:bik-turning
1. $v = \qty{10}{m/s}$, so $\tan\phi = (\qty{10}{m/s})^2/(\const{g} \times \qty{40}{m}) = 0.255$, and $\phi = 14.3°$.
2. $F_\mathrm{f} = mv^2/R$, so the friction must grow by the factor 4. This is possible only while $\tan\phi \le \mu_s$. In the turn of question 1 the double speed needs $\tan\phi = 4 \times 0.255 = 1.02$, more than the $0.8$ of a dry road, so the tyres slide.
3. The rider first steers a little to the left. The contacts run to the left, out from under the centre of mass, and the bicycle starts to lean to the right. Then the rider steers to the right and holds the lean of the turn.
:::

::: answer chk:bik-steering-geometry
1. $r\cos\theta = \qty{340}{mm} \times 0.3420 = \qty{116.3}{mm}$, so $c_\mathrm{n} = \qty{116.3}{mm} - \qty{50}{mm} = \qty{66.3}{mm}$ and $c = \qty{66.3}{mm}/0.9397 = \qty{70.6}{mm}$.
2. The trail is zero when $d = r\cos\theta = \qty{340}{mm} \times 0.2924 = \qty{99.4}{mm}$.
3. The vertical force of the ground on the leaning front wheel has a part at right angles to the wheel, out from the lean. It acts at the contact point, behind the steering axis by the normal trail, so it turns the front of the wheel to the left, into the lean.
:::

## Problems

::: answer exr:bik-tall-bike
(a) $\qty{0.428}{s}$. (b) $\qty{1.46}{s}$, against $\qty{1.14}{s}$ for $h = \qty{1.1}{m}$. (c) The time constant grows as $\sqrt{h}$, so a long broom falls slowly and the hand has time to move under it.
:::

::: solution exr:bik-tall-bike
(a) By @eq:bik-fall, $T_\mathrm{f} = \sqrt{\qty{1.8}{m}/\const{g}} = \qty{0.428}{s}$.

(b) By @eq:bik-fall-time with the ratio $30°/2° = 15$, $t_1 = \qty{0.428}{s} \times \operatorname{arcosh} 15 = \qty{0.428}{s} \times 3.400 = \qty{1.46}{s}$. For $h = \qty{1.1}{m}$, $t_1 = \qty{0.335}{s} \times 3.400 = \qty{1.14}{s}$. The tall bicycle gives the rider about $\qty{0.3}{s}$ more.

(c) The broom and the pencil are upside down pendulums too, with the hand as the contact. For a pencil with $h = \qty{7}{cm}$ the time constant $\sqrt{h/\const{g}}$ is $\qty{0.084}{s}$, too short for the hand to follow. A broom with $h$ near $\qty{1}{m}$ gives about $\qty{0.3}{s}$, the same as a bicycle.
:::

::: answer exr:bik-spread-mass
(a) See the solution. (b) $T_\mathrm{f} = \qty{0.351}{s}$, the fall takes $\qty{0.870}{s}$, about 5 percent more than $\qty{0.830}{s}$.
:::

::: solution exr:bik-spread-mass
(a) By @eq:radius-of-gyration the moment of inertia about the axis through the centre of mass is $mk^2$. The contact line is parallel to it at the distance $h$, so by @eq:parallel-axis the moment of inertia about the contact line is $I = mk^2 + mh^2$. The torque of the weight is still $m\const{g}h\sin\phi$, so for a small lean
$$ m(h^2 + k^2)\,\ddot\phi = m\const{g}h\phi , \qquad T_\mathrm{f} = \sqrt{\frac{h^2 + k^2}{\const{g}h}} . $$

(b) $h^2 + k^2 = \qty{1.21}{m^2} + \qty{0.1225}{m^2} = \qty{1.3325}{m^2}$, so $T_\mathrm{f} = \sqrt{\qty{1.3325}{m^2}/(\const{g} \times \qty{1.1}{m})} = \qty{0.351}{s}$. The time from $5°$ to $30°$ is $\qty{0.351}{s} \times \operatorname{arcosh} 6 = \qty{0.351}{s} \times 2.478 = \qty{0.870}{s}$. The ratio to the point mass is $0.351/0.335 = 1.05$, so the fall is about 5 percent slower. The point mass model is good enough for the Predict box.
:::

::: answer exr:bik-steer-gain
(a) See the hint. (b) $K = 0.392$. (c) $\qty{2.10}{s}$. (d) The swing keeps its size for ever; a real rider also steers with the rate of the lean.
:::

::: hint exr:bik-steer-gain
(a) With $\delta = K\phi$, @eq:bik-steer-lean becomes $h\ddot\phi = -(v^2K/w - \const{g})\phi$. Compare it with the equation of a mass on a spring. (b) $K = \const{g}w/v^2$. (c) With $K = 2\const{g}w/v^2$ the bracket is $\const{g}$, so the angular frequency is $\sqrt{\const{g}/h} = 1/T_\mathrm{f}$ and the time of one swing is $2\pi T_\mathrm{f}$. (d) The equation has no term with $\dot\phi$, as a spring with no friction. Think of the rule $\delta = K\phi + K'\dot\phi$.
:::

::: answer exr:bik-tracks-dir
(a) Track B. (b) To the left. (c) About $\qty{1.1}{m}$.
:::

::: solution exr:bik-tracks-dir
(a) Track B swings farther to each side than track A and crosses it. The back wheel is fixed in the frame and follows a smoother curve, so A is the back track and B is the front track.

(b) The frame points along the back track, toward the front wheel, so the tangent drawn forward meets the front track at the same distance $w$ from each point. To the left, the tangents at P and Q both meet track B at the same distance from their points. To the right, the tangent at Q meets track B much closer to Q than the tangent at P does to P. So only the left side gives the same distance at both points, and the bicycle went to the left.

(c) To the left, each tangent meets track B about two grid squares and a little more from its point, so the wheelbase is about $2.2 \times \qty{0.5}{m} = \qty{1.1}{m}$.
:::

::: answer exr:bik-wet-bend
(a) $\qty{7.28}{m/s}$, or $\qty{26.2}{km/h}$. (b) $24.2°$. (c) Braking uses a part of the friction along the path, and less is left for the turn.
:::

::: solution exr:bik-wet-bend
(a) By @eq:bik-min-radius with $R_\mathrm{min} = \qty{12}{m}$, $v^2 = \mu_s\const{g}R = 0.45 \times \const{g} \times \qty{12}{m} = \qty{52.96}{m^2/s^2}$, so $v = \qty{7.28}{m/s}$, and $\qty{7.28}{m/s} \times 3.6 = \qty{26.2}{km/h}$.

(b) At the limit, $\tan\phi = \mu_s = 0.45$ by @eq:bik-lean-limit, so $\phi = 24.2°$.

(c) The friction on a tyre can be at most $\mu_sF_\mathrm{N}$ in all, along the path and across it together. At the limit speed all of it holds the turn, so any braking force makes the tyres slide. A rider who brakes before the bend, on a straight path, has all the friction for the brakes, and then all of it for the turn.
:::

::: answer exr:bik-countersteer-speed
(a) $\qty{0.0049}{rad} = 0.28°$ at $\qty{10}{km/h}$; $\qty{0.0440}{rad} = 2.52°$ at $\qty{30}{km/h}$. (b) Steer the wrong way more or for longer, or start the lean with the body.
:::

::: solution exr:bik-countersteer-speed
(a) With $\phi = 0$, @eq:bik-steer-lean gives the constant $\ddot\phi = v^2\delta/(hw)$, so after the time $t$ the lean is $\tfrac12\ddot\phi\,t^2$. At $\qty{10}{km/h} = \qty{2.78}{m/s}$, $v^2 = \qty{7.72}{m^2/s^2}$ and $\ddot\phi = 7.72 \times 0.0349/(1.1 \times 1.0)\ \unit{rad/s^2} = \qty{0.245}{rad/s^2}$. The lean is $\tfrac12 \times \qty{0.245}{rad/s^2} \times (\qty{0.20}{s})^2 = \qty{0.0049}{rad}$, or $0.28°$. At $\qty{30}{km/h} = \qty{8.33}{m/s}$, $v^2 = \qty{69.4}{m^2/s^2}$, $\ddot\phi = \qty{2.20}{rad/s^2}$, and the lean is $\qty{0.0440}{rad}$, or $2.52°$. The lean grows as $v^2$: three times the speed gives nine times the lean.

(b) At a low speed the same countersteer gives a small lean. The rider steers the wrong way by more, or for longer, or leans the body first, as with no hands. Riders at a walk do this without thinking.
:::

::: answer exr:bik-velodrome
(a) $\qty{14.86}{m/s}$, or $\qty{53.5}{km/h}$. (b) $26.7°$. (c) Up the slope.
:::

::: solution exr:bik-velodrome
(a) The bicycle stands at right angles to the track when $\phi = \beta$. By @eq:bik-lean, $v^2 = \const{g}R\tan\beta = \const{g} \times \qty{25}{m} \times 0.9004 = \qty{220.7}{m^2/s^2}$, so $v = \qty{14.86}{m/s}$, which is $\qty{53.5}{km/h}$. At this speed the force of the track is at right angles to its surface, and no friction is needed, as on the banked curve of @eq:banked-curve.

(b) $v = \qty{40}{km/h} = \qty{11.11}{m/s}$ and $v^2 = \qty{123.5}{m^2/s^2}$. Then $\tan\phi = \qty{123.5}{m^2/s^2}/(\const{g} \times \qty{25}{m}) = 0.504$, and $\phi = 26.7°$. @eq:bik-lean holds on the banked track too, because it uses only the total force of the ground, which must point along the bicycle to the centre of mass.

(c) The force of the track points along the bicycle, $26.7°$ from the vertical. The line at right angles to the track is $42°$ from the vertical, on the same side. The force is turned from that line toward the outer and upper edge of the track, so its part along the surface, the friction, points up the slope. Slower than $\qty{53.5}{km/h}$, the bicycle would slide down the bank without friction.
:::

::: answer exr:bik-rider-lean
(a) See the hint. (b) $\phi_\mathrm{b} = 36.4°$. (c) About $12°$, in the other direction.
:::

::: hint exr:bik-rider-lean
(a) Write the horizontal distance of the combined centre of mass from the contact line, and its height, as means of the two bodies weighted by their masses. (b) Multiply out and use the formula for $\sin(a - b)$ to get $m_\mathrm{b}h_\mathrm{b}\sin(\phi_\mathrm{b} - \phi) = m_\mathrm{r}h_\mathrm{r}\sin(\phi - \phi_\mathrm{r})$. Here $m_\mathrm{r}h_\mathrm{r}/(m_\mathrm{b}h_\mathrm{b}) = 81.6/6.6 = 12.36$ and $\sin 1.5° = 0.02618$. (c) For small differences, $\sin x \approx x$.
:::

::: answer exr:bik-wide-tyre
(a) See the hint. (b) $0.40°$ more, $17.9°$. (c) $52.2°$.
:::

::: hint exr:bik-wide-tyre
(a) The centre of the cross section is at the height $\rho$ above the contact point. The centre of mass is at the distance $h - \rho$ from it along the plane of the wheel, so it is $(h - \rho)\sin\phi_\mathrm{w}$ to the side of the contact point and $\rho + (h - \rho)\cos\phi_\mathrm{w}$ above it. Set the ratio equal to $\tan\phi$ and use the formula for $\sin(a - b)$. (b) $\sin 17.5° = 0.3007$. (c) $\sin 45° = 0.7071$.
:::

::: answer exr:bik-trail-mtb
(a) $c_\mathrm{n} = \qty{106.5}{mm}$, $c = \qty{116.6}{mm}$. (b) The mountain bike, with about twice the torque.
:::

::: solution exr:bik-trail-mtb
(a) $r\cos\theta = \qty{370}{mm} \times 0.4067 = \qty{150.5}{mm}$. By @eq:bik-normal-trail, $c_\mathrm{n} = \qty{150.5}{mm} - \qty{44}{mm} = \qty{106.5}{mm}$, and by @eq:bik-trail, $c = \qty{106.5}{mm}/\sin 66° = \qty{106.5}{mm}/0.9135 = \qty{116.6}{mm}$.

(b) By @eq:bik-steer-torque the torque at a given lean and load is in proportion to $c_\mathrm{n}$. The ratio is $106.5/54.4 = 1.96$, so the mountain bike steers itself into a lean with about twice the torque. Its small head angle and its large wheel give it a long trail, which makes it hold its line on rough ground.
:::

::: answer exr:bik-trolley
(a) The contact is behind the pivot, so a sideways force on it turns the wheel until it rolls behind the pivot. (b) They swing round by half a turn, to trail again. (c) They set the direction of the trolley, as the back wheel of a bicycle does.
:::

::: solution exr:bik-trolley
(a) The axle is behind the pivot, so the contact point is behind it too: the caster has a positive trail. When the wheel does not point along the motion, the ground pushes the contact point to the side. This force acts behind the pivot, so it turns the wheel until it rolls along the motion, behind the pivot, as in @sec:bik-steering-geometry.

(b) When the trolley moves backwards, the contact point is ahead of the pivot in the direction of the motion: the trail is negative. Now a small sideways force turns the wheel farther from the motion, not back to it. The wheel swings round by half a turn, until its contact point is again behind the pivot.

(c) A trolley with four free casters has no direction: a sideways push moves it to the side. The fixed back wheels, like the back wheel of a bicycle, can roll only along their planes, so the trolley turns about a point on the line of their axles.
:::

::: answer exr:bik-trail-rate
(a) See the solution. (b) $\qty{-6.24}{mm}$ for each degree, $\qty{-1.046}{mm}$ for each millimetre. (c) $6.24/1.046 = 5.97$, about $\qty{6}{mm}$.
:::

::: solution exr:bik-trail-rate
(a) Write @eq:bik-trail as $c = r\cos\theta/\sin\theta - d/\sin\theta$. Then
$$ \frac{\mathrm{d}c}{\mathrm{d}\theta} = -\frac{r}{\sin^2\theta} + \frac{d\cos\theta}{\sin^2\theta} = -\frac{r - d\cos\theta}{\sin^2\theta} , $$
and the offset appears only in $-d/\sin\theta$, so $\mathrm{d}c/\mathrm{d}d = -1/\sin\theta$.

(b) At $73°$, $r - d\cos\theta = \qty{340}{mm} - \qty{45}{mm} \times 0.2924 = \qty{326.8}{mm}$ and $\sin^2\theta = 0.9145$. So $\mathrm{d}c/\mathrm{d}\theta = -\qty{326.8}{mm}/0.9145 = \qty{-357.4}{mm}$ for each radian, and one degree is $\pi/180 = 0.01745$ rad, so the trail changes by $\qty{-6.24}{mm}$ for each degree. For the offset, $-1/0.9563 = -1.046$: each millimetre of offset takes $\qty{1.046}{mm}$ from the trail.

(c) One degree of head angle changes the trail as much as $6.24/1.046 = 5.97$, about 6, millimetres of offset. A larger head angle and a larger offset both make the trail smaller.
:::

::: answer exr:bik-bent-fork
(a) $c_\mathrm{n} = \qty{69.4}{mm}$, $c = \qty{72.6}{mm}$. (b) $\qty{1.90}{N m}$, 28 percent more than $\qty{1.49}{N m}$. (c) The handlebars pull harder into a lean.
:::

::: solution exr:bik-bent-fork
(a) By @eq:bik-normal-trail, $c_\mathrm{n} = \qty{99.4}{mm} - \qty{30}{mm} = \qty{69.4}{mm}$, and by @eq:bik-trail, $c = \qty{69.4}{mm}/0.9563 = \qty{72.6}{mm}$.

(b) $\tau = \qty{314}{N} \times \qty{0.0694}{m} \times \sin 5° = \qty{1.90}{N m}$. The ratio to the straight fork is $1.90/1.49 = 1.28$, the ratio of the normal trails.

(c) When the bicycle leans, the front wheel turns into the lean with more torque, so the steering feels heavier. To steer against the lean, as in a countersteer, the rider must push harder on the bar. The real bend also changes the head angle a little, which we left out.
:::
