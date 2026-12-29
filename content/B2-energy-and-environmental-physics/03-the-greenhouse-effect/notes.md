---
title: Notes
---

## History

::: note {for=history}
**A tube of gas.** In a lecture to the Royal Society in 1861, John Tyndall told of a tube closed by plates of rock salt. He sent the heat of a cube of hot water down it, and read what came through on a thermopile [@tyndall1861, pp. 3-4]. Dry air, oxygen, nitrogen and hydrogen changed the reading by nothing that he could see. Gases made of one element stopped "beyond comparison less" than gases made of several [@tyndall1861, p. 34]. He saw that water vapour and carbonic acid hold back the heat of the ground, though they are small parts of the air. Oxygen and nitrogen hardly do [@tyndall1861, p. 28].

**A record on a volcano.** The monthly record of carbon dioxide at Mauna Loa starts in March 1958. Its values up to April 1974 come from C. David Keeling of the Scripps Institution of Oceanography, and the later ones from NOAA [@noaagml2026]. In 1976 Keeling and his colleagues described the record from 1958, with its rise from year to year and its cycle of the seasons [@keeling1976]. When Mauna Loa erupted in late November 2022, the measurements moved for seven months to Maunakea, about $\qty{34}{km}$ to the north [@noaagml2026].

**A full band.** The argument that the band of carbon dioxide is already full is more than a hundred years old. Pierrehumbert calls it doubly wrong [@pierrehumbert2011, p. 37]. First, the band is not full: more gas still absorbs in its wings. Second, even a full band would count. On Venus the band is full, yet the infrared escapes only from the thin upper air, and more gas would warm the planet further.

**A smaller forcing.** The first two reports of the IPCC used $\qty{4.37}{W/m^2}$ for a doubling of carbon dioxide, from a simple formula. The report of 2001 cut it to $\qty{3.7}{W/m^2}$, by 15 percent. The newer studies counted the change of the temperature of the stratosphere, which the older formula had not properly done [@ramaswamy2001, p. 357].

**Air from the ice.** Etheridge and his colleagues drilled three cores at Law Dome and measured the air in their bubbles [@etheridge1996]. The record of 2001 runs from 1006 to 1978, and its youngest air overlaps the Keeling curve [@etheridge2001].
:::

## Sources and further reading

- **The layer model and the bands.** Pierrehumbert treats the grey layer, the bands of the gases and the spectrum that leaves a planet [@pierrehumbert2010]. He covers the Earth and other planets. His short article tells the same story in six pages [@pierrehumbert2011].
- **The modes of molecules.** Herzberg's survey gives the normal modes of each shape of molecule and their measured wave numbers [@herzberg1945]. The NIST database lists the measured fundamentals of carbon dioxide, water, methane and ozone [@cccbdb2022].
- **The Keeling curve.** The NOAA Global Monitoring Laboratory keeps the monthly and yearly means of Mauna Loa on its web page [@noaagml2026]. The page has notes on the method. The data set data/B2/keeling-curve of this book holds both.
- **The spectrum from space.** The records of CrIS are open in the archive of NOAA [@han2012cris]. The data set data/B2/olr-spectrum keeps the one spectrum of @fig:ghg-cris, with the program that picks it.
- **Forcing and feedbacks.** Chapter 7 of the IPCC's report of 2021 gives the forcings, the feedbacks and the climate sensitivity [@forster2021]. It weighs the evidence for each. Its data of the forcing of each year are open [@smith2021]; the data set data/B2/ar6-erf keeps them.
- **The warming measured.** NASA keeps GISTEMP and its notes on the method on its web page [@gistemp2026]. Lenssen and his colleagues give its uncertainty [@lenssen2024]. The data set data/B2/gistemp holds the yearly means and their ranges.
- **The ice cores.** The record of Law Dome is open at the archive of NOAA for the climates of the past [@etheridge2001].
- **Sunlight at the ground.** The standard table ASTM G173 gives the spectrum of sunlight above the air and at the ground [@astm2003]. B1 uses it for the colour of the sky.

## Model limits

