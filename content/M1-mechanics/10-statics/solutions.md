---
title: Solutions
---

## Check yourself

::: answer chk:statics-ready
1. $\tau = rF = \qty{0.25}{m} \times \qty{20}{N} = \qty{5.0}{N m}$.
2. $F_{f,s,\max} = \mu_s mg = 0.50 \times \qty{12}{kg} \times \const{g} = \qty{59}{N}$ (\qty{58.9}{N}).
3. $x_\mathrm{cm} = (2.0 \times 0 + 3.0 \times 1.0)/\qty{5.0}{m} = \qty{0.60}{m}$.
4. Unstable. $U'(0) = 0$ and $U''(0) = -U_0/b^2 < 0$, so $x = 0$ is a maximum of $U$.
5. Add the two equations: $3a = 6$, so $a = 2$ and $b = 3$.
:::

::: answer chk:equilibrium
1. No. The forces can add to zero and still give a torque. Push a ruler of length $\ell$ at a right angle with $2F$ at one end, and pull it back with $F$ at its middle and $F$ at its other end. The forces add to zero, but their torques about the first end add to $\tfrac12 F\ell + F\ell = \tfrac32 F\ell$, so the ruler starts to turn.
2. $H_x$ and $H_y$ act at the hinge, so their lever arm about the hinge is zero. The horizontal part of the tension acts along the rod, on a line through the hinge, so its lever arm is zero too.
3. About the origin, $\tau_z = xF_y - yF_x = 3 \times 10 - 4 \times 0 = \qty{30}{N m}$. About $(3, 0)\ \mathrm{m}$ the position of the point of action is $(0, 4)\ \mathrm{m}$, so $\tau_z = 0 \times 10 - 4 \times 0 = 0$: the line of the force goes through that point.
4. $W/2$ each. The beam and its supports are symmetric about the middle, so nothing can make one support carry more than the other. The property is that the centre of gravity of a uniform beam is at its middle.
:::

::: answer chk:centre-of-gravity
1. At the centre of the ring, where there is no material. Take an L of two equal rods of length $\ell$ that meet at a corner. Its centre of gravity is at the middle of the line between the midpoints of the two rods, a distance $\ell/4$ from each rod, again outside the material.
2. On a free pin the card turns until the net torque about the pin is zero, which puts the centre of gravity on the vertical through the pin. If the pin held the card, the pin could give a torque, and the card could hang in any position.
3. The scale at the head end. The arms move toward the head, so the centre of gravity of the person moves toward the head end, and that support carries more of the weight.
4. Yes, to a good approximation. The field of the Moon changes by a negligible amount across a body of a few metres. So the field is uniform over the body, and in a uniform field the two points are the same.
:::

::: answer chk:levers-and-beams
1. $\qty{1.0}{m}$ from the pivot, on the other side: $30 \times x = 20 \times 1.5$, so $x = \qty{1.0}{m}$.
2. It does not change. The muscle, the joint force, the weight of the forearm and the load are all vertical, so each lever arm is the horizontal distance from the elbow. At $30^\circ$ below the level each of these distances is $\cos 30^\circ$ times the one for the level forearm, and $\cos 30^\circ$ cancels from the torque equation.
3. With the person above $B$, the person has no lever arm about $B$. The torques about $B$ give $F_A \times \qty{2.50}{m} = \qty{30}{kg} \times \const{g} \times \qty{1.00}{m}$, so $F_A = \qty{118}{N}$ and $F_B = \qty{883}{N} - \qty{118}{N} = \qty{765}{N}$.
4. No, it is statically indeterminate. For vertical loads on a straight shelf there are two equations, the vertical forces and the torques about one point, and three unknown forces of the brackets.
:::

