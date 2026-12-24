---
title: "Lab: which colour makes a sticker glow?"
---

A glow-in-the-dark sticker shines green for minutes after the light goes off. Charge it with red light and nothing happens, however long or bright the light. Light shows a threshold here, as the electrons of the Franck-Hertz tube did. You can test it with the LEDs of Chapter 4.

## Light that waits

Most glow stickers today hold strontium aluminate, $\mathrm{SrAl_2O_4}$, with a little europium and dysprosium in its crystal [@matsuzawa1996]. A europium ion absorbs violet or blue light and gives out green light near $\qty{520}{nm}$, so it fluoresces. Light that a substance gives out for a long time after the light that drives it has stopped is called **phosphorescence**. In this material the afterglow lasts for hours, and the best samples can still be seen after more than 30 hours [@vandeneeckhout2010].

The two processes differ in where the energy waits, @fig:frh-fluor-phos. In fluorescence the excited electron falls back at once. In phosphorescence it first drops into a trap, a state of the crystal a little below the excited level. It cannot fall back with light from the trap, so it waits until the heat motion of the crystal lifts it out at random. Then it falls back as in fluorescence. The depth $E_\mathrm{t}$ of the traps in these stickers is thought to be about $\qty{0.65}{eV}$. At that depth room temperature empties them over hours [@vandeneeckhout2010]. A much shallower trap empties too fast, and a much deeper one hardly empties at room temperature at all.

::: figure fig:frh-fluor-phos {fig=q1-09-fluor-phos width=1}
Two ways in which absorbed light comes out again, as simple level diagrams. (a) Fluorescence: the electron loses some energy as heat and falls back at once with a green photon. (b) Phosphorescence: the electron drops into a trap. The heat motion of the crystal lifts it out later, and only then the green photon comes out. The trap depth of $\qty{0.65}{eV}$ is the value suggested for strontium aluminate [@vandeneeckhout2010].
:::

Which light charges the sticker? @fig:frh-sticker-spectra shows the two spectra of the material measured by Matsuzawa and his co-workers. The excitation spectrum gives the strength of the green glow for each wavelength of the light that excites it. In a crystal the excited states of europium form a broad band rather than sharp levels. So any photon with enough energy to reach the band can be absorbed, as any electron above the threshold can excite an atom. The excitation curve is high in the ultraviolet and falls steeply above $\qty{430}{nm}$. At $\qty{450}{nm}$, where the published curve ends, it is down to 40 percent of its peak. The emission spectrum is the green glow itself, with its peak at $\qty{525}{nm}$ in this reading of the figure.

::: figure fig:frh-sticker-spectra {fig=q1-09-sticker-spectra width=1}
The excitation and the emission spectrum of $\mathrm{SrAl_2O_4}$ with europium and dysprosium, read from Fig. 3 of Matsuzawa and co-workers [@matsuzawa1996]. Both are relative, with the peak set to 100. The excitation curve was measured up to $\qty{450}{nm}$. The vertical lines mark the peaks of four LEDs, and the top scale gives the photon energy $E_\mathrm{ph} = hc/\lambda$.
:::

The scale along the top of the figure turns each wavelength into a photon energy. A red photon of $\qty{630}{nm}$ carries $\qty{1.97}{eV}$, less than the $\qty{2.38}{eV}$ of a green photon of $\qty{520}{nm}$ that would come out. Here one photon in gives at most one photon out, and that photon cannot carry more energy than the one that went in. So red light cannot make the green glow. Brighter red light only brings more photons of the same small energy. A green photon of $\qty{525}{nm}$, at $\qty{2.36}{eV}$, is not enough either, although it nearly matches the glow. The europium ion must first be lifted higher, and it loses part of the energy as heat before it gives out its green light. So the threshold lies above the energy of the glow, near the end of the excitation curve. A blue photon of $\qty{450}{nm}$ carries $\qty{2.76}{eV}$, and a violet one of $\qty{405}{nm}$ carries $\qty{3.06}{eV}$.

## The lab

::: lab lab:frh-sticker-threshold (Which colour makes a sticker glow?) {kind=home kit=maker}
*Goal.* Charge a glow-in-the-dark sticker with red, green, blue and violet light for the same time. Measure the glow with a phone camera and find between which two photon energies the threshold lies.

*Kit.* A glow-in-the-dark sticker of strontium aluminate, about $\qty{2}{cm}$ across. The red, green, blue and violet LEDs of the maker kit, the board, a $\qty{470}{\ohm}$ and a $\qty{220}{\ohm}$ resistor and wires. A shoe box with a hole in its lid for the camera of the phone, and black tape. A phone whose camera app lets you fix the exposure time and the ISO.

*Set-up.* Tape the sticker to the floor of the box. Fix an LED $\qty{3}{cm}$ above it on a small stand of card, so that it lights the whole sticker, @fig:frh-sticker-lab (a). Put the phone on the lid with its camera over the hole. Seal the edges with tape so that no room light gets in.

