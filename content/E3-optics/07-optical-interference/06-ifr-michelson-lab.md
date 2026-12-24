---
title: "Lab: a Michelson on the kitchen table"
---

Can a kitchen table hold an instrument that counts half wavelengths? It can, if the table is steady and the room is quiet. This lab builds a Michelson interferometer with a laser pointer and does two things with it. First it counts the fringes for a known move of a screw and finds the wavelength of the laser. Then it counts the fringes as a warm aluminium rod cools and finds how much the metal shrinks. The tables of this section show simulated readings, not a measurement, and @fig:ifr-lab-setup shows the set-up.

::: figure fig:ifr-lab-setup {fig=e3-07-lab-setup width=1}
The set-up seen from above, not to scale. The laser and a short lens light the beam splitter BS on a heavy board. The mirror M2 moves on a screw. The mirror M1 is stuck to the end of an aluminium rod of length $L$, whose far end is clamped to the board. The rings fall on a white card, where a phone with its light sensor at the centre of the rings counts them. A thermometer is taped to the middle of the rod.
:::

## The kit and the home build

A Michelson kit costs about 60 US dollars. It has a beam splitter, a compensator, two mirrors with fine tilt screws, and a micrometer screw that moves one mirror. On many kits a lever divides the move of the screw by a factor that the kit sheet gives. Here we take a kit whose screw moves the mirror by \qty{1}{\micro m} for each division. Read the sheet of your own kit and convert in the same way.

The home build costs about 10 dollars. A microscope slide serves as the beam splitter, and two small mirrors from a make-up kit serve as M1 and M2. Glue them with dabs of hot glue to a heavy board, such as a thick chopping board or a paving slab. The plain glass of the slide reflects only about 4 percent at each face, so the rings are faint. But each beam reflects once at the slide and passes through it once. So the two beams at the card are equal, and the fringes stay clear. The home build has no fine screw, so it cannot do part 1. For part 2 it uses the wavelength on the label of the laser, often \qty{650}{nm}, which can be off by \qty{10}{nm}.

## The model

The light sensor of the phone sits at the centre of the rings. Each time the mirror moves by $\lambda/2$, the centre passes one bright fringe and the sensor reads one peak. For a move $x$ of the screw, @eq:ifr-count gives $N = 2x/\lambda$, so the slope of $N$ against $x$ is $2/\lambda$.