::: answer chk:ladder
1. $45^\circ$. With $\mu_w = 0$, @eq:ladder-slip gives $\tan\theta_\text{min} = 1/(2 \times 0.50) = 1$.
2. Each force in the equations is in proportion to $mg$: the weight, and through the force equations the normal forces and the frictions too. So $m$ divides out of the torque equation, and so does $\ell$, because each lever arm is in proportion to $\ell$.
3. Yes, by a small margin. With $M = \qty{20}{kg}$ at $s = 1$, @eq:ladder-climber gives $\mu_\text{need} = (6 + 20) \times 0.364/32 = 0.296$, a little less than $0.30$. With almost no margin, a small error in $\mu_f$ makes the ladder slip.
4. Under the new centre of gravity, between the middle of the stick and the hammer. The argument of the text uses only the distances from the centre of gravity, so the fingers close in on it wherever it is.
:::

::: answer chk:stability
1. On its flat end it is stable: a tilt lifts its centre of gravity. On its side it is neutral: it rolls, and its centre of gravity stays at one height. On its point it is unstable: a tilt lowers its centre of gravity.
2. $\tan\phi_\text{tip} = 0.30/0.90$, so $\phi_\text{tip} = 18^\circ$ ($18.4^\circ$). It does not change: sand that fills the box evenly keeps the centre of gravity at the centre, and the angle depends on the shape only.
3. The feet apart give the larger base of support. When the bus speeds up, slows down or turns, the vertical through your centre of gravity moves in the frame of the bus, and a wider base keeps it inside for a larger push.
4. $\tfrac{\ell}{2}(1 + \tfrac12 + \tfrac13 + \tfrac14 + \tfrac15) = \tfrac{\ell}{2} \times 2.283 = 1.14\,\ell$.
:::

## Problems

::: answer exr:seesaw
(a) $\qty{1.4}{m}$ (\qty{1.41}{m}) from the pivot, on the other side. (b) $\qty{7.1e2}{N}$ (\qty{706}{N}), up.
:::

::: solution exr:seesaw
(a) The plank is uniform and its pivot is at its middle, so its weight has no lever arm. The torques about the pivot give $\qty{32}{kg} \times g \times x = \qty{30}{kg} \times g \times \qty{1.5}{m}$, so $x = \qty{1.41}{m}$. The value of $g$ cancels.

(b) The force equation gives the pivot: $F = (\qty{30}{kg} + \qty{32}{kg} + \qty{10}{kg}) \times \const{g} = \qty{706}{N}$, up. It carries the weight of the two children and of the plank.
:::

::: answer exr:door-hinges
(a) $\qty{66}{N}$ each: the upper hinge pulls the door toward the frame, the lower hinge pushes it away. (b) Only their sum, $\qty{235}{N}$; with the assumption of equal shares, $\qty{118}{N}$ each.
:::

::: solution exr:door-hinges
(a) Take the torques about the lower hinge, so that both forces of that hinge drop out. The weight $\qty{24}{kg} \times \const{g} = \qty{235}{N}$ acts $\qty{0.45}{m}$ from the line of the hinges and tends to turn the door away from the frame at the top. The horizontal force $F$ of the upper hinge has the lever arm $\qty{1.60}{m}$: $F \times \qty{1.60}{m} = \qty{235.4}{N} \times \qty{0.45}{m}$, so $F = \qty{66}{N}$ (\qty{66.2}{N}). The upper hinge must pull the top of the door toward the frame. The horizontal forces add to zero, so the lower hinge pushes the bottom of the door away from the frame with $\qty{66}{N}$. The screws of the upper hinge are in tension, and you see this when an old door sags.

(b) The vertical forces of the two hinges have no lever arm about the line of the hinges and add up to $\qty{235}{N}$, but no equation of equilibrium gives the share of each. The door is statically indeterminate for vertical forces. The share depends on how well each hinge fits. If you assume that both hinges carry the same, each carries $\qty{118}{N}$.
:::

::: answer exr:l-bracket
(a) $\qty{13.6}{cm}$ from each outer edge, on the diagonal through the outer corner. (b) No: it is in the empty corner of the L. (c) Along that diagonal, at $45^\circ$ to each arm.
:::

