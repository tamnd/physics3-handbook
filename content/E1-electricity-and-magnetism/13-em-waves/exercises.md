---
title: Exercises
---

::: exercise exr:emw-units-c {level=1 kind=computation}
(a) Compute $1/\sqrt{\mu_0\varepsilon_0}$ from $\mu_0 = \const[4]{mu_0}$ and $\varepsilon_0 = \const[4]{epsilon_0}$, and show that the unit is the m/s. (b) How many times does light go round the Earth, a circle of \qty{40000}{km}, in one second?
:::

::: exercise exr:emw-pulse-later {level=1 kind=computation}
At $t = 0$ a pulse of the field $E_x$ has its peak, \qty{12}{V/m}, at $z = 0$, and it moves along $+z$. (a) Where is the peak at $t = \qty{20}{ns}$? (b) Find $B_y$ at the peak. (c) A second pulse of the same shape moves along $-z$. What is $B_y$ at its peak?
:::

::: exercise exr:emw-which-solution {level=1 kind=derivation}
Which of these functions solve the wave equation @eq:emw-wave-1d? Here $E_0$, $w$ and $k$ are constants. (a) $E_0\,\mathrm{e}^{-(z - ct)^2/w^2}$. (b) $E_0\sin(kz)\sin(kct)$. (c) $E_0\,(z^2 - c^2t^2)/w^2$. (d) $E_0\cos(kz - 2kct)$. (e) $E_0\,\mathrm{e}^{-(z^2 + c^2t^2)/w^2}$. For each one that does, say whether it is a pattern that moves to one side, a sum of two, or neither.
:::

::: exercise exr:emw-standing {level=2 kind=derivation}
Two sine waves of the same amplitude move in opposite directions: $E_x = E_0\cos(kz - \omega t) + E_0\cos(kz + \omega t)$, with $\omega = ck$. (a) Show that $E_x = 2E_0\cos(kz)\cos(\omega t)$. (b) Find $B_y$ from @eq:emw-b-equals-e-over-c for each of the two waves, and show that the sum is $B_y = (2E_0/c)\sin(kz)\sin(\omega t)$. (c) Where is $\mathbf{B}$ largest, compared with $\mathbf{E}$? Which picture of @fig:emw-predict does this wave fit? (d) Why does this not contradict @sec:emw-plane-waves?
:::

::: exercise exr:emw-frequencies {level=1 kind=computation}
Find the wavelength of (a) an AM radio wave of \qty{1.0}{MHz} and (b) a Wi-Fi signal of \qty{5.0}{GHz}. Find the frequency of (c) red light of \qty{650}{nm} and (d) X-rays of \qty{0.10}{nm}.
:::

::: exercise exr:emw-b-from-e {level=1 kind=computation}
A plane wave in vacuum has $\mathbf{E} = (\qty{6.0}{V/m})\,\hat{\mathbf{y}}\cos(kx + \omega t)$, with $k = \qty{6.28}{m^{-1}}$. (a) In which direction does it move? (b) Find its wavelength and its frequency. (c) Write $\mathbf{B}$ as a vector.
:::

::: exercise exr:emw-wave-direction {level=1 kind=context}
@fig:emw-exr-wave-direction shows $\mathbf{E}$ and $\mathbf{B}$ of a plane wave at one point, in three cases. In which direction does each wave move?
:::

::: figure fig:emw-exr-wave-direction {fig=e1-13-exr-wave-direction width=0.9}
The fields of a plane wave at one point, in three cases (a), (b) and (c). A cross in a circle points into the page, a dot in a circle out of it.
:::

::: exercise exr:emw-circular {level=2 kind=derivation}
A wave along $z$ has $\mathbf{E} = E_0\left(\cos(kz - \omega t)\,\hat{\mathbf{x}} + \sin(kz - \omega t)\,\hat{\mathbf{y}}\right)$. (a) Show that $|\mathbf{E}|$ is the same at every point and time. (b) At $z = 0$, which way does the tip of $\mathbf{E}$ turn, as seen by someone who looks toward the source? (c) Find $\mathbf{B}$, and show that $\mathbf{E}\cdot\mathbf{B} = 0$. (d) Show that $|\mathbf{S}|$ does not change in time, and find the intensity. Compare it with a linearly polarized wave of the same $E_0$.
:::

::: exercise exr:emw-three-polarizers {level=1 kind=computation}
Unpolarized light of the intensity $I_\mathrm{u}$ falls on three ideal polarizers in a row, with their axes at $0°$, $45°$ and $90°$, @fig:emw-exr-three-polarizers. (a) Find the intensity behind each polarizer. (b) Take out the middle one. What intensity passes now? (c) Where must the middle one be turned so that the most light passes?
:::

::: figure fig:emw-exr-three-polarizers {fig=e1-13-exr-three-polarizers width=0.9}
Three polarizers in a row. The lines on each sheet show its axis.
:::