- **A grey layer.** The real air is almost black in the bands of its gases and almost clear in the window. One value of $\varepsilon$ cannot describe both. The value 0.763 is fitted to give $\qty{288}{K}$; it is not measured.
- **Thin layers.** Each layer of the model has one temperature. The real air cools smoothly with height, and convection carries heat up from the ground. @sec:ghg-forcing uses this fall of temperature.
- **One emission height.** @eq:ghg-emission-height puts all the infrared at one height with one fall of temperature. The real infrared leaves from the ground in the window and from the stratosphere at the centre of the band. The forcing of $\qty{3.7}{W/m^2}$ comes from full computations of the spectrum, not from this model.
- **Fixed feedbacks.** @eq:ghg-equilibrium takes $\lambda_\mathrm{c}$ to be the same over the whole warming. The feedbacks can change as the planet warms and as the pattern of the warming changes.
- **One box.** @eq:ghg-response treats the ocean as one mixed layer, and @eq:ghg-deep-ocean adds the deep ocean only as a constant drain. Both hold only while the deep ocean is still cold.
- **The sky lab.** The analysis of @sec:ghg-sky-lab takes the air in the window to be as warm as the air near the ground. It takes the air outside the window to be black. Its runs are simulated.
- **No clouds.** Clouds send sunlight back to space and also absorb infrared. The model treats them only through the albedo of Chapter 2.
- **Surface flows.** The flows at the ground in Section 1 come from a model of the air, fed with measured clouds and vapour. One of them is the $\qty{346.4}{W/m^2}$ that comes down. They are tied to the measured flows at the top of the air, but they are not measured at the ground [@kato2018].
- **One spectrum.** @fig:ghg-cris is one field of view over a warm tropical sea at midday. Over a cold land or a cloud, the window is colder and the bands differ. The spectrum also covers only $\qty{650}{cm^-1}$ to $\qty{2550}{cm^-1}$, so it misses the band of water that the molecule makes as it turns.
- **The beam.** @eq:ghg-beam holds for light of one wavelength. Each band of a gas holds many lines, with a different $\kappa$ for each. The value of $\kappa$ also changes with the pressure and the temperature of the gas.
- **The sunlight table.** The spectrum at the ground in @fig:ghg-sunlight-air is computed for a standard clear sky, not measured on one day [@astm2003].

## Uses today

- **Weather forecasts.** Forecast centres feed the spectra of CrIS and of similar instruments into their models. The temperature in each band tells them the temperature and the water vapour at each height.
- **Gas sensors.** A cheap sensor of carbon dioxide in a classroom sends infrared at $\qty{4.26}{µm}$ through a small cell of air. It reads how much the antisymmetric stretch takes out.
- **Infrared thermometers.** An infrared thermometer looks through the window from $\qty{8}{µm}$ to $\qty{14}{µm}$. Through it, it sees the surface it points at, not the air between. Pointed at a clear sky, it sees how far the window is closed (@sec:ghg-sky-lab).
- **Scenarios.** Models of the climate take the forcings of @fig:ghg-forcings as input. The ECS of @sec:ghg-warming tests how strongly they reply (Chapter 13).
- **Planets of other stars.** Telescopes in space read the spectra of the air of planets of other stars. They look for the bands of water, carbon dioxide and methane (A1).

## Talk about it

1. A friend says that nitrogen is 78 percent of the air, so it must do most of the warming. Use @fig:ghg-modes to answer.
2. Discuss why the layer model keeps the infrared that leaves the planet at $\qty{241}{W/m^2}$, yet warms the surface.
3. The air sends more infrared down to the ground than the Sun sends sunlight. Discuss whether this breaks the conservation of energy.
4. Discuss why the brightness temperature in the band of carbon dioxide in @fig:ghg-cris is colder than any part of the sea below.
5. A glass greenhouse and the air of a planet both keep a surface warm. Discuss how they differ.
6. Discuss why a clear desert night is colder than a cloudy night, using the window from $\qty{8}{µm}$ to $\qty{13}{µm}$.
7. A friend says that the centre of the band of carbon dioxide is black, so more of it cannot matter. Answer with @fig:ghg-emission-height and @fig:ghg-wings.
8. Discuss why the Earth would keep warming for some years even if the forcing stopped growing today.
9. The range of the ECS is wider on its warm side than on its cool side. Discuss why, and what it means for a planner.

Show a friend: hold your hand a few centimetres under a dark pot of hot water, then put a sheet of glass between them. Explain why the hand feels less warm, though you can still see the pot.

## Where it goes

The layer model and the bands explain the $\qty{33}{K}$ of Chapter 2. More gas lifts the emission height into colder air, so the Earth sends out less. A doubling gives a forcing of about $\qty{3.7}{W/m^2}$, and each later doubling the same again. The feedbacks shrink the slope $\lambda_\mathrm{c}$ of Chapter 2 from the Planck response to about $\qty{1.16}{W/(m^2 K)}$, and the ocean slows the reply. Chapter 6 uses the spectrum of sunlight at the ground for solar cells. Chapter 13 turns the forcing and the ECS into scenarios for the future.