::: solution exr:l-bracket
(a) Put the outer corner at the origin, with the arms along the axes. Cut the L into two rectangles. The first is $\qty{40}{cm} \times \qty{10}{cm}$ along the $x$ axis, with the area $\qty{400}{cm^2}$ and its centre at $(20, 5)\ \mathrm{cm}$. The second is $\qty{10}{cm} \times \qty{30}{cm}$ along the $y$ axis, with the area $\qty{300}{cm^2}$ and its centre at $(5, 25)\ \mathrm{cm}$. The plate is uniform, so the mass of each part is in proportion to its area:
$$ x_\mathrm{cg} = \frac{400 \times 20 + 300 \times 5}{700}\ \mathrm{cm} = \qty{13.6}{cm} , \qquad y_\mathrm{cg} = \frac{400 \times 5 + 300 \times 25}{700}\ \mathrm{cm} = \qty{13.6}{cm} . $$
The two values are equal, as the symmetry of the L about its diagonal needs.

(b) The steel fills only $x < \qty{10}{cm}$ or $y < \qty{10}{cm}$. The point $(13.6, 13.6)\ \mathrm{cm}$ is in neither, so it is in the empty inner corner.

(c) The plumb line from the corner passes through the centre of gravity, so it falls along the diagonal $y = x$, the line of symmetry of the L.
:::

::: answer exr:stool
$\qty{211}{N}$ on each of the two legs on the $x$ axis and $\qty{264}{N}$ on the third leg.
:::

::: solution exr:stool
The weight is $\qty{70}{kg} \times \const{g} = \qty{687}{N}$. Take the torques about the $x$ axis, the line through the first two feet. Only the third foot and the weight have a lever arm about it, their $y$ coordinates: $F_3 \times \qty{0.52}{m} = \qty{687}{N} \times \qty{0.20}{m}$, so $F_3 = \qty{264}{N}$. The first two feet and the point under the person are symmetric about the line $x = \qty{0.30}{m}$, and the torques about that line give $F_1 = F_2$. The vertical forces give $F_1 + F_2 = \qty{687}{N} - \qty{264}{N}$, so $F_1 = F_2 = \qty{211}{N}$.

For forces normal to the floor, a body has three equations: the vertical forces and the torques about two horizontal axes. Three legs give three unknowns, and the equations fix them. Four legs give four unknowns, so the stool with four legs is statically indeterminate.
:::

::: answer exr:sign-strut
The tension is $\qty{222}{N}$. The hinge pushes with $\qty{290}{N}$ at $40^\circ$ above the horizontal, away from the wall.
:::

::: solution exr:sign-strut
Take the torques about the hinge. The sign pulls down at the top, $\qty{1.00}{m}$ out, and the weight of the strut acts at its middle, $\qty{0.50}{m}$ out. The cable pulls horizontally toward the wall at the top, $\qty{0.75}{m}$ above the hinge:
$$ F_T \times \qty{0.75}{m} = \qty{15}{kg} \times \const{g} \times \qty{1.00}{m} + \qty{4.0}{kg} \times \const{g} \times \qty{0.50}{m} = \qty{166.8}{N m} , $$
so $F_T = \qty{222}{N}$. The horizontal forces give the hinge a push of $\qty{222}{N}$ away from the wall. The vertical forces give it a push of $(\qty{15}{kg} + \qty{4.0}{kg}) \times \const{g} = \qty{186}{N}$ up. Together these are $\sqrt{(\qty{222}{N})^2 + (\qty{186}{N})^2} = \qty{290}{N}$, at $\arctan(186/222) = 40^\circ$ above the horizontal.

The hinge force is not along the strut, which makes $\arctan(0.75/1.00) = 37^\circ$ with the horizontal. A strut with weight is not a member of a truss: the weight acts between its ends, so the forces at its ends need not lie along it.
:::

::: answer exr:tower-crane
(a) $\qty{589}{kN m}$, toward the counterweight. (b) $\qty{3.0}{t}$ at $\qty{40}{m}$, $\qty{6.0}{t}$ at $\qty{20}{m}$. (c) The largest load falls as the distance grows.
:::

