---
title: Notes
---

## History

::: note {for=history}
**A tube of gas.** In a lecture to the Royal Society in 1861, John Tyndall told of a tube closed by plates of rock salt. He sent the heat of a cube of hot water down it, and read what came through on a thermopile [@tyndall1861, pp. 3-4]. Dry air, oxygen, nitrogen and hydrogen changed the reading by nothing that he could see. Gases made of one element stopped "beyond comparison less" than gases made of several [@tyndall1861, p. 34]. He saw that water vapour and carbonic acid hold back the heat of the ground, though they are small parts of the air. Oxygen and nitrogen hardly do [@tyndall1861, p. 28].

**A record on a volcano.** The monthly record of carbon dioxide at Mauna Loa starts in March 1958. Its values up to April 1974 come from C. David Keeling of the Scripps Institution of Oceanography, and the later ones from NOAA [@noaagml2026]. In 1976 Keeling and his colleagues described the record from 1958, with its rise from year to year and its cycle of the seasons [@keeling1976]. When Mauna Loa erupted in late November 2022, the measurements moved for seven months to Maunakea, about $\qty{34}{km}$ to the north [@noaagml2026].
:::

## Sources and further reading

- **The layer model and the bands.** Pierrehumbert treats the grey layer, the bands of the gases and the spectrum that leaves a planet [@pierrehumbert2010]. He covers the Earth and other planets. His short article tells the same story in six pages [@pierrehumbert2011].
- **The modes of molecules.** Herzberg's survey gives the normal modes of each shape of molecule and their measured wave numbers [@herzberg1945]. The NIST database lists the measured fundamentals of carbon dioxide, water, methane and ozone [@cccbdb2022].
- **The Keeling curve.** The NOAA Global Monitoring Laboratory keeps the monthly and yearly means of Mauna Loa on its web page [@noaagml2026]. The page has notes on the method. The data set data/B2/keeling-curve of this book holds both.
- **The spectrum from space.** The records of CrIS are open in the archive of NOAA [@han2012cris]. The data set data/B2/olr-spectrum keeps the one spectrum of @fig:ghg-cris, with the program that picks it.
- **Sunlight at the ground.** The standard table ASTM G173 gives the spectrum of sunlight above the air and at the ground [@astm2003]. B1 uses it for the colour of the sky.

## Model limits

- **A grey layer.** The real air is almost black in the bands of its gases and almost clear in the window. One value of $\varepsilon$ cannot describe both. The value 0.763 is fitted to give $\qty{288}{K}$; it is not measured.
- **Thin layers.** Each layer of the model has one temperature. The real air cools smoothly with height, and convection carries heat up from the ground. The next part of the chapter uses this fall of temperature.
- **No clouds.** Clouds send sunlight back to space and also absorb infrared. The model treats them only through the albedo of Chapter 2.
- **Surface flows.** The flows at the ground in Section 1 come from a model of the air, fed with measured clouds and vapour. One of them is the $\qty{346.4}{W/m^2}$ that comes down. They are tied to the measured flows at the top of the air, but they are not measured at the ground [@kato2018].
- **One spectrum.** @fig:ghg-cris is one field of view over a warm tropical sea at midday. Over a cold land or a cloud, the window is colder and the bands differ. The spectrum also covers only $\qty{650}{cm^-1}$ to $\qty{2550}{cm^-1}$, so it misses the band of water that the molecule makes as it turns.
- **The beam.** @eq:ghg-beam holds for light of one wavelength. Each band of a gas holds many lines, with a different $\kappa$ for each. The value of $\kappa$ also changes with the pressure and the temperature of the gas.
- **The sunlight table.** The spectrum at the ground in @fig:ghg-sunlight-air is computed for a standard clear sky, not measured on one day [@astm2003].

## Uses today

- **Weather forecasts.** Forecast centres feed the spectra of CrIS and of similar instruments into their models. The temperature in each band tells them the temperature and the water vapour at each height.
- **Gas sensors.** A cheap sensor of carbon dioxide in a classroom sends infrared at $\qty{4.26}{µm}$ through a small cell of air. It reads how much the antisymmetric stretch takes out.
- **Infrared thermometers.** An infrared thermometer looks through the window from $\qty{8}{µm}$ to $\qty{14}{µm}$. Through it, it sees the surface it points at, not the air between.
- **Planets of other stars.** Telescopes in space read the spectra of the air of planets of other stars. They look for the bands of water, carbon dioxide and methane (A1).

## Talk about it

1. A friend says that nitrogen is 78 percent of the air, so it must do most of the warming. Use @fig:ghg-modes to answer.
2. Discuss why the layer model keeps the infrared that leaves the planet at $\qty{241}{W/m^2}$, yet warms the surface.
3. The air sends more infrared down to the ground than the Sun sends sunlight. Discuss whether this breaks the conservation of energy.
4. Discuss why the brightness temperature in the band of carbon dioxide in @fig:ghg-cris is colder than any part of the sea below.
5. A glass greenhouse and the air of a planet both keep a surface warm. Discuss how they differ.
6. Discuss why a clear desert night is colder than a cloudy night, using the window from $\qty{8}{µm}$ to $\qty{13}{µm}$.

Show a friend: hold your hand a few centimetres under a dark pot of hot water, then put a sheet of glass between them. Explain why the hand feels less warm, though you can still see the pot.

## Where it goes

The layer model and the bands explain the $\qty{33}{K}$ of Chapter 2. The next part of the chapter asks why one more molecule of carbon dioxide still counts when the centre of its band is already black. More gas lifts the height from which the band leaves to space into colder air, and the Earth sends out less. That gives the forcing of a doubling and the logarithm of the Predict question. It also turns the slope $\lambda_\mathrm{c}$ of Chapter 2 into the Planck response. Water vapour makes the real slope smaller than $\qty{3.78}{W/(m^2 K)}$, and the relaxation time longer. Chapter 6 uses the spectrum of sunlight at the ground for solar cells. Chapter 13 turns the forcing of carbon dioxide into scenarios for the future.
