---
title: "Lab: counting the molecules in a syringe"
---

Boyle needed a tube of mercury taller than a person to test his law. Can we test it on a kitchen table? This lab does, with a plastic syringe and the pressure sensor of @lab:tem-jar-zero in a small bottle (@fig:gas-lab-setup). There is a catch. The sensor sits in a pocket of air that the scale of the syringe does not show, like the tube of @exr:gas-syringe-data. The readings find the volume of that pocket. Then the ideal-gas law counts the molecules of the trapped air.

::: figure fig:gas-lab-setup {fig=t1-02-lab-setup width=0.9}
The syringe of @lab:gas-syringe-count, not to scale. A syringe of \qty{60}{mL} is joined by a short tube to a small bottle with a BMP280 pressure sensor inside. The cable of the sensor passes through the lid, sealed with epoxy, to an Arduino. The air in the bottle and the tube, the hidden volume $V_\mathrm{d}$, is trapped with the air in the syringe, $V_\mathrm{s}$.
:::

::: lab lab:gas-syringe-count (Boyle's law and the number of molecules) {kind=home kit=maker}
*Goal.* Trap air in a syringe and a small bottle. Measure its pressure at six readings of the syringe scale, from \qty{10}{mL} to \qty{60}{mL}. Work at room temperature. From the readings, find the hidden volume of the bottle, the amount of the trapped air and the number of its molecules.

*Kit.* You need a plastic syringe of \qty{60}{mL} with a Luer tip, and a plastic pill bottle of about \qty{30}{mL} with a lid. Add about \qty{5}{cm} of silicone tube that fits tight on the tip. The electronics are a BMP280 pressure sensor board and a DS18B20 probe. They run on an Arduino Uno or an ESP32, with a USB cable, jumper wires and a \qty{4.7}{k\Omega} resistor. You also need epoxy glue, a drill of \qty{5}{mm} and a spring clamp.

*Steps.*

1. Drill two holes of \qty{5}{mm} in the lid of the bottle. Pass the four wires of the BMP280 through one, so that the board hangs inside the bottle, and push the silicone tube through the other. Fill both holes with epoxy on both sides of the lid, and let it set for a day. Screw the lid on and seal its edge with a ring of epoxy as well.
2. Join the BMP280 to the Arduino by its I2C pins, and the probe with the \qty{4.7}{k\Omega} resistor. Load a sketch that prints the pressure and the temperature of the probe every \qty{2}{s}. Print the pressure in kilopascals to two decimals, with the highest oversampling of the BMP280. Lay the probe on the table next to the syringe, so that it reads the room.
3. Set the plunger to the \qty{10}{mL} mark, with the tip open to the room. Read the pressure of the room, $p_0$. Push the tip into the silicone tube. The air is now trapped.
4. Pull the plunger out slowly to the \qty{20}{mL} mark. Read the scale at the edge of the black rubber seal, looking square to the syringe. Hold the plunger there with the spring clamp on the rod, against the end of the barrel. Wait until the pressure changes by less than \qty{0.02}{kPa} in \qty{10}{s}, and write it down.
5. Take readings in the same way at 30, 40, 50 and \qty{60}{mL}.
6. Push the plunger back to \qty{10}{mL} and read the pressure after \qty{5}{min}. If it lies more than \qty{0.1}{kPa} above $p_0$, air has leaked in. Seal the joints again and start over.
7. Once, pull the plunger fast from 50 to \qty{60}{mL}, and watch the pressure for a minute.

Why fill the syringe at \qty{10}{mL} and pull it out, instead of pushing it in? The BMP280 reads only from 30 to \qty{110}{kPa} [@bosch2021bmp280]. Air at room pressure pushed from 60 to \qty{30}{mL} would pass that range. Pulled from 10 to \qty{60}{mL}, it stays above \qty{40}{kPa}. Hold the syringe by the barrel, not around the air in it, so that your hand does not warm the air.

::: safety
At \qty{60}{mL} the air of the room pushes the plunger in with a force of about \qty{30}{N}, the weight of three kilograms. Keep your fingers out of the way of the rod. Let it go back slowly, never by letting go of the clamp. Do the drilling on a board, with the bottle held in a clamp, not in your hand. Use epoxy in a room with open windows, and keep it off your skin.
:::
:::

## The analysis

*Simulated readings.* The readings below are simulated readings, not a measurement. They come from a room at \qty{21.0}{°C} and \qty{100.80}{kPa}, with a hidden volume of \qty{31.5}{mL}. Each reading of the scale has a random error of \qty{0.15}{mL}, and each pressure one of \qty{0.02}{kPa}.

| $V_\mathrm{s}$ (mL) | $p$ (kPa) | $p V_\mathrm{s}$ (kPa mL) |
| --- | --- | --- |
| 10 | 100.80 | 1008 |
| 20 | 80.79 | 1616 |
| 30 | 67.58 | 2027 |
| 40 | 58.29 | 2332 |
| 50 | 51.20 | 2560 |
| 60 | 45.53 | 2732 |

*Boyle's law fails?* Look at the last column. The product $p V_\mathrm{s}$ is far from constant: it grows by a factor of 2.7. Pulling the plunger from 10 to \qty{60}{mL} multiplies the volume on the scale by 6. Yet the pressure falls by a factor of only 2.2. So the scale cannot show all the air. Add the hidden volume $V_\mathrm{d}$ of the bottle and the tube, and Boyle's law reads
$$ p (V_\mathrm{s} + V_\mathrm{d}) = nRT , $$
so that
$$ V_\mathrm{s} = nRT \cdot \frac{1}{p} - V_\mathrm{d} . $$ {#eq:gas-lab-line}
This is the trick of the lab. Plotted against $1/p$, the scale reading is a straight line. Its slope is $nRT$, and its intercept is $-V_\mathrm{d}$.

*The fit.* Fit a straight line to the six points of $V_\mathrm{s}$ against $1/p$ by least squares (@fig:gas-lab-fit). Its slope is \qty{4165(13)}{kPa mL}, and its intercept is \qty{-31.5(2)}{mL}. The points scatter about the line by \qty{0.13}{mL}, the size of the error in reading the scale. So the hidden volume is \qty{31.5(2)}{mL}, half of the full syringe. Now add it to each reading. The product $p (V_\mathrm{s} + V_\mathrm{d})$ is 4183, 4161, 4156, 4168, 4173 and \qty{4166}{kPa mL}, constant within 0.4 %. Boyle's law holds after all.

::: figure fig:gas-lab-fit {fig=t1-02-lab-fit width=1}
Simulated readings of @lab:gas-syringe-count. (a) The pressure against the scale of the syringe. The curve is Boyle's law, fitted with a hidden volume of \qty{31.5}{mL}. The dashed curve is Boyle's law with no hidden volume, through the first reading. (b) The scale reading against $1/p$ is a straight line, and it meets the axis at \qty{-31.5}{mL}.
:::

*The count.* The slope is $nRT$, so the temperature of the room gives the amount of air. With $T = \qty{294.15}{K}$,
$$ n = \frac{\qty{4165}{kPa mL}}{\qty{8.314}{J/(mol.K)} \times \qty{294.15}{K}} = \frac{\qty{4.165}{J}}{\qty{2446}{J/mol}} = \qty{1.703e-3}{mol} , $$
since one kilopascal times one millilitre is one millijoule. The trapped air holds $N = n N_\mathrm{A} = 1.026 \times 10^{21}$ molecules.

*The errors.* How well do we know this count? The slope is known to 0.3 %. The probe reads the room to \qty{0.5}{K} [@maxim2019ds18b20], which is 0.17 % of $T$. The BMP280 reads the pressure to \qty{0.1}{kPa} at most [@bosch2021bmp280], and this changes the slope by 0.1 %. Added in quadrature, these give $n$ to 0.4 %, so $N = (1.026 \pm 0.004) \times 10^{21}$.

*The leak.* Did air leak in during the run? Back at \qty{10}{mL}, the pressure after \qty{5}{min} is \qty{100.84}{kPa}. That is \qty{0.04}{kPa} above $p_0$, within twice the error of a reading. A leak would have let air in, since the pressure inside was lower, and raised the reading. Over the few minutes of the run, the leak changed $n$ by less than 0.05 %.

*The fast pull.* When the plunger is pulled fast from 50 to \qty{60}{mL}, the pressure first reads about \qty{1}{kPa} below the steady value. Within half a minute it climbs back to it. Why? The air pushes the plunger out and does work, so it cools as it expands. Then the walls warm it again. Chapter 3 finds the work, and Chapter 4 finds how much the air cools.

*What the lab shows.* A syringe and a sensor of three dollars count $10^{21}$ molecules to 0.4 %. The ideal-gas law and the Avogadro constant do the rest. At first the table looked like a failure of Boyle's law. It was a hidden volume, and a straight line drawn the right way both showed it and measured it. The same trick finds the volume of any closed space that a syringe can be joined to (@exr:gas-lab-bottle).
