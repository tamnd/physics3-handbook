---
title: Black holes, a first look
---

On 14 September 2015, at 09:50:45 UT, two detectors in the United States shook by a tiny amount, one after the other. The first was in Louisiana and the second, 7 milliseconds later, in Washington [@abbott2016]. Each is an L of two tubes four kilometres long, and each measured the length of its arms with laser light. For a fifth of a second the arms stretched and squeezed in turn, faster and faster, and then fell still. The two records had the same shape. Nothing on the Earth could have shaken both in that way. What did?

The answer was two black holes, more than a billion light-years away, that circled each other and merged. This section explains what a black hole is, at the level of an estimate, and how big one is for a given mass. Then it gives three kinds of evidence that black holes exist. A star orbits an unseen heavy partner, the waves of that merger reach us, and two giant black holes cast shadows.

## When light cannot escape

M1 found the speed that a body needs to escape from the surface of a star of mass $M$ and radius $r$, $v_\mathrm{esc} = \sqrt{2GM/r}$ (@eq:escape-speed). The smaller the star for its mass, the larger this speed. In 1784 John Michell asked what happens when it reaches the speed of light [@michell1784]. Then not even light could leave, and the star would be dark.

Set $v_\mathrm{esc} = c$ and solve for the radius. This gives the **Schwarzschild radius**,
$$
R_\mathrm{S} = \frac{2GM}{c^2}.
$$ {#eq:die-schwarzschild-radius}
Michell's argument is only a guess, because the escape speed of M1 uses Newton's gravity, and light does not slow down as a ball does. The right answer comes from Einstein's general relativity. In 1916 Karl Schwarzschild found its solution for the space around a mass, and the same radius appears in it [@schwarzschild1916]. A mass squeezed inside this radius is a **black hole**. The sphere of radius $R_\mathrm{S}$ is its event horizon. Nothing that crosses it inward, not even light, comes back out.

::: example ex:die-schwarzschild-sun (The Schwarzschild radius of the Sun and of the Earth)
Find $R_\mathrm{S}$ for the Sun, $M = \qty{1.989e30}{kg}$, and for the Earth, $M = \qty{5.972e24}{kg}$.

For the Sun,
$$
R_\mathrm{S} = \frac{2 \times \qty{6.674e-11}{N.m^2/kg^2} \times \qty{1.989e30}{kg}}{(\qty{2.998e8}{m/s})^2} = \qty{2.95e3}{m}.
$$
For the Earth, the mass is 333 000 times smaller, and so is the radius: $R_\mathrm{S} = \qty{8.9e-3}{m}$, about 9 millimetres.

The Sun would become a black hole only in a ball 6 kilometres across, and the Earth only in a marble.
:::

$R_\mathrm{S}$ grows in step with the mass. @fig:die-rs-mass shows it for the Earth, the Sun and the black hole at the centre of our galaxy, against the real size of each.

::: figure fig:die-rs-mass {fig=a1-09-rs-mass width=0.8 interactive=die-schwarzschild}
The Schwarzschild radius against the mass, on log scales: a straight line, $R_\mathrm{S} = 2GM/c^2$. Filled dots on the line mark the Earth, the Sun, Sgr A* [@gravity2022] and M87* [@eht2019]. Open dots mark true radii. The Earth and the Sun are far larger than their Schwarzschild radii; a neutron star of $1.4\,M_\odot$ and $\qty{12}{km}$ is only about three times larger [@riley2019; @miller2019]. In the moving version a slider sets the mass, and the horizon shrinks to fit inside the object.
:::

A neutron star of $1.4\,M_\odot$ has $R_\mathrm{S} = \qty{4.1}{km}$, so its radius of about 10 km is not far above it. Its neutrons hold it up, but only up to a limit. The heaviest neutron star with a well-measured mass has about $2.1\,M_\odot$ [@fonseca2021]. When the collapsing core of a massive star is heavier than about two to three solar masses, nothing known can stop it. It becomes a black hole.

## A star with an unseen partner

A black hole sends out no light, so we find one by its pull on something that we can see. Cygnus X-1 is one of the brightest sources of X-rays in the sky. Its position matched a blue supergiant star, HDE 226868. In 1972 two teams found that the star moves back and forth every 5.6 days, so it orbits a partner that we cannot see [@webster1972; @bolton1972].

The partner is small, because its X-rays flicker within a hundredth of a second [@carroll2007], and light crosses only 3000 km in that time. Gas pulled off the supergiant spirals onto it in a disk, and grows hot enough to send out X-rays, @fig:die-cygx1. Its mass follows from the orbit, as for the binaries of Chapter 8. The best value today is $21.2 \pm 2.2\,M_\odot$, from the orbit and a distance measured by parallax [@millerjones2021]. That is far above the largest mass of a neutron star. The partner is a black hole.

::: figure fig:die-cygx1 {fig=a1-09-cygx1 width=0.8}
Cygnus X-1 seen from above the orbit. The blue supergiant HDE 226868, of $40.6\,M_\odot$ and $22\,R_\odot$, is drawn to scale. So are the orbit of the black hole, of $21.2\,M_\odot$, and the scale bar. The black hole and its disk are not. The two orbit each other every 5.6 days [@millerjones2021]. Gas from the supergiant falls into a disk around the black hole and heats until it shines in X-rays.
:::

## Waves from two black holes

The signal of the opening, GW150914, was a gravitational wave: a ripple in space itself, sent out when masses move fast. General relativity predicts these waves, and @sec:die-neutron-stars saw them shrink the orbit of the double pulsar. Here the waves were caught directly. @fig:die-gw150914 shows the two records.

::: figure fig:die-gw150914 {fig=a1-09-gw150914 width=1}
GW150914 at the two LIGO detectors. The strain (the stretch of the arms divided by their length) is drawn against time, redrawn from the open data of the Gravitational Wave Open Science Center [@abbott2016]. Both records share one time axis. The wave reached Livingston first; the record at Hanford follows it by about 7 milliseconds and is upside down against it. In two tenths of a second the wave grows and its frequency rises from about 35 to 250 hertz; then it stops.
:::

The largest strain was $10^{-21}$ [@abbott2016]. On an arm of 4 km that is a change in length of $\qty{4e-18}{m}$, a few thousandths of the width of a proton. The shape of the wave tells the masses. Two black holes of about 36 and 29 solar masses spiralled together, and became one of 62 solar masses [@abbott2016]. Three solar masses are missing. They left as the energy of the waves, $3 M_\odot c^2 = \qty{5.4e47}{J}$, in less than half a second. That is several thousand times all the light that the Sun gives out in its life. The merger was about 410 megaparsecs away, so the waves had travelled for more than a billion years.

The rise of the frequency also tells the size of the objects. Near the peak the waves had 150 hertz, twice the rate of the orbit, so the two bodies went round 75 times a second. At these masses they must be only a few hundred kilometres apart. Only black holes are that small for their mass. Since 2015 the detectors have caught many more mergers.

## The shadow of a black hole

A black hole itself is dark, but the hot gas around it shines. Light that passes close to the horizon is bent around it, and some is caught. So the black hole should look like a dark patch, its shadow, inside a ring of light. General relativity predicts that the ring is about $2\sqrt{27}\,GM/c^2$ across, about 5.2 times $R_\mathrm{S}$ [@eht2019].

In 2019 the Event Horizon Telescope showed this ring around the black hole at the centre of the galaxy M87, @fig:die-eht. The ring is $42 \pm 3$ millionths of an arcsecond across [@eht2019]. The mass of the black hole, $6.5 \times 10^9\,M_\odot$, makes $R_\mathrm{S} = \qty{1.9e13}{m}$, or 128 au. At the distance of M87, 16.8 megaparsecs or $\qty{5.2e23}{m}$, that is an angle of 7.6 millionths of an arcsecond. Times 5.2, it gives a ring of 40 millionths of an arcsecond, inside the measured range. In 2022 the same telescope showed the ring of Sgr A*, the black hole of four million solar masses at the centre of our galaxy. Its ring is $51.8 \pm 2.3$ millionths of an arcsecond across [@eht2022].

::: figure fig:die-eht {fig=a1-09-eht width=0.8}
The rings of light around two black holes, imaged by the Event Horizon Telescope at a wavelength of 1.3 millimetres. (a) M87*, of $6.5 \times 10^9\,M_\odot$, in the galaxy M87 [@eht2019]. (b) Sgr A*, of $4 \times 10^6\,M_\odot$, at the centre of the Milky Way [@eht2022]. The bar in each is 50 millionths of an arcsecond. The two rings look about the same size: Sgr A* is about 1600 times lighter, and about 2000 times nearer. Images: EHT Collaboration, ESO images eso1907a and eso2208-eht-mwa [@eso2019m87; @eso2022sgra], CC BY 4.0; made grey, cut to 100 microarcseconds, averaged in blocks and shown as a negative.
:::

So a black hole is no longer only a solution of equations. We weigh black holes by their pull on stars, we hear them merge, and we see their shadows. Chapter 10 weighs the black hole at the centre of our galaxy from the orbit of a star.

::: check chk:die-black-holes
1. Find the Schwarzschild radius of a black hole of $10\,M_\odot$ from the Sun's value, $\qty{2.95}{km}$, without using $G$ or $c$.
2. Why does the escape speed of M1 give only a guess at the size of a black hole?
3. How do we know that the partner of HDE 226868 is not a neutron star?
4. GW150914 reached Livingston 7 ms before Hanford. The detectors are about 3000 km apart. Why does this delay fit waves that travel at the speed of light?
5. What size of ring would a black hole of $6.5 \times 10^9\,M_\odot$ show if it were twice as far away?
:::
