---
title: "Lab: water that boils in a syringe"
---

A pot on a stove can only show the boiling point at the pressure of the room. To trace the curve of @fig:phs-curve, the pressure has to change. The syringe and the pressure sensor of @lab:gas-syringe-count do that on a kitchen table. Pull the plunger, and the pressure over a little hot water falls until the water boils. The pressure at the first bubbles is the vapour pressure at the temperature of the water (@fig:phs-lab-setup).

::: figure fig:phs-lab-setup {fig=t1-12-lab-setup width=1 interactive=phs-syringe}
The kit of @lab:phs-syringe-boil, not to scale. (a) The syringe of \qty{60}{mL} stands tip up in a clamp, with \qty{10}{mL} of hot water on its plunger. A short tube joins its tip to the bottle with the BMP280 sensor of @lab:gas-syringe-count. The jar of hot water holds the probe. (b) As the plunger is pulled down, the trapped air spreads into a larger space and its pressure falls. When it falls to the vapour pressure of the water, the water boils.
:::

::: lab lab:phs-syringe-boil (Water that boils in a syringe) {kind=home kit=maker}
*Goal.* Make hot water boil at pressures from about 40 to \qty{70}{kPa}, by pulling the plunger of a syringe. Measure the pressure at the first bubbles at six temperatures from \qty{90}{°C} down to \qty{78}{°C}. Compare the readings with the curve of the vapour pressure, and find the latent heat from their slope.

*Kit.* Use the syringe, the tube, the bottle with the BMP280 and the Arduino of @lab:gas-syringe-count, with the DS18B20 probe of @lab:tem-jar-zero. You also need a kettle, a glass jar of about \qty{0.5}{L}, a thick towel, a clamp on a stand and kitchen gloves.

*Steps.*

1. Check the probe first. Hold it in the steam close above a kettle that boils hard, and read it with the pressure of the room. At \qty{100.80}{kPa} the NIST data give \qty{99.83}{°C} [@lemmon2026]. Note the difference and correct each later reading by it.
2. Fill the jar with water from the kettle, stand it on the towel and put the probe in it. Wait until the probe reads near \qty{91}{°C}.
3. Draw hot water into the syringe and push it out again three times, so that the barrel warms. Then draw \qty{10}{mL}, turn the syringe tip up, and push out every bubble of air.
4. Push the tip into the tube, and stand the syringe tip up in the clamp. Pull the plunger down at about \qty{2}{mL} each second. Watch the water.
5. At the first burst of bubbles, stop and read the pressure, the jar probe and the scale of the syringe. Do it within half a minute of drawing the water.
6. Push the plunger back slowly. Bubbles of vapour vanish at once, while a bubble of air stays. If one stays, empty the syringe and start this reading again.
7. Empty the syringe into the sink. Repeat steps 3 to 6 each time the jar has cooled by about \qty{2.5}{K}, down to about \qty{78}{°C}.

Why stop near \qty{78}{°C}? The air in the bottle sets how low the pull can take the pressure. With \qty{31.5}{mL} of hidden air and \qty{50}{mL} of gas space at the end of the scale, the pressure falls only to \qty{39.0}{kPa}. That is the vapour pressure at \qty{75.2}{°C}, so cooler water does not boil. The sensor is not the limit, since the BMP280 reads down to \qty{30}{kPa} [@bosch2021bmp280].

::: safety
Water near \qty{90}{°C} scalds in a second, and so does the steam of the kettle. Wear the gloves, hold the probe by its cable in step 1, hold the syringe by the barrel and keep the tip pointed away from people. Stand the jar on the towel where it cannot be knocked over, and keep children and pets away. Near the end of the pull the air pushes the plunger back with about \qty{30}{N}. Let it go back slowly, never by letting go. Keep the Arduino and its cable away from the water. Plastic syringes soften above about \qty{100}{°C}, so never put one in the boiling kettle.
:::
:::

## The analysis

*Simulated readings.* The readings of @tbl:phs-lab-boil are simulated readings, not a measurement. They come from a room at \qty{21.0}{°C} and \qty{100.80}{kPa}, with the hidden volume of \qty{31.5}{mL} found in @lab:gas-syringe-count. The water in the syringe is \qty{0.9}{K} cooler than the jar, since it lost heat to the plastic. It boils at its vapour pressure from the NIST data [@lemmon2026], and each pressure has a random error of 0.4 percent.

