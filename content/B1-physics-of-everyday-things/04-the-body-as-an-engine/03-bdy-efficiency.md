---
title: The efficiency of the muscles
---

A car engine turns only a part of the energy of its fuel into work, and the rest leaves as heat in the exhaust and the radiator. The muscles are engines of another kind, but the same accounting holds for them. In this section we find what part of the food energy the muscles turn into work, how we can measure it, and why walking stops working above a certain speed.

## Work out and energy in

The **muscle efficiency** is the ratio of the work that the muscles do on the outside world to the food energy that the body uses to do it:
$$ \eta = \frac{W}{E_\mathrm{in}} = \frac{P_\mathrm{mech}}{P_\mathrm{m}} , $$ {#eq:bdy-efficiency}
where the second form holds for a steady activity, with $P_\mathrm{mech}$ the mechanical power on the outside and $P_\mathrm{m}$ the metabolic power. The work $W$ is the work on something outside the body: the pedals of a bicycle, the body lifted up a stair, a load lifted from the floor.

The value of $\eta$ depends on what we count in $E_\mathrm{in}$. If $E_\mathrm{in}$ is all the energy that the body uses during the work, $\eta$ is the gross efficiency. If we take away the energy that the body would use at rest in the same time, $\eta$ is the net efficiency, and it is larger. So a value of $\eta$ means little unless it states which energy it counts.

A review of the efficiency of cycling argues that the gross efficiency is the most useful measure. It notes that the gross efficiency rises with the work rate, because the energy used at rest becomes a smaller part of the whole [@ettema2009]. We can see this in the MET values of cycling on a fixed bicycle with a power meter [@pacompendium2024]. The Compendium gives the power in bands, such as 126 to $\qty{150}{W}$. Take the middle of each band, and a model rider of $\qty{70}{kg}$. @eq:bdy-met gives $P_\mathrm{m}$, and @eq:bdy-efficiency gives $\eta$:

| pedal power (W) | MET value | $P_\mathrm{m}$ (W) | $\eta$ |
|---|---|---|---|
| 50 | 4.0 | 325.4 | 0.154 |
| 95 | 6.0 | 488.0 | 0.195 |
| 138 | 8.0 | 650.7 | 0.212 |
| 214.5 | 10.8 | 878.5 | 0.244 |

These are gross efficiencies for a model rider, from mean MET values, so they hold to some percent only. At a hard effort the muscles turn about 20 to 25 percent of the food energy into work on the pedals.

## Where the rest goes

Energy is conserved, so the food energy that does not become work becomes heat in the body. A cyclist who pushes the pedals with $\qty{200}{W}$ at $\eta = 0.24$, near the last row of the table, uses, by @eq:bdy-efficiency,
$$ P_\mathrm{m} = \frac{P_\mathrm{mech}}{\eta} = \frac{\qty{200}{W}}{0.24} = \qty{833}{W} , $$
and the heat made in the body is $\qty{833}{W} - \qty{200}{W} = \qty{633}{W}$ (@fig:bdy-cyclist-flow). This answers the second Predict question: most of the food power becomes heat, and only about a quarter of it becomes work. The body must lose the $\qty{633}{W}$ of heat, or its temperature rises. In @sec:bdy-keeping-warm we see how it does this.

::: figure fig:bdy-cyclist-flow {fig=b1-04-cyclist-flow width=0.85}
The energy flow of a cyclist who pushes the pedals with $\qty{200}{W}$ at the efficiency $\eta = 0.24$. The width of each band is in proportion to its power. Of the food power of $\qty{833}{W}$, $\qty{200}{W}$ becomes work on the pedals and $\qty{633}{W}$ becomes heat in the body.
:::

The low efficiency is not a fault of design. A muscle turns the energy of food into work in many chemical steps. Each step releases a part of the energy as heat. The heat is useful in the cold, because it keeps the body warm, and the body shivers to make more of it. In the heat it is a load that the body must get rid of.

## Measuring the efficiency on a stair

To find $\eta$ we need the work, which is easy to measure, and the energy used, which is not. The body does not report the food energy that it uses. But each litre of oxygen that the body uses to burn its food gives a nearly fixed energy, about $\qty{20.3}{kJ}$ for a normal diet, a value computed from the formula of Weir [@weir1949]. We find it in @sec:bdy-heart-and-breath. So a mask that measures the oxygen in the breath measures the energy used.

::: figure fig:bdy-stairs {fig=b1-04-stairs width=0.7}
The stair test. A person of mass $m = \qty{70}{kg}$ climbs three flights, a height of $\qty{9.0}{m}$, in $t = \qty{30}{s}$. The work is the gain of potential energy; the energy used comes from the oxygen in the breath.
:::

::: example ex:bdy-stairs (The efficiency of a stair climb)
A person of $\qty{70}{kg}$ climbs three floors, $\qty{9.0}{m}$ in height, in $\qty{30}{s}$ (@fig:bdy-stairs). A mask shows that the body uses $\qty{1.2}{L}$ of oxygen more than at rest, during the climb and the recovery after it. This is a model value. Take $\qty{20.3}{kJ}$ for each litre of oxygen. Find the work, the mean mechanical power and the net efficiency.

*Estimate.* The work is about $\qty{700}{N} \times \qty{9}{m} \approx \qty{6}{kJ}$ and the energy used about $1.2 \times \qty{20}{kJ} = \qty{24}{kJ}$. So $\eta$ is near $1/4$.

*Solution.* The muscles do the work against gravity, by @eq:work-gravity,
$$ W = m\const{g}h = \qty{70}{kg} \times \const{g} \times \qty{9.0}{m} = \qty{6180}{J} , $$
at the mean power $P_\mathrm{mech} = \qty{6180}{J}/\qty{30}{s} = \qty{206}{W}$. The energy used above rest is $E_\mathrm{in} = 1.2 \times \qty{20.3}{kJ} = \qty{24.36}{kJ}$. By @eq:bdy-efficiency,
$$ \eta = \frac{\qty{6180}{J}}{\qty{24360}{J}} = 0.254 . $$
This is a net efficiency, because we took away the oxygen used at rest.

*Check.* The value lies near that of the cyclist at a hard effort. The climb lifts the body, and we did not count the work to swing the arms and the legs, so the true efficiency of the muscles is a little larger.
:::

Why must we measure the oxygen during the recovery too? During a short, hard climb the muscles take a part of their energy from stores that do not need oxygen at once. After the climb the person breathes hard for some minutes to refill these stores. If we measured only during the climb, we would miss this part, and $\eta$ would come out too large.

## Walking as a pendulum

When you walk, each leg in turn is stiff while its foot is on the ground. The body vaults over this stance leg like an upside down pendulum: the hip moves on an arc with the foot at its centre (@fig:bdy-pendulum-walk). The hip is highest when the leg is upright and lower at the start and the end of the step. In this model the body slows as it rises and speeds up as it falls, so kinetic and potential energy change into each other, as in the swing of a pendulum.

::: figure fig:bdy-pendulum-walk {fig=b1-04-pendulum-walk width=0.65 interactive=bdy-walk-run}
The walk as an upside down pendulum. The hip moves at the speed $v$ on an arc of radius $L$, the length of the leg, about the foot. To stay on the arc it needs the acceleration $v^2/L$ toward the foot. Only gravity can give it, so $v^2/L$ cannot be larger than $\const{g}$.
:::

::: derivation der:bdy-walk-limit (The fastest walk)
Take the mass of the body to be at the hip, and the stance leg to be stiff, of length $L$. While the foot is on the ground, the hip moves on a circle of radius $L$ about the foot. At the speed $v$, the motion on the circle needs the acceleration $v^2/L$ toward the foot, by @eq:centripetal-acceleration. At the top of the arc, the leg is upright and the foot is right below the hip. Two forces act on the body there: gravity, $m\const{g}$ down, and the push of the leg, up along the leg. The leg can push on the hip but it cannot pull it down. So the downward acceleration is at most $\const{g}$, and
$$ \frac{v^2}{L} \le \const{g} . $$
We call the ratio of these two accelerations the Froude number,
$$ \mathrm{Fr} = \frac{v^2}{\const{g}L} , $$ {#eq:bdy-froude}
and the condition is $\mathrm{Fr} \le 1$. The fastest walk in this model is
$$ v_\mathrm{max} = \sqrt{\const{g}L} . $$ {#eq:bdy-walk-limit}
At a higher speed the body would leave the ground at the top of the step: it would run.
:::

The derivation has three conditions: the mass is at the hip, the leg is stiff, and the leg can only push. A real body has arms and legs that swing, and the knee bends a little, so the limit is not sharp. But it shows that the speed of walking is set by $\const{g}$ and the length of the leg. The Froude number is the ratio of the centripetal acceleration of the hip to the acceleration of gravity, a pure number. Volume F1 uses the same number to compare animals and ships of different size.

The model gives a limit, $\mathrm{Fr} = 1$. People change from a walk to a run well below it. In a study of 9 people of mean leg length $\qty{0.89}{m}$, the change came at $\qty{1.98}{m/s}$ on the Earth, or $\mathrm{Fr} = 0.45$ [@kram1997]. The authors state that above $\mathrm{Fr} = 1$ walking is impossible for the simple model of the upside down pendulum, and that people prefer to change near $\mathrm{Fr} = 0.5$ [@kram1997]. To test the role of $g$, they pulled the people up with a long rubber spring, as in a lower gravity. From 1.0 to 0.4 times the gravity of the Earth, the change came at a nearly fixed Froude number, 0.45 to 0.56. At 0.2 and 0.1 times the gravity it came at 0.83 and 1.13 [@kram1997]. So the rule of a fixed Froude number holds over a range of $g$, but not at a gravity far below that of the Earth (@fig:bdy-froude).

::: figure fig:bdy-froude {fig=b1-04-froude width=0.8}
The speed of the change from a walk to a run against the gravity as a fraction of that of the Earth, measured in a simulator of low gravity [@kram1997]. The dots are the measured mean speeds. The solid curve is a fixed Froude number through the value on the Earth. The dashed curve is the limit $\mathrm{Fr} = 1$ for the mean leg length, $\qty{0.89}{m}$. The mark shows the gravity of the Moon.
:::

::: example ex:bdy-walk-speed (How fast can you walk?)
An adult has a leg length of $L = \qty{0.90}{m}$ and a child one of $\qty{0.50}{m}$. Find for each the fastest walk of the model, $v_\mathrm{max}$, and the speed at $\mathrm{Fr} = 0.5$, where people change from a walk to a run. Then find the two speeds for the adult on the Moon, where $g = \qty{1.62}{m/s^2}$ [@williams2024].

*Estimate.* For the adult $\sqrt{10 \times 0.9} = 3$, so $v_\mathrm{max}$ is about $\qty{3}{m/s}$. The child has about half the leg length, so its speeds are smaller by about $\sqrt{2}$.

*Solution.* By @eq:bdy-walk-limit, for the adult $v_\mathrm{max} = \sqrt{\const{g} \times \qty{0.90}{m}} = \qty{2.97}{m/s}$. At $\mathrm{Fr} = 0.5$, by @eq:bdy-froude,
$$ v = \sqrt{0.5\,\const{g}L} = \sqrt{0.5 \times \const{g} \times \qty{0.90}{m}} = \qty{2.10}{m/s} , $$
or $\qty{7.6}{km/h}$. For the child, with $L = \qty{0.50}{m}$, the speeds are $\qty{2.21}{m/s}$ and $\qty{1.57}{m/s}$. On the Moon the adult has $v_\mathrm{max} = \sqrt{\qty{1.62}{m/s^2} \times \qty{0.90}{m}} = \qty{1.21}{m/s}$, and the walk changes to a run at $\sqrt{0.5 \times \qty{1.62}{m/s^2} \times \qty{0.90}{m}} = \qty{0.854}{m/s}$.

*Check.* The speeds scale as $\sqrt{L}$ and $\sqrt{g}$: $\sqrt{0.50/0.90} = 0.745$ and $2.97 \times 0.745 = 2.21$. A child must run to keep up with an adult who walks fast. On the Moon the gravity is 0.165 times that of the Earth, below the range where the change came at a fixed Froude number [@kram1997]. So the Moon speeds of the model are rough values, probably too low.
:::

::: check chk:bdy-efficiency
1. A rower makes $\qty{300}{W}$ of mechanical power at a gross efficiency of 0.20. What is the metabolic power, and how much heat does the body make?
2. Why is the net efficiency of an activity larger than its gross efficiency?
3. A person on Mars, where $g$ is about $0.38$ times that on the Earth, has the same legs as on the Earth. By what factor does the speed of the change from a walk to a run change?
:::
