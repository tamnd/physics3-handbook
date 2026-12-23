---
title: "Lab: a toy Stirling engine"
---

How does the speed of an engine depend on the difference of temperature that drives it? A toy Stirling engine on a mug of hot water gives the answer at home. As the water cools, the difference falls, and the engine slows down until it stops. Two probes log the temperatures, and a phone counts the turns (@fig:eng-lab-setup).

::: figure fig:eng-lab-setup {fig=t1-06-lab-setup width=1}
The kit of @lab:eng-stirling, not to scale. A toy Stirling engine stands on a mug of hot water. Probe 1 reaches past the rim into the water, and probe 2 is taped to the top plate. Both lead to the Arduino. A strip of tape on the rim of the flywheel marks each turn for the phone.
:::

::: lab lab:eng-stirling (A toy Stirling engine) {kind=home kit=maker}
*Goal.* Run a toy Stirling engine on a mug of hot water, and log the temperature of the water, the temperature of the top plate and the speed of the engine as the water cools. Plot the speed against the difference of temperature, and find the difference at which the engine stops. Then run it on ice.

*Kit.* You need a toy Stirling engine of the kind that runs on a cup, with a plate of about \qty{10}{cm} across, and a mug that the engine fits. Add a kettle, two DS18B20 probes on the Arduino of @lab:tem-jar-zero, tape and a phone that films. For part 2 you need a bowl of ice cubes, about as wide as the engine.

*Steps, part 1.*

1. Put both probes in one glass of water at room temperature, and log them for a minute. Write down the difference between their readings, so that you can take it off later.
2. Stick a strip of white tape on the rim of the flywheel. Tape probe 2 flat to the top plate, clear of the moving parts.
3. Fill the mug to about \qty{1}{cm} below its rim with water from the kettle at about \qty{80}{°C}. Hang probe 1 in the water past the rim, and set the engine on the mug.
4. Start the log, one reading of each probe every \qty{10}{s}. After a minute, give the flywheel a push. If it stops, push it the other way.
5. Every ten minutes, film the flywheel for \qty{20}{s}. Play the film back slowly and count the turns of the tape. Write down the count and the time.
6. Go on until the engine stops, which takes more than an hour.

*Steps, part 2.*

7. Fill the bowl with ice and a little cold water, put probe 1 in it and set the engine on it. Wait five minutes for the bottom plate to cool.
8. Push the flywheel the way it turned on the hot water. Then push it the other way. Write down which way it keeps turning, and count its turns in \qty{20}{s}.

::: safety
Water from the kettle scalds. Stand the mug on a flat, steady table, away from the edge, and carry the engine by its base, not by the flywheel. The bottom plate gets hot on the mug. Keep fingers and hair away from the crank and the flywheel while they turn. Never heat the engine on a flame or a stove, since the glue and the plastic parts cannot stand it.
:::
:::

## The analysis of part 1

