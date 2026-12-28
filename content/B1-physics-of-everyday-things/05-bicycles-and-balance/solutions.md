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
3. The vertical force of the ground on the leaning front wheel has a part at right angles to the wheel, out from the lean. It acts at the contact point, the normal trail behind the steering axis. So it turns the front of the wheel to the left, into the lean.
:::

::: answer chk:bik-self-stability
1. $T_\mathrm{w} = 2\pi/\qty{5.877}{s^{-1}} = \qty{1.07}{s}$.
2. The motion falls as $e^{-0.323t}$, so it reaches $1/e$ after $1/\qty{0.323}{s^{-1}} = \qty{3.10}{s}$.
3. The wheel of a still bicycle does not spin, so it has no angular momentum. Even a spinning wheel would only turn the handlebars into the lean, and a turn of the handlebars gives no sideways force at $v = 0$.
:::

::: answer chk:bik-power-and-braking
1. $v = \qty{2.778}{m/s}$, so $F_\mathrm{D} = \tfrac12 \times \qty{0.40}{m^2} \times \qty{1.2}{kg/m^3} \times \qty{7.716}{m^2/s^2} = \qty{1.85}{N}$. Then $P = (\qty{3.92}{N} + \qty{1.85}{N}) \times \qty{2.778}{m/s} = \qty{16.0}{W}$, and the drag takes $1.85/5.77 = 0.32$ of it.
2. The rolling part $C_\mathrm{rr}\,m\const{g}v$ doubles. The drag part stays the same, so the tandem loses more at low speed than at high speed.
3. $a_\mathrm{max} = \const{g} \times \qty{0.4}{m}/\qty{0.7}{m} = \qty{5.61}{m/s^2}$.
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

(b) The frame points along the back track, toward the front wheel. So the tangent drawn forward meets the front track at the same distance $w$ from each point. To the left, the tangents at P and Q both meet track B at the same distance from their points. To the right, the tangent at Q meets track B much closer to Q than the tangent at P does to P. So only the left side gives the same distance at both points, and the bicycle went to the left.

(c) To the left, each tangent meets track B a little more than two grid squares from its point. So the wheelbase is about $2.2 \times \qty{0.5}{m} = \qty{1.1}{m}$.
:::

::: answer exr:bik-wet-bend
(a) $\qty{7.28}{m/s}$, or $\qty{26.2}{km/h}$. (b) $24.2°$. (c) Braking uses a part of the friction along the path, and less is left for the turn.
:::

::: solution exr:bik-wet-bend
(a) By @eq:bik-min-radius with $R_\mathrm{min} = \qty{12}{m}$, $v^2 = \mu_s\const{g}R = 0.45 \times \const{g} \times \qty{12}{m} = \qty{52.97}{m^2/s^2}$, so $v = \qty{7.28}{m/s}$, which is $\qty{26.2}{km/h}$.

(b) At the limit, $\tan\phi = \mu_s = 0.45$ by @eq:bik-lean-limit, so $\phi = 24.2°$.

(c) The friction on a tyre can be at most $\mu_sF_\mathrm{N}$ in all, along the path and across it together. At the limit speed all of it holds the turn, so any braking force makes the tyres slide. A rider who brakes before the bend, on a straight path, can use all the friction to brake. Then all of it is free for the turn.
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
(a) The bicycle stands at right angles to the track when $\phi = \beta$. By @eq:bik-lean, $v^2 = \const{g}R\tan\beta = \const{g} \times \qty{25}{m} \times 0.9004 = \qty{220.8}{m^2/s^2}$, so $v = \qty{14.86}{m/s}$, which is $\qty{53.5}{km/h}$. At this speed the force of the track is at right angles to its surface. No friction is needed, as on the banked curve of @eq:banked-curve.

(b) $v = \qty{40}{km/h} = \qty{11.11}{m/s}$ and $v^2 = \qty{123.5}{m^2/s^2}$. Then $\tan\phi = \qty{123.5}{m^2/s^2}/(\const{g} \times \qty{25}{m}) = 0.504$, and $\phi = 26.7°$. @eq:bik-lean holds on the banked track too. It uses only the total force of the ground, which must point along the bicycle to the centre of mass.

(c) The force of the track points along the bicycle, $26.7°$ from the vertical. The line at right angles to the track is $42°$ from the vertical, on the same side. So the force is turned from that line toward the outer and upper edge of the track. Its part along the surface, the friction, points up the slope. Slower than $\qty{53.5}{km/h}$, the bicycle would slide down the bank without friction.
:::

