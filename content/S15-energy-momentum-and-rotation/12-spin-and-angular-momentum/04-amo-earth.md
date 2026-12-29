---
title: The spinning Earth
---

The Earth is a turning body too, and it holds a huge angular momentum. This section finds it and shows how the tides slowly take it away. Then the same conservation law explains why a planet moves faster near the Sun.

## The spin of the Earth

The Earth turns once relative to the stars in \qty{86164}{s}, so $\omega = \qty{7.292e-5}{rad/s}$, as in @ex:rot-equator. Its mass is $M = \qty{5.97e24}{kg}$, and its mean radius is $R = \const{R_E_mean}$. A uniform ball would have $I = 0.4 M R^2$, by @tbl:moi-shapes, but the measured value is smaller [@williams2024earth]:
$$ I = 0.3308\, M R^2 = \qty{8.02e37}{kg m^2} . $$

So the mass of the Earth is concentrated toward its centre, in a core of iron much denser than the rock near the surface. By @eq:amo-l, the spin angular momentum of the Earth is
$$ L = I\omega = \qty{8.02e37}{kg m^2} \times \qty{7.292e-5}{rad/s} = \qty{5.85e33}{kg m^2/s} . $$

Seen from above the North Pole, the Earth turns counterclockwise, so this $L$ is positive. Only small outside torques act on the Earth, so one day is the same as the next to within a few thousandths of a second. But small torques add up over a long time.

## Tides slow the spin

The Moon pulls harder on the near side of the Earth than on its centre, and harder on the centre than on the far side. So the oceans rise in two bulges, one toward the Moon and one away from it: the tides. The Earth turns under the bulges once a day, much faster than the Moon goes round. Friction drags the bulges forward with the spin, so they sit a little ahead of the line to the Moon, @fig:amo-tides.

::: figure fig:amo-tides {fig=s15-12-tides width=0.85}
The Earth and the Moon seen from above the North Pole, not to scale. The Earth turns counterclockwise, faster than the Moon goes round it. The tidal bulges are carried ahead of the line to the Moon; the figure draws this angle much larger than it is. The Moon pulls harder on the near bulge than on the far bulge, so the net torque slows the spin. The near bulge pulls the Moon forward along its orbit.
:::

How can bulges of water slow a whole planet? The pull of the Moon on the near bulge points a little against the spin, and its line misses the axis of the Earth. So it has a lever arm and gives a torque against the spin, by @eq:trq-torque. The pull on the far bulge gives a torque with the spin, but it is weaker, because the far bulge is further from the Moon. So the net torque is against the spin, and by @eq:amo-torque the day grows longer.

In turn, the near bulge pulls the Moon forward along its orbit. The angular momentum of the Moon about the Earth grows, and the Moon moves out to a larger orbit. Laser beams that bounce off mirrors on the Moon show that it moves away by \qty{38.30}{mm} each year [@williams2016].

The two torques are equal in size and opposite in sign. For the system of the Earth and the Moon, they are internal, so the total angular momentum stays the same, as in @sec:amo-conservation. The spin of the Earth passes angular momentum to the orbit of the Moon. The Sun raises tides too, with a smaller torque of its own. The energy is not conserved in this way: the friction of the tides turns kinetic energy of the spin into heat.

## The length of the day

The International Earth Rotation and Reference Systems Service (IERS) measures the turn of the Earth with radio telescopes, satellites and atomic clocks [@iers-eop20c04]. It gives the excess length of the day: the length of the day, from noon to noon, minus \qty{86400}{s}. @fig:amo-lod shows its monthly means from 1962 to 2026.

::: figure fig:amo-lod {fig=s15-12-lod width=1}
The excess length of the day, the length of the day minus \qty{86400}{s}, in milliseconds, from the IERS record [@iers-eop20c04]. The thin grey line shows the monthly means, and the coloured line the means over 12 months. The dashed line has the slope of the slow growth from the tides, \qty{1.8}{ms} per century [@stephenson2016]. Only its slope counts, not its height.
:::

The record does not show the growth from the tides. The day was longest about 1972, \qty{3.1}{ms} more than \qty{86400}{s}, and shortest about 2022, \qty{0.3}{ms} less. A straight line through the whole record falls by about \qty{4}{ms} per century (math3:S14, Chapter 9). So over these 64 years, the day grew shorter on the whole.

Other causes make these swings. Over decades, the liquid iron core trades angular momentum with the rocky mantle, and the oceans and the air trade it too. Each year brings a season of about $\pm\qty{0.4}{ms}$. When the winds blow more strongly toward the east, they gain angular momentum. The solid Earth loses the same amount, so it turns more slowly and the day grows longer.

Over centuries, the tides win. Records of eclipses back to 720 BC show that the day has grown longer by \qty{1.8}{ms} per century on average [@stephenson2016]. The tides by themselves would give 2.3 to \qty{2.4}{ms} per century [@stephenson2016; @williams2016]. The difference comes from a change of shape. Since the last ice age, the ground under the old ice sheets has risen, and the Earth has become a little rounder. This made its $I$ a little smaller, so its $\omega$ grew, by @eq:amo-conservation.

::: example ex:amo-day (A longer day)
At \qty{1.8}{ms} each century, how much longer is the day after 100 years, and after 2000 years? Compare the growth over the 64 years of @fig:amo-lod with the swing of the record.

