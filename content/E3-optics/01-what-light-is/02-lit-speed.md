---
title: How fast light goes
---

When you switch on a lamp, the room seems to fill with light at once. For many centuries most thinkers believed that light needs no time at all to arrive. This section follows the measurements that showed the opposite. Each one is a distance divided by a time, and each one had to find a long distance or a short time that people could measure.

## Galileo's lanterns

Galileo described a test in 1638 [@galileo1638]. Two people stand far apart, each with a lantern and a cover. The first uncovers his lantern. When the second sees the light, he uncovers his own, and the first measures the time until the light comes back. Galileo tried it at a distance of less than a mile and saw no delay that he could be sure of.

Today we know why. At a distance of \qty{1.6}{km} the light goes \qty{3.2}{km} there and back, which takes $3.2 \times 10^3/3.0 \times 10^8 = \qty{11}{\micro s}$. The reaction of a person takes about \qty{0.2}{s}, twenty thousand times longer. The test measures the speed of the two people, not the speed of light. To measure $c$, you need a distance much longer than a mile or a clock much faster than a person.

## Rømer and the moons of Jupiter

The long distance came from the sky. Jupiter has four large moons, and the innermost, Io, goes round it every \qty{1.769}{d}. At each orbit Io goes into the shadow of Jupiter and disappears: an eclipse that a telescope on the Earth can time to a minute. The orbit of Io is so regular that the eclipses are a clock, and in the 17th century astronomers made tables of them to find longitude at sea.

Ole Rømer, at the Paris Observatory, saw that the clock was not regular. The eclipses came earlier than the table while the Earth moved toward Jupiter, and later while it moved away. In 1676 he explained the difference with a finite speed of light [@romer1676]. When the Earth is far from Jupiter, the news of each eclipse has a longer way to go (@fig:lit-romer).

::: figure fig:lit-romer {fig=e3-01-romer width=1}
Rømer's geometry, with circular orbits to scale. At E1 the Earth is between the Sun and Jupiter, \qty{4.2}{au} from Jupiter. Half a year later, at E2, it is on the far side of the Sun, \qty{6.2}{au} from Jupiter. Io is eclipsed when it enters Jupiter's shadow. The light from the eclipse needs longer to reach E2, by the time that light takes to cross the orbit of the Earth. The sizes of Jupiter and of the orbit of Io are not to scale.
:::

