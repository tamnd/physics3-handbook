---
title: Conduction
---

On a cold night, lay one hand on the inside of a window pane and the other on the wall beside it. Both separate the same warm room from the same winter air, but the glass is much the colder of the two. Something about the pane lets heat through faster. Is it the material, or only that a pane is thin? We need a law that gives the flow of heat through a layer.

## The flow of heat through a slab

Heat goes through a solid wall although nothing in the wall travels. The molecules on the warm side shake harder than those on the cold side. Each one jostles its neighbours and passes on some energy, and so the energy moves down the line from warm to cold. In a metal the free electrons do most of this work. They run between the atoms and carry energy much further at each step.

::: definition def:htr-conduction (Thermal conduction)
**Thermal conduction** is the flow of heat through a body from its hotter to its colder parts. Molecules and electrons pass it on, and the material itself does not flow.
:::

Take a flat slab of area $A$ and thickness $d$, with one face held at $T_1$ and the other at the lower temperature $T_2$ (@fig:htr-slab). After a while the temperatures inside stop changing. In this *steady state* no layer of the slab stores heat, so each second as much heat leaves the cold face as enters the warm one. Call this the heat flow rate $\Phi$. It is the heat $Q$ that crosses per unit of time, and its unit is the watt.

::: figure fig:htr-slab {fig=t1-05-slab width=1}
Conduction through a slab in the steady state. (a) The heat flow rate $\Phi$ enters the warm face and leaves the cold one, through the area $A$. (b) The temperature falls along a straight line from $T_1$ to $T_2$ over the thickness $d$.
:::

What should $\Phi$ depend on? Two equal slabs side by side pass twice as much heat as one, so $\Phi$ grows in proportion to $A$. A larger difference $T_1 - T_2$ should drive more heat, and a thicker slab should hold more back. Only an experiment can say whether the flow is proportional to the difference and to $1/d$. Builders of cold stores needed the answer, and a simple machine gives it.

::: experiment xp:htr-hot-plate (The guarded hot plate)
A flat electric heater lies between two equal slabs of a material, and a cold plate closes the stack on each side. In the steady state the electric power of the heater is the heat flow through the two slabs. A ring round the heater is kept at the same temperature, so that no heat leaves sideways. The American bureau of standards built its first plate of this kind about 1912 [@zarr2001]. Its boards of glass fibre were measured in this way over 36 years. Take the readings near \qty{297}{K} on boards of nearly the same density. For each board, multiply the flow through one square metre by the thickness and divide by the difference of temperature. Boards about \qty{13}{mm} thick give \qty{0.032}{W/(m.K)}, and boards of about \qty{25}{mm} give 0.032 to \qty{0.033}{W/(m.K)}. One series used differences from \qty{12.5}{K} to \qty{124}{K}, and its results follow one smooth curve of the mean temperature [@zarr2014].
:::

So twice the thickness halves the flow, and twice the difference doubles it. Joseph Fourier built his theory of heat on this rule in 1822 [@fourier1822].

