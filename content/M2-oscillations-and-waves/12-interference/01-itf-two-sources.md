---
title: Two sources
---

Play one steady tone from two speakers, and walk past them along a line. The sound swells, fades almost to nothing and swells again, though nobody touches the volume. This section finds where the loud and the quiet places are. Both waves reach each point, and the [principle of superposition]{.idx key="superposition, principle of"} (@sec:weq-linearity) adds them. Their sum depends on how far each wave has travelled. The result is a fixed pattern of loud lines and quiet lines, and a formula for the intensity at each point. The last part shows that the quiet places do not destroy energy.

## The path difference {#sec:itf-path-difference}

Take two small sources $S_1$ and $S_2$ at the distance $d$ apart, as in @fig:itf-two-paths. They send out waves of the same frequency $f$, so of the same wavelength $\lambda = v/f$. They are in phase: the two sources reach a crest at the same instant. The medium is at rest, and the amplitudes are small, so that the waves obey the wave equation and add without changing each other. A point $P$ lies at the distance $r_1$ from $S_1$ and $r_2$ from $S_2$. We take the two amplitudes at $P$ to be the same, $A$. This holds well when $r_1$ and $r_2$ differ by a small fraction, because the amplitude of a spherical wave falls only as $1/r$ (@eq:wsp-spherical-wave). Then the two waves at $P$ are

