---
title: The spectrum and its sources
---

Point the remote control of a television at the camera of a phone, and press a button. With many phones the screen shows a small light that blinks, while your eye sees nothing at the remote control itself. The lamp in it sends infrared, a wave a little too long for the eye. Radio waves, infrared, light and X-rays obey the same equations and move at the same speed. They differ only in the wavelength, and the wavelength decides how a wave is made, how it is detected and what it does to matter. This section orders the waves by wavelength, shows how an antenna makes them, and shows which of them get through the air.

## From radio to gamma rays

The **electromagnetic spectrum** is the whole range of electromagnetic waves, ordered by frequency or by wavelength. @fig:emw-opening shows it on one scale, and the table names the bands. The limits between the bands are conventions, and neighbouring bands overlap.

| Band | Wavelength | Frequency | Some sources | Some detectors |
| --- | --- | --- | --- | --- |
| radio | above \qty{30}{cm} | below \qty{1}{GHz} | currents in antennas, lightning, pulsars | antennas |
| microwaves | \qty{30}{cm} to \qty{1}{mm} | \qty{1}{GHz} to \qty{300}{GHz} | ovens, phones, radar, the early universe | antennas, dishes |
| infrared | \qty{1}{mm} to \qty{700}{nm} | \qty{300}{GHz} to \qty{430}{THz} | warm bodies, molecules that vibrate | thermal cameras, the skin |
| visible | \qty{700}{nm} to \qty{400}{nm} | \qty{430}{THz} to \qty{750}{THz} | the Sun, lamps, atoms | the eye, cameras |
| ultraviolet | \qty{400}{nm} to \qty{10}{nm} | \qty{750}{THz} to \qty{30}{PHz} | the Sun, sparks, atoms | photocells, the skin |
| X-rays | \qty{10}{nm} to \qty{10}{pm} | \qty{30}{PHz} to \qty{30}{EHz} | fast electrons that hit metal | film, solid-state sensors |
| gamma rays | below \qty{10}{pm} | above \qty{30}{EHz} | nuclei | counters |

The eye sees only from \qty{400}{nm} to \qty{700}{nm}, less than a factor of two in wavelength, in a spectrum that spans more than eighteen factors of ten.

## Charges that accelerate

What makes a wave? A charge at rest has a field $\mathbf{E}$ that does not change (Chapter 2). A steady current has a field $\mathbf{B}$ that does not change (Chapter 8). Neither sends out a wave. A wave needs fields that change, and fields that change need charges that speed up, slow down or turn: charges that accelerate. Volume E4, Electrodynamics, shows that the field of an accelerating charge has a part that falls only as $1/r$, and that this part carries energy away for good. In the spark of [Hertz]{.idx key="Hertz, Heinrich"}, charges ran back and forth between two rods about a hundred million times a second. In an X-ray tube, fast electrons stop in a metal target in a tiny fraction of a nanosecond. Atoms, molecules and nuclei also send waves, when they jump from one state to another, and Volume Q1 explains how.

## The dipole antenna

To send a steady wave, charges must turn round again and again. A dipole antenna makes them do so. It is a straight metal rod, cut in the middle and fed there by an alternating voltage. Charge runs up and down the rod. At one moment the top end is positive and the bottom end negative; half a period later it is the other way round. The rod is an electric dipole (Chapter 2) whose moment swings as $p_0\cos\omega t$.

Close to the rod, the lines of $\mathbf{E}$ start on the positive end and end on the negative end, as for a static dipole. Each time the charges turn round, the lines near the rod pinch off and close on themselves, and the closed loops move outward at $c$ (@fig:emw-dipole-lines). At a few wavelengths from the rod the loops are the crests of a wave. There, $\mathbf{E}$ lies in the plane of the rod and is at a right angle to the line from the rod; $\mathbf{B}$ circles the rod, and $\mathbf{E}\times\mathbf{B}$ points away from it.

::: figure fig:emw-dipole-lines {fig=e1-13-dipole-lines width=1 interactive=dipole-antenna}
The lines of $\mathbf{E}$ around a short dipole antenna at the centre, computed for one moment. The antenna is vertical and the plane of the page contains it. The grey circles are at one and two wavelengths from the antenna. Follow a closed loop of field lines outward.
:::

Volume E4 derives the field far from a short antenna. Its size, at the distance $r$ and the angle $\theta$ from the rod, is proportional to $\sin\theta/r$, so the intensity is proportional to $\sin^2\theta/r^2$. Three facts follow.

- No wave goes out along the rod, where $\sin\theta = 0$. The wave is strongest at a right angle to the rod (@fig:emw-dipole-pattern).
- $\mathbf{E}$ lies in the plane of the rod: the wave is polarized along the rod. A receiving rod works best when it is parallel to $\mathbf{E}$, so a receiving antenna must be parallel to the sending one.
- The intensity falls as $1/r^2$, so the power through a sphere around the rod is the same for every radius. The energy that leaves the antenna keeps going. Close to the rod the field also has parts that fall as $1/r^2$ and $1/r^3$; they carry energy out and back in each period, and none of it leaves for good.

::: figure fig:emw-dipole-pattern {fig=e1-13-dipole-pattern width=0.75}
The intensity far from a short vertical antenna against the direction, drawn as the distance from the centre: a ring with no hole along the axis of the rod. The arrows show $\mathbf{E}$ at a right angle to the line of sight, in the plane of the rod. Where is the intensity half of its largest value?
:::

A rod sends and receives best when its length is about half a wavelength. Then the charges that run along it are in step with the wave, as a swing is with a push at the right moment. An FM station at \qty{100}{MHz} uses a half-wave antenna of \qty{1.5}{m}. A phone at a few gigahertz has antennas a few centimetres long inside its case.

## The windows of the air

You can see the stars from the ground, so the air lets visible light through. It absorbs most of the rest of the spectrum (@fig:emw-windows). [Ozone]{.idx sub="absorption of ultraviolet by"}, oxygen and nitrogen absorb all the ultraviolet below about \qty{300}{nm}, and with it the X-rays and gamma rays. Water vapour and carbon dioxide absorb most of the infrared. Two broad windows remain: the visible window, from about \qty{300}{nm} to \qty{1}{\mu m}, and the radio window, from about \qty{1}{cm} to about \qty{20}{m}. Waves longer than that are reflected by the [ionosphere]{.idx}, the layer of charged gas high above the ground, and short-wave radio uses this to reach round the Earth. So astronomers watch the sky in light and in radio from the ground, and they send their X-ray, ultraviolet and far infrared telescopes into space.

::: figure fig:emw-windows {fig=e1-13-windows width=1}
How much of the light from space reaches the ground, against the wavelength. The curve is a sketch: the real curve has many narrow lines. The air lets through two broad windows, visible light and radio, and a few narrow windows in the infrared. The labels under the curve name what blocks the rest.
:::

The eye works inside the visible window, where sunlight is strongest. Volume E3, Optics, follows visible light through lenses and slits. At the short end of the spectrum the wave picture is not enough. Volume Q1, Modern Physics, shows that the energy of a wave of frequency $f$ comes in lumps of $hf$, and that X-rays and gamma rays often behave as particles.

::: check chk:emw-spectrum
1. A microwave oven works at \qty{2.45}{GHz}. What is its wavelength, and in which band is it?
2. A vertical antenna stands on a hill. In which direction does it send no wave?
3. Why must an X-ray telescope fly above the air?
4. How long is a half-wave antenna for Wi-Fi at \qty{2.4}{GHz}?
:::
