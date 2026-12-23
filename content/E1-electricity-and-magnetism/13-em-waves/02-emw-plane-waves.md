---
title: Plane waves and polarization
---

Look at the screen of a phone through polarized sunglasses, and turn the glasses slowly. With many screens the picture goes dark at one angle and comes back as you turn further. So light has more than a colour and a brightness: it has a direction across its path. This is the direction of $\mathbf{E}$, called the polarization. This section finds the directions of the two fields in a wave, and it uses the simplest shape of @sec:emw-wave-equation, the sine. A radio station sends a sine wave of one frequency, a laser sends light of almost one frequency, and every other wave is a sum of sine waves (Fourier's theorem).

## A sine wave

Take the shape $f(s) = E_0\cos(ks)$ in @sec:emw-wave-equation, with $s = z - ct$. Then
$$ E_x = E_0\cos(kz - \omega t) , \qquad B_y = \frac{E_0}{c}\cos(kz - \omega t) , \qquad \omega = ck . $$ {#eq:emw-sine}
The constant $E_0$ is the *amplitude*, the largest value of the field. At one moment, the field repeats along $z$ after the *wavelength* $\lambda$, where $k\lambda = 2\pi$; the constant $k = 2\pi/\lambda$ is the *[wave number]{.idx}*. At one point, the field repeats in time after the *period* $T$, where $\omega T = 2\pi$; the *frequency* is $f = 1/T = \omega/(2\pi)$. So $\omega = ck$ says
$$ c = f\lambda . $$ {#eq:emw-c-f-lambda}
In one period the wave moves by one wavelength. @fig:emw-sine shows the two views of the same wave: a snapshot along $z$ and a record in time at one point.

::: figure fig:emw-sine {fig=e1-13-sine width=1}
The sine wave @eq:emw-sine. (a) A snapshot along $z$ at $t = 0$ (solid) and a quarter of a period later (dashed): the crest moves to the right by $\lambda/4$. (b) The field at the point $z = 0$ against time. Read the wavelength from (a) and the period from (b).
:::

::: example ex:emw-fm (An FM radio wave)
An FM station sends at $f = \qty{100}{MHz}$. Find the wavelength, the wave number and the angular frequency.

By @eq:emw-c-f-lambda,
$$ \lambda = \frac{c}{f} = \frac{\const{c}}{\qty{1.00e8}{Hz}} = \qty{3.00}{m} , $$
and $k = 2\pi/\lambda = \qty{2.10}{m^{-1}}$, $\omega = 2\pi f = \qty{6.28e8}{s^{-1}}$. A car antenna, a rod of about \qty{0.75}{m}, is a quarter of the wavelength.
:::

## Plane waves in any direction

The fields of @eq:emw-sine have the same value at every point of a plane $z = \text{const}$. Such a wave is a plane wave: its wave fronts, the surfaces of equal phase, are parallel planes. A wave far from its source looks like this over a small region, as the waves of the sea look straight on a short stretch of beach far from the storm that made them.

::: definition def:emw-plane-wave (Plane wave)
A **plane wave** of one frequency, moving in the direction of the unit vector $\hat{\mathbf{k}}$, has the fields
$$ \mathbf{E} = \mathbf{E}_0\cos(\mathbf{k}\cdot\mathbf{r} - \omega t) , \qquad \mathbf{B} = \mathbf{B}_0\cos(\mathbf{k}\cdot\mathbf{r} - \omega t) , $$ {#eq:emw-plane-wave}
with constant vectors $\mathbf{E}_0$ and $\mathbf{B}_0$ and the *wave vector* $\mathbf{k} = k\hat{\mathbf{k}}$, $k = 2\pi/\lambda$.
:::

The wave equation @eq:emw-wave-3d holds for each component of each field. For a plane wave, $\nabla^2\mathbf{E} = -k^2\mathbf{E}$ and $\partial^2\mathbf{E}/\partial t^2 = -\omega^2\mathbf{E}$, so the wave equation gives $\omega = ck$ again. But the equations of Maxwell say more than the wave equation, and they fix the directions of the fields.

::: derivation der:emw-transverse (The fields of a plane wave)
Write $\phi = \mathbf{k}\cdot\mathbf{r} - \omega t$. The gradient of $\cos\phi$ is $-\mathbf{k}\sin\phi$, and its derivative in time is $\omega\sin\phi$.

*Gauss's law.* $\nabla\cdot\mathbf{E} = -(\mathbf{k}\cdot\mathbf{E}_0)\sin\phi$. This is zero at every point only if
$$ \mathbf{k}\cdot\mathbf{E}_0 = 0 . $$
In the same way, $\nabla\cdot\mathbf{B} = 0$ gives $\mathbf{k}\cdot\mathbf{B}_0 = 0$. Both fields are at a right angle to the direction of travel: the wave is *transverse*.

*Faraday's law.* For a constant vector $\mathbf{a}$, $\nabla\times(\mathbf{a}\,h) = \nabla h\times\mathbf{a}$ for a scalar function $h$. So
$$ \nabla\times\mathbf{E} = -\sin\phi\,(\mathbf{k}\times\mathbf{E}_0) , \qquad -\frac{\partial\mathbf{B}}{\partial t} = -\omega\sin\phi\,\mathbf{B}_0 . $$
These are equal at every point and time when $\omega\mathbf{B}_0 = \mathbf{k}\times\mathbf{E}_0$. With $\omega = ck$,
$$ \mathbf{B}_0 = \frac{1}{c}\,\hat{\mathbf{k}}\times\mathbf{E}_0 , \qquad B_0 = \frac{E_0}{c} . $$ {#eq:emw-b0}
The Ampère-Maxwell law gives nothing new: it holds when @eq:emw-b0 holds and $\omega = ck$.
:::

So in a plane wave in vacuum:

- $\mathbf{E}$, $\mathbf{B}$ and $\hat{\mathbf{k}}$ are at right angles to each other, and $\mathbf{E}\times\mathbf{B}$ points along $\hat{\mathbf{k}}$;
- $E = cB$ at every point and every time;
- the two fields are in phase: they are zero at the same places and largest at the same places.

The last point settles @fig:emw-predict: picture (a) is right. The pendulum picture is wrong because a wave is not a system that stays in one place. Its energy does not go back and forth between $\mathbf{E}$ and $\mathbf{B}$; it moves forward with the wave (@sec:emw-energy). @fig:emw-plane-wave shows the fields along one line of a plane wave.

::: figure fig:emw-plane-wave {fig=e1-13-plane-wave-3d width=1 interactive=plane-wave}
The fields of a plane wave at one moment, drawn along the $z$ axis. $\mathbf{E}$ (ink) lies in the plane of $x$ and $z$, $\mathbf{B}$ (accent) in the plane of $y$ and $z$. Check at a few points that $\mathbf{E}\times\mathbf{B}$ points along the direction of travel. The same pattern fills every line parallel to $z$.
:::

::: example ex:emw-b-field (The magnetic field of a radio wave)
Near a strong transmitter a plane wave moves north, along $+y$, with $\mathbf{E}$ vertical. At one moment $\mathbf{E}$ points up and has the size \qty{30}{V/m}. Find $\mathbf{B}$.

By @eq:emw-b0, $B = E/c = (\qty{30}{V/m})/\const{c} = \qty{1.0e-7}{T}$, or \qty{0.10}{\mu T}. Take $x$ east, $y$ north and $z$ up. Then $\hat{\mathbf{k}} = \hat{\mathbf{y}}$ and $\mathbf{E} \propto \hat{\mathbf{z}}$, so $\mathbf{B} \propto \hat{\mathbf{y}}\times\hat{\mathbf{z}} = \hat{\mathbf{x}}$: east. The field of the Earth is some \qty{50}{\mu T}, 500 times more. A compass does not see the wave, but the field of the wave changes $10^{8}$ times a second, and an antenna that is tuned to it does.
:::

## Polarization

Shake the end of a rope up and down, and a wave that swings up and down runs along it. Shake it from side to side, and the wave swings from side to side. The field $\mathbf{E}$ has the same freedom, because it only has to be at a right angle to the path. In @eq:emw-plane-wave the direction of $\mathbf{E}_0$ is fixed. Such a wave is *[linearly polarized]{.idx key="polarization!linear"}*, and the direction of $\mathbf{E}$ is its direction of polarization. The tip of $\mathbf{E}$, seen at one point, goes back and forth along a line. For a wave along $z$, the field can be in any direction in the plane of $x$ and $y$.

Add two linearly polarized waves along $z$ with the same frequency, one polarized along $x$ and one along $y$. The sum is again a solution, because the equations are linear:
$$ E_x = E_{0x}\cos(kz - \omega t) , \qquad E_y = E_{0y}\cos(kz - \omega t + \delta) . $$ {#eq:emw-two-components}
If the phase difference $\delta$ is zero, the sum is polarized along a line between the axes. If $\delta = \pm 90°$ and $E_{0x} = E_{0y}$, the tip of $\mathbf{E}$ at one point goes round a circle, once in each period: the wave is *[circularly polarized]{.idx key="polarization!circular"}*. For other values the tip goes round an ellipse: the wave is *[elliptically polarized]{.idx key="polarization!elliptical"}*. @fig:emw-polarization shows the paths.

::: figure fig:emw-polarization {fig=e1-13-polarization width=1}
The path of the tip of $\mathbf{E}$ at one point, seen with the wave coming toward you, for the sum @eq:emw-two-components. (a) Linear, $\delta = 0$. (b) Circular, $E_{0x} = E_{0y}$ and $\delta = 90°$. (c) Elliptical. (d) Unpolarized light: the direction changes at random, too fast for any sensor to follow.
:::

::: definition def:emw-polarization (Polarization of a wave)
The **polarization of a wave** of one frequency is the path that the tip of $\mathbf{E}$ follows at one point: a line, a circle or an ellipse. The light of the Sun and of a lamp is *[unpolarized]{.idx key="unpolarized light"}*: it is a sum of waves from a huge number of atoms with random directions and phases. Its direction of $\mathbf{E}$ changes at random every few femtoseconds, much faster than any eye or sensor can follow.
:::

## Polarizers

To find the direction of $\mathbf{E}$ we need something that treats two directions differently. A *[polarizer]{.idx}* passes the part of $\mathbf{E}$ along one direction, its axis, and stops the part at a right angle to it. The simplest one is a grid of parallel metal wires, spaced closer than the wavelength (@fig:emw-wire-grid). The part of $\mathbf{E}$ along the wires drives currents in them. The currents make their own wave, which cancels the incident wave behind the grid, and they lose energy as heat. The part of $\mathbf{E}$ across the wires cannot drive a current far, so it passes. The axis of a [wire grid]{.idx key="polarizer!wire grid"} is at a right angle to the wires. A grid of wires a few centimetres apart is a polarizer for microwaves; [Hertz]{.idx key="Hertz, Heinrich"} used one in 1888.

::: figure fig:emw-wire-grid {fig=e1-13-wire-grid width=1}
A grid of vertical wires as a polarizer. (a) A wave with $\mathbf{E}$ along the wires drives currents $I$ in them and does not pass. (b) A wave with $\mathbf{E}$ across the wires passes. Note that the axis of the polarizer is at a right angle to the wires.
:::

For light, the wires must be closer than a few hundred nanometres. [Edwin Land]{.idx key="Land, Edwin"} made such a sheet in 1938: a plastic film that is stretched so that its long molecules line up, and dyed with iodine, which lets electrons move along the molecules [@land1951]. The film acts as a grid of molecular wires. It is in sunglasses, in camera filters, and in every [liquid crystal display]{.idx} (LCD): the light that leaves an LCD has passed a polarizer last, so it is linearly polarized. Most OLED screens also have a polarizer on top, to cut the glare of room light.

::: derivation der:emw-malus (Malus's law)
A linearly polarized wave with the amplitude $E_0$ falls on an ideal polarizer whose axis makes the angle $\theta$ with $\mathbf{E}_0$. Write $\mathbf{E}_0$ as a part $E_0\cos\theta$ along the axis and a part $E_0\sin\theta$ across it. Only the first passes. The intensity of a wave, the power per area, is proportional to the square of its amplitude (@sec:emw-energy shows this). So the intensity behind the polarizer is
$$ I = I_0\cos^2\theta , $$ {#eq:emw-malus}
where $I_0$ is the intensity of the wave that falls on it. For unpolarized light, $\theta$ takes all values with equal weight. The mean of $\cos^2\theta$ over a full turn is $\tfrac{1}{2}$, so an ideal polarizer passes half of the intensity of unpolarized light, and the light behind it is polarized along the axis.
:::

[Étienne-Louis Malus]{.idx key="Malus, Étienne-Louis"} published [the law]{.idx key="Malus's law"} in 1809, from light reflected by glass, long before anyone knew that light is a wave of fields. @fig:emw-polarizer shows two polarizers in a row, and @fig:emw-malus the law. With the two axes at a right angle, no light passes. Put a third polarizer between them at $45°$, and light passes again: each polarizer takes a new part of the field that passed the one before it (@exr:emw-three-polarizers).

::: figure fig:emw-polarizer {fig=e1-13-polarizer width=1}
Unpolarized light passes the first polarizer, P1, and then a second polarizer, P2, whose axis is turned by the angle $\theta$. Short lines on each sheet show its axis. Between the sheets, the arrow shows $\mathbf{E}$ and its part along the axis of P2.
:::

::: figure fig:emw-malus {fig=e1-13-malus width=0.8}
Malus's law @eq:emw-malus: the intensity behind P2 as a fraction of the intensity in front of it, against the angle $\theta$. The marks are at steps of $15°$, the angles of the lab below. The dashed line is at one half: the mean over all angles.
:::

## Lab: polarized light from a phone

::: lab lab:emw-malus-phone (Malus's law with two phones and a pair of sunglasses) {kind=home kit=phone}
*Kit.* Two phones. Phone A has an LCD or OLED screen; phone B has the free app phyphox, which reads the light sensor near its front camera. A pair of polarized sunglasses (test them: look at phone A through one lens and turn the glasses; if the screen goes dark at some angle, they are polarized). A paper protractor, tape, a pencil, and a stack of books or boxes about \qty{10}{cm} high on each side of phone A. A room that you can make dark.

*Steps.*

1. Tape the protractor to the table. Lay phone A face up on it, with the centre of its screen on the centre of the protractor. Draw a line along the long edge of the phone on the paper as the zero mark. Show a white page on phone A at full brightness, and switch off its automatic brightness.
2. Tape one lens of the sunglasses flat on top of the two stacks, over the centre of the screen, about \qty{10}{cm} above it. Lay phone B face down on the lens, with its light sensor over the centre of the lens. (Find the sensor: in phyphox, open *Light* and cover parts of the top of the phone with a finger until the reading drops.)
3. Make the room dark. Start the *Light* measurement in phyphox, and read the illuminance with phone A at $0°$.
4. Turn phone A in steps of $15°$, from $0°$ to $180°$, keeping the centre of its screen on the centre of the protractor. At each angle, wait two seconds and write down the reading.
5. Switch off the screen of phone A and read the dark level $I_\mathrm{d}$. It comes from the leftover light in the room.
6. Repeat steps 3 to 5 twice.

::: safety
Never look at the Sun, with or without the sunglasses: polarized lenses do not make the Sun safe to look at. Do not take apart a phone or its screen; it has glass and a battery inside. Fix the lens and the stacks so that phone B cannot fall. The lab uses no mains power apart from the phone chargers, if any.
:::
:::

*Analysis.* Subtract the dark level from each reading, $I = I_\mathrm{read} - I_\mathrm{d}$. Find the angle of the largest reading, $\theta_0$, and set $\theta$ to the angle from it. Plot $I$ against $\cos^2\theta$. Malus's law predicts a straight line through the origin. Real sunglasses do not stop all the light at $90°$, so expect a line $I = I_\mathrm{min} + (I_\mathrm{max} - I_\mathrm{min})\cos^2\theta$ with a small $I_\mathrm{min}$. The ratio $I_\mathrm{max}/I_\mathrm{min}$ tells you how good the lens is as a polarizer. @fig:emw-phone-lab shows the set-up.

::: figure fig:emw-phone-lab {fig=e1-13-phone-lab width=0.9}
The set-up of the lab, seen from the side. Phone A lies face up on the protractor and sends polarized light up through the lens of the sunglasses, which rests on two stacks. Phone B lies face down on the lens, with its light sensor over the centre of the screen.
:::

*Uncertainty.* You can read the angle to about $2°$. Near $45°$, where $\cos^2\theta$ changes fastest, $2°$ changes $\cos^2\theta$ by about 0.035, three to four percent of $I_0$. The sensor of phone B changes its range by itself and is not exactly linear at low light. Check it: put one, then two, sheets of white paper on the lens at $\theta = 0$; if each sheet passes the same fraction, the readings form a geometric series. A screen that flickers (many OLED screens dim by blinking) makes the reading jump; take the middle of the readings over two seconds.

::: check chk:emw-plane-waves
1. A plane wave moves along $-x$, with $\mathbf{E}$ along $+z$ at some point. Which way does $\mathbf{B}$ point there?
2. Green light has the wavelength \qty{550}{nm}. Find its frequency.
3. Two ideal polarizers have their axes at $60°$. Unpolarized light of the intensity $I_\mathrm{u}$ falls on the first. What intensity leaves the second?
4. Why is a grid of wires a polarizer for microwaves, but not for visible light, if its wires are \qty{1}{mm} apart?
:::