::: answer exr:bik-rider-lean
(a) See the hint. (b) $\phi_\mathrm{b} = 36.4°$. (c) About $13°$, in the other direction.
:::

::: hint exr:bik-rider-lean
(a) Find the horizontal distance of the combined centre of mass from the contact line, and its height. Each is a mean of the two bodies, weighted by their masses. (b) Multiply out and use the formula for $\sin(a - b)$ to get $m_\mathrm{b}h_\mathrm{b}\sin(\phi_\mathrm{b} - \phi) = m_\mathrm{r}h_\mathrm{r}\sin(\phi - \phi_\mathrm{r})$. Here $m_\mathrm{r}h_\mathrm{r}/(m_\mathrm{b}h_\mathrm{b}) = 81.6/6.6 = 12.36$ and $\sin 1.5° = 0.02618$. (c) Differentiate the equation of (b) with $\phi$ held fixed: $\cos(\phi_\mathrm{b} - \phi)\,\mathrm{d}\phi_\mathrm{b} = -12.36\cos(\phi - \phi_\mathrm{r})\,\mathrm{d}\phi_\mathrm{r}$. The angle $\phi_\mathrm{b} - \phi$ is not small.
:::

::: answer exr:bik-wide-tyre
(a) See the hint. (b) $0.40°$ more, $17.9°$. (c) $52.2°$.
:::

::: hint exr:bik-wide-tyre
(a) The centre of the cross section is at the height $\rho$ above the contact point. The centre of mass is at the distance $h - \rho$ from it along the plane of the wheel. So it is $(h - \rho)\sin\phi_\mathrm{w}$ to the side of the contact point and $\rho + (h - \rho)\cos\phi_\mathrm{w}$ above it. Set the ratio equal to $\tan\phi$ and use the formula for $\sin(a - b)$. (b) $\sin 17.5° = 0.3007$. (c) $\sin 45° = 0.7071$.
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

(c) A trolley with four free casters has no direction: a sideways push moves it to the side. The fixed back wheels, like the back wheel of a bicycle, can roll only along their planes. So the trolley turns about a point on the line of their axles.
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

::: answer exr:bik-weave-6
(a) $\qty{1.07}{s}$ and $\qty{6.41}{m}$. (b) $\qty{1.51}{s}$. (c) $\qty{6.73}{s}$, against $\qty{0.441}{s}$ for the still bicycle, about 15 times slower.
:::

::: solution exr:bik-weave-6
(a) The imaginary part is the angular frequency, so $T_\mathrm{w} = 2\pi/\qty{5.877}{s^{-1}} = \qty{1.069}{s}$. In this time the bicycle rolls $\qty{6.0}{m/s} \times \qty{1.069}{s} = \qty{6.41}{m}$.

(b) The size of the swing goes as $e^{-1.526t}$. It falls to one tenth when $1.526t = \ln 10 = 2.303$, at $t = \qty{1.51}{s}$, less than two swings.

(c) A small lean grows as $e^{0.103t}$ and doubles at $t = \ln 2/\qty{0.103}{s^{-1}} = \qty{6.73}{s}$. The still bicycle has $T_\mathrm{f} = \sqrt{\qty{1.1}{m}/\const{g}} = \qty{0.335}{s}$, so its lean doubles in $\qty{0.335}{s} \times \operatorname{arcosh} 2 = \qty{0.335}{s} \times 1.317 = \qty{0.441}{s}$. The ratio is $6.73/0.441 = 15$. Above the capsize speed the bicycle still falls, but so slowly that a rider corrects it with a small steer.
:::

::: answer exr:bik-still-eigen
(a) See the solution. (b) $h = \qty{1.00}{m}$. (c) $\qty{3.38}{s^{-1}}$. The mass of the bicycle is spread out, and the front of the bicycle turns while it falls.
:::

::: solution exr:bik-still-eigen
(a) With $\phi = \phi_0 e^{\lambda t}$, $\ddot\phi = \lambda^2\phi$. @eq:bik-fall then gives $\lambda^2\phi = (\const{g}/h)\phi$, so $\lambda^2 = \const{g}/h$ and $\lambda = \pm\sqrt{\const{g}/h} = \pm 1/T_\mathrm{f}$. The plus sign is the fall, and the minus sign is a motion that dies out.