::: solution exr:tower-crane
(a) The counterweight gives $\qty{15}{t} \times g \times \qty{10}{m} = \qty{150}{t m} \times g$ and the jib $\qty{5.0}{t} \times g \times \qty{18}{m} = \qty{90}{t m} \times g$ the other way. The net torque is $\qty{60}{t m} \times g = \qty{6.0e4}{kg m} \times \const{g} = \qty{589}{kN m}$, toward the counterweight.

(b) A load $m$ at the distance $d$ adds the torque $mgd$ on the side of the jib. The net torque toward the jib is $(90 + md - 150)\ \mathrm{t\,m} \times g$, and it must not be larger than $\qty{60}{t m} \times g$. So $md \le \qty{120}{t m}$: $m \le \qty{3.0}{t}$ at $\qty{40}{m}$ and $m \le \qty{6.0}{t}$ at $\qty{20}{m}$.

(c) The limit is on the product $md$, not on $m$. The crane can lift a heavy load near the tower but only a light one at the end of the jib. Real cranes also have a limit from the strength of the hook and the cable, so the table stops rising near the tower.
:::

::: answer exr:knee-squat
About $\qty{1.5}{kN}$, about 2 times your weight.
:::

::: solution exr:knee-squat
Take the torques about the knee for the lower leg and the foot. The floor pushes up on the foot with your weight, $\qty{70}{kg} \times \const{g} = \qty{687}{N}$, on a line $\qty{0.11}{m}$ from the knee. The tendon pulls with the lever arm $\qty{0.05}{m}$:
$$ F_T \times \qty{0.05}{m} \approx \qty{687}{N} \times \qty{0.11}{m} , $$
so $F_T \approx \qty{1.5}{kN}$, $0.11/0.05 = 2.2$ times your weight. The data have one or two significant figures, so say about $\qty{1.5}{kN}$, about twice your weight.

In a low squat the line of the weight moves farther behind the knee, so the lever arm of the load grows while the lever arm of the tendon stays about the same. With a bar of the same mass as your body on the shoulders, the tension doubles again. The joint force, which presses the kneecap on the bone, grows in the same way.
:::

::: answer exr:plank-roof
(a) $\qty{0.13}{m}$ (\qty{12.5}{cm}). (b) Do not do it: fix the plank, or put a heavy weight on its inner end.
:::

::: solution exr:plank-roof
(a) When the plank is about to tip, the roof pushes on it only at the edge. Let the plank stick out by $a$. Take the torques about the edge. The painter, at the outer end, has the lever arm $a$. The centre of gravity of the plank is at its middle, $\qty{1.0}{m}$ from the outer end, so its lever arm on the other side is $(\qty{1.0}{m} - a)$. At the limit, $\qty{70}{kg} \times g \times a = \qty{10}{kg} \times g \times (\qty{1.0}{m} - a)$, so $a = \tfrac{10}{80} \times \qty{1.0}{m} = \qty{0.13}{m}$ (\qty{12.5}{cm}).

(b) A plank that sticks out only $\qty{12.5}{cm}$ is of no use to the painter, and on a longer overhang the plank tips before the painter is $\qty{12.5}{cm}$ past the edge. Fix the inner end to the roof, or put a weight on it. A load of $M$ on the inner end, $\qty{1.0}{m}$ farther from the edge than the centre of gravity of the plank, makes a larger overhang safe. Better still, use a scaffold.
:::

::: answer exr:fridge-tilt
(a) $21^\circ$ ($21.3^\circ$). (b) No. (c) Larger.
:::

::: solution exr:fridge-tilt
(a) The fridge turns about its rear edge. It tips when its centre of gravity is above that edge, at $\tan\phi_\text{tip} = 0.70/1.80$ by @eq:tipping-angle, so $\phi_\text{tip} = 21^\circ$ ($21.3^\circ$).

(b) No. The angle depends on where the centre of gravity is, not on the mass. An empty fridge needs a smaller push to reach $21^\circ$, but it tips at the same angle.