A rod of length $L$ shrinks by $\Delta L = \alpha L\,\Delta T$ when it cools by $\Delta T$, where $\alpha$ is the linear expansion coefficient of the metal. M1 sits on the free end of the rod, so it moves by $\Delta L$, and
$$ N = \frac{2\alpha L\,\Delta T}{\lambda} , \qquad \alpha = \frac{\lambda}{2L}\,\frac{\mathrm{d}N}{\mathrm{d}T} . $$ {#eq:ifr-lab-alpha}
Aluminium has $\alpha = \qty{23.1e-6}{K^{-1}}$ near room temperature [@haynes2016]. A rod \qty{100}{mm} long then shrinks by \qty{2.3}{\micro m} for each kelvin, about 7 fringes of red light.

::: lab lab:ifr-michelson-kitchen (A Michelson on the kitchen table) {kind=home kit=optics}
*Goal.* Count the fringes for known moves of the mirror M2, and find the wavelength of the laser from the slope of $N$ against $x$. Count the fringes as a warm aluminium rod under M1 cools, and find the expansion coefficient of aluminium from @eq:ifr-lab-alpha.

*Kit.* A Michelson kit, or the home build of a microscope slide and two small mirrors on a heavy board. A red laser pointer of class 2, with a power below 1 mW and a label that says so, in a clamp. A short lens, such as a magnifier lens of 25 to \qty{50}{mm} or a glass bead, to spread the beam. A round aluminium rod about \qty{100}{mm} long and 6 to \qty{10}{mm} across, with a small mirror glued to one end. A clamp for its other end. A mug of hot water, a cloth, a kitchen thermometer with a probe, tape, a white card and a ruler. A phone with the free app phyphox, and a helper.

*Steps.*

1. Set the board on a steady table in a quiet room, away from draughts and from the mug. Clamp the far end of the rod to the board, with its mirror facing BS as M1.
2. Make the two arms equal to within a centimetre or two with the ruler. Switch on the laser and aim it at BS, below the height of your eyes.
3. Without the lens, tilt M1 and M2 until the two bright spots on the card fall on each other. Then put the lens in front of the laser. Rings appear on the card; tilt M2 a little until their centre is in view.
4. Open the *Light* measurement of phyphox, and hold the phone with its light sensor at the centre of the rings. Tape the phone in place.
5. For part 1, start recording, and turn the screw slowly in one direction by 20 divisions. Stop, write down the reading of the screw, and count the peaks on the graph. Go on in steps of 20 divisions to 100 divisions, always in the same direction, so that the slack of the screw does not enter.
6. For part 2, tape the probe of the thermometer to the middle of the rod. Soak the cloth in water from the mug, wrap it round the rod for two minutes, and take it away.
7. Start recording when the rod reads \qty{50}{°C}. Let the helper call out each step of \qty{3}{°C} as the rod cools, and mark the time of each call on the graph. Stop at \qty{32}{°C}, and count the peaks between the calls.

::: safety
The laser is a red pointer of class 2, below 1 mW. Never look into the beam, and never look at its reflection in a mirror or in the beam splitter. A Michelson sends part of the light back towards the laser and part out to the card: look only at the card. Keep the beam below the height of the eyes, and never point it at a person or an animal. Hot water scalds. Fill the mug below \qty{80}{°C} and keep it on a stable table away from the board. Wring out the cloth before you touch the rod. The edges of a microscope slide are sharp; cover them with tape.
:::
:::

## The analysis

*Simulated readings.* The readings of @tbl:ifr-lab-screw and @tbl:ifr-lab-rod are simulated readings, not a measurement. They come from a laser of \qty{652}{nm} and a rod of \qty{100.0}{mm} with $\alpha = \qty{23.1e-6}{K^{-1}}$, with errors of about one fringe in each count. Make your own runs and use your own numbers.

| Move $x$ of M2 (µm) | 20 | 40 | 60 | 80 | 100 |
| --- | --- | --- | --- | --- | --- |
| Count $N$ | 61 | 122 | 185 | 245 | 307 |

: Simulated counts of fringes for moves of the screw, from the start of the run. {#tbl:ifr-lab-screw}

A straight line through the origin fits the counts of @tbl:ifr-lab-screw with the slope $3.068$ fringes per micrometre. The counts scatter about it by less than one fringe. So $\lambda = 2/(\qty{3.068}{\micro m^{-1}}) = \qty{651.9}{nm}$ (@fig:ifr-lab-count (a)). The scatter gives an error of only \qty{0.9}{nm}. The screw is the weak point: a reading to half a division and a pitch known to 1 percent give $\lambda = (652 \pm 7)\ \mathrm{nm}$. Red laser pointers are sold at 635 to \qty{660}{nm}, and the label of this one said \qty{650}{nm}.

| $T$ (°C) | 50 | 47 | 44 | 41 | 38 | 35 | 32 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Count $N$ from \qty{50}{°C} | 0 | 21 | 43 | 63 | 86 | 106 | 127 |

: Simulated counts of fringes as the rod cools, read at each call of the helper. {#tbl:ifr-lab-rod}

The counts of @tbl:ifr-lab-rod fall on a straight line with the slope $\mathrm{d}N/\mathrm{d}T = -7.07 \pm 0.04$ fringes per kelvin (@fig:ifr-lab-count (b)). The sign only says that the rod shrinks. With the wavelength of part 1 and $L = \qty{100.0}{mm}$, @eq:ifr-lab-alpha gives
$$ \alpha = \frac{\qty{651.9e-9}{m}}{2 \times \qty{0.1000}{m}} \times \qty{7.07}{K^{-1}} = \qty{23.0e-6}{K^{-1}} . $$
The slope adds 0.6 percent to the error, the wavelength 1 percent and the length, read to \qty{0.5}{mm}, 0.5 percent. Together they give $\alpha = (23.0 \pm 0.3) \times 10^{-6}\ \mathrm{K^{-1}}$, against \qty{23.1e-6}{K^{-1}} from the tables.

::: figure fig:ifr-lab-count {fig=e3-07-lab-count width=1}
The simulated readings of @tbl:ifr-lab-screw and @tbl:ifr-lab-rod, not a measurement. (a) The count $N$ against the move $x$ of the screw, with the line through the origin of slope $2/\lambda$ for $\lambda = \qty{651.9}{nm}$. (b) The count against the temperature of the rod as it cools from 50 to \qty{32}{°C}. The fitted line has the slope $-7.07$ fringes per kelvin.
:::

*Uncertainty.* The error of $\pm 0.3 \times 10^{-6}$ counts only the scatter, the wavelength and the length. The thermometer reads the surface of the rod, which cools first, so it runs a little ahead of the metal inside. Cool the rod slowly, or wrap it loosely in paper, to make this lag small. Warm air near the rod also has a lower index, and as this air cools, its fringes add to those of the rod (@exr:ifr-lab-air). Run the count once more with a cold rod and a warm cloth near it but not on it. See whether the fringes move. The home build, with the wavelength from the label, reaches $\alpha$ to about 5 percent if the board stays at room temperature. A wooden board that warms creeps, and its creep adds fringes of its own.