::: exercise exr:emw-many-polarizers {level=2 kind=derivation}
Linearly polarized light falls on $N$ ideal polarizers in a row. The axis of the first is turned by $90°/N$ from $\mathbf{E}$ of the light, and each next one by $90°/N$ more, so the last is at $90°$. (a) Show that the intensity that passes is $I_0\cos^{2N}(\pi/(2N))$. (b) Compute it for $N = 2$, 10 and 100. (c) Use $\ln\cos x \approx -x^2/2$ for small $x$ to show that it goes to $I_0$ as $N \to \infty$. The light has been turned by $90°$ with almost no loss.
:::

::: exercise exr:emw-lab-malus {level=2 kind=context}
In @lab:emw-malus-phone the lens of real sunglasses passes the fraction $a$ of the intensity of light that is polarized along its axis, and the fraction $b$ of light polarized across it. (a) Show that the reading is $I(\theta) = I_\mathrm{A}\left(b + (a - b)\cos^2\theta\right)$, where $I_\mathrm{A}$ is the intensity from the screen. (b) Take $a = 0.80$ and $b = 0.004$. Find $I_\mathrm{max}/I_\mathrm{min}$. (c) How far from the minimum must you turn before the reading is twice the minimum? (d) Is it better to find the angle $\theta_0$ of the axis from the minimum or from the two angles where the reading is half the maximum? Why?
:::

::: exercise exr:emw-sun-mars {level=1 kind=computation}
Mars is at \qty{1.52}{au} from the Sun. Find the intensity of sunlight at Mars, and the amplitudes of $\mathbf{E}$ and $\mathbf{B}$ there, if you treat sunlight as one plane wave. Use \qty{1361}{W/m^2} at \qty{1.00}{au}.
:::

::: exercise exr:emw-phone {level=1 kind=computation}
A phone sends \qty{0.2}{W} of radio waves. Take it as a small source that sends evenly in all directions. Find the intensity and the amplitude of $\mathbf{E}$ (a) at \qty{1.0}{m} and (b) at \qty{10}{cm}. (c) Compare with sunlight. Why does a comparison of intensities not settle the effect on the body?
:::

::: exercise exr:emw-energy-box {level=1 kind=computation}
(a) How much energy of sunlight, of the intensity \qty{1361}{W/m^2}, is in a cube of \qty{1}{m} at the Earth, at one moment? (b) How long does the light take to cross the cube? Use the two results to find the intensity again.
:::

::: exercise exr:emw-poynting-coax {level=2 kind=derivation}
A coaxial cable has an inner wire of radius $a$ and an outer tube of radius $b$, @fig:emw-exr-coax. A battery at one end and a resistor at the other keep the voltage $V$ between them, and the current $I$ flows out along the wire and back along the tube. (a) Use the field of the coaxial capacitor of Chapter 5 to show that $E = V/(r\ln(b/a))$ between them, at the distance $r$ from the axis. (b) Find $B$ between them from Ampère's law (@law:bsv-ampere). (c) Find $\mathbf{S}$, and show that the power that flows through the space between the wire and the tube is $VI$. (d) How much power flows inside the metal of the wire, if the wire has no resistance?
:::

::: figure fig:emw-exr-coax {fig=e1-13-exr-coax width=0.9}
A coaxial cable seen end on, with the current out of the page in the inner wire and into it in the outer tube. Add $\mathbf{E}$, $\mathbf{B}$ and $\mathbf{S}$ at a point between them.
:::

::: exercise exr:emw-charging-capacitor {level=3 kind=derivation}
A capacitor has two round plates of radius $R$ at the distance $d$, with $d \ll R$. A current $I$ charges it. Ignore the field outside the plates. (a) Find $\mathbf{E}$ between the plates when the charge is $Q$. (b) Use the Ampère-Maxwell law (@law:mxw-ampere-maxwell) on a circle of radius $R$ between the plates to find $\mathbf{B}$ at the edge. (c) Find $\mathbf{S}$ at the edge, and show that it points into the gap. (d) Show that the power that flows in through the side of the gap is the rate of change of the energy $Q^2/(2C)$. Where does the energy of a capacitor come in?
:::

::: exercise exr:emw-laser-pointer {level=2 kind=estimation}
A green laser pointer sends \qty{5}{mW} at \qty{532}{nm} in a beam \qty{1.5}{mm} across. (a) Find its intensity and the amplitude of its $\mathbf{E}$. (b) The eye focuses the beam to a spot of about \qty{15}{\mu m} on the retina. Estimate the intensity on the retina. (c) Compare it with the image of the Sun on the retina, if you look at it: about \qty{1000}{W/m^2} at the ground, a pupil of \qty{3}{mm}, and an image \qty{0.16}{mm} across. Which is worse for the eye?
:::

