---
title: The spinning Earth
---

The Earth is a turning body too, with a huge angular momentum. The tides slowly pass some of it to the Moon, and the same law explains why a planet moves faster near the Sun.

## The spin of the Earth

The Earth turns once relative to the stars in \qty{86164}{s}, so $\omega = \qty{7.292e-5}{rad/s}$, as in @ex:rot-equator. Its mass is $M = \qty{5.97e24}{kg}$, and its mean radius is $R = \const{R_E_mean}$. A uniform ball would have $I = 0.4 M R^2$, by @tbl:moi-shapes, but the measured value is smaller [@williams2024earth]:
$$ I = 0.3308\, M R^2 = \qty{8.02e37}{kg m^2} . $$

So the mass of the Earth is concentrated toward its centre, in a dense core of iron. By @eq:amo-l, its spin angular momentum is
$$ L = I\omega = \qty{8.02e37}{kg m^2} \times \qty{7.292e-5}{rad/s} = \qty{5.85e33}{kg m^2/s} . $$

Seen from above the North Pole, the Earth turns counterclockwise, so this $L$ is positive.

## Tides slow the spin

The Moon pulls harder on the near side of the Earth than on its centre, and harder on the centre than on the far side. So the oceans rise in two bulges, one toward the Moon and one away from it. The Earth turns under these tidal bulges once a day, much faster than the Moon goes round. Friction drags the bulges forward, a little ahead of the line to the Moon, @fig:amo-tides.

::: figure fig:amo-tides {fig=s15-12-tides width=0.9}
The Earth and the Moon seen from above the North Pole, not to scale. The Earth turns counterclockwise, faster than the Moon goes round it. The tidal bulges are carried ahead of the line to the Moon; the figure draws this angle much larger than it is. The Moon pulls harder on the near bulge than on the far bulge, so the net torque slows the spin.
:::

How can bulges of water slow a whole planet? The pull of the Moon on the near bulge points a little against the spin, and its line misses the axis of the Earth. So it gives a torque against the spin, by @eq:trq-torque. The pull on the far bulge gives a torque with the spin, but it is weaker, because that bulge is further from the Moon. The net torque is against the spin, so by @eq:amo-torque the day grows longer.

In turn, the near bulge pulls the Moon forward along its orbit, so the Moon gains angular momentum and moves out to a larger orbit. Laser ranging to mirrors on the Moon shows that it moves away by \qty{38.3}{mm} each year [@williams2016].

The two torques are equal and opposite, and they are internal to the system of the Earth and the Moon. So the total angular momentum stays the same, as in @sec:amo-conservation, and the spin of the Earth passes it to the orbit of the Moon. The kinetic energy is not kept, though: the friction of the tides turns part of it into heat.

## The length of the day

The International Earth Rotation and Reference Systems Service (IERS) measures the turn of the Earth with radio telescopes and atomic clocks [@iers-eop20c04]. Its excess length of the day is the mean time of one turn relative to the Sun, minus \qty{86400}{s}. @fig:amo-lod shows the monthly means from 1962 to 2026.

::: figure fig:amo-lod {fig=s15-12-lod width=1}
The excess length of the day, the length of the day minus \qty{86400}{s}, in milliseconds, from the IERS record [@iers-eop20c04]. The thin grey line shows the monthly means, and the coloured line the means over 12 months. The dashed line has the slope of the slow growth from the tides, \qty{1.8}{ms} per century [@stephenson2016]. Only its slope counts, not its height.
:::

The record does not show the growth from the tides. The day was longest about 1972, \qty{3.1}{ms} more than \qty{86400}{s}, and shortest about 2022, \qty{0.3}{ms} less. A straight line through the whole record falls by about \qty{4}{ms} per century (math3:S14, Chapter 9). So over these 64 years, the day grew shorter on the whole.

Other causes make these swings. Over decades, the liquid iron core trades angular momentum with the rocky mantle, and the oceans and the air trade it too. The winds also bring a season of about $\pm\qty{0.4}{ms}$ each year. When they blow more strongly toward the east, the air gains angular momentum, and the solid Earth loses it and turns more slowly.

Over centuries, the tides win. Records of eclipses back to 720 BC show that the day has grown longer by \qty{1.8}{ms} per century on average [@stephenson2016]. The tides by themselves would give 2.3 to \qty{2.4}{ms} per century [@stephenson2016; @williams2016]. The difference comes from a change of shape. Since the last ice age, the ground under the old ice sheets has risen, and the Earth has become a little rounder. Its $I$ became a little smaller, so its $\omega$ grew, by @eq:amo-conservation.

::: example ex:amo-day (A longer day)
At \qty{1.8}{ms} each century, how much longer is the day after 100 years, and after 2000 years? Compare the growth over the 64 years of @fig:amo-lod with the swing of the record.

