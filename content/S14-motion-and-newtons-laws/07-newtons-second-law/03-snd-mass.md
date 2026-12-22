---
title: Mass as inertia
---

A shopping trolley full of bottles is harder to start than an empty one, and harder to stop. @sec:inr-inertia called this property inertia and said that this chapter would measure it. The second law gives the measure: the mass.

## Mass from a push

Solve the second law, @eq:snd-second-law, for the mass:
$$ m = \frac{F_\text{net}}{a}. $$
So a known net force and a measured acceleration give the mass of a body. A body with a large mass has a small acceleration under a given net force. Its velocity is hard to change, so its inertia is large. The **mass** of a body is the measure of its inertia: the net force on the body divided by the acceleration that this force gives it. The second law says that this ratio is the same for any net force, so a body has one mass.

The full trolley has a larger mass than the empty one. The same push gives it a smaller acceleration, and the same pull of the hand stops it more slowly. In part B of the class experiment (@sec:snd-pull-and-response) each metal bar added \qty{0.250}{kg} to the cart, and the same pull gave a smaller acceleration each time.

## Mass from a balance

In a shop or a kitchen we find a mass in another way, with a balance. A balance compares the pull of the Earth on a body with the pull of the Earth on standard masses. When the two pulls are equal, the body and the standard masses have the same mass. @fig:snd-balance-push shows the two ways side by side.

::: figure fig:snd-balance-push {fig=s14-07-balance-push width=1}
Two ways to find a mass. (a) A balance compares the pull of the Earth on the body with the pull of the Earth on standard masses. (b) A known net force pulls the body, and the acceleration is measured. The mass is the force divided by the acceleration.
:::

These are two different ideas. The balance measures how strongly the Earth pulls on a body. The push measures how hard the velocity of the body is to change. There is no reason to expect that the two give the same answer, but they do. In 2022 a satellite, MICROSCOPE, tested bodies of titanium and of platinum in orbit. The ratio of the two kinds of mass was the same for both metals to a few parts in $10^{15}$ [@touboul2022]. With the units chosen so that this ratio is 1, a balance and a push give the same mass, and this volume uses one word for both. Chapter 9 explains the pull of the Earth on a body, its weight.

## The kilogram

The unit of mass is the kilogram, one of the base units of @sec:msr-units. Until 2019 the kilogram was the mass of one metal cylinder kept near Paris. Since 20 May 2019 a fixed value of the Planck constant, a constant of nature, defines it [@bipm2019]. A laboratory now finds a mass of \qty{1}{kg} with a Kibble balance, which compares the pull of the Earth on the mass with an electric force. The newton of @sec:snd-law rests on the kilogram, the metre and the second.

## Mass is not weight

A mass is not a force. It has the unit kg, and it is the same wherever the body is. The pull of the Earth on a body is a force, in newtons, and it changes from place to place. On the Moon a rock is pulled down far less than on the Earth. But it is as hard to push sideways there, because its mass, its inertia, has not changed. In an orbiting space station a bathroom scale reads zero (Chapter 9 explains why). The astronauts on it still have their mass, and they still need a push to get moving.

## A mass on the space station

Studies of the diet and the health of the crew of the International Space Station need the body mass of each astronaut. A bathroom scale cannot measure it there, so a device on the station measures the mass with the second law. The device is the Space Linear Acceleration Mass Measurement Device, SLAMMD [@nlsp2026].

The astronaut holds on to a guide arm that sticks out of a drawer in a rack of the station. The legs wrap around a support, the belly rests on a pad, and the head rests on a head rest. Two springs inside the drawer pull the arm inward. A cam makes the pull the same, \qty{23.3}{N}, all along the stroke. An optical sensor records the position of the arm against the time, and a computer fits these readings to find the mean acceleration. Then $m = F/a$ gives the mass. The device covers masses from \qty{41}{kg} to \qty{109}{kg}, to within \qty{0.23}{kg} [@nlsp2026]. @fig:snd-slammd is a sketch. For the short pull, the station is a good frame for the second law. The station and everything in it fall around the Earth together, so their motion relative to the station is set by the other forces (Chapter 9).

::: figure fig:snd-slammd {fig=s14-07-slammd width=1}
A sketch of SLAMMD on the space station, not to scale. The astronaut holds on to the guide arm, and springs in the drawer pull the arm and the astronaut toward the drawer with a steady force. The thin arrow is the acceleration.
:::

::: example ex:snd-astronaut (The mass of an astronaut)
SLAMMD pulls an astronaut with a steady force of $F = \qty{23.3}{N}$ [@nlsp2026]. The fit of the readings gives the mean acceleration $a_1 = \qty{0.310}{m/s^2}$ (made up). Find the mass of the astronaut. A month later the same force gives $a_2 = \qty{0.314}{m/s^2}$ (made up). Has the mass changed by more than the \qty{0.23}{kg} of the device?

Treat the arm as light, so that the pull of the springs is the net force on the astronaut. (The real device takes the arm into account: it is tested with a known mass.) By the second law,
$$ m_1 = F / a_1 = \qty{75.2}{kg}. $$
A month later,
$$ m_2 = F / a_2 = \qty{74.2}{kg}. $$
The change is
$$ \Delta m = m_1 - m_2 = \qty{1.0}{kg}. $$
This is about four times the \qty{0.23}{kg} of the device, so the astronaut has lost mass.

Check: the unit of $F/a$ is $\mathrm{N/(m/s^2)} = \mathrm{kg\,m/s^2 / (m/s^2)} = \mathrm{kg}$. A larger acceleration under the same force means a smaller mass, as the answer shows.
:::

::: check chk:snd-mass
1. Explain in your own words why the mass of a body is a measure of its inertia.
2. A steady net force of \qty{12}{N} gives a box an acceleration of \qty{3.0}{m/s^2}. Find its mass.
3. A balance and a push measure two different things. What are they, and what do experiments say about the two masses?
4. A rock is taken from the Earth to the Moon. Which changes: its mass, or the pull on it? Explain.
5. Why does SLAMMD need a force that stays the same through the whole stroke of the arm?
:::
