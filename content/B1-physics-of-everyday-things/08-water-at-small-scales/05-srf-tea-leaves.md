---
title: Tea leaves
---

Stir a cup of loose tea hard and take out the spoon. The water spins, and the leaves on the bottom whirl with it. As the spin dies away, the leaves do not fly out to the wall. They drift inwards and gather in a small heap at the centre of the bottom. A stone on a turning plate slides outwards, so the leaves seem to break a rule. Why do they move the wrong way? Surface tension plays no part in the answer. The slow drag of viscosity at the bottom of the cup does.

## The pressure of a spinning cup

Look at the surface of the stirred tea from the side. It is not flat. It dips at the centre and climbs at the wall. Each bit of water moves on a circle, and something must pull it towards the centre. Only the pressure of the water around it can do that. So the pressure at a given height must grow from the centre to the wall.

Take the water as turning like a solid body at the angular speed $\Omega$, so that a bit at the radius $r$ moves at $\Omega r$. The surface then takes the shape of a bowl. It stands higher at the wall than at the centre by
$$ \Delta z = \frac{\Omega^2 R^2}{2g} , $$ {#eq:srf-dip}
where $R$ is the radius of the cup. At any depth the pressure at the wall is higher than at the centre by $\rho g\,\Delta z$, the weight of the extra water above it.

Take a cup of radius $\qty{4.0}{cm}$, stirred to one turn each second, so $\Omega = \qty{6.28}{rad/s}$ and the water at the wall moves at $\qty{0.251}{m/s}$. Then @eq:srf-dip gives a dip of $\qty{3.22}{mm}$. The pressure at the wall is higher than at the centre by $\qty{31.5}{Pa}$, at every depth. This step is the same at the bottom of the cup as near the top, because the dip sits above both.

## The slow layer at the bottom

The bottom of the cup does not turn. The water that touches it stands still, and viscosity slows a thin layer of water above it. Viscosity spreads the slowing upwards, but only about as far as it can reach in the time $1/\Omega$. Then the flow carries the slowed water away. The thickness of the layer is about
$$ \delta = \sqrt{\frac{\nu}{\Omega}} , $$ {#eq:srf-layer}
where $\nu = \eta/\rho$ is the *kinematic viscosity*, $\qty{1.00e-6}{m^2/s}$ for water at $\qty{20}{°C}$. In the stirred cup $\delta$ is $\qty{0.40}{mm}$, about the thickness of a tea leaf.

Now compare the water in this layer with the water above it. Both feel the same step of $\qty{31.5}{Pa}$ from the wall to the centre, since the step is the same at every depth. The fast water above needs all of that push to bend its path into a circle. The slow water near the bottom needs much less. So the push wins, and the slow water flows inwards along the bottom, towards the centre.

At the centre this water has nowhere to go but up. It rises in the middle, flows outwards near the surface and sinks again along the wall (@fig:srf-tea-cup). The loop turns in the plane through the axis, while the main flow turns round the axis.

::: definition def:srf-secondary-flow (Secondary flow)
A **secondary flow** is a slow flow across the main direction of a flow. It arises where a wall slows the fluid, so that a pressure step set up by the fast flow is no longer balanced. In a stirred cup it runs inwards along the bottom, up at the centre, outwards near the top and down along the wall.
:::

::: figure fig:srf-tea-cup {fig=b1-08-tea-cup width=0.85 interactive=srf-tea-cup}
A stirred cup cut through its axis. The water turns round the axis, and its surface dips at the centre by $\Delta z$. The slow layer of thickness $\delta$ at the bottom flows inwards, rises at the centre, flows outwards near the top and sinks along the wall. The leaves gather at the centre of the bottom. The dip and the layer are not to scale. The moving figure draws the dip to scale and leaves out the layer. It lets the spin fade by a factor $e$ in each time $\tau$ of @ex:srf-spin-down, a simple guess.
:::

The leaves are a little denser than water and lie on the bottom. The inward flow along the bottom sweeps them to the centre. There the water turns upwards, but it rises too slowly to lift them. So they stay in a heap in the middle, as Einstein explained in 1926 [@einstein1926]. A stone on a turning plate is pushed by nothing but the plate, and it slides out. A leaf in tea is pushed by the water, and the water near the bottom moves inwards.

## How long it takes

A stirred cup stops spinning in less than a minute. Viscosity by itself would take far longer. The slow layer at the bottom grows upwards through the water by spreading, as heat spreads through a pot. For a depth $H$ it needs a time of about $H^2/\nu$. For $\qty{6.0}{cm}$ of tea that is $\qty{3600}{s}$, an hour.

The secondary flow does the job faster. It carries the water of the whole cup, a little at a time, through the slow layer at the bottom. Each time the water passes through, it loses its spin. The loop is the reason the cup stops in seconds.

::: example ex:srf-spin-down (How long does the tea spin?)
A cup holds tea to a depth of $\qty{6.0}{cm}$, stirred to one turn each second. Estimate the time it takes to lose most of its spin.

*Estimate.* The layer at the bottom is $\delta$ thick and sweeps inwards at a speed near that of the spin. So in a time near $1/\Omega$ it passes a slice of tea about $\delta$ thick through itself, and that slice loses its spin. To cycle the whole depth $H$ takes about $H/\delta$ such slices. So the spin-down time is
$$ \tau = \frac{H}{\Omega\delta} = \frac{H}{\sqrt{\nu\Omega}} . $$
This is a scale, not an exact answer.

*Solution.* With $H = \qty{0.060}{m}$, $\nu = \qty{1.00e-6}{m^2/s}$ and $\Omega = \qty{6.28}{rad/s}$, the layer is $\delta = \sqrt{\qty{1.00e-6}{m^2/s}/\qty{6.28}{rad/s}} = \qty{3.99e-4}{m}$, and
$$ \tau = \frac{\qty{0.060}{m}}{\qty{6.28}{rad/s} \times \qty{3.99e-4}{m}} = \qty{23.9}{s} . $$

*Check.* About half a minute, close to what a cup of tea does. Viscosity by itself would need $H^2/\nu = \qty{3600}{s}$, which is 150 times longer.
:::

As the spin slows, $\Omega$ falls and the layer at the bottom thickens. So the last slow turns die away more gently than the first fast ones. The leaves keep drifting in for as long as the water turns.

## Rivers

A river that flows round a bend behaves like the tea. The water must move on a curve, so the surface tilts up towards the outer bank. Take a river of width $w$ that flows at the speed $v$ round a bend of radius $R$. Its outer bank stands higher by about $v^2 w/(gR)$. A river $\qty{10}{m}$ wide that flows at $\qty{1}{m/s}$ round a bend of radius $\qty{20}{m}$ tilts by $\qty{5.1}{cm}$.

Near the bed the water is slowed, as at the bottom of the cup. The tilt pushes this slow water across the bed towards the inner bank (@fig:srf-river-bend). It carries sand and gravel with it and drops them there, in a bank of sand called a point bar. At the surface the fast water moves towards the outer bank and dives down along it. There it digs into the bank and cuts it away.

::: figure fig:srf-river-bend {fig=b1-08-river-bend width=1}
Left: a river bend seen from above. The main flow runs round the bend, past the cut outer bank and the point bar of sand on the inner bank. Right: a cut across the river. The surface tilts up towards the outer bank. Near the bed the slow water flows towards the inner bank, and near the surface it flows towards the outer bank.
:::

So each bend cuts its outer bank and builds up its inner one, and it grows more curved year after year. A gently curving river turns slowly into a chain of loops, the meanders. Einstein wrote his paper on tea leaves to explain this [@einstein1926]. He also explained Baer's law, that rivers in the northern half of the Earth wear away their right banks more. There the turning of the Earth sets up a weak secondary flow, and over centuries it shapes the banks.

::: check chk:srf-tea-leaves
1. The cup of @ex:srf-spin-down is stirred to two turns each second. How far does its surface dip at the centre?
2. Why does the slow water at the bottom flow inwards, while the water above it keeps turning?
3. How thick is the slow layer at the bottom of a cup of honey turning once each second, with $\nu = \qty{7e-3}{m^2/s}$? What does the answer tell you?
:::
