---
title: Many sources
---

On the walls of a church or a station hall you often see tall, thin boxes. Each one holds a column of small speakers, one above the other. The column sends its sound out to the people, and little of it up to the ceiling. Two sources give broad loud and quiet regions, but many sources in a line give a narrow beam. [Column speakers]{.idx key="speaker!column"} in a hall, the antennas of a [radar]{.idx key="radar!phased array"} and the base stations of a mobile phone network all use this effect. This section adds the waves of $N$ sources with the rotating arrows of Chapter 1. The arrows form a polygon, and the polygon gives one formula for the intensity in every direction. The same formula shows how a phase step between the sources turns the beam without any moving part.

## N sources in a line {#sec:itf-many-line}

Put $N$ small sources on a straight line, with the same spacing $d$ from one source to the next. Here $N$ is the number of sources; in Chapter 5 the same letter was the number of masses of a chain. All the sources send waves of the same frequency $f$ and the same amplitude, and they are in phase. We look at the wave at a point $P$ far away, in the direction at the angle $\theta$ from the perpendicular bisector of the line.

Far away, the paths from neighbouring sources to $P$ are almost parallel. As for two sources in @sec:itf-far-away, the path from each source is longer than the path from its neighbour by $d\sin\theta$. So each wave arrives at $P$ a fixed phase behind the wave of its neighbour. This phase step is