(b) $h = \const{g}/\lambda^2 = \const{g}/(\qty{3.13}{s^{-1}})^2 = \qty{1.00}{m}$.

(c) $\sqrt{\const{g}/\qty{0.861}{m}} = \qty{3.38}{s^{-1}}$, larger than $\qty{3.13}{s^{-1}}$. First, the mass is spread out, so the moment of inertia about the contact line is more than $mh^2$, as in @exr:bik-spread-mass. Second, the front of the benchmark bicycle turns about the steering axis while it falls, so the bicycle is not one rigid body. Both make the fall slower than that of a point mass.
:::

::: answer exr:bik-gyro-child
(a) $I \approx \qty{0.032}{kg\,m^2}$, $L = \qty{0.48}{kg\,m^2/s}$. (b) $\qty{0.096}{N m}$, about 8 times less than $\qty{0.8}{N m}$. (c) The gyroscope is not needed to ride.
:::

::: solution exr:bik-gyro-child
(a) With the mass near the rim, $I \approx mr^2 = \qty{0.8}{kg} \times (\qty{0.20}{m})^2 = \qty{0.032}{kg\,m^2}$. The wheel spins at $v/r = (\qty{3}{m/s})/(\qty{0.20}{m}) = \qty{15}{rad/s}$, so $L = \qty{0.032}{kg\,m^2} \times \qty{15}{rad/s} = \qty{0.48}{kg\,m^2/s}$.

(b) $L\dot\phi = \qty{0.48}{kg\,m^2/s} \times \qty{0.2}{rad/s} = \qty{0.096}{N m}$. The ratio is $0.8/0.096 = 8.3$.

(c) A small wheel at a low speed gives almost no gyroscopic torque, but children still keep their balance. They steer the contacts back under the centre of mass, as in @sec:bik-balance-by-steering. So the gyroscope helps a little, but a bicycle can be ridden without it.
:::

::: answer exr:bik-tuck
(a) $\qty{200.1}{W}$. (b) $\qty{34.8}{km/h}$. (c) 9.4 percent.
:::

::: solution exr:bik-tuck
(a) $v = \qty{8.833}{m/s}$, so $F_\mathrm{D} = \tfrac12 \times \qty{0.40}{m^2} \times \qty{1.2}{kg/m^3} \times \qty{78.03}{m^2/s^2} = \qty{18.73}{N}$. Then $P = (\qty{3.92}{N} + \qty{18.73}{N}) \times \qty{8.833}{m/s} = \qty{200.1}{W}$.

(b) In the crouch, $\tfrac12 C_\mathrm{D}A\rho = \qty{0.18}{kg/m}$. At $\qty{34.7}{km/h}$, $v = \qty{9.639}{m/s}$, $F_\mathrm{D} = \qty{16.72}{N}$ and $P = \qty{199.0}{W}$. At $\qty{34.8}{km/h}$, $v = \qty{9.667}{m/s}$, $F_\mathrm{D} = \qty{16.82}{N}$ and $P = \qty{200.5}{W}$. So the speed is $\qty{34.8}{km/h}$ to three figures.

(c) $34.8/31.8 = 1.094$, so the crouch gives 9.4 percent more speed for the same push. To get this gain by pushing harder, @eq:bik-power needs about $\qty{255}{W}$.
:::

::: answer exr:bik-hill
(a) $\qty{31.39}{N}$. (b) $\qty{164.5}{W}$. (c) $0.795$, about four fifths.
:::

::: solution exr:bik-hill
(a) The slope has $\sin\theta = 4/100 = 0.04$, so the part of the weight along the road is $m\const{g}\sin\theta = \qty{80}{kg} \times \const{g} \times 0.04 = \qty{31.39}{N}$.

(b) $v = \qty{15}{km/h} = \qty{4.167}{m/s}$, and the drag is $\tfrac12 \times \qty{0.40}{m^2} \times \qty{1.2}{kg/m^3} \times \qty{17.36}{m^2/s^2} = \qty{4.17}{N}$. The rider pushes against all three forces:
$$ P = (\qty{3.92}{N} + \qty{4.17}{N} + \qty{31.39}{N}) \times \qty{4.167}{m/s} = \qty{164.5}{W} . $$

(c) The lift takes $31.39/39.48 = 0.795$ of the power. On a climb the air hardly matters, and the mass of the rider and the bicycle counts most.
:::

