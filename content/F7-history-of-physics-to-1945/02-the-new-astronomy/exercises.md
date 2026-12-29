---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. Angles are in degrees and minutes of arc, and Kepler's distances are in parts of a radius of 100 000, unless an exercise says otherwise. The solutions are at the end of the chapter.

## Three systems and a comet

::: exercise exr:nas-equant (Where the equant puts a planet) {level=1 kind=computation}
A planet moves on a circle of radius 1 with centre $C$ at the origin. The Earth is at $(-0.1, 0)$ and the equant $Q$ at $(0.1, 0)$, as in @fig:exr-nas-equant. The line from $Q$ to the planet $P$ has turned $90°$ from the positive $x$ axis. (a) Find the coordinates of $P$. (b) Find the angle of $P$ from the positive $x$ axis as seen from $C$ and as seen from the Earth. (c) A uniform motion about $C$ would have turned $90°$ in the same time. Is the planet ahead of that point or behind it, as seen from the Earth?
:::

::: figure fig:exr-nas-equant {fig=f7-02-exr-equant width=0.5 alt="A circle of radius 1 with its centre C at the origin of x and y axes. A point marked Earth at minus 0.1 and a point marked Q at plus 0.1 on the x axis. A vertical line rises from Q to a point P on the circle, and the right angle at Q is marked 90 degrees. Thin lines join P to C and to the Earth."}
An equant with $e = 0.1$. The line from $Q$ has turned $90°$ and meets the circle at $P$.
:::

::: exercise exr:nas-frames (Mars in two frames) {level=2 kind=derivation}
Take the orbits of the Earth and of Mars about the Sun as circles of radius 1 au and 1.52 au in one plane. (a) Write the position of Mars seen from the Earth in the frame of Copernicus and in Tycho's frame. Show that they are the same vector. (b) Find the least and the greatest distance of Mars from the Earth. (c) In Tycho's frame the Sun goes round the Earth on a circle of radius 1 au. Mars goes round the Sun on a circle of radius 1.52 au, as in @fig:exr-nas-frames. Show that the circle of Mars, drawn about the Sun at one moment, must cross the circle of the Sun.
:::

::: figure fig:exr-nas-frames {fig=f7-02-exr-frames width=0.63 alt="A point marked Earth at the centre. A circle of radius 1 around it is labelled the Sun's circle, with a point marked Sun on it. A larger circle of radius 1.52 centred on the Sun is labelled the circle of Mars, with a point marked Mars on it. The circle of Mars crosses the Sun's circle at two points and encloses the Earth. An arrow from the Earth to Mars is labelled r_P minus r_E."}
Tycho's frame: the Sun on a circle of 1 au about the Earth, and Mars on a circle of 1.52 au about the Sun. Not to scale with any date.
:::

::: exercise exr:nas-moon-parallax (Parallax at the Moon) {level=1 kind=computation}
Tycho put the inner surface of the sphere of the Moon at 52 radii of the Earth [@brahe1922, p. 98]. (a) Use @eq:nas-daily-parallax to find the parallax of a body at 52 radii on the horizon, where $z = 90°$. (b) Do the same for 300 radii. (c) Tycho found a parallax in altitude of 57′36″ at 52 radii for his first observation of 23 November 1577, and 10′ at 300 radii [@brahe1922, pp. 100 and 105]. Find the zenith angle $z$ that each value implies, and compare the two.
:::

::: exercise exr:nas-upper-air (A comet in the upper air) {level=2 kind=estimation}
The Peripatetics put comets in the upper region of the air [@brahe1922, p. 95]. Suppose, generously, that the comet of 1577 was 10 radii of the Earth from the centre. (a) Use the rule of @ex:nas-comet-distance to estimate how much parallax would have held it back in Tycho's three hours. (b) Compare it with his observed 3′12″. (c) The rule $\pi \propto 1/d$ needs $d \gg R$. In @fig:exr-nas-parallax, find $\pi$ for $z = 90°$ with $d = 10\,R$ from @eq:nas-daily-parallax and from the small-angle form, and say whether the condition matters here.
:::

::: figure fig:exr-nas-parallax {fig=f7-02-exr-parallax width=0.63 alt="A circle for the Earth with its centre O and an observer at a point on its surface. A dashed line from O and a solid line from the observer both go to a body B outside the circle and continue to the right towards distant stars. The angle at B between the two lines is marked pi. The angle at the observer between the vertical through the observer and the line to B is marked z. The distance from O to B is marked d and the radius R."}
The daily parallax. Seen from the observer, the body $B$ is displaced against the distant stars by the angle $\pi$, compared with its direction from the centre $O$.
:::

