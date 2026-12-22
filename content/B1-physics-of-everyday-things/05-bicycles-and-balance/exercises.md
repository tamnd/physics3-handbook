---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $\const{g}$ for the free-fall acceleration unless the problem gives other values. A value marked as a model value is a round number for a model, not a measurement. Angles in the formulas of this chapter are in radians.

## Balance by steering

::: exercise exr:bik-tall-bike (A tall bicycle) {level=1 kind=computation}
A tall bicycle, built with a second frame on top of the first, puts the centre of mass of the rider and the bicycle $\qty{1.8}{m}$ above the ground, a model value. (a) Find the time constant of the fall $T_\mathrm{f}$. (b) How long does the still tall bicycle take to fall from a lean of $2°$ to $30°$? Compare with a bicycle with $h = \qty{1.1}{m}$ and the same start. (c) Use your answer to say why a long broom is easier to balance upright on the hand than a pencil.
:::

::: exercise exr:bik-spread-mass (A body with its mass spread out) {level=2 kind=derivation}
The model of @sec:bik-balance-by-steering puts all the mass at the centre of mass. Give the body of the rider and the bicycle the radius of gyration $k$ about an axis through the centre of mass, parallel to the contact line (@eq:radius-of-gyration). (a) Use the parallel axis theorem, @eq:parallel-axis, to show that the time constant of the fall becomes $T_\mathrm{f} = \sqrt{(h^2 + k^2)/(\const{g}h)}$. (b) Take $h = \qty{1.1}{m}$ and $k = \qty{0.35}{m}$, model values. Find $T_\mathrm{f}$ and the time to fall from $5°$ to $30°$. By what percent does the spread mass slow the fall found in @ex:bik-fall?
:::

::: exercise exr:bik-steer-gain (A rule for the rider) {level=3 kind=derivation}
A rider at the speed $v$ steers in proportion to the lean, $\delta = K\phi$, with a fixed number $K$. (a) Put this rule into @eq:bik-steer-lean and show that the bicycle swings back toward upright only when $K > \const{g}w/v^2$. (b) Take $v = \qty{5.0}{m/s}$ and $w = \qty{1.0}{m}$. Find the smallest $K$. (c) The rider uses twice this $K$, and $h = \qty{1.1}{m}$. Show that the lean swings to both sides of upright, and find the time of one full swing. (d) What happens to the size of the swing in this model? What must a real rider add to the rule?
:::

::: exercise exr:bik-tracks-dir (Which way did it go?) {level=2 kind=data}
@fig:bik-exr-tracks shows two tracks of a bicycle on wet ground, A and B, on a grid of $\qty{0.5}{m}$, and the two straight lines that touch track A at the points P and Q. (a) Which track is the track of the front wheel? Give your reason. (b) Use the rule of the tangent from @sec:bik-balance-by-steering to find which way the bicycle went. (c) Read the wheelbase of the bicycle from the figure.
:::

::: figure fig:bik-exr-tracks {fig=b1-05-exr-tracks width=0.85}
Two tracks of one bicycle on wet ground, seen from above, from a model of the motion. The grid lines are $\qty{0.5}{m}$ apart. The two dashed lines touch track A at the points P and Q and go on to both sides.
:::

## Turning and leaning

::: exercise exr:bik-wet-bend (A wet bend) {level=1 kind=computation}
A bend of a cycle path has the radius $\qty{12}{m}$. On a wet day the coefficient of static friction between the tyres and the path is $0.45$, a model value. (a) What is the largest speed at which a rider can take the bend, in metres per second and in kilometres per hour? (b) What is the lean at this speed? (c) Why is it worse to brake hard in the middle of the bend than before it?
:::

::: exercise exr:bik-countersteer-speed (Countersteering at two speeds) {level=1 kind=estimation}
A rider countersteers by $2° = \qty{0.0349}{rad}$ for $\qty{0.20}{s}$, once at $\qty{10}{km/h}$ and once at $\qty{30}{km/h}$. Take $h = \qty{1.1}{m}$ and $w = \qty{1.0}{m}$, and leave out the term $\const{g}\phi$ of @eq:bik-steer-lean, as at the start of a turn from upright. (a) Estimate the lean after $\qty{0.20}{s}$ at each speed. (b) What does a rider at a low speed have to do to start a turn?
:::

::: exercise exr:bik-velodrome (The bend of a velodrome) {level=2 kind=computation}
The bends of a cycling track are banked. Take a bend of radius $\qty{25}{m}$ banked at $\beta = 42°$, model values (@fig:bik-exr-banked). (a) At what speed does the bicycle stand at right angles to the surface of the track? Give it in kilometres per hour. (b) Find the lean from the vertical at $\qty{40}{km/h}$. (c) At this speed, does the friction on the tyres point up the slope or down it? Explain with the direction of the force of the track.
:::

::: figure fig:bik-exr-banked {fig=b1-05-exr-banked width=0.6}
A rider in the bend of a banked track, seen from behind. The surface of the track makes the angle $\beta$ with the horizontal, and the centre of the bend is to the left. The bicycle leans by $\phi$ from the vertical.
:::