Inputs: \qty{1.8}{ms} per century; 100, 2000 and 64 years; the longest mean over 12 months, \qty{3.14}{ms}, and the shortest, \qty{-0.29}{ms}.

Estimate: 2000 years are 20 centuries, and 20 times about \qty{2}{ms} is about \qty{40}{ms}.

*After 100 and 2000 years.* One century adds \qty{1.8}{ms}, and twenty centuries add $20 \times \qty{1.8}{ms} = \qty{36}{ms}$.

*Over the record.* The 64 years are 0.64 of a century, so the tides add $0.64 \times \qty{1.8}{ms} = \qty{1.15}{ms}$.

*The swing.* The means range from \qty{-0.29}{ms} to \qty{3.14}{ms}, a swing of \qty{3.43}{ms}, which is $3.43/1.15 = 3.0$ times the growth from the tides.

Units: ms per century times centuries gives ms.

Check: zero years give no change, and the change grows in proportion to the time. Over 64 years the swings hide the tidal growth, and only records of many centuries show it.
:::

## Equal areas in equal times

A planet moves round the Sun on an ellipse. From the measured places of Mars, Kepler found that the line from the Sun to a planet sweeps out equal areas in equal times [@kepler1609]. This is **Kepler's second law**. Near the Sun the line is short, so the planet must move faster, @fig:amo-kepler.

::: figure fig:amo-kepler {fig=s15-12-kepler width=0.5 interactive=amo-kepler}
A planet on an ellipse round the Sun, drawn far more stretched than the orbit of the Earth. The two shaded areas are swept in equal times, and they are equal. Look at the arrows of the velocity at the nearest and at the furthest point.
:::

The law follows from the conservation of angular momentum. The pull of the Sun points at the Sun, so it has no lever arm and no torque about the Sun, by @eq:trq-torque. The pulls of the other planets are small. So the angular momentum of the planet about the Sun, $L = m v r_\perp$ by @eq:amo-point, stays the same.

In a short time $\Delta t$, the line from the Sun sweeps a thin triangle with the base $v\,\Delta t$ and the height $r_\perp$. Its area is $\frac{1}{2} r_\perp v\,\Delta t = L\,\Delta t/(2m)$, so equal times give equal areas.

At the nearest and the furthest point, the velocity is at right angles to the line from the Sun, so $r_\perp = r$. The mass cancels from $m v_1 r_1 = m v_2 r_2$:
$$ v_1 r_1 = v_2 r_2 . $$ {#eq:amo-kepler}
Here $r_1$ and $r_2$ are the distances from the Sun at these points, and $v_1$ and $v_2$ are the speeds there. In @fig:amo-kepler, the nearest point is a third as far from the Sun as the furthest, so the planet moves three times as fast there.

::: example ex:amo-earth-orbit (The Earth in January and July)
The Earth is nearest the Sun in early January, at 147.1 million km, and furthest in early July, at 152.1 million km. Its speed at the nearest point is \qty{30.29}{km/s}. Find its speed at the furthest point.

Inputs: $r_1 = \qty{147.1e6}{km}$; $r_2 = \qty{152.1e6}{km}$; $v_1 = \qty{30.29}{km/s}$ [@williams2024earth].

Estimate: $r_2$ is about 3 % larger than $r_1$, so $v_2$ is about 3 % smaller, near \qty{29.3}{km/s}.

*The speed.* By @eq:amo-kepler,
$$ v_2 = v_1 \frac{r_1}{r_2} = \qty{30.29}{km/s} \times \frac{\qty{147.1e6}{km}}{\qty{152.1e6}{km}} = \qty{29.29}{km/s} . $$

Units: the two distances cancel, so $v_2$ has the unit of $v_1$.

Check: the NASA fact sheet gives both speeds, \qty{30.29}{km/s} and \qty{29.29}{km/s} [@williams2024earth]. For a circle, $r_1 = r_2$, and the speed would not change.
:::

## A spinning wheel

Angular momentum has a direction as well as a size: the direction of the axis of the turn. A bicycle wheel that spins fast is hard to tip over. Its angular momentum points along the axle, and a large $L$ needs a large torque to change its direction quickly. At university level, M1 Chapter 9 shows how such a wheel turns slowly sideways under its weight, and M1 Chapter 12 treats orbits.

::: check chk:amo-earth
1. The Earth shrinks a little, so that its $I$ falls by 1 % while its $L$ stays the same. Does the day grow longer or shorter, and by about how much?
2. The Moon moves away by \qty{38.3}{mm} each year. How far does it move in 1000 years?
3. At \qty{1.8}{ms} per century, after how many years is the day \qty{9}{ms} longer?
4. Why does the pull of the Sun not change the angular momentum of a planet about the Sun?
5. A comet passes its nearest point, \qty{1.0e8}{km} from the Sun, at \qty{51}{km/s}. Its furthest point is \qty{5.0e9}{km} from the Sun. Find its speed there.
:::
