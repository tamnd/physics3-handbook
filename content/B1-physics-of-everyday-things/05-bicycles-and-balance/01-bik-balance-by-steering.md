---
title: Balance by steering
---

Hold a bicycle upright, let go, and it falls to one side. Sit on it at a red light without a foot on the ground, and you fall too. Yet the same bicycle stays up when you ride it. What do the turning wheels change? First we find how fast a still bicycle falls. Then we see how a rider stops the fall by steering. On the way, the model answers the first question of the Predict box.

## The bicycle as an upside down pendulum

Look at a bicycle and its rider from behind (@fig:bik-pendulum). The two wheels touch the ground at two points, one behind the other. The line through these two points is the contact line. The bicycle can lean about this line, to the left or to the right, like a pendulum that stands on its head. We call the angle between the bicycle and the vertical the lean angle $\phi$.

::: figure fig:bik-pendulum {fig=b1-05-pendulum width=0.55}
A bicycle and its rider seen from behind, as an upside down pendulum. The contact line runs into the page at the bottom. The centre of mass is at the distance $h$ from it, and the bicycle leans by the angle $\phi$. The weight $m\const{g}$ has the lever arm $h\sin\phi$ about the contact line, so it pulls the bicycle farther over.
:::

How fast does it fall? To find out, we take the simplest model. The bicycle and the rider are one rigid body of mass $m$. All of the mass sits at the centre of mass, at the distance $h$ from the contact line. The bicycle stands still, the handlebars are held straight, and the tyres do not slide to the side. So the bicycle can only turn about the contact line. When it leans by $\phi$, the weight $m\const{g}$ acts at the horizontal distance $h\sin\phi$ from the contact line. Its torque turns the bicycle farther over, and nothing turns it back.

