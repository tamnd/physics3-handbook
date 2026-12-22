---
title: A budget at one part in a billion
---

An absolute gravimeter answers the question of this book with a length and a time, as the phone does, but a million times better. In the FG5 a corner cube, a mirror that sends light back the way it came, falls freely in a vacuum chamber for about 0.2 s. A laser interferometer measures its fall in wavelengths of light, and a rubidium clock times the fringes (@fig:bdg-fg5). A fit of the position against time gives $g$. The instrument repeats the drop many times, and its makers gave its budget in 1995 [@niebauer1995]. The data set `fg5-budget` holds that budget as an open paper reprints it [@rodriguezpujol2005gravity].

::: figure fig:bdg-fg5 {fig=f2-05-fg5 width=0.9}
A simplified schematic of an FG5 absolute gravimeter, not to scale; in the instrument the second corner cube sits below the chamber, in line with the falling one. At the top, a vacuum chamber in which a corner cube falls freely. Below it, a laser beam is split; one part goes up to the falling corner cube and back, the other to a second corner cube held still on a long soft spring. The two beams meet at a detector, which counts the fringes, and a rubidium clock times them.
:::

## The terms

Geodesists give such budgets in microgals, where one microgal is $10^{-8}$ m/s². The table gives them in nm/s², ten to the microgal. Each term is a standard uncertainty.

| Term | $u$ (nm/s²) | What it is |
| --- | --- | --- |
| Residual air pressure | 1 | drag of the gas left in the chamber |
| Differential temperature | 1 | gas forces from a temperature difference across the chamber |
| Magnetic field gradient | 1 | magnetic force on the falling cart |
| Electrostatics | 1 | electric forces between the cart and the chamber |
| Attraction of the apparatus | 1 | the pull of the instrument's own mass |
| Verticality | 1 | tilt of the beam, which then measures $g$ times the cosine of the tilt |
| Air gap modulation | 6 | change of the light path in the air outside the chamber |
| Laser wavelength | 1 | the standard of length |
| Corner-cube rotation | 3 | a cube that turns about a point other than its optical centre |
| Coriolis effect | 4 | an east or west motion of the falling cube |
| Floor recoil and tilt | 1 | the kick of the drop on the floor |
| Electronic phase shift | 6 | delay of the fringe signal, which changes as the fringes speed up |
| Frequency standard | 2 | the standard of time |
| Glass wedges | 3 | errors of the path in windows and beam splitters |
| Diffraction | 2 | a beam that is not a plane wave has fringes spaced slightly more than half a wavelength |

The fifteen terms are independent sources, and the result is their sum in the model of the instrument. By @eq:bdg-rss, the squares add to 122 in units of (nm/s²)², and $u_\mathrm{c} = \qty{11.05}{nm/s^2}$, which rounds to the published 1.1 microgal. That is $1.1 \times 10^{-9}$ of $g$, about one part in a billion. The plain sum of the terms would be 34 nm/s².

## How the two budgets compare

Look first at the shape, with the two budgets side by side on one logarithmic scale (@fig:bdg-fg5-phone). The two largest terms of the FG5, 6 nm/s² each, hold 30 percent of the variance each. Eight terms of 1 nm/s² hold 7 percent together. No single term dominates as $d$ dominates the phone. A budget like this is the mark of an instrument that has been improved for decades: each time one term led, the makers worked on it until it no longer did.

::: figure fig:bdg-fg5-phone {fig=f2-05-fg5-phone width=1}
Two budgets on one logarithmic scale of the contribution to $g$, in m/s². (a) The simulated phone pendulum after the pencil: six dots from $1.3 \times 10^{-3}$ to $1.5 \times 10^{-2}$, and $u_\mathrm{c} = \qty{1.9e-2}{m/s^2}$. (b) The FG5: fifteen dots, stacked where terms are equal, from $1 \times 10^{-9}$ to $6 \times 10^{-9}$, and $u_\mathrm{c} = \qty{1.1e-8}{m/s^2}$. The scale runs from $10^{-9}$ to $10^{-1}$ m/s², with a gap of more than five decades between the two groups.
:::

Then look at the content. The FG5 has a standard of length and a standard of time, as the phone has a tape and a clock. It has terms of the method: the air in the chamber, the forces on the cart and the rotation of the cube. These play the part of the amplitude, the size of the phone and the air for the pendulum. And it has terms of the site: the Coriolis effect, the floor and the air gap.

::: example ex:bdg-ratio (The phone and the FG5)
Compare the combined standard uncertainty of the phone pendulum after the pencil, 0.018651 m/s², with that of the FG5. Then compare the standards of time: the phone clock within $\pm 50$ ppm, and the frequency standard of the FG5, 2 nm/s².

*Estimate.* A part in 500 against a part in $10^9$: a ratio of about two million.

*Solve.* With $u_\mathrm{c} = \qty{1.105e-8}{m/s^2}$ for the FG5, the ratio is $0.018651/1.105 \times 10^{-8} = 1.7 \times 10^6$. The phone clock has a relative standard uncertainty of $50 \times 10^{-6}/\sqrt{3} = 2.887 \times 10^{-5}$. Since $g$ goes as $1/T^2$, it gives $2 \times 2.887 \times 10^{-5} \times \qty{9.8085}{m/s^2} = \qty{5.66e-4}{m/s^2}$. Against $\qty{2e-9}{m/s^2}$, that is a ratio of $2.8 \times 10^5$.

*Check.* The clock ratio is smaller than the ratio of the budgets: the phone clock is one of its better terms. The phone is limited by its object, the centre of mass, and the FG5 by its electronics and its set-up.
:::

## What the table leaves out

The published budget covers the instrument only. It gives no correction values, and it does not say which terms are Type A and which Type B. The site adds more, and at this level every effect of @fig:bdg-fishbone that the phone could ignore returns. The tides change $g$ by up to about 3 parts in $10^7$, some 3000 nm/s², and are removed with a model. The loading of the crust by the ocean tides is known to 20 to 50 nm/s² [@rodriguezpujol2005gravity]. The air above the site pulls up on the instrument: $g$ changes by about $-3$ nm/s² for each hectopascal of air pressure. The gravity falls by about 30 nm/s² for each centimetre of height, so the height of the measurement must be known to a few millimetres. A full result at a site is therefore less precise than 11 nm/s². The budget of an instrument and the budget of a measurement are not the same thing, and a report must say which it gives.

::: check chk:bdg-gravimeter
1. Find $u_\mathrm{c}$ of the FG5 if the two terms of 6 nm/s² were halved.
2. Which term of the FG5 table plays the part of the class of the tape in the budget of the phone?
3. A gravimeter is set up 5 mm higher than its record says. By about how much is its value of $g$ off?
:::
