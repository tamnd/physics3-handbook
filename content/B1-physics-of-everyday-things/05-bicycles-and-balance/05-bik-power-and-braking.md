---
title: Power and braking
---

Why does a ride at $\qty{30}{km/h}$ feel so much harder than a ride at $\qty{20}{km/h}$? On a flat road the rider pushes against two forces, the rolling resistance of the tyres and the drag of the air. We find the power that each one takes and the speed that a rider reaches with a given power. Then we turn to stopping, and find the hardest stop before the bicycle tips over the front wheel.

## Rolling resistance and drag

A tyre flattens where it touches the road, and it springs back as it rolls on. The rubber does not give back all the work of the flattening, so a force acts against the motion. This force is the **rolling resistance**. For a given tyre on a given road it is close to a fixed part of the load,
$$ F_\mathrm{r} = C_\mathrm{rr}\,m\const{g} , $$ {#eq:bik-rolling}
where $C_\mathrm{rr}$ is the coefficient of rolling resistance and $m$ the mass of the rider and the bicycle. It does not depend much on the speed. A narrow tyre pumped hard on smooth asphalt has a small $C_\mathrm{rr}$; a soft wide tyre on gravel has a large one.

The air gives the drag of @eq:drag-quadratic, $F_\mathrm{D} = \frac12 C_\mathrm{D}\rho A v^2$, with $\rho$ the density of the air and $A$ the front area of the rider. For a rider the product $C_\mathrm{D}A$ is measured as one number. On a flat road with no wind, at a steady speed, the rider's push balances the two forces. The power of the rider is then this force times the speed (@eq:power-force-velocity):
$$ P = \left(C_\mathrm{rr}\,m\const{g} + \tfrac12 C_\mathrm{D}A\,\rho\,v^2\right)v . $$ {#eq:bik-power}
The rolling part grows as $v$ and the drag part as $v^3$. @eq:bik-power holds on flat ground in still air. It leaves out the friction in the chain and the bearings, a few percent of $P$.

Take a rider and a road bicycle of $m = \qty{80}{kg}$, with $C_\mathrm{rr} = 0.005$ and $C_\mathrm{D}A = \qty{0.40}{m^2}$ for a rider sitting up, in air of $\rho = \qty{1.2}{kg/m^3}$. These are model values. The rolling resistance is $0.005 \times \qty{80}{kg} \times \const{g} = \qty{3.92}{N}$ at every speed. The drag is $\qty{7.41}{N}$ at $\qty{20}{km/h}$ and $\qty{16.7}{N}$ at $\qty{30}{km/h}$. So above about $\qty{15}{km/h}$ the air takes most of the power (@fig:bik-power).

::: figure fig:bik-power {fig=b1-05-power width=0.8}
The power to ride at a steady speed on a flat road in still air, from @eq:bik-power. The rider and the bicycle have $m = \qty{80}{kg}$, $C_\mathrm{rr} = 0.005$ and $C_\mathrm{D}A = \qty{0.40}{m^2}$, model values. The dashed curves are the rolling part and the drag part. The dotted line at $\qty{100}{W}$ meets the curve at $\qty{24.3}{km/h}$.
:::

::: example ex:bik-power-25 (The power at 25 km/h)
Find the power to ride the model bicycle at $\qty{25}{km/h}$ on a flat road in still air. What food power does the rider use, if the muscles work with the gross efficiency $0.24$ of @sec:bdy-efficiency?

*Estimate.* $\qty{25}{km/h}$ is about $\qty{7}{m/s}$. The drag is about $0.24 \times 49 \approx \qty{12}{N}$, and with the rolling resistance the force is about $\qty{16}{N}$. Times $\qty{7}{m/s}$ this is about $\qty{110}{W}$.

*Solution.* $v = \qty{25}{km/h} = \qty{6.944}{m/s}$, so $v^2 = \qty{48.23}{m^2/s^2}$. The drag is
$$ F_\mathrm{D} = \tfrac12 \times \qty{0.40}{m^2} \times \qty{1.2}{kg/m^3} \times \qty{48.23}{m^2/s^2} = \qty{11.58}{N} . $$
With the rolling resistance of $\qty{3.92}{N}$, @eq:bik-power gives
$$ P = (\qty{3.92}{N} + \qty{11.58}{N}) \times \qty{6.944}{m/s} = \qty{107.6}{W} . $$
By @eq:bdy-efficiency the food power is $\qty{107.6}{W}/0.24 = \qty{448}{W}$.

*Check.* The drag takes $11.58/15.50 = 0.75$ of the power. That fits @fig:bik-power, where the drag part is the larger above $\qty{15}{km/h}$. The food power is about four times the power at the pedals, as for the cyclist of @sec:bdy-efficiency.
:::

Now the opening question. From $\qty{20}{km/h}$ to $\qty{30}{km/h}$ the speed grows by half, but @eq:bik-power gives $\qty{63.0}{W}$ and $\qty{171.6}{W}$. The power grows by a factor of 2.7, because the drag part grows as $v^3$. With $\qty{100}{W}$ the model rider rides at $\qty{24.3}{km/h}$, and with $\qty{200}{W}$ at $\qty{31.8}{km/h}$. So twice the power gives only 31 percent more speed. That is why racing riders crouch: a smaller $C_\mathrm{D}A$ helps more than a stronger push.

## The hardest stop

A rider who brakes hard with the front brake can go over the handlebars. Where is that limit? @fig:bik-brake shows the forces on the rider and the bicycle while they slow down at the rate $a$. The ground pushes up on the front and the back wheels with $F_\mathrm{N,F}$ and $F_\mathrm{N,R}$. The friction $F_\mathrm{f,F}$ of the ground on the braked front wheel points back. The centre of mass is at the height $h$, and the distance $b$ behind the front contact. The wheelbase is $w$.

::: figure fig:bik-brake {fig=b1-05-brake width=0.85 interactive=bik-braking}
A rider and a bicycle that slow down with the front brake, from the side, with the front to the right. The weight $m\mathbf{g}$ acts at the centre of mass, at the height $h$ and the distance $b$ behind the front contact. The ground pushes up with $F_\mathrm{N,F}$ on the front wheel and $F_\mathrm{N,R}$ on the back wheel. The friction $F_\mathrm{f,F}$ on the front tyre points back. In the moving figure you set the deceleration, and the loads on the wheels change until the back wheel lifts.
:::

The bicycle does not turn while it slows down, so the torques about its centre of mass add to zero (@eq:sum-torques-zero). The friction $F_\mathrm{f,F} = ma$ acts at the ground, $h$ below the centre of mass, and tends to tip the bicycle forward. So does $F_\mathrm{N,R}$, with the lever arm $w - b$. Only $F_\mathrm{N,F}$, with the lever arm $b$, holds the front up. With $F_\mathrm{N,F} = m\const{g} - F_\mathrm{N,R}$, the balance of the torques gives the load on the back wheel,
$$ F_\mathrm{N,R} = \frac{m(\const{g}b - ah)}{w} . $$ {#eq:bik-rear-load}
At rest $F_\mathrm{N,R} = m\const{g}b/w$. As $a$ grows, the load on the back wheel falls, and the load moves to the front wheel. The back wheel lifts when $F_\mathrm{N,R} = 0$, at
$$ a_\mathrm{max} = \const{g}\,\frac{b}{h} . $$ {#eq:bik-brake-limit}
@eq:bik-rear-load and @eq:bik-brake-limit hold on flat ground for a rigid bicycle, at a steady deceleration. The rider must not move back on the saddle, and the front tyre must not slide. The front tyre holds when the friction $ma$ is at most $\mu_s m\const{g}$. So the bicycle tips over first if $\mu_s > b/h$, and the front wheel slides first if $\mu_s < b/h$.

::: example ex:bik-brake-limit (The largest deceleration)
A rider and a road bicycle have the centre of mass $h = \qty{1.1}{m}$ high and $b = \qty{0.6}{m}$ behind the front contact, with the wheelbase $w = \qty{1.0}{m}$. These are model values. Find the largest deceleration with the front brake, and the shortest stop from $\qty{25}{km/h}$. Does the front tyre slide first on a dry road with $\mu_s = 0.8$?

*Estimate.* $b/h$ is about one half, so $a_\mathrm{max}$ is about $\qty{5}{m/s^2}$, half of $\const{g}$. From $\qty{7}{m/s}$ the stop is about $49/10 \approx \qty{5}{m}$.

*Solution.* By @eq:bik-brake-limit,
$$ a_\mathrm{max} = \const{g} \times \frac{\qty{0.6}{m}}{\qty{1.1}{m}} = \qty{5.35}{m/s^2} . $$
From $v = \qty{6.944}{m/s}$ at this deceleration, the stop takes $v/a_\mathrm{max} = \qty{1.30}{s}$, and the distance is
$$ s = \frac{v^2}{2a_\mathrm{max}} = \frac{\qty{48.23}{m^2/s^2}}{2 \times \qty{5.35}{m/s^2}} = \qty{4.51}{m} . $$
The tyre must give the friction $ma_\mathrm{max}$, which needs $\mu_s \ge b/h = 0.545$. The dry road has $0.8$, so the tyre holds, and the back wheel lifts first.

*Check.* At rest the back wheel carries $b/w = 0.6$ of the weight, so the front wheel carries $0.4$, as in @sec:bik-steering-geometry. At $a_\mathrm{max}$ the front wheel carries all of it. On a wet road with $\mu_s = 0.45$ the front tyre slides first, at $0.45\,\const{g} = \qty{4.41}{m/s^2}$.
:::

So the front brake can stop the bicycle at about half of $\const{g}$. The back brake does much less. As the bicycle slows, the load moves off the back wheel, and the friction there falls with it. With only the back brake and $\mu_s = 0.8$, the model bicycle slows at most at $\qty{2.50}{m/s^2}$ (@exr:bik-rear-brake). That is why a good rider brakes mostly with the front brake, and harder as the load moves forward. The rider also moves back on the saddle, which makes $b$ larger and $h$ smaller.

::: check chk:bik-power-and-braking
1. Find the power to ride the model bicycle at $\qty{10}{km/h}$, and the part of it that goes into the drag.
2. A tandem has the same $C_\mathrm{D}A$ as a single bicycle but twice the mass. Which part of the power grows?
3. A child's bicycle has $h = \qty{0.7}{m}$ and $b = \qty{0.4}{m}$. Find the largest deceleration with the front brake.
:::
