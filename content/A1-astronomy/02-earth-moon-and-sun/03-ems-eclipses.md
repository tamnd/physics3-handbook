---
title: Eclipses
---

Most full Moons shine all night, but now and then one turns dark and red. The reason is a shadow: an eclipse happens when one body passes into the shadow of another. In an **eclipse of the Sun**, the shadow of the Moon falls on the Earth. In an **eclipse of the Moon**, the Moon passes through the shadow of the Earth. We find the size of the two shadows from similar triangles, and then see why eclipses do not happen every month. The eclipse of the Moon of @fig:ems-opening and two eclipses of the Sun to come test the geometry.

## The umbra and the penumbra

A lamp that is a point casts one sharp shadow. But the Sun is not a point, so a sphere lit by the Sun casts two shadows, @fig:ems-umbra. In the **umbra** no part of the Sun can be seen: the sphere hides all of it. The umbra is a cone that narrows behind the sphere and ends at a tip. Around it lies the **penumbra**, where the sphere hides only part of the Sun. This cone widens behind the sphere.

::: figure fig:ems-umbra {fig=a1-02-umbra width=1}
The umbra and the penumbra of a sphere of radius $R$ at the distance $d$ from the Sun, of radius $R_\odot$. The outer lines that touch both spheres on the same side bound the umbra, a cone of length $L$. The lines that cross between the two spheres bound the penumbra. At the distance $x$ behind the sphere the umbra has the radius $r_u$ and the penumbra the radius $r_p$. The sizes are not to scale.
:::

