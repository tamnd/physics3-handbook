---
title: The rocket equation
---

A rocket in space has nothing to push against. It pushes on its own exhaust. The engine throws hot gas backward at a high speed, and the gas pushes the rocket forward by the third law. The total momentum of the rocket and its gas stays the same, so the rocket gains the momentum that the gas carries back. This section finds how fast a rocket can go, and tests the answer on the first stage of the Saturn V that launched Apollo 11.

## Thrust

Let a rocket of mass $m$ move with speed $v$ along a line, and let its engine throw out gas at the speed $u$ relative to the rocket. This $u$ is the exhaust speed. @fig:rocket-derivation shows the rocket and its gas at $t$ and at $t + \mathrm{d}t$.

::: figure fig:rocket-derivation {fig=m1-05-rocket-derivation width=1}
The rocket at time $t$ (top), with mass $m$ and speed $v$. At time $t + \mathrm{d}t$ (bottom) the rocket has mass $m + \mathrm{d}m$ and speed $v + \mathrm{d}v$, and the gas that it threw out, of mass $-\mathrm{d}m$, moves at $v - u$. Here $\mathrm{d}m < 0$. The dashed boundary holds the same particles in both pictures.
:::

The gas leaves with the velocity $w = v - u$, so $w - v = -u$. Put this in @eq:changing-mass:
$$ m\frac{\mathrm{d}v}{\mathrm{d}t} = F_\text{ext} - u\frac{\mathrm{d}m}{\mathrm{d}t}. $$ {#eq:rocket-motion}
The mass falls, so $\mathrm{d}m/\mathrm{d}t < 0$, and the last term is positive. It acts on the rocket like a forward force. This term is the **thrust** of the engine, $F_\text{thrust} = u\,\lvert\mathrm{d}m/\mathrm{d}t\rvert$: the exhaust speed times the mass that the engine throws out each second. A fast exhaust and a large flow of mass both give a large thrust.

The first stage of the Saturn V had five F-1 engines that burned kerosene in liquid oxygen. The report gives their performance in flight, reduced to standard conditions at sea level: each engine threw out $2.59\ \mathrm{t}$ of gas each second at $u = 2.59\ \mathrm{km/s}$, for a thrust of $6.72\ \mathrm{MN}$ [@msfc1969, Table 5-1]. The five engines gave $33.6\ \mathrm{MN}$. At liftoff the vehicle had a mass of $2.90 \times 10^6\ \mathrm{kg}$ and a weight of $28.4\ \mathrm{MN}$. At the first motion the accelerometers on board measured $10.47\ \mathrm{m/s^2}$ [@msfc1969, Table 4-1]. An accelerometer does not feel gravity, so this is the push on the rocket divided by its mass: $(10.47\ \mathrm{m/s^2})(2.90 \times 10^6\ \mathrm{kg}) = 30.4\ \mathrm{MN}$, only 7 percent more than the weight. The rocket rose slowly at first, with an acceleration of about $0.7\ \mathrm{m/s^2}$.

## The rocket equation

In free space, far from all other bodies, there is no external force.

::: derivation der:rocket-equation (The rocket equation)
A rocket with no external force throws out gas at a constant exhaust speed $u$. While its mass falls from $m_0$ to $m_1$, its speed grows by
$$ \Delta v = u \ln\frac{m_0}{m_1}. $$ {#eq:rocket}
:::

::: proof
With $F_\text{ext} = 0$, @eq:rocket-motion gives $m\,\mathrm{d}v = -u\,\mathrm{d}m$, so $\mathrm{d}v = -u\,\mathrm{d}m/m$. The speed is a function of the mass. Integrate from the mass $m_0$ to the mass $m_1$: $v_1 - v_0 = -u\,(\ln m_1 - \ln m_0) = u\ln(m_0/m_1)$.
:::

This is the **rocket equation**. Konstantin Tsiolkovsky published it in 1903, in a paper on travel to space with rockets [@tsiolkovsky1965]. The ratio $m_0/m_1$ of the mass at the start to the mass at the end is the mass ratio. Three things stand out. First, the time does not appear: a fast burn and a slow burn give the same $\Delta v$. Second, the final speed can be larger than $u$. The gas then moves forward in our frame, but it still moves backward relative to the rocket. Third, the speed grows only with the logarithm of the mass ratio. Each extra $u$ of speed costs a factor $e \approx 2.7$ in the mass ratio.

::: example ex:stage-dv (The speed of one stage)
A stage burns kerosene with $u = 2.6\ \mathrm{km/s}$, and three quarters of its mass at the start is fuel and oxygen, so the mass ratio is 4. By @eq:rocket, in free space it gains $\Delta v = (2.6\ \mathrm{km/s})\ln 4 = 3.6\ \mathrm{km/s}$. A low orbit needs $7.8\ \mathrm{km/s}$, which is $3.0\,u$ and needs a mass ratio of $e^{3.0} = 20$. Then 95 percent of the rocket is fuel, and the tanks, the engines and the payload share the other 5 percent. No single stage of this kind can reach orbit.
:::

@fig:rocket-dv-vs-mass-ratio plots @eq:rocket on a log scale of the mass ratio, where it is a straight line.

::: figure fig:rocket-dv-vs-mass-ratio {fig=m1-05-rocket-dv-vs-mass-ratio interactive=rocket-dv-vs-mass-ratio width=1}
The final speed against the ratio of the start mass to the payload, on a log scale, for $u = 2.6\ \mathrm{km/s}$. The dashed line is @eq:rocket for a rocket with no tanks or engines. The solid curves are for one, two and three equal stages, each with a tenth of its mass in tanks and engines. One stage can never pass $u\ln 10 = 6.0\ \mathrm{km/s}$. Stages reach the speed of a low orbit. In the moving figure you set $u$, the mass ratio and the number of stages.
:::

## Gravity and drag

A rocket that leaves the ground feels its weight $m g$ and the drag of the air $F_D$. For a rocket that rises straight up, @eq:rocket-motion becomes
$$ m\frac{\mathrm{d}v}{\mathrm{d}t} = u\left\lvert\frac{\mathrm{d}m}{\mathrm{d}t}\right\rvert - m g - F_D. $$
The rocket rises only when the thrust is larger than the weight. Leave out the drag, and let the engine burn for a time $t_b$. The weight takes away $g\,\mathrm{d}t$ of speed in each $\mathrm{d}t$, so the rocket ends with
$$ \Delta v = u\ln\frac{m_0}{m_1} - g\,t_b. $$ {#eq:rocket-gravity}
@exr:rocket-gravity asks you to derive this. The term $g\,t_b$ is the gravity loss. It grows with the burn time, so a rocket burns its fuel fast. A real rocket turns from the vertical toward the horizontal as it climbs. Then only the part of the weight along the path slows it, and the loss is smaller than $g\,t_b$. The drag takes speed mostly in the first two minutes, while the air is thick. For a large rocket it costs much less than gravity.

## Stages

A rocket that has burned half of its fuel still carries the empty half of its tanks. A stage drops its tanks and engines when it is empty, and the next stage starts with less dead mass. @fig:staging compares one stage with two.

::: figure fig:staging {fig=m1-05-staging width=1}
One stage against two, with the same fuel and $u = 2.6\ \mathrm{km/s}$. A payload of $1\ \mathrm{t}$ rides on $20\ \mathrm{t}$ of rocket, and a tenth of each stage is tanks and engines. Top: one stage burns from $21\ \mathrm{t}$ to $3\ \mathrm{t}$, a mass ratio of 7, and reaches $5.06\ \mathrm{km/s}$. Bottom: a first stage of $15\ \mathrm{t}$ burns from $21\ \mathrm{t}$ to $7.5\ \mathrm{t}$ and drops $1.5\ \mathrm{t}$; the second stage burns from $6\ \mathrm{t}$ to $1.5\ \mathrm{t}$. The two mass ratios are 2.8 and 4, and the rocket reaches $6.28\ \mathrm{km/s}$.
:::

The two stages of @fig:staging use the same fuel and the same engines as the single stage. They reach $1.2\ \mathrm{km/s}$ more, because the second stage does not push the empty tanks of the first. Each stage adds its own term $u\ln(m_0/m_1)$, and the final speed is the sum. The Saturn V had three stages. Its second and third stages burned liquid hydrogen, whose exhaust is faster.

## The first stage of the Saturn V

How well does @eq:rocket describe a real rocket? The flight evaluation report of AS-506, the Saturn V of Apollo 11, gives the mass of the vehicle and its speed at each event of the flight [@msfc1969]. The first stage burned from liftoff, at range time $0.3\ \mathrm{s}$, to the cutoff of its last four engines at $161.6\ \mathrm{s}$. In that time the mass fell from $2\,899\,008\ \mathrm{kg}$ to $827\,292\ \mathrm{kg}$ [@msfc1969, Table 20-1]. The mass ratio is 3.504, and its logarithm is 1.254. With the mean exhaust speed of the five F-1 engines, $u = 2.594\ \mathrm{km/s}$, @eq:rocket gives $\Delta v = 3.25\ \mathrm{km/s}$.

The report gives the speed in its space-fixed frame: the origin is at the centre of the Earth, and the axes keep their directions among the stars while the Earth turns. For a flight of a few minutes this frame is inertial. In it the pad already moves east at $408\ \mathrm{m/s}$ at liftoff, with the rotation of the Earth at the latitude of $28.6^\circ$. At the cutoff the speed was $2764.1\ \mathrm{m/s}$ [@msfc1969, Table 4-2]. So the speed grew by $2.36\ \mathrm{km/s}$, not $3.25\ \mathrm{km/s}$. @eq:rocket is a statement about the change of the velocity, a vector. The rocket starts with the velocity of the pad, due east, and at the cutoff it moves $19.1^\circ$ above the horizontal, on a heading $75.4^\circ$ east of north. These two velocities are not parallel, so the size of the change of velocity, $2.40\ \mathrm{km/s}$, is a little more than the growth of the speed. We compare speeds, as the report does; the vectors would make the loss that we find below about $0.04\ \mathrm{km/s}$ smaller. @fig:saturn-v-stage1 compares the model with the record.

::: figure fig:saturn-v-stage1 {fig=m1-05-saturn-v-stage1 width=1}
The first stage of AS-506. Left: the mass of the vehicle against time, from the report, with bars of 0.5 percent, the largest difference between the actual and the predicted mass that the report gives. Right: the speed in the space-fixed frame. The points are from the report; their bars show the difference between the actual and the predicted speed, because the report gives no uncertainties. The upper curve is the rocket equation from the mass record with $u = 2.594\ \mathrm{km/s}$. The lower curve subtracts the full gravity loss $g t$ of a vertical climb, with $g = 9.81\ \mathrm{m/s^2}$. The record lies between the two.
:::

About $0.9\ \mathrm{km/s}$ of the ideal speed, 28 percent, is lost. Most of it goes to gravity. The full loss $g t$ of a vertical climb, with $g = 9.81\ \mathrm{m/s^2}$, would be $1.58\ \mathrm{km/s}$. The true gravity loss is smaller, for two reasons. The rocket tilts over, and at the cutoff its path rises at only $19^\circ$ above the horizontal; only the part of the weight along the path slows it. And $g$ falls with height: at $66\ \mathrm{km}$ it is 2 percent smaller. So $g t$ is an upper bound. The drag takes the rest. The record lies between the two curves of @fig:saturn-v-stage1, as the model says it must. @lab:saturn-v takes you through the whole record.
