---
title: States of polarization
---

A polarizer, a crystal or a screen can change the polarization of light. To follow such a change we need more than the three words of E1, linear, circular and elliptical. We need a few numbers that fix the state, and a rule for the sense in which the field turns.

## The tip of the field

Take a plane wave of one frequency that moves along $+z$, toward a receiver. Its field lies in the plane of $x$ and $y$, and it has two parts:
$$ E_x = E_{0x}\cos(\omega t - kz) , \qquad E_y = E_{0y}\cos(\omega t - kz + \delta) . $$ {#eq:pol-components}
Three numbers fix the state: the two amplitudes $E_{0x} \ge 0$ and $E_{0y} \ge 0$, and the phase difference $\delta$, by which the $y$ part leads the $x$ part. A common phase of both parts only sets the start of the clock. E1 put the phase difference inside $\cos(kz - \omega t + \delta)$, which describes the same light with $\delta$ of the other sign.

At one point, say $z = 0$, the tip of $\mathbf{E}$ goes round a closed path once in each period. For visible light the period is about \qty{2}{fs}, so no eye and no sensor can follow the tip. They only see the path, through its effects. The path is a line, a circle or an ellipse, as @fig:pol-states shows.

::: figure fig:pol-states {fig=e3-05-states width=1}
The path of the tip of $\mathbf{E}$ at one point, seen by the receiver, with the light coming out of the page toward the reader. The $x$ axis points to the right and the $y$ axis points up. The dot marks the tip at $t = 0$, and the arrow shows its sense. (a) Linear light at $30^\circ$, with $\delta = 0$. (b) Right circular light, $E_{0x} = E_{0y}$ and $\delta = +90^\circ$: the tip turns clockwise. (c) Left circular light, $\delta = -90^\circ$: the tip turns anticlockwise. (d) Elliptical light with $E_{0y} = 0.6\,E_{0x}$ and $\delta = +60^\circ$. The dashed rectangle has the sides $2E_{0x}$ and $2E_{0y}$.
:::

## Linear light

With $\delta = 0$ the two parts swing in step, and $\mathbf{E} = (E_{0x},\ E_{0y})\cos(\omega t - kz)$. The field swings back and forth along a fixed line, at the angle $\theta$ from the $x$ axis with $\tan\theta = E_{0y}/E_{0x}$. With $\delta = 180^\circ$ the line lies at $-\theta$. Such light has **linear polarization**, and the line is its direction of polarization.

The irradiance of the wave is the sum of the irradiances of its two parts, $I = \tfrac12 c\varepsilon_0 (E_{0x}^2 + E_{0y}^2)$, by @eq:lit-irradiance. So linear light at the angle $\theta$ carries the fraction $\cos^2\theta$ of its irradiance in the $x$ part and $\sin^2\theta$ in the $y$ part. Light at $30^\circ$ has three quarters of its power in the $x$ part.

## Circular light

Now let the two parts have the same amplitude, $E_{0x} = E_{0y} = E_0$, and $\delta = +90^\circ$. At $z = 0$,
$$ E_x = E_0\cos\omega t , \qquad E_y = E_0\cos(\omega t + 90^\circ) = -E_0\sin\omega t . $$
The length of $\mathbf{E}$ stays $E_0$, and its direction turns at the rate $\omega$. At $t = 0$ the tip lies on the $+x$ axis, and a quarter of a period later it lies on the $-y$ axis. Seen by the receiver, it turns clockwise. Such light has **circular polarization**. With $\delta = -90^\circ$ the tip turns the other way.

Which of the two senses is right and which is left? This book names the sense as the receiver sees it, looking into the beam. Light whose tip turns clockwise is right circular, and anticlockwise is left circular. So $\delta = +90^\circ$ gives right circular light and $\delta = -90^\circ$ left circular light. Engineers name it the other way, by a right hand with its thumb along the beam. Their right-hand circular wave is our left circular light, so always say which rule you use.

The name of our rule has a reason that you see in space. At one instant, the tips of $\mathbf{E}$ along the beam lie on a helix (@fig:pol-handedness). For right circular light this helix is a right-handed screw, like a common corkscrew. The helix moves along the beam without turning, and at a fixed point the receiver sees its tip turn clockwise (@exr:pol-helix).

::: figure fig:pol-handedness {fig=e3-05-handedness width=1}
Right circular light. (a) The field at one instant, at points along the beam. The tips of the arrows lie on a right-handed helix of radius $E_0$ and pitch $\lambda$. (b) The receiver looks into the beam. As the helix moves toward the receiver without turning, the field at the receiver turns clockwise.
:::

## Elliptical light

For any other values of the amplitudes and of $\delta$, the tip goes round an ellipse. The ellipse fits in a rectangle with the sides $2E_{0x}$ and $2E_{0y}$, and it touches all four sides. Such light has **elliptical polarization**, and linear and circular light are its special cases. The sign of $\sin\delta$ gives the sense. For $0 < \delta < 180^\circ$ the tip turns clockwise and the light is right elliptical, and for $-180^\circ < \delta < 0$ it is left elliptical (@exr:pol-ellipse-read).

The ellipse is tilted. Its major axis makes the angle $\psi$ with the $x$ axis, where
$$ \tan 2\psi = \frac{2E_{0x}E_{0y}\cos\delta}{E_{0x}^2 - E_{0y}^2} . $$ {#eq:pol-tilt}
For $\delta = \pm 90^\circ$ the tilt is zero, and the axes of the ellipse lie along $x$ and $y$. For $E_{0x} = E_{0y}$ the right side has a zero below it, so $2\psi = \pm 90^\circ$, and the major axis lies at $45^\circ$ or $-45^\circ$.

::: example ex:pol-identify (Reading a state)
A wave has $E_x = (\qty{3.0}{V/m})\cos(\omega t - kz)$ and $E_y = (\qty{3.0}{V/m})\cos(\omega t - kz - 90^\circ)$. Describe its polarization, and find its irradiance.

*Estimate.* The amplitudes are equal and the parts are a quarter of a period apart, so the light is circular.

*Solution.* $E_{0x} = E_{0y} = \qty{3.0}{V/m}$ and $\delta = -90^\circ$. The light is circular, and $\delta < 0$ makes it left circular: the receiver sees the tip turn anticlockwise. Its irradiance is $\tfrac12 c\varepsilon_0 (3.0^2 + 3.0^2) = \tfrac12 \times 2.998 \times 10^8 \times 8.854 \times 10^{-12} \times 18 = \qty{0.024}{W/m^2}$.

*Check.* At $z = 0$ and $t = 0$ the field is $(3.0,\ 0)$, and a quarter of a period later it is $(0,\ 3.0)$. The tip moves from $+x$ to $+y$, which is anticlockwise.
:::

## Unpolarized and partly polarized light

The light of the Sun and of a lamp comes from a huge number of atoms. Each atom sends short wave trains with their own state and phase. The sum changes its state at random many times in a picosecond. Over the time of any sensor, every direction across the beam gets the same share of the power. Such light is called **unpolarized light**. It has a field as strong as that of polarized light, but its state does not stay fixed for long enough to matter.

Much of the light around us is a mixture, an unpolarized part and a polarized part. The light from the blue sky and the glare from a lake are partly polarized in this way. How can a sensor measure the mixture? Turn a polarizer in front of it and note the largest and the smallest irradiance. For a mixture whose polarized part is linear, the degree of polarization is
$$ P = \frac{I_\mathrm{max} - I_\mathrm{min}}{I_\mathrm{max} + I_\mathrm{min}} . $$ {#eq:pol-degree}
It is 0 for unpolarized light and 1 for linear light. Pust and Shaw measured up to $P = 0.66$ at \qty{450}{nm} in the clear sky, $90^\circ$ from the Sun [@pust2008].

::: check chk:pol-states
1. A wave has $E_{0x} = 0$ and $E_{0y} = \qty{5}{V/m}$. Describe its polarization.
2. Light is linear at $60^\circ$ from the $x$ axis. What fraction of its irradiance is in the $x$ part?
3. A wave has $E_{0x} = E_{0y}$ and $\delta = +90^\circ$. Does the receiver see its tip turn clockwise or anticlockwise, and what does this book call it?
4. A turning polarizer in front of a sensor gives readings from \qty{20}{lx} to \qty{60}{lx}. Find the degree of polarization.
:::
