---
title: Plane and spherical waves
---

Clap your hands once in an open field. Friends on every side of you hear the clap, and the friends farther away hear it more faintly. A membrane carries waves in two dimensions. Sound in air, light and the waves in the ground after an earthquake travel in three. This section writes the wave equation in three dimensions and looks at its two simplest kinds of solution. A plane wave has flat crests and keeps its amplitude. A spherical wave spreads out from one small source, and its amplitude falls as it spreads. The energy that crosses each sphere round the source then gives the inverse square law of intensity. The last part shows where this law fails.

## The wave equation in three dimensions {#sec:wsp-wave-equation-3d}

Let $\psi(\mathbf{r}, t)$ be the quantity that the wave changes at the point $\mathbf{r} = (x, y, z)$: the change of the pressure of the air in a sound wave, for example. We use $\psi$ and not $y$, because $y$ is now a coordinate. The wave equation of Chapter 6 has one second derivative in space. The membrane of @sec:wsp-membrane has two. In three dimensions there are three:

$$ \frac{\partial^2 \psi}{\partial t^2} = v^2 \nabla^2 \psi, \qquad \nabla^2 \psi = \frac{\partial^2 \psi}{\partial x^2} + \frac{\partial^2 \psi}{\partial y^2} + \frac{\partial^2 \psi}{\partial z^2}. $$ {#eq:wsp-wave-3d}

Here $v$ is the speed of the wave. For sound it is the measured speed of sound, $\qty{343}{m/s}$ in dry air at $\qty{20}{°C}$ [@cramer1993]. Volume M6 derives @eq:wsp-wave-3d for sound from the laws of a gas. Here we take it as given and look at its solutions.

## Plane waves and the wave vector {#sec:wsp-plane-waves}

Choose a direction, the unit vector $\hat{\mathbf{n}}$, and a wave number $k$. Their product is the [wave vector]{.idx} $\mathbf{k} = k\hat{\mathbf{n}}$. The wave

$$ \psi = A\cos(\omega t - \mathbf{k}\cdot\mathbf{r}), \qquad \omega = v|\mathbf{k}|, $$ {#eq:wsp-plane-wave}

is a plane wave. Each second derivative in space brings down a factor: $\partial^2\psi/\partial x^2 = -k_x^2\psi$, and the same for $y$ and $z$. So $\nabla^2\psi = -|\mathbf{k}|^2\psi$, while $\partial^2\psi/\partial t^2 = -\omega^2\psi$. The two sides of @eq:wsp-wave-3d are equal when $\omega = v|\mathbf{k}|$, the same relation as for a string.

The value of $\psi$ depends on $\mathbf{r}$ only through $\mathbf{k}\cdot\mathbf{r}$, that is, through the part of $\mathbf{r}$ along $\hat{\mathbf{n}}$. So the points of one crest lie on a plane at right angles to $\mathbf{k}$, and the next crest is one wavelength $\lambda = 2\pi/|\mathbf{k}|$ farther along $\hat{\mathbf{n}}$. @fig:wsp-plane-wavefronts shows a cut through the crests. A surface on which the phase $\omega t - \mathbf{k}\cdot\mathbf{r}$ has one value is a [wavefront]{.idx}. As $t$ grows, each wavefront moves along $\hat{\mathbf{n}}$ at the speed $v$. Along any line the wave is a wave on a string. Along $\hat{\mathbf{n}}$ the crests are $\lambda$ apart. Along another direction they are farther apart.

::: figure fig:wsp-plane-wavefronts {fig=m2-11-plane-wavefronts width=0.8}
The crests of a plane wave are planes at right angles to $\mathbf{k}$, one wavelength apart. All points $P$ on one crest have the same part of $\mathbf{r}$ along $\mathbf{k}$, so they have the same phase. The grey crests show the wave a quarter period later: each crest has moved along $\mathbf{k}$.
:::

::: example ex:wsp-plane-wave-components (A sound wave at an angle)
A sound wave of the frequency $f = \qty{1.00}{kHz}$ travels in air, with $v = \qty{343}{m/s}$, in the plane $xy$ at $30^\circ$ to the axis $x$. Find its wave number and the components of $\mathbf{k}$.

*Solution.* The wave number is

$$ k = \frac{2\pi f}{v} = \qty{18.3}{rad/m}, $$

and the components are $k_x = k\cos 30^\circ = \qty{15.9}{rad/m}$, $k_y = k\sin 30^\circ = \qty{9.16}{rad/m}$ and $k_z = 0$.

*Check.* A microphone that moves along the axis $x$ meets a crest every $2\pi/k_x = \qty{0.396}{m}$. This is longer than the wavelength $\lambda = v/f = \qty{0.343}{m}$, as it must be: along the axis $x$ the line cuts the crests at a slant.
:::

A plane wave has the same amplitude everywhere, so it carries the same energy through each square metre of each wavefront, however far it goes. No real source makes such a wave. It is a good model of a small part of a wave far from its source, as the next part shows.

## Spherical waves {#sec:wsp-spherical-waves}

A small source in open air, a bell or a hand clap, sends a wave out in all directions. If the source is the same in all directions, the wave depends on the distance $r = |\mathbf{r}|$ from the source and on $t$ only. A wave whose wavefronts are spheres round one point is a **spherical wave**. For a function of $r$ and $t$ only, the Laplacian of @eq:wsp-wave-3d takes a simple form, and the wave equation becomes the equation of a string.

::: derivation der:wsp-spherical-wave (The spherical wave)
Let $\psi = \psi(r, t)$ with $r = \sqrt{x^2 + y^2 + z^2}$, and take $r > 0$. Write $\psi'$ for $\partial\psi/\partial r$. Since $\partial r/\partial x = x/r$, the chain rule gives
$$ \frac{\partial \psi}{\partial x} = \psi'\,\frac{x}{r}, \qquad \frac{\partial^2 \psi}{\partial x^2} = \psi''\,\frac{x^2}{r^2} + \psi'\left(\frac{1}{r} - \frac{x^2}{r^3}\right). $$
Add the same terms for $y$ and $z$, and use $x^2 + y^2 + z^2 = r^2$:
$$ \nabla^2 \psi = \psi'' + \frac{2}{r}\,\psi' = \frac{1}{r}\,\frac{\partial^2 (r\psi)}{\partial r^2}. $$
The last form follows from $(r\psi)'' = r\psi'' + 2\psi'$. Put it into @eq:wsp-wave-3d and multiply by $r$. The product $u = r\psi$ obeys
$$ \frac{\partial^2 u}{\partial t^2} = v^2\,\frac{\partial^2 u}{\partial r^2}, $$
the wave equation on a line, with $r$ in place of $x$. By the solution of d'Alembert in Chapter 6, $u = f(r - vt)$ is a solution for each function $f$ with two derivatives. So
$$ \psi(r, t) = \frac{f(r - vt)}{r} $$ {#eq:wsp-spherical-wave}
solves the wave equation in three dimensions at each point except the source, $r = 0$. It is a wave that moves out from the source at the speed $v$. The solution $g(r + vt)/r$ moves in toward the source, and a source in open air does not make it.
:::

::: lean der:wsp-spherical-wave
Lean checks that $\psi$ of @eq:wsp-spherical-wave obeys @eq:wsp-wave-3d at each point with $r > 0$ and at each time. It takes the second derivatives in $t$, $x$, $y$ and $z$ one at a time. It assumes that $f$ has a derivative $f'$ at each point and that $f'$ has a derivative $f''$ at each point.
:::

The shape of the wave, the function $f$, moves out unchanged. Its height falls as $1/r$. @fig:wsp-spherical-pulse follows a short pulse, a clap, at three times: when its distance doubles, its height halves, but $r\psi$ keeps the same shape. Far from the source, the wavefront is a large sphere, and a small piece of it is almost flat. There the spherical wave looks like a plane wave with $\mathbf{k}$ along the line from the source. @fig:wsp-spherical-wavefronts shows this for a wave of one frequency, $f(s) = C\cos(ks)$, which gives

$$ \psi = \frac{C}{r}\cos(\omega t - kr). $$

::: figure fig:wsp-spherical-pulse {fig=m2-11-spherical-pulse width=1.0}
A pulse that moves out from a source at three times $t_1$, $t_2$, $t_3$. (a) The pulse keeps its shape, but its height follows the dashed curve $1/r$. (b) The product $r\psi$ is the same pulse at each time: it moves as a wave on a string.
:::

::: figure fig:wsp-spherical-wavefronts {fig=m2-11-spherical-wavefronts width=1.0}
(a) The crests of a spherical wave of one frequency are spheres, one wavelength apart. In the small box far from $S$ they are almost straight and parallel: there the wave is almost a plane wave. (b) Along one line from the source the wave is a cosine whose height falls as $C/r$.
:::

## Energy through two spheres {#sec:wsp-energy-spheres}

Why does the height fall as $1/r$? The answer is energy. The intensity $I$ of a wave is the power that crosses one square metre of a surface at right angles to the wave, in $\mathrm{W/m^2}$, as in Chapter 7. For each kind of wave in that chapter, $I$ is proportional to $A^2$.

::: derivation der:wsp-inverse-square (The intensity of a point source)
A small source sends the power $P$ out evenly in all directions, into a medium that does not absorb. Draw two spheres round it, of radius $r_1$ and $r_2$. No energy is made or lost in the shell between them, and the wave is steady. So in each second the same energy $P$ crosses each sphere. The area of a sphere is $4\pi r^2$, and the wave is the same at each point of it, so
$$ I = \frac{P}{4\pi r^2}. $$ {#eq:wsp-inverse-square}
With $I$ proportional to $A^2$, the amplitude is proportional to $1/r$, as @eq:wsp-spherical-wave says.
:::

The result is the **inverse square law of intensity**: far from a small source, the intensity falls as $1/r^2$. When the distance doubles, the same power spreads over four times the area, as @fig:wsp-energy-spheres shows. The amplitude falls only as $1/r$. A common error is to say that the intensity of sound falls as $1/r$: it is the amplitude that does this.

::: figure fig:wsp-energy-spheres {fig=m2-11-energy-spheres width=0.8 interactive=wsp-inverse-square}
The same power $P$ crosses each sphere round the source. A thin cone from $S$ cuts the area $A_1$ from the inner sphere and four times this area from a sphere of twice the radius. So the intensity on the outer sphere is a quarter of that on the inner one.
:::

::: example ex:wsp-speaker (A small speaker in open air)
A small speaker sends out the sound power $P = \qty{1.00}{W}$ evenly in all directions, far from walls and from the ground. Find the intensity at $r_1 = \qty{1.00}{m}$ and at $r_2 = \qty{10.0}{m}$.

*Solution.* By @eq:wsp-inverse-square,

$$ I_1 = \frac{P}{4\pi r_1^2} = \qty{0.0796}{W/m^2}, \qquad I_2 = \frac{P}{4\pi r_2^2} = \qty{7.96e-4}{W/m^2}. $$

*Check.* The distance is ten times larger, so the intensity is a hundred times smaller, and the amplitude of the pressure is ten times smaller. A sound of $\qty{1}{W}$ is loud: Volume M6 puts these intensities on the [decibel]{.idx} scale. The [faintest sound that the ear hears]{.idx key="threshold of hearing"} at $\qty{1}{kHz}$ has about $I_0 = \qty{1e-12}{W/m^2}$. If only the inverse square law acted, the speaker would reach this intensity only at $r = \sqrt{P/(4\pi I_0)} = \qty{282}{km}$. Nobody hears a speaker that far away, so something else must remove the sound. The next part says what.
:::

## The limits of the inverse square law {#sec:wsp-inverse-square-limits}

@eq:wsp-inverse-square needs four conditions: a small source, a source that is the same in all directions, no reflections and no absorption. @fig:wsp-intensity-loglog shows what happens when each condition fails. On scales of the logarithm both of $I$ and of $r$, a power law is a straight line. The inverse square law is the line of slope $-2$.

::: figure fig:wsp-intensity-loglog {fig=m2-11-intensity-loglog width=1.0}
The intensity at the distance $r$ from a source of $\qty{1}{W}$, on scales of the logarithm. The inverse square law is the straight line of slope $-2$. Look at where each other curve leaves the line: near a long source, in a room, and far away at a high frequency.
:::

- *Near the source.* The law needs $r$ much larger than the size of the source and than the wavelength. Close to a source that is not small, the energy does not yet flow out along radii. A road with heavy traffic is a line source of length $L$. At $r \ll L$ the energy spreads over a cylinder, not a sphere, and the intensity falls only as $1/r$. The sum of the intensities of the small parts of the line gives $I = P\arctan\big(L/(2r)\big)/(2\pi L r)$. Far away, at $r \gg L$, this becomes $P/(4\pi r^2)$ again: from far away each source looks small.
- *Not the same in all directions.* A speaker sends more of its high notes to the front. Then $I$ depends on the direction as well as on $r$. Along each direction, far away, it still falls as $1/r^2$.
- *Reflections.* A wall or the ground sends a part of the sound back. A speaker on hard ground sends its power into a half space, so $I = P/(2\pi r^2)$. In a room the sound reflects many times and fills the room nearly evenly. This reflected sound does not fall with $r$; its level depends on how much the walls absorb [@pierce2019]. In @fig:wsp-intensity-loglog the walls absorb as much as an open window of $\qty{75}{m^2}$. Beyond $\qty{1.2}{m}$ the reflected sound is louder than the direct sound, and a talker sounds equally loud everywhere in the room.
- *Absorption.* The air turns a small part of the sound into heat on each metre of the path. Then $I = P e^{-\alpha r}/(4\pi r^2)$, and the absorption coefficient $\alpha$ grows quickly with the frequency. Here $\alpha$ is local to this chapter; it is not the angular acceleration of Volume M1. In air at $\qty{20}{°C}$ and a relative humidity of $\qty{50}{%}$, the standard values give $\alpha = \qty{1.07e-3}{m^{-1}}$ at $\qty{1}{kHz}$: half of the intensity is lost to heat in about $\qty{650}{m}$. At $\qty{8}{kHz}$, $\alpha = \qty{0.0242}{m^{-1}}$, and half is lost in $\qty{29}{m}$ [@iso1993]. This is why far thunder is a low rumble: its high notes do not arrive.

So the inverse square law is the rule for the energy of a small source in open air, between the [near field]{.idx} and the distance where absorption takes over. It also holds for the light of a star and for the radiation of a small antenna, as Volume E3 shows, for the same reason: the energy crosses each sphere.

::: check chk:wsp-plane-spherical
1. A plane wave of sound has $\mathbf{k} = \qty{(0, 0, -20)}{rad/m}$. In which direction does it travel, and what is its wavelength?
2. A small source in open air gives $\qty{0.040}{W/m^2}$ at $\qty{2.0}{m}$. What is the intensity at $\qty{6.0}{m}$, and what is the power of the source?
3. The amplitude of a spherical wave falls as $1/r$. Why not as $1/r^2$?
4. A small speaker stands on hard flat ground outdoors. What replaces $P/(4\pi r^2)$?
:::