(c) The rear edge is $\qty{0.35}{m}$ to the side of the centre of gravity at any height. With the centre of gravity at the height $y < \qty{0.90}{m}$, $\tan\phi_\text{tip} = \qty{0.35}{m}/y$ is larger, so the tipping angle is larger.
:::

::: answer exr:ladder-person
(a) The wall pushes with $\qty{240}{N}$, the floor with $\qty{883}{N}$ up, and the friction of the floor is $\qty{240}{N}$ toward the wall. (b) $0.27$ (0.272).
:::

::: solution exr:ladder-person
(a) The wall is smooth, so its only force is the normal force $F_w$, horizontal. The vertical forces give $F_N = (\qty{15}{kg} + \qty{75}{kg}) \times \const{g} = \qty{883}{N}$. Take the torques about the foot. The weight of the ladder acts $\qty{2.5}{m}$ along it and the person $\qty{3.0}{m}$, each with the lever arm of its distance times $\cos 65^\circ$. The wall acts $\qty{5.0}{m}$ along the ladder, with the lever arm $\qty{5.0}{m} \times \sin 65^\circ$:
$$ F_w \times 5.0 \sin 65^\circ = (15 \times 2.5 + 75 \times 3.0) \times \const{g} \times \cos 65^\circ , $$
so $F_w = \qty{240}{N}$. The horizontal forces give the friction of the floor, $F_f = F_w = \qty{240}{N}$, toward the wall.

(b) The ladder stays if $F_f \leq \mu_f F_N$, so $\mu_f \geq 240/883 = 0.27$. This is @eq:ladder-climber with $s = 0.60$: $(7.5 + 45) \times \cot 65^\circ/90 = 0.272$.
:::

::: answer exr:crate-tip-or-slide
(a) See the solution. (b) It slides first, at $22^\circ$ ($21.8^\circ$). (c) It tips first, at $27^\circ$ ($26.6^\circ$).
:::

::: solution exr:crate-tip-or-slide
(a) The crate stands square on the ramp, so in the frame of the crate the vertical is turned by $\alpha$. The vertical through the centre of gravity reaches the lower edge of the base when $\tan\alpha = (\qty{0.30}{m})/(\qty{0.60}{m})$, half the width over half the height. This is $b/h$ of @eq:tipping-angle, as for a box tilted by $\alpha$ on a level floor. Past that angle the torque of the weight about the lower edge turns the crate over, and the normal force cannot stop it, because it acts inside the base. So the crate tips at $\alpha = \phi_\text{tip} = \arctan 0.50 = 26.6^\circ$.

(b) A body on a ramp slides when $\tan\alpha > \mu_s$, as in @lab:friction-tilt. With $\mu_s = 0.40$ this happens at $\alpha = \arctan 0.40 = 21.8^\circ$, before the crate reaches $26.6^\circ$. So it slides first.

(c) With $\mu_s = 0.60$ the crate would slide at $31.0^\circ$, but it tips at $26.6^\circ$ first. The rule: the crate tips first if $\mu_s > b/h$, and slides first if $\mu_s < b/h$.
:::

::: answer exr:slip-formula
(a) See the solution. (b) $48^\circ$ ($48.4^\circ$), three degrees less than the $51.3^\circ$ of the uniform ladder.
:::

::: solution exr:slip-formula
(a) The force equations do not change: $F_f = F_w$ and $F_N + F_{f,w} = mg$. At the limit, $F_w = \mu_f F_N$, $F_{f,w} = \mu_w\mu_f F_N$, and $F_N = mg/(1 + \mu_w\mu_f)$. The weight now acts at $c\ell$ along the ladder, so the torques about the foot give
$$ F_w \ell\sin\theta + F_{f,w} \ell\cos\theta = mg\,c\ell\cos\theta . $$
Divide by $\ell\cos\theta$ and put in the forces: $\mu_f F_N(\tan\theta + \mu_w) = c\,mg$. So $\tan\theta + \mu_w = c\,(1 + \mu_w\mu_f)/\mu_f$, which is the result. For $c = \tfrac12$,
$$ \frac{1 + \mu_w\mu_f}{2\mu_f} - \mu_w = \frac{1 + \mu_w\mu_f - 2\mu_w\mu_f}{2\mu_f} = \frac{1 - \mu_w\mu_f}{2\mu_f} , $$
which is @eq:ladder-slip.