::: derivation der:ems-shadows (The size of the umbra and the penumbra)
Take the line from the centre of the Sun through the centre of the sphere as the axis. Draw a line that touches the Sun at the height $R_\odot$ above the axis and the sphere at the height $R$ on the same side. It meets the axis at the tip of the umbra, at the distance $L$ behind the sphere. The angles at the tip are small, so the touching points are at the distances $d + L$ and $L$ from the tip, and by similar triangles
$$ \frac{R_\odot}{d + L} = \frac{R}{L} , \qquad L = \frac{R}{R_\odot - R}\,d . $$ {#eq:ems-umbra-length}
At the distance $x$ behind the sphere the radius of the umbra falls in proportion, $r_u = R(1 - x/L)$. The penumbra is bounded by the line that touches the Sun above the axis and the sphere below it. It crosses the axis between the two bodies, at the distance $dR/(R_\odot + R)$ in front of the sphere, and the same similar triangles give
$$ r_u = R - x\,\frac{R_\odot - R}{d} , \qquad r_p = R + x\,\frac{R_\odot + R}{d} . $$ {#eq:ems-shadow-radii}
For $x = 0$ both are $R$, the size of the sphere. The umbra shrinks and the penumbra grows at the rates set by the angular size of the Sun seen from the sphere, $(R_\odot \mp R)/d$.
:::

How large are these shadows for the Earth? Take $R = \const{R_E_mean}$, the radius of the Sun $R_\odot = \const{R_sun}$ and $d = \const[4]{au}$. Then @eq:ems-umbra-length gives an umbra $\qty{1.383e6}{km}$ long, 3.6 times the distance of the Moon. At the mean distance of the Moon, $x = \qty{384400}{km}$, @eq:ems-shadow-radii gives
$$ r_u = \qty{6371}{km} - \qty{384400}{km} \times \frac{\qty{689329}{km}}{\qty{1.496e8}{km}} = \qty{6371}{km} - \qty{1771}{km} = \qty{4600}{km} , $$
and $r_p = \qty{8175}{km}$. The radius of the Moon is $\qty{1737.4}{km}$ [@williams2024], so the umbra of the Earth at the Moon is 2.65 times as wide as the Moon. So a Moon that passes through the middle of the umbra stays inside it for more than an hour and a half.

Now turn to the shadow of the Moon. At new Moon the Sun is $\qty{1.4921e8}{km}$ away, its mean distance from the Earth less that of the Moon. Then @eq:ems-umbra-length gives an umbra only $\qty{373600}{km}$ long. The Moon is on average $\qty{384400}{km}$ from the centre of the Earth and $\qty{378000}{km}$ from the nearest point of its surface. So at its mean distance the umbra of the Moon ends before it reaches the ground. Only when the Moon is nearer than average does its umbra touch the Earth, and then it covers a spot a few hundred kilometres wide.

## Three kinds of eclipse of the Sun

What you see depends on the part of the shadow that passes over you. Where the umbra of the Moon touches the Earth, the whole Sun is hidden: a *total eclipse* of the Sun. Where the penumbra falls, a part of the Sun is hidden: a partial eclipse. When the Moon is far, its umbra ends in space. Then those on the line of the shadow see a ring of the Sun around the Moon. This is an *annular eclipse*, from the Latin word for a ring. @fig:ems-eclipse-kinds shows the three cases.

::: figure fig:ems-eclipse-kinds {fig=a1-02-eclipse-kinds width=1}
The kinds of eclipse. (a) A total eclipse of the Sun: the umbra of the Moon reaches the Earth, and around it the penumbra gives a partial eclipse. (b) An annular eclipse of the Sun: the umbra ends before the Earth, and the cone beyond its tip gives a ring of Sun around the Moon. (c) An eclipse of the Moon: the Moon passes through the penumbra and the umbra of the Earth, and the eclipse is penumbral, partial or total. Not to scale.
:::

Which of the three happens at a given eclipse? The test is the **angular size** of the two bodies, the angle that each covers in the sky. For a sphere of radius $R$ at the distance $d$ the angular diameter is $2\arcsin(R/d) \approx 2R/d$. @fig:ems-angular-sizes plots both over 2026 and 2027 from Horizons. The Moon ranges from $\qty{29.4}{′}$ to $\qty{33.5}{′}$, because its distance ranges from $\qty{356700}{km}$ to $\qty{406600}{km}$. The Sun ranges from $\qty{31.4}{′}$ to $\qty{32.5}{′}$. The two ranges overlap, so sometimes the Moon looks larger than the Sun and sometimes smaller. A total eclipse needs a Moon larger than the Sun, and an annular eclipse a Moon smaller.

::: figure fig:ems-angular-sizes {fig=a1-02-angular-sizes width=0.9}
The angular diameters of the Moon and the Sun seen from the centre of the Earth over 2026 and 2027, from JPL Horizons. The Moon swings with its distance, once in each anomalistic month of 27.55 days; the Sun changes slowly through the year, largest in early January. The marks are the four eclipses of the Sun of these years. The annular eclipses of 17 February 2026 and 6 February 2027 have the Moon smaller than the Sun, and the total eclipses of 12 August 2026 and 2 August 2027, with the Moon larger.
:::

But the angular sizes from the centre of the Earth are a guide, not the full answer. An observer who sees the Moon overhead is one radius of the Earth nearer to it, and sees it about 1.7 percent larger. That is why some eclipses are annular at the ends of the path and total in the middle.

## Why not every month?

If the Moon moved in the plane of the orbit of the Earth, every new Moon would bring an eclipse of the Sun. Every full Moon would bring one of the Moon. But the orbit of the Moon is tilted by $\qty{5.145}{°}$ to the ecliptic [@williams2024]. The two points where it crosses the ecliptic are the *nodes*. So at most new Moons the Moon passes above or below the Sun. At most full Moons it passes above or below the shadow of the Earth, @fig:ems-nodes. In the Horizons data of 2026 and 2027 the latitude of the Moon, its angle from the ecliptic, reaches $\qty{5.29}{°}$. That is more than the tilt, because the Sun pulls the orbit and makes the tilt change a little through the year.

::: figure fig:ems-nodes {fig=a1-02-nodes width=1 interactive=ems-node}
The tilted orbit of the Moon and the eclipse seasons, seen at a slant. The orbit of the Moon is tilted by $\qty{5.1}{°}$ to the plane of the orbit of the Earth and crosses it at the two nodes. The line of the nodes keeps its direction in space for a year, apart from a slow turn. Near the two places of the Earth where the line points to the Sun, an eclipse season, the new Moon and the full Moon fall near the nodes and eclipses happen. At the two places a quarter of a year away the new Moon passes above or below the Sun. The tilt is enlarged and the sizes are not to scale.
:::

How near a node must the Moon be? Seen from the centre of the Earth, the Moon at a syzygy (a new or full Moon) has the latitude $\beta$. At a full Moon, the Moon touches the umbra of the Earth when $\beta$ is small enough. The limit is the sum of the angular radius of the umbra and that of the Moon. With the mean distances these are $\qty{0.696}{°}$ and $\qty{0.259}{°}$, so an eclipse of the Moon in the umbra needs $|\beta| < \qty{0.955}{°}$. Our umbra is between 1 and 2 percent larger than @eq:ems-shadow-radii gives, because the air of the Earth darkens a ring around the shadow. The eclipse tables of NASA allow for it, and enlarge the shadow by a rule of André Danjon [@espenak2026]. At a new Moon some part of the Earth sees the Moon touch the Sun when $|\beta| < \qty{1.47}{°}$. This limit is wider because observers on the Earth see the Moon from places up to one radius of the Earth away. The parallax of the Moon, $\qty{0.95}{°}$, adds to the sum of the radii of the Moon and the Sun.

The latitude of the Moon at a syzygy depends on the angle $u$ from the node: $\tan\beta = \tan i \sin u$, with $i = \qty{5.145}{°}$. So the umbra of the Earth can be reached only within $u = \qty{10.7}{°}$ of a node, and an eclipse of the Sun only within $\qty{16.6}{°}$. The Sun moves past the nodes at $\qty{1.04}{°}$ a day, so the windows last 20.5 days for the Moon and 32 days for the Sun. A synodic month is 29.5 days, shorter than the window for the Sun but longer than the one for the Moon. So every eclipse season has at least one eclipse of the Sun, and sometimes two. But it may have no eclipse of the Moon in the umbra. @fig:ems-eclipse-limits tests this on the 50 syzygies of 2026 and 2027.

::: figure fig:ems-eclipse-limits {fig=a1-02-eclipse-limits width=0.9}
The latitude of the Moon at every new Moon (filled dots) and full Moon (open dots) of 2026 and 2027, from Horizons. The bands are the limits for an eclipse of the Sun, $|\beta| < \qty{1.47}{°}$, and for an eclipse of the Moon in the umbra, $|\beta| < \qty{0.955}{°}$, and in the penumbra, $|\beta| < \qty{1.49}{°}$. The points inside the bands come in two seasons a year, in February and March and in July and August, and they are the nine eclipses of these years.
:::

The nine syzygies inside the bands are the nine eclipses of 2026 and 2027 in the tables of NASA [@espenak2026]. For the Sun they are the annular eclipses of 17 February 2026 ($\beta = -\qty{0.93}{°}$) and 6 February 2027 ($-\qty{0.27}{°}$). Then come the total eclipses of 12 August 2026 ($\qty{0.90}{°}$) and 2 August 2027 ($\qty{0.15}{°}$). For the Moon they are the total eclipse of 3 March 2026 ($-\qty{0.36}{°}$) and the partial one of 28 August 2026 ($\qty{0.47}{°}$). The rest are the eclipses of the Moon in the penumbra only of 20 February, 18 July and 17 August 2027 ($-\qty{1.06}{°}$, $-\qty{1.43}{°}$ and $\qty{1.16}{°}$). The closest misses give no eclipse: the new Moon of 19 March 2026 ($\qty{1.75}{°}$) and the full Moon of 22 January 2027 ($\qty{1.66}{°}$). The line of the nodes turns westward once in 18.6 years, so the seasons come about 19 days earlier each year.

## The eclipse of the Moon of 7 September 2025

How well does this geometry work? The eclipse of @fig:ems-opening tests it in detail. We take the positions of the Sun and the Moon every 2 minutes from JPL Horizons [@horizons2026]. For the shadow we use @eq:ems-shadow-radii, enlarged by the rule of the NASA tables. From them we find the moments when the edge of the Moon meets the edge of the umbra, @fig:ems-lunar-eclipse-2025. The times agree with the NASA tables [@espenak2026] to 7 seconds.

::: figure fig:ems-lunar-eclipse-2025 {fig=a1-02-lunar-eclipse-2025 width=1}
The eclipse of the Moon of 7 September 2025, computed from JPL Horizons every 2 minutes. (a) The distance from the centre of the Moon to the centre of the shadow over the night. The four contacts with the umbra, U1 to U4, come where it equals the radius of the umbra plus or minus that of the Moon. (b) The contact times computed here, in UT, and those of NASA [@espenak2026]. U1 16:27:07 against 16:27:02, U2 17:30:45 against 17:30:41, U3 18:52:54 against 18:52:47, and U4 19:56:33 against 19:56:26. The partial phase lasts 209 min and the total phase 82 min.
:::

::: example ex:ems-lunar-2025 (How long the Moon stays in the shadow)
At the middle of the eclipse of 7 September 2025, the radius of the umbra is $\qty{0.736}{°}$ and that of the Moon is $\qty{0.269}{°}$. Then the centre of the Moon passes $\qty{0.272}{°}$ from the centre of the umbra. The Moon moves through the shadow at $\qty{0.555}{°}$ an hour. Find how long the total and the partial phases last.

Treat the path of the Moon as a straight line across a circle. Let $s_u$ and $s_M$ be the angular radii of the umbra and the Moon. The total phase lasts while the centre of the Moon is within $s_u - s_M = \qty{0.467}{°}$ of the centre of the umbra. On a line at the distance $b = \qty{0.272}{°}$ from the centre, this is a chord of half length
$$ \sqrt{(\qty{0.467}{°})^2 - (\qty{0.272}{°})^2} = \qty{0.380}{°} . $$
The Moon takes $2 \times \qty{0.380}{°}/(\qty{0.555}{°/h}) = \qty{1.37}{h} = \qty{82}{min}$ to cross it. The partial phase lasts while the centre is within $s_u + s_M = \qty{1.005}{°}$; the chord has the half length $\qty{0.967}{°}$, and it takes $\qty{3.48}{h} = \qty{209}{min}$. NASA gives 1 h 22 min and 3 h 29 min [@espenak2026]. The depth of the Moon inside the umbra at the middle, as a fraction of its diameter, is the umbral magnitude, $(s_u + s_M - b)/(2s_M) = 1.36$; NASA gives 1.3619.
:::

## The shadow of the Moon on the Earth

The same formulas give the size of the shadow of the Moon on the ground. The eclipse of the Sun of 2 August 2027 is total along a line across the south of Spain, North Africa and Arabia. At its greatest, about 10:07 UT, the Moon is $\qty{357384}{km}$ from the centre of the Earth and the Sun $\qty{151828583}{km}$. The axis of the shadow passes $0.142$ radii of the Earth from the centre of the Earth. It meets the ground near Luxor in Egypt, @fig:ems-umbra-on-earth.

::: example ex:ems-umbra-width (The width of the shadow of the Moon)
On 2 August 2027, at 10:07 UT, the ground point on the axis of the shadow is $x = \qty{351073}{km}$ from the centre of the Moon. The Moon is $\qty{151471200}{km}$ from the Sun. Find the diameter of the umbra on the ground, with the shadow falling straight down.

By @eq:ems-shadow-radii with $R = \qty{1737.4}{km}$ and $R_\odot = \const{R_sun}$,
$$ r_u = \qty{1737.4}{km} - \qty{351073}{km} \times \frac{\qty{693963}{km}}{\qty{151471200}{km}} = \qty{1737.4}{km} - \qty{1608.4}{km} = \qty{129.0}{km} . $$
The diameter of the umbra is $\qty{258}{km}$. NASA gives the width of the path at the greatest eclipse as $\qty{258}{km}$ [@espenak2026]. The shadow moves over the ground at about $\qty{0.67}{km/s}$, so it takes about 385 s to pass a point on the central line. NASA gives 6 min 23 s, 383 s. Here the Sun stands high, so the shadow falls nearly straight down. Near the ends of the path the shadow falls at a slant, makes a longer oval, and moves faster.
:::

::: figure fig:ems-umbra-on-earth {fig=a1-02-umbra-on-earth width=0.9}
The shadow of the Moon on the Earth on 2 August 2027 at 10:07 UT, the greatest eclipse, computed from Horizons. The Earth as seen from the Sun, with the umbra (black, 258 km across, enlarged in the box) near Luxor. The penumbra (grey) covers south-east and central Europe, the north-east and east of Africa, and western Asia. Inside the penumbra the Sun is partly hidden. Not to scale in the box.
:::

As the Earth turns and the Moon moves, the umbra sweeps a long narrow path. @fig:ems-eclipse-paths shows the central lines of the two total eclipses of 2026 and 2027. We compute them from Horizons, by meeting the axis of the shadow with the ellipsoid of the Earth every minute. The greatest eclipse of 12 August 2026 falls off the west coast of Iceland at about 17:46 UT. Its totality lasts about 2 min 19 s. The greatest eclipse of 2 August 2027 falls near Luxor at about 10:07 UT, with about 6 min 26 s. NASA gives 2 min 18 s and 6 min 23 s [@espenak2026]. Neither path crosses Vietnam.

::: figure fig:ems-eclipse-paths {fig=a1-02-eclipse-paths width=1}
The central lines of the total eclipses of the Sun of 12 August 2026 (solid) and 2 August 2027 (dashed) on a map of part of the world. They are computed from JPL Horizons every minute, with a dot every 15 minutes. The path of 2026 runs from Siberia over the Arctic to Greenland, Iceland and Spain. The path of 2027 runs from the Atlantic over the south of Spain, North Africa, Egypt and Arabia to the Indian Ocean. The open circles mark the greatest eclipse of each, at 65.2° N, 25.2° W and at 25.4° N, 33.3° E.
:::

## The saros

When will a similar eclipse come again? The Babylonians found that eclipses repeat after 223 synodic months [@espenak2026]. The cycle is now called the **saros**. It works because three months nearly agree. The Moon returns to the same phase after one synodic month and to the same node after one draconic month of 27.212221 days. It returns to the same distance after one anomalistic month of 27.554550 days. Then
$$ 223 \times \qty{29.530589}{d} = \qty{6585.321}{d} , \quad 242 \times \qty{27.212221}{d} = \qty{6585.357}{d} , \quad 239 \times \qty{27.554550}{d} = \qty{6585.537}{d} . $$
After 6585.32 days, 18 years and 11 days, the new Moon falls at nearly the same place relative to the node. It is also at nearly the same distance, @fig:ems-saros. So the eclipse comes back with nearly the same shape and length. But the extra 0.32 day means that the Earth has turned a third of a turn more. So the path lies a third of the way around the world to the west. The total eclipse of 2 August 2027 comes one saros after the eclipse of 22 July 2009 over India and China. That was the longest total eclipse of this century. Both belong to the series that NASA numbers 136 [@espenak2026]. The eclipse of the Moon of 7 September 2025 belongs to series 128, one saros after the total eclipse of 28 August 2007.

::: figure fig:ems-saros {fig=a1-02-saros width=0.9}
Why the saros works. The number of synodic, draconic and anomalistic months that fit in a time, near 6585 days: 223 synodic, 242 draconic and 239 anomalistic months end within 0.22 day of one another (the three marks). The draconic month is the return to the node, the anomalistic month the return to the perigee.
:::

::: check chk:ems-eclipses
1. Why is there no eclipse of the Moon at every full Moon?
2. On some day the Moon is $\qty{405000}{km}$ away and its angular diameter is smaller than that of the Sun. If an eclipse of the Sun happens that day on the central line, what kind is it?
3. An eclipse of the Sun is seen in some place. Roughly when will a similar eclipse happen next, and where?
:::