| jar (°C) | $p$ (kPa) | scale (mL) | $p_\mathrm{s}$ of the data (kPa) |
| --- | --- | --- | --- |
| 90.2 | 67.94 | 25.2 | 70.72 |
| 87.7 | 62.13 | 29.6 | 64.27 |
| 85.1 | 56.01 | 35.2 | 58.10 |
| 82.6 | 50.68 | 41.2 | 52.63 |
| 80.2 | 46.27 | 47.1 | 47.80 |
| 77.9 | 41.95 | 54.2 | 43.53 |

: The pressure at the first bubbles, the reading of the scale there, and the vapour pressure of the data at the jar temperature [@lemmon2026]. Simulated readings. {#tbl:phs-lab-boil}

*The curve.* @fig:phs-lab-readings (a) plots the readings with the curve of the data. They follow its shape, but each lies below it, by a ratio from 0.961 to 0.968. The mean ratio is 0.964, so the readings are 3.6 percent low. Near \qty{84}{°C} the vapour pressure grows by 3.90 percent for each kelvin. A gap of 3.6 percent is therefore a gap of \qty{0.9}{K} in temperature. The water in the syringe was cooler than the jar, and the probe itself is good only to \qty{0.5}{K} [@maxim2019ds18b20]. A pressure gauge in a syringe makes a fair thermometer.

*The latent heat.* By @eq:bol-cc, $\ln p$ is a straight line in $1/T$ with the slope $-LM/R$. Panel (b) of @fig:phs-lab-readings draws the six points with $T$ from the jar. A least-squares line fits them with the slope \qty{-5006(36)}{K}, and the points scatter about it by 0.29 percent. Hence
$$ L = \frac{5006 \times 8.314}{0.018015} = \qty{2.31e6}{J/kg} , $$
with an error of \qty{0.02e6}{J/kg}. The NIST data give \qty{2297.89}{kJ/kg} at \qty{84}{°C} [@lemmon2026], 0.5 percent lower. A shift of all six temperatures by \qty{0.9}{K} moves the slope by only 0.5 percent, because the line depends on differences of temperature. The ideal form itself, fitted to the data at the same six temperatures, gives \qty{2.323}{MJ/kg}, 1.1 percent high (@sec:phs-clapeyron). Six readings can hardly see an error that small.

*The pull.* Before the water boils, the scale reading tells how far the air has spread. With $V_\mathrm{d} = \qty{31.5}{mL}$ and \qty{10}{mL} of water, the air fills $V_\mathrm{d}$ at first and $V_\mathrm{d} + V_\mathrm{s} - \qty{10}{mL}$ later. In a room at \qty{100.80}{kPa}, Boyle's law gives the reading at which the pressure reaches $p$:
$$ V_\mathrm{s} = \qty{10}{mL} + V_\mathrm{d} \left(\frac{\qty{100.80}{kPa}}{p} - 1\right) . $$ {#eq:phs-lab-pull}
For \qty{67.94}{kPa} this is \qty{25.2}{mL}, as in @tbl:phs-lab-boil. So the water does not choose where the bubbles start. The air in the bottle does, and the water only sets the pressure.

The equation leaves one thing out. Hot water gives off some vapour into the air above it before it boils, and that vapour adds to the pressure. A real plunger must then go further than the equation says, and further still in a slow pull. If the coolest water does not boil before the end of the scale, use a smaller bottle.

::: figure fig:phs-lab-readings {fig=t1-12-lab-readings width=1}
Simulated readings of @lab:phs-syringe-boil. (a) The pressure at the first bubbles against the temperature of the jar, as dots. The curve is the vapour pressure of the NIST data [@lemmon2026]. (b) The logarithm of the pressure against $1/T$, with the least-squares line. Its slope gives $L = \qty{2.31(2)}{MJ/kg}$.
:::

::: check chk:phs-syringe-lab
1. Why must every bubble of air be pushed out before the tip is joined to the tube?
2. How can you tell a bubble of vapour from a bubble of air in step 6?
3. Use @eq:phs-lab-pull to check the reading of the scale in the second row of @tbl:phs-lab-boil.
4. Why does a shift of all the temperatures by \qty{0.9}{K} hardly change the latent heat from the fit?
:::