$$ \psi_1 = A\cos(\omega t - k r_1), \qquad \psi_2 = A\cos(\omega t - k r_2), $$ {#eq:itf-two-waves}

and the wave at $P$ is their sum, $\psi = \psi_1 + \psi_2$. The adding of two or more waves, and the pattern of large and small amplitudes that it makes, is **interference**.

The two waves of @eq:itf-two-waves differ only in their phase. The second wave travels farther by

$$ \Delta = r_2 - r_1, \qquad \phi = k\Delta = 2\pi\,\frac{\Delta}{\lambda}. $$ {#eq:itf-path-difference}

The length $\Delta$ is the **path difference**, and $\phi$ is the phase difference of the two waves at $P$. The phase difference $\phi$ is not the phase constant $\varphi$ of @sec:sho-solution. A point on the side of $S_1$ has $\Delta > 0$. A point on the line at right angles to $S_1 S_2$ through its centre $O$ (the perpendicular bisector) has $\Delta = 0$.

::: figure fig:itf-two-paths {fig=m2-12-two-paths width=0.62}
The two paths from the sources to a point $P$. The arc about $P$ through $S_1$ marks off on $r_2$ the extra length that the second wave travels: the path difference $\Delta$ (red).
:::

If $\Delta$ is a whole number of wavelengths, a crest of one wave arrives with a crest of the other. The two waves add to the amplitude $2A$. This is **constructive interference**. If $\Delta$ is a whole number of wavelengths and one half more, a crest arrives with a trough. The two waves cancel, and $P$ is quiet. This is **destructive interference**. For two sources in phase, the loud places have the first value of $\Delta$ below, and the quiet places the second:

$$ \Delta = n\lambda, \qquad \Delta = \left(n + \frac{1}{2}\right)\lambda, \qquad n = 0, \pm 1, \pm 2, \ldots $$ {#eq:itf-loud-quiet}

A quiet place is silent only when the two amplitudes are equal. The last part of this section looks at the case of unequal amplitudes.

## Loud lines and quiet lines {#sec:itf-hyperbolas}

All the points with one value of $\Delta$ lie on a curve. On it, the difference of the distances to two fixed points stays the same. This is the definition of a [hyperbola]{.idx key="hyperbola!of quiet points"} with the two sources as its foci. In space, the surface of one $\Delta$ is the surface that this hyperbola makes when it turns about the line $S_1 S_2$. In each plane through the two sources it is a hyperbola. The value $\Delta = 0$ gives a straight line, the perpendicular bisector. With $O$ at the origin, the axis $x$ along the perpendicular bisector and $S_1$ at $(0, d/2)$, the branch on the side of $S_1$ is

$$ \frac{y^2}{(\Delta/2)^2} - \frac{x^2}{d^2/4 - \Delta^2/4} = 1, \qquad y > 0. $$ {#eq:itf-hyperbola}

The size of $\Delta$ can never exceed $d$, because one side of the triangle $S_1 S_2 P$ is never longer than the other two together. So the number of loud and quiet lines is finite. A loud line has $|n| \le d/\lambda$. For two sources less than half a wavelength apart there is no quiet line at all.

@fig:itf-two-sources shows the pattern of the two speakers of @ex:itf-two-speakers. The left panel is a picture of the sum of the two waves at one instant. A [ripple tank]{.idx} shows the same picture on water: two dippers tap the water in phase, and a lamp above the tank throws the crests as bright lines onto a screen below. The rings of the two dippers cross. Along some curves a crest of one set always meets a trough of the other, and the water there does not move. These are the quiet lines, and they fan out from between the dippers. The right panel shows the mean intensity, which a microphone or the ear measures.

::: figure fig:itf-two-sources {fig=m2-12-two-sources width=1 interactive=itf-two-sources}
Two sources in phase, seen from above. (a) Look for the curves where the crests (red) of one wave meet the troughs (grey) of the other, and the water stays flat. (b) Follow a dashed quiet line or a solid loud line out from the sources: each is a hyperbola, and far away each becomes a straight line. In the moving figure, change the distance between the sources or the frequency, and watch the lines move.
:::

## Far from the sources {#sec:itf-far-away}

Far from the two sources, each hyperbola comes close to a straight line through $O$. So far away a quiet line is a direction, and one angle describes it. Let $\theta$ be the angle of the direction of $P$ from the perpendicular bisector, measured at $O$, positive toward $S_1$.

::: derivation der:itf-far-delta (The path difference far away)
Put $P$ at the distance $r$ from $O$ in the direction $\theta$, at the point $(r\cos\theta, r\sin\theta)$. With $S_1 = (0, d/2)$ and $S_2 = (0, -d/2)$,
$$ r_1^2 = r^2 - rd\sin\theta + \frac{d^2}{4}, \qquad r_2^2 = r^2 + rd\sin\theta + \frac{d^2}{4}. $$
Subtract, and use $r_2^2 - r_1^2 = (r_2 - r_1)(r_2 + r_1)$:
$$ \Delta = r_2 - r_1 = \frac{2rd\sin\theta}{r_1 + r_2}. $$
This holds at each point. Far from the sources, $r \gg d$, the two distances are both close to $r$, and $r_1 + r_2 \approx 2r$. Then
$$ \Delta = d\sin\theta \qquad (r \gg d). $$ {#eq:itf-far-delta}
A closer look gives $r_1 + r_2 = 2r\,[1 + d^2\cos^2\theta/(8r^2)]$ to the next order in $d/r$. So the error of @eq:itf-far-delta is a fraction $d^2\cos^2\theta/(8r^2)$ of $\Delta$, at most $1/72$, or \qty{1.4}{%}, at $r = 3d$.
:::

@fig:itf-far-geometry shows the same result as a picture. Far away the two paths to $P$ are almost parallel. Drop a line at right angles from $S_1$ to the path from $S_2$. Beyond this line, the two paths to $P$ have the same length. Before it, the path from $S_2$ has one extra side of a right triangle, of length $d\sin\theta$.

::: figure fig:itf-far-geometry {fig=m2-12-far-geometry width=0.75}
Far away, the two paths are parallel. Find the right angle: the short red side of the triangle is the path difference, and the angle at $S_1$ equals $\theta$.
:::

With @eq:itf-far-delta, @eq:itf-loud-quiet gives the directions far from two sources in phase. The loud directions have the first value of $\sin\theta$ below, and the quiet directions the second:

$$ \sin\theta = n\,\frac{\lambda}{d}, \qquad \sin\theta = \left(n + \frac{1}{2}\right)\frac{\lambda}{d}. $$ {#eq:itf-far-angles}

::: example ex:itf-two-speakers (The quiet lines of two speakers)
Two small speakers stand $\qty{1.00}{m}$ apart in an open field. They play the same tone of $\qty{680}{Hz}$, in phase. Take $v = \qty{343}{m/s}$ [@cramer1993]. In which directions is it quiet far from the speakers, and in which is it loud?

*Solution.* The wavelength is $\lambda = v/f = (\qty{343}{m/s})/(\qty{680}{Hz}) = \qty{0.5044}{m}$, so $\lambda/d = 0.5044$. By @eq:itf-far-angles the quiet directions have

$$ n = 0:\ \sin\theta = 0.2522,\ \theta = \qty{14.6}{°}; \qquad n = 1:\ \sin\theta = 0.7566,\ \theta = \qty{49.2}{°}. $$

For $n = 2$, $\sin\theta = 1.261$, which no angle has. The negative values of $n$ give the same angles on the other side. So there are four quiet lines, two on each side of the perpendicular bisector. The loud directions are $\theta = 0$ and $\sin\theta = \pm 0.5044$, $\theta = \pm\qty{30.3}{°}$. For $n = 2$, $\sin\theta = 1.009$, which again no angle has.

*Check.* The count agrees with $|\Delta| \le d$: the half-integer multiples of $\lambda$ below $d = 1.98\lambda$ are $\lambda/2$ and $3\lambda/2$, on each side. @fig:itf-far-intensity shows the intensity against the angle, from @eq:itf-two-intensity below. Its zeros fall at the four quiet angles. Outdoors, the ground reflects some sound, and the quiet places are not fully silent.
:::

::: figure fig:itf-far-intensity {fig=m2-12-far-intensity width=1}
The intensity far from the two speakers against the angle. Compare the curve with the dashed line: the curve rises above the sum of the two sources at some angles and falls below it at others.
:::

The far-away angle is also the direction of the asymptote of each hyperbola. For large $x$, @eq:itf-hyperbola gives $y \approx x\,\Delta/\sqrt{d^2 - \Delta^2}$, a straight line through $O$ at the angle $\tan\theta = \Delta/\sqrt{d^2 - \Delta^2}$. Then $\sin\theta = \Delta/d$, the same as @eq:itf-far-delta.

::: example ex:itf-quiet-near (A quiet line near the speakers)
You walk along a line $\qty{3.00}{m}$ in front of the speakers of @ex:itf-two-speakers, parallel to $S_1 S_2$, on the side of $S_1$. Where on this line is the first quiet point? Compare the exact result with the far-away rule.

*Solution.* With $d = \qty{1.00}{m}$ and $\lambda = \qty{0.5044}{m}$, the first quiet line has $\Delta = \lambda/2 = \qty{0.2522}{m}$. In @eq:itf-hyperbola, $\Delta/2 = \qty{0.1261}{m}$ and $d^2/4 - \Delta^2/4 = \qty{0.25}{m^2} - \qty{0.0159}{m^2} = \qty{0.2341}{m^2}$. At $x = \qty{3.00}{m}$,

$$ y = \frac{\Delta}{2}\sqrt{1 + \frac{x^2}{d^2/4 - \Delta^2/4}} = (\qty{0.1261}{m})\sqrt{1 + 38.45} = \qty{0.792}{m}. $$

The far-away rule gives the direction $\sin\theta = 0.2522$, so $\tan\theta = 0.2522/\sqrt{1 - 0.2522^2} = 0.2606$, and $y = x\tan\theta = \qty{3.00}{m} \times 0.2606 = \qty{0.782}{m}$. The two results differ by $\qty{1.0}{cm}$. For the second quiet line, $\Delta = 3\lambda/2$, the same steps give $\qty{3.492}{m}$ and $\qty{3.471}{m}$, $\qty{2.1}{cm}$ apart.

*Check.* At $\qty{3.00}{m}$ the walker is three times $d$ from the speakers, and the far-away rule is good to about one percent, as the derivation said. @fig:itf-asymptotes shows the two hyperbolas and their asymptotes.
:::

::: figure fig:itf-asymptotes {fig=m2-12-asymptotes width=0.66}
The first two quiet lines on the side of $S_1$, with their asymptotes. Look at the line $x = \qty{3}{m}$: each dot (the exact quiet point) lies close to its ring (the far-away rule).
:::

## The intensity of two waves {#sec:itf-two-intensity}

How loud is the sound between the loud and the quiet places? A microphone or the ear responds to the mean of $\psi^2$ over a period. For one travelling wave, the intensity of Chapter 7 is proportional to this mean. Far from the two sources the two waves travel in almost the same direction, and the same holds for their sum. Let $I_1$ be the intensity that one source gives at $P$ when the other is off. Complex numbers give the intensity of the sum in a few lines.

::: derivation der:itf-phasor-two (The sum of two waves of one frequency)
As in Chapter 1 (@eq:sho-complex), write each wave as the real part of a complex wave: $\psi_j = \mathrm{Re}\,[A e^{i(\omega t - kr_j)}]$. Put $\alpha = -kr_1$ and $\beta = -kr_2$. Then the sum is $\psi = \mathrm{Re}\,[A(e^{i\alpha} + e^{i\beta})\,e^{i\omega t}]$, a wave of the same frequency with the complex amplitude $A(e^{i\alpha} + e^{i\beta})$. The square of its size is $A^2$ times
$$ |e^{i\alpha} + e^{i\beta}|^2 = (e^{i\alpha} + e^{i\beta})(e^{-i\alpha} + e^{-i\beta}) = 2 + e^{i(\alpha - \beta)} + e^{-i(\alpha - \beta)} = 2 + 2\cos(\alpha - \beta). $$ {#eq:itf-phasor-two}
For a wave $\psi = \mathrm{Re}\,[\tilde{A} e^{i\omega t}]$, the mean of $\psi^2$ over a period is $|\tilde{A}|^2/2$. So the intensity is proportional to the square of the size of the complex amplitude, and one wave gives $I_1$ for the size $A$. With $\alpha - \beta = k(r_2 - r_1) = \phi$,
$$ \frac{I}{I_1} = 2 + 2\cos\phi = 4\cos^2\frac{\phi}{2}. $$
:::

So the intensity at a point where the two waves have the phase difference $\phi$ is

$$ I = 4I_1\cos^2\frac{\phi}{2} = 4I_1\cos^2\frac{\pi\Delta}{\lambda}. $$ {#eq:itf-two-intensity}

This holds for two waves of one frequency with the same amplitude at the point. It is $4I_1$ on a loud line and zero on a quiet line. Far away, $\Delta = d\sin\theta$ gives the curve of @fig:itf-far-intensity. @fig:itf-phasor-two shows the derivation as arrows, the way @fig:sho-complex-sum adds two rotating arrows. Each arrow has the length 1. The second arrow turns by $\phi$ from the first, and the length of their sum is $2\cos(\phi/2)$.

::: figure fig:itf-phasor-two {fig=m2-12-phasor-two width=1}
The complex amplitudes of the two waves as arrows, head to tail, and their sum (red), for three phase differences. Watch the sum shrink to zero as the second arrow turns back.
:::

When the amplitudes $A_1$ and $A_2$ at the point differ, the same steps give $|A_1e^{i\alpha} + A_2e^{i\beta}|^2 = A_1^2 + A_2^2 + 2A_1A_2\cos\phi$, so

$$ I = I_1 + I_2 + 2\sqrt{I_1 I_2}\,\cos\phi, $$ {#eq:itf-two-general}

where $I_2$ is the intensity that the second source gives at the point when the first is off. The last term is the interference term. The intensity runs from $(\sqrt{I_1} - \sqrt{I_2})^2$ on a quiet line to $(\sqrt{I_1} + \sqrt{I_2})^2$ on a loud line.

## The energy is not lost {#sec:itf-energy}

On a quiet line the intensity is zero. On a loud line it is $4I_1$, twice the sum $I_1 + I_2 = 2I_1$ of the two sources. The quiet lines do not destroy energy. The two waves send it along the loud lines in place of the quiet ones. The mean of $\cos^2$ over a full cycle is $1/2$, so the mean of @eq:itf-two-intensity over one full cycle of $\phi$ is $2I_1$. Over a region in which $\phi$ runs through many cycles, the mean intensity is the sum of the two intensities. This holds also for the mean over all directions far away, when the sources are many wavelengths apart. For the speakers of @ex:itf-two-speakers, $kd = 12.5$, and the mean over all directions differs from $2I_1$ by less than \qty{1}{%}. When $d$ is less than about a wavelength, the mean over all directions is not $2I_1$: each source then pushes against the pressure of the other, and the power of the sources changes [@pierce2019]. A problem at the end of the chapter computes this case.

Near the sources a quiet place is quiet, but not silent. The two distances differ, so the two amplitudes differ, and @eq:itf-two-general gives the smallest intensity $(\sqrt{I_1} - \sqrt{I_2})^2$, which is not zero. At the quiet point of @ex:itf-quiet-near, $r_1 = \qty{3.014}{m}$ and $r_2 = r_1 + \Delta = \qty{3.266}{m}$. The amplitudes fall as $1/r$, so $A_2/A_1 = r_1/r_2 = 0.923$, and $I/I_1 = (1 - 0.923)^2 = 0.006$. This is about 22 dB below one speaker. In a room, the echoes from the walls fill the quiet places much more than this.

::: check chk:itf-two-sources
1. Two sources in phase send waves of $\lambda = \qty{0.50}{m}$. A point is $\qty{3.20}{m}$ from one source and $\qty{3.95}{m}$ from the other. Is the point loud or quiet?
2. Two speakers in phase play a tone, and you listen far away. The tone rises by one octave. What happens to the quiet directions?
3. At a point the two waves have the same amplitude and the phase difference $\phi = \pi/3$. Find $I/I_1$.
4. Two speakers play in phase in an open field. Why is a quiet place near them never fully silent?
:::
