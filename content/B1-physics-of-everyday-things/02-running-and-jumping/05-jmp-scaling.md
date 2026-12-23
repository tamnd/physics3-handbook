---
title: Size and the jump
---

A flea is a thousand times shorter than a person, but it does not jump a thousand times lower. A locust and a person both lift their centres of mass by about half a metre. In this section we find why jumpers of such different sizes reach similar heights, and why the smallest of them must use a spring to do it. At the end we look at the records of the high jump and the long jump. We also see how a high jumper can pass over a bar that is higher than the centre of mass.

## The same height at every size

In @sec:jmp-standing-jump the legs do work on the body in the push, and the body rises after take-off. Hill asked what this means for animals of different sizes [@hill1950]. His answer comes from a short model.

::: model mod:jmp-same-muscle (Jumpers of the same build)
Jumpers of mass $m$ differ in size but are built in the same way. The model assumes that:

- the jump muscles are the same fraction $\phi$ of the mass at every size;
- each kilogram of jump muscle does the same work $w$ in one push, at every size;
- all of this work goes into the motion and the height of the body, with no loss;
- the push lifts the centre of mass by the push distance $d$, and the air does no work.
:::

The second assumption is the centre of the model. A muscle pulls with about the same force per area of its cross section in a flea and in a person, and it shortens by a fixed fraction of its length. So its work, force times distance, is proportional to its volume, and the work per kilogram does not depend on size. A rough value is $w \approx \qty{50}{J/kg}$: a pull of about $\qty{200}{kN}$ per square metre, over a quarter of the length, in a muscle of about $\qty{1060}{kg/m^3}$.

