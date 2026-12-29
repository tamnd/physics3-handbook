---
title: "Lab: the temperature of the clear sky"
---

The air sends infrared down to the ground, day and night. CERES finds $\qty{346.4}{W/m^2}$ on average over the globe (@sec:ghg-layer-model). In this lab you measure it in your own garden, with an infrared thermometer pointed at the clear sky. The thermometer sees only the window from 8 to $\qty{14}{µm}$, where the air is most clear. So the sky reads far colder than the air, and the reading tells how much the air sends in the window. Nights of different humidity show how the water vapour closes it.

::: lab lab:ghg-clear-sky (The temperature of the clear sky) {kind=home kit=maker}
*Goal.* Read the clear sky with an infrared thermometer, straight up and at $\qty{30}{°}$ above the horizon. Do it on three nights and three mornings of different humidity. Find the share of the window that the air above lets through, and the infrared that comes down from the whole sky.

*Kit.* An infrared thermometer of the kind used in T1 (@sec:htr-radiation). Most cheap ones take in the band from 8 to $\qty{14}{µm}$ only, not the whole infrared, and stop at $\qty{-30}{°C}$ to $\qty{-50}{°C}$. One common model reads from $\qty{-30}{°C}$ to $\qty{350}{°C}$, to within $\qty{3}{°C}$ below $\qty{-10}{°C}$. It works between $\qty{0}{°C}$ and $\qty{50}{°C}$, and below 90 percent humidity [@fluke2013]. A thermometer and hygrometer for the air, or a phone with a weather app that gives the dew point of a station near you. A phone with phyphox to set the angle, a torch, a watch and a notebook.

::: safety
Never point the thermometer at the Sun or near it, and never look towards it. The Sun can harm the sensor, and it harms the eye at once. Take the readings by day only early or late in the day, when the Sun is low. Point away from it, at least $\qty{45}{°}$ from the Sun. Many thermometers mark their spot with a laser. Switch it off, or cover its opening with tape. Never shine it at a person, an animal or an aircraft. At night, work on open level ground that you know, never on a roof, and take a torch. Do not take readings in rain, or once dew forms on the lens.
:::

*Method.* @fig:ghg-lab-kit shows the set-up.

1. *The place.* Choose open ground, away from walls and trees. The thermometer takes in a cone about $\qty{7}{°}$ wide: a maker that gives a spot of $\qty{125}{mm}$ at $\qty{1}{m}$ means this cone [@fluke2013]. Keep every roof, tree, wire and street light at least $\qty{15}{°}$ outside it.
2. *The thermometer.* Set the emissivity to 1.00 if your thermometer allows it. If it does not, write down its setting, most often 0.95. Leave the thermometer outside for at least 20 minutes, so that its body takes the temperature of the air.
3. *The air.* Read the temperature $T_\text{air}$ of the air and its dew point $T_\mathrm{d}$ about $\qty{1.5}{m}$ above the ground. If you have only the relative humidity, find the dew point from it with @eq:wth-magnus.
4. *Straight up.* Hold the thermometer level, with its lens pointing straight up. Check with the inclination tool of phyphox that it is within $\qty{2}{°}$ of the vertical. Take five readings, a few seconds apart, and write down their mean $T_\text{r}$.
5. *At $\qty{30}{°}$.* Turn to face away from the Moon, the Sun and the lights. Tilt the thermometer to $\qty{30}{°}$ above the horizon, and take five readings again.
6. *The ground and a cloud.* Read the grass at your feet. On a day with clouds, read the base of a cloud far from the Sun.
7. *The days.* Repeat steps 3 to 5 on three clear nights at the same hour and on three clear mornings. Choose humidities as different as you can. A night just after a cold, dry wind is the best of all.

If the display shows a sign that the reading is out of range, the sky is colder than the lowest reading of the thermometer. Write down that limit. It gives an upper limit for the infrared that comes down.

