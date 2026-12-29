---
title: Heat through walls, windows and roofs
---

An air conditioner moves out the heat that comes in. Much of that heat comes through the shell of the building: the walls, the windows and the roof. The cheapest kilowatt hour of cooling is the one that a better shell never lets in. This section adds up the thermal resistances of T1 for real walls, and then lets the sun shine on them.

## The U-value

T1 found that heat crosses layers in series like a current through resistors in series, and that the resistances add (T1, @eq:htr-series). Builders work with the resistance of one square metre, in $\unit{m^2 K/W}$. A layer of thickness $d$ and conductivity $k$ has the resistance $d/k$. Each face of the wall adds a resistance of its own, for the thin film of air that clings to it and carries heat by convection and radiation.

::: definition def:bld-u-value (U-value)
The **U-value** of a wall, window or roof is the steady heat flow through one square metre of it for each kelvin between the air on its two sides. It is the inverse of the total resistance of one square metre, from the air on one side to the air on the other.
:::

For a wall of layers,
$$ U = \frac{1}{R_\mathrm{si} + \sum_i d_i/k_i + R_\mathrm{se}} , $$ {#eq:bld-u}
where $R_\mathrm{si}$ and $R_\mathrm{se}$ are the resistances of the inner and outer faces. The flow through an area $A$ is then $\dot Q = U A\,(T_\mathrm{o} - T_\mathrm{i})$. ISO 6946 gives $R_\mathrm{si} = \qty{0.13}{m^2 K/W}$ for a wall, with the heat flowing sideways, and $R_\mathrm{se} = \qty{0.04}{m^2 K/W}$ [@iso1996, tbl. 1]. The outer face has the smaller resistance since the wind sweeps its film away. For heat that flows down through a roof into a room, $R_\mathrm{si}$ rises to $\qty{0.17}{m^2 K/W}$, since warm air above a cool ceiling stays still. The Vietnamese code for energy in buildings, QCVN 09:2017/BXD, uses the same values and lists the conductivities of the common materials [@bxd2017, pp. 21-23].

::: example ex:bld-brick-wall (A brick wall in the hot season)
A room at $\qty{27}{°C}$ has $\qty{10}{m^2}$ of outer wall of solid clay brick, $\qty{220}{mm}$ thick, with $\qty{15}{mm}$ of cement plaster on each side. The street is at $\qty{35}{°C}$. Find the U-value and the heat that comes in. Then add $\qty{50}{mm}$ of expanded polystyrene foam to the outside and find them again. The conductivities are $\qty{0.81}{W/(m.K)}$ for the brick, $\qty{0.93}{W/(m.K)}$ for the plaster and $\qty{0.04}{W/(m.K)}$ for the foam [@bxd2017, pp. 22, 26].

*Estimate.* The brick by itself gives about $0.22/0.8 \approx \qty{0.3}{m^2 K/W}$, and the faces add about 0.2. So $U \approx 2$, and $2 \times 10 \times 8 \approx \qty{160}{W}$. The foam by itself gives $0.05/0.04 = \qty{1.25}{m^2 K/W}$, far more than the brick.

*Solution.* By @eq:bld-u,
$$ R = 0.13 + \frac{0.015}{0.93} + \frac{0.220}{0.81} + \frac{0.015}{0.93} + 0.04 = \qty{0.474}{m^2 K/W} , $$
so $U = \qty{2.11}{W/(m^2 K)}$ and $\dot Q = 2.11 \times 10 \times 8 = \qty{169}{W}$. The foam adds $\qty{1.25}{m^2 K/W}$, so $R = \qty{1.724}{m^2 K/W}$, $U = \qty{0.58}{W/(m^2 K)}$ and $\dot Q = \qty{46}{W}$.

*Check.* The foam is a quarter of the thickness of the brick but has more than four times its resistance. QCVN 09 asks the walls of large buildings with air conditioning for a total resistance of at least $\qty{0.56}{m^2 K/W}$, that is $U \le \qty{1.79}{W/(m^2 K)}$ [@bxd2017, p. 10]. By this sum the plain brick wall falls short, and the wall with foam passes easily. The table of common walls in the code gives 0.62 for the plain wall, and the notes look at the gap.
:::

::: figure fig:bld-wall {fig=b2-05-wall width=0.85 interactive=bld-wall}
The temperature through the wall of @ex:bld-brick-wall, from the street at $\qty{35}{°C}$ to the room at $\qty{27}{°C}$. Without foam, the steps at the two faces are small and the brick takes most of the fall; the inner face is at $\qty{29.2}{°C}$. With $\qty{50}{mm}$ of foam outside, the foam takes most of the fall, the flow drops from 16.9 to $\qty{4.6}{W/m^2}$, and the inner face is at $\qty{27.6}{°C}$. In the moving figure you set the thickness of the brick and of the foam and the outdoor temperature.
:::

@fig:bld-wall shows where the temperature falls. In a steady state the same flow crosses every layer, so each layer takes a share of the fall in proportion to its resistance. The inner face of the bare wall is $\qty{2.2}{K}$ warmer than the room. People feel that warmth as radiation, even when the thermometer reads $\qty{27}{°C}$.

## Windows

Glass is a poor insulator, and a single pane is so thin that its faces do most of the work. A pane of $\qty{6}{mm}$ has $R = 0.13 + 0.006/0.78 + 0.04 = \qty{0.178}{m^2 K/W}$ and $U = \qty{5.6}{W/(m^2 K)}$. Two panes of $\qty{4}{mm}$ with $\qty{15}{mm}$ of still air between them add the $\qty{0.17}{m^2 K/W}$ of the air layer [@iso1996, tbl. 2], and $U = \qty{2.9}{W/(m^2 K)}$. A window of $\qty{2}{m^2}$ at a difference of $\qty{8}{K}$ passes $\qty{90}{W}$ with one pane and $\qty{46}{W}$ with two.

In a hot climate that flow is not the main load. Sunlight passes through the glass and is absorbed inside. The fraction of the sun on a window that ends up as heat in the room is its solar heat gain coefficient, SHGC. QCVN 09 converts the older shading coefficient SC by $\mathrm{SHGC} = 0.86\,\mathrm{SC}$, so clear glass, the reference with $\mathrm{SC} = 1$, has an SHGC of 0.86 [@bxd2017, p. 8]. A west window of $\qty{2}{m^2}$ in the afternoon, with $\qty{400}{W/m^2}$ of sun on it as a round value, then lets in $2 \times 400 \times 0.86 = \qty{690}{W}$, eight times the flow through one pane. A second pane barely helps with that. Tinted or coated glass, blinds outside the glass and deep eaves do. For a wall that faces east or west with glass on 40 percent of its area, the code asks for an SHGC of at most 0.46 [@bxd2017, tbl. 2.1].

## The sun on a wall or roof

The sun also heats the walls and the roof. Their outer face absorbs a fraction $a$ of the sunlight that falls on it, its absorptance. The absorbed heat warms the face above the air, and some of it flows on into the room.

::: derivation der:bld-sol-air (The sol-air temperature)
Let sunlight of intensity $I$ fall on the outer face of a roof, at the temperature $T_\mathrm{f}$, in air at $T_\mathrm{o}$. The face absorbs $aI$ for each square metre. It loses heat to the air at $h_\mathrm{o}(T_\mathrm{f} - T_\mathrm{o})$, where $h_\mathrm{o} = 1/R_\mathrm{se}$ counts convection and radiation together, as if the surroundings were at the temperature of the air. A roof faces the sky, which is colder than the air, and loses an extra $\varepsilon \Delta R$ to it by radiation. What is left flows inward:
$$ q = aI - \varepsilon \Delta R - h_\mathrm{o}(T_\mathrm{f} - T_\mathrm{o}) . $$
Write this as $q = h_\mathrm{o}(T_\mathrm{sa} - T_\mathrm{f})$, the flow that air at a temperature $T_\mathrm{sa}$ would drive into the face with no sun at all. Then
$$ T_\mathrm{sa} = T_\mathrm{o} + \frac{aI - \varepsilon \Delta R}{h_\mathrm{o}} . $$ {#eq:bld-sol-air}
The outer face now sees air at $T_\mathrm{sa}$ through the resistance $R_\mathrm{se}$, so the U-value of @eq:bld-u applies unchanged, and the flow into the room is $q = U(T_\mathrm{sa} - T_\mathrm{i})$.
:::

The sol-air temperature folds the sun into the outdoor temperature, so all of the sums for walls still work. With $h_\mathrm{o} = \qty{25}{W/(m^2 K)}$, each $\qty{100}{W/m^2}$ of absorbed sun adds $\qty{4}{K}$.

::: figure fig:bld-sol-air {fig=b2-05-sol-air width=0.85}
The sol-air temperature of a flat roof against its absorptance, for air at $\qty{35}{°C}$, sunlight of $\qty{900}{W/m^2}$, $\varepsilon \Delta R = \qty{60}{W/m^2}$ and $h_\mathrm{o} = \qty{25}{W/(m^2 K)}$, all round model values. The dots mark surfaces from the tables of QCVN 09 [@bxd2017, pp. 24-25]: light metal sheet and white glazed tile, 0.26; white paint, 0.40; smooth concrete, up to 0.65; dark paint, 0.73; black metal sheet, 0.86.
:::

::: example ex:bld-roof (A flat roof at noon)
The top room of a house is kept at $\qty{26}{°C}$ under a flat roof of $\qty{30}{m^2}$: $\qty{100}{mm}$ of reinforced concrete with $\qty{15}{mm}$ of plaster below. At noon the air is at $\qty{35}{°C}$ and the sun gives $\qty{900}{W/m^2}$. Take $\varepsilon \Delta R = \qty{60}{W/m^2}$. Find the heat that comes in when the concrete is bare, with $a = 0.65$, and when it is covered with white glazed tile, with $a = 0.26$. The concrete has $k = \qty{1.55}{W/(m.K)}$ [@bxd2017, p. 21].

*Estimate.* The bare roof absorbs about $\qty{600}{W/m^2}$, which lifts the sol-air temperature by about $\qty{20}{K}$. A roof with $U \approx 3$ and $\qty{30}{K}$ across it lets in about $\qty{90}{W/m^2}$.

*Solution.* With the heat flowing down, $R = 0.17 + 0.100/1.55 + 0.015/0.93 + 0.04 = \qty{0.291}{m^2 K/W}$ and $U = \qty{3.44}{W/(m^2 K)}$. By @eq:bld-sol-air, the bare roof has
$$ T_\mathrm{sa} = 35 + \frac{0.65 \times 900 - 60}{25} = \qty{56.0}{°C} , $$
so $q = 3.44 \times (56.0 - 26) = \qty{103}{W/m^2}$, and $\qty{3.1}{kW}$ for the whole roof. The white tile gives $T_\mathrm{sa} = \qty{42.0}{°C}$, $q = \qty{55}{W/m^2}$ and $\qty{1.6}{kW}$.

*Check.* The bare roof by itself needs nearly all of the $\qty{3.52}{kW}$ of the machine of @tbl:bld-daikin. With $\qty{50}{mm}$ of foam, $R$ becomes $\qty{1.541}{m^2 K/W}$, and the bare roof lets in $\qty{0.58}{kW}$, the white one $\qty{0.31}{kW}$. QCVN 09 asks for $R \ge \qty{1.00}{m^2 K/W}$ for a flat roof, or 0.80 for a roof that reflects 0.70 to 0.75 of the sun [@bxd2017, p. 10].
:::

The answers of @ex:bld-roof hold only at noon, and only if the roof has had time to settle. A concrete roof of $\qty{100}{mm}$ stores much heat and takes hours to warm through, so the heat reaches the room late in the afternoon and into the evening, smaller and later than the steady sums say. Over a whole day the mean flow follows the mean sol-air temperature. The sun averages far less than $\qty{900}{W/m^2}$ over twenty-four hours, but the shares stay the same. A pale roof and a layer of foam cut the load of the top room by large factors, at a price far below that of a larger air conditioner.

| Element | Layers | $R$ ($\unit{m^2 K/W}$) | $U$ ($\unit{W/(m^2 K)}$) |
| --- | --- | --- | --- |
| Wall | solid brick 105 | 0.33 | 3.01 |
| Wall | solid brick 220 | 0.47 | 2.11 |
| Wall | hollow brick 220 | 0.63 | 1.60 |
| Wall | aerated concrete block 200 | 1.51 | 0.66 |
| Wall | solid brick 220 + foam 50 | 1.72 | 0.58 |
| Window | one pane, 6 | 0.18 | 5.63 |
| Window | two panes, 4 + air 15 + 4 | 0.35 | 2.86 |
| Roof | concrete 100 | 0.29 | 3.44 |
| Roof | concrete 100 + foam 50 | 1.54 | 0.65 |

: The total resistances and U-values of some walls, windows and roofs, by @eq:bld-u. The thicknesses are in millimetres, and walls and roofs have $\qty{15}{mm}$ of plaster on each plastered side. The conductivities are those of QCVN 09: solid brick 0.81, hollow brick 0.52, aerated concrete 0.153, glass 0.78, concrete 1.55 and foam $\qty{0.04}{W/(m.K)}$ [@bxd2017, pp. 21-22, 26]. The code asks walls for $U \le 1.79$ and flat roofs for $U \le \qty{1.00}{W/(m^2 K)}$. {#tbl:bld-u-values}

::: figure fig:bld-u-values {fig=b2-05-u-values width=0.85}
The U-values of @tbl:bld-u-values as bars. The dashed lines are the limits of QCVN 09 for the walls and the flat roofs of large buildings with air conditioning, $U \le 1.79$ and $U \le \qty{1.00}{W/(m^2 K)}$ [@bxd2017, p. 10]. The code sets limits on the SHGC of windows instead of their U-value.
:::

@tbl:bld-u-values and @fig:bld-u-values collect such sums. A wall of aerated concrete blocks has three times the resistance of solid brick of the same thickness, since its pores are full of still air. The worst elements of every shell are the bare concrete roof and the single pane, and they are also the ones that the sun strikes hardest.

::: check chk:bld-walls
1. Find the U-value of a layer of $\qty{100}{mm}$ of foam with $k = \qty{0.04}{W/(m.K)}$, with the faces of a wall.
2. A wall has $U = \qty{2}{W/(m^2 K)}$. How much heat crosses $\qty{15}{m^2}$ of it with $\qty{10}{K}$ across it?
3. Find the sol-air temperature of a roof with $a = 0.86$ in air at $\qty{35}{°C}$, with the values of @fig:bld-sol-air.
4. Why does a second pane of glass help little against the sun?
:::