::: derivation der:jmp-height-size (The height does not depend on size)
The muscles of the jumper have the mass $\phi m$, so they do the work $w\phi m$ in the push. In the push the centre of mass rises by $d$, and after take-off by $h$. At the top of the flight the body is at rest, so all of the work has become height:
$$ w\phi m = m\const{g}(d + h) . $$
The mass cancels:
$$ d + h = \frac{w\phi}{\const{g}} . $$ {#eq:jmp-height-size}
:::

The right side contains no size at all. So the total rise, push and flight together, is the same for a small jumper and a large one. For a small jumper the push distance is small compared with the flight, and then $h \approx w\phi/\const{g}$: all small jumpers of the same build reach the same height. For a large jumper part of the same total goes into the push. McMahon and Bonner discuss this and other rules of size [@mcmahon1983].

::: example ex:jmp-locust-person (A locust and a person)
Take $w = \qty{50}{J/kg}$ and $\phi = 0.10$, model values. Compare the model with a locust and with the jumper of M1.

By @eq:jmp-height-size, $d + h = \qty{5.0}{J/kg}/\const{g} = \qty{0.51}{m}$. A male desert locust leaves the ground at $v_0 = \qty{3.2}{m/s}$ after a push of 25 to $\qty{30}{ms}$ [@bennetclark1975]. Its rise after take-off is $v_0^2/(2\const{g}) = \qty{0.522}{m}$. With a constant force over $t_\mathrm{p} = \qty{27.5}{ms}$, the push distance is $d = v_0 t_\mathrm{p}/2 = \qty{0.044}{m}$, and the total rise is $\qty{0.522}{m} + \qty{0.044}{m} = \qty{0.566}{m}$, within 11 percent of the model.

<!-- phb:allow N004 d and h are the push distance and the rise of the person of M1 here, not of the locust -->
The jumper of M1 (@ex:jumper) pushes over $d = \qty{0.40}{m}$ and rises $h = \qty{0.50}{m}$, so $d + h = \qty{0.90}{m}$. This needs $\qty{0.90}{m} \times \const{g} = \qty{8.8}{J/kg}$ of work per kilogram of body, or $\phi = 0.18$ at the same $w$. Either the jump muscles of a person are a larger part of the body, or each kilogram of them does more work. But the rise after take-off, $\qty{0.50}{m}$, is about that of the locust.
:::

@fig:jmp-animals puts four jumpers on one graph. The mass goes from less than a milligram to $\qty{70}{kg}$, a factor of more than $10^8$, but the height changes by a factor of about ten. The froghopper, an insect of $\qty{12.3}{mg}$, takes off at $\qty{2.8}{m/s}$ on average and reaches $\qty{0.40}{m}$; in its best jumps it takes off at $\qty{4}{m/s}$ and rises up to $\qty{0.70}{m}$ [@burrows2003].

::: figure fig:jmp-animals {fig=b1-02-animals width=0.9 interactive=jmp-scaling}
The jump height $v_0^2/(2\const{g})$ against the body mass, on a logarithmic axis of mass, from measured take-off speeds. The jumpers are a rabbit flea of $\qty{0.45}{mg}$ at $\qty{1.0}{m/s}$ [@bennetclark1967; @burrows2009], a froghopper of $\qty{12.3}{mg}$ at $\qty{2.8}{m/s}$ [@burrows2003] and a male locust at $\qty{3.2}{m/s}$. The mass of the locust, $\qty{1.76}{g}$, is not measured: we find it as $2E/v_0^2$ from the jump energy $E = \qty{9}{mJ}$ and the take-off speed of a male [@bennetclark1975]. The person, $\qty{0.45}{m}$, is a model value for a good standing jump. The dashed line is the model of @eq:jmp-height-size for a small jumper, $w\phi/\const{g} = \qty{0.51}{m}$, with model values of $w$ and $\phi$. In the moving figure, sliders set $\phi$ and the mass of a jumper of the model. The work of the muscles and the weight change with the mass, but the total rise does not.
:::

The flea is far below the line. Its take-off speed of $\qty{1.0}{m/s}$ gives $\qty{0.051}{m}$ without air, and Bennet-Clark and Lucey measured rises of about $\qty{35}{mm}$ [@bennetclark1967]. Its jump needs only $v_0^2/2 = \qty{0.5}{J/kg}$ of body, a tenth of the model value of $w\phi$. The model of @mod:jmp-same-muscle does not fit an animal built in so different a way. The air also slows small jumpers more, because the terminal speed of @eq:terminal-speed and the drag length of @eq:kck-drag-length-vt fall with the size of a body.

## Power: why small jumpers use a catapult

The work per kilogram is the same at every size, but the time of the push is not. A short leg gives a short push, and the same work in a shorter time needs more power.

Take a push with a constant force over the distance $d$, from rest to $v_0$. The mean speed in the push is $v_0/2$, so the push lasts $t_\mathrm{p} = 2d/v_0$. The kinetic energy per kilogram at take-off is $v_0^2/2$. The mean power per kilogram of body that gives this energy is
$$ \frac{P}{m} = \frac{v_0^2/2}{t_\mathrm{p}} = \frac{v_0^3}{4d} . $$ {#eq:jmp-push-power}
At the same take-off speed, the power per kilogram is inversely proportional to the push distance, so it grows as the jumper gets smaller. The lift of the body in the push needs more power on top of this, $\const{g}d/t_\mathrm{p}$ per kilogram.

::: example ex:jmp-catapult (The power of a person, a locust and a flea)
Find the mean power per kilogram of body for the person of @ex:jmp-locust-person, the locust and the flea.

The person leaves the ground at $\sqrt{2\const{g} \times \qty{0.50}{m}} = \qty{3.132}{m/s}$ after a push of $\qty{0.40}{m}$. The push lasts $2 \times \qty{0.40}{m}/\qty{3.132}{m/s} = \qty{0.255}{s}$, and @eq:jmp-push-power gives $\qty{19}{W/kg}$. With the lift in the push, the total is $\qty{35}{W/kg}$.

The locust leaves at $\qty{3.2}{m/s}$ after a push of $\qty{0.044}{m}$, so
$$ \frac{P}{m} = \frac{(\qty{3.2}{m/s})^3}{4 \times \qty{0.044}{m}} = \qty{186}{W/kg} . $$
If a tenth of the body is jump muscle, each kilogram of muscle must give $\qty{1.9}{kW}$. Bennet-Clark measured that locust jump muscle gives at most about $\qty{0.45}{W}$ per gram, that is $\qty{450}{W/kg}$ [@bennetclark1975]. The muscle is four times too weak to make the jump directly.

The flea reaches $\qty{1.0}{m/s}$ in 0.75 to $\qty{1}{ms}$ [@bennetclark1967]. The push distance is then 0.38 to $\qty{0.50}{mm}$, and @eq:jmp-push-power gives 500 to $\qty{670}{W/kg}$ of body, 5 to $\qty{7}{kW}$ per kilogram of muscle at $\phi = 0.10$. That is more than ten times what locust muscle can give.
:::

The locust and the flea solve the problem in the same way. The muscle works slowly and loads a spring, and the spring then gives the work back in a few milliseconds, as a bow fires an arrow. In the locust, the jump muscle builds up its force over a few tenths of a second, and most of the energy is stored in elastic parts of the hind legs before the jump [@bennetclark1975]. The peak power of the jump, $\qty{0.75}{W}$, is about 20 times the $\qty{36}{mW}$ that the muscles could give [@bennetclark1975]. The flea stores its energy in a pad of resilin, a protein that is as elastic as rubber [@bennetclark1967]. A catapult changes only the time over which the work is given, so @eq:jmp-height-size still holds.

A person needs no catapult: a push of $\qty{0.26}{s}$ is long enough for the muscles to give the work directly.

## Large jumpers

@eq:jmp-height-size says nothing of the force. In the push the legs press on the ground with a few times the weight, and the weight grows as the cube of the length of the body. The cross section of a bone grows only as the square, if the shape stays the same. So the stress in the bones, force per area, grows in proportion to the length. This rough estimate suggests why large animals have thicker bones for their size, and why the largest land animals do not jump at all.

## The records of the jumps

@fig:jmp-records shows the men's world records in the high jump and the long jump since 1912 and 1901 [@hymans2015]. The high jump record rose from $\qty{2.00}{m}$ in 1912 to $\qty{2.45}{m}$ in 1993 (Javier Sotomayor). That is $\qty{0.45}{m}$, or 22 percent, in 81 years. The long jump record rose from $\qty{7.61}{m}$ in 1901 to $\qty{8.35}{m}$ in 1965. In 1968, in the thin air of Mexico City at about $\qty{2240}{m}$, Bob Beamon jumped $\qty{8.90}{m}$, $\qty{0.55}{m}$ more than the old record. Mike Powell passed it by $\qty{5}{cm}$ in 1991, with $\qty{8.95}{m}$. Neither record has been beaten since.

::: figure fig:jmp-records {fig=b1-02-records width=1}
The men's world records in the high jump (left) and the long jump (right) against the year, from the progression of ratified records [@hymans2015]. Each dot is a new record, and the level line holds it until the next one; only the first record of each year is shown. The high jump record has stood at $\qty{2.45}{m}$ since 1993, and the long jump record at $\qty{8.95}{m}$ since 1991.
:::

Part of the gain in the high jump came from the way the body passes over the bar. Over the century jumpers went from the scissors to the roll and the straddle. Then came the Fosbury flop, which Dick Fosbury made known when he won the high jump of the 1968 Olympic Games in Mexico City. In the flop the jumper goes over the bar head first and on the back, and bends the body into an arch over it.

## The Fosbury flop: the centre of mass below the bar

An arched body has its centre of mass outside the body, below the arch. If the top of the arch passes over the bar, the centre of mass can pass below it.

::: derivation der:jmp-arc-gap (The centre of mass of an arched body)
Model the body as a uniform thin arc of length $\ell$, bent into a part of a circle of radius $R$ that spans the angle $2\alpha$, so $\ell = 2\alpha R$. Measure the angle $\theta$ from the line of symmetry. A piece of the arc of length $R\,\mathrm{d}\theta$ is at the height $R\cos\theta$ above the centre of the circle. The centre of mass is at the mean height
$$ y_\mathrm{cm} = \frac{1}{2\alpha} \int_{-\alpha}^{\alpha} R\cos\theta\,\mathrm{d}\theta = R\,\frac{\sin\alpha}{\alpha} . $$
The top of the arc is at the height $R$. So the centre of mass is below the top by
$$ \delta = \frac{\ell}{2\alpha} \left( 1 - \frac{\sin\alpha}{\alpha} \right) . $$ {#eq:jmp-arc-gap}
:::

For a small angle, $\sin\alpha/\alpha \approx 1 - \alpha^2/6$, and $\delta \approx \ell\alpha/12$. The gap grows with the bend and with the length of the body.

::: example ex:jmp-fosbury (How far below the bar)
A high jumper of length $\ell = \qty{1.8}{m}$ arches into an arc with $\alpha = \qty{1.0}{rad}$, about $\qty{57}{°}$ on each side of the top. How far below the top of the arc is the centre of mass?

The radius is $R = \qty{1.8}{m}/2 = \qty{0.90}{m}$. With $\sin(1.0) = 0.841$, @eq:jmp-arc-gap gives
$$ \delta = \qty{0.90}{m} \times (1 - 0.841) = \qty{0.143}{m} . $$
If the back passes $\qty{8}{cm}$ above the bar, to leave room for the thickness of the body, the centre of mass passes $\qty{0.063}{m}$ below the bar. In the uniform model the bar can be up to $\qty{14}{cm}$ above the highest point of the centre of mass, less the thickness of the body. @fig:jmp-fosbury draws this case.
:::

::: figure fig:jmp-fosbury {fig=b1-02-fosbury width=1 interactive=jmp-fosbury}
The Fosbury flop in the uniform arc model of @eq:jmp-arc-gap, a model, not a measurement. Left: a body of $\ell = \qty{1.8}{m}$ bent with $\alpha = \qty{1.0}{rad}$, its back $\qty{8}{cm}$ above the bar; the centre of mass lies $\delta = \qty{0.143}{m}$ below the top of the arc and below the bar. Right: $\delta$ against $\alpha$ for $\ell = \qty{1.8}{m}$. In the moving figure, sliders set $\alpha$ and the height of the back above the bar. The gap $\delta$ and the height of the centre of mass change with them.
:::

The model gives an upper limit. A real body is heavier at the trunk than at the legs, and the trunk is near the top of the arch, so the true gap is smaller. Still, the model shows why the flop helps. In the straddle the body lies face down along the bar, and the centre of mass passes close to it. In the flop it can pass below, and the same rise of the centre of mass clears a higher bar.

::: check chk:jmp-scaling
1. In @mod:jmp-same-muscle, a jumper has twice the fraction of jump muscle of another. By @eq:jmp-height-size, how does its total rise $d + h$ change?
2. Two jumpers leave the ground at the same speed. One has half the push distance of the other. By @eq:jmp-push-power, what is the ratio of their mean powers per kilogram?
3. In its best jumps a froghopper takes off at $\qty{4}{m/s}$. What rise does $v_0^2/(2\const{g})$ give? Compare it with the measured $\qty{0.70}{m}$.
4. A jumper of $\ell = \qty{1.8}{m}$ arches less, with $\alpha = \qty{0.6}{rad}$. Find $\delta$ from @eq:jmp-arc-gap and compare it with @ex:jmp-fosbury.
:::