::: exercise exr:bik-rider-lean (Leaning the bicycle more than the body) {level=3 kind=derivation}
On a trail, a rider often leans the bicycle more than the body. Take a bicycle of $m_\mathrm{b} = \qty{12}{kg}$ with its centre of mass $h_\mathrm{b} = \qty{0.55}{m}$ from the contact line along the frame, and a rider of $m_\mathrm{r} = \qty{68}{kg}$ with the centre of mass $h_\mathrm{r} = \qty{1.20}{m}$ from the contact line, all model values (@fig:bik-exr-rider-lean). The bicycle leans by $\phi_\mathrm{b}$ and the line from the contact line to the rider's centre of mass by $\phi_\mathrm{r}$. (a) Show that the combined centre of mass leans by the angle $\phi$ with
$$ \tan\phi = \frac{m_\mathrm{b}h_\mathrm{b}\sin\phi_\mathrm{b} + m_\mathrm{r}h_\mathrm{r}\sin\phi_\mathrm{r}}{m_\mathrm{b}h_\mathrm{b}\cos\phi_\mathrm{b} + m_\mathrm{r}h_\mathrm{r}\cos\phi_\mathrm{r}} . $$
(b) A turn needs $\phi = 17.5°$, as in @ex:bik-lean-20. The rider keeps the body at $\phi_\mathrm{r} = 16°$. Find $\phi_\mathrm{b}$. (c) By about how many degrees does the lean of the bicycle change when the rider changes the lean of the body by $1°$?
:::

::: figure fig:bik-exr-rider-lean {fig=b1-05-exr-rider-lean width=0.55}
A bicycle and its rider in a turn to the left, seen from behind. The bicycle leans by $\phi_\mathrm{b}$, with its centre of mass at $h_\mathrm{b}$ from the contact line. The line to the centre of mass of the rider leans by $\phi_\mathrm{r}$, at the distance $h_\mathrm{r}$.
:::

::: exercise exr:bik-wide-tyre (The lean of a wide tyre) {level=3 kind=derivation}
A tyre has a round cross section of radius $\rho$ (@fig:bik-exr-tyre). Upright, the centre of mass is at the height $h$, in the plane of the wheel. In a lean the tyre rolls on its side, and the contact point stays right below the centre of the cross section. (a) Show that when the wheel leans by $\phi_\mathrm{w}$, the line from the contact point to the centre of mass leans by $\phi$ with $\sin(\phi_\mathrm{w} - \phi) = \rho\sin\phi/(h - \rho)$. (b) For a bicycle with $h = \qty{1.1}{m}$ and $\rho = \qty{25}{mm}$, find how much more than $\phi = 17.5°$ the wheel must lean. (c) A motorcycle has $h = \qty{0.60}{m}$ and $\rho = \qty{90}{mm}$, model values. Find the lean of the wheel when $\phi = 45°$.
:::

::: figure fig:bik-exr-tyre {fig=b1-05-exr-tyre width=0.55}
A wheel with a round tyre, seen from behind, leaning by $\phi_\mathrm{w}$. The cross section of the tyre has the radius $\rho$ and its centre C. The contact point is right below C, so it lies to the inner side of the plane of the wheel. The line from the contact point to the centre of mass leans by $\phi$.
:::

## Steering geometry

::: exercise exr:bik-trail-mtb (The trail of a mountain bike) {level=1 kind=computation}
A mountain bike has the head angle $66°$, a fork offset of $\qty{44}{mm}$ and a front wheel with the tyre of radius $\qty{0.37}{m}$. (a) Find its normal trail and its trail. (b) Compare with the road bicycle of @ex:bik-trail. Which bicycle steers itself into a lean with the larger torque, for the same load on the front wheel?
:::

::: exercise exr:bik-trolley (The wheels of a shopping trolley) {level=1 kind=context}
The front wheels of a shopping trolley turn freely about a vertical pivot, and each axle is some centimetres behind its pivot. (a) Use the idea of trail to explain why each wheel turns to roll behind its pivot when you push the trolley. (b) You stop and pull the trolley backwards. What do the wheels do, and why? (c) Why are the back wheels of the trolley fixed?
:::

::: exercise exr:bik-trail-rate (How fast the trail changes) {level=2 kind=derivation}
(a) From @eq:bik-trail, show that
$$ \frac{\mathrm{d}c}{\mathrm{d}\theta} = -\frac{r - d\cos\theta}{\sin^2\theta} , \qquad \frac{\mathrm{d}c}{\mathrm{d}d} = -\frac{1}{\sin\theta} . $$
(b) For the road bicycle of @ex:bik-trail, find the change of the trail for each degree of the head angle and for each millimetre of the offset. (c) Check the statement of @sec:bik-steering-geometry that one degree of head angle does about as much as $\qty{6}{mm}$ of offset.
:::

::: exercise exr:bik-bent-fork (A bent fork) {level=2 kind=computation}
After a crash into a wall, the fork of the road bicycle of @ex:bik-trail is bent back, and the offset falls from $\qty{45}{mm}$ to $\qty{30}{mm}$ (@fig:bik-exr-fork). Take the head angle and the wheel to be the same. (a) Find the new normal trail and trail. (b) Find the steer torque of @eq:bik-steer-torque at a lean of $5°$, with $F_\mathrm{N,F} = \qty{314}{N}$, and compare with the straight fork. (c) What does the rider notice?
:::

::: figure fig:bik-exr-fork {fig=b1-05-exr-fork width=0.85}
The front of a road bicycle from the side, with the front of the bicycle to the right. (a) The straight fork holds the axle at the offset $\qty{45}{mm}$ from the steering axis. (b) After the crash, the bent fork holds it at $\qty{30}{mm}$, and the contact point of the wheel is farther behind the place where the axis meets the ground. Not to scale: the head angle is drawn smaller and the offsets larger.
:::