::: exercise exr:emw-current-sheet {level=3 kind=derivation}
A flat sheet in the plane $z = 0$, so large that we take it as infinite, carries a current along $x$. Its current per width is zero for $t < 0$ and $K$ for $t > 0$. (a) Explain why a front of field moves away on each side, as in @fig:emw-step. (b) Use the Ampère-Maxwell law on a thin loop that crosses the sheet to find $B$ behind each front, and @eq:emw-step-speed to find $E$. (c) Show that the power per area that the two fronts carry away equals the power per area that the source of the current gives against the field $E$ at the sheet.
:::

::: exercise exr:emw-radar-pulse {level=1 kind=computation}
A radar sends a pulse with the power \qty{100}{kW} for \qty{1.0}{\mu s}. (a) How much energy does the pulse carry? (b) How long is the pulse in space? (c) How much momentum does it carry, and how much does the radar recoil?
:::

::: exercise exr:emw-tilted-sail {level=2 kind=derivation}
A flat sail that reflects all the light has the area $A$, and sunlight of the intensity $I$ falls on it at the angle $\theta$ to its normal, @fig:emw-exr-tilted-sail. (a) Show that the sail takes the power $IA\cos\theta$ from the beam. (b) The light leaves at the angle $\theta$ on the other side of the normal. Show that the force on the sail is along its normal, with the size $F = 2IA\cos^2\theta/c$. (c) A sail on a circle round the Sun speeds up or slows down by the part of $\mathbf{F}$ at right angles to the sunlight. Find the angle $\theta$ that makes this part largest.
:::

::: figure fig:emw-exr-tilted-sail {fig=e1-13-exr-tilted-sail width=0.8}
Sunlight falls on a tilted mirror sail at the angle $\theta$ to its normal and leaves at the same angle on the other side. Find the force on the sail.
:::

::: exercise exr:emw-comet-grain {level=2 kind=computation}
A grain of dust of the radius \qty{2.0}{\mu m} and the density \qty{2500}{kg/m^3} leaves a comet near the Earth's orbit. (a) Find $\beta$ from @eq:emw-beta. (b) The grain moves as if the mass of the Sun were $(1 - \beta)M_\odot$. How fast must it move to stay on a circle of radius \qty{1.00}{au}? Compare with the \qty{29.8}{km/s} of the Earth. (c) A grain leaves a body on a circle with the speed of that body. Show that it leaves the solar system if $\beta > 1/2$. Which grains of the density \qty{1000}{kg/m^3} do this?
:::

::: exercise exr:emw-flashlight {level=1 kind=estimation}
A spacecraft of mass \qty{1.0}{kg} has no engine but a torch, which sends \qty{1.0}{W} of light backward. (a) Find the force on it. (b) How long does the torch take to bring the craft to \qty{1.0}{m/s}? (c) A battery stores about \qty{3.6e4}{J}. What speed does the craft reach when the battery is empty, if all its energy goes into light?
:::

::: exercise exr:emw-dipole-receivers {level=1 kind=context}
A short vertical antenna sends radio waves. Three receivers are at the same distance from it, @fig:emw-exr-dipole-receivers: A at the height of the antenna, B straight above it, and C halfway between, at $45^\circ$. (a) Rank the intensities at A, B and C, and give their ratios. (b) The receiver at A uses a short straight rod as its antenna. In which direction should the rod point, and why?
:::

::: figure fig:emw-exr-dipole-receivers {fig=e1-13-exr-dipole-receivers width=0.7}
A short vertical antenna and three receivers at the same distance: A at its height, B straight above it and C at $45^\circ$.
:::

::: exercise exr:emw-dipole-distance {level=1 kind=computation}
At \qty{2.0}{km} from a short antenna, at right angles to it, the amplitude of $\mathbf{E}$ is \qty{0.030}{V/m}. Find the amplitude of $\mathbf{E}$ (a) at \qty{6.0}{km} in the same direction, and (b) at \qty{2.0}{km} in a direction at $30^\circ$ to the antenna. (c) By what factor is the intensity in (a) smaller than at \qty{2.0}{km}?
:::

::: exercise exr:emw-oven-lab {level=2 kind=context}
In the lab of @sec:emw-microwave-lab, one bar has soft spots at 1.5, 7.6, 13.9 and \qty{19.9}{cm}, each read to \qty{0.3}{cm}. The label of the oven says \qty{2450}{MHz}, which may be off by 1 percent. (a) Find $d$ and $c$. (b) Find the uncertainty of $c$. (c) A friend lays a bar in the other direction of the oven and finds spots \qty{7.0}{cm} apart. What value of $c$ does this give? Which of the two results should you trust, and why?
:::

## Talk about it

1. Faraday's law and the Ampère-Maxwell law each need a change in time to make a field. Explain in words why the two together let a wave move through empty space, but neither one by itself does.
2. The SI fixes $c$ exactly. Is it still a result of physics that $c = 1/\sqrt{\mu_0\varepsilon_0}$, or only a definition?
3. Sunlight carries more than a kilowatt through each square metre, and yet the electric field in it is only about a thousand volts per metre, less than the field near a charged comb. How can both be true?