::: derivation der:bik-fall (The fall of a still bicycle)
The torque of the weight about the contact line is $m\const{g}h\sin\phi$ (@eq:torque). With all the mass at the distance $h$, the moment of inertia about the line is $I = mh^2$ (@eq:moment-of-inertia). The bicycle turns about a fixed line, so $\tau = I\alpha$ (@eq:tau-i-alpha) gives
$$ mh^2\,\ddot\phi = m\const{g}h\sin\phi . $$
For a small lean, $\sin\phi \approx \phi$ with $\phi$ in radians, and
$$ \ddot\phi = \frac{\phi}{T_\mathrm{f}^2} , \qquad T_\mathrm{f} = \sqrt{\frac{h}{\const{g}}} . $$ {#eq:bik-fall}
The time $T_\mathrm{f}$ is the time constant of the fall. A bicycle that starts at rest at the lean $\phi_0$ follows
$$ \phi = \phi_0 \cosh\frac{t}{T_\mathrm{f}} , $$
since the second derivative of $\cosh(t/T_\mathrm{f})$ is $\cosh(t/T_\mathrm{f})/T_\mathrm{f}^2$, and at $t = 0$ the lean is $\phi_0$ and the rate of the lean is zero. The lean reaches the angle $\phi_1$ at the time
$$ t_1 = T_\mathrm{f}\,\operatorname{arcosh}\frac{\phi_1}{\phi_0} \approx T_\mathrm{f} \ln\frac{2\phi_1}{\phi_0} , $$ {#eq:bik-fall-time}
where the second form holds when $\phi_1$ is many times $\phi_0$, because then $\cosh x \approx \mathrm{e}^x/2$.
:::

The model has four conditions. The lean is small, the mass is at one point, the bicycle stands still with straight handlebars, and the tyres do not slide. The first condition is weaker than it looks, because the lean does not have to be tiny. At $30°$, $\sin\phi$ is 0.500 and $\phi$ is 0.524 rad, a difference of less than 5 percent.

@eq:bik-fall-time has a surprise in it. The time to fall depends on the start only through a logarithm. A bicycle that starts ten times closer to upright takes only $T_\mathrm{f}\ln 10 = 2.3\,T_\mathrm{f}$ longer to fall. Once the lean is a few times $\phi_0$, it grows by the factor $\mathrm{e}$ in each time $T_\mathrm{f}$. A small lean soon becomes a large one (@fig:bik-fall-time). A still bicycle can never be held upright by luck.

::: example ex:bik-fall (The fall from a lean of 5°)
A rider sits still on a bicycle at a red light, with the feet on the pedals. The centre of mass of the rider and the bicycle is $h = \qty{1.1}{m}$ above the ground, a model value. The bicycle leans by $5°$. How long does it take to reach a lean of $30°$, where the rider can no longer save it? How long does it take from a lean of $1°$?

*Estimate.* $T_\mathrm{f} = \sqrt{1.1/10}\ \unit{s} \approx \qty{0.33}{s}$. The ratio of the angles is 6, and $\ln 12 \approx 2.5$, so the fall takes about $2.5 \times \qty{0.33}{s} \approx \qty{0.8}{s}$.

*Solution.* By @eq:bik-fall,
$$ T_\mathrm{f} = \sqrt{\frac{\qty{1.1}{m}}{\const{g}}} = \qty{0.335}{s} . $$
By @eq:bik-fall-time, from $5°$ to $30°$,
$$ t_1 = \qty{0.335}{s} \times \operatorname{arcosh} 6 = \qty{0.335}{s} \times 2.478 = \qty{0.830}{s} . $$
From $1°$ to $30°$ the ratio is 30, and $t_1 = \qty{0.335}{s} \times \operatorname{arcosh} 30 = \qty{0.335}{s} \times 4.094 = \qty{1.37}{s}$.

*Check.* A start five times closer to upright gave only $\qty{0.54}{s}$ more, and $T_\mathrm{f}\ln 5 = \qty{0.335}{s} \times 1.609 = \qty{0.539}{s}$. A computer that solves the full equation $\ddot\phi = (\const{g}/h)\sin\phi$ step by step gives $\qty{0.832}{s}$ from $5°$ to $30°$. So the small angle model is off by less than one percent here. The same solution gives $\qty{1.22}{s}$ from $5°$ until the bicycle lies flat. So the answer to the Predict box is about one second.
:::

One condition is never true: the rider and the bicycle are not one point. A body with its mass spread out has a larger moment of inertia about the contact line, so it falls a little more slowly. A problem at the end of the chapter finds by how much.

::: figure fig:bik-fall-time {fig=b1-05-fall-time width=0.75}
The lean angle against the time for a still bicycle with $h = \qty{1.1}{m}$, for the start angles $1°$, $2°$ and $5°$. The curves come from the small angle model of @eq:bik-fall-time, and the dashed line marks $30°$. The three curves have nearly the same shape, moved along the time axis: each halving of the start angle adds $T_\mathrm{f}\ln 2 = \qty{0.23}{s}$.
:::

## Steering the wheels under the centre of mass

So how does a rider stop the fall? A rider cannot push on the air. The only sideways forces on the bicycle and the rider come from the ground, at the two contacts. So the rider balances by moving the contacts. When the bicycle leans to the left, the rider steers to the left. The bicycle then runs on a curve to the left, and the contacts move to the left, back under the centre of mass (@fig:bik-contact-line). This is why a rider who starts to fall to one side steers to that side.

::: figure fig:bik-contact-line {fig=b1-05-contact-line width=0.85}
Balance by steering, seen from above (top) and from behind (bottom). (a) The bicycle leans to the left: the centre of mass is to the left of the contact line. (b) The rider steers to the left, and the bicycle runs on a curve to the left. The contact line moves to the left, under the centre of mass. (c) The bicycle is upright again.
:::

To find how much the rider must steer, we need the path first. When the front wheel is turned by a small steer angle $\delta$ from straight ahead, the bicycle runs on a circle. Take the steering axis to be vertical, and let the tyres roll without sliding to the side. Then each wheel moves along its own plane, and the centre of the circle lies where the two axles, drawn out to the side, meet. For a small $\delta$ in radians the radius is
$$ R = \frac{w}{\delta} , $$ {#eq:bik-turn-radius}
where $w$ is the wheelbase, the distance between the two contacts. The contacts then move on the circle at the speed $v$, so they have the sideways acceleration $v^2/R = v^2\delta/w$ (@eq:centripetal-acceleration).

::: derivation der:bik-steer-lean (The lean of a moving bicycle)
Take the frame of reference that moves with the contact line. In this frame the contact line is at rest. Besides its true forces, each body then has the inertial force $-m\mathbf{A}$ (@eq:linear-inertial-force), where $\mathbf{A}$ is the sideways acceleration $v^2\delta/w$ of the contacts. This force acts at the centre of mass, away from the centre of the turn. Measure $\phi$ and $\delta$ as positive to the same side. The weight then has the torque $m\const{g}h\sin\phi$ about the contact line, toward that side. The inertial force has the torque $mAh\cos\phi$ toward the other side. As in @der:bik-fall,
$$ mh^2\,\ddot\phi = m\const{g}h\sin\phi - m\frac{v^2\delta}{w}h\cos\phi . $$
For small angles, $\sin\phi \approx \phi$ and $\cos\phi \approx 1$, and
$$ h\,\ddot\phi = \const{g}\phi - \frac{v^2}{w}\,\delta . $$ {#eq:bik-steer-lean}
:::

@eq:bik-steer-lean shows the choice that the rider has. Its first term is the fall of a still bicycle. The second term is the rider's tool. A steer to the side of the lean, $\delta > 0$ when $\phi > 0$, slows the fall or turns it back. The steer that holds a lean $\phi$ fixed, with $\ddot\phi = 0$, is
$$ \delta = \frac{\const{g}w\phi}{v^2} . $$
Take a wheelbase of $w = \qty{1.0}{m}$, a model value, and a lean of $5° = \qty{0.0873}{rad}$. At $\qty{2.0}{m/s}$, a slow walk beside the bicycle, the steer is $\const{g} \times \qty{1.0}{m} \times 0.0873/(\qty{2.0}{m/s})^2 = \qty{0.214}{rad}$, or $12.3°$. At $\qty{20}{km/h}$, $\qty{5.56}{m/s}$, it is $\qty{0.0277}{rad}$, or $1.59°$. A fast bicycle needs only small turns of the handlebars to stay up, and a slow one needs large ones. At $v = 0$ no steer helps at all. This is why a still bicycle falls and a moving one need not.

To bring the bicycle back to upright, the rider steers a little more than this, so that the second term wins. Then the bicycle turns a little to the side of the lean while it comes up. A rider makes such small corrections all the time, mostly without knowing it.

Like the fall, @eq:bik-steer-lean holds for small angles, with the mass at one point and no sideways sliding. It also takes the steering axis as vertical, and it needs a steer angle that changes slowly. A fast turn of the handlebars swings the rear frame about the rear wheel. That adds a term with the rate of change of $\delta$, which we leave out.

## The two tracks

The corrections leave a mark on wet ground. The back wheel is fixed in the frame, so it always rolls in the direction in which the frame points. The front wheel is ahead of it by about the wheelbase $w$, and it is the wheel that the rider turns. Each correction moves the front contact to the side first, and the back wheel follows later, on a smoother curve. So the front track swings to both sides of the back track and crosses it (@fig:bik-tracks).

::: figure fig:bik-tracks {fig=b1-05-tracks width=0.85}
The two tracks of a bicycle seen from above, from a model of the motion. The back track (solid) is smooth; the front track (dashed) swings farther to each side. At three points of the back track, the tangent drawn forward by the wheelbase $w$ ends on the front track.
:::

The two tracks follow a rule. Draw the tangent to the back track at any point, toward the front of the bicycle, and go along it by the distance $w$. You land on the front track, at the place where the front wheel was at the same time. The rule holds because the frame points along the back track and the front contact is about $w$ ahead along the frame. With a small steer angle, the front contact is nearly on the line of the frame. So the rule is good to a small part of $w$. The rule works only in the forward direction. A tangent drawn the wrong way meets the front track at a distance that changes from point to point, or not at all. So from two tracks on a road you can tell which way the bicycle went.

::: check chk:bik-balance-by-steering
1. A child on a small bicycle has the centre of mass $\qty{0.60}{m}$ above the ground. What is the time constant of the fall? Does a child fall faster or more slowly than an adult?
2. Use @eq:bik-steer-lean to say what a rider at rest can do to stop a fall by steering.
3. At which speed does a rider need twice the steer of $\qty{5.0}{m/s}$ to hold the same lean?
:::
