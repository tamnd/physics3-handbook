---
title: "Lab: the moment of a magnet"
---

You cannot see the currents in the atoms of a magnet, but you can measure their total moment on a kitchen table. All you need is a phone, a ruler and a disc magnet. Most phones have a [magnetometer]{.idx sub="of a phone"}, a sensor that measures the three components of $\mathbf{B}$, for the compass. @sec:mmt-atoms showed that the field on the axis of a small magnet falls as the inverse cube of the distance, @eq:mmt-dipole-axis. The size of the field gives the moment $m$. Here you test the fall and measure $m$. @fig:mmt-lab-setup shows the set-up.

::: figure fig:mmt-lab-setup {fig=e1-09-lab-setup width=1}
(a) The set-up, seen from above. The phone lies flat on a table. A ruler lies along the line through the sensor, and the magnet stands on its edge on the ruler, with its axis along the ruler. The distance $z$ is from the centre of the magnet to the sensor. (b) The prediction for a moment of $\qty{0.40}{A.m^2}$, on log-log axes: a line of slope $-3$, from $\qty{640}{\mu T}$ at $\qty{5}{cm}$ to $\qty{10}{\mu T}$ at $\qty{20}{cm}$. The band below $\qty{50}{\mu T}$ is about the size of the field of the Earth.
:::

::: lab lab:mmt-magnet-moment (The moment of a disc magnet) {kind=home kit=phone}
*Parts list.*

- A phone with a free app that shows the magnetometer readings, such as [phyphox]{.idx}.
- One NdFeB disc magnet, about $\qty{10}{mm}$ across and $\qty{5}{mm}$ thick, or a [fridge magnet]{.idx} if you have no NdFeB magnet.
- A ruler of $\qty{30}{cm}$ and some tape.
- A small block of wood or plastic to hold the magnet on its edge.
- For the optional step 7: a drinking straw, a pin, two grapes and a small lump of modelling clay to hold the pin upright.
- A table with no iron near it: no steel legs or screws within $\qty{20}{cm}$ of the phone.

*Steps.*

1. Open the magnetometer in the app, lay the phone flat, and keep the magnet more than $\qty{50}{cm}$ away. Note the three components. This is the background, mostly the field of the Earth.
2. Find the sensor. Move the magnet slowly round the edge of the phone, about $\qty{10}{cm}$ away, and find the place where the reading is largest. The sensor is on the line from there into the phone. Mark this line on the table with tape.
3. Tape the ruler along the line, with its zero at the edge of the phone. Find from the app which axis of the phone is along the ruler. Fix the magnet to the block so that its axis is along the ruler.
4. Put the magnet at $\qty{20}{cm}$ from the sensor. Estimate the distance from the edge of the phone to the sensor from step 2, and add it to the reading of the ruler. Read the component along the ruler and subtract its background.
5. Move the magnet to $\qty{18}{cm}$, $\qty{16}{cm}$, and so on to $\qty{6}{cm}$, and read the component at each distance. Do not go closer than $\qty{5}{cm}$: the sensor of many phones saturates near $\qty{1}{mT}$.
6. Turn the magnet round, so that its other face points to the phone, and repeat steps 4 and 5. The sign of the reading changes; its size should not.
7. Optional, the grape. Balance a [straw]{.idx key="straw balance"} on a pin, with a grape on each end, as in @fig:mmt-opening. Wait until the straw is still, then bring the magnet slowly to one grape from the side, without touching it. Watch the straw for a minute.

::: safety
NdFeB magnets are strong and brittle. Two magnets, or a magnet and a steel object, can jump together and pinch the skin or break into sharp pieces; handle one magnet at a time and keep them apart. If a child swallows two magnets, or a magnet and a piece of iron, they can join through the wall of the gut: keep magnets away from small children, and get medical help at once if one is swallowed. Keep magnets at least $\qty{15}{cm}$ from a pacemaker or another medical implant, and away from bank cards and mechanical watches. Do not put the magnet on the phone: a strong field near the phone can disturb its compass and the parts of its camera. The lab uses no mains power. If you go on to wind a coil, for example to try the magnetic circuit of @sec:mmt-ferro, use low voltage only: one to three AA cells, at most $\qty{4.5}{V}$, connected for a few seconds at a time, because a coil of thick wire is almost a short circuit and gets hot. Never connect a coil to the mains.
:::
:::

## The analysis

Take the mean of the two sizes at each distance, from steps 5 and 6. The mean removes most of the error of the background. @eq:mmt-dipole-axis says that $B = \mu_0 m/(2\pi z^3)$. Plot $\log B$ against $\log z$: the points should lie on a line of slope $-3$. If they do, plot $B$ against $1/z^3$. The points lie on a line through the origin with the slope $\mu_0 m/(2\pi)$, so
$$ m = \frac{2\pi}{\mu_0}\times\text{slope} . $$
For an NdFeB disc of the size of the kit, expect a moment near the $\qty{0.40}{A.m^2}$ of @ex:mmt-ndfeb. A fridge magnet has a much smaller moment, and its field falls to the size of the background at a much shorter distance.

Near the magnet, the points leave the line, because the dipole field is the field far from the source (@fig:mmt-dipole-fall (b)). For a disc $\qty{10}{mm}$ across, the dipole field is within a few percent of the exact field beyond about $\qty{5}{cm}$.

In step 7 the straw should turn slowly away from the magnet: the grape is pushed, as @est:mmt-grape predicts. One disc gives $\qty{0.21}{T}$ at $\qty{3}{mm}$ from its face, against $\qty{0.30}{T}$ for the stack of four, so the push is about half as large. Friction at the pin can hide it; a sharper pin and a lighter straw help. If the straw turns toward the magnet, check for iron in the pin or the table, and test the magnet with a straw that holds no grapes.

## The uncertainty

The largest error is the distance. You do not know the place of the sensor inside the phone better than about $\qty{5}{mm}$. At $\qty{6}{cm}$, an error of $\qty{5}{mm}$ in $z$ gives an error of about $3 \times 5/60 = 25$ % in $B$, through the cube. At $\qty{20}{cm}$ it gives about 8 %, but there the field is only a few times the background, and the background changes when you move. A fit that leaves the offset of $z$ free, $B = k/(z + z_0)^3$, removes most of the first error.

::: check chk:mmt-lab
1. Why does the lab use the mean of the readings with the two faces of the magnet toward the phone?
2. Your points lie on a line of slope $-2.6$ on the log-log plot, not $-3$. Give two reasons that could explain this.
3. At what distance does the field of a magnet with $m = \qty{0.40}{A.m^2}$ on its axis equal $\qty{50}{\mu T}$?
:::