::: figure fig:frh-sticker-lab {fig=q1-09-sticker-lab width=1}
(a) The dark box: the LED $\qty{3}{cm}$ above the sticker, and the phone over a hole in the lid. (b) A simulated record: the green value of the sticker $\qty{5}{s}$ after a charge of $\qty{10}{s}$, against the photon energy of the LED. There are three runs for each LED. The dashed line is the dark level. The readings come from a model of the excitation curve of @fig:frh-sticker-spectra, not from a real kit.
:::

*Steps.*

1. Keep the sticker in the closed box for at least one hour, so that its old glow has faded.
2. Set the camera to a fixed exposure, for example $\qty{1}{s}$ at ISO 1600, and switch off the flash.
3. Take a photo with the LED off. This gives the dark level.
4. Light the red LED through the $\qty{470}{\ohm}$ resistor for $\qty{10}{s}$. Switch it off, wait $\qty{5}{s}$ and take a photo.
5. Wait 30 minutes, so that the glow fades, and repeat. Take three runs for each LED.
6. Do the same with the green, blue and violet LEDs. Then repeat the red runs with the $\qty{220}{\ohm}$ resistor, which gives about twice the current.

*Analysis.* Open each photo in a picture editor and read the mean green value, from 0 to 255, over the sticker. Find the mean and the standard deviation of the three runs for each LED. Subtract the mean of the dark photos. Plot the glow against the photon energy $E_\mathrm{ph} = hc/\lambda$ at the peak of each LED.

*A sample record.* The readings in @tbl:frh-sticker-record are simulated, not measured. The model gives each LED the same number of photons per second. It makes the glow proportional to the excitation curve of @fig:frh-sticker-spectra, taken as zero beyond its end at $\qty{450}{nm}$. It adds a dark level of 4 and a random error of 2.5 to each reading. Take your own photos and use your own numbers.

| LED | $\lambda$ (nm) | $E_\mathrm{ph}$ (eV) | readings | mean | standard deviation |
| --- | --- | --- | --- | --- | --- |
| none (dark) | | | 2, 5, 7 | 4.7 | 2.5 |
| red | 630 | 1.97 | 8, 7, 4 | 6.3 | 2.1 |
| red, twice the current | 630 | 1.97 | 5, 3, 1 | 3.0 | 2.0 |
| green | 525 | 2.36 | 3, 6, 5 | 4.7 | 1.5 |
| blue | 450 | 2.76 | 64, 62, 64 | 63.3 | 1.2 |
| violet | 405 | 3.06 | 123, 124, 126 | 124.3 | 1.5 |

: A simulated record: the green value of the sticker, from 0 to 255, in photos taken $\qty{5}{s}$ after a charge of $\qty{10}{s}$. The readings come from a model, not from a real kit. {#tbl:frh-sticker-record}

*Results.* With the dark level subtracted, red gives $1.7 \pm 1.9$ and green $0.0 \pm 1.7$. Each error is the standard error of the difference of two means of three. Neither is a glow. Red at twice the current gives no glow either. Blue gives 58.7 and violet 119.7, both far above the dark level, @fig:frh-sticker-lab (b). So the threshold lies between $\qty{2.36}{eV}$ and $\qty{2.76}{eV}$, between the green and the blue LED. Violet charges the sticker 2.0 times as strongly as blue, as the excitation curve gives for an equal number of photons, 80.2 against 40.2.

*Doubts.* Real LEDs give different numbers of photons, and the record assumes that they are equal. This changes the ratio of violet to blue, but not the threshold, since red at twice the current still gives nothing. The light of an LED spreads over 20 to $\qty{30}{nm}$, so a green LED sends a few photons at shorter wavelengths. Many blue LEDs peak near $\qty{470}{nm}$, beyond the measured excitation curve, and such a blue LED may charge the sticker only weakly. A sticker of zinc sulfide, the older material, has a different curve. The camera adds noise of its own. An exposure of $\qty{1}{s}$ in the dark may show some hot pixels, so read the mean over the whole sticker.

*Your record.* Make the same table with your own photos. Add the orange and yellow LEDs, and find whether your threshold lies between the same two colours. Then take a photo every minute after a violet charge and plot the glow against time.
:::

::: safety
Always put a resistor of at least $\qty{220}{\ohm}$ in series with the LED. Do not look into the violet LED from a short distance. The eye sees its light at $\qty{405}{nm}$ as dim, so you do not notice that it is bright. Do not use a UV lamp or a UV LED, even though it charges the sticker best.
:::

::: check chk:frh-sticker
1. A sticker of a different material glows orange, near $\qty{600}{nm}$. Can green light of $\qty{525}{nm}$ charge it, as far as energy goes?
2. Why does a trap of $\qty{0.65}{eV}$ give a long glow at room temperature, where $k_\mathrm{B}T = \qty{0.025}{eV}$, while a trap of $\qty{0.2}{eV}$ would not?
3. In the sample record, what share of the glow of violet does blue give? Which of the two curves of @fig:frh-sticker-spectra gives that share?
:::