::: law law:htr-fourier (Fourier's law) {evidence=xp:htr-hot-plate}
**Fourier's law** for a flat slab in the steady state: the heat flow rate through the area $A$ of a slab of thickness $d$, with its faces at $T_1$ and $T_2$, is
$$ \Phi = kA\,\frac{T_1 - T_2}{d} . $$ {#eq:htr-fourier}
Here $k$ is a constant of the material.
:::

::: definition def:htr-conductivity (Thermal conductivity)
The **thermal conductivity** $k$ of a material is the heat flow rate through one square metre of a slab one metre thick, for each kelvin between its faces. Its unit is \unit{W/(m.K)}.
:::

The law needs a slab that is wide compared with its thickness, so that the heat goes straight across. It also needs a $k$ that is the same all through the slab. In fact $k$ changes a little with the temperature, and we take its value halfway between the two faces. Divide the law by the area, and it gives the *heat flux density* $q = \Phi/A$, the flow through each square metre. F3 writes the law for a flow in any direction, as @eq:grd-fourier, with $\lambda$ for the conductivity.

## Good and bad conductors

From copper down to air, $k$ falls by a factor of 15000 (@fig:htr-conductivity). The metals lead, thanks to their free electrons. Diamond has no free electrons and yet beats them all, because its stiff bonds pass on the shaking of the atoms so well. Stone, brick, glass and water lie near \qty{1}{W/(m.K)}. Wood is lower, and the gases come last. Their molecules are far apart, and only a few carry the energy.

::: figure fig:htr-conductivity {fig=t1-05-conductivity width=0.85}
The thermal conductivity of some materials near room temperature, on a logarithmic axis [@bergman2011]. The materials at the bottom hold small pockets of still air, and none of them does better than the air itself.
:::

Look at the bottom of the figure. Cork, glass wool and polystyrene foam are made of solids that have little in common, but they conduct almost equally badly. Most of their volume is air. The solid is there to divide the air into pockets so small that it cannot stir, and still air is a poor conductor. A woollen jumper and the feathers of a bird do the same. When a jumper gets wet, water fills the pockets, and water conducts 23 times better than air. That is why wet clothes stop keeping you warm.

## The riddle of the window

Now try the law on a window. A pane is \qty{4.0}{mm} thick, and glass has $k = \qty{1.4}{W/(m.K)}$. Let the room be at \qty{20}{°C} and the night at \qty{0}{°C}, and give the two faces of the glass these temperatures. Then each square metre would pass
$$ q = \frac{\qty{1.4}{W/(m.K)} \times \qty{20}{K}}{\qty{0.0040}{m}} = \qty{7000}{W/m^2} . $$
A window of \qty{2}{m^2} would lose \qty{14}{kW}, the power of seven kettles. No house needs so much. Your hand has already found the mistake: the inner face of the pane is cold, far below \qty{20}{°C}. The two faces of the glass are nearly at the same temperature, so the glass is not what holds the heat back.

What does? On each side a thin layer of air clings to the pane and hardly moves. Heat has to cross it to reach the glass and to leave it. Most of the \qty{20}{K} is spent there. We need a way to add up layers, one behind another.

## Layers in series

Electric circuits have solved this problem. A current is driven by a voltage, and the ratio of the two is the resistance. A heat flow is driven by a difference of temperature, so we copy the idea.

::: definition def:htr-resistance (Thermal resistance)
The **thermal resistance** $R$ of a layer is the difference of temperature across it divided by the heat flow rate through it,
$$ R = \frac{T_1 - T_2}{\Phi} . $$ {#eq:htr-resistance}
Its unit is \unit{K/W}. By @eq:htr-fourier, a slab has $R = d/(kA)$.
:::

A thick layer of a poor conductor has a large resistance, and a large area makes it small. Builders quote the resistance for one square metre, $RA = d/k$ in \unit{m^2 K/W}, and divide by the area later. The international standard for walls and windows gives values for the air too [@iso1996]. The layer at a face of a wall counts as \qty{0.13}{m^2 K/W} indoors, where the air is still. Outdoors, where the wind thins it, it counts as \qty{0.04}{m^2 K/W}. Heat crosses these layers through the air and by radiation at once, and the values include both.

::: derivation der:htr-series (Resistances in series add)
Put several layers one behind another, with resistances $R_1, R_2, R_3, \dots$ In the steady state no layer stores heat, so the same $\Phi$ crosses each one. By @eq:htr-resistance the differences across the layers are $\Phi R_1$, $\Phi R_2$, $\Phi R_3$ and so on. Together they make up the whole difference from the warm side to the cold side:
$$ T_1 - T_2 = \Phi R_1 + \Phi R_2 + \Phi R_3 + \dots = \Phi\,(R_1 + R_2 + R_3 + \dots) . $$
So the layers act as one layer of the resistance
$$ R = R_1 + R_2 + R_3 + \dots $$ {#eq:htr-series}
Each layer takes a share of the difference in proportion to its own resistance.
:::

::: lean der:htr-series
Lean checks this derivation for any number of layers. The difference across each layer is $\Phi R_i$, by assumption. Then the whole difference is $\Phi$ times the sum of the resistances. When this sum is not zero, each layer takes the share $R_i/(R_1 + R_2 + \dots)$ of the whole difference.
:::

::: example ex:htr-window (A window with one pane and with two)
A window of \qty{2.0}{m^2} parts a room at \qty{20}{°C} from a night at \qty{0}{°C}. Find the heat flow rate and the temperature of the inner face of the glass, (a) with one pane of \qty{4.0}{mm} and (b) with two such panes and \qty{15}{mm} of air between them. The standard gives this air gap \qty{0.17}{m^2 K/W}.

*Solve.* (a) Divide the values for one square metre by \qty{2.0}{m^2}. The air indoors has \qty{0.0650}{K/W} and the air outdoors \qty{0.0200}{K/W}. The glass has only
$$ R = \frac{\qty{0.0040}{m}}{\qty{1.4}{W/(m.K)} \times \qty{2.0}{m^2}} = \qty{0.00143}{K/W} . $$
In series they make \qty{0.0864}{K/W}, so
$$ \Phi = \frac{\qty{20}{K}}{\qty{0.0864}{K/W}} = \qty{231}{W} . $$
The indoor air takes $\qty{231}{W} \times \qty{0.0650}{K/W} = \qty{15.0}{K}$ of the difference, so the inner face of the glass is at \qty{5.0}{°C}.

(b) The second pane adds \qty{0.00143}{K/W} and the gap $0.17/2.0 = \qty{0.0850}{K/W}$. The total is now \qty{0.1729}{K/W}, so $\Phi = \qty{116}{W}$. The indoor air takes \qty{7.5}{K}, and the inner face is at \qty{12.5}{°C}.

*Check.* The glass itself takes only \qty{0.33}{K} of the \qty{20}{K} in (a). The two panes of (b) save half of the heat, and nearly all of the gain is due to the air between them.
:::

@fig:htr-window shows the temperature along a line through both windows. It is nearly level in the glass and steep in the air. The warmer inner face of the double window has another merit. Damp air meets no cold glass, so no water runs down the pane in the morning.

::: figure fig:htr-window {fig=t1-05-window width=1}
The temperature from the room to the night, (a) through a single pane and (b) through a double pane. The layers of air at the faces are drawn with the thickness that still air of their resistance would have if it only conducted.
:::

You might expect a wider gap to do better still. Up to about \qty{15}{mm} it does. In a wider gap the air begins to circulate, up along the warm pane and down along the cold one, and carries heat across. Still air \qty{15}{mm} thick would count as $0.015/0.0263 = \qty{0.57}{m^2 K/W}$, over three times the value of the standard. Most of the rest of the heat crosses as radiation, from pane to pane. So the makers of windows coat one pane with a thin film of metal that hardly radiates.

## Heat takes every way out

A house also has layers side by side. The wall and the window lie between the same room and the same night, and each carries its own flow. The flows add. As with resistors in parallel, the easiest way takes the largest share.

::: example ex:htr-room-wall (Which part to repair first)
The room of @ex:htr-window has \qty{8.0}{m^2} of bare brick beside its single window. The brick is \qty{22}{cm} thick, with $k = \qty{0.72}{W/(m.K)}$. Find the heat flow rate through the wall. Then find what the room saves with a double window, and what it saves with \qty{10}{cm} of glass wool on the wall, with $k = \qty{0.038}{W/(m.K)}$.

*Solve.* The resistances of the wall are $0.13/8.0 = \qty{0.01625}{K/W}$ indoors, $0.04/8.0 = \qty{0.00500}{K/W}$ outdoors, and for the brick
$$ R = \frac{\qty{0.22}{m}}{\qty{0.72}{W/(m.K)} \times \qty{8.0}{m^2}} = \qty{0.03819}{K/W} . $$
Together they make \qty{0.05944}{K/W}, so the wall loses $20/0.05944 = \qty{336}{W}$. With the \qty{231}{W} of the window the room loses about \qty{570}{W}. The window is a fifth of the area and has 41 percent of the loss.

A double window saves about \qty{115}{W}. The glass wool adds
$$ R = \frac{\qty{0.10}{m}}{\qty{0.038}{W/(m.K)} \times \qty{8.0}{m^2}} = \qty{0.329}{K/W} $$
to the wall. Its total rises to \qty{0.3884}{K/W}, and its loss falls to $20/0.3884 = \qty{51.5}{W}$. That saves about \qty{285}{W}.

*Check.* The glass wool is less than half as thick as the brick, but its resistance is more than eight times larger. The wall comes first here. If the wall already had its glass wool, the window would have 82 percent of the loss, and it would come first.
:::

@fig:htr-wall shows where the \qty{20}{K} are spent. In the bare wall the brick takes most of them, and its inner face is at only \qty{14.5}{°C}. Behind the glass wool the brick is warm right through, and somebody who sits beside this wall no longer feels a chill from it. The figure also corrects a common guess, that each further centimetre saves the same amount. Going from no glass wool to \qty{10}{cm} takes away 85 percent of the loss. Another \qty{10}{cm} takes away only 7 percent more, since it is added to a resistance that is large already.

::: figure fig:htr-wall {fig=t1-05-wall width=1 interactive=htr-wall}
The temperature from the room to the night through the wall of @ex:htr-room-wall, (a) bare and (b) with glass wool on the outside. The layers of air at the faces are drawn thicker than they are. In the moving figure you choose the thickness of the brick and of the glass wool, and the temperature outdoors.
:::

The same sums give the colours of @fig:htr-opening. The outer face of the wall is warmer than the night by the flux density times \qty{0.04}{m^2 K/W}. That is \qty{1.7}{K} for the bare brick, \qty{0.3}{K} for the insulated wall, \qty{4.6}{K} for the single pane and \qty{2.3}{K} for the double one. In summer the arrows turn round. An air-conditioned room at \qty{26}{°C} under a roof at \qty{50}{°C} gains heat through the same layers, and the same glass wool keeps it out.

::: check chk:htr-conduction
1. The heat flow through a board is \qty{12}{W}. What does it become if the board is twice as thick, and what if instead it has twice the area?
2. Which layers of @fig:htr-window(a) have the steepest fall of temperature, and what does that say about their conductivity?
3. A concrete wall is \qty{0.20}{m} thick, with $k = \qty{1.4}{W/(m.K)}$ and an area of \qty{10}{m^2}. Its faces are at \qty{15}{°C} and \qty{5}{°C}. Find the heat flow rate and the thermal resistance.
4. A layer of cork, with $k = \qty{0.039}{W/(m.K)}$, is to have the same resistance as the wall in question 3. How thick must it be?
5. Two layers in series have resistances of \qty{0.1}{K/W} and \qty{0.3}{K/W}, and the whole difference is \qty{20}{K}. Find the difference across each.
:::