$$ \phi = k d \sin\theta . $$ {#eq:itf-many-step}

The symbol $\phi$ is the phase step from one source to the next. It is not the phase constant $\varphi$ of a single oscillation.

At $P$, each wave is a rotating arrow of length $A_1$, the amplitude of one source at that distance (@eq:sho-complex). The arrows of all the sources rotate together at the angular frequency $\omega$. The arrow of each source is turned by $\phi$ from the arrow of the source before it. The wave at $P$ is the sum of the arrows (@eq:sho-sum, @fig:sho-complex-sum). We add them head to tail. Each arrow then starts where the one before it ends, and it is turned by $\phi$ from it.

@fig:itf-phasor-polygon shows the sum for five sources. For $\phi = 0$ all the arrows point the same way, and the sum is $5A_1$. This is a direction of constructive interference. For a small $\phi$ the chain of arrows bends into part of a polygon, and the sum gets shorter. When the five turns of $\phi$ add up to one full turn, $5\phi = 2\pi$, the chain closes into a regular pentagon. The sum is then zero, and $P$ is quiet. For $N$ sources in general, the chain first closes at $N\phi = 2\pi$.

::: figure fig:itf-phasor-polygon {fig=m2-12-phasor-polygon width=1 interactive=itf-phasor-polygon}
The waves of five sources at one far point, as arrows head to tail, each turned by the phase step $\phi$ from the one before. Follow the red sum as the chain bends: it is longest when the arrows lie on one line and zero when the chain closes.
:::

## The sum of N arrows {#sec:itf-many-sum}

The polygon gives the length of the sum by geometry. Complex numbers give it faster, with a geometric sum.

::: derivation der:itf-many-sum (The intensity of N sources in a line)
Number the sources $j = 0, 1, \ldots, N-1$ along the line. Far from the line, the distance from source $j$ to $P$ is $r_j = r_0 + j d\sin\theta$. The differences between the $r_j$ are small compared with $r_0$, so each wave has the same amplitude $A_1$ at $P$. The wave of source $j$ at $P$ is $A_1\cos(\omega t - k r_j)$. In the complex form of @eq:sho-complex, its complex amplitude is $A_1 e^{-ikr_j} = A_1 e^{-ikr_0} e^{-ij\phi}$, with $\phi$ from @eq:itf-many-step. The complex amplitudes add (@eq:sho-sum):

$$ \tilde{\psi} = A_1 e^{-ikr_0} \sum_{j=0}^{N-1} e^{-ij\phi} = A_1 e^{-ikr_0}\, \frac{1 - e^{-iN\phi}}{1 - e^{-i\phi}} . $$

This is the geometric sum with the ratio $e^{-i\phi}$, for $e^{-i\phi} \neq 1$ (math3:S23). For any angle $\alpha$, $1 - e^{-i\alpha} = e^{-i\alpha/2}\left(e^{i\alpha/2} - e^{-i\alpha/2}\right) = 2i\,e^{-i\alpha/2}\sin(\alpha/2)$, so $|1 - e^{-i\alpha}| = 2|\sin(\alpha/2)|$. The size of the sum is therefore

$$ |\tilde{\psi}| = A_1 \left| \frac{\sin(N\phi/2)}{\sin(\phi/2)} \right| . $$ {#eq:itf-many-sum}

The intensity is proportional to the square of the amplitude, with the same factor for one source and for the sum. Let $I_1$ be the intensity of one source by itself at $P$. Then

$$ I = I_1\, \frac{\sin^2(N\phi/2)}{\sin^2(\phi/2)} . $$ {#eq:itf-many-intensity}

At $\phi = 2\pi n$ ($n$ an integer) the fraction is $0/0$. Its limit is $N^2$: all the arrows lie on one line, and the sum is $N A_1$.
:::

For $N = 2$, @eq:itf-many-intensity gives $I = I_1 \sin^2\phi/\sin^2(\phi/2) = 4 I_1\cos^2(\phi/2)$, the two-source result @eq:itf-two-intensity. @fig:itf-array-pattern draws @eq:itf-many-intensity for $N = 2$, 4 and 8 with the same spacing. It shows four facts, for sources in phase with the same amplitude, far from the line:

- **Main peaks.** At $\phi = 0, \pm 2\pi, \ldots$ the intensity is $N^2 I_1$. The amplitude is $N$ times that of one source, so the intensity is $N^2$ times larger.
- **Zeros.** The intensity is zero where $N\phi/2$ is a multiple of $\pi$ but $\phi/2$ is not. The first zero beside the main peak at $\phi = 0$ is at $\phi = 2\pi/N$. There the chain of arrows makes one full turn and closes.
- **Side peaks.** Between two main peaks there are $N - 1$ zeros and $N - 2$ small side peaks. For $N = 8$ the highest side peak is $0.053$ of the main peak. For a large $N$ it tends to $0.047$ of the main peak.
- **Narrow peaks.** The main peak is $2\pi/N$ wide from its centre to its first zero. The more sources, the narrower it is.

::: figure fig:itf-array-pattern {fig=m2-12-array-pattern width=1}
The intensity of a line of sources in phase against the phase step, each curve divided by its own peak. Compare the three rows: the main peaks stay at the same places, but they get narrower as $N$ grows, and small side peaks fill the space between them.
:::

The peak intensity $N^2 I_1$ is larger than $N I_1$, the sum of the intensities of the sources. This does not create energy. The mean of @eq:itf-many-intensity over one full period of $\phi$ is exactly $N I_1$ (a problem at the end of the chapter asks you to show it). Interference does not change the total power of the sources. It moves the power into the main peaks and takes it from the other directions.

Now go back from $\phi$ to the direction $\theta$. The main peak at $\phi = 0$ is the direction $\theta = 0$, along the perpendicular bisector. Each source is the same distance from a far point in this direction, so all the waves arrive in phase. The first zero beside it is at $k d\sin\theta = 2\pi/N$, that is

$$ \sin\theta = \frac{\lambda}{N d} . $$ {#eq:itf-many-width}

The product $Nd$ is close to the length of the line. So the width of the beam depends on one ratio: the length of the line divided by the wavelength. A line many wavelengths long sends a narrow beam.

The next main peak is at $\phi = 2\pi$, that is at $\sin\theta = \lambda/d$. A real direction needs $\sin\theta \le 1$. So a second main beam appears only when the spacing is at least one wavelength, $d \ge \lambda$. At $d = \lambda$ it points along the line itself. For $d < \lambda$ the line of sources in phase sends only the main beam at $\theta = 0$.

The line of sources has a symmetry. The phase step depends only on the angle $\theta$ between the direction and the plane at right angles to the line. So the "beam" is a flat disc of directions round the line, not a single ray. For a vertical line, the beam is narrow above and below the horizontal plane through its middle, but it spreads all round in that plane.

## Line arrays of speakers {#sec:itf-many-line-arrays}

A hall for speech has hard walls, a hard floor and a hard ceiling. Sound that hits them comes back late and blurs the words. A column speaker is a vertical line of small speakers that play in phase. By the symmetry above, it sends its sound out sideways to the people in the hall, in a beam that is narrow up and down. Less sound goes to the floor and to the ceiling. Large concerts use the same idea with tall line arrays of speakers that hang above the stage.

::: example ex:itf-line-array (The beam of a column speaker)
A column speaker has $N = 8$ small speakers in a vertical line, $d = \qty{0.20}{m}$ apart. They play a tone of $f = \qty{1.00}{kHz}$ in phase, in air with $v = \qty{343}{m/s}$ [@cramer1993]. Far from the column, find the angles above and below the horizontal of the first zeros and of the half-power points. Is there a second main beam?

*Solution.* The wavelength is $\lambda = v/f = \qty{0.343}{m}$. By @eq:itf-many-width the first zeros are at

$$ \sin\theta = \frac{\lambda}{N d} = \frac{\qty{0.343}{m}}{8 \times \qty{0.20}{m}} = 0.2144, \qquad \theta = \pm\qty{12.4}{°} . $$

The half-power points are where $I = \frac{1}{2} N^2 I_1$, that is where $\sin^2(4\phi)/\sin^2(\phi/2) = 32$. This equation has no closed solution. A computer finds it by bisection between 0 and $2\pi/8$: $\phi = \qty{0.3503}{rad}$. With $k = 2\pi/\lambda = \qty{18.32}{rad/m}$, this is $\sin\theta = \phi/(kd) = 0.3503/(18.32 \times 0.20) = 0.0956$, so $\theta = \pm\qty{5.5}{°}$. A second main beam needs $\sin\theta = \lambda/d = 1.715$, which is larger than 1. So there is none: the spacing is shorter than one wavelength.

*Check.* At the first zero, $\sin\theta = \lambda/(Nd)$, so the phase step $kd\sin\theta$ is $\phi = k\lambda/N = 2\pi/8 = \qty{0.785}{rad} = \qty{45.0}{°}$. Eight steps of $\qty{45.0}{°}$ make one full turn, so the chain of eight arrows closes, as it must at a zero. The pattern of @fig:itf-line-array holds far from the column, beyond about $(Nd)^2/\lambda = (\qty{1.60}{m})^2/\qty{0.343}{m} = \qty{7.5}{m}$. At $\qty{20}{m}$, the beam between the half-power points is a band about $2 \times \qty{20}{m} \times \tan\qty{5.5}{°} = \qty{3.9}{m}$ high.
:::

::: figure fig:itf-line-array {fig=m2-12-line-array width=1}
A column of eight speakers and the beam that it sends far away. Look at the narrow lobe along the perpendicular bisector, the dashed rays at the first zeros, and the small side lobes beyond them.
:::

## Phased arrays {#sec:itf-many-phased}

A line of sources in phase sends its beam along the perpendicular bisector. To send the beam another way, we could turn the whole line. A second way needs no moving parts: we give each source a fixed phase delay $\phi_0$ behind its neighbour.

Let source $j$ start its wave $j\phi_0$ later in phase than source 0. At a far point in the direction $\theta$, the wave of source $j$ now lags by $j(kd\sin\theta - \phi_0)$. So @eq:itf-many-intensity holds with the phase step

$$ \phi = k d\sin\theta - \phi_0 . $$

The main peak is where $\phi = 0$. The beam therefore points at the angle $\theta_0$ with

$$ \sin\theta_0 = \frac{\phi_0}{k d} . $$ {#eq:itf-steer}

The beam turns toward the end of the line whose sources are the most delayed. In that direction their paths are shorter, so their late waves catch up with the others. A delay of $\phi_0$ in phase is a delay $\Delta t = \phi_0/\omega$ in time. With @eq:itf-steer, $\Delta t = d\sin\theta_0/v$: the time that the wave needs to travel the extra path $d\sin\theta_0$. @fig:itf-phased-array shows the same result with wavefronts. Each source sends its spherical wave a little later than the one below it. So the wavefront that touches all the waves is tilted, and it moves in the direction $\theta_0$.

A line of sources whose beam is turned by phase steps or time delays is a **phased array**. A computer can change the delays at any time, so the beam can jump from one direction to another. Radar stations use phased arrays to follow many aircraft at the same time. The base stations of [5G]{.idx key="5G network"} mobile networks use them to send a separate beam to each phone. Flat antennas for [satellite internet]{.idx} use them to follow satellites that cross the sky, with no motor. The probes of [medical ultrasound]{.idx key="ultrasound, medical"} steer and focus sound in the body in the same way.

Steering has a limit. The array also has main peaks where $\phi = \pm 2\pi$. For a beam steered to $\theta_0 > 0$ the nearest one is at $\phi = -2\pi$, that is at $\sin\theta = \sin\theta_0 - \lambda/d$. It is a second beam, a [grating lobe]{.idx}, as strong as the main beam. It does not appear when $\sin\theta_0 - \lambda/d < -1$, that is when

$$ d < \frac{\lambda}{1 + \sin\theta_0} . $$ {#eq:itf-grating}

To steer a beam anywhere up to $\theta_0 = \qty{90}{°}$, the condition becomes $d < \lambda/2$. This is why most phased arrays have spacings of about half a wavelength.

::: example ex:itf-steering (Steering the column speaker)
The column speaker of @ex:itf-line-array must send its $\qty{1.00}{kHz}$ beam up to a balcony, at $\theta_0 = \qty{30}{°}$ above the horizontal. Find the phase step and the time delay from one speaker to the next. Check that no grating lobe appears.

*Solution.* The wave number is $k = 2\pi/\lambda = 2\pi/\qty{0.343}{m} = \qty{18.32}{rad/m}$. By @eq:itf-steer,

$$ \phi_0 = k d\sin\theta_0 = \qty{18.32}{rad/m} \times \qty{0.20}{m} \times 0.5 = \qty{1.832}{rad} = \qty{105}{°} . $$

The time delay is

$$ \Delta t = \frac{d}{v}\sin\theta_0 = \frac{\qty{0.20}{m} \times 0.5}{\qty{343}{m/s}} = \qty{292}{\mu s} . $$

Each speaker starts $\qty{292}{\mu s}$ later than the speaker below it, so the top speaker is the most delayed. By @eq:itf-grating, the array has no grating lobe while $d < \lambda/(1 + \sin\theta_0) = \qty{0.343}{m}/1.5 = \qty{0.229}{m}$. The spacing $\qty{0.20}{m}$ is shorter, so there is none.

*Check.* The first zeros beside the steered beam are at $\phi = \pm 2\pi/N$, that is at $\sin\theta = \sin\theta_0 \pm \lambda/(Nd) = 0.5 \pm 0.2144$. This gives $\theta = \qty{45.6}{°}$ and $\theta = \qty{16.6}{°}$, a beam $\qty{29.0}{°}$ wide between its zeros. The beam along the bisector is $2 \times \qty{12.4}{°} = \qty{24.8}{°}$ wide. The steered beam is wider, as it must be: seen from $\qty{30}{°}$, the column looks shorter, $\qty{1.60}{m} \times \cos\qty{30}{°} = \qty{1.39}{m}$.
:::

::: figure fig:itf-phased-array {fig=m2-12-phased-array width=1 interactive=itf-phased-array}
A phased array of eight speakers steered up by time delays. Follow the delays up the column: each later wave is a smaller circle, and the line that touches all the circles is the tilted wavefront. Then compare the steered beam with the dashed beam of the same speakers in phase.
:::

A fixed phase step steers the beam to the angle of @eq:itf-steer for one frequency only, because $k$ changes with the frequency. Arrays for sound and for short pulses of radar therefore use time delays, which steer all frequencies to the same angle.

::: check chk:itf-many-sources
1. Ten sources in phase are half a wavelength apart. Far away, at what $\sin\theta$ is the first zero beside the beam? Does a second main beam appear?
2. Four sources in phase with the same amplitude give the phase step $\phi = \pi$ at a far point. Draw the four arrows head to tail. What is the intensity there?
3. A phased array sends its beam $\qty{20}{°}$ above the bisector. What must change to send it $\qty{20}{°}$ below?
4. Eight sources in phase give $64 I_1$ in the main beam, but their mean intensity over one period of $\phi$ is only $8 I_1$. Where does the extra intensity of the beam come from?
:::