Inputs: \qty{1.8}{ms} per century; 100, 2000 and 64 years; the longest mean over 12 months, \qty{3.14}{ms}, and the shortest, \qty{-0.29}{ms}.

Estimate: 2000 years are 20 centuries, and 20 times about \qty{2}{ms} is about \qty{40}{ms}.

*After 100 and 2000 years.* One century adds \qty{1.8}{ms}, and twenty centuries add $20 \times \qty{1.8}{ms} = \qty{36}{ms}$.

*Over the record.* The 64 years are 0.64 of a century, so the tides add $0.64 \times \qty{1.8}{ms} = \qty{1.152}{ms}$, about \qty{1.15}{ms}.

*The swing.* The means range from \qty{-0.29}{ms} to \qty{3.14}{ms}, a swing of \qty{3.43}{ms}. This is $3.43/1.15 = 3.0$ times the growth from the tides.

Units: ms per century times centuries gives ms.

Check: after zero years the change is zero, and it grows in proportion to the time. Even \qty{36}{ms} is only about 4 parts in 10 million of a day. Over 64 years, the swings hide the growth from the tides, and only records of many centuries show it.
:::

## Equal areas in equal times

A planet moves round the Sun on an ellipse. From the measured places of Mars, Kepler found that the line from the Sun to a planet sweeps out equal areas in equal times [@kepler1609]. This is **Kepler's second law**. Near the Sun the line is short, so the planet must move faster to sweep the same area, @fig:amo-kepler.

::: figure fig:amo-kepler {fig=s15-12-kepler width=0.9 interactive=amo-kepler}
A planet on an ellipse round the Sun, drawn far more stretched than the orbit of the Earth. The two shaded areas are swept in equal times, each a twelfth of the period, and they are equal. The planet is 3 times closer to the Sun at the nearest point than at the furthest point, so it moves 3 times faster there.
:::

The law follows from the conservation of angular momentum. The pull of the Sun points straight at the Sun. So its lever arm about the Sun is zero, and so is its torque, by @eq:trq-torque. The pulls of the other planets are small. So the angular momentum of the planet about the Sun, $L = m v r_\perp$ by @eq:amo-point, stays the same.

In a short time $\Delta t$, the planet moves the distance $v\,\Delta t$, and the line from the Sun sweeps a thin triangle. Its base is $v\,\Delta t$, and its height is $r_\perp$, the distance from the Sun to the line of motion. So its area is $\frac{1}{2} r_\perp v\,\Delta t = L\,\Delta t/(2m)$. Both $L$ and $m$ stay the same, so equal times give equal areas.

At the nearest and the furthest point, the velocity is at right angles to the line from the Sun, so $r_\perp = r$. The same $L$ at these two points gives $m v_1 r_1 = m v_2 r_2$, and the mass cancels:
$$ v_1 r_1 = v_2 r_2 . $$ {#eq:amo-kepler}
Here $r_1$ and $r_2$ are the distances from the Sun at these points, and $v_1$ and $v_2$ are the speeds there.

::: example ex:amo-earth-orbit (The Earth in January and July)
The Earth is nearest the Sun in early January, at 147.1 million km, and furthest in early July, at 152.1 million km. Its speed at the nearest point is \qty{30.29}{km/s}. Find its speed at the furthest point.

Inputs: $r_1 = \qty{147.1e6}{km}$; $r_2 = \qty{152.1e6}{km}$; $v_1 = \qty{30.29}{km/s}$ [@williams2024earth].

Estimate: $r_2$ is about 3 % larger than $r_1$, so $v_2$ is about 3 % smaller, near \qty{29.3}{km/s}.

*The speed.* By @eq:amo-kepler,
$$ v_2 = v_1 \frac{r_1}{r_2} = \qty{30.29}{km/s} \times \frac{\qty{147.1e6}{km}}{\qty{152.1e6}{km}} = \qty{30.29}{km/s} \times 0.9671 = \qty{29.29}{km/s} . $$

Units: the two distances cancel, so $v_2$ has the unit of $v_1$.

Check: the NASA fact sheet gives both speeds, \qty{30.29}{km/s} and \qty{29.29}{km/s} [@williams2024earth], so they agree. For a circle, $r_1 = r_2$ and the speed does not change. The orbit of the Earth is close to a circle, so its speed changes by only \qty{1.00}{km/s}.
:::

## A spinning wheel

A bicycle wheel that spins fast is hard to tip over. Its angular momentum has a direction, along the axle. A torque is needed to change that direction, and a large $L$ needs a large torque for a quick change. So a spinning wheel or a top stays upright. At university level, M1 Chapter 9 shows how such a wheel turns slowly sideways under its weight. It also follows the length of the day in more detail. M1 Chapter 12 treats orbits, and S17 finds Kepler's third law from gravitation.

::: check chk:amo-earth
1. The Earth shrinks a little, so that its $I$ falls by 1 % while its $L$ stays the same. Does the day grow longer or shorter, and by about how much?
2. The Moon moves away by \qty{38.3}{mm} each year. How far does it move in 1000 years?
3. At \qty{1.8}{ms} per century, after how many years is the day \qty{9}{ms} longer?
4. Why does the pull of the Sun not change the angular momentum of a planet about the Sun?
5. A comet passes its nearest point, \qty{1.0e8}{km} from the Sun, at \qty{50}{km/s}. Its furthest point is \qty{5.0e9}{km} from the Sun. Find its speed there.
:::