The time that light takes to cover a distance $d$ is the **light time**,
$$ \Delta t = \frac{d}{c} . $$ {#eq:lit-light-time}
The extra distance from E1 to E2 is the diameter of the Earth's orbit, \qty{2}{au}. One astronomical unit is \qty{1.495978707e11}{m}, and light covers it in \qty{499.0}{s}. So the eclipses seen from E2 are late by $2 \times 499.0 = \qty{998}{s} = \qty{16.6}{min}$ compared with those seen from E1 (@fig:lit-io-delay). Rømer's own value for this delay was about 22 minutes. Christiaan Huygens combined it with the size of the orbit known at the time and found a speed of about \qty{2.2e8}{m/s} [@huygens1690]. The value was too low by a quarter, but it was the first number for the speed of light, and it showed that the speed is finite.

::: figure fig:lit-io-delay {fig=e3-01-io-delay width=0.8}
The delay $\Delta t$ of the eclipses of Io, in minutes, against the time $t$ since Jupiter was opposite the Sun, for circular orbits. The delay grows from zero to \qty{16.6}{min} at conjunction, after \qty{199}{d}, and falls back to zero after the synodic period of \qty{399}{d}. Round conjunction (shaded) Jupiter is too close to the Sun in the sky to see the eclipses.
:::

::: example ex:lit-io (How much later each eclipse comes)
About three months after Jupiter is opposite the Sun, the distance between the Earth and Jupiter grows at \qty{27.3}{km/s}. This is the Earth's orbital speed of \qty{29.8}{km/s}, less a part of Jupiter's own motion. By how much is each eclipse of Io later than the one before?

*Estimate.* In one orbit of Io, about \qty{1.5e5}{s}, the distance grows by about $3 \times 10^4 \times 1.5 \times 10^5 \approx \qty{5e9}{m}$. Light needs about \qty{15}{s} for this.

*Solution.* The period is $1.769 \times 86\,400 = \qty{152842}{s}$. In this time the distance grows by $27.3 \times 10^3 \times 152\,842 = \qty{4.17e9}{m}$, and by @eq:lit-light-time the extra light time is $4.17 \times 10^9/2.998 \times 10^8 = \qty{13.9}{s}$. A delay of \qty{14}{s} is too small to see in one eclipse, which can be timed to about a minute. Over 40 orbits, about ten weeks, the delays add up to about \qty{9}{min}, which Rømer could measure.

*Check.* The units: (m/s) times s, divided by m/s, gives s. The ratio $27.3\ \mathrm{km/s}\,/\,c = 9.1 \times 10^{-5}$, and $9.1 \times 10^{-5}$ of \qty{152842}{s} is \qty{13.9}{s}.
:::

In 1729 James Bradley found a second astronomical route to $c$: the aberration of starlight. As the Earth moves along its orbit, the stars seem to shift toward the direction of its motion by the ratio $v/c$, about 20.5 seconds of arc. A1 explains the effect in @sec:dst-parallax. Bradley's angle gave a speed within a few percent of the modern value.

## Fizeau's toothed wheel

The first measurement on the ground was made by Hippolyte Fizeau in 1849 [@fizeau1849]. He replaced the person of Galileo's test by a wheel with 720 teeth on its rim. Light from a lamp passes a gap between two teeth, goes \qty{8633}{m} to a mirror on a hill, and comes back along the same line (@fig:lit-fizeau). If the wheel turns slowly, the returning light passes through the same gap and you see it. If the wheel turns faster, the next tooth moves into the line before the light comes back, and the light is stopped.

::: figure fig:lit-fizeau {fig=e3-01-fizeau width=1}
Fizeau's toothed wheel. A glass plate turns the light of a lamp along the axis. The light passes a gap in the rim of the wheel, drawn edge on, goes \qty{8633}{m} to a mirror and comes back along the same line. It reaches the eye through the plate only if a gap, and not a tooth, is in the line when it returns. The long path is broken, and the drawing is not to scale.
:::

The wheel has $N$ teeth and $N$ gaps of the same width, and it makes $f$ turns per second. A gap moves to the place of the next tooth in the time $1/(2Nf)$. The light needs the time $2L/c$ to go to the mirror and back. The first dark comes when the two times are equal:
$$ \frac{2L}{c} = \frac{1}{2Nf} , \qquad f_1 = \frac{c}{4NL} . $$ {#eq:lit-fizeau}
At twice this rate the next gap is in the line, and the light is back. At three times the rate a tooth stops it again (@fig:lit-fizeau-curve).

::: figure fig:lit-fizeau-curve {fig=e3-01-fizeau-curve width=0.8 interactive=lit-fizeau-wheel}
The fraction $T$ of the light that comes back through Fizeau's wheel against its rate $f$, for a narrow beam, with 720 teeth, \qty{8633}{m} and today's $c$. The light is gone at 12.06 turns per second, back at 24.1 and gone again at 36.2. The dot is Fizeau's first dark, at 12.6 turns per second. In the moving figure, turn the wheel faster and watch the returning light dim, vanish and come back.
:::

::: example ex:lit-fizeau (Fizeau's wheel)
Fizeau's wheel had $N = 720$ teeth, and his mirror was $L = \qty{8633}{m}$ away. With today's value of $c$, at what rate does the first dark come? Fizeau saw it at 12.6 turns per second. What speed of light does this give?

*Estimate.* The light time there and back is about $17 \times 10^3/3 \times 10^8 \approx \qty{6e-5}{s}$. In this time the wheel must turn by half a tooth, $1/1440$ of a turn. So one turn takes about $1440 \times 6 \times 10^{-5} \approx \qty{0.08}{s}$, about 12 turns per second.

*Solution.* By @eq:lit-fizeau, $f_1 = 2.998 \times 10^8/(4 \times 720 \times 8633) = \qty{12.06}{s^{-1}}$, or 12.06 turns per second. Turned round, the same equation gives $c = 4NLf_1$, and Fizeau's rate gives $c = 4 \times 720 \times 8633 \times 12.6 = \qty{3.13e8}{m/s}$. This is 4.5 percent too high. Fizeau himself reported \qty{315300}{km/s}. The darkness is not sharp, because the beam has a width and the glass plate reflects some light back, so the rate of the first dark is hard to see within a few percent.

*Check.* The units: $1/\mathrm{s}$ times m gives m/s. The rate is near the estimate.
:::

## Foucault's turning mirror

A wheel needs a long path, because a tooth is wide. Léon Foucault replaced it by a mirror that turns fast. Light from a slit falls on the turning mirror, goes to a fixed concave mirror at the distance $L$, and comes back to the turning mirror (@fig:lit-foucault). In the time $2L/c$ the mirror turns by the angle $\theta = 2L\omega/c$, where $\omega$ is its angular speed. A mirror that turns by $\theta$ turns the reflected light by $2\theta$, so the returning light misses the slit by the angle
$$ \Delta\phi = 2\theta = \frac{4\omega L}{c} . $$ {#eq:lit-foucault}

::: figure fig:lit-foucault {fig=e3-01-foucault width=0.85}
Foucault's turning mirror. Light from the slit S goes to the turning mirror R and then to the fixed mirror M, whose centre is at R, so that M sends it straight back. In the meantime R has turned (dashed), and the light comes back to S', turned by $2\theta$. The angle is drawn much larger than it is.
:::

The angle is small but easy to see. With $L = \qty{20}{m}$ and a mirror that makes 800 turns per second, $\omega = 2\pi \times 800 = \qty{5027}{rad/s}$ and $\Delta\phi = 4 \times 5027 \times 20/2.998 \times 10^8 = \qty{1.34e-3}{rad}$. On a scale \qty{0.5}{m} from the turning mirror the image of the slit moves by about \qty{0.7}{mm}, a shift that a microscope reads well. Foucault used a path of about this length, folded between several mirrors, and in 1862 found \qty{298000}{km/s} [@foucault1862]. Because the path fits in a room, he could also put a tube of water in it, an experiment of @sec:lit-waves.

Albert Michelson made the method larger in 1879. His fixed mirror was about \qty{600}{m} away, and the image moved by more than \qty{100}{mm}. He found \qty{299944}{km/s} with an uncertainty of \qty{51}{km/s} [@michelson1880]. In @exr:lit-michelson-data you work with twenty of his readings.

## Time of flight and the defined speed

The measurements went on for a century, with rotating mirrors, cavities, radio waves and lasers. E1 tells the story in @fig:mxw-c-history, and @sec:mxw-weber-kohlrausch tells how the ratio of the electric and magnetic units gave $c$ without light. By 1983 the speed was known better than the metre itself. So the General Conference on Weights and Measures turned the measurement round [@cgpm1983]. The speed of light in vacuum is now fixed:
$$ c = 299\,792\,458\ \mathrm{m/s} \quad \text{exactly} , $$ {#eq:lit-c-defined}
and the metre is the distance that light goes in vacuum in $1/299\,792\,458$ of a second. Nobody measures $c$ any more. A measurement that looks like one is a test of the length scale or of the clocks.

With the speed fixed, the light time measures distances. A sensor sends a short pulse and times the echo, and half the round-trip time, multiplied by $c$, gives the distance:
$$ d = \frac{c\,\Delta t}{2} . $$ {#eq:lit-tof}
This is **time-of-flight ranging**. Observatories send laser pulses to the reflectors that astronauts left on the Moon. The pulse comes back after \qty{2.56}{s}. A pulse holds about $10^{17}$ photons, and only a few of them come back. Even so, the distance is found to a few millimetres [@murphy2013]. A phone uses the same idea at a smaller scale, to measure the distance to a face or to the objects in a room.

::: example ex:lit-tof (The clock of a time-of-flight sensor)
The time-of-flight sensor of a phone measures a distance of \qty{1.0}{m}. What is the round-trip time, and how well must the sensor time the echo to find the distance to \qty{1}{cm}?

*Estimate.* Light goes \qty{30}{cm} in a nanosecond, so \qty{2}{m} there and back takes about \qty{7}{ns}, and \qty{2}{cm} takes about a fiftieth of a nanosecond.

*Solution.* By @eq:lit-tof, $\Delta t = 2d/c = 2 \times 1.0/2.998 \times 10^8 = \qty{6.67e-9}{s} = \qty{6.67}{ns}$. A change of \qty{1}{cm} in the distance changes the round trip by $2 \times 0.01/2.998 \times 10^8 = \qty{6.7e-11}{s}$, or \qty{67}{ps}. Real sensors do not time one pulse to \qty{67}{ps}. They send many pulses, or they modulate the light and measure the phase of the echo, and they average.

*Check.* The units: m divided by m/s gives s. And $\qty{67}{ps}$ is $1/100$ of \qty{6.67}{ns}, as \qty{1}{cm} is $1/100$ of \qty{1}{m}.
:::

@fig:lit-light-times sets the light times of this section side by side. They range over twelve powers of ten, from the nanoseconds of a phone to almost an hour from Jupiter.

::: figure fig:lit-light-times {fig=e3-01-light-times width=1}
Distances, on a scale of powers of ten, and the time light takes to cross them. Light crosses \qty{1}{m} in \qty{3.3}{ns}, Fizeau's path in \qty{28.8}{\micro s} and once round the Earth in \qty{0.134}{s}. It reaches the Moon in \qty{1.28}{s}, the Sun in \qty{8.3}{min}, and Jupiter, at \qty{4.2}{au} to \qty{6.2}{au}, in 35 to 52 minutes.
:::

::: check chk:lit-speed
1. How long does light take to cross a room \qty{5.0}{m} wide?
2. Radio signals from a spacecraft at Jupiter take how long to reach the Earth, at the least and at the most?
3. With 720 teeth and \qty{8633}{m}, at what rate does Fizeau's wheel give the second dark?
4. A turning mirror makes 500 turns per second, and the fixed mirror is \qty{30}{m} away. By what angle does the returning light turn?
5. Why can nobody measure the speed of light in vacuum today?
:::