::: answer exr:bik-headwind
(a) $\qty{233.0}{W}$ out, $\qty{40.1}{W}$ back. (b) $\qty{136.6}{W}$, 27 percent more than in still air. (c) The drag grows as the square of the air speed.
:::

::: solution exr:bik-headwind
(a) Out, the air speed is $\qty{25}{km/h} + \qty{15}{km/h} = \qty{40}{km/h} = \qty{11.11}{m/s}$, so $F_\mathrm{D} = \qty{0.24}{kg/m} \times \qty{123.46}{m^2/s^2} = \qty{29.63}{N}$. The rider still moves at $\qty{6.944}{m/s}$ over the road, so $P = (\qty{3.92}{N} + \qty{29.63}{N}) \times \qty{6.944}{m/s} = \qty{233.0}{W}$. Back, the air speed is $\qty{10}{km/h} = \qty{2.778}{m/s}$, so $F_\mathrm{D} = \qty{1.85}{N}$ and $P = (\qty{3.92}{N} + \qty{1.85}{N}) \times \qty{6.944}{m/s} = \qty{40.1}{W}$.

(b) With equal times, the mean power is $(\qty{233.0}{W} + \qty{40.1}{W})/2 = \qty{136.6}{W}$. This is $136.6/107.6 = 1.27$ times the power in still air.

(c) The drag goes as the square of the air speed. The wind adds $\qty{15}{km/h}$ on the way out and takes off $\qty{15}{km/h}$ on the way back, and $40^2 - 25^2 = 975$ is more than $25^2 - 10^2 = 525$. So a wind that blows both ways always costs the rider.
:::

::: answer exr:bik-rear-brake
(a) See the solution. (b) $\qty{2.50}{m/s^2}$, $0.47$ of $a_\mathrm{max}$. (c) The load moves to the front wheel.
:::

::: solution exr:bik-rear-brake
(a) Only the back tyre brakes, so its friction gives all of the deceleration: $ma \le \mu_s F_\mathrm{N,R}$. The friction still acts at the ground, $h$ below the centre of mass, so @eq:bik-rear-load still holds. At the limit
$$ ma = \mu_s\,\frac{m(\const{g}b - ah)}{w} , \qquad a(w + \mu_s h) = \mu_s\const{g}b , \qquad a = \frac{\mu_s\const{g}b}{w + \mu_s h} . $$

(b) $a = 0.8 \times \const{g} \times \qty{0.6}{m}/(\qty{1.0}{m} + 0.8 \times \qty{1.1}{m}) = \qty{4.709}{m/s^2}/1.88 = \qty{2.50}{m/s^2}$. This is $2.50/5.35 = 0.47$ of $a_\mathrm{max}$, less than half.

(c) As the bicycle slows harder, @eq:bik-rear-load gives less load on the back wheel, so the back tyre can give less friction. The harder the rider brakes, the less grip the back wheel has, and it skids.
:::

::: answer exr:bik-lab-weave
(a) $\qty{4.34}{m/s}$, 1 percent above $v_\mathrm{w}$. (b) $\qty{4.51}{m/s}$; the bicycle slows before the swings are measured. (c) $\qty{33.0}{m}$, which fits the record.
:::

::: solution exr:bik-lab-weave
(a) The line through the two points meets $\sigma = 0$ at
$$ v = \qty{3.79}{m/s} + \qty{1.07}{m/s} \times \frac{0.673}{0.673 + 0.641} = \qty{4.34}{m/s} . $$
This is $4.34/4.29 = 1.01$ times the weave speed of the model.

(b) With the release speeds, $v = \qty{4.0}{m/s} + \qty{1.0}{m/s} \times 0.673/1.314 = \qty{4.51}{m/s}$, 5 percent too high. The bicycle slows while it rolls, so it is slower than the release speed when the swings are measured. The speed of the measured swings is the right one to use.

(c) The speed falls from $\qty{5.0}{m/s}$ to $\qty{4.29}{m/s}$ in $(\qty{0.71}{m/s})/(\qty{0.10}{m/s^2}) = \qty{7.1}{s}$. In this time the bicycle rolls $(v_0^2 - v_\mathrm{w}^2)/(2a) = (\qty{25.0}{m^2/s^2} - \qty{18.40}{m^2/s^2})/\qty{0.20}{m/s^2} = \qty{33.0}{m}$. Only then does the weave start to grow, beyond the end of the $\qty{30}{m}$ run. So the record, with no fall in $\qty{30}{m}$, fits.
:::