::: figure fig:ghg-lab-kit {fig=b2-03-lab-kit width=0.95}
The set-up of @lab:ghg-clear-sky. The thermometer takes in a cone about $\qty{7}{°}$ wide, drawn straight up and at $\qty{30}{°}$ above the horizon. The shaded wedges keep $\qty{15}{°}$ clear of the tree and the house on each side of the cones. By day the Sun stays low, and the readings point at least $\qty{45}{°}$ away from it.
:::

*Analysis.* The thermometer turns the infrared that reaches its lens into a reading by the rule of T1, kept to its band. Let $M_\text{b}(T)$ be what a black body at $T$ sends out from 8 to $\qty{14}{µm}$ (@tbl:ghg-lab-band). Write $L$ for what the lens takes in, as a flow per square metre, so that a black body at $T$ gives $L = M_\text{b}(T)$. A thermometer set to the emissivity $\varepsilon_\text{set}$ takes part of $L$ as thrown back from the things around it, at its own temperature. It shows the reading $T_\text{r}$ for which
$$ L = \varepsilon_\text{set}\,M_\text{b}(T_\text{r}) + (1 - \varepsilon_\text{set})\,M_\text{b}(T_\text{air}) . $$ {#eq:ghg-sky-signal}
With $\varepsilon_\text{set} = 1$ this is just $L = M_\text{b}(T_\text{r})$. The sky throws nothing back, so $L$ is what the sky sends.

| $T$ (°C) | $-50$ | $-40$ | $-30$ | $-20$ | $-10$ | 0 | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $M_\text{b}$ ($\mathrm{W/m^2}$) | 37.1 | 47.7 | 60.3 | 74.8 | 91.5 | 110.4 | 131.6 | 155.1 | 181.0 | 209.3 |

: What a black body sends out from 8 to $\qty{14}{µm}$, from Planck's law. Between two columns, interpolate in a straight line. {#tbl:ghg-lab-band}

Most of the water vapour lies in the lowest few kilometres, which are nearly as warm as the ground. Take the air that sends in the window to be at $T_\text{air}$. A column of it that took in all of the window would send $M_\text{b}(T_\text{air})$. The reading straight up then gives the share of the window that the column takes in, $\varepsilon_\text{z} = L_\text{z}/M_\text{b}(T_\text{air})$. The share it lets through from space is $t_\text{z} = 1 - \varepsilon_\text{z}$. The upper air is colder, so this $t_\text{z}$ comes out a little too large.

At $\qty{30}{°}$ above the horizon a line of sight passes through twice as much air. If the window falls off as a beam in a gas, by @eq:ghg-beam, it lets through $t_\text{z}^2$ there. The reading at $\qty{30}{°}$ tests this.

The whole sky sends infrared down from every direction. A line at the angle $\theta$ from straight up passes through $1/\mu$ times the air, with $\mu = \cos\theta$, and lets through $t_\text{z}^{1/\mu}$. The ground takes in each direction weighted by $\cos\theta$. Adding up all directions gives the share of the window that the whole sky lets through,
$$ t_\text{F} = 2\int_0^1 t_\text{z}^{1/\mu}\,\mu\,\mathrm{d}\mu , $$ {#eq:ghg-flux-share}
which @tbl:ghg-lab-flux gives. It is smaller than $t_\text{z}$, as most lines of sight are slanted.

| $t_\text{z}$ | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $t_\text{F}$ | 0.099 | 0.167 | 0.246 | 0.335 | 0.436 | 0.550 | 0.678 |

: The share $t_\text{F}$ of the window that the whole sky lets through, by @eq:ghg-flux-share, against the share $t_\text{z}$ straight up. Interpolate in a straight line. {#tbl:ghg-lab-flux}

Outside the window the bands of water vapour and carbon dioxide are black within a short path of air. There the sky sends what a black body at $T_\text{air}$ would send. Inside the window it sends all but the share $t_\text{F}$ of $M_\text{b}(T_\text{air})$. So the infrared that comes down is
$$ F_\text{down} = \sigma T_\text{air}^4 - t_\text{F}\,M_\text{b}(T_\text{air}) . $$ {#eq:ghg-sky-down}
This holds for a clear sky, with the air outside the window black and the air in the window at $T_\text{air}$.

*Sample record.* The records below are simulated, not measured. They come from a model of clear nights and mornings in Hanoi in the autumn. The model thermometer has the factory setting $\varepsilon_\text{set} = 0.95$, and it reads down to $\qty{-50}{°C}$. Use the records to test your analysis before you take your own data.

| Run | $T_\text{air}$ (°C) | $T_\mathrm{d}$ (°C) | Straight up (°C) | At $\qty{30}{°}$ (°C) |
| --- | --- | --- | --- | --- |
| 10 Oct, 21:00 | 26 | 21 | 0.0 | 15.6 |
| 11 Oct, 08:30 | 27 | 21 | 0.6 | 15.9 |
| 15 Nov, 21:00 | 22 | 15 | $-17.0$ | 3.1 |
| 16 Nov, 08:30 | 23 | 15 | $-16.3$ | 3.9 |
| 12 Dec, 21:00 | 17 | 8 | $-35.4$ | $-12.0$ |
| 13 Dec, 08:30 | 18 | 8 | $-33.7$ | $-11.0$ |

: The six simulated runs of @lab:ghg-clear-sky. Each reading is the mean of five. {#tbl:ghg-lab-runs}

Work through the night of 12 December. The vapour pressure is $p_\mathrm{s}(\qty{8}{°C}) = \qty{10.71}{hPa}$ by @eq:wth-magnus, and the relative humidity is $10.71/19.34 = 55$ percent. From @tbl:ghg-lab-band, $M_\text{b}(\qty{-35.4}{°C}) = \qty{53.50}{W/m^2}$ and $M_\text{b}(\qty{17}{°C}) = \qty{148.05}{W/m^2}$. By @eq:ghg-sky-signal,
$$ L_\text{z} = 0.95 \times \qty{53.50}{W/m^2} + 0.05 \times \qty{148.05}{W/m^2} = \qty{58.22}{W/m^2} . $$
So $\varepsilon_\text{z} = 58.22/148.05 = 0.393$ and $t_\text{z} = 0.607$. The air straight up lets through 61 percent of the window. At $\qty{30}{°}$ the reading of $\qty{-12.0}{°C}$ gives $L_{30} = \qty{91.15}{W/m^2}$, so the share let through is $1 - 91.15/148.05 = 0.384$. A beam in a gas would give $0.607^2 = 0.368$, close to it. From @tbl:ghg-lab-flux, $t_\text{F} = 0.444$, and by @eq:ghg-sky-down
$$ F_\text{down} = \const{sigma} \times (\qty{290.15}{K})^4 - 0.444 \times \qty{148.05}{W/m^2} = \qty{401.9}{W/m^2} - \qty{65.7}{W/m^2} = \qty{336}{W/m^2} . $$

The other runs give @tbl:ghg-lab-analysis, and @fig:ghg-lab-sky draws them against the vapour pressure $e$.

| Run | $e$ (hPa) | $M_\text{b}(T_\text{air})$ | $L_\text{z}$ | $t_\text{z}$ | $t_\text{z}^2$ | $1 - \varepsilon_{30}$ | $t_\text{F}$ | $F_\text{down}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10 Oct, 21:00 | 24.82 | 170.64 | 113.41 | 0.335 | 0.112 | 0.144 | 0.195 | 421 |
| 11 Oct, 08:30 | 24.82 | 173.23 | 114.75 | 0.338 | 0.114 | 0.152 | 0.197 | 426 |
| 15 Nov, 21:00 | 17.02 | 160.28 | 83.83 | 0.477 | 0.228 | 0.257 | 0.315 | 380 |
| 16 Nov, 08:30 | 17.02 | 162.87 | 85.07 | 0.478 | 0.228 | 0.258 | 0.315 | 385 |
| 12 Dec, 21:00 | 10.71 | 148.05 | 58.22 | 0.607 | 0.368 | 0.384 | 0.444 | 336 |
| 13 Dec, 08:30 | 10.71 | 150.40 | 60.38 | 0.599 | 0.359 | 0.383 | 0.435 | 342 |

: The analysis of the six simulated runs of @lab:ghg-clear-sky. $M_\text{b}$, $L_\text{z}$ and $F_\text{down}$ are in $\mathrm{W/m^2}$. {#tbl:ghg-lab-analysis}

::: figure fig:ghg-lab-sky {fig=b2-03-lab-sky width=1}
The six simulated runs of @lab:ghg-clear-sky against the vapour pressure of the air. Left: the readings straight up and at $\qty{30}{°}$, with the nights as filled dots and the mornings as open dots. Right: the share $\varepsilon_\text{z}$ of the window that the air straight up takes in, with the straight line through the three nights. The readings are simulated, not measured.
:::

*Model.* The more water vapour, the warmer the sky reads. Straight up, the share taken in rises from 0.39 at $\qty{10.71}{hPa}$ to 0.66 at $\qty{24.82}{hPa}$. The line through the three nights rises by 0.019 for each hectopascal, and meets $e = 0$ near 0.19. That part of the window is dark even without water vapour. It comes from the band of ozone and the edges of the bands of carbon dioxide (@sec:ghg-absorbing-gases). A morning reads a little warmer than the night before it, since its air is warmer, but its share $t_\text{z}$ is almost the same.

The infrared that comes down is 84 to 93 percent of $\sigma T_\text{air}^4$. The model of one layer in Section 2 sent down only $\qty{148.8}{W/m^2}$. The lowest air, nearly as warm as the ground, sends most of the infrared that comes down, as Section 2 found. The window is the one gap, and the water vapour closes it on humid nights.

In the simulated record the grass reads $\qty{14}{°C}$ on the night of 12 December, $\qty{3}{K}$ below the air, and $\qty{24}{°C}$ on 10 October. It sends out more infrared than the clear sky sends back, and the loss is largest when the air is dry. That is why dew forms first on the grass. Grass has an emissivity close to the setting of 0.95, so its readings stand as they are. A simulated cloud on 16 November at 10:00, with the air at $\qty{25}{°C}$ and a dew point of $\qty{15}{°C}$, read $\qty{12.4}{°C}$. A thick cloud is black in the window, but the setting still matters. By @eq:ghg-sky-signal the sensor took in $L = 0.95\,M_\text{b}(\qty{12.4}{°C}) + 0.05\,M_\text{b}(\qty{25}{°C}) = 0.95 \times \qty{137.24}{W/m^2} + 0.05 \times \qty{168.05}{W/m^2} = \qty{138.78}{W/m^2}$, from @tbl:ghg-lab-band. A black body gives that at $\qty{13.1}{°C}$. Air that rises dry cools by $\qty{9.76}{K/km}$, so the base is $(25 - 13.1)/9.76 = \qty{1.22}{km}$ up. The dew point gives $\qty{125}{m/K} \times \qty{10}{K} = \qty{1250}{m}$ (B1, @eq:wth-cloud-base).

The thermometer limits the result. Below $\qty{-10}{°C}$ a reading may be off by $\qty{3}{K}$ [@fluke2013]. A reading of the night of 12 December too warm by $\qty{3}{K}$ gives $F_\text{down} = \qty{340}{W/m^2}$, about $\qty{4}{W/m^2}$ more. The accuracy is given for an instrument between $\qty{21}{°C}$ and $\qty{25}{°C}$, so a cold night adds more doubt. The model of @eq:ghg-sky-down takes the air outside the window as black. In dry air, part of the infrared just outside the window is not black either, and the model then gives too much.

*Questions.* Find $F_\text{down}$ from your own nights, and compare it with the sample record. Plot $\varepsilon_\text{z}$ against $e$ and find the slope of your line. Test whether the reading at $\qty{30}{°}$ agrees with $t_\text{z}^2$. Find by how much $F_\text{down}$ changes if your reading straight up is $\qty{3}{K}$ colder.
:::

The lab gives two numbers that the exercises use. On the dry night of 12 December the clear sky lets through 61 percent of the window straight up, and $\qty{336}{W/m^2}$ of infrared comes down.