(b) With $\mu_w = 0$, $\tan\theta_\text{min} = c/\mu_f = 0.45/0.40 = 1.125$, so $\theta_\text{min} = 48.4^\circ$. A low centre of gravity gives the weight a smaller lever arm about the foot, so the wall must push less, and the floor needs less friction.
:::

::: answer exr:climber-safe-angle
(a) $s_\text{max} = \left(\mu_f(m + M)\tan\theta - \tfrac12 m\right)/M$. (b) $0.52$, $0.66$, $0.87$, then the top at $75^\circ$ and $80^\circ$. (c) $72^\circ$ ($72.2^\circ$). Yes: $76^\circ$ leaves a margin of about $4^\circ$.
:::

::: solution exr:climber-safe-angle
(a) The ladder stays while $\mu_\text{need}(s) \leq \mu_f$. Set them equal in @eq:ladder-climber and solve for $s$:
$$ s_\text{max} = \frac{\mu_f(m + M)\tan\theta - \tfrac12 m}{M} = \frac{27.6\tan\theta - 6}{80} . $$

(b) With $\tan\theta = 1.732$, $2.145$, $2.747$, $3.732$ and $5.671$:

| $\theta$ | $60^\circ$ | $65^\circ$ | $70^\circ$ | $75^\circ$ | $80^\circ$ |
| --- | --- | --- | --- | --- | --- |
| $s_\text{max}$ | $0.52$ | $0.66$ | $0.87$ | $1.21$ | $1.88$ |

A value above 1 means that the painter can reach the top.

(c) Set $s_\text{max} = 1$: $\tan\theta = 86/27.6 = 3.12$, so $\theta = 72.2^\circ$. The rule of four to one gives $76^\circ$, which is safe on this floor, with a margin of about $4^\circ$. On a floor with less friction, such as a wet one, the angle of $72^\circ$ grows, and the margin goes.
:::

::: answer exr:lab-ladder
(a) $0.362$. (b) It is $0.012$ larger, about one combined uncertainty; the end of the stick may grip the paper a little more than its flat face. (c) $54^\circ$ ($54.1^\circ$).
:::

::: solution exr:lab-ladder
(a) @eq:ladder-slip gives $2\mu_f\tan\theta = 1 - \mu_w\mu_f$, so
$$ \mu_f = \frac{1}{2\tan\theta + \mu_w} = \frac{1}{2 \times 1.231 + 0.30} = 0.362 . $$
An error of $0.5^\circ$ in the angle gives an error of about $0.006$ in $\mu_f$.

(b) The difference from $0.35$ is $0.012$. The combined uncertainty is $\sqrt{0.010^2 + 0.006^2} = 0.012$, so the difference is about one combined uncertainty: by itself it is not a clear disagreement. But all three runs of the lab lie on the same side. One explanation is that the end of the stick, with its sharp edge, grips the paper a little more than the flat face that the tilt of the board measures. A test is to measure $\mu_f$ with the stick standing on its end, for example with a small block glued to the end.

(c) With $\mu_w = 0$, $\tan\theta_\text{min} = 1/(2 \times 0.362) = 1.381$, so $\theta_\text{min} = 54.1^\circ$.
:::

::: answer exr:pisa-lead
(a) About $\qty{5.6}{m}$. (b) $\qty{0.21}{m}$; the moment fell by about $\qty{30}{MN m}$, about 9 percent. (c) About 300 years (325 years) at the rate of 1990.
:::

::: solution exr:pisa-lead
(a) The weight of the lead is $\qty{6.00e5}{kg} \times \const{g} = \qty{5.89}{MN}$. A reduction of 10 percent of $\qty{327}{MN m}$ is $\qty{32.7}{MN m}$, so the lead acted at $\qty{32.7}{MN m}/\qty{5.89}{MN} = \qty{5.6}{m}$ north of the centre. This is inside the ring of masonry, which runs from $\qty{2.25}{m}$ to $\qty{9.80}{m}$ from the centre.