*The model.* @eq:eng-stirling-work says that the ideal work in one turn grows in proportion to the difference of temperature $\Delta T$. Friction takes part of that work. Dry friction in the crank takes about the same work in each turn, and the drag of the air takes more at a higher speed. Let the ideal work be $a_1\,\Delta T$, the dry friction $a_2$, and the drag $a_3 f$, where $f$ is the number of turns each second. The engine settles at the speed where the work just pays for the friction, $a_1\,\Delta T = a_2 + a_3 f$. So
$$ f = \frac{a_1}{a_3}\,(\Delta T - \Delta T_0) , \qquad \Delta T_0 = \frac{a_2}{a_1} . $$ {#eq:eng-lab-line}
The speed should grow in a straight line with $\Delta T$, and the engine should stop at $\Delta T_0$, where the ideal work in one turn equals the dry friction.

*Simulated readings.* The readings below are simulated readings, not a measurement. They come from water that cools from \qty{80}{°C} towards a room at \qty{21}{°C} with a time constant of \qty{45}{min}. The top plate warms by $0.15$ of the excess of the water. The engine follows @eq:eng-lab-line with a slope of $0.055$ turns a second for each kelvin and a stop at \qty{8}{K}, with some noise. Each temperature is rounded to the step of the probe, \qty{0.0625}{K}.

| $t$ (min) | water (°C) | top plate (°C) | $\Delta T$ (K) | turns in \qty{20}{s} | $f$ (turns/s) |
| --- | --- | --- | --- | --- | --- |
| 0 | 80.0000 | 29.7500 | 50.2500 | 46 | 2.30 |
| 10 | 68.2500 | 28.1875 | 40.0625 | 35 | 1.75 |
| 20 | 58.7500 | 26.6875 | 32.0625 | 26 | 1.30 |
| 30 | 51.3750 | 25.5000 | 25.8750 | 21 | 1.05 |
| 40 | 45.2500 | 24.5625 | 20.6875 | 13 | 0.65 |
| 50 | 40.3750 | 23.9375 | 16.4375 | 10 | 0.50 |
| 60 | 36.5625 | 23.3125 | 13.2500 | 6 | 0.30 |
| 70 | 33.3750 | 22.8750 | 10.5000 | 2 | 0.10 |
| 80 | 31.0625 | 22.5625 | 8.5000 | 1 | 0.05 |

*The fit.* @fig:eng-lab-readings a shows the two temperatures against the time, and @fig:eng-lab-readings b the speed against $\Delta T$. A least-squares line through the nine points has the slope $0.0544(10)$ turns a second for each kelvin and the intercept $-0.43(3)$ turns a second. The residuals stay within $0.07$ turns a second, a turn and a half in the \qty{20}{s} of a film. The line crosses $f = 0$ at
$$ \Delta T_0 = \frac{0.43}{0.0544} = \qty{7.8(4)}{K} . $$
Below about \qty{8}{K} the engine cannot pay for its friction, and soon after the last reading it stops.

::: figure fig:eng-lab-readings {fig=t1-06-lab-readings width=1}
Simulated readings of @lab:eng-stirling. (a) The temperature of the water and of the top plate against the time. The engine stops after about \qty{80}{min}. (b) The speed against the difference of temperature, with error bars of one turn in \qty{20}{s}. The line is the least-squares fit, which crosses zero at $\Delta T_0 = \qty{7.8}{K}$.
:::

*What the line tells you.* The work in one turn is in proportion to $\Delta T$, as @eq:eng-stirling-work says, and this is why a straight line fits. At the start, with $\Delta T = \qty{50}{K}$, @ex:eng-toy gives an ideal work of about \qty{32}{mJ} in each turn. The line says that about $7.8/50$, or a sixth of it, goes to the dry friction. The rest goes to the drag, which grows with the speed. None of it leaves the engine, since the toy drives nothing. All the work of the cycle ends as heat in the air of the room.

*The errors.* A count of whole turns in \qty{20}{s} reads $f$ to $0.05$ turns a second, which sets the error bars. The probes read in steps of \qty{0.0625}{K}, but each may be off by up to \qty{0.5}{K} [@maxim2019ds18b20]. Here the two offsets do not cancel, since $\Delta T$ is a difference of two probes. Step 1 measures the difference of the offsets, and you take it off each $\Delta T$. The water probe also reads the water and not the bottom plate, which is a few kelvins cooler. So $\Delta T_0$ overstates the difference across the engine itself.

## The analysis of part 2

The simulated readings on the ice are \qty{0.5}{°C} for the water and \qty{17.9375}{°C} for the top plate, so the top plate is now the hotter one, by \qty{17.4}{K}. Pushed the way it turned on the hot water, the engine stops within a few turns. Pushed the other way, it keeps turning, with 10 turns in \qty{20}{s}. That is $0.50$ turns a second, close to the $0.52$ that the line of part 1 gives for \qty{17.4}{K}.

So the answer to the question of @fig:eng-predict is that the engine turns the other way. The ice is now the cold reservoir, and the air of the room, through the top plate, is the hot one. The engine only needs a difference of temperature, and it does not care which plate is warmer. To give work, its gas must still go round its cycle clockwise on the $p$-$V$ diagram. With the hot plate on top, that needs the displacer to move a quarter turn behind the power piston, not ahead of it, and so the flywheel turns the other way.

::: check chk:eng-stirling-lab
1. Use the fit of part 1 to find the speed of the engine at $\Delta T = \qty{30}{K}$.
2. A count of turns in \qty{20}{s} can be off by one turn. What error does that give in $f$? How could you halve it?
3. Why must you compare the two probes in one glass of water before the run?
4. On the ice, which body is the hot reservoir of the engine, and which is the cold one?
:::