## Kepler and the eight minutes

::: exercise exr:nas-signs-mars (Reading Kepler's table) {level=1 kind=computation}
Use @tbl:nas-oppositions. (a) Write the longitudes of oppositions I and V in degrees from Aries 0°. (b) Write their mean longitudes in degrees. (c) Find the true minus the mean longitude for each, and say which one runs ahead of its mean place.
:::

::: exercise exr:nas-mean-motion (The period of Mars from two rows) {level=2 kind=data}
Oppositions I and XII of @tbl:nas-oppositions are 8 531 days apart, counting from the start of each Julian day. (a) Check the day count. (b) About how many turns did Mars make between them? Use the mean longitudes to find the exact angle. (c) Find the period of Mars. (d) The table also gives the hours of the two oppositions. Add them to the day count and find the period again.
:::

::: exercise exr:nas-inequality (The swing of Mars about its mean place) {level=2 kind=data}
@fig:exr-nas-inequality plots the true minus the mean longitude of the twelve oppositions of @tbl:nas-oppositions against the mean longitude. For a small eccentricity $e$, the difference is close to $2e \sin(L - L_\mathrm{p})$ in radians. Here $L$ is the mean longitude and $L_\mathrm{p}$ the longitude of the perihelion. (a) Read the amplitude from the figure and estimate $e$. (b) Where does the curve cross zero going up? That is the perihelion, the point of the orbit nearest to the Sun. Find the aphelion and compare it with Kepler's 148°44′ for 1582 [@kepler1860, p. 253]. (c) Compare your $e$ with Kepler's 0.09264 [@kepler1860, p. 328].
:::

::: figure fig:exr-nas-inequality {fig=f7-02-exr-inequality width=0.84 alt="A graph of true minus mean longitude in degrees, from minus 12 to plus 12, against the mean longitude from 0 to 360 degrees. Twelve hollow marks lie between minus 10 and plus 10.7 degrees. An accent sine curve of amplitude about 10.4 degrees passes near them. It crosses zero going up near 329 degrees and going down near 149 degrees."}
True minus mean longitude for the twelve oppositions of Mars [@kepler1860, p. 241]. Hollow marks: Kepler's numbers. Accent curve: a sine fitted by least squares, with an amplitude of 10.40°.
:::

::: exercise exr:nas-lunula-modern (Lunula and offset) {level=1 kind=computation}
Take the modern eccentricity of Mars, $e = 0.0934$ (M1, @sec:keplers-laws). (a) Find the width of the lunula, $1 - b/a$, in parts of 100 000. (b) Find the distance of the Sun from the centre, $ae$, in the same parts. (c) How many times larger is the offset than the lunula? Why is the offset of the Sun the easier of the two to see in observations of direction?
:::

::: exercise exr:nas-other-planets (Smaller in the others) {level=3 kind=estimation}
Kepler wrote that the error of the bisected eccentricity is 8′ in Mars, "smaller therefore in the others" [@kepler1860, p. 258]. Take the eccentricities 0.0934 for Mars, 0.0484 for Jupiter, 0.0539 for Saturn and 0.0068 for Venus [@standish2026]. Estimate the largest error of a bisected circle for Jupiter, Saturn and Venus. Could Tycho's observations, good to about 2′, have shown it for any of them?
:::

::: exercise exr:nas-quote (What the eight minutes did) {level=1 kind=context}
A student writes: "With eight minutes of arc, Kepler showed that the orbit of Mars is an ellipse." (a) Which circle did the eight minutes rule out, according to Kepler's page 258? (b) Where in the book does the ellipse appear, and from what argument? (c) Rewrite the sentence so that it says no more than Kepler's text.
:::

## Galileo's notes on the moons of Jupiter

::: exercise exr:nas-sunset (The first hour of the night) {level=1 kind=computation}
On 12 January 1610 the Sun set at Padua at 15.876 h UT, and Galileo observed at the first hour of the night. Padua is at 11.877° E. (a) Find the time of the observation in UT. (b) Find it in local mean time, where each degree of longitude east adds 4 minutes, as in @fig:exr-nas-sunset. (c) By 2 March the Sun set at 17.017 h UT. By how much does the same "first hour" move in UT? How far could Callisto move in that time, with a swing of 9.31′ and a period of 16.68 days?
:::

::: figure fig:exr-nas-sunset {fig=f7-02-exr-sunset width=0.8 alt="Two horizontal time scales one above the other. The lower one is labelled UT and runs from 15 to 19 hours. The upper one is labelled local mean time at Padua and runs from 15.8 to 19.8 hours, shifted by 0.79 hour. A hollow mark on the UT scale at 15.876 hours is labelled sunset. An accent mark at 16.876 hours UT is labelled first hour of the night, with a vertical line up to the upper scale. A bracket between the two marks is labelled 1 hour."}
The evening of 12 January 1610 at Padua. The sunset is computed with the methods of Meeus [@meeus1998, ch. 15, 25 and 28].
:::

::: exercise exr:nas-two-maxima (Half a swing) {level=1 kind=estimation}
In Galileo's numbers Callisto was far east on 25 January and far west on 2 February. It was far east again on 10 February and far west on 17 and 18 February [@galilei1892, pp. 86 to 91]. A greatest distance east and the next one west are half a period apart. Estimate the period from each pair.
:::

::: exercise exr:nas-scale (A common factor) {level=2 kind=derivation}
Write the sum of squares of the fit of @eq:nas-elongation as $S(A, B, T) = \sum_i \bigl(x_i - A\sin(2\pi t_i/T) - B\cos(2\pi t_i/T)\bigr)^2$. (a) Every $x_i$ is multiplied by the same factor $k$. Show that $S(kA, kB, T)$ for the new data is $k^2 S(A, B, T)$ for the old data. (b) Show that the best $T$ is unchanged, and that the amplitude and the scatter $s$ are multiplied by $k$. (c) Galileo's amplitude is 11.97′ and his mean ratio to Horizons is 1.342. What amplitude does that give for Callisto, and how does it compare with the 9.31′ of the fit to Horizons?
:::

::: exercise exr:nas-callisto-radius (Callisto's swing in minutes) {level=2 kind=computation}
Callisto's orbit has a radius of 1 882 700 km [@jplsatelem2026]. On 31 January 1610 Jupiter was 4.5641 au from the Earth, with a diameter of 43.195″ [@horizons2026]. Take 1 au as 149 597 870.7 km. (a) Find Callisto's largest distance from Jupiter that night in minutes of arc. (b) Write it in diameters of Jupiter. (c) What orbit radius would Galileo's amplitude of 11.97′ give, with the same distance of Jupiter? (d) From 7 January to 2 March the distance of Jupiter grew from 4.275 au to 5.030 au [@horizons2026]. By what fraction did Callisto's swing shrink?
:::

## Marius, the dispute and the names

::: exercise exr:nas-calendars (Two calendars) {level=1 kind=computation}
In 1610 the Gregorian calendar ran ten days ahead of the Julian one (@sec:nas-marius). (a) Marius's first night was 29 December 1609 in the Julian calendar. Give the Gregorian date. (b) Galileo's first night was 7 January 1610 in the Gregorian calendar. Give the Julian date. (c) Kepler dates his first sight of a moon to the morning of 30 August 1610 "new style" [@kepler1859, p. 510]. Give the date in the old style that many of his Protestant readers still used.
:::

::: exercise exr:nas-synodic-io (The synodic period of Io) {level=1 kind=computation}
The sidereal periods of Io and Callisto are $\qty{1.769138}{d}$ and $\qty{16.689003}{d}$, and Jupiter's period is $\qty{4332.589}{d}$ [@horizons2026]. (a) Use @eq:nas-synodic-moon to find the synodic period of each moon. (b) By how many minutes does each synodic period exceed the sidereal one? (c) Marius's period of Io is within 0.1 minute of the synodic period (@tbl:nas-marius). Could he have told the two periods of Io apart? Could he for Callisto?
:::

::: exercise exr:nas-modern-law (The third law from two modern moons) {level=2 kind=data}
The mean distances of Io and Callisto from Jupiter are 421 769 km and 1 882 799 km, and their sidereal periods are $\qty{1.769138}{d}$ and $\qty{16.689003}{d}$ [@horizons2026]. (a) Find $k$ in @eq:nas-third-law from these two moons. (b) Predict the period of Callisto from that of Io with $k = 3/2$, and give the difference in minutes. (c) Compare the spread of your $k$ about $3/2$ with that of @ex:nas-two-moons. What made the difference?
:::

::: exercise exr:nas-lean (How far the moons lean) {level=2 kind=estimation}
In January 1610 the Earth stood $1.99°$ north of the plane of Callisto's orbit and $2.69°$ north of that of Ganymede. In February 1614 it stood $2.67°$ south of Callisto's plane [@horizons2026]. Take Callisto's orbit as 13.17 diameters of Jupiter and Ganymede's as 7.49. (a) When a moon passes in front of or behind Jupiter, how far does it stand north or south of the line through Jupiter, in diameters of Jupiter, for each case? (b) Turn the first answer into seconds of arc with a diameter of $\qty{43.2}{″}$. (c) Why does the lean change sign between 1610 and 1614, and why did that undo Galileo's argument of @sec:nas-marius?
:::

## The first readers

::: exercise exr:nas-thirty-times (Nearer and larger) {level=1 kind=computation}
Galileo's first telescope made things "three times nearer and nine times larger", his second "more than sixty times larger", and his best "nearly a thousand times larger, and more than thirty times nearer" [@galilei1892, p. 61], our translation. (a) Show that each pair of numbers for the first and the last instrument is one claim. (b) How many times nearer did the second make things? (c) In January 1610 Jupiter was $\qty{43.2}{″}$ across. How large did it look in the best telescope? Compare it with the Moon, about 31′ across to the naked eye.
:::

::: exercise exr:nas-horky-night (Horky's spots) {level=2 kind=data}
At 19 h UT on 25 April 1610 Jupiter was $\qty{33.9}{″}$ across. Io was 84″ east of it, and Callisto 332″ west. From 18 h to 21 h Io's distance east fell from 91″ to 65″ [@horizons2026] (data set `marius-1614`). (a) Write the distances of Io and Callisto at 19 h in diameters of Jupiter. (b) How fast did Io move, in seconds of arc an hour, and towards which side? (c) Io's largest distance that night was 100″, and it gains $203.4°$ of its circle a day, Marius's daily motion (data set `marius-1614`). Take its distance east as $100'' \cos\varphi$. Find $\varphi$ at 19 h and Io's place 24 h later. What would Horky have seen the next evening if the spots were moons, and what if they were reflections?
:::

::: exercise exr:nas-chalk (Drawings out of sight) {level=1 kind=context}
Kepler and Ursinus each drew what they saw in chalk on the wall, out of sight of the other, and then compared the drawings [@kepler1859, p. 511]. (a) Which kind of error does the rule guard against? (b) Name one error that it cannot catch, using what Kepler says about the Elector's telescope [@kepler1859, p. 510]. (c) Which later step in Kepler's report guards against that second kind?
:::

## Lab: the outer moon in binoculars

::: exercise exr:nas-lab-cut (Where to put the cut) {level=2 kind=estimation}
Ganymede swings out to 7.4 diameters of Jupiter and Callisto to 13.2 (@sec:nas-moons-lab). (a) In the simulated record every reading is the true distance times 0.913. How far out do Ganymede and Callisto then reach? Is the cut at 8 diameters safe? (b) Suppose instead that your readings came out 1.342 times too large, as Galileo's minutes did. Is the cut at 8 still safe? Give the range of cuts that would be. (c) Galileo put his cut at 9′ with a largest distance of 14′, and the lab puts it at 8 with an amplitude of 12.03. Compare the two cuts as fractions of the swing.
:::

::: exercise exr:nas-lab-line (The turning line in your record) {level=3 kind=data}
The fit to the simulated record of @sec:nas-moons-lab gave an elongation period of $\qty{16.594}{d} \pm \qty{0.046}{d}$, and Galileo's numbers gave $\qty{16.613}{d} \pm \qty{0.159}{d}$. The period of Callisto's orbit is $\qty{16.690}{d}$ [@jplsatelem2026]. Near opposition the line from the Earth to Jupiter turns westward at a rate $\omega$, in degrees a day, so the elongation period $T$ obeys $1/T = 1/T_\mathrm{orb} + \omega/360°$. (a) Find $\omega$ from the simulated record, with its uncertainty, and say how many standard errors it lies from zero. (b) Do the same for Galileo's numbers. (c) Horizons gives $\qty{16.598}{d}$ for the weeks of the lab. What $\omega$ does that imply? (d) Does your own record, worked as in the lab, show the turning of the line?
:::