(b) $1948$ arc seconds are $1948/3600 = 0.541^\circ$. The centre of gravity, $\qty{22.6}{m}$ up, moved north by $\qty{22.6}{m} \times \sin 0.541^\circ = \qty{0.21}{m}$. The moment fell by $\qty{142}{MN} \times \qty{0.21}{m} = \qty{30}{MN m}$, about 9 percent of $\qty{327}{MN m}$.

(c) $1948/6 = 325$ years at the rate of 1990, so about three centuries.
:::

::: answer exr:ladder-both-ends
(a) See the hint. (b) $72.1^\circ$ with $\mu_w = 0.20$, and $72.2^\circ$ with a smooth wall. (c) The wall friction carries only a small part of the weight, and it acts at a small lever arm about the foot.
:::

::: hint exr:ladder-both-ends
Write the forces at the limit as in @der:ladder-slip: $F_w = \mu_f F_N$, $F_{f,w} = \mu_w\mu_f F_N$ and $F_N(1 + \mu_w\mu_f) = (m + M)g$. The torques about the foot now have the two weights, with the lever arms $\tfrac12 \ell\cos\theta$ and $s\ell\cos\theta$. Divide by $\ell\cos\theta$. For (b), $(6 + 80) \times 1.06/(92 \times 0.30) - 0.20 = 3.103$. For (c), compare $F_{f,w}$ with $(m + M)g$, and the lever arm $\ell\cos\theta$ of $F_{f,w}$ with the lever arm $\ell\sin\theta$ of $F_w$ at $72^\circ$.
:::

::: answer exr:pisa-pressure
(a) $p_0 = \qty{497}{kPa}$. (b) $k = \qty{45.3}{kPa/m}$. (c) $\qty{940}{kPa}$ at the south edge and $\qty{53}{kPa}$ at the north edge, close to the published values.
:::

::: hint exr:pisa-pressure
The force equation is $\int p\,\mathrm{d}A = W$. The term $kx$ adds to zero over the ring, because the ring is symmetric about $x = 0$, so $p_0 = W/A$ with $A = \tfrac{\pi}{4}(D^2 - d^2) = \qty{286}{m^2}$. The torque of the pressure about the centre is $\int x\,p\,\mathrm{d}A = k\int x^2\,\mathrm{d}A$, because the term $p_0 x$ adds to zero; set it equal to $\qty{327}{MN m}$, with $\int x^2\,\mathrm{d}A = \qty{7224}{m^4}$. The edges are at $x = \pm D/2$. The model gives $p_0 \pm \qty{444}{kPa}$. It is close to the published values but not equal to them, because the real soil is not a rigid bed with a straight line of pressure.
:::

::: answer exr:cube-on-cylinder
(a) See the hint. (b) $y''(0) = R - \tfrac12 a$, which is positive for $a < 2R$. (c) Not on the pencil: $a = \qty{2}{cm}$ is larger than the diameter $2R = \qty{8}{mm}$. Yes on the tin: $\qty{2}{cm} < \qty{7}{cm}$.
:::

::: hint exr:cube-on-cylinder
After the turn, the point of contact is at the angle $\phi$ from the top of the cylinder, at $R(\sin\phi, \cos\phi)$. The lower face of the cube is tangent to the cylinder there. The cube rolls without slipping, so the centre of its lower face is at the distance $R\phi$ from the point of contact, along the face, back toward the old top. Then go $\tfrac12 a$ along the normal $(\sin\phi, \cos\phi)$ to the centre of the cube. For (b), expand $\cos\phi \approx 1 - \tfrac12\phi^2$ and $\phi\sin\phi \approx \phi^2$, so $y \approx R + \tfrac12 a + \tfrac12(R - \tfrac12 a)\phi^2$. The height has a minimum at $\phi = 0$ only if $R > \tfrac12 a$.
:::
